"""T layers and measurement layers of the best point, separately (cards MD1223-97, 2026-12-25).

c12_circuit_counts.py stores one number of reaction layers for each built part. That number is the longest path of circ.depth and
holds both kinds of layer: ANDs, T gates and rotations (T layers) and measured AND erasures (measurement layers). The report prints
D_T without the measurement layers and uses the sum D_T + D_M for the wall time. This script reruns circ.depth on the same gate lists,
keeps the two parts of the longest path, and checks that their sum is the number stored in c12_circuit_counts_target.json.

Usage: python3 c12_layer_split.py            writes c12_layer_split_target.json (about 5 s, 0.1 GB)
On a tie between two paths of equal length circ.depth keeps the one with more T layers.
"""
import json
import os
import sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np                                                     # noqa: E402
import c12_circuit_counts as cc                                        # noqa: E402
import potential as pot                                                # noqa: E402
import prep as pr                                                      # noqa: E402
from circ import Circ, lf, depth                                       # noqa: E402
from kinetic import kinetic_layer                                      # noqa: E402

A = cc.A
TARGET = os.path.join(HERE, "..", "c12_target_study")
COUNTS = os.path.join(HERE, "c12_circuit_counts_target.json")
POINTS = {"sharing": "best", "exclusive": "best, one gate per qubit and layer"}      # convention of circ.depth -> point of the counts file
IN_FLIGHT = 12                                                         # rotations at once at the best point
INSERTION_T_LAYERS = 8                                                 # two controlled exp(i q x), each a controlled T, S and Z, as in the counts
#                                                                        (T cubed, S cubed and Z at three units of momentum: the same gates and layers)


def gate_lists():
    """The gate lists of the best point, built as c12_circuit_counts.layout builds them."""
    p = dict(pot.PARAMS); h = json.load(open(os.path.join(TARGET, "hamiltonian.json")))["parameters"]
    p.update({k: float(h[k]) for k in ("s", "s3", "c2", "c3")})
    orbs = np.load(os.path.join(TARGET, "reference_orbitals_A12.npy")).reshape(3, -1)
    V = pot.stored_layer(A, p, [[i] for i in range(A)], control=True)
    K = Circ(V.inputs); kinetic_layer(K, [[3 * i + k for k in range(3)] for i in range(3 * A)], cc.TH * p["dt"], lf(9 * A), None)
    s = pr.species(orbs, cap=10 ** 9, ngrad=1)[0]
    return dict(V=V.ops, K=K.ops, VKV=V.ops + K.ops + V.ops, orbital_step=s.ops, symmetric_reflection=pr.symmetric_reflection(A).ops,
                zero_reflection=pr.zero_reflection(group=None).ops)


def derive():
    ops = gate_lists(); stored = json.load(open(COUNTS)); out = dict(card="MD1223-97", date="2026-12-25", rotation_t_layers=cc.ROT_LAYERS,
                                                                    rotations_in_flight=IN_FLIGHT, insertion_t_layers=INSERTION_T_LAYERS, layers={})
    for conv, point in POINTS.items():
        d = {k: depth(o, cc.ROT_LAYERS, IN_FLIGHT, exclusive=conv == "exclusive") for k, o in ops.items()}
        # one more step in a product of steps: V K V minus the V that merges with the next step
        d["step"] = {k: d["VKV"][k] - d["V"][k] for k in ("total", "t_layers", "meas_layers")}
        del d["VKV"]
        for part in d.values():
            assert part["total"] == part["t_layers"] + part["meas_layers"]
        pt = stored["points"][point]                                   # the totals are the layers of the counts file
        assert d["V"]["total"] == pt["V"]["layers"] and d["K"]["total"] == pt["K"]["layers"] and d["step"]["total"] == pt["step_layers"]
        for k in ("orbital_step", "symmetric_reflection", "zero_reflection"):
            assert d[k]["total"] == pt[k]["layers"]
        out["layers"][conv] = dict(point=point, **d)

    # the central shot of the best point, composed as c12_circuit_counts.shot composes it
    row, pt = stored["table"]["best"]["central"], stored["points"]["best"]; x = out["layers"]["sharing"]
    m, n, nf = pt["amplification"]["rounds"], row["filter_cycles"], row["filter_steps"]
    dt = stored["inputs"]["dt"][0]; steps = round(0.2 / dt)
    shot = {}
    for k in ("t_layers", "meas_layers"):
        rot = k == "t_layers"
        shot[k] = dict(preparation=(2 * m + 1) * x["orbital_step"][k] + m * (x["symmetric_reflection"][k] + x["zero_reflection"][k]),
                       filter=(-(-nf // 2) + n) * x["step"][k] + n * x["V"][k] + rot * cc.ROT_LAYERS * n,
                       insertions=rot * INSERTION_T_LAYERS, evolution=steps * x["step"][k] + x["V"][k])
        shot[k]["total"] = sum(shot[k].values())
    assert shot["t_layers"]["total"] + shot["meas_layers"]["total"] == row["layers_shot"]
    out["central_shot"] = dict(T=row["T_shot"], D_T=shot["t_layers"]["total"], D_M=shot["meas_layers"]["total"], layers=row["layers_shot"],
                               F_star=row["T_shot"] / shot["t_layers"]["total"], T_per_layer_of_either_kind=row["T_per_layer"], parts=shot)
    return out


if __name__ == "__main__":
    r = derive()
    json.dump(r, open(os.path.join(HERE, "c12_layer_split_target.json"), "w"), indent=1)
    for conv, d in r["layers"].items():
        print(conv, {k: (v["t_layers"], v["meas_layers"]) for k, v in d.items() if k != "point"})
    c = r["central_shot"]
    print(f"central shot: D_T {c['D_T']:,}  D_M {c['D_M']:,}  sum {c['layers']:,.0f}  F* = N_T / D_T = {c['F_star']:.2f}  (N_T / all layers = {c['T_per_layer_of_either_kind']:.2f})")
