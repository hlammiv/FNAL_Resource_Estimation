"""Figures of the bicycle trace for side_runs.json, from the outputs of the rerun on the new circuits.
usage: trace_numbers.py <new> <old>

new/: trace outputs of the rerun (he4, 6x6, 8x8, he4 analyses and orders)
old/: trace.json of the four records that did not change
"""
import json
import sys
from pathlib import Path

NEW, OLD = Path(sys.argv[1]), Path(sys.argv[2])
HE = "he4-dipole-hadamard-lamm-2026"
CHANGED = [HE, "scalar-bubble-6x6-lamm-2026", "scalar-bubble-8x8-lamm-2026"]
KEPT = ["su2-bt-2p1d-transport-lamm-2026", "four-nucleon-correlator-lamm-2026",
        "logdet-staggered-lamm-2026", "scalar-de-sitter-step-lamm-2026"]


def load(slug):
    d = (NEW if slug in CHANGED else OLD) / f"{slug}.trace.json"
    return json.loads(d.read_text())


def figures(t):
    tot = t["totals"]
    return {"lines": t["lines"], "weight": t["means_per_line"]["weight"], "k": t["means_per_line"]["k"],
            "per_touched": tot["in_module_on_touched"] / tot["touched_modules"],
            "sum_weight": round(t["means_per_line"]["weight"] * t["lines"]),
            "touched_modules": tot["touched_modules"], "sum_R": tot["sum_R"],
            "in_module_on_touched": tot["in_module_on_touched"], "in_module_on_untouched": tot["in_module_on_untouched"],
            "timesteps": t["timesteps"], "totals": tot}


out = {s: figures(load(s)) for s in CHANGED + KEPT}
he = load(HE)
others = [out[s] for s in out if s != HE]
summary = {
    "he4": out[HE],
    "others_weight": (min(o["weight"] for o in others), max(o["weight"] for o in others)),
    "others_k": (min(o["k"] for o in others), max(o["k"] for o in others)),
    "others_per_touched": (min(o["per_touched"] for o in others), max(o["per_touched"] for o in others)),
    "lines_touching_module": [b[0] for b in he["block_tot"]],
    "share_module0": he["block_tot"][0][0] / he["lines"],
    "hist_first": he["hist_first"],
}
lines = summary["lines_touching_module"]
top = max(range(len(lines) - 1), key=lambda m: lines[m])
summary["busiest_module"] = top
summary["share_busiest"] = lines[top] / he["lines"]
summary["lines_last_module"] = lines[-1]
busy = (NEW / "he4.busy.txt").read_text().splitlines()
row = [l for l in busy if l.startswith(f"{top} ")][0]
summary["busy_row"] = row
busy_steps = int(row.split()[-1])
summary["busy_share_1e4"] = busy_steps / he["timesteps"]["1e-4"]
summary["busy_share_1e3"] = busy_steps / he["timesteps"]["1e-3"]
summary["t0_seconds"] = he["timesteps"]["t0"] * 125e-9 if "t0" in he["timesteps"] else None
summary["numerics_models"] = (NEW / "he4.numerics_models.txt").read_text()
summary["byblock"] = (NEW / "he4.byblock.txt").read_text()[-3000:]
base = he["totals"]["in_module_measurements"]
orders = {}
for name in ("reversed", "random1", "random2", "random3", "pool_first", "sys_last", "addr_first", "searchbest", "searchfile"):
    p = NEW / f"he4.{name}.trace.json"
    if not p.exists():
        p = NEW / f"he4.{name}.json"
    if not p.exists():
        orders[name] = None
        continue
    t = json.loads(p.read_text())
    m = t["totals"]["in_module_measurements"]
    orders[name] = {"in_module": m, "change": m / base - 1, "ts": t["timesteps"],
                    "faster_both": t["timesteps"]["1e-3"] < he["timesteps"]["1e-3"] and t["timesteps"]["1e-4"] < he["timesteps"]["1e-4"]}
summary["orders"] = orders
done = [o for o in orders.values() if o]
if done:
    summary["orders_range"] = (min(o["change"] for o in done), max(o["change"] for o in done),
                               min(o["in_module"] for o in done), max(o["in_module"] for o in done))
    summary["any_faster_both"] = any(o["faster_both"] for o in done)
print(json.dumps(summary, indent=1, default=str))
