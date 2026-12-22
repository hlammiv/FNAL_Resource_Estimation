#!/usr/bin/env python3
"""Walk the Ch. 3 benchmark circuits and set the counts beside the model's line items.

Usage (from the repository root):  python circuits/ch03_he4_dipole_hadamard/count.py
Writes counts.json next to this file and prints the tables.

Counting rules (estimates/common.py, imported):
  Toffoli (ccx)        4 T per temporary AND, measured uncompute at 0 T (`toffoli_t(n, "and")`, ruling
                       2026-12-20. It was 7 T, "textbook")
  arbitrary rz         c_T = t_per_rotation(eps_rot_for(N_rot, EPS_SYN)), N_rot the rz gates in the circuit
  t, tdg               one T each ("fixed T")
  AND erasure          in the `measured` variant: H, measurement, classically controlled CZ and X. No T.
T-depth: longest path with a Toffoli as one layer, a T gate as one layer and a rotation as c_T layers.
Reaction depth (ruling 2026-12-20): the same path with each measured AND erasure one more layer.
Logical qubits: the allocated registers. No synthesis ancilla.
An rz whose angle is within eps_rot of a multiple of pi/4 is still counted as an arbitrary rotation at c_T.
The number of such gates is stored as `n_rot_within_eps_rot_of_quarter_pi`.

The section `circuit` holds the walk of the four exported files. They carry the full block encoding, with
PREPARE-dagger. The section `without_prepare_dagger` holds the same walk for the shot built with
`unprepare=False`. That block does not change the readout of a plain Hadamard test.

Model values come from running estimates/ch03_mu2e_0nubb.py: `model(Assumptions(), "2028")`, its
intermediates, and its function `hadamard_shot_2028`. Since the ruling of 2026-12-19 the model's Hadamard-test
shot counts the dipole's 24 strings, has no PREPARE-dagger and counts the load as built. Thus the comparison
`hadamard_shot` sets the shot without PREPARE-dagger beside the model's headline, and `block_encoding_shot`
sets the exported files beside the model's shot with the PREPARE pair, the unit that amplitude estimation
reuses. The model's values of before the ruling are kept in the section `before_ruling_2026_12_19`.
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
    return dict(eps_rot=eps, c_t=ct, t_rotations=n_rot * ct, t_toffoli=toffoli_t(n_toffoli, "and"),
                t_fixed=n_t_fixed, t_total=n_rot * ct + n_t_fixed + toffoli_t(n_toffoli, "and"))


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
        g["t_total"] = g["rot"] * tt["c_t"] + g["t"] + toffoli_t(g["toffoli"], "and")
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
        reaction_depth=B.weighted_depth(c, 1.0, 1.0, tt["c_t"], w_measure=1.0),
        measurement_layers_alone=B.weighted_depth(c, 0.0, 0.0, 0.0, w_measure=1.0),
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


def model_side_before_ruling(d: int, r, a) -> dict:
    """The model's line items as it counted them before the ruling of 2026-12-19, at its Gamma = 128 bound
    and at the dipole's 24: the PREPARE pair, the load at the source's bound, two tolerances."""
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


# the model's line item for the rotation tree is `insertion_prepare`. In the exported files the group
# holds PREPARE and PREPARE-dagger.
PREPARE_GROUP = {False: "insertion_prepare", True: "insertion_prepare_pair"}


def model_shot(d: int, a, unprepare: bool, erasure: str) -> dict:
    """One shot of the model since the ruling of 2026-12-19 (`hadamard_shot_2028`), in the layout of the
    circuit's groups, with the model's three T-depth values for it."""
    g = model.he4_dipole(a)["gamma_lcu"]
    s = model.hadamard_shot_2028(a, g, d, erasure=erasure, unprepare=unprepare)
    dep = model.depth_2028_hadamard(a, g, d, True, counted=True, unprepare=unprepare)
    mult = model.TOFFOLI_PER_AND[erasure]
    items = OrderedDict()
    for name, v in s["items"].items():
        key = PREPARE_GROUP[unprepare] if name == "insertion_prepare" else name
        items[key] = dict(toffoli=v["toffoli"], rot=v["rot"], t=v["t_fixed"], t_total=v["t"])
    assert abs(sum(v["t_total"] for v in items.values()) - s["t"]) < 1e-6
    # the model's depth formulas count AND layers. With a second Toffoli per AND each layer is two.
    extra = (mult - 1) * (s["n_toffoli"] // mult)
    return dict(gamma=s["gamma"], address_bits=s["k"], erasure=erasure, prepare_dagger=unprepare, items=items,
                n_toffoli=s["n_toffoli"], n_rot=s["n_rot"], n_t_fixed=s["n_t_fixed"], eps_rot=s["eps_rot"],
                c_t=s["c_T"], t_total=s["t"],
                t_depth=dict(compiled=dep["compiled"], ladder=dep["ladder"], serial=dep["serial"]),
                t_depth_note="the model's depth is for measured erasure" if extra else None)


ERASURE_OF_VARIANT = {"measured": "measured", "toffoli": "toffoli"}


def ratios(w: dict, m: dict) -> dict:
    """Circuit over model: totals, line item by line item, and the circuit's T-depth over the model's three."""
    items = OrderedDict()
    for name, it in m["items"].items():
        g = w["groups"][name]
        items[name] = dict(toffoli=None if not it["toffoli"] else g["toffoli"] / it["toffoli"],
                           rot=None if not it["rot"] else g["rot"] / it["rot"],
                           t_total=None if not it["t_total"] else g["t_total"] / it["t_total"])
    out = dict(t_total=w["t_total"] / m["t_total"], n_toffoli=w["n_toffoli"] / m["n_toffoli"],
               n_rot=w["n_rot"] / m["n_rot"], c_t=w["c_t"] / m["c_t"], items=items)
    if m["erasure"] == "measured":
        out.update(t_depth_over_compiled=w["t_depth"] / m["t_depth"]["compiled"],
                   t_depth_over_ladder=w["t_depth"] / m["t_depth"]["ladder"],
                   t_depth_over_serial=w["t_depth"] / m["t_depth"]["serial"])
    return out


def group_counts(c: B.Circuit, c_t: float, unprepare: bool) -> dict:
    groups = OrderedDict()
    blocks = B.count_by_block(c)
    for name, pred in GROUPS.items():
        g = dict(toffoli=0, rot=0, t=0, clifford=0, and_erasure=0, measure=0, gates=0)
        for lab, cnt in blocks.items():
            if pred(lab):
                for k in g:
                    g[k] += cnt[k]
        g["t_total"] = g["rot"] * c_t + g["t"] + toffoli_t(g["toffoli"], "and")
        groups[PREPARE_GROUP[unprepare] if name == "insertion_prepare_pair" else name] = g
    return groups


def compute() -> dict:
    a = model.Assumptions()
    r = model.model(a, "2028")
    im = r.intermediates
    old = im["superseded_2026_12_19"]
    assert (B.D_LO, B.D_HI) == (int(a.d_plausible.lo), int(a.d_amplitudes.value)) == tuple(int(x) for x in im["d_range"])
    res = OrderedDict()
    res["conventions"] = dict(
        t_per_toffoli=T_PER_TOFFOLI["and"], eps_syn=EPS_SYN,
        rotation_cost="c_T = 1.15 log2(1/eps_rot) + 9.2, eps_rot = sqrt(eps_syn / N_rot), N_rot from the circuit",
        fixed_t="t and tdg gates in the circuit",
        and_erasure="measured variant: H, measurement, classically controlled CZ and X, no T. "
                    "toffoli variant: a second ccx",
        t_depth="longest path, Toffoli = 1 layer, T = 1 layer, rz = c_T layers, AND erasures and Clifford gates 0",
        reaction_depth="the same path with each AND erasure (measurement with Clifford feed-forward) one layer, "
                       "the reaction depth of the ruling of 2026-12-20",
        logical_qubits="allocated registers, no synthesis ancilla", counts="per shot, one machine, serial")
    hard = r.hard_ops
    by_d = OrderedDict()
    for d in (B.D_LO, B.D_HI):
        by_d[str(d)] = OrderedDict([
            ("hadamard_shot", model_shot(d, a, False, "measured")),
            ("block_encoding_shot", model_shot(d, a, True, "measured")),
            ("hadamard_shot_toffoli_erasure", model_shot(d, a, False, "toffoli")),
            ("block_encoding_shot_toffoli_erasure", model_shot(d, a, True, "toffoli"))])
    res["model"] = dict(
        source="estimates/ch03_mu2e_0nubb.py, model(Assumptions(), '2028'), its intermediates and hadamard_shot_2028",
        ruling="2026-12-19, after this circuit: the Hadamard-test shot counts the dipole's 24 strings, has no "
               "PREPARE-dagger, counts the load as built, and erases each AND by measurement",
        lq=list(r.lq), hard_ops=list(hard), hard_ops_block_encoding=list(im["hard_ops_block_encoding"]),
        hard_ops_toffoli_erasure=list(im["hard_ops_toffoli_erasure"]),
        d_break=im["d_break"], d_break_block_encoding=im["d_break_block_encoding"],
        d_break_toffoli_erasure=im["d_break_toffoli_erasure"],
        circuit_ladder_t_depth=list(a.circuit_ladder_t_depth.value),
        built_ladder_t_shot_s=list(im["built_ladder"]["t_shot_s"]),
        t_shot_s=[w / im["shots"] for w in r.wall_time_s],
        system_qubits=im["system_qubits"], n_anc=list(im["n_anc"]),
        peak_lq_load_at_d600=im["peak_lq_load"], peak_lq_insertion=im["peak_lq_insertion"],
        peak_lq_load_formula={str(d): im["system_qubits"] + max(model.sos_load_ancillae(d),
                              math.ceil(math.log2(d)) + model.load_angle_cost(a, d, 0)["qubits_step1"])
                              for d in (B.D_LO, B.D_HI)},
        gamma_dipole=im["dipole_gamma_lcu"], gamma_bound_record=a.gamma_trunc.value,
        dipole_lambda_lcu=im["dipole_lambda_lcu"], load_angle_error=a.load_angle_error.value,
        by_d=by_d)
    for i, d in enumerate((B.D_LO, B.D_HI)):
        assert abs(by_d[str(d)]["hadamard_shot"]["t_total"] - hard[i]) < 1e-6
        assert abs(by_d[str(d)]["block_encoding_shot"]["t_total"] - im["hard_ops_block_encoding"][i]) < 1e-6
        assert abs(by_d[str(d)]["hadamard_shot_toffoli_erasure"]["t_total"] - im["hard_ops_toffoli_erasure"][i]) < 1e-6
    res["circuit"] = OrderedDict()
    for d in (B.D_LO, B.D_HI):
        for variant in B.VARIANTS:
            res["circuit"][f"D{d}_{variant}"] = walk(B.benchmark_circuit(d, variant))
    # the shot without PREPARE^dagger, which does not change the readout of the plain Hadamard test
    res["without_prepare_dagger"] = without_prepare_dagger(res, r, a)
    # circuit over model, since the ruling: the shot without PREPARE^dagger beside the model's Hadamard-test
    # shot, and the exported files beside the model's shot with the PREPARE pair. The toffoli variant is set
    # beside the model's record with every AND erased by a second Toffoli.
    rat = OrderedDict([("hadamard_shot", OrderedDict()), ("block_encoding_shot", OrderedDict())])
    for d in (B.D_LO, B.D_HI):
        for variant in B.VARIANTS:
            key = f"D{d}_{variant}"
            suffix = "" if variant == "measured" else "_toffoli_erasure"
            cut = res["without_prepare_dagger"]["circuit"][key]
            full = res["circuit"][key]
            rat["hadamard_shot"][key] = ratios(cut, by_d[str(d)]["hadamard_shot" + suffix])
            rat["block_encoding_shot"][key] = ratios(full, by_d[str(d)]["block_encoding_shot" + suffix])
            for name, w in (("hadamard_shot", cut), ("block_encoding_shot", full)):
                rat[name][key]["t_total_over_model_headline"] = w["t_total"] / hard[0 if d == B.D_LO else 1]
                rat[name][key]["logical_qubits_over_model_lq"] = [w["logical_qubits"] / r.lq[0],
                                                                  w["logical_qubits"] / r.lq[1]]
    res["ratios_circuit_over_model"] = rat
    # largest D under the 2028 reference count, from the closed form of the walked Toffoli count
    cap = a.rfi_t_2028.value
    fit = OrderedDict()
    for name, section in (("without_prepare_dagger", res["without_prepare_dagger"]["circuit"]),
                          ("exported_files", res["circuit"])):
        ref = section[f"D{B.D_HI}_measured"]
        fit[name] = OrderedDict()
        for variant in B.VARIANTS:
            def t_of(d, variant=variant, ref=ref):
                L = B.enum_width(d)
                tof = B.toffoli_closed_form(d, B.angle_bits(L, a.load_angle_error.value), 24,
                                            variant=variant)["total"]
                return t_total(ref["n_rot"], ref["n_t_fixed"], tof)["t_total"]
            for d in (B.D_LO, B.D_HI):
                assert abs(t_of(d) - section[f"D{d}_{variant}"]["t_total"]) < 1e-6
            d_fit = max(d for d in range(2, 3000) if t_of(d) <= cap)
            fit[name][variant] = dict(d_fit=d_fit, t_at_d_fit=t_of(d_fit), t_at_next=t_of(d_fit + 1))
    res["largest_d_under_reference_count"] = dict(
        reference_count=cap, model_d_break=im["d_break"],
        model_d_break_block_encoding=im["d_break_block_encoding"],
        model_d_break_toffoli_erasure=im["d_break_toffoli_erasure"],
        model_d_break_before_ruling=old["d_break"], circuit=fit,
        note="closed form of the Toffoli count, equal to the walked count at D = 100 and 600. "
             "No circuit was built at these D. The stored data file holds 600 configurations.")
    # the model before the ruling of 2026-12-19 and the ratios of the exported files to it, for the record
    before = OrderedDict()
    before["note"] = ("the model as it counted until 2026-12-19: Gamma = 128 bound with the PREPARE pair, the "
                      "load at the source's bound (2L-2)D + 2^(L+1) + D, 7 T per Toffoli. gamma24 is the same "
                      "count at the dipole's 24 strings. The ratios set the exported files at 7 T beside it")
    before["hard_ops"] = list(old["hard_ops"])
    before["d_break"] = old["d_break"]
    before["by_d"] = {str(d): model_side_before_ruling(d, r, model.at_7t(a)) for d in (B.D_LO, B.D_HI)}   # 7 T, as then
    assert abs(before["by_d"][str(B.D_LO)]["gamma128"]["t_total"] - old["hard_ops"][0]) < 1e-6
    assert abs(before["by_d"][str(B.D_HI)]["gamma128"]["t_total"] - old["hard_ops"][1]) < 1e-6
    before["ratios_exported_files_over_model"] = OrderedDict()
    for d in (B.D_LO, B.D_HI):
        for variant in B.VARIANTS:
            key = f"D{d}_{variant}"
            w = res["circuit"][key]
            w7 = w["t_total"] + (T_PER_TOFFOLI["textbook"] - T_PER_TOFFOLI["and"]) * w["n_toffoli"]   # at 7 T, as then
            before["ratios_exported_files_over_model"][key] = {
                tag: w7 / before["by_d"][str(d)][tag]["t_total"] for tag in ("gamma128", "gamma24")}
    res["before_ruling_2026_12_19"] = before
    return json.loads(json.dumps(res))


def without_prepare_dagger(res: dict, r, a) -> dict:
    """Walked counts of the shot built with `unprepare=False`, and the size of the same block in the model."""
    out = OrderedDict()
    out["note"] = ("PREPARE^dagger acts on the address register after the controlled SELECT and before a "
                   "measurement of the test qubit only, so <Z> does not depend on it. A circuit that reuses "
                   "the block encoding (amplitude estimation, QSP) needs it. Since the ruling of 2026-12-19 "
                   "the model's Hadamard-test shot has no PREPARE^dagger, and this shot is the one set beside it.")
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
                reaction_depth=B.weighted_depth(c, 1.0, 1.0, tt["c_t"], w_measure=1.0),
                measurement_layers_alone=B.weighted_depth(c, 0.0, 0.0, 0.0, w_measure=1.0),
                t_depth_toffoli_layers_only=B.weighted_depth(c, 1.0, 0.0, 0.0),
                n_rot_within_eps_rot_of_quarter_pi=near_quarter_multiples(c, tt["eps_rot"]),
                t_saved=full["t_total"] - tt["t_total"],
                t_saved_fraction=(full["t_total"] - tt["t_total"]) / full["t_total"],
                t_over_model=tt["t_total"] / r.hard_ops[0 if d == B.D_LO else 1],
                groups=group_counts(c, tt["c_t"], False))
            assert abs(sum(g["t_total"] for g in circ[key]["groups"].values()) - tt["t_total"]) < 1e-6
    out["circuit"] = circ
    # the PREPARE^dagger block in the model: its shot with the PREPARE pair minus its Hadamard-test shot. The
    # tolerance is one per shot, so dropping the block also lowers c_T for the rotations that stay.
    mod = OrderedDict()
    for d in (B.D_LO, B.D_HI):
        be = res["model"]["by_d"][str(d)]["block_encoding_shot"]
        ht = res["model"]["by_d"][str(d)]["hadamard_shot"]
        mod[str(d)] = dict(rot=be["n_rot"] - ht["n_rot"], c_t_with=be["c_t"], c_t_without=ht["c_t"],
                           t_saved=be["t_total"] - ht["t_total"],
                           t_saved_fraction=(be["t_total"] - ht["t_total"]) / be["t_total"])
    out["model_prepare_dagger"] = mod
    # the same block in the model before the ruling, at its Gamma = 128 bound and at the dipole's 24
    old = OrderedDict()
    for tag, gamma in (("gamma128", a.gamma_trunc.value), ("gamma24", r.intermediates["dipole_gamma_lcu"])):
        ins = model.insertion_cost(a, gamma, a.be_queries_2028.value)
        n = ins["n_rot_prepare"] // 2
        old[tag] = dict(rot=n, c_t=ins["c_T"], t=n * ins["c_T"])
    out["model_prepare_dagger_before_ruling"] = old
    return out


def fmt(x, nd=0):
    return f"{x:,.{nd}f}"


def main() -> None:
    res = compute()
    (HERE / "counts.json").write_text(json.dumps(res, indent=1) + "\n")
    m = res["model"]
    print(f"model 2028 (ruling 2026-12-19): LQ {m['lq']}, T {[round(x, 1) for x in m['hard_ops']]}, "
          f"with the PREPARE pair {[round(x, 1) for x in m['hard_ops_block_encoding']]}, "
          f"Toffoli erasure {[round(x, 1) for x in m['hard_ops_toffoli_erasure']]}")
    for name, section, model_key in (("hadamard_shot", res["without_prepare_dagger"]["circuit"], "hadamard_shot"),
                                     ("block_encoding_shot", res["circuit"], "block_encoding_shot")):
        print(f"\n=== {name}: circuit "
              f"{'without PREPARE^dagger' if name == 'hadamard_shot' else 'as exported (PREPARE pair)'} "
              f"beside the model's {model_key} ===")
        for key, w in section.items():
            d = key[1:].split("_")[0]
            suffix = "" if key.endswith("measured") else "_toffoli_erasure"
            mm = m["by_d"][d][model_key + suffix]
            rat = res["ratios_circuit_over_model"][name][key]
            print(f"\n{key}: {w['logical_qubits']} qubits, {w['n_toffoli']} Toffoli, {w['n_rot']} rz, "
                  f"{w['n_t_fixed']} T, c_T {w['c_t']:.3f}, T total {w['t_total']:.1f}, T-depth {w['t_depth']:.1f}")
            print(f"  model: {mm['n_toffoli']} Toffoli, {mm['n_rot']} rot, c_T {mm['c_t']:.3f}, T {mm['t_total']:.1f}, "
                  f"ratio {rat['t_total']:.4f}, T-depth compiled {mm['t_depth']['compiled']:.1f} "
                  f"ladder {mm['t_depth']['ladder']:.1f}")
            print(f"  {'line item':34s} {'circuit Tof':>11s} {'rot':>4s} {'T':>9s} | {'model Tof':>9s} {'rot':>4s} "
                  f"{'T':>9s} | ratio T")
            for item, it in mm["items"].items():
                g = w["groups"][item]
                rt = rat["items"][item]["t_total"]
                print(f"  {item:34s} {g['toffoli']:11d} {g['rot']:4d} {g['t_total']:9.1f} | {it['toffoli']:9d} "
                      f"{it['rot']:4d} {it['t_total']:9.1f} | {'' if rt is None else format(rt, '.4f')}")
    print("\nbefore the ruling, exported files over the model:",
          {k: {t: round(x, 3) for t, x in v.items()}
           for k, v in res["before_ruling_2026_12_19"]["ratios_exported_files_over_model"].items()})
    print("\nlargest D under the reference count:", res["largest_d_under_reference_count"])
    print("wrote counts.json")


if __name__ == "__main__":
    main()
