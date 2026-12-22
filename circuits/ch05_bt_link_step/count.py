"""Counts of the 2T link-step circuits, obtained by walking the circuit objects of build.py, next to the
line items of the chapter model (estimates/ch05_qgp_transport.py and estimates/groups.py).

    python circuits/ch05_bt_link_step/count.py          # prints the tables and writes counts.json

Report convention (estimates/common.py, imported, not copied; ruling H. Lamm 2026-12-20): every Toffoli is a
temporary AND at 4 T (toffoli_t, "and"). A ccx into a workspace qubit in |0> computes an AND; the ccx that returns
that qubit to |0> is its uncompute, done by measurement and a classically controlled CZ at 0 T. A ccx onto a link
qubit is in place: AND into an idle workspace qubit (the 16 electric workspace qubits are free during the magnetic
layer), CNOT onto the link qubit, measured erase, 4 T. The QASM keeps ccx. Rotations at c_T = t_per_rotation(eps_rot)
with eps_rot = eps_rot_for(N_rot), eps_syn = 1e-2 per shot.
T-depth convention: the chapter model's (ch05 SCHED comment): a Toffoli is one layer, a T gate one layer,
a synthesized rotation c_T layers, scheduled as soon as its qubits are free; a measured AND uncompute is no T layer.
Reaction depth (ruling 2026-12-20): the same path with each measurement layer (AND uncompute, erase of an in-place
AND, which holds the two controls for the CZ fix-up) one more layer. t_depth_unitary_uncompute is the walk before
the ruling (every ccx one layer, build.weighted_depth), kept as the record the model scales from.
"""
from __future__ import annotations

import dataclasses
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(0, REPO)

import build as B  # noqa: E402
from estimates import ch05_qgp_transport as M  # noqa: E402
from estimates.common import EPS_SYN, Stated, eps_rot_for, t_per_rotation, toffoli_t  # noqa: E402
from estimates.groups import GROUPS, PRIMCOST  # noqa: E402

MAGNETIC_BLOCKS = ("U_inv", "U_mul", "U_Tr")
ELECTRIC_BLOCKS = ("U_F", "U_phase")
# Card R4-ch05-N06 (2026-12-21, files rebuilt 2026-12-22): the chapter model counts the second-order step (n electric
# and n + 1 magnetic layers), and the stored benchmark files are those circuits (build.BENCHMARK["order"] = 2). The
# comparison columns take the model at its default Assumptions. The first-order circuits are not stored. They are
# walked under the key first_order and set beside the model at trotter_order_2028 = 1.
ORDER1 = Stated(1, "circuits/ch05_bt_link_step/count.py", "first-order step, counts.json first_order")
FIRST_ORDER_NOTE = (
    "First-order circuits (one electric and one magnetic layer per step), build.benchmark_circuit(tier, order=1). "
    "They are not stored as files. The model returns their count at trotter_order_2028 = 1. Read from here: "
    "erasure_on_path_packed_2028 and erasure_on_path_serial_2028 of Chs. 5 and 6 (first.erasures_on_path), and "
    "CIRCUIT_DEPTH_RATIO_ORDER1_2028 and CIRCUIT_ASAP_T_DEPTH_ORDER1_2028 of the Ch. 5 model")


TOFFOLI_CONVENTION = "and"


def report_t(n_toffoli: float, n_rot: float, n_t: float, c_t: float, n_and_uncompute: float = 0.0) -> float:
    """T of a block: the Toffolis less the measured AND uncomputes at 4 T, the fixed T, the rotations at c_T."""
    return toffoli_t(n_toffoli - n_and_uncompute, TOFFOLI_CONVENTION) + n_t + n_rot * c_t


def and_roles(qc) -> list:
    """Role of each instruction: None (not a ccx), 'in_place' (target a link qubit), 'compute' (target a workspace
    qubit in |0>) or 'uncompute' (the ccx that returns that workspace qubit to |0>). Each workspace target alternates
    compute / uncompute, which the circuit's blocks obey (u_fourier's flag, u_phase's two flags)."""
    n_data = B.LINK_QUBITS * qc.metadata["n_links"] if "n_links" in qc.metadata else qc.num_qubits
    idx = {q: i for i, q in enumerate(qc.qubits)}
    live, roles = set(), []
    for inst in qc.data:
        if inst.operation.name not in B.TOFFOLI_GATES:
            roles.append(None)
            continue
        tgt = idx[inst.qubits[2]]
        if tgt < n_data:
            roles.append("in_place")
        elif tgt in live:
            live.discard(tgt)
            roles.append("uncompute")
        else:
            live.add(tgt)
            roles.append("compute")
    if live:
        raise ValueError(f"workspace qubits left computed: {sorted(live)}")
    return roles


