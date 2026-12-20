"""Ch. 3: the rotations of each circuit block (the `// block` comments of the file), with their
Pauli weight, modules touched and compiled instructions. A rotation is assigned to the block of its
gate: 7 per ccx, 1 per t, tdg and rz, in file order (the transformation keeps the order).
usage, from the work folder: byblock.py <slug>   (reads out/<slug>.trace.npz and circuits/<slug>.qasm)"""
import re, sys, json, numpy as np
slug = sys.argv[1]
z = np.load(f"out/{slug}.trace.npz")
N = len(z["k"])
owner = []; block = "start"; groups = []
for line in open(f"circuits/{slug}.qasm"):
    line = line.strip()
    if line.startswith("// block"):
        block = line.split()[2]; continue
    m = re.match(r"(\w+)", line)
    if not m: continue
    g = m.group(1)
    c = {"ccx": 7, "t": 1, "tdg": 1, "rz": 1, "measure": 0}.get(g, 0)
    if "= measure" in line: c = 1
    owner += [block] * c
assert len(owner) == N, (len(owner), N)
def group(b):
    if b.startswith("load.s1"): return "load.s1 (amplitudes, 10 levels)"
    if b.startswith("insertion") or b.startswith("test") or b == "fourier_state": return "fourier, insertion, test"
    return b
keys = [group(b) for b in owner]
dt = {m: np.diff(np.concatenate([[0], z["end_" + m]])) for m in ("1e-3", "1e-4", "t0")}
print("%-34s %8s %7s %6s %6s %7s %7s %6s %6s %6s | time share 1e-3 1e-4 | timesteps/rot 1e-3 1e-4 t0" % ("block", "rot", "weight", "k", "first", "M", "Agen", "J", "sumR", "maxR"))
for key in dict.fromkeys(keys):
    s = np.array([k == key for k in keys])
    print("%-34s %8d %7.2f %6.2f %6.2f %7.2f %7.2f %6.2f %6.2f %6.2f | %.3f %.3f | %.0f %.0f %.0f" % (
        key, s.sum(), z["weight"][s].mean(), z["k"][s].mean(), z["first"][s].mean(), z["M"][s].mean(), z["Agen"][s].mean(),
        z["J"][s].mean(), z["sumR"][s].mean(), z["maxR"][s].mean(),
        dt["1e-3"][s].sum() / dt["1e-3"].sum(), dt["1e-4"][s].sum() / dt["1e-4"].sum(),
        dt["1e-3"][s].mean(), dt["1e-4"][s].mean(), dt["t0"][s].mean()))
s = np.ones(N, bool)
print("all: M", z["M"].sum(), "share of M in load.s5.erase", z["M"][np.array([k == "load.s5.erase" for k in keys])].sum() / z["M"].sum())
# k against weight
for lo, hi in ((1, 1), (2, 3), (4, 9), (10, 19), (20, 60)):
    s = (z["weight"] >= lo) & (z["weight"] <= hi)
    print("weight %d-%d: share %.3f k %.2f M %.1f sumR %.2f maxR %.2f" % (lo, hi, s.mean(), z["k"][s].mean(), z["M"][s].mean(), z["sumR"][s].mean(), z["maxR"][s].mean()))
