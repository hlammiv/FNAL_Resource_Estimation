#!/usr/bin/env python3
"""Walk the Ch. 3 benchmark circuits and set the counts beside the model's line items.

Usage (from the repository root):  python circuits/ch03_he4_dipole_hadamard/count.py
Writes counts.json next to this file and prints the tables.

Counting rules (estimates/common.py, imported):
  Toffoli (ccx)        7 T (`toffoli_t(n, "textbook")`)
  arbitrary rz         c_T = t_per_rotation(eps_rot_for(N_rot, EPS_SYN)), N_rot the rz gates in the circuit
  t, tdg               one T each ("fixed T")
  AND erasure          in the `measured` variant: H, measurement, classically controlled CZ and X. No T.
T-depth: longest path with a Toffoli as one layer, a T gate as one layer and a rotation as c_T layers.
Logical qubits: the allocated registers. No synthesis ancilla.
An rz whose angle is within eps_rot of a multiple of pi/4 is still counted as an arbitrary rotation at c_T.
The number of such gates is stored as `n_rot_within_eps_rot_of_quarter_pi`.

The section `without_prepare_dagger` holds the same walk for the shot built with `unprepare=False`. That
block does not change the readout of a plain Hadamard test. The headline counts keep it, as the model does.

Model values come from running estimates/ch03_mu2e_0nubb.py: `model(Assumptions(), "2028")`, its
intermediates, and its functions `insertion_cost`, `sos_load_toffoli`, `load_angle_cost`, `sos_load_ancillae`.
"""
from __future__ import annotations

import json
import math
import sys
from collections import OrderedDict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
for p in (str(REPO), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)

from estimates.common import EPS_SYN, T_PER_TOFFOLI, eps_rot_for, t_per_rotation, toffoli_t   # noqa: E402
from estimates import ch03_mu2e_0nubb as model                                                 # noqa: E402
import build as B                                                                              # noqa: E402


def t_total(n_rot: int, n_t_fixed: int, n_toffoli: int) -> dict:
    eps = eps_rot_for(n_rot, EPS_SYN)
    ct = t_per_rotation(eps)
    return dict(eps_rot=eps, c_t=ct, t_rotations=n_rot * ct, t_toffoli=toffoli_t(n_toffoli, "textbook"),
                t_fixed=n_t_fixed, t_total=n_rot * ct + n_t_fixed + toffoli_t(n_toffoli, "textbook"))


def near_quarter_multiples(c: B.Circuit, eps_rot: float) -> int:
    """rz gates that a Clifford or T gate replaces within eps_rot: half the distance of the angle to the
    nearest multiple of pi/4 (the operator-norm distance of the two rotations, to first order) is below
    eps_rot."""
    n = 0
    for op in c.ops:
        if op[0] == "rz":
            k = op[2] / (math.pi / 4)
            n += abs(k - round(k)) * (math.pi / 4) / 2 < eps_rot
    return int(n)


GROUPS = OrderedDict([
    ("fourier_state", lambda lab: lab == "fourier_state"),
    ("load_step1_lookups", lambda lab: lab.startswith("load.s1") and lab.endswith("lookup")),
    ("load_step1_additions", lambda lab: lab.startswith("load.s1") and lab.endswith("rotate")),
    ("load_step2_configuration_lookup", lambda lab: lab == "load.s2.lookup"),
    ("load_steps3_4_6_identifier", lambda lab: lab in ("load.s34.identifier", "load.s6.unidentifier")),
    ("load_step5_index_erasure", lambda lab: lab == "load.s5.erase"),
    ("insertion_prepare_pair", lambda lab: lab in ("insertion.prepare", "insertion.unprepare")),
    ("insertion_select", lambda lab: lab == "insertion.select"),
    ("hadamard_test_frame", lambda lab: lab.startswith("test.")),
])