def reaction_walk(qc, c_t: float, w_measure: float) -> float:
    """Longest path, ASAP on the circuit's qubits: T and Toffoli/AND 1 layer, rotation c_T, Clifford 0; a measured
    AND uncompute w_measure on its qubits; an in-place AND 1 layer, then its erase w_measure on the two controls."""
    roles = and_roles(qc)
    w = {"clifford": 0.0, "t": 1.0, "toffoli": 1.0, "rot": c_t}
    free = [0.0] * qc.num_qubits
    idx = {q: i for i, q in enumerate(qc.qubits)}
    for inst, role in zip(qc.data, roles):
        qs = [idx[q] for q in inst.qubits]
        start = max(free[q] for q in qs)
        if role == "uncompute":
            end = start + w_measure
        else:
            end = start + w[B.classify(inst)]
        for q in qs:
            free[q] = end
        if role == "in_place":
            for q in qs[:2]:
                free[q] = end + w_measure
    return max(free)


def erasure_walk(qc, c_t: float, w_in_place: float, w_uncompute: float, serial: bool,
                 in_place_layers: bool = False) -> float:
    """reaction_walk with the two kinds of measurement weighted apart (w_in_place for the erase of an in-place AND,
    w_uncompute for a measured AND uncompute). serial=True runs one non-Clifford gate at a time (T, AND, rotation),
    the serial chains of the 2033 high schedules; a measurement does not wait for that queue. in_place_layers=True
    returns instead the number of in-place AND layers on the longest path (every other gate weight 0)."""
    roles = and_roles(qc)
    w = {"clifford": 0.0, "t": 1.0, "toffoli": 1.0, "rot": c_t}
    free = [0.0] * qc.num_qubits
    idx = {q: i for i, q in enumerate(qc.qubits)}
    queue = 0.0
    for inst, role in zip(qc.data, roles):
        qs = [idx[q] for q in inst.qubits]
        start = max(free[q] for q in qs)
        kind = B.classify(inst)
        gated = serial and kind in ("t", "toffoli", "rot") and role != "uncompute"
        if gated:
            start = max(start, queue)
        if in_place_layers:
            end = start + (1.0 if role == "in_place" else 0.0)
        elif role == "uncompute":
            end = start + w_uncompute
        else:
            end = start + w[kind]
        if gated:
            queue = end
        for q in qs:
            free[q] = end
        if role == "in_place" and not in_place_layers:
            for q in qs[:2]:
                free[q] = end + w_in_place
    return max(free + [queue])


def erasures_on_path(qc) -> dict:
    """How many of the circuit's measurements lie on its longest path, by kind, with rotations at weight 0 (no
    erase is hidden behind a rotation). asap: the circuit's own schedule; serial: one non-Clifford gate at a time.
    The 2033 schedules of Chs. 5 and 6 take their in-place fractions from here (ruling 2026-12-20)."""
    roles = and_roles(qc)
    n_ip, n_unc = roles.count("in_place"), roles.count("uncompute")
    out = dict(n_in_place=n_ip, n_uncompute=n_unc)
    for sched, ser in (("asap", False), ("serial", True)):
        base = erasure_walk(qc, 0.0, 0.0, 0.0, ser)
        ip = erasure_walk(qc, 0.0, 1.0, 0.0, ser) - base
        unc = erasure_walk(qc, 0.0, 0.0, 1.0, ser) - base
        layers = erasure_walk(qc, 0.0, 0.0, 0.0, ser, in_place_layers=True)
        out[sched] = dict(in_place_on_path=ip, uncompute_on_path=unc, in_place_layers=layers,
                          in_place_per_layer=ip / layers, in_place_per_and=ip / n_ip,
                          uncompute_per_uncompute=unc / n_unc)
    return out


