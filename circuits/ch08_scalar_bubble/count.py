"""Counts of the Ch. 8 scalar circuits, obtained by walking the gate lists of build.py, next to the line items
of the chapter model (estimates/ch08_baryogenesis.py).

    python circuits/ch08_scalar_bubble/count.py          # prints the tables and writes counts.json

Report convention (estimates/common.py, imported, not copied): 4 T per AND (toffoli_t, "and"; ruling 2026-12-20),
rotations at c_T = t_per_rotation(eps_rot_for(N_rot, EPS_SYN)) with N_rot the arbitrary rotations in one shot
of the complete circuit (all steps), T and Tdg one T each. Counts are per shot, serial, on one machine.
Logical qubits are the allocated register with its workspace. No synthesis ancilla is included.

The headline circuit is build.HEADLINE: measured uncompute, half angles in the diagonal layer of step 1, no
last centering layer. It assumes a field-basis readout (ruling of 2026-12-19). The first-order circuits keep
the variant names they had before that ruling.

T-depth: a Toffoli is one layer, a T gate one layer, a rotation c_T layers, each gate as soon as its qubits are
free (build.weighted_depth), with no limit on rotations in flight. A second figure caps the rotations in
flight (build.rotation_layers with a cap) and multiplies the layers by c_T, which is how the model's 2028
T-depth input was formed. Measurements and classically conditioned Clifford gates take no time in either.
Reaction depth (ruling 2026-12-20): the uncapped path with each mid-circuit measurement one layer.
`measurement_layers` is the number of measurement layers in sequence alone.
"""
from __future__ import annotations

import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(0, REPO)

import build as B  # noqa: E402
from estimates import ch08_baryogenesis as M  # noqa: E402
from estimates.common import EPS_SYN, eps_rot_for, t_per_rotation, toffoli_t  # noqa: E402

HEADLINE = "measure_second_order_readout_dropped"
VARIANTS = {
    "measure_second_order_readout_dropped": dict(
        cphase="measure", boundary="readout_dropped", product="second_order",
        note="headline (ruling of 2026-12-19). It assumes a field-basis readout: (K V)^(n-1) K V^(1/2), that is "
             "half angles in the diagonal layer of step 1, which gives second-order field probabilities, and no "
             "last centering layer. The model's QFT (one Toffoli per controlled phase, measured uncompute). The "
             "committed step file assembles to this circuit by manifest.json, full_circuits.headline"),
    "toffoli_second_order_readout_dropped": dict(
        cphase="toffoli", boundary="readout_dropped", product="second_order",
        note="the headline as a unitary gate list: the AND ancilla is uncomputed by a second Toffoli. "
             "manifest.json, full_circuits.headline of the _toffoli step file"),
    "measure_second_order_exact": dict(
        cphase="measure", boundary="exact", product="second_order",
        note="the headline with the last centering layer kept: the operator (K V)^(n-1) K V^(1/2) exactly"),
    "no_ancilla_second_order_readout_dropped": dict(
        cphase="no_ancilla", boundary="readout_dropped", product="second_order",
        note="the headline without ancillas: a controlled phase at distance >= 2 is three rotations"),
    "measure_exact": dict(cphase="measure", boundary="exact", product="first_order",
                          note="first order, last centering layer kept: the exact first-order product and the "
                               "headline until the ruling of 2026-12-19. manifest.json, full_circuits.exact"),
    "measure_readout_dropped": dict(cphase="measure", boundary="readout_dropped", product="first_order",
                                    note="first order, last centering layer dropped before a field-basis readout. "
                                         "Gate for gate the headline but for the angles of step 1"),
    "measure_explicit": dict(cphase="measure", boundary="explicit", product="first_order",
                             note="first order, both centering layers as their own gates: manifest.json, "
                                  "full_circuits.explicit"),
    "toffoli_exact": dict(cphase="toffoli", boundary="exact", product="first_order",
                          note="first order as a unitary gate list: the AND ancilla is uncomputed by a second "
                               "Toffoli"),
    "no_ancilla_exact": dict(cphase="no_ancilla", boundary="exact", product="first_order",
                             note="first order, no ancilla: a controlled phase at distance >= 2 is three rotations"),
}
EARLY_VARIANTS = (HEADLINE, "toffoli_second_order_readout_dropped", "measure_exact", "measure_readout_dropped")
DEPTH_CAPS = (10, 29, 30)     # 10 factories of the report baseline; A = 29-30 of the model's depth input
MODEL_TERMS = {               # model primitive -> (blocks, what is counted)
    "scalar_onsite_polynomial": (("onsite",), "rot"),
    "scalar_gradient_links": (("link",), "rot"),
    "scalar_kinetic_pi2_zz": (("pi2",), "rot"),
    "scalar_qft_controlled_phase": (("qft_inv", "qft"), "rot"),
    "scalar_qft_exact": (("qft_inv", "qft"), "t_exact"),
}


