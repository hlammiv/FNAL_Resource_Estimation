"""Logical qubits, T, depth, shots and wall time for the 6Li circuit, by walking the gate list of circuit_li6.py with
circuits/ch02_four_nucleon/count.py and the conventions of estimates/ch02_nu_nucleus.py.
The 4He row is produced by the same code from the benchmark circuit.
The second 6Li construction (contact counters, 56 LQ) repeats the scoping count of 2026-12-23."""
import json, math
from circuit_li6 import *
from estimates.common import t_per_rotation, eps_per_rotation, RFI_T_2028
SHOTS = math.ceil(2 * math.log(12 / .05) / .02 ** 2)
def finish(c, qubits, depths=None):
    eps = eps_per_rotation(.01, c["rotations"], "incoherent"); ct = t_per_rotation(eps, "rus")
    T = c["rotations"] * ct + 4 * c["ands"] + c["fixed_T"]
    coh = c["rotations"] * 3 * math.log2(c["rotations"] / .005) + 4 * c["ands"] + c["fixed_T"]
    n = 6 * SHOTS
    r = dict(LQ=qubits + 1, **c, T_per_rotation=ct, T_per_shot=T, T_coherent_ross_selinger=coh, shots_per_estimate=SHOTS, campaign_shots=n, campaign_T=n * T,
             wall_serial_h=n * (T * 1e-6 + 1e-4) / 3600, eps_l=.1 / T)
    if depths:
        for k in ("reaction_depth_toffoli_one_layer", "reaction_depth_report"):
            r[k] = depths[k]
        r["wall_depth_h"] = [n * (max(T * 1e-6, r[k] * 1e-5) + 1e-4) / 3600 for k in ("reaction_depth_toffoli_one_layer", "reaction_depth_report")]
    return r
def walked(built, depth=True):
    w = cnt.walk(built.circuit)
    c = dict(rotations=w["rotations"], ands=w["toffoli"] // 2, fixed_T=w["fixed_T"])
    assert w["toffoli"] % 2 == 0
    ct = t_per_rotation(eps_per_rotation(.01, c["rotations"], "incoherent"), "rus")
    r = finish(c, built.circuit.num_qubits, cnt.depths(built.circuit, ct) if depth else None)
    fam = {}
    for lab, i, j in built.blocks:
        f = fam.setdefault("init" if lab.startswith("init") else cnt.block_family(lab), dict(rotations=0, ands=0, fixed_T=0))
        x = cnt.walk(built.circuit, i, j)
        f["rotations"] += x["rotations"]; f["ands"] += x["toffoli"] / 2; f["fixed_T"] += x["fixed_T"]
    for f in fam.values(): f["T"] = f["rotations"] * ct + 4 * f["ands"] + f["fixed_T"]
    r["families"] = fam
    return r
def counters(layers, steps):
    """scoping count: two equality sweeps and four counter increments for each of the 15 pairs, three phases per 2-bit counter."""
    A, P = 6, 15
    prep = dict(rotations=5 * 18 + 3 * A, ands=P * 14, fixed_T=72)
    kin = dict(rotations=5 * 18 + 1, ands=18, fixed_T=72); pot = dict(rotations=6 * A, ands=P * 14, fixed_T=0)
    c = {k: dict(rotations=31, ands=0, fixed_T=92)[k] + layers * prep[k] + (steps + 1) * kin[k] + steps * pot[k] + dict(rotations=13, ands=0, fixed_T=0)[k] for k in prep}
    return finish(c, 55)
if __name__ == "__main__":
    out = dict(he4_present=walked(b.build_circuit(b.benchmark_instance(6))))
    ang = {r["layers"]: r["theta"] for r in json.load(open(HERE + "/prep_li6_mode3.json"))["runs"]}
    E0 = json.load(open(HERE + "/spectrum.json"))["Li6_P0_trivial"]["E_MeV"][0]
    for n in (8, 10, 12, 14, 16, 20):
        for st in (2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 16):
            th = ang.get(n) or [.7, .7, 1.3] * n                       # the count does not depend on the angles
            lay = [tuple(x / 100 for x in th[3 * j:3 * j + 3]) for j in range(n)]
            inst = b.Instance(n_particles=6, tau=.03, steps=st, E0=E0)
            r = walked(build_li6(inst, lay), depth=st in (6, 8, 10))
            r["counter_variant"] = counters(n, st)
            out[f"li6_layers{n}_steps{st}"] = r
            if st in (6, 8, 10):
                print(n, st, "LQ", r["LQ"], "rot", r["rotations"], "AND", r["ands"], "T0", r["fixed_T"], "T", round(r["T_per_shot"]), "h", round(r["wall_serial_h"], 2),
                      [round(x, 1) for x in r["wall_depth_h"]], "eps", f"{r['eps_l']:.2e}", "| counters LQ", r["counter_variant"]["LQ"], "T", round(r["counter_variant"]["T_per_shot"]), flush=True)
    h = out["he4_present"]
    print("4He", h["LQ"], h["rotations"], h["ands"], h["fixed_T"], h["T_per_shot"], h["wall_serial_h"], h["wall_depth_h"], h["eps_l"])
    json.dump(out, open(HERE + "/resources.json", "w"), indent=1)
