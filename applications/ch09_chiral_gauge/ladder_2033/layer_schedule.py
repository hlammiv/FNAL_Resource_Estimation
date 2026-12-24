"""Layer schedule of one sweep of the 2033 ladder on its 833-LQ register, re-derived from the study's own term lists.

Card MD1223-08-N, 2026-12-23 (accepted option (a)). estimates/ch09_chiral_gauge.py computes the layers in ladder_depth.
This script finds the commuting classes of the hops from ladder.bonds and those of the six-fermion terms from
ed_smg.Model.build_int, checks that the terms of a class act on disjoint sites or modes, lays the classes out on the
clean qubits of the register and compares every piece with the model.

    python applications/ch09_chiral_gauge/ladder_2033/layer_schedule.py            # print the comparison
    python applications/ch09_chiral_gauge/ladder_2033/layer_schedule.py --write    # also store layer_schedule.json

Clean qubits: 32 ancillas, the 8 of the column-charge register and the 9 of the weights while they are idle. The
phase-gradient register is never clean.
Assumed, since nothing is compiled: a six-fermion term as a Clifford frame and a 5-controlled X rotation (4 ANDs, 2
rotations at once), the Coulomb columns in series with weights in 3 layers and five ripple additions of 7 ANDs, serial
phase-gradient arithmetic for the wrap phase and the Fourier transforms, one measurement layer per adder layer, the
fermion and gauge parts in series, and Clifford gates and routing at no time. The adder of a 32-string phasing group
takes 10 to 31 layers, the rule of the 2028 benchmark.
"""
import dataclasses
import json
import math
import sys
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[2]), str(HERE)]

import ed_smg  # noqa: E402
import ladder  # noqa: E402
from estimates import ch09_chiral_gauge as m  # noqa: E402
from estimates.common import Assumed, hwp_ancilla, hwp_synth_rotations, hwp_toffolis  # noqa: E402

OUT = HERE / "layer_schedule.json"
CARD, DATE = "MD1223-08-N", "2026-12-23"
FLAVORS, CHARGED, CHUNK = 4, 3, 32


def _disjoint(supports, what):
    flat = [q for s in supports for q in s]
    if len(flat) != len(set(flat)):
        raise AssertionError(f"two terms of {what} overlap")


def hop_classes(Lx, Ly):
    """Bonds of ladder.bonds by direction and parity: {class: number of bonds}. A class touches each site once."""
    classes = {}
    for x, y, xp, yp, _, _ in ladder.bonds(Lx, Ly):
        if y == yp:
            key = f"NN x, column parity {x % 2}"
        elif x == xp:
            key = f"NN y, row parity {min(y, yp) % 2}"
        else:
            key = f"NNN {'up' if yp > y else 'down'}, column parity {x % 2}"
        classes.setdefault(key, []).append(((x, y), (xp, yp)))
    for key, bonds in classes.items():
        _disjoint(bonds, key)
    return {k: len(v) for k, v in classes.items()}