def uncompute_by_block(qc) -> dict:
    roles = and_roles(qc)
    out = {}
    for name, a, b in qc.metadata["blocks"]:
        out[name] = out.get(name, 0) + sum(1 for r in roles[a:b] if r == "uncompute")
    return out


def circuit_row(qc, n_links: int, steps: int) -> dict:
    """Everything counted from one circuit object. A link-step is one electric layer and one magnetic layer on one
    link, as in the model. A second-order circuit of n steps holds n electric and n + 1 magnetic layers, so each
    per link-step entry divides a term by its own number of layers."""
    mag_layers = steps + (1 if qc.metadata.get("order", 1) == 2 else 0)
    layers = {**{k: mag_layers for k in MAGNETIC_BLOCKS}, **{k: steps for k in ELECTRIC_BLOCKS}}
    tot = B.count_gates(qc)
    blocks = B.count_by_block(qc)
    unc = uncompute_by_block(qc)
    roles = and_roles(qc)
    n_unc = sum(unc.values())
    eps = eps_rot_for(tot["rot"], EPS_SYN)
    c_t = t_per_rotation(eps)
    per = {}
    for name, c in blocks.items():
        per[name] = dict(calls=c["calls"], n_toffoli=c["toffoli"], n_and_uncompute=unc.get(name, 0),
                         n_rot=c["rot"], n_t_fixed=c["t"],
                         clifford=c["clifford"],
                         per_call=dict(n_toffoli=c["toffoli"] / c["calls"], n_rot=c["rot"] / c["calls"],
                                       n_t_fixed=c["t"] / c["calls"],
                                       n_and_uncompute=unc.get(name, 0) / c["calls"]),
                         calls_per_link_step=c["calls"] / (n_links * layers[name]),
                         t=report_t(c["toffoli"], c["rot"], c["t"], c_t, unc.get(name, 0)))
    t_total = report_t(tot["toffoli"], tot["rot"], tot["t"], c_t, n_unc)
    mag = sum(per[b]["t"] for b in MAGNETIC_BLOCKS)
    ele = sum(per[b]["t"] for b in ELECTRIC_BLOCKS)
    assert abs(mag + ele - t_total) < 1e-6 * t_total

    def per_link_step(key: str) -> float:
        return sum(blocks[k][key] / (n_links * layers[k]) for k in blocks)

    return dict(
        qubits_declared=qc.num_qubits, logical_qubits=B.used_qubits(qc),
        data_qubits=B.LINK_QUBITS * n_links, ancilla_qubits=B.used_qubits(qc) - B.LINK_QUBITS * n_links,
        n_links=n_links, steps=steps, order=qc.metadata.get("order", 1), electric_layers=steps,
        magnetic_layers=mag_layers, n_gates=len(qc.data),
        n_toffoli=tot["toffoli"], n_rot=tot["rot"], n_t_fixed=tot["t"], n_clifford=tot["clifford"],
        eps_rot=eps, c_t=c_t, t_total=t_total,
        t_per_link_step=mag / (n_links * mag_layers) + ele / (n_links * steps),
        t_magnetic_per_link_step=mag / (n_links * mag_layers),
        t_electric_per_link_step=ele / (n_links * steps),
        n_toffoli_per_link_step=per_link_step("toffoli"),
        n_rot_per_link_step=per_link_step("rot"),
        n_t_fixed_per_link_step=per_link_step("t"),
        n_and_uncompute=n_unc, n_in_place=sum(1 for r in roles if r == "in_place"),
        n_and_compute=sum(1 for r in roles if r == "compute"),
        t_depth=reaction_walk(qc, c_t, 0.0),
        reaction_depth=reaction_walk(qc, c_t, 1.0),
        measurement_layers_alone=reaction_walk(qc, 0.0, 1.0) - reaction_walk(qc, 0.0, 0.0),
        erasures_on_path=erasures_on_path(qc),
        t_depth_unitary_uncompute=B.weighted_depth(qc, 1.0, 1.0, c_t),
        non_clifford_layers_unit_rotation=B.weighted_depth(qc, 1.0, 1.0, 1.0),
        blocks=per,
    )


