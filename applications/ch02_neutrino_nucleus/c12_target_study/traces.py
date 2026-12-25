"""Energy and overlap from fixed-node traces (columns: beta, mixed E, ln Z, effective walkers, r2).
E: mean of the mixed energy after beta0, error from blocks of 0.1 MeV^-1. Overlap squared of the trial state with the fixed-node state of its own
nodes: ln Z = ln c0^2 - E beta. Usage: traces.py file.tr ...   writes traces.json"""
import json, os, sys
import numpy as np
out = {}
for f in sys.argv[1:]:
    d = np.loadtxt(f); db = d[1, 0] - d[0, 0]; r = dict(E={}, overlap2={})
    for b0 in (0.1, 0.2, 0.3, 0.4, 0.5):
        k = d[:, 0] > b0 + 1e-9
        if k.sum() * db < 0.19:
            continue
        nb = max(2, int(round(k.sum() * db / 0.1))); m = [q.mean() for q in np.array_split(d[k, 1], nb)]; e = float(np.mean(d[k, 1])); er = float(np.std(m, ddof=1) / nb ** .5)
        i = k.argmax(); r["E"][b0] = (round(e, 2), round(er, 2)); l = d[i, 2] + e * d[i, 0]; r["overlap2"][b0] = (round(float(np.exp(l)), 3), round(float(np.exp(l) * er * b0), 3))
    r["min_effective_walker_fraction"] = float(d[:, 3].min() / d[:, 3].max()); t = os.path.basename(f)[:-3]; out[t] = r; print(t, r)
old = json.load(open("traces.json")) if os.path.exists("traces.json") else {}
old.update(out); json.dump(old, open("traces.json", "w"), indent=1)