def report_t(n_toffoli: float, n_rot: float, n_t: float, c_t: float) -> float:
    return toffoli_t(n_toffoli, "and") + n_t + n_rot * c_t


def build_variant(inst: B.Instance, vname: str) -> B.Circuit:
    v = VARIANTS[vname]
    return B.build_circuit(inst, v["cphase"], v["boundary"], product=v["product"])


def model_values() -> dict:
    """The model's line items for the three instances, each from the model code."""
    a = M.Assumptions()
    r = M.model(a, "2028")
    it = r.intermediates
    rows = {label: (lq, t) for label, lq, t, _ in M.INSTANCE_ROWS(a, "2028", r)}
    # the N_phi = 4 family row left INSTANCE_ROWS on 2026-12-19. Its model values are the superseded records.
    rows["superseded_family_8x8_nphi4"] = ((it["superseded_family_8x8_nphi4_lq"],) * 2,
                                           (it["superseded_family_8x8_nphi4_t_raw"],) * 2)
    spec = {
        "bubble_6x6_nphi16": dict(v=int(a.v_2028.lo), n_phi=int(a.n_phi.lo), steps=int(a.n_trot_2028.lo),
                                  row=r"scalar bubble $6^2$"),
        "family_8x8_nphi4": dict(v=int(a.v_family.lo), n_phi=int(a.n_phi_small.lo), steps=int(a.n_trot_family.lo),
                                 row="superseded_family_8x8_nphi4"),
        "family_8x8_nphi16": dict(v=int(a.v_family.lo), n_phi=int(a.n_phi.lo), steps=int(a.n_trot_family.lo),
                                  row=r"family $8^2$, $N_\phi{=}16$"),
        "family_8x8_nphi8": dict(v=int(a.v_family.lo), n_phi=int(a.n_phi_family.lo), steps=int(a.n_trot_family.lo),
                                 row=r"family $8^2$, $N_\phi{=}8$"),
    }
    out = dict(source="estimates/ch08_baryogenesis.py: price_instance(Assumptions(), V, steps, N_phi, 0, 2), "
                      "model(a, '2028').intermediates, INSTANCE_ROWS(a, '2028', r)",
               n_anc=int(a.n_anc_2028.lo), n_anc_note=a.n_anc_2028.note, dt_mphi=float(a.dt.lo),
               a_mphi=float(a.a_mphi.lo), links_per_site=int(a.links_per_site.lo),
               bounce_action_implied_2028=it["bounce_action_implied_2028"],
               slope_early_steps=int(it["slope_early_steps"]), slope_t_early=it["slope_t_early"],
               shots_per_time=it["slope_shots_per_time"], instances={})
    for name, s in spec.items():
        p = M.price_instance(a, s["v"], s["steps"], s["n_phi"], 0, 2)
        lq, t = rows[s["row"]]
        n_q = p["n_q"]
        system = s["v"] * M.qubits_per_site(s["n_phi"], 0)
        ss = p["site_steps"]
        terms = {f"scalar_{k}": v * ss for k, v in M.scalar_counts(n_q, out["links_per_site"],
                                                                 toffoli_t(1, "and"))["rot"].items()}
        terms["scalar_qft_exact"] = p["t_exact_scalar"] * ss
        m = dict(v=s["v"], n_phi=s["n_phi"], n_q=n_q, steps=s["steps"], site_steps=ss, row=s["row"],
                 lq=int(lq[0]), system_qubits=system, n_anc=out["n_anc"],
                 rot_per_site_step=p["n_rot_site_step"], t_exact_per_site_step=p["t_exact_scalar"],
                 terms=terms, n_rot=p["n_rot_shot"], n_t_exact=p["t_exact_scalar"] * ss,
                 eps_rot=p["eps_rot"], c_rot=p["t_rot"], c_t_site_step=p["c_t"], t_total=p["t_raw"],
                 t_total_row=float(t[0]))
        if name == "bubble_6x6_nphi16":
            m["t_depth"] = list(it["t_depth_scaled"])
            m["t_depth_source"] = ("Assumptions.t_depth_2028, the range derived in applications/ch08_baryogenesis/"
                                   "tdepth/derive_tdepth.py (card R4-ch08-N02-F, 2026-12-22). Was 29,700 to 38,500 "
                                   "from factory.json ch08 run 1, a file that is not in the repository")
        out["instances"][name] = m
    return out