def measured_row(qc, unitary_row: dict, model_tier: dict | None, model_ands: float | None) -> dict:
    """Counts of the measured file of a circuit (build.measured_qasm), read back from its OpenQASM text with
    qac/logical.py (the second reading of the circuit files). Every ccx of the file is an AND into a clean
    workspace qubit at 4 T, and each is erased by one measurement with feed-forward. Next to the model's line
    items of the headline model (estimates/ch05_qgp_transport.py at its default counting, the circuit) when
    `model_tier` is given, and to the walk of the unitary file (the record of the reaction depth)."""
    sys.path.append(os.path.dirname(HERE))
    import measured_erasure as me
    from qac.logical import parse
    text, rec = B.measured_qasm(qc)
    n, ops = parse(text)
    c = me.counts(ops)
    eps = eps_rot_for(c["n_rot"], EPS_SYN)
    c_t = t_per_rotation(eps)
    t = toffoli_t(c["n_toffoli"], TOFFOLI_CONVENTION) + c["n_rot"] * c_t + c["n_t_fixed"]
    row = dict(rewritten=rec, logical_qubits=c["qubits_touched"], qubits_declared=n, **c, eps_rot=eps, c_t=c_t,
               t_total=t, t_depth=me.walk(ops, n, c_t, 0.0), reaction_depth=me.walk(ops, n, c_t, 1.0),
               measurement_layers_alone=me.walk(ops, n, 0.0, 1.0, w_t=0.0),
               t_total_tool_fold_unitary_file=toffoli_t(unitary_row["n_toffoli"], TOFFOLI_CONVENTION)
               + unitary_row["n_rot"] * c_t + unitary_row["n_t_fixed"])
    ref = dict(t_depth=(unitary_row["t_depth"], "count.py reaction_walk of the unitary file, w_measure 0"),
               reaction_depth=(unitary_row["reaction_depth"], "count.py reaction_walk of the unitary file, w_measure 1"),
               logical_qubits=(unitary_row["logical_qubits"], "qubits of the unitary file"))
    if model_tier is not None:
        ref.update(
            and_gates=(model_ands, "CIRCUIT_2028 Toffolis less CIRCUIT_AND_UNCOMPUTE_2028, per link and layer, x "
                       "links x layers (steps electric, steps + extra_magnetic_layers_2028 magnetic)"),
            measured_erasures=(model_ands, "one per AND (ruling 2026-12-20)"),
            n_rot=model_tier["n_rot"], t_total=model_tier["t_total"])
    circ = dict(and_gates=c["n_toffoli"], measured_erasures=c["n_measure_feed_forward"], n_rot=c["n_rot"],
                t_total=t, t_depth=row["t_depth"], reaction_depth=row["reaction_depth"],
                logical_qubits=c["qubits_touched"])
    row["comparison"] = {k: dict(circuit=circ[k], reference=v[0], ratio=ratio(circ[k], v[0]), source=v[1])
                         for k, v in ref.items()}
    return row


