"""Reference determinant for the state preparation: overlap squared of one determinant, projected on P = 0 and A1, with the mixed state.
Three references: old (committed stage-2 orbitals), lowest energy in the basis, and optimized for the overlap itself.
Weight w = <R|P|R> is the part of the bare determinant in the sector. Usage: overlap.py basis.npz old.orb out.json out.orb"""
import json, sys
import numpy as np
from scipy.optimize import minimize
from mix import Mix
z = np.load(sys.argv[1]); h = json.loads(str(z["h"])); n = z["D"].shape[1]; M = Mix(".", n, 8, h, cut=1e-12); M.load(sys.argv[1]); H, S = M.H, M.S; m = len(S)
order = []
while len(order) < min(m, 24):                                    # greedy order: energy as a function of the number of determinants
    order.append(min((i for i in range(m) if i not in order), key=lambda i: M.solve(H[np.ix_(order + [i], order + [i])], S[np.ix_(order + [i], order + [i])])[0][0]))
sizes = sorted({k for k in (1, 2, 3, 4, 6, 8, 12, 16, 20, 24, m) if k <= m}); st = {}
for k in sizes:
    s = order[:k] if k < m else list(range(m)); e, u = M.solve(H[np.ix_(s, s)], S[np.ix_(s, s)]); a = np.zeros(m); a[s] = u[:, 0]; st[k] = (float(e[0]), a)


def own(x):
    y, yh = M.images(x); _, ss, _, gs = M.kern(x, y[None], yh[None]); return ss[0], 2 * gs[0]


def report(x):
    ov = M.kern(x, M.Y, M.Yh, 0)[1]; s = own(x)[0]; hh = M.kern(x, *[q[None] for q in M.images(x)], 0)[0][0]
    return dict(w=float(s / (48 * 512)), E_reference=float(hh / s), overlap2={k: float((a @ ov) ** 2 / s) for k, (e, a) in st.items()})


a = st[m][1]


def f(v):
    x = v.reshape(n, -1); _, ss, _, gs = M.kern(x, M.Y, M.Yh); o, go = own(x); p = a @ ss; g = 2 * p * np.tensordot(a, gs, 1) / o - p * p * go / o ** 2
    return -p * p / o, -g.ravel()


out = dict(basis=sys.argv[1], h=h, E={k: v[0] for k, v in st.items()}, refs={})
old = M.norm(np.fromfile(sys.argv[2]).reshape(n, -1)); best = M.D[order[0]]; out["refs"]["old"] = report(old); out["refs"]["lowest_energy"] = report(best)
r = min((minimize(f, M.norm(x).ravel(), jac=True, method="L-BFGS-B", options=dict(maxiter=40)) for x in (best, old, M.D[order[1]])), key=lambda q: q.fun)
x = M.norm(r.x.reshape(n, -1)); out["refs"]["best_overlap"] = report(x); x.tofile(sys.argv[4]); json.dump(out, open(sys.argv[3], "w"), indent=1); print(json.dumps(out, indent=1))
print("overlap2 between the states of different size", {k: float((v[1] @ S @ a) ** 2) for k, v in st.items()})
