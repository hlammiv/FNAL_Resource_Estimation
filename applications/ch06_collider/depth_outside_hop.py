"""Layer schedule of one 2033 Sigma(72x3) Trotter step outside the hop, re-derived from groups.py.

Card R4-ch06-N03, 2026-12-21. The model's depth_step_const_2033 (then 874, 5495) and depth_step_rot_2033
(1155, 1170) came from factory.json, which is no longer on disk. This script rebuilds each piece from the primitive
counts in estimates/groups.py and the multiplicities of groups.PRIMCOST on the 4x8 lattice the model counts, and
compares it with the model. It changes nothing in the model.

Card R4-ch06-N03-F, 2026-12-22 (accepted option "Take 6 U_mul per plaquette in the depth"): the model's high end
became 3575, the value this script derives at the counted 6 U_mul. The record keeps the 5495 of the printed table as
high_magnetic_at_table_u_mul, the model before the card.

    python applications/ch06_collider/depth_outside_hop.py            # print the comparison
    python applications/ch06_collider/depth_outside_hop.py --write    # also store depth_outside_hop.json

Card MD1223-55, 2026-12-23 (accepted option (a)): groups.py takes the published Sigma(72x3) transform (685 Toffolis +
51 T + 62 rotations, 9 clean ancillas) and a phase gate of 2^9 rotations. The model keeps every link at once and is now
(2194, 4895) and (639, 654). It was (874, 3575) and (1155, 1170). The record also holds the schedule that runs the
transforms in rounds within the 115 ancillas (electric_in_rounds_within_the_ancillas). The model does not use it.

The schedule is the one the model's notes describe (depth_2028, depth_2033_step and the two tags).
  electric  Every link at once. A link runs its two Fourier transforms and its phase in series.
  magnetic  Two checkerboard classes of plaquettes. High end: each plaquette is one serial chain of its U_inv,
            U_mul and U_Tr. Low end: packed primitives.
  mass      Every site at once, one Hamming-weight phasing group of 9 copies per site.
A Toffoli is one layer, and so is a T gate outside a Toffoli. A rotation is one rotation layer.

What the script finds.
  1. The electric layers (1472 Toffoli and T, 636 rotation), the mass layers (4 to 7, 1 to 4) and the magnetic rotation
     layers (2 to 14) follow from groups.py and agree with the model.
  2. The high magnetic Toffoli layers 5336 follow at 12 U_mul per plaquette, the printed table value. Since card
     CIRC1118-1 (2026-11-18) the model counts 6 U_mul per plaquette, which gives 3416. The model constant was not
     updated then. The difference moves the high-end shot time by 0.1%. The model takes 3416 since card
     R4-ch06-N03-F (2026-12-22).
  3. The low magnetic Toffoli layers 718 cannot be re-derived. The repository holds no depth or T-width for the
     Sigma(72x3) primitives.
  4. As scheduled, the transforms on every link (576 clean qubits), U_Tr on a whole class and the mass on every site
     need more clean qubits than the 115 ancillas. 12 transforms fit at once, so 6 rounds cover the 64 links. They
     raise the shot by 1.9% at the low end and 0.8% at the high end.
"""

from __future__ import annotations

import dataclasses
import itertools
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from estimates import ch06_collider as m  # noqa: E402
from estimates.common import Assumed, RUS_ANCILLA, hwp_group  # noqa: E402
from estimates.groups import GROUPS, PRIMCOST, PRIMCOST_TABLE_U_MUL  # noqa: E402

OUT = Path(__file__).with_name("depth_outside_hop.json")
CARD = "R4-ch06-N03"
DATE = "2026-12-21"
FOLLOWUP = {"card": "R4-ch06-N03-F", "date": "2026-12-22",
            "accepted": "Take 6 U_mul per plaquette in the depth",
            "depth_step_const_2033_before": [874, 5495], "depth_step_const_2033_after": [874, 3575]}
FOLLOWUP_FFT = {"card": "MD1223-55", "date": "2026-12-23",
                "accepted": "option (a): the published transform with the 2^9-rotation phase gate, every link at once",
                "depth_step_const_2033_before": [874, 3575], "depth_step_const_2033_after": [2194, 4895],
                "depth_step_rot_2033_before": [1155, 1170], "depth_step_rot_2033_after": [639, 654]}
