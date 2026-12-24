"""Effective model of n alphas on L^3 as bosons, to read the finite-volume spectrum of A = 8 and 12.

Hopping t_a from the exact alpha dispersion E4(q) - E4(0) (ed4q). A repulsion of strength U in three shapes (a sphere of
radius sqrt(5) sites and Gaussians of width 1.5 and 2.2 sites), U fixed by E8 - 2 E4 from gfmc. An on-site repulsion alone
cannot give the computed shift at any strength. Then the three-boson problem is solved exactly in
relative coordinates at P = 0. Gives a prediction for E12 - 3 E4 (a test against gfmc) and the lowest P = 0 excitations.
Usage: alpha_gas.py L dE_disp(q=1) dE8 [dE8_err]   -> alpha_gas.json
"""
import json, os, sys
import numpy as np
from scipy.optimize import brentq
from scipy.sparse.linalg import LinearOperator, eigsh
HERE = os.path.dirname(os.path.abspath(__file__))
L, dq, dE8 = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3])
err = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
N = L ** 3
ta = dq / (2 * (1 - np.cos(2 * np.pi / L)))
k = 2 * np.pi * np.arange(L) / L
e = 2 * ta * (1 - np.cos(k))
ek = (e[:, None, None] + e[None, :, None] + e[None, None, :]).ravel()
X = np.array(np.unravel_index(np.arange(N), (L, L, L))).T
d2 = (np.minimum(X, L - X) ** 2).sum(1)
DIF = np.ravel_multi_index(((X[:, None] - X[None]) % L).transpose(2, 0, 1), (L, L, L))


def fk(v, g, ax):
    s = v.shape
    return np.fft.ifftn(np.fft.fftn(v, axes=ax) * g, axes=ax).real.reshape(s)


def two(pot, nev=1):
    op = LinearOperator((N, N), matvec=lambda v: fk(v.reshape(L, L, L), 2 * ek.reshape(L, L, L), (0, 1, 2)).ravel() + pot * v.ravel(), dtype=float)
    v0 = 1 + 0.05 * np.random.default_rng(3).normal(size=N)                # keeps the A1 ground state in the Krylov space
    w = eigsh(op, k=max(nev, 2), v0=v0, which="SA", return_eigenvectors=False, tol=1e-9)
    return np.sort(w)


def three(pot, nev):
    sh = (L,) * 6
    neg = np.ravel_multi_index(((-(X[:, None] + X[None])) % L).transpose(2, 0, 1), (L, L, L))
    g = (ek[:, None] + ek[None, :] + ek[neg]).reshape(sh)
    P = pot[:, None] + pot[None, :] + pot[DIF]
    neg1 = np.ravel_multi_index(((-X) % L).T, (L, L, L))
    a = np.arange(N)

    def sym(v):                                                        # Bose symmetrization of psi(r1-r3, r2-r3)
        v = v.reshape(N, N); v = (v + v.T) / 2
        # exchange 1<->3: (x, y) -> (-x, y-x); 2<->3: (x, y) -> (x-y, -y)
        w = v[neg1[a][:, None], DIF.T]
        z = v[DIF, neg1[a][None, :]]
        return ((v + w + z) / 3).ravel()

    def mv(v):
        v = v.reshape(N, N)
        y = fk(v.reshape(sh), g, tuple(range(6))).reshape(N, N) + P * v
        return sym(y) + 400 * (v.ravel() - sym(v))
    op = LinearOperator((N * N,) * 2, matvec=mv, dtype=float)
    v0 = sym(np.random.default_rng(0).normal(size=N * N) * 0.05 + 1)
    w, u = eigsh(op, k=nev, which="SA", v0=v0, tol=1e-6)
    i = np.argsort(w)
    A1 = []
    rot = [np.ravel_multi_index(X[:, p].T, (L, L, L)) for p in ((1, 2, 0), (2, 0, 1), (1, 0, 2))]
    for j in i:
        v = u[:, j].reshape(N, N)
        A1.append(float(np.mean([abs(np.vdot(v, v[r][:, r])) for r in rot])))
    return w[i], [A1[j] for j in range(len(i))]


res = dict(L=L, alpha_dispersion_MeV=dq, t_alpha=ta, dE8=dE8, dE8_err=err, free_gap_P0=2 * dq, models={})
for name, shape in dict(sphere_r2_5=(d2 <= 5) * 1.0, gauss_1p5=np.exp(-d2 / 4.5), gauss_2p2=np.exp(-d2 / 9.68)).items():
    f = lambda U: two(U * shape)[0] - dE8                              # noqa: E731
    try:
        U = brentq(f, 0, 3000, xtol=1e-6)
    except ValueError:
        res["models"][name] = dict(note=f"largest shift {f(3000)+dE8:.3f} MeV, below the target"); print(name, res["models"][name]); continue
    w2 = two(U * shape, 8)
    w3, a1 = three(U * shape, 8)
    res["models"][name] = dict(U=U, two_alpha_levels=[float(x) for x in w2], three_alpha_levels=[float(x) for x in w3], cubic_overlap=a1,
                               dE12_pred=float(w3[0]), first_gap_P0=float(w3[1] - w3[0]))
    print(name, res["models"][name], flush=True)
json.dump(res, open(os.path.join(HERE, f"alpha_gas_L{L}.json"), "w"), indent=1)