def walk(built: B.Built) -> dict:
    c = built.circuit
    tot = B.count_gates(c)
    tt = t_total(tot["rot"], tot["t"], tot["toffoli"])
    groups = OrderedDict()
    blocks = B.count_by_block(c)
    seen = set()
    for name, pred in GROUPS.items():
        g = dict(toffoli=0, rot=0, t=0, clifford=0, and_erasure=0, measure=0, gates=0)
        for lab, cnt in blocks.items():
            if pred(lab):
                seen.add(lab)
                for k in g:
                    g[k] += cnt[k]
        g["t_total"] = g["rot"] * tt["c_t"] + g["t"] + toffoli_t(g["toffoli"], "textbook")
        groups[name] = g
    assert seen == set(blocks), set(blocks) - seen
    assert abs(sum(g["t_total"] for g in groups.values()) - tt["t_total"]) < 1e-6
    regs = {k: v[1] for k, v in c.regs.items()}
    inst = built.instance
    xs = built.load["angle_integers"]
    rounded = rounded_amplitudes(xs, inst.L, inst.b)[:inst.D]
    return dict(
        instance=inst.name, variant=built.variant, D=inst.D, L=inst.L, angle_bits=inst.b,
        n_strings=len(built.terms), address_bits=regs["addr"], identifier_bits=built.load["n_id"],
        logical_qubits=c.n_qubits, registers=regs, n_ops=len(c.ops),
        n_toffoli=tot["toffoli"], n_rot=tot["rot"], n_t_fixed=tot["t"], n_clifford=tot["clifford"],
        n_and_erasures=tot["and_erasure"], n_measurements=tot["measure"] + tot["and_erasure"],
        **tt,
        n_rot_within_eps_rot_of_quarter_pi=near_quarter_multiples(c, tt["eps_rot"]),
        t_depth=B.weighted_depth(c, 1.0, 1.0, tt["c_t"]),
        t_depth_toffoli_layers_only=B.weighted_depth(c, 1.0, 0.0, 0.0),
        groups=groups,
        blocks={k: {kk: vv for kk, vv in v.items() if vv} for k, v in blocks.items()},
        prefixes_per_level=[len(r) for r in xs],
        lcu_c0=built.c0, lcu_lambda=built.lam,
        truncation_weight_kept=inst.meta.get("weight_kept"),
        load_infidelity_from_angle_rounding=float(1 - np.dot(rounded, np.abs(inst.amps)) ** 2),
        qasm=dict(file=B.qasm_name(inst.D, built.variant),
                  bytes=len(B.to_qasm(c).encode())),
    )


def rounded_amplitudes(xs, L: int, b: int) -> np.ndarray:
    amp = np.ones(1)
    for l in range(L):
        nxt = np.zeros(2 ** (l + 1))
        for p in range(2 ** l):
            a = 2 * math.pi * (xs[l][p] if p < len(xs[l]) else 0) / 2 ** b
            nxt[2 * p], nxt[2 * p + 1] = amp[p] * math.cos(a), amp[p] * math.sin(a)
        amp = nxt
    return amp