# The split of the rotation layers that the note of depth_step_rot_2033 gives. The model holds only the sums.
NOTE_ROTATION_SPLIT = {"electric": 636, "magnetic": (2, 14), "mass": (1, 4)}

# Hamming weight of 9 bits with 7 adders in 4 layers. Each adder is one Toffoli with a measured uncompute.
# An entry is (inputs, sum name, carry name). Bits b1..b9 have weight 1.
ADDER_TREE_9 = (
    ((("b1", "b2", "b3"), "s1", "c1"), (("b4", "b5", "b6"), "s2", "c2"), (("b7", "b8", "b9"), "s3", "c3")),
    ((("s1", "s2", "s3"), "w1", "c4"), (("c1", "c2", "c3"), "t", "u")),
    ((("t", "c4"), "w2", "v"),),
    ((("u", "v"), "w4", "w8"),),
)


def adder_tree_check() -> dict:
    """Run ADDER_TREE_9 on all 512 inputs and return its adder count and depth."""
    for bits in itertools.product((0, 1), repeat=9):
        val = {f"b{k + 1}": b for k, b in enumerate(bits)}
        for layer in ADDER_TREE_9:
            new = {}
            for ins, s, c in layer:
                tot = sum(val[x] for x in ins)
                new[s], new[c] = tot % 2, tot // 2
            val.update(new)
        if val["w1"] + 2 * val["w2"] + 4 * val["w4"] + 8 * val["w8"] != sum(bits):
            raise AssertionError("ADDER_TREE_9 does not return the Hamming weight")
    return {"adders": sum(len(layer) for layer in ADDER_TREE_9), "layers": len(ADDER_TREE_9)}


def checkerboard_classes(lx: int, ly: int) -> int:
    """Number of plaquette classes of the periodic lx x ly lattice when plaquette (x, y) is given the class
    (x + y) mod 2. Raises if two plaquettes of one class share a link."""
    def links(x, y):
        return {(x, y, 0), (x, y, 1), ((x + 1) % lx, y, 1), (x, (y + 1) % ly, 0)}
    classes = {0: [], 1: []}
    for x in range(lx):
        for y in range(ly):
            classes[(x + y) % 2].append(links(x, y))
    for members in classes.values():
        for p, q in itertools.combinations(members, 2):
            if p & q:
                raise AssertionError("two plaquettes of one class share a link")
    return len(classes)


def shot_numbers(a, const, rot, electric=None) -> dict:
    """The 2033 numbers the depth constants feed, with the constants replaced. The model itself is not edited.
    electric: the electric part of const if it is not the model's. Those layers bring no measured uncomputes, so the
    model subtracts them before it counts measurement layers."""
    b = dataclasses.replace(a, depth_step_const_2033=Assumed(const, "record", "depth_outside_hop.py"),
                            depth_step_rot_2033=Assumed(rot, "record", "depth_outside_hop.py"))
    kept = m.ELECTRIC_TOFFOLI_LAYERS_2033
    try:
        m.ELECTRIC_TOFFOLI_LAYERS_2033 = kept if electric is None else electric
        i = m.model(b, "2033").intermediates
    finally:
        m.ELECTRIC_TOFFOLI_LAYERS_2033 = kept
    return {"t_depth_per_step_high": i["t_depth_per_step_2033"]["hi_circuit_hi_est"],
            "meas_depth_per_step_high": i["meas_depth_per_step_2033"][1],
            "wall_per_shot_s": list(i["wall_per_shot_2033_s"]),
            "wall_first_result_d": list(i["wall_first_2033_days"]),
            "wall_campaign_yr": list(i["wall_campaign_2033_yr"]),
            "wall_fragmentation_yr": list(i["wall_ff_yr"])}


