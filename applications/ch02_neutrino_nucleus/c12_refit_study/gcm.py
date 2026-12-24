"""Configuration mixing of momentum-projected determinants in the cubic-scalar (A1) sector: energy, A1 excitation spectrum and a
symmetrized multi-determinant trial for fn.cpp. Pool: the optimized determinants plus all local minima of vap_scan.best and
three-alpha arrangements, unoptimized. Usage: gcm.py bindir n L '{model}' out poolsize file.orb:K [file.orb:K ...]"""
import json, sys
import numpy as np
from scipy.linalg import eigh
from orient import images
from vap import kernels, optimize
from vap_scan import starts


def a1(pool, W, n, L, p):
    """A1 kernels between pool members: sum over the 48 cubic images on the right."""
    m = len(pool); H, S = np.zeros((m, m)), np.zeros((m, m))
    for j, q in enumerate(pool):
        im = images(q, L); x = np.array(pool + im)
        h, s = kernels(x, W, n, len(x), L, rows=m, **p)
        H[:, j] = h[:m, m:].sum(1); S[:, j] = s[:m, m:].sum(1)
    return (H + H.T) / 2, (S + S.T) / 2


def solve(H, S, cut=1e-4):
    d = 1 / np.sqrt(np.diag(S)); H, S = H * np.outer(d, d), S * np.outer(d, d)
    w, u = np.linalg.eigh(S); k = w > cut; X = u[:, k] / np.sqrt(w[k])
    e, v = np.linalg.eigh(X.T @ H @ X)
    return e, (X @ v) * d[:, None], S


if __name__ == "__main__":
    W, n, L, p, out, m = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), json.loads(sys.argv[4]), sys.argv[5], int(sys.argv[6])
    pool = []
    for a in sys.argv[7:]:
        f, k = a.split(":"); pool += list(np.fromfile(f).reshape(int(k), n, L ** 3))
    k0 = len(pool); rng = np.random.default_rng(11); mins = []
    for v in starts(n, L, rng, m):
        E, x, _ = optimize(W, n, 1, L, start=v, maxiter=int(rng.choice([15, 60, 300])), **p); mins.append(E); pool.append(x[0])
    pool = [np.linalg.qr(q.T)[0].T for q in pool]
    H, S = a1(pool, W, n, L, p)
    print("single-determinant energies after A1 projection", np.round(np.diag(H) / np.diag(S), 2)[:12])
    for c in (1e-2, 1e-3, 1e-4):
        e, v, s = solve(H, S, c); print("cut", c, "A1 spectrum", np.round(e[:6], 2), flush=True)
    e, v, s = solve(H, S, 1e-3); c = v[:, 0]; nrm = c @ S @ c
    g = [(float((S[i] @ c) ** 2 / S[i, i] / nrm)) for i in range(len(pool))]
    print("overlap^2 of each A1-projected determinant with the mixed state", np.round(g, 3))
    e1, v1, _ = solve(H[:k0, :k0], S[:k0, :k0], 1e-4); print("optimized set only", e1); c = v1[:, 0]
    orb, co = [], []
    for i in range(k0):
        for q in images(pool[i], L):
            orb.append(q); co.append(c[i])
    # drop repeated images
    key = {}; 
    for q, w in zip(orb, co):
        r = tuple(np.round((q ** 2).sum(0), 6)); key[r] = (q, key.get(r, (q, 0))[1] + w)
    np.array([k[0] for k in key.values()]).tofile(out + ".orb"); np.array([k[1] for k in key.values()]).tofile(out + ".coef"); print("trial determinants", len(key))