def model_side(d: int, r, a) -> dict:
    """The model's line items at one end of its D range, at its Gamma = 128 bound and at the dipole's 24."""
    im = r.intermediates
    L = math.ceil(math.log2(d))
    out = OrderedDict()
    for tag, gamma in (("gamma128", a.gamma_trunc.value), ("gamma24", im["dipole_gamma_lcu"])):
        ins = model.insertion_cost(a, gamma, a.be_queries_2028.value)
        ang = model.load_angle_cost(a, d, ins["n_rot"])
        load_tof = model.sos_load_toffoli(d)
        dep = model.depth_2028_hadamard(a, gamma, d, True)
        items = OrderedDict([
            ("load_step5_index_erasure", dict(toffoli=(2 * L - 2) * d, rot=0, t=0)),
            ("load_step1_lookups", dict(toffoli=2 ** (L + 1), rot=0, t=0)),
            ("load_step2_configuration_lookup", dict(toffoli=d, rot=0, t=0)),
            ("load_step1_additions", dict(toffoli=ang["toffoli"], rot=0, t=0)),
            ("fourier_state", dict(toffoli=0, rot=ang["n_rot"], t=1, c_t=ang["c_T"])),
            ("insertion_prepare_pair", dict(toffoli=0, rot=ins["n_rot_prepare"], t=0, c_t=ins["c_T"])),
            ("insertion_select", dict(toffoli=ins["toffoli_select"], rot=0, t=0)),
        ])
        assert sum(items[k]["toffoli"] for k in ("load_step5_index_erasure", "load_step1_lookups",
                                                 "load_step2_configuration_lookup")) == load_tof
        for v in items.values():
            v["t_total"] = v["toffoli"] * a.insertion_t_per_toffoli.value + v["rot"] * v.get("c_t", 0.0) + v["t"]
        t = ins["t"] + a.loads_per_shot.value * a.insertion_t_per_toffoli.value * load_tof + ang["t"]
        assert abs(sum(v["t_total"] for v in items.values()) - t) < 1e-6
        out[tag] = dict(gamma=gamma, address_bits=ins["k"], items=items,
                        n_toffoli=load_tof + ang["toffoli"] + ins["n_toffoli"],
                        n_rot=ins["n_rot"] + ang["n_rot"], n_t_fixed=1, t_total=t,
                        c_t_insertion=ins["c_T"], c_t_load=ang["c_T"],
                        t_depth=dict(compiled=dep["compiled"], ladder=dep["ladder"], serial=dep["serial"]))
    return out