def model_values() -> dict:
    """The chapter model's line items, each from a named function or record of the model code. Since card
    CIRC1118-2 the model's 2028 headline is this circuit's count, so the comparison column is the model's count
    from the papers' gate tables (counting_2028 = "tables"), the record the model keeps. Both hold the second-order
    step: `steps` electric layers and `steps` + 1 magnetic layers."""
    a = dataclasses.replace(M.Assumptions(), counting_2028=Stated("tables", "circuits/ch05_bt_link_step/count.py",
                                                                  "the papers' gate tables, for comparison"))
    gk = a.group_2028.value
    L, d = int(a.L_2028.lo), int(a.dim_2028.lo)
    prim = GROUPS[gk].primitives
    mult = {p: PRIMCOST[a.hamiltonian.value][p](d) for p in ("U_mul", "U_inv", "U_Tr", "U_F")}
    r = M.model(a, "2028")
    it = r.intermediates
    out = dict(
        source="estimates/ch05_qgp_transport.py at counting_2028 = 'tables' (Assumptions, evolution_2028, "
               "shot_depth_2028, model(a,'2028').intermediates) and estimates/groups.py (GROUPS['2T'].primitives, "
               "PRIMCOST['KS'])",
        trotter_order=int(a.trotter_order_2028.lo), L=L, dim=d, n_links=M.n_links(L, d), n_plaquettes=M.n_plaquettes(L, d),
        dt_first_fm=a.dt_first_2028_fm.lo, dt_full_fm=a.dt_over_at_2028.lo * a.a_t_fm.lo, a_s_fm=a.a_s_fm.lo,
        lq=list(r.lq), gauge_qubits=it["gauge_qubits_2028"], workspace=it["workspace_2028"],
        hadamard_ancilla=list(a.anc_2028.value),
        primitives={p: dict(n_toffoli=prim[k].toffoli, n_rot=prim[k].n_rot, ancilla=prim[k].ancilla,
                            calls_per_link_step=mult[p], src=prim[k].src)
                    for p, k in (("U_mul", "U_mul"), ("U_inv", "U_inv"), ("U_Tr", "U_Tr"), ("U_F", "U_FFT"))},
        n_rot_per_link_step=it["n_rot_per_link_step_2028"],
        box_t_per_rotation=it["t_per_rotation_report"],
        box_magnetic_t_per_link_step=it["magnetic_t_per_link_step_2028"],
        box_electric_t_per_link_step=it["electric_t_per_link_step_2028"],
        box_t_per_link_step=it["t_per_link_step_2028"],
    )
    out["n_toffoli_per_link_step"] = sum(mult[p] * out["primitives"][p]["n_toffoli"] for p in mult)
    magnetic_toffoli = sum(mult[p] * out["primitives"][p]["n_toffoli"] for p in MAGNETIC_BLOCKS)
    for tier, steps in (("first", int(a.first_result_steps_2028.lo)), ("full", int(a.trotter_steps_2028.lo))):
        e = M.evolution_2028(a, steps)
        pc = e["pc"]
        x = e["extra_magnetic"]                         # 1: the extra magnetic layer of the second-order shot
        depth = M.shot_depth_2028(a, steps, e["t_rot"])
        out[tier] = dict(steps=steps, magnetic_layers=steps + x, n_rot=e["n_rot"], eps_rot=e["eps"], c_t=e["t_rot"],
                         t_total=e["t"],
                         n_toffoli=e["links"] * (out["n_toffoli_per_link_step"] * steps + magnetic_toffoli * x),
                         t_per_link_step=pc["per_link"], t_magnetic_per_link_step=pc["magnetic_per_link"],
                         t_electric_per_link_step=pc["electric_per_link"],
                         t_depth_low=depth[0], t_depth_high=depth[1])
    return out


def model_ands(a, steps: int) -> float:
    """AND gates of a 2028 shot of `steps` steps in the model's circuit table: each block's Toffolis less its
    measured uncomputes, per link and layer, times links and layers."""
    e = M.evolution_2028(a, steps, "circuit")
    return sum(n * (pc.toffoli - M.CIRCUIT_AND_UNCOMPUTE_2028[k]) * e["links"]
               * (steps + (e["extra_magnetic"] if term == "magnetic" else 0))
               for k, (pc, n, term) in M.CIRCUIT_2028.items())


def ratio(x, y):
    return None if not y else x / y