def walk(c: B.Circuit, inst: B.Instance, with_depth: bool = True) -> dict:
    """Everything counted from one gate list."""
    tot = B.count_gates(c)
    blocks = B.count_by_block(c)
    eps = eps_rot_for(tot["rot"], EPS_SYN)
    c_rot = t_per_rotation(eps)
    per = {}
    for name, b in blocks.items():
        per[name] = dict(calls=b["calls"], n_toffoli=b["toffoli"], n_rot=b["rot"], n_t_fixed=b["t"],
                         clifford=b["clifford"], measure=b["measure"],
                         t=report_t(b["toffoli"], b["rot"], b["t"], c_rot))
    t_total = report_t(tot["toffoli"], tot["rot"], tot["t"], c_rot)
    assert abs(sum(b["t"] for b in per.values()) - t_total) < 1e-6 * t_total
    out = dict(qubits_declared=c.n_qubits, logical_qubits=B.used_qubits(c), data_qubits=inst.n_data,
               workspace_qubits=B.used_qubits(c) - inst.n_data, classical_bits=c.n_clbits, n_gates=len(c),
               n_toffoli=tot["toffoli"], n_rot=tot["rot"], n_t_fixed=tot["t"], n_clifford=tot["clifford"],
               n_cx=tot["cx"], n_measure=tot["measure"], n_conditioned=tot["conditioned"],
               eps_rot=eps, c_rot=c_rot, t_total=t_total,
               t_per_site_step=t_total / (inst.V * inst.n_steps), blocks=per)
    if with_depth:
        layers = B.rotation_layers(c)
        out["t_depth"] = B.weighted_depth(c, 1.0, 1.0, c_rot)
        out["reaction_depth"] = B.weighted_depth(c, 1.0, 1.0, c_rot, w_measure=1.0)
        out["measurement_layers"] = B.weighted_depth(c, 0.0, 0.0, 0.0, w_measure=1.0)
        out["rotation_layers"] = layers
        out["rotation_layers_width_capped"] = {str(k): B.rotation_layers(c, k) for k in DEPTH_CAPS}
        out["t_depth_width_capped_estimate"] = {k: v * c_rot for k, v in
                                                out["rotation_layers_width_capped"].items()}
    return out


