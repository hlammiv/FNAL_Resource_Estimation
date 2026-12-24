"""Writes the chosen circuit (12 layers, 6 steps, tau = 0.03, Re, proton pair (0,0)) as OpenQASM 3 with unsynthesized rotations,
recounts it from the text with an own short reader, and writes chosen.json with every row of the benchmark table."""
import json, math, re
from circuit_li6 import *
import importlib
res = importlib.import_module("07_resources")
LAY, STEPS = 12, 6
run = next(r for r in json.load(open(HERE + "/prep_li6_mode3.json"))["runs"] if r["layers"] == LAY)
E0 = json.load(open(HERE + "/spectrum.json"))["Li6_P0_trivial"]["E_MeV"][0]
th = run["theta"]; lay = [tuple(x / 100 for x in th[3 * j:3 * j + 3]) for j in range(LAY)]
out = dict(layers=LAY, overlap2=run["overlap2"], E_MeV=run["E_MeV"], E0_MeV=E0)
cor = json.load(open(HERE + "/correlator_li6.json"))
he = json.load(open(HERE + "/correlator_he4.json"))
rows = {(r["tau"], r["steps"]): r for r in cor[f"prep_mode3_{LAY}"]["rows"]}
out["by_time"] = []
for tau, st in ((.01, 2), (.02, 4), (.03, 6)):
    bt = build_li6(b.Instance(n_particles=6, tau=tau, steps=st, E0=E0), lay)
    r = res.walked(bt); c = rows[tau, st]
    out["by_time"].append(dict(tau=tau, steps=st, T=r["T_per_shot"], bias=c["bias"], prep_bias=c["prep_bias"], product_formula=c["product_formula"], bias_over_absC=c["bias_over_absC"], C=c["C"], exact=cor["exact"]["C"][str(tau)]))
out["resources"] = r
fn = HERE + "/li6_3x3x3_layers12_steps6_re_p0p0.qasm3"
b.export_qasm3(bt, fn)
n = dict(rz=0, rz_clifford_or_T=0, ccx=0, t=0)
for ln in open(fn):
    m = re.match(r"\s*(rz|ccx|t|tdg)\b(?:\((.*)\))?\s", ln)
    if m:
        if m[1] == "rz":
            a = eval(m[2], {"pi": math.pi}) / (math.pi / 4); n["rz" if abs(a - round(a)) > 1e-9 else "rz_clifford_or_T"] += 1
        else: n["ccx" if m[1] == "ccx" else "t"] += 1
out["text_recount"] = n
assert (n["rz"], n["ccx"], n["t"], n["rz_clifford_or_T"]) == (r["rotations"], 2 * r["ands"], r["fixed_T"], 0)
ab = lambda z: math.hypot(*z)
t = "0.03"
out["signal"] = {k: dict(absC=ab(d["exact"]["C"][t]), inelastic=ab(d["exact"]["C_minus_elastic"][t]), tolerance_over_inelastic=.02 / ab(d["exact"]["C_minus_elastic"][t]),
                         inelastic_fraction_of_static=1 - d["exact"]["elastic"]["fraction_of_static"], static=d["exact"]["static_strength"], static_start_state=d["exact"]["static_strength_start_state"]) for k, d in (("he4", he), ("li6", cor))}
f = (out["signal"]["he4"]["inelastic"] / out["signal"]["li6"]["inelastic"]) ** 2
out["same_relative_inelastic_precision"] = dict(shot_factor=f, tolerance=.02 / math.sqrt(f), campaign_shots=f * r["campaign_shots"], wall_serial_h=f * r["wall_serial_h"], wall_depth_h=[f * x for x in r["wall_depth_h"]])
json.dump(out, open(HERE + "/chosen.json", "w"), indent=1); print(json.dumps(out, indent=1))