def main(out_dir: str = HERE) -> dict:
    """Count everything and write counts.json into `out_dir` (this folder by default)."""
    model = model_values()
    b = B.BENCHMARK
    # the generator defaults must be the model's instance
    assert (b["L"], b["a_s_fm"], b["dt_first_fm"], b["n_workspace"]) == (
        model["L"], model["a_s_fm"], model["dt_first_fm"], model["workspace"])
    assert abs(b["dt_full_fm"] - model["dt_full_fm"]) < 1e-12
    assert (b["steps_first"], b["steps_full"]) == (model["first"]["steps"], model["full"]["steps"])
    assert b["order"] == model["trotter_order"] == 2
    n_links = model["n_links"]

    circuit = {}
    for tier in ("first", "full"):
        circuit[tier] = circuit_row(B.benchmark_circuit(tier), n_links, model[tier]["steps"])
    variants = {   # of the stored second-order circuits
        "first, uncompute=dagger": circuit_row(B.benchmark_circuit("first", uncompute="dagger"), n_links, 1),
        "first, 2 workspace qubits": circuit_row(B.benchmark_circuit("first", n_workspace=2), n_links, 1),
        "first, 64 workspace qubits": circuit_row(B.benchmark_circuit("first", n_workspace=64), n_links, 1),
        "full, uncompute=dagger": circuit_row(B.benchmark_circuit("full", uncompute="dagger"), n_links, 6),
    }
    te, tb = B.couplings(B.G2_PLACEHOLDER, b["dt_first_fm"] / b["a_s_fm"])
    plaq = circuit_row(B.single_plaquette_step(te, tb), 4, 1)

    # the circuit counted at the model's own T per rotation (isolates the gate counts from the tolerance)
    at_model_ct = {}
    for tier in ("first", "full"):
        c, ct = circuit[tier], model[tier]["c_t"]
        mag = sum(report_t(c["blocks"][k]["n_toffoli"], c["blocks"][k]["n_rot"], c["blocks"][k]["n_t_fixed"], ct,
                           c["blocks"][k]["n_and_uncompute"]) for k in MAGNETIC_BLOCKS)
        ele = sum(report_t(c["blocks"][k]["n_toffoli"], c["blocks"][k]["n_rot"], c["blocks"][k]["n_t_fixed"], ct,
                           c["blocks"][k]["n_and_uncompute"]) for k in ELECTRIC_BLOCKS)
        at_model_ct[tier] = dict(c_t=ct, t_total=mag + ele,
                                 t_magnetic_per_link_step=mag / (n_links * c["magnetic_layers"]),
                                 t_electric_per_link_step=ele / (n_links * c["electric_layers"]))

    ratios = {}
    for tier in ("first", "full"):
        c, m = circuit[tier], model[tier]
        ratios[tier] = dict(
            t_total=ratio(c["t_total"], m["t_total"]),
            t_per_link_step=ratio(c["t_per_link_step"], m["t_per_link_step"]),
            t_magnetic_per_link_step=ratio(c["t_magnetic_per_link_step"], m["t_magnetic_per_link_step"]),
            t_electric_per_link_step=ratio(c["t_electric_per_link_step"], m["t_electric_per_link_step"]),
            n_toffoli=ratio(c["n_toffoli"], m["n_toffoli"]),
            n_rot=ratio(c["n_rot"], m["n_rot"]),
            c_t=ratio(c["c_t"], m["c_t"]),
            t_total_at_model_c_t=ratio(at_model_ct[tier]["t_total"], m["t_total"]),
            t_depth_vs_model_low=ratio(c["t_depth"], m["t_depth_low"]),
            t_depth_vs_model_high=ratio(c["t_depth"], m["t_depth_high"]),
            logical_qubits_vs_model_lq_hi=ratio(c["logical_qubits"], model["lq"][1]),
        )
    prim_ratio = {}
    cb = circuit["first"]["blocks"]
    for p in ("U_mul", "U_inv", "U_Tr", "U_F"):
        mp, cp = model["primitives"][p], cb[p]
        prim_ratio[p] = dict(
            n_toffoli=ratio(cp["per_call"]["n_toffoli"], mp["n_toffoli"]),
            n_rot=ratio(cp["per_call"]["n_rot"], mp["n_rot"]),
            calls_per_link_step=ratio(cp["calls_per_link_step"], mp["calls_per_link_step"]))

    a0 = M.Assumptions()
    mi = M.model(a0, "2028").intermediates
    measured = {}
    headline = {"first": dict(n_rot=(M.evolution_2028(a0, model["first"]["steps"])["n_rot"],
                                     "evolution_2028(a, first_result_steps_2028) n_rot"),
                              t_total=(mi["t_first_result_shot_2028"], "intermediates t_first_result_shot_2028")),
                "full": dict(n_rot=(mi["n_rot_per_shot_2028"], "intermediates n_rot_per_shot_2028"),
                             t_total=(mi["t_per_shot_2028"], "intermediates t_per_shot_2028"))}
    for tier in ("first", "full"):
        measured[tier] = measured_row(B.benchmark_circuit(tier), circuit[tier], headline[tier],
                                      model_ands(a0, model[tier]["steps"]))
        measured[tier]["file"] = B.MEASURED_FILES[{"first": "bt_4x4_first_result_1step.qasm",
                                                   "full": "bt_4x4_full_benchmark_6steps.qasm"}[tier]]
    measured["single_plaquette_step"] = measured_row(B.single_plaquette_step(te, tb), plaq, None, None)
    measured["single_plaquette_step"]["file"] = B.MEASURED_FILES["bt_single_plaquette_1step.qasm"]

    # the model's headline (default Assumptions, the circuit count) beside the stored circuits
    model_headline = {}
    for tier in ("first", "full"):
        c, e = circuit[tier], M.evolution_2028(a0, model[tier]["steps"])
        model_headline[tier] = dict(
            steps=c["steps"], n_rot=e["n_rot"], eps_rot=e["eps"], t_total=e["t"], and_gates=measured[tier][
                "comparison"]["and_gates"]["reference"],
            ratios_circuit_over_model=dict(n_rot=ratio(c["n_rot"], e["n_rot"]), t_total=ratio(c["t_total"], e["t"])))

    # the first-order circuits (not stored) beside the model at trotter_order_2028 = 1
    a1 = dataclasses.replace(a0, trotter_order_2028=ORDER1)
    first_order = dict(note=FIRST_ORDER_NOTE, model={}, ratios_circuit_over_model={})
    for tier in ("first", "full"):
        row = circuit_row(B.benchmark_circuit(tier, order=1), n_links, model[tier]["steps"])
        e = M.evolution_2028(a1, model[tier]["steps"])
        first_order[tier] = row
        first_order["model"][tier] = dict(n_rot=e["n_rot"], eps_rot=e["eps"], t_total=e["t"])
        first_order["ratios_circuit_over_model"][tier] = dict(n_rot=ratio(row["n_rot"], e["n_rot"]),
                                                              t_total=ratio(row["t_total"], e["t"]))

    out = dict(
        instance="Ch. 5 2028 benchmark: 2+1D SU(2) -> 2T, 4x4 periodic lattice, H_KS, pure gauge; "
                 "first = one step, full = six steps; second-order step (n electric layers and n + 1 magnetic "
                 "layers, the first and the last magnetic layer at half angle), plaquette uncompute as "
                 "arXiv:1903.08807 Fig. 1, 16 workspace qubits",
        convention=dict(t_per_toffoli=toffoli_t(1, TOFFOLI_CONVENTION), t_per_and_uncompute=0, eps_syn=EPS_SYN,
                        toffoli="temporary AND, 4 T; uncompute by measurement, 0 T; in-place ccx as AND into an "
                                "idle workspace qubit + CNOT + measured erase (ruling H. Lamm 2026-12-20)",
                        c_t="estimates.common.t_per_rotation(eps_rot_for(N_rot))",
                        t_depth="Toffoli 1 layer, T 1 layer, rotation c_T layers, measured uncompute 0, ASAP on the "
                                "circuit's qubits",
                        reaction_depth="the same path with each measurement layer one more layer (AND uncompute; "
                                       "erase of an in-place AND, on its two controls)"),
        model=model, circuit=circuit, circuit_at_model_c_t=at_model_ct, ratios_circuit_over_model=ratios,
        primitive_ratios_circuit_over_model=prim_ratio, variants=variants, single_plaquette_step=plaq,
        g2_placeholder=B.G2_PLACEHOLDER, measured=measured,
        model_headline=model_headline, first_order=first_order,
    )
    with open(os.path.join(out_dir, "counts.json"), "w") as fh:
        json.dump(out, fh, indent=1, default=float)
    return out


