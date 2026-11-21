"""Trotter-step test on the smallest interacting ladder (Lx = 2, Ly = 2, 4 flavors, six-fermion terms, dim 1360 in the
half-filling charge sector, background twist theta = 0.3).  Groups of mutually commuting terms: per flavor x-bonds by parity,
y-bonds, four diagonal classes; six-fermion terms by bond parity and channel.  Compares the lowest quasi-energy gaps of
(a) one first-order sweep of step dt and (b) one palindromic second-order step of length 2 dt (same cost per unit time)
with exact diagonalization."""
import numpy as np, sys, time
sys.dont_write_bytecode = True
from ed_smg import *
from ladder import bonds
np.set_printoptions(precision=5, suppress=True, linewidth=150)
Lx, Ly = 2, 2; th = 0.3
m = Model(Lx, Ly, "af"); dim = m.dim
def dense(fn):
    H = np.zeros((dim, dim), complex)
    for i in range(dim):
        e = np.zeros(dim, complex); e[i] = 1; H[:, i] = m.flat(fn(m.unflat(e)))
    return H
def hop_group(I, sel):
    ns = m.ns; a = (Q[I] * th + np.pi) / Lx
    h = np.zeros((ns, ns), complex)
    for k, (x, y, xp, yp, amp, dx) in enumerate(bonds(Lx, Ly)):
        if not sel(k, x, y, xp, yp, dx): continue
        t = np.conj(amp) if m.conj[I] else amp
        if dx: t = t * np.exp(1j * a)
        h[m.site(xp, yp), m.site(x, y)] += t; h[m.site(x, y), m.site(xp, yp)] += np.conj(t)
    mats = {}
    for J in range(4):
        for n in sorted({s[J] for s in m.secs}):
            cf = m.cfg[n]; rk = m.rank[n]; M = np.zeros((len(cf), len(cf)), complex)
            if J == I:
                for i in range(ns):
                    for j in range(ns):
                        if h[i, j] == 0: continue
                        for s in cf:
                            r = m.loc_apply(s, [(i, 1), (j, 0)])
                            if r is not None: M[rk[r[0]], rk[s]] += h[i, j] * r[1]
            mats[(J, n)] = M
    return dense(lambda v: m.matvec(v, mats, 0.0, th))
classes = [lambda k, x, y, xp, yp, dx: dx == 1 and y == yp and x % 2 == 0, lambda k, x, y, xp, yp, dx: dx == 1 and y == yp and x % 2 == 1,
           lambda k, x, y, xp, yp, dx: dx == 0,
           lambda k, x, y, xp, yp, dx: dx == 1 and yp == y + 1 and x % 2 == 0, lambda k, x, y, xp, yp, dx: dx == 1 and yp == y + 1 and x % 2 == 1,
           lambda k, x, y, xp, yp, dx: dx == 1 and yp == y - 1 and x % 2 == 0, lambda k, x, y, xp, yp, dx: dx == 1 and yp == y - 1 and x % 2 == 1]
for g in (5.5,):
    groups = [hop_group(I, c) for I in range(4) for c in classes]
    zero = {(J, n): np.zeros((len(m.cfg[n]),) * 2, complex) for J in range(4) for n in sorted({s[J] for s in m.secs})}
    allterms = m.terms
    for par in (0, 1):
        for ch in (0, 1):
            m.terms = [t for i, t in enumerate(allterms) if (i // 2) % 2 == par and i % 2 == ch]
            groups.append(dense(lambda v: m.matvec(v, zero, g, th)))
    m.terms = allterms
    H = sum(groups); assert np.allclose(H, H.conj().T)
    e, v = np.linalg.eigh(H)
    print(f"g = {g}: exact lowest levels minus E0: {e[1:6] - e[0]},  spectral width {e[-1]-e[0]:.1f}, groups {len(groups)}")
    eg = [np.linalg.eigh(G) for G in groups]
    def U(G, dt):
        w, V = G; return (V * np.exp(-1j * dt * w)) @ V.conj().T
    for dt in (0.1, 0.05, 0.025):
        S1 = np.eye(dim, dtype=complex)
        for G in eg: S1 = U(G, dt) @ S1
        S2 = np.eye(dim, dtype=complex)
        for G in eg: S2 = U(G, dt) @ S2
        for G in reversed(eg): S2 = U(G, dt) @ S2
        out = []
        for nm, S, tau in (("first order, step dt", S1, dt), ("second order, step 2 dt", S2, 2 * dt)):
            w, W = np.linalg.eig(S); q = -np.angle(w) / tau
            ov = np.abs(v[:, :4].conj().T @ W) ** 2
            idx = ov.argmax(1); qe = q[idx]
            gaps = np.mod(qe[1:] - qe[0] + np.pi / tau, 2 * np.pi / tau) - np.pi / tau
            out.append(f"{nm}: gaps {gaps}, rel err {np.abs(gaps/(e[1:4]-e[0]) - 1)}, overlaps {ov.max(1)}")
        print(f"  dt = {dt}:\n    " + "\n    ".join(out))
