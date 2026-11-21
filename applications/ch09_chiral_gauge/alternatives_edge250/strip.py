"""Strip (Shamir slab) version: ring of L sites (antiperiodic) times W rows s = 0..W-1, wall at s=0, mirror at s=W-1.
Rim holonomy theta on the x-links of rows s < s0 (a copy of the boundary layer, as in Grabowska 2611.13886 End Matter E and
the unflowed rows of Dang-Karur-Sen 2606.05306), identity links on rows s >= s0, so the flux sits in the plaquette row
between s0-1 and s0.  Control: s-independent holonomy (ordinary domain-wall fermions).  Pump from the exact ground state,
Trotterized as the counted circuit (five layers per sweep, alternating order)."""
import numpy as np, sys
from wil import s1, s2, s3, G
from pump_rt import expl, sched
np.set_printoptions(linewidth=220, precision=3, suppress=True)


def H_strip(W, L, qth=0.0, s0=None, M=1.0, r=1.0, chir=1, parts=False, lam=1.0):
    N = W * L
    idx = lambda x, s: x * W + s
    s0 = W if s0 is None else s0
    Hon = np.kron(np.eye(N), chir * (M - 2 * r) * s3)
    lay = {k: np.zeros((2 * N, 2 * N), complex) for k in ("xe", "xo", "ye", "yo")}
    for x in range(L):
        for s in range(W):
            a = idx(x, s)
            b = idx((x + 1) % L, s)
            ph = np.exp(1j * (qth / L if s < s0 else 0.0)) * (-1.0 if x == L - 1 else 1.0)   # antiperiodic
            B = s3 @ (G[0] + chir * r * np.eye(2)) / 2 * ph * lam
            Lr = lay["xe" if x % 2 == 0 else "xo"]
            Lr[2 * a:2 * a + 2, 2 * b:2 * b + 2] += B; Lr[2 * b:2 * b + 2, 2 * a:2 * a + 2] += B.conj().T
            if s + 1 < W:
                b = idx(x, s + 1)
                B = s3 @ (G[1] + chir * r * np.eye(2)) / 2 * lam
                Lr = lay["ye" if s % 2 == 0 else "yo"]
                Lr[2 * a:2 * a + 2, 2 * b:2 * b + 2] += B; Lr[2 * b:2 * b + 2, 2 * a:2 * a + 2] += B.conj().T
    if parts:
        return Hon, lay
    return Hon + sum(lay.values())


def rows(phi, W, L):
    w = (np.abs(phi) ** 2).reshape(L, W, 2, -1).sum((0, 2, 3))
    return w


def row_var(phi, W, L, srows):
    P = phi @ phi.conj().T
    idx = np.array([2 * (x * W + s) + k for x in range(L) for s in srows for k in (0, 1)])
    PR = P[np.ix_(idx, idx)]
    return (np.trace(PR) - np.trace(PR @ PR)).real


def pump(W, L, qth, s0, dt=0.25, n_pump=16, M=1.0, chir=1, on=True):
    e, v = np.linalg.eigh(H_strip(W, L, M=M, chir=chir))
    N = W * L
    phi = v[:, :N].astype(complex)
    order = ["on", "xe", "xo", "ye", "yo"]
    for k in range(n_pump):
        th = qth * sched((k + 0.5) / n_pump) if on else 0.0
        Hon, lay = H_strip(W, L, qth=th, s0=s0, M=M, chir=chir, parts=True)
        mats = {"on": Hon, **lay}
        for name in (order if k % 2 == 0 else order[::-1]):
            phi = expl(mats[name], dt) @ phi
    return phi


if __name__ == "__main__":
    for W, L, s0 in [(4, 16, 2), (6, 16, 3), (4, 24, 2)]:
        e = np.linalg.eigvalsh(H_strip(W, L))
        N = W * L
        print(f"\n== strip W={W} L={L} (qubits/species {2*N}); half-filling gap {e[N]-e[N-1]:.3f}; in-gap levels |E|<0.9: {(np.abs(e)<0.9).sum()}")
        for dt, n_pump in [(0.25, 12), (0.25, 16), (0.25, 24)]:
            if L == 24 and n_pump != 16: continue
            line = []
            for name, kw in [("step profile", dict(s0=s0)), ("s-independent (vector-like DW)", dict(s0=W)),
                             ("trivial M=-1, step", dict(s0=s0, M=-1.0)), ("chir=-1, step", dict(s0=s0, chir=-1))]:
                p1 = pump(W, L, 2 * np.pi, dt=dt, n_pump=n_pump, **kw); p0 = pump(W, L, 0.0, dt=dt, n_pump=n_pump, on=False, **kw)
                d = rows(p1, W, L) - rows(p0, W, L)
                line.append(f"     {name:32s} dN by row: {np.round(d, 3)}")
            print(f"   dt={dt} sweeps={n_pump}:"); print("\n".join(line))
        p0 = pump(W, L, 0.0, s0, on=False)
        print(f"   Var(N) per shot: wall row 0: {row_var(p0, W, L, [0]):.2f}, rows 0..{s0-1}: {row_var(p0, W, L, list(range(s0))):.2f}, far row: {row_var(p0, W, L, [W-1]):.2f}")
        # static adiabatic reference (fixed N ground state at q theta = 2 pi)
        e1, v1 = np.linalg.eigh(H_strip(W, L, qth=2 * np.pi, s0=s0)); e0, v0 = np.linalg.eigh(H_strip(W, L))
        print(f"   static (fixed-N ground state) step profile dN by row: {np.round(rows(v1[:, :N], W, L) - rows(v0[:, :N], W, L), 3)}")
        if (W, L) == (4, 16):
            print("   common field theta_max = 2 pi/5, step profile, 16 sweeps: dN(row 0), dN(far row)")
            tot = {}
            for q, ch in [(3, 1), (4, 1), (5, -1), (5, 1)]:
                p1 = pump(W, L, 2 * np.pi * q / 5, s0, chir=ch); p0 = pump(W, L, 0.0, s0, chir=ch, on=False)
                d = rows(p1, W, L) - rows(p0, W, L); tot[(q, ch)] = d
                print(f"     q={q} chir={ch:+d}: rows {np.round(d,3)}")
            af = 3 * tot[(3, 1)] + 4 * tot[(4, 1)] + 5 * tot[(5, -1)]; an = 3 * tot[(3, 1)] + 4 * tot[(4, 1)] + 5 * tot[(5, 1)]
            print(f"     gauge charge by row, anomaly-free {{L3,L4,R5}}: {np.round(af,3)}")
            print(f"     gauge charge by row, anomalous   {{L3,L4,L5}}: {np.round(an,3)}")