def _fmt(x):
    if x is None:
        return "-"
    if isinstance(x, float) and x != int(x):
        return f"{x:.4g}"
    return f"{int(x)}"


if __name__ == "__main__":
    o = main()
    m, c, r = o["model"], o["circuit"], o["ratios_circuit_over_model"]
    print("PRIMITIVES (per call; calls per link-step)")
    print(f"{'':10s}{'model Tof':>10s}{'rot':>6s}{'anc':>5s}{'calls':>7s} | {'circ Tof':>9s}{'rot':>6s}{'T':>5s}{'calls':>7s}")
    cb = c["first"]["blocks"]
    for p in ("U_mul", "U_inv", "U_Tr", "U_F", "U_phase"):
        mp = m["primitives"].get(p)
        cp = cb[p]
        left = (f"{_fmt(mp['n_toffoli']):>10s}{_fmt(mp['n_rot']):>6s}{_fmt(mp['ancilla']):>5s}"
                f"{_fmt(mp['calls_per_link_step']):>7s}") if mp else f"{'-':>10s}{'-':>6s}{'-':>5s}{'-':>7s}"
        print(f"{p:10s}{left} | {_fmt(cp['per_call']['n_toffoli']):>9s}{_fmt(cp['per_call']['n_rot']):>6s}"
              f"{_fmt(cp['per_call']['n_t_fixed']):>5s}{_fmt(cp['calls_per_link_step']):>7s}")
    for tier in ("first", "full"):
        print(f"\n{tier.upper()} ({c[tier]['steps']} step(s), {c[tier]['n_links']} links)")
        rows = [("logical qubits", c[tier]["logical_qubits"], m["lq"][1], r[tier]["logical_qubits_vs_model_lq_hi"]),
                ("N_Toffoli", c[tier]["n_toffoli"], m[tier]["n_toffoli"], r[tier]["n_toffoli"]),
                ("N_rot", c[tier]["n_rot"], m[tier]["n_rot"], r[tier]["n_rot"]),
                ("N_T_fixed", c[tier]["n_t_fixed"], 0, None),
                ("eps_rot", c[tier]["eps_rot"], m[tier]["eps_rot"], None),
                ("c_T per rotation", c[tier]["c_t"], m[tier]["c_t"], r[tier]["c_t"]),
                ("T magnetic / link-step", c[tier]["t_magnetic_per_link_step"], m[tier]["t_magnetic_per_link_step"],
                 r[tier]["t_magnetic_per_link_step"]),
                ("T electric / link-step", c[tier]["t_electric_per_link_step"], m[tier]["t_electric_per_link_step"],
                 r[tier]["t_electric_per_link_step"]),
                ("T / link-step", c[tier]["t_per_link_step"], m[tier]["t_per_link_step"], r[tier]["t_per_link_step"]),
                ("T total", c[tier]["t_total"], m[tier]["t_total"], r[tier]["t_total"]),
                ("T total at model c_T", o["circuit_at_model_c_t"][tier]["t_total"], m[tier]["t_total"],
                 r[tier]["t_total_at_model_c_t"]),
                ("T-depth (model low)", c[tier]["t_depth"], m[tier]["t_depth_low"], r[tier]["t_depth_vs_model_low"]),
                ("T-depth (model high)", c[tier]["t_depth"], m[tier]["t_depth_high"], r[tier]["t_depth_vs_model_high"])]
        print(f"{'':26s}{'circuit':>12s}{'model':>12s}{'ratio':>8s}")
        for name, x, y, q in rows:
            print(f"{name:26s}{_fmt(float(x)):>12s}{_fmt(float(y)):>12s}{_fmt(q):>8s}")
    print("\nVARIANTS")
    for name, v in o["variants"].items():
        print(f"{name:44s} LQ {v['logical_qubits']:4d}  Tof {v['n_toffoli']:6d}  rot {v['n_rot']:5d}  "
              f"T {v['n_t_fixed']:5d}  T_total {v['t_total']:.4g}  T-depth {v['t_depth']:.4g}")
    print("\nMEASURED FILES")
    for name, mrow in o["measured"].items():
        print(f"{mrow['file']}: AND {mrow['n_toffoli']}, measurements {mrow['n_measure']}, T {mrow['t_total']:.1f} "
              f"(unitary file folded at 4 T per ccx {mrow['t_total_tool_fold_unitary_file']:.1f})")
        for k, row in mrow["comparison"].items():
            print(f"   {k:20s} circuit {_fmt(float(row['circuit'])):>10s}  reference {_fmt(float(row['reference'])):>10s}"
                  f"  ratio {_fmt(row['ratio'])}")
    print("\nHEADLINE MODEL (default Assumptions) AND FIRST-ORDER CIRCUITS (not stored, model at trotter_order_2028 = 1)")
    for tier in ("first", "full"):
        h, fo = o["model_headline"][tier], o["first_order"]
        print(f"{tier:6s} stored circuit T {c[tier]['t_total']:.1f}  model {h['t_total']:.1f}  ratio "
              f"{_fmt(h['ratios_circuit_over_model']['t_total'])} | first order: circuit {fo[tier]['t_total']:.1f}  "
              f"model {fo['model'][tier]['t_total']:.1f}  ratio {_fmt(fo['ratios_circuit_over_model'][tier]['t_total'])}")
    v = o["single_plaquette_step"]
    print(f"{'single plaquette step (22 qubits)':44s} LQ {v['logical_qubits']:4d}  Tof {v['n_toffoli']:6d}  "
          f"rot {v['n_rot']:5d}  T {v['n_t_fixed']:5d}  T_total {v['t_total']:.4g}  T-depth {v['t_depth']:.4g}")