def compute() -> dict:
    a = model.Assumptions()
    r = model.model(a, "2028")
    im = r.intermediates
    assert (B.D_LO, B.D_HI) == (int(a.d_plausible.lo), int(a.d_amplitudes.value)) == tuple(int(x) for x in im["d_range"])
    assert abs(model.insertion_cost(a, a.gamma_trunc.value, 1)["t"] - im["t_insertion"][0]) < 1e-9
    res = OrderedDict()
    res["conventions"] = dict(
        t_per_toffoli=T_PER_TOFFOLI["textbook"], eps_syn=EPS_SYN,
        rotation_cost="c_T = 1.15 log2(1/eps_rot) + 9.2, eps_rot = sqrt(eps_syn / N_rot), N_rot from the circuit",
        fixed_t="t and tdg gates in the circuit",
        and_erasure="measured variant: H, measurement, classically controlled CZ and X, no T. "
                    "toffoli variant: a second ccx",
        t_depth="longest path, Toffoli = 1 layer, T = 1 layer, rz = c_T layers, AND erasures and Clifford gates 0",
        logical_qubits="allocated registers, no synthesis ancilla", counts="per shot, one machine, serial")
    hard = r.hard_ops
    res["model"] = dict(
        source="estimates/ch03_mu2e_0nubb.py, model(Assumptions(), '2028') and its intermediates",
        lq=list(r.lq), hard_ops=list(hard), system_qubits=im["system_qubits"], n_anc=list(im["n_anc"]),
        peak_lq_load_at_d600=im["peak_lq_load"], peak_lq_insertion=im["peak_lq_insertion"],
        peak_lq_load_formula={str(d): im["system_qubits"] + max(model.sos_load_ancillae(d),
                              math.ceil(math.log2(d)) + model.load_angle_cost(a, d, 0)["qubits_step1"])
                              for d in (B.D_LO, B.D_HI)},
        gamma_bound=a.gamma_trunc.value, gamma_dipole=im["dipole_gamma_lcu"],
        dipole_lambda_lcu=im["dipole_lambda_lcu"], load_angle_error=a.load_angle_error.value,
        by_d={str(d): model_side(d, r, a) for d in (B.D_LO, B.D_HI)})
    assert abs(res["model"]["by_d"][str(B.D_LO)]["gamma128"]["t_total"] - hard[0]) < 1e-6
    assert abs(res["model"]["by_d"][str(B.D_HI)]["gamma128"]["t_total"] - hard[1]) < 1e-6
    res["circuit"] = OrderedDict()
    res["ratios_circuit_over_model"] = OrderedDict()
    for d in (B.D_LO, B.D_HI):
        for variant in B.VARIANTS:
            key = f"D{d}_{variant}"
            w = walk(B.benchmark_circuit(d, variant))
            res["circuit"][key] = w
            rat = OrderedDict()
            for tag in ("gamma128", "gamma24"):
                m = res["model"]["by_d"][str(d)][tag]
                items = OrderedDict()
                for name, it in m["items"].items():
                    g = w["groups"][name]
                    items[name] = dict(toffoli=None if not it["toffoli"] else g["toffoli"] / it["toffoli"],
                                       rot=None if not it["rot"] else g["rot"] / it["rot"],
                                       t_total=g["t_total"] / it["t_total"])
                rat[tag] = dict(t_total=w["t_total"] / m["t_total"], n_toffoli=w["n_toffoli"] / m["n_toffoli"],
                                n_rot=w["n_rot"] / m["n_rot"], items=items,
                                t_depth_over_compiled=w["t_depth"] / m["t_depth"]["compiled"],
                                t_depth_over_ladder=w["t_depth"] / m["t_depth"]["ladder"],
                                t_depth_over_serial=w["t_depth"] / m["t_depth"]["serial"])
            rat["logical_qubits_over_model_lq"] = [w["logical_qubits"] / r.lq[0], w["logical_qubits"] / r.lq[1]]
            res["ratios_circuit_over_model"][key] = rat
    # the shot without PREPARE^dagger, which does not change the readout of the plain Hadamard test
    res["without_prepare_dagger"] = without_prepare_dagger(res, r, a)
    # largest D under the 2028 reference count, from the closed form of the walked Toffoli count
    cap = a.rfi_t_2028.value
    ref = res["circuit"][f"D{B.D_HI}_measured"]
    fit = OrderedDict()
    for variant in B.VARIANTS:
        def t_of(d, variant=variant):
            L = B.enum_width(d)
            tof = B.toffoli_closed_form(d, B.angle_bits(L, a.load_angle_error.value), ref["n_strings"],
                                        variant=variant)["total"]
            return t_total(ref["n_rot"], ref["n_t_fixed"], tof)["t_total"]
        for d in (B.D_LO, B.D_HI):
            assert abs(t_of(d) - res["circuit"][f"D{d}_{variant}"]["t_total"]) < 1e-6
        d_fit = max(d for d in range(2, 3000) if t_of(d) <= cap)
        fit[variant] = dict(d_fit=d_fit, t_at_d_fit=t_of(d_fit), t_at_next=t_of(d_fit + 1))
    res["largest_d_under_reference_count"] = dict(
        reference_count=cap, model_d_break=im["d_break"], circuit=fit,
        note="closed form of the Toffoli count, equal to the walked count at D = 100 and 600. "
             "No circuit was built at these D. The stored data file holds 600 configurations.")
    return json.loads(json.dumps(res))