def six_fermion_classes(Lx, Ly):
    """Terms of ed_smg.Model.build_int by channel and bond parity: {class: number of terms}. A class touches each mode
    once. build_int runs without charge sectors, so no many-body basis is built."""
    stub = SimpleNamespace(Lx=Lx, Ly=Ly, secs=[], site=lambda x, y: (x % Lx) * Ly + y)
    ed_smg.Model.build_int(stub)
    classes = {}
    for k, term in enumerate(stub.terms):                    # two channels per bond, bond after bond
        classes.setdefault((k % 2, k // 2 % 2), []).append([(flavor, site) for flavor, site, _ in term["ops"]])
    for key, terms in classes.items():
        _disjoint(terms, f"six-fermion class {key}")
        if any(len(set(t)) != 6 for t in terms):
            raise AssertionError("a six-fermion term does not act on six modes")
    return {k: len(v) for k, v in classes.items()}


def derive_parts(Lx, Ly, b):
    """Layers of each piece of one sweep on the clean qubits of the register."""
    weights = CHARGED * (math.floor(math.log2(Ly)) + 1)
    ancillas = hwp_ancilla(CHUNK) + 1
    outside, wrapped, column = ancillas + b + weights, ancillas + weights, ancillas + b
    adder = (math.ceil(2 * math.log2(CHUNK)), hwp_toffolis(CHUNK))

    hops = hop_classes(Lx, Ly)
    strings = [2 * FLAVORS * n for n in hops.values()]       # two strings per bond and flavor
    if any(s % CHUNK for s in strings):
        raise AssertionError("a hop class is not a whole number of phasing groups")
    groups = sum(strings) // CHUNK                           # one group holds 31 carries, so the groups run in series
    borrowed = hwp_synth_rotations(CHUNK) - 1                # its rotations at once need this many idle qubits
    if borrowed > weights:
        raise AssertionError("not enough idle arithmetic qubits for the weight-bit rotations")

    six = six_fermion_classes(Lx, Ly)
    # 4 ANDs and 2 rotations per term. The odd bonds hold the wrap bond, where the column charge is in use.
    six_rounds = sum(math.ceil(n / ((wrapped if parity else outside) // 6)) for (_, parity), n in six.items())

    # E^2 rotations of a column: b in place in the first round, each pair rotation on a parity and a synthesis qubit
    pairs, first = b * (b - 1) // 2, (column - b) // 2
    e2_rounds = 1 + math.ceil(max(0, pairs - first) / (column // 2))
    additions = hwp_toffolis(Ly) + 5 * (b - 1)               # weights of the charged flavors at once, 5 additions
    wrap, qft = 2 * (additions + b * (b - 1)), 2 * (b - 1) ** 2
    nn_classes = sum(k.startswith("NN ") for k in hops)

    def piece(rot, tof, meas=None):
        return {"rot": rot, "tof": list(tof), "meas": list(tof if meas is None else meas)}

    parts = {"hops": {**piece(groups, [groups * x for x in adder]), "slots": groups},
             "hop_phases": piece(0, [2 * nn_classes] * 2, [0, 0]),
             "six_fermion": piece(six_rounds, (3 * six_rounds, 4 * six_rounds)),
             "coulomb": piece(Lx * e2_rounds, [Lx * additions] * 2),
             "wrap_phase": piece(0, [wrap] * 2), "qft": piece(0, [qft] * 2)}
    if not (groups * hwp_synth_rotations(CHUNK) == m.ladder_fermion_sweep(m.Assumptions(), Lx, Ly)["rot_hop"]
            and Lx * (CHARGED * hwp_toffolis(Ly) + 5 * (b - 1)) + qft + 2 * (CHARGED * hwp_toffolis(Ly) + 5 * (b - 1)
                                                                          + b * (b - 1))
            == m.ladder_gauge_sweep(m.Assumptions(), Lx, Ly)["tof"]):
        raise AssertionError("the layers do not hold the model's rotations and Toffolis")
    return {"parts": parts, "pools": [outside, wrapped, column], "hop_classes": hops,
            "six_fermion_classes": {f"channel {c + 1}, bond parity {p}": n for (c, p), n in six.items()},
            "ancillas_if_every_hop_class_ran_at_once":
                max(strings) // CHUNK * (hwp_ancilla(CHUNK) + hwp_synth_rotations(CHUNK))}


def effect(a) -> dict:
    i = m.model(a, "2033").intermediates
    return {"t_depth_per_shot": list(i["t_depth_per_shot"]), "meas_layers_per_shot": list(i["meas_layers_per_shot"]),
            "f_star": list(i["f_star"]), "shot_s": list(i["shot_time_band_s"]),
            "wall_first_result_h": [w / 3600 for w in i["wall_first_result_s"]],
            "wall_campaign_d": [w / 86400 for w in i["wall_campaign_s"]]}


def derive() -> dict:
    a = m.Assumptions()
    li = m.ladder_instance(a)
    d = derive_parts(li["Lx"], li["Ly"], li["lq_holonomy"])
    model = json.loads(json.dumps(li["depth"]))              # tuples to lists
    return {"card": CARD, "date": DATE,
            "command": "python applications/ch09_chiral_gauge/ladder_2033/layer_schedule.py --write",
            "lattice": [li["Lx"], li["Ly"]], "hop_classes": d["hop_classes"],
            "six_fermion_classes": d["six_fermion_classes"],
            "clean_pools": {"model": model["pools"], "derived": d["pools"]},
            "layers_per_sweep": {"model": model["parts"], "derived": d["parts"]},
            "ancillas_if_every_hop_class_ran_at_once": d["ancillas_if_every_hop_class_ran_at_once"],
            "effect_on_2033": {
                "model": effect(a),
                "ancillas_only": effect(dataclasses.replace(a, ladder_idle_arithmetic=Assumed(False, "record")))}}


def main(write: bool) -> None:
    text = json.dumps(derive(), indent=1)
    print(text)
    if write:
        OUT.write_text(text + "\n")


if __name__ == "__main__":
    main("--write" in sys.argv[1:])