def line_items(w: dict, m: dict) -> list:
    """Circuit count next to the model line item, with the ratio (None where the model has 0)."""
    bl = w["blocks"]

    def term(blocks, what):
        if what == "rot":
            return sum(bl[b]["n_rot"] for b in blocks if b in bl)
        return sum(toffoli_t(bl[b]["n_toffoli"], "and") + bl[b]["n_t_fixed"] for b in blocks if b in bl)

    rows = [("logical qubits", w["logical_qubits"], m["lq"],
             "INSTANCE_ROWS lq = system + n_anc_2028. Where the circuit has workspace it allocates the model's "
             "n_anc_2028, so an equal count is by allocation and not a derived agreement (see workspace_sweep)"),
            ("field-register qubits", w["data_qubits"], m["system_qubits"], "V x qubits_per_site")]
    for prim, (blocks, what) in MODEL_TERMS.items():
        unit = "rotations" if what == "rot" else "T (4 per AND + T gates)"
        rows.append((f"{prim}: {unit}", term(blocks, what), m["terms"][prim], f"price_instance primitive {prim}"))
    cen = bl.get("centering_out", dict(n_rot=0, n_t_fixed=0))
    cin = bl.get("centering_in", dict(n_rot=0, n_t_fixed=0))
    rows += [
        ("last centering layer: rotations", cen["n_rot"], 0, "not a model line item"),
        ("last centering layer: T gates", cen["n_t_fixed"], 0, "not a model line item"),
        ("first centering layer as its own gates: rotations", cin["n_rot"], 0, "not a model line item"),
        ("first centering layer as its own gates: T gates", cin["n_t_fixed"], 0, "not a model line item"),
        ("N_rot (arbitrary rotations)", w["n_rot"], m["n_rot"], "price_instance n_rot_shot"),
        ("N_Toffoli", w["n_toffoli"], None, "the model reports T, not Toffolis"),
        ("N_T_fixed (t and tdg gates)", w["n_t_fixed"], None, "the model reports exact T including Toffolis"),
        ("exact T (4 per AND + T gates)", toffoli_t(w["n_toffoli"], "and") + w["n_t_fixed"],
         m["n_t_exact"], "price_instance t_exact_scalar x site-steps"),
        ("eps_rot", w["eps_rot"], m["eps_rot"], "price_instance eps_rot"),
        ("T per rotation", w["c_rot"], m["c_rot"], "price_instance t_rot"),
        ("T per site-step", w["t_per_site_step"], m["c_t_site_step"], "price_instance c_t"),
        ("T total", w["t_total"], m["t_total"], "price_instance t_raw = INSTANCE_ROWS hard_ops"),
    ]
    return [dict(item=n, circuit=c, model=mv, ratio=(c / mv if mv else None), model_source=src)
            for n, c, mv, src in rows]


