"""Exact ground states of A = 4, 8, 12 in the SU(4) contact model on 2^3, to test the fixed-node code (gfmc.cpp).

Species-number sector n per species, dimension C(8,n)^4 (up to 9.8e6). On two sites both neighbours are the same site,
so each hop counts twice, as in the periodic formula used everywhere else. Writes ed2cubed.json.
"""
import itertools, json, os
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import LinearOperator, eigsh
HERE = os.path.dirname(os.path.abspath(__file__))
T, C, D3 = 10.5794, (-93.62603676576626 - 82.19588249227264) / 2, 126.95408872270792
out = {}
for n in (1, 2, 3):
    states = list(itertools.combinations(range(8), n))
    idx = {s: i for i, s in enumerate(states)}
    d = len(states)
    K = np.zeros((d, d))
    for s in states:
        K[idx[s], idx[s]] = 6 * T * n
        for p, a in enumerate(s):
            for ax in range(3):
                b = a ^ (1 << ax)
                if b in s:
                    continue
                new = list(s); new[p] = b
                perm = sorted(range(n), key=lambda i: new[i])
                sign = (-1) ** sum(perm[i] > perm[j] for i in range(n) for j in range(i + 1, n))
                K[idx[tuple(sorted(new))], idx[s]] -= 2 * T * sign
    occ = np.zeros((d, 8), np.int8)
    for s in states:
        occ[idx[s], list(s)] = 1
    o2 = (occ[:, None, :] + occ[None, :, :]).reshape(d * d, 8)
    vs = np.array([C * m * (m - 1) / 2 + D3 * m * (m - 1) * (m - 2) / 6 for m in range(5)])
    V = np.empty((d * d, d * d), np.float32 if n == 3 else np.float64)
    for i in range(d * d):
        V[i] = vs[o2[i] + o2].sum(1)
    V = V.reshape((d,) * 4)

    def mv(v):
        v = v.reshape((d,) * 4)
        y = V * v
        for ax in range(4):
            y = y + np.moveaxis(np.tensordot(K, v, axes=(1, ax)), 0, ax)
        return y.ravel()
    v0 = np.random.default_rng(0).normal(size=d ** 4)
    e, _ = eigsh(LinearOperator((d ** 4,) * 2, matvec=mv, dtype=float), k=2, which="SA", v0=v0, tol=1e-8)
    out[f"A{4*n}"] = dict(dim=d ** 4, E0=float(min(e)), E1=float(max(e)))
    print(4 * n, out[f"A{4*n}"], flush=True)
json.dump(out, open(os.path.join(HERE, "ed2cubed.json"), "w"), indent=1)
