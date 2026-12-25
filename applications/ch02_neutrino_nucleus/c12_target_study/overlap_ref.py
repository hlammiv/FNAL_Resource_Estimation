"""Overlap squared of fixed reference determinants with the ground state of nested bases, and its trend with the energy of the state.
Usage: overlap_ref.py basis.npz out.json name=file.orb ...   (nested sizes are the first m determinants in the greedy order of the basis)"""
import json, sys
import numpy as np
from mix import Mix
z = np.load(sys.argv[1]); h = json.loads(str(z["h"])); n = z["D"].shape[1]; M = Mix(".", n, 8, h); M.load(sys.argv[1]); H, S = M.H, M.S; m = len(S); o = list(range(m)); order = []
while len(order) < min(m, 60):
    b = min((i for i in o if i not in order), key=lambda i: M.solve(H[np.ix_(order + [i], order + [i])], S[np.ix_(order + [i], order + [i])])[0][0]); order.append(b)
out = {}
for a in sys.argv[3:]:
    name, f = a.split("="); x = M.norm(np.fromfile(f).reshape(n, -1)); y, yh = M.images(x); s = M.kern(x, y[None], yh[None], 0)[1][0]; ov = M.kern(x, M.Y, M.Yh, 0)[1]; r = []
    for k in (4, 8, 12, 16, 20, 30, 40, 60, m):
        q = order[:k] if k < m else o; e, u = M.solve(H[np.ix_(q, q)], S[np.ix_(q, q)]); r.append((k, float(e[0]), float((u[:, 0] @ ov[q]) ** 2 / s)))
    p = np.polyfit([v[1] for v in r[2:]], [v[2] for v in r[2:]], 1); out[name] = dict(w=float(s / 48 / 512), rows=r, slope_per_MeV=float(p[0]), linear_at={str(E): float(np.polyval(p, E)) for E in (-91, -92, -93)})
    print(name, json.dumps(out[name]), flush=True)
json.dump(out, open(sys.argv[2], "w"), indent=1)
