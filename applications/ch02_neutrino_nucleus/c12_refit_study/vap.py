"""Momentum-projected variational trial with K determinants (energy and gradient from vap.cpp, L-BFGS).
Model keys: t; Cf, s, C0, C1 (pair table), D, Q (on site); st, c2, s3, c3, c4 (smeared densities); res = 1 for the resummed form."""
import ctypes, os
import numpy as np
from scipy.optimize import minimize
from fewbody import pair_table
from hf import solve

LIB = None


def lib(bindir):
    global LIB
    if LIB is None:
        LIB = ctypes.CDLL(os.path.abspath(bindir + "/libvap.so")); LIB.vap.restype = ctypes.c_double
    return LIB


def energy(x, bindir, n, K, L, t, Cf=0.0, s=0.0, C0=0.0, C1=0.0, D=0.0, Q=0.0, st=0.0, c2=0.0, c3=0.0, c4=0.0, s3=None, res=0):
    U = pair_table(L, Cf, s, C1); U[0, 0, 0] += C0; U = U.ravel().copy()
    g = np.zeros_like(x); nm = ctypes.c_double()
    P = ctypes.POINTER(ctypes.c_double); c = ctypes.c_double
    e = lib(bindir).vap(L, n, K, c(t), U.ctypes.data_as(P), c(D), c(Q), x.ctypes.data_as(P), g.ctypes.data_as(P), ctypes.byref(nm), None, None, c(st), c(c2), c(c3), c(c4), c(st if s3 is None else s3), int(res), 0)
    return e, g


def kernels(x, bindir, n, K, L, t, rows=0, Cf=0.0, s=0.0, C0=0.0, C1=0.0, D=0.0, Q=0.0, st=0.0, c2=0.0, c3=0.0, c4=0.0, s3=None, res=0):
    """H and S matrices between K momentum-projected determinants (rows > 0: only the first rows are filled)."""
    U = pair_table(L, Cf, s, C1); U[0, 0, 0] += C0; U = U.ravel().copy(); x = np.ascontiguousarray(x, float).ravel()
    g = np.zeros_like(x); nm = ctypes.c_double(); H, S = np.zeros((K, K)), np.zeros((K, K))
    P = ctypes.POINTER(ctypes.c_double); c = ctypes.c_double; f = lambda a: a.ctypes.data_as(P)    # noqa: E731
    lib(bindir).vap(L, n, K, c(t), f(U), c(D), c(Q), f(x), f(g), ctypes.byref(nm), f(H), f(S), c(st), c(c2), c(c3), c(c4), c(st if s3 is None else s3), int(res), rows)
    return H, S


def optimize(bindir, n, K, L, seed=1, maxiter=150, start=None, **p):
    """Adds determinants one at a time, each time optimizing all orbitals."""
    rng = np.random.default_rng(seed); hist = []
    if start is None:
        ehf, phi, _ = solve(n, L, starts=2, nit=150, **p)
        hist.append(ehf); x = phi.ravel().copy()
    else:
        x = np.asarray(start).ravel().copy()
    k0 = x.size // (n * L ** 3)
    for k in range(k0, K + 1):
        if k > k0:
            y = x[: n * L ** 3].reshape(n, L, L, L)
            # new determinant: first one with random smooth distortion
            r = np.stack(np.meshgrid(*[np.arange(L) - L // 2] * 3, indexing="ij"))
            f = np.exp(np.tensordot(rng.normal(size=3) * 0.25, r, 1) * (1 if k % 2 else -1) - rng.normal() * 0.05 * (r ** 2).sum(0))
            z = np.stack([o * f + 0.2 * np.roll(o, 1, axis=int(rng.integers(3))) for o in y])
            z = np.linalg.qr(z.reshape(n, -1).T)[0].T
            x = np.concatenate([x, 0.7 * z.ravel()])
        o = minimize(lambda v: energy(v, bindir, n, k, L, **p), x, jac=True, method="L-BFGS-B", options=dict(maxiter=maxiter, maxcor=20, ftol=1e-9))
        x = o.x; hist.append(float(o.fun))
    x = x.reshape(K, n, L ** 3)
    return hist[-1], x, hist
