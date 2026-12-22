"""Workspace qubits the steps of the Ch. 7 model need, counted from its primitives, beside the allowance
N_anc = 30 to 50 (card R4-ch07-N02, 2026-12-21).

The count uses only what the model holds: the gate set of its primitives, one ancilla per rotation in flight
(common.RUS_ANCILLA), the ten factories behind 1 us per T (common.FACTORY_BASELINE) and, at 2033, the phasing
groups of card R4-ch07-S05. It does not change the registers.

Command, from this folder:
    python3 workspace_count.py > workspace_count.txt
Writes workspace_count.json.
"""
import json
import sys
from dataclasses import replace
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))   # repository root
from estimates import ch07_curved_space as c   # noqa: E402
from estimates.common import FACTORY_BASELINE, RUS_ANCILLA, Stated, hwp_synth_rotations   # noqa: E402

if __name__ == "__main__":
    a = c.Assumptions()
    r28 = c.model(a, "2028")
    r33 = c.model(a, "2033")
    r33_plain = c.model(replace(a, hwp_2033=Stated(0, "record", "plain synthesis")), "2033")
    k = int(a.hwp_group_size.lo)
    g = int(a.hwp_groups_in_flight_2033.lo)
    # A rotation is synthesized by repeat-until-success with its T gates in sequence, so one rotation in flight
    # draws one T per reaction time. Ten factories deliver ten T per reaction time. Plain synthesis thus needs ten
    # rotations in flight to use them, one ancilla each.
    plain_need = FACTORY_BASELINE * RUS_ANCILLA
    items = [
        dict(item="rotation-synthesis ancilla, plain synthesis at the ten-factory rate",
             qubits=plain_need, eras="2028, and 2033 before card R4-ch07-S05",
             basis="FACTORY_BASELINE x RUS_ANCILLA. A rotation's T gates are in sequence"),
        dict(item="Z-string rotations (ZZ, ZZZZ, Yukawa, link, hop strings)", qubits=0, eras="both",
             basis="the parity is computed in place on one qubit of the string by CNOTs"),
        dict(item="QFT of the conjugate basis and its controlled phases", qubits=0, eras="both",
             basis="controlled-S is three T on the two qubits, controlled-R_k is three R_z on the two qubits"),
        dict(item="adiabatic switch-on", qubits=0, eras="2033",
             basis="the same Trotter step with a classical schedule of angles (n_prep steps at the step's count). "
                   "No control or clock qubit is in the count"),
        dict(item="control qubit of the evolution", qubits=0, eras="both",
             basis="no controlled evolution: n_hadamard = 0 since ruling R6"),
        dict(item="fermion change to the out-mode basis", qubits=0, eras="2033",
             basis="Givens rotations in place on the mode qubits. Their synthesis ancillas are the same ones"),
        dict(item="rotation-synthesis ancilla of one phasing group", qubits=g * hwp_synth_rotations(k) * RUS_ANCILLA,
             eras="2033 since card R4-ch07-S05",
             basis="the floor(log2 32) + 1 = 6 weight-register rotations of a group run side by side"),
        dict(item="carry qubits of one phasing group", qubits=r33.intermediates["hwp_workspace_qubits"],
             eras="2033 since card R4-ch07-S05",
             basis="k - w(k) = 31 at k = 32. Added to the register beside N_anc, not taken from it"),
    ]
    n_anc = list(a.n_anc.value)
    need = {"2028": plain_need, "2033 plain synthesis (record)": plain_need,
            "2033 phasing groups": g * hwp_synth_rotations(k) * RUS_ANCILLA}
    out = dict(
        card="R4-ch07-N02", date="2026-12-21", n_anc_allowance=n_anc, items=items,
        counted_need_inside_n_anc=need,
        not_assigned={kk: [n_anc[0] - v, n_anc[1] - v] for kk, v in need.items()},
        what_the_model_does_with_the_allowance=dict(
            t_depth_2028="the 2028 T-depth input schedules at most 50 and 30 rotations in flight, the whole of N_anc",
            fermion_readout_2033="the depth of the Givens bound takes at most N_anc (low end) rotations in flight"),
        registers=dict(lq_2028=list(r28.lq), lq_2033=list(r33.lq), lq_2033_plain_record=list(r33_plain.lq),
                       lq_2028_at_counted_need=r28.intermediates["system_qubits"] + need["2028"],
                       lq_2033_at_counted_need=(r33.intermediates["system_qubits"] + need["2033 phasing groups"]
                                                + r33.intermediates["hwp_workspace_qubits"])),
    )
    json.dump(out, open(HERE / "workspace_count.json", "w"), indent=1)
    print("Workspace counted from the model's primitives, beside N_anc = %d to %d" % tuple(n_anc))
    for it in items:
        print(f"  {it['qubits']:3d}  {it['item']} ({it['eras']})")
    for kk, v in need.items():
        print(f"  counted need inside N_anc, {kk}: {v}. Not assigned to any step: "
              f"{n_anc[0] - v} to {n_anc[1] - v}")
    rg = out["registers"]
    print(f"  registers in the model: 2028 {rg['lq_2028']}, 2033 {rg['lq_2033']}")
    print(f"  registers at the counted need: 2028 {rg['lq_2028_at_counted_need']}, 2033 {rg['lq_2033_at_counted_need']}")