def main() -> dict:
    model = model_values()
    out = dict(
        headline=dict(variant=HEADLINE, **B.HEADLINE,
                      assumption="The readout is in the field basis. Under that assumption the diagonal layer "
                                 "of step 1 has half angles, which gives second-order field probabilities, and "
                                 "the last centering layer is omitted (ruling of 2026-12-19)."),
        convention=dict(t_per_toffoli=toffoli_t(1, "and"), eps_syn=EPS_SYN,
                        c_rot="estimates.common.t_per_rotation(eps_rot_for(N_rot, EPS_SYN)), N_rot of the "
                              "complete circuit",
                        t_depth="Toffoli 1 layer, T 1 layer, rotation c_rot layers, ASAP on the circuit's qubits, "
                                "no limit on rotations in flight",
                        counts="per shot, serial, one machine"),
        stand_ins=dict(alpha=B.ALPHA_STAND_IN, lam_over_mphi=B.LAMBDA_STAND_IN,
                       note="The chapter fixes neither the couplings nor the field grid of the 2028 benchmark. "
                            "Counts do not depend on them unless an angle is a multiple of pi/4."),
        model=model, instances={})
    # the generator defaults must be the model's instances
    assert B.N_ANC_MODEL == model["n_anc"]
    assert B.EARLY_STEPS == {"bubble_6x6_nphi16": model["slope_early_steps"]}
    assert {k: VARIANTS[HEADLINE][k] for k in B.HEADLINE} == B.HEADLINE
    uniform_l3 = 6.2555654198068105          # bubble_results.json vacuum_2028, alpha = 0.5, L3 uniform
    with open(os.path.join(REPO, "applications", "ch08_baryogenesis", "bubble", "bubble_results.json")) as fh:
        rec = [r for r in json.load(fh)["vacuum_2028"] if abs(r["alpha"] - B.ALPHA_STAND_IN) < 1e-12][0]
    assert abs(rec["L3"]["uniform"] - uniform_l3) < 1e-9
    action = uniform_l3 * B.ALPHA_STAND_IN / (2.0 * B.LAMBDA_STAND_IN)
    assert abs(action / model["bounce_action_implied_2028"] - 1.0) < 0.01
    out["stand_ins"]["uniform_path_action"] = action
    out["stand_ins"]["model_bounce_action_implied_2028"] = model["bounce_action_implied_2028"]

    for name, inst in B.BENCHMARKS.items():
        m = model["instances"][name]
        assert (inst.V, inst.K, inst.n_steps) == (m["v"], m["n_phi"], m["steps"])
        assert (inst.a_mphi, inst.dt_mphi) == (model["a_mphi"], model["dt_mphi"])
        d = B.digitization(inst)
        assert d.coordination == 2 * model["links_per_site"]
        rec = dict(dims=list(inst.dims), n_q=inst.n_q, n_phi=inst.K, n_steps=inst.n_steps,
                   digitization=dict(tau=d.tau, field_scale=d.s, phi_true=d.phi_true, sigma_phi=d.sigma_phi,
                                     sigma_pi=d.sigma_pi, n_sigma=d.n_sigma, dphi=d.dphi, dpi=d.dpi, phi_c=d.phi_c,
                                     omega_max_dt=math.sqrt(d.h ** 2 + 4 * len(inst.dims)) * d.tau),
                   variants={})
        for vname, v in VARIANTS.items():
            if inst.n_q < 3 and v["cphase"] != "measure":
                continue                  # no ancilla at n_q = 2: the three QFT modes are one gate list
            c = build_variant(inst, vname)
            w = walk(c, inst)
            w["note"] = v["note"]
            w.update(cphase=v["cphase"], boundary=v["boundary"], product=v["product"])
            w["line_items"] = line_items(w, m)
            w["line_items_differing_from_model"] = [r["item"] for r in w["line_items"] if r["model"] is not None and (
                r["circuit"] != r["model"] if r["model"] == 0 else abs(r["ratio"] - 1.0) > 1e-12)]
            w["t_total_over_model"] = w["t_total"] / m["t_total"]
            w["t_total_at_model_c_rot"] = report_t(w["n_toffoli"], w["n_rot"], w["n_t_fixed"], m["c_rot"])
            if "t_depth" in m:
                w["t_depth_over_model"] = [w["t_depth"] / x for x in m["t_depth"]]
            rec["variants"][vname] = w
        # the early-time circuit of the slope measurement (2028 benchmark only)
        if name == "bubble_6x6_nphi16":
            early = B.replace(inst, n_steps=model["slope_early_steps"])
            rec["early_time_circuit"] = dict(n_steps=early.n_steps, model_t_total=model["slope_t_early"],
                                             model_source="model(a, '2028').intermediates['slope_t_early']")
            for vname in EARLY_VARIANTS:
                w = walk(build_variant(early, vname), early, with_depth=False)
                rec["early_time_circuit"][vname] = dict(
                    n_gates=w["n_gates"], n_toffoli=w["n_toffoli"], n_rot=w["n_rot"], n_t_fixed=w["n_t_fixed"],
                    c_rot=w["c_rot"], t_total=w["t_total"], t_total_over_model=w["t_total"] / model["slope_t_early"])
            # the campaign of the slope measurement with the circuit counts at both times (serial, one machine)
            a = M.Assumptions()
            late, early_t = rec["variants"][HEADLINE]["t_total"], rec["early_time_circuit"][HEADLINE]["t_total"]
            wall = lambda t2, t1: model["shots_per_time"] * ((t2 + t1) * float(a.t_gate_s.lo)
                                                            + 2 * float(a.shot_overhead_s.lo))
            rec["early_time_circuit"]["campaign_seconds"] = dict(
                circuit=wall(late, early_t), model=wall(m["t_total"], model["slope_t_early"]),
                source="slope_shots_per_time x ((T late + T early) x t_gate_s + 2 x shot_overhead_s)")
        # one step: the exported unit
        for mode in B.exported_modes(inst):
            u = B.build_step_unit(inst, mode)
            g = B.count_gates(u)
            rec.setdefault("one_step_unit", {})[mode] = dict(
                file=B.step_file(inst, mode), n_gates=len(u), n_toffoli=g["toffoli"], n_rot=g["rot"],
                n_t_fixed=g["t"], n_measure=g["measure"], qubits=u.n_qubits,
                per_site=dict(n_toffoli=g["toffoli"] / inst.V, n_rot=g["rot"] / inst.V, n_t_fixed=g["t"] / inst.V))
        # workspace sweep of the headline (depth only moves). 1 is the minimum, V is one ancilla per site
        if inst.n_q >= 3:
            rec["workspace_sweep"] = {}
            for nw in (1, 10, B.N_ANC_MODEL, inst.V):
                c = build_variant(B.replace(inst, n_workspace=nw), HEADLINE)
                w = walk(c, inst)
                rec["workspace_sweep"][str(nw)] = dict(
                    logical_qubits=w["logical_qubits"], t_total=w["t_total"], t_depth=w["t_depth"],
                    reaction_depth=w["reaction_depth"], measurement_layers=w["measurement_layers"],
                    rotation_layers=w["rotation_layers"],
                    rotation_layers_width_capped=w["rotation_layers_width_capped"],
                    t_depth_width_capped_estimate=w["t_depth_width_capped_estimate"])
        out["instances"][name] = rec
    with open(os.path.join(HERE, "counts.json"), "w") as fh:
        json.dump(out, fh, indent=1, default=float)
        fh.write("\n")
    return out


