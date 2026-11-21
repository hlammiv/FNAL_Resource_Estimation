"""Check ed_smg.py at Lx = 2 against a brute-force Jordan-Wigner construction on 16 modes (dense)."""
import numpy as np, sys, itertools
sys.dont_write_bytecode = True
from ed_smg import *
from ladder import bonds
Lx, Ly = 2, 2; ns = Lx * Ly; nm = 4 * ns
def brute(arm, g, theta):
    conj = (False, False, True, True) if arm == "af" else (False, False, False, True)
    # sector basis: all states with the right (Q1, Q2)
    half = ns // 2
    q1 = lambda N: 3 * N[0] + 4 * N[1] + 5 * N[2]; q2 = lambda N: 5 * N[1] + 4 * N[2] + 3 * N[3]
    states = [s for s in range(1 << nm) if (lambda N: q1(N) == q1([half] * 4) and q2(N) == q2([half] * 4))([bin((s >> (I * ns)) & ((1 << ns) - 1)).count("1") for I in range(4)])]
    idx = {s: i for i, s in enumerate(states)}
    def app(s, ops):
        sg = 1
        for (mode, dag) in reversed(ops):
            if ((s >> mode) & 1) == dag:
                return None
            sg *= (-1) ** bin(s & ((1 << mode) - 1)).count("1"); s ^= 1 << mode
        return s, sg
    H = np.zeros((len(states), len(states)), complex)
    site = lambda x, y: (x % Lx) * Ly + y
    for I in range(4):
        a = (Q[I] * theta + np.pi) / Lx
        for (x, y, xp, yp, amp, dx) in bonds(Lx, Ly):
            t = np.conj(amp) if conj[I] else amp
            if dx: t = t * np.exp(1j * a)
            for s in states:
                r = app(s, [(I * ns + site(xp, yp), 1), (I * ns + site(x, y), 0)])
                if r: H[idx[r[0]], idx[s]] += t * r[1]
                r = app(s, [(I * ns + site(x, y), 1), (I * ns + site(xp, yp), 0)])
                if r: H[idx[r[0]], idx[s]] += np.conj(t) * r[1]
    for r_ in range(Lx):
        a = site(r_, Ly - 1); b = site(r_ + 1, Ly - 1)
        for ops, mv in (([(0, a, 0), (1, a, 1), (1, b, 1), (2, a, 0), (3, a, 0), (3, b, 0)], 4), ([(0, a, 0), (0, b, 0), (1, a, 0), (2, a, 1), (2, b, 1), (3, a, 0)], 2)):
            o = [(I * ns + s_, d) for (I, s_, d) in ops]; ph = g * np.exp(1j * mv * theta / Lx)
            for s in states:
                r = app(s, o)
                if r: H[idx[r[0]], idx[s]] += ph * r[1]; H[idx[s], idx[r[0]]] += np.conj(ph) * r[1]
    assert np.allclose(H, H.conj().T)
    return np.linalg.eigvalsh(H), len(states)
for arm in ("af", "ctl"):
    m = Model(Lx, 2, arm)
    for g in (0.0, 3.0):
        for th in (0.0, 0.3):
            eb, nb = brute(arm, g, th)
            mats = m.hop_mats(th)
            # dense matrix from matvec
            dim = m.dim; Hd = np.zeros((dim, dim), complex)
            for i in range(dim):
                e = np.zeros(dim, complex); e[i] = 1
                Hd[:, i] = m.flat(m.matvec(m.unflat(e), mats, g, th))
            ee = np.linalg.eigvalsh(Hd)
            E, E1, nit = lanczos_ground(m, mats, g, th, tol=1e-11)
            print(arm, g, th, "dims", nb, dim, "hermitian", np.allclose(Hd, Hd.conj().T), "E0 brute", eb[0], "tensor", ee[0], "lanczos", E,
                  "spectrum diff", np.max(np.abs(eb - ee)) if nb == dim else "n/a")