def without_prepare_dagger(res: dict, r, a) -> dict:
    """Walked counts of the shot built with `unprepare=False`, and the size of the same block in the model."""
    out = OrderedDict()
    out["note"] = ("PREPARE^dagger acts on the address register after the controlled SELECT and before a "
                   "measurement of the test qubit only, so <Z> does not depend on it. A circuit that reuses "
                   "the block encoding (amplitude estimation, QSP) needs it.")
    circ = OrderedDict()
    for d in (B.D_LO, B.D_HI):
        for variant in B.VARIANTS:
            key = f"D{d}_{variant}"
            full = res["circuit"][key]
            c = B.benchmark_circuit(d, variant, unprepare=False).circuit
            tot = B.count_gates(c)
            tt = t_total(tot["rot"], tot["t"], tot["toffoli"])
            circ[key] = dict(
                logical_qubits=c.n_qubits, n_toffoli=tot["toffoli"], n_rot=tot["rot"], n_t_fixed=tot["t"],
                n_and_erasures=tot["and_erasure"], **tt,
                t_depth=B.weighted_depth(c, 1.0, 1.0, tt["c_t"]),
                t_saved=full["t_total"] - tt["t_total"],
                t_saved_fraction=(full["t_total"] - tt["t_total"]) / full["t_total"],
                t_over_model=tt["t_total"] / r.hard_ops[0 if d == B.D_LO else 1])
    out["circuit"] = circ
    mod = OrderedDict()
    for tag, gamma in (("gamma128", a.gamma_trunc.value), ("gamma24", r.intermediates["dipole_gamma_lcu"])):
        ins = model.insertion_cost(a, gamma, a.be_queries_2028.value)
        n = ins["n_rot_prepare"] // 2
        t = n * ins["c_T"]
        mod[tag] = dict(rot=n, c_t=ins["c_T"], t=t,
                        fraction_of_model_shot={str(d): t / res["model"]["by_d"][str(d)][tag]["t_total"]
                                                for d in (B.D_LO, B.D_HI)})
    out["model_prepare_dagger"] = mod
    return out


def fmt(x, nd=0):
    return f"{x:,.{nd}f}"


def main() -> None:
    res = compute()
    (HERE / "counts.json").write_text(json.dumps(res, indent=1) + "\n")
    print(f"model 2028: LQ {res['model']['lq']}, T {[round(x, 1) for x in res['model']['hard_ops']]}")
    for key, w in res["circuit"].items():
        d = str(w["D"])
        rat = res["ratios_circuit_over_model"][key]
        print(f"\n{key}: {w['logical_qubits']} qubits, {w['n_toffoli']} Toffoli, {w['n_rot']} rz, {w['n_t_fixed']} T, "
              f"{w['n_and_erasures']} AND erasures, c_T {w['c_t']:.3f}, T total {w['t_total']:.1f}, "
              f"T-depth {w['t_depth']:.0f}")
        for tag in ("gamma128", "gamma24"):
            m = res["model"]["by_d"][d][tag]
            print(f"  model {tag}: {m['n_toffoli']} Toffoli, {m['n_rot']} rot, T {m['t_total']:.1f}, "
                  f"ratio {rat[tag]['t_total']:.3f}")
        print(f"  {'line item':34s} {'circuit Tof':>11s} {'rot':>4s} {'T':>9s} | {'model Tof':>9s} {'rot':>4s} "
              f"{'T':>9s} | ratio T (Gamma = 128 bound)")
        m = res["model"]["by_d"][d]["gamma128"]["items"]
        for name, g in w["groups"].items():
            it = m.get(name)
            if it is None:
                print(f"  {name:34s} {g['toffoli']:11d} {g['rot']:4d} {g['t_total']:9.1f} |")
            else:
                print(f"  {name:34s} {g['toffoli']:11d} {g['rot']:4d} {g['t_total']:9.1f} | {it['toffoli']:9d} "
                      f"{it['rot']:4d} {it['t_total']:9.1f} | {rat['gamma128']['items'][name]['t_total']:.3f}")
    print("\nwithout PREPARE^dagger (same <Z>):")
    wp = res["without_prepare_dagger"]
    for key, w in wp["circuit"].items():
        print(f"  {key}: {w['n_rot']} rz, c_T {w['c_t']:.3f}, T total {w['t_total']:.1f} "
              f"({w['t_saved']:.1f} less, {100 * w['t_saved_fraction']:.2f}%), T-depth {w['t_depth']:.0f}, "
              f"T / model {w['t_over_model']:.3f}")
    for tag, m in wp["model_prepare_dagger"].items():
        print(f"  model {tag}: {m['rot']} rotations, {m['t']:.1f} T, fraction of the model shot "
              f"{ {k: round(v, 4) for k, v in m['fraction_of_model_shot'].items()} }")
    print("\nlargest D under the reference count:", res["largest_d_under_reference_count"])
    print("wrote counts.json")


if __name__ == "__main__":
    main()