def _fmt(x):
    if x is None:
        return "-"
    if isinstance(x, float) and x != int(x):
        return f"{x:.5g}"
    return f"{int(x)}"


if __name__ == "__main__":
    o = main()
    for name, rec in o["instances"].items():
        m = o["model"]["instances"][name]
        print(f"\n{name}: {rec['dims']} lattice, N_phi = {rec['n_phi']}, {rec['n_steps']} steps")
        for vname, w in rec["variants"].items():
            print(f"  [{vname}] LQ {w['logical_qubits']}  Tof {w['n_toffoli']}  rot {w['n_rot']}  T {w['n_t_fixed']}  "
                  f"c_rot {w['c_rot']:.3f}  T total {w['t_total']:.6g}  (model {m['t_total']:.6g}, ratio "
                  f"{w['t_total_over_model']:.4f})  T-depth {w['t_depth']:.5g}  capped "
                  + ", ".join(f"{k}: {v:.4g}" for k, v in w["t_depth_width_capped_estimate"].items()))
        print(f"  {'line item (headline)':58s}{'circuit':>12s}{'model':>12s}{'ratio':>8s}")
        for row in rec["variants"][HEADLINE]["line_items"]:
            print(f"  {row['item']:58s}{_fmt(row['circuit']):>12s}{_fmt(row['model']):>12s}{_fmt(row['ratio']):>8s}")
        if "early_time_circuit" in rec:
            e = rec["early_time_circuit"]
            print(f"  early-time circuit, {e['n_steps']} steps: T total {e[HEADLINE]['t_total']:.6g} "
                  f"(model {e['model_t_total']:.6g}, ratio {e[HEADLINE]['t_total_over_model']:.4f}); "
                  f"first order with the last centering layer {e['measure_exact']['t_total']:.6g}; campaign "
                  f"{e['campaign_seconds']['circuit']:.6g} s (model {e['campaign_seconds']['model']:.6g} s)")
        if "workspace_sweep" in rec:
            for nw, w in rec["workspace_sweep"].items():
                print(f"  workspace {nw:>3s}: LQ {w['logical_qubits']}  T-depth {w['t_depth']:.5g}  capped "
                      + ", ".join(f"{k}: {v:.4g}" for k, v in w["t_depth_width_capped_estimate"].items()))
