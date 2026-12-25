"""Configuration mixing of determinants projected on zero momentum and cubic scalar (A1), one new determinant optimized at a
time against the energy of a chosen root (L-BFGS, gradients from mix.cpp). Every root is a variational upper bound to the
eigenvalue of the same index in the sector (Hylleraas-Undheim). Species symmetry SU(4), H from hamiltonian.json."""
import ctypes, itertools, json, os
import numpy as np
from scipy.optimize import minimize
P = ctypes.POINTER(ctypes.c_double); c = ctypes.c_double
ptr = lambda a: a.ctypes.data_as(P)    # noqa: E731


class Mix:
    def __init__(s, bindir, n, L, h, cut=1e-7):
        s.lib = ctypes.CDLL(os.path.abspath(bindir + "/libmix.so")); s.n, s.L, s.N, s.h, s.cut = n, L, L ** 3, h, cut
        x = np.array(np.unravel_index(np.arange(s.N), (L,) * 3)).T; s.x = x
        s.ops = [np.ravel_multi_index(((x[:, p] * np.array(g)) % L).T, (L,) * 3) for p in itertools.permutations(range(3)) for g in itertools.product((1, -1), repeat=3)]
        s.D, s.Y, s.Yh, s.H, s.S = np.zeros((0, n, s.N)), np.zeros((0, 48, n, s.N)), np.zeros((0, 48, n, 2, s.N)), np.zeros((0, 0)), np.zeros((0, 0))

    def images(s, x):
        y = np.ascontiguousarray(np.stack([x[:, o] for o in s.ops])); h = np.empty((48, s.n, 2, s.N))
        s.lib.transform(s.L, 48 * s.n, ptr(y), ptr(h)); return y, h

    def kern(s, x, Y, Yh, grad=1):
        m = len(Y); x = np.ascontiguousarray(x, float); H, S = np.zeros(m), np.zeros(m); q = m if grad else 1; gH, gS = np.zeros((q, s.n, s.N)), np.zeros((q, s.n, s.N)); h = s.h
        s.lib.kern(s.L, s.n, c(h["t"]), c(h["s"]), c(h["s3"]), c(h["c2"]), c(h["c3"]), ptr(x), m, 48, ptr(Y), ptr(Yh), ptr(H), ptr(S), ptr(gH), ptr(gS), c(s.cut), grad)
        return H, S, gH, gS

    def norm(s, x):
        return np.linalg.qr(x.reshape(s.n, -1).T)[0].T

    def solve(s, H=None, S=None, cut=1e-7):
        H = s.H if H is None else H; S = s.S if S is None else S
        d = 1 / np.sqrt(np.diag(S)); w, u = np.linalg.eigh(S * np.outer(d, d)); k = w > cut; X = (u[:, k] / np.sqrt(w[k])) * d[:, None]
        e, v = np.linalg.eigh(X.T @ H @ X); return e, X @ v

    def objective(s, v, root):
        x = v.reshape(s.n, s.N); y, yh = s.images(x); m = len(s.D)
        Y = np.concatenate([s.Y, y[None]]) if m < 1 else s.Yb; Yh = np.concatenate([s.Yh, yh[None]]) if m < 1 else s.Yhb
        if m:
            Y[m], Yh[m] = y, yh
        hh, ss, gH, gS = s.kern(x, Y, Yh); H, S = np.zeros((m + 1,) * 2), np.zeros((m + 1,) * 2)
        H[:m, :m], S[:m, :m] = s.H, s.S; H[m], H[:, m], S[m], S[:, m] = hh, hh, ss, ss
        e, u = s.solve(H, S); r = min(root, len(e) - 1); a = u[:, r]; E = e[r]
        g = 2 * a[m] * np.tensordot(a, gH - E * gS, 1); return E, g.ravel(), hh, ss

    def add(s, x0, root=0, maxiter=40):
        m = len(s.D)
        if m:
            s.Yb = np.concatenate([s.Y, np.zeros((1, 48, s.n, s.N))]); s.Yhb = np.concatenate([s.Yh, np.zeros((1, 48, s.n, 2, s.N))])
        x = s.norm(x0)
        if maxiter:
            x = s.norm(minimize(lambda v: s.objective(v, root)[:2], x.ravel(), jac=True, method="L-BFGS-B", options=dict(maxiter=maxiter, maxcor=15)).x)
        E, g, hh, ss = s.objective(x.ravel(), root); H, S = np.zeros((m + 1,) * 2), np.zeros((m + 1,) * 2)
        H[:m, :m], S[:m, :m] = s.H, s.S; H[m], H[:, m], S[m], S[:, m] = hh, hh, ss, ss; s.H, s.S = H, S
        y, yh = s.images(x); s.D = np.concatenate([s.D, x[None]]); s.Y = np.concatenate([s.Y, y[None]]); s.Yh = np.concatenate([s.Yh, yh[None]]); return E

    def start(s, rng, kind):
        """New start: a random smooth distortion of an existing determinant, or a random cluster arrangement."""
        x = s.x - s.L // 2; L = s.L
        if kind == "distort" and len(s.D):
            e, u = s.solve(); p = np.abs(u[:, 0] * np.sqrt(np.diag(s.S))); y = s.D[rng.choice(len(s.D), p=p / p.sum())]
            f = np.zeros(s.N)
            for _ in range(4):
                k = rng.integers(-2, 3, 3); f += rng.normal() * np.cos(2 * np.pi * (s.x @ k) / L + rng.uniform(0, 6.3))
            z = y * np.exp(0.35 * f); return z + 0.1 * rng.normal() * np.stack([np.roll(q.reshape(L, L, L), 1, axis=int(rng.integers(3))).ravel() for q in y])
        r = rng.normal(size=(s.n, 3)) * rng.choice([0.6, 1.0, 1.5, 2.0]); r -= r.mean(0); d = (x[None] - r[:, None] + L / 2) % L - L / 2
        return np.exp(-(d ** 2).sum(2) / (2 * rng.uniform(0.6, 1.8)))

    def save(s, f):
        np.savez(f, D=s.D, H=s.H, S=s.S, h=json.dumps(s.h))

    def load(s, f, m=None):
        z = np.load(f); D = z["D"][:m]; k = [s.images(x) for x in D]; s.D, s.H, s.S = D, z["H"][:m, :m], z["S"][:m, :m]; s.Y = np.stack([q[0] for q in k]); s.Yh = np.stack([q[1] for q in k])

    def reload(s, D):
        """Same determinants under the current H: recompute all kernels."""
        k = [s.images(x) for x in D]; s.D = np.array(D); s.Y = np.stack([q[0] for q in k]); s.Yh = np.stack([q[1] for q in k]); m = len(D); H, S = np.zeros((m, m)), np.zeros((m, m))
        for i in range(m):
            hh, ss, _, _ = s.kern(s.D[i], s.Y[:i + 1], s.Yh[:i + 1], 0); H[i, :i + 1] = H[:i + 1, i] = hh; S[i, :i + 1] = S[:i + 1, i] = ss
        s.H, s.S = H, S