def derive() -> dict:
    a = m.Assumptions()
    gk = a.group_2033.value
    g = GROUPS[gk].primitives
    d = int(a.dim_2033.value)
    lx, ly = int(a.L_perp.value), int(a.L_par_priced.value)
    sites = lx * ly
    links = sites * d
    plaq = m.n_plaquettes(sites, d)
    per_plaq = links / plaq
    mult = PRIMCOST[a.hamiltonian.value]
    n_inv, n_mul, n_tr = (mult[p](d) * per_plaq for p in ("U_inv", "U_mul", "U_Tr"))
    n_mul_table = PRIMCOST_TABLE_U_MUL[a.hamiltonian.value](d) * per_plaq
    n_f = mult["U_F"](d)
    fft = g[m.fourier_key(gk)]
    inv, mul, tr, phi = g["U_inv"], g["U_mul"], g["U_Tr"], g["U_phi"]
    n_classes = checkerboard_classes(lx, ly)
    n_anc = m.n_anc_2033(a)

    def chain(k_mul):
        return n_classes * (n_inv * inv.toffoli + k_mul * mul.toffoli + n_tr * tr.toffoli)

    k = int(a.n_c.value) * int(a.n_stag.value)
    hwp = hwp_group(k, 1e-3, a.fermion_synthesis.value, a.toffoli_convention.value)
    tree = adder_tree_check()
    if k != 9 or tree["adders"] != hwp["n_toffoli"]:
        raise AssertionError("the adder tree is written for the 9 copies of one site")

    model_const = (a.depth_step_const_2033.lo, a.depth_step_const_2033.hi)
    model_rot = (a.depth_step_rot_2033.lo, a.depth_step_rot_2033.hi)
    model_mag = tuple(model_const[e] - m.ELECTRIC_TOFFOLI_LAYERS_2033 - m.MASS_TOFFOLI_LAYERS_2033[e] for e in (0, 1))

    fft_layers = fft.toffoli + fft.t_gates
    electric_tof = n_f * fft_layers
    electric_rot = n_f * fft.rot + phi.rot
    mag_hi_table, mag_hi_counted = chain(n_mul_table), chain(n_mul)
    mag_rot = (n_classes * 1, n_classes * n_tr * tr.rot)
    mass_tof = (tree["layers"], hwp["n_toffoli"])
    mass_rot = (1, hwp["n_rot"])

    pieces = {
        "electric_toffoli_layers": {"model": m.ELECTRIC_TOFFOLI_LAYERS_2033, "derived": electric_tof,
                                    "how": f"{n_f} U_FFT x ({fft.toffoli:g} Toffolis + {fft.t_gates:g} T) per link in series, "
                                           "every link at once"},
        "electric_rotation_layers": {"model": NOTE_ROTATION_SPLIT["electric"], "derived": electric_rot,
                                     "how": f"{n_f} x {fft.rot:g} (U_FFT) + {phi.rot:g} (U_phi) rotations per link in "
                                            "series, every link at once"},
        "magnetic_toffoli_layers_high": {
            "model": model_mag[1], "derived_at_table_u_mul": mag_hi_table, "derived_at_counted_u_mul": mag_hi_counted,
            "how": f"{n_classes} classes x ({n_inv:g} U_inv x {inv.toffoli:g} + k U_mul x {mul.toffoli:g} + {n_tr:g} "
                   f"U_Tr x {tr.toffoli:g}) Toffolis in series, k = {n_mul_table:g} in the printed table and "
                   f"{n_mul:g} in groups.PRIMCOST since card CIRC1118-1"},
        "magnetic_toffoli_layers_low": {
            "model": model_mag[0], "derived": None,
            "how": "no depth or T-width of the Sigma(72x3) primitives is in the repository",
            "model_low_over_high": model_mag[0] / model_mag[1]},
        "magnetic_rotation_layers": {"model": list(NOTE_ROTATION_SPLIT["magnetic"]), "derived": list(mag_rot),
                                     "how": f"{n_classes} classes x (1 to {tr.rot:g}) U_Tr rotation layers"},
        "mass_toffoli_layers": {"model": list(m.MASS_TOFFOLI_LAYERS_2033), "derived": list(mass_tof),
                                "how": f"Hamming weight of {k} bits: {tree['adders']} adders in {tree['layers']} "
                                       "layers (ADDER_TREE_9, checked on all 512 inputs) or in series"},
        "mass_rotation_layers": {"model": list(NOTE_ROTATION_SPLIT["mass"]), "derived": list(mass_rot),
                                 "how": f"{hwp['n_rot']} rotations of one phasing group, at once or in series"},
    }
    sums = {
        "toffoli_layers_model": list(model_const),
        "toffoli_layers_from_pieces_high_table_u_mul": electric_tof + mag_hi_table + mass_tof[1],
        "toffoli_layers_from_pieces_high_counted_u_mul": electric_tof + mag_hi_counted + mass_tof[1],
        "toffoli_layers_low_with_model_magnetic": electric_tof + model_mag[0] + mass_tof[0],
        "rotation_layers_model": list(model_rot),
        "rotation_layers_from_pieces": [electric_rot + mag_rot[0] + mass_rot[0], electric_rot + mag_rot[1] + mass_rot[1]],
    }
    per_class = plaq // n_classes
    workspace = {
        "ancillas_2033": n_anc,
        "electric_rotations_every_link": links * RUS_ANCILLA,
        "magnetic_class_U_inv": per_class * inv.ancilla,
        "magnetic_class_U_mul": per_class * mul.ancilla,
        "magnetic_class_U_Tr": per_class * tr.ancilla,
        "mass_every_site": sites * hwp["ancilla"],
        "electric_U_FFT_every_link": links * fft.ancilla,
    }
    tr_rounds = math.ceil(per_class / (n_anc // tr.ancilla))
    mass_rounds = math.ceil(sites / (n_anc // hwp["ancilla"]))
    # the transforms in rounds that fit the ancillas. The phase gate needs none and stays on every link at once.
    fft_at_once = n_anc // fft.ancilla
    fft_rounds = math.ceil(links / fft_at_once)
    const_rounds = tuple(c + (fft_rounds - 1) * electric_tof for c in model_const)
    rot_rounds = tuple(r + (fft_rounds - 1) * n_f * fft.rot for r in model_rot)
    const_counted = (model_const[0], electric_tof + mag_hi_counted + mass_tof[1])
    const_table = (model_const[0], electric_tof + mag_hi_table + mass_tof[1])   # the model before card R4-ch06-N03-F
    # U_Tr in rounds that fit the ancillas. The second mass round would add 4 to 7 Toffoli layers and is left out.
    const_fit = (model_const[0], const_counted[1] + n_classes * (tr_rounds - 1) * tr.toffoli)
    rot_fit = (model_rot[0], electric_rot + n_classes * tr_rounds * tr.rot + mass_rot[1])
    effect = {
        "model": shot_numbers(a, model_const, model_rot),
        "high_magnetic_at_table_u_mul": {"toffoli_layers": list(const_table),
                                         **shot_numbers(a, const_table, model_rot)},
        "high_magnetic_at_counted_u_mul": {"toffoli_layers": list(const_counted),
                                           **shot_numbers(a, const_counted, model_rot)},
        "electric_in_rounds_within_the_ancillas": {
            "toffoli_layers": list(const_rounds), "rotation_layers": list(rot_rounds),
            "clean_ancillas_per_transform": fft.ancilla, "transforms_at_once": fft_at_once, "rounds": fft_rounds,
            **shot_numbers(a, const_rounds, rot_rounds, electric=fft_rounds * electric_tof)},
        "also_u_tr_within_the_ancillas": {"toffoli_layers": list(const_fit), "rotation_layers": list(rot_fit),
                                          "u_tr_rounds_per_class": tr_rounds, "mass_rounds_not_applied": mass_rounds,
                                          **shot_numbers(a, const_fit, rot_fit)},
    }
    return {"card": CARD, "date": DATE, "followup": FOLLOWUP, "followup_transform": FOLLOWUP_FFT,
            "command": "python applications/ch06_collider/depth_outside_hop.py --write",
            "lattice": {"group": gk, "dims": [lx, ly], "sites": sites, "links": links, "plaquettes": plaq,
                        "plaquette_classes": n_classes},
            "pieces": pieces, "sums": sums, "workspace_if_run_as_scheduled": workspace, "effect_on_2033": effect}


def main(write: bool) -> None:
    out = derive()
    text = json.dumps(out, indent=1)
    print(text)
    if write:
        OUT.write_text(text + "\n")


if __name__ == "__main__":
    main("--write" in sys.argv[1:])
