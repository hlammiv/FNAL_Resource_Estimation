"""Exact ground states and product-formula bias of the charge correlator for A = 3 and 4 in the full chapter model.

A = 3: the repository's Triton class. A = 4: labeled p p n n, total spin 0, two spin functions (the [2,2] irrep of S4),
relative coordinates r1-r4, r2-r4, r3-r4. Symmetric V/2 K V/2 steps, tau = 0.2 MeV^-1, q = 2 pi/(L a).
C(tau) = <0|J+ exp(-i(H-E0)tau) J|0>, J = (1/Z) sum_p exp(i q x_p). The exact reference is a Lanczos spectral sum.
Two biases are recorded: 'bias' uses the exact E0 as reference phase (the chapter's definition), and 'bias_shifted' uses the
energy of the ground state under the same product formula (phase of <0|S^n|0>), which removes the part common to both states.
Also <W> for H_eff = H + dt^2 W, W = [V,[V,K]]/24 - [K,[K,V]]/12.
Usage: trotter_fewbody.py A L dt [dt ...]     appends to trotter_fewbody.json
"""
import json, os, sys
sys.dont_write_bytecode = True
import numpy as np
import scipy.fft as sf
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "2033_model_study"))
from triton import Triton                                              # noqa: E402
CT, CS, D3, T = -93.62603676576626, -82.19588249227264, 126.95408872270792, 10.5794
CB, DC = (CT + CS) / 2, (CT - CS) / 2
NW = int(os.environ.get("OMP_NUM_THREADS", 2))
TAUS = (0.05, 0.1, 0.2)


class Alpha:
    """psi[s, a, b, c], s = 0: singlet_pp singlet_nn, s = 1: (triplet triplet)_0."""
    def __init__(s, L):
        s.L, s.N = L, L ** 3
        N = s.N
        s.shape = (2,) + (L,) * 9
        k = 2 * np.pi * np.arange(L) / L
        e = 2 * T * (1 - np.cos(k))
        s.e1 = (e[:, None, None] + e[None, :, None] + e[None, None, :]).ravel()
        kx = np.array(np.unravel_index(np.arange(N), (L, L, L))).T
        s.x = kx
        s.kdiff = np.ravel_multi_index(((kx[:, None] + kx[None]) % L).transpose(2, 0, 1), (L, L, L))   # k1+k2 index
        s.eps = e
        r3 = np.sqrt(3) / 2
        s.P = [np.diag([-1., 1.]), np.array([[.5, r3], [r3, -.5]]), np.array([[.5, -r3], [-r3, -.5]])]
        # configurations with coincidences: pair types (12|34), (13|24), (14|23)
        a, b, c = np.ogrid[:N, :N, :N]
        m = [(a == b).astype(np.int8) + (c == 0), (a == c).astype(np.int8) + (b == 0), (a == 0).astype(np.int8) + (b == c)]
        m = [np.broadcast_to(q, (N, N, N)) for q in m]
        e2 = (m[0] + m[1] + m[2]).astype(np.int8)
        s.cls = {}
        for t in range(3):
            for w in (1, 2):
                idx = np.flatnonzero((m[t] == w) & (e2 == w))
                s.cls[(t, w)] = idx
        s.scalar = {3: np.flatnonzero(e2 == 3), 6: np.flatnonzero(e2 == 6)}     # triple, quadruple: SWAP sum is zero
        s.vs = {3: 3 * CB + D3, 6: 6 * CB + 4 * D3}

    def ek(s, q=0):                                                    # kinetic energy grid, total momentum index q along x
        N = s.N
        tot = (q - s.x[:, None, None, :]).astype(np.int64)
        g = s.kdiff
        L = s.L
        # particle 4 momentum = q - k1 - k2 - k3
        k12 = g                                                        # (N,N)
        neg = np.ravel_multi_index(((np.array([q, 0, 0]) - s.x) % L).T, (L, L, L))
        e4 = s.e1[neg]                                                 # function of k1+k2+k3
        out = np.empty((N, N, N))
        for a in range(N):
            out[a] = e4[g[k12[a]]] + s.e1[a] + s.e1[:, None] + s.e1[None, :]
        del tot
        return out

    def V(s, v):
        y = np.zeros_like(v)
        for (t, w), idx in s.cls.items():
            y[:, idx] = (w * (CB * np.eye(2) + DC * s.P[t])) @ v[:, idx]
        for e2, idx in s.scalar.items():
            y[:, idx] = s.vs[e2] * v[:, idx]
        return y

    def expV(s, v, dt):
        for (t, w), idx in s.cls.items():
            lam, u = np.linalg.eigh(w * (CB * np.eye(2) + DC * s.P[t]))
            v[:, idx] = ((u * np.exp(-1j * dt * lam)) @ u.T) @ v[:, idx]
        for e2, idx in s.scalar.items():
            v[:, idx] *= np.exp(-1j * dt * s.vs[e2])
        return v

    def applyK(s, v, g):
        f = sf.fftn(v.reshape(s.shape), axes=tuple(range(1, 10)), workers=NW)
        f *= g.reshape(s.shape[1:])
        return sf.ifftn(f, axes=tuple(range(1, 10)), workers=NW, overwrite_x=True).reshape(2, -1)

    def insertion(s, v):
        ph = np.exp(2j * np.pi * s.x[:, 0] / s.L)
        N = s.N
        w = (0.5 * (ph[:, None, None] + ph[None, :, None]))
        return (v.reshape(2, N, N, N) * w).reshape(2, -1)


class Tri:
    def __init__(s, L):
        s.L = L
        s.m = {0: Triton(L, CT, CS, D3), 1: Triton(L, CT, CS, D3, q=2 * np.pi / L)}
        s.shape = (3,) + (L,) * 6

    def ek(s, q=0):
        return s.m[q].ek

    def V(s, v):
        m = s.m[0]
        y = np.zeros_like(v).reshape(3, m.m, m.m)
        v = v.reshape(3, m.m, m.m)
        y[:, 0, :] += m.pair[0] @ v[:, 0, :]
        y[:, :, 0] += m.pair[1] @ v[:, :, 0]
        y[:, m.diag, m.diag] += m.pair[2] @ v[:, m.diag, m.diag]
        y[:, 0, 0] += m.D * v[:, 0, 0]
        return y.reshape(3, -1)

    def expV(s, v, dt):
        return s.m[0].potential(v.reshape(3, s.m[0].m, s.m[0].m), dt).reshape(3, -1)

    def applyK(s, v, g):
        f = sf.fftn(v.reshape(s.shape), axes=tuple(range(1, 7)), workers=NW)
        f *= g.reshape(s.shape[1:])
        return sf.ifftn(f, axes=tuple(range(1, 7)), workers=NW).reshape(3, -1)

    def insertion(s, v):
        return v.copy()                                                # proton is the coordinate origin


def lanczos(H, v, n, keep=False):
    al, be, prev, b = [], [], np.zeros_like(v), 0.0
    for j in range(n):
        w = H(v)
        a = np.vdot(v, w).real
        w -= a * v
        w -= b * prev
        b = np.linalg.norm(w)
        al.append(a); be.append(b)
        prev, v = v, w / b
        if j % 10 == 9:
            e, u = np.linalg.eigh(np.diag(al) + np.diag(be[:-1], 1) + np.diag(be[:-1], -1))
            if b * abs(u[-1, 0]) < 1e-6 and keep:
                break
    e, u = np.linalg.eigh(np.diag(al) + np.diag(be[:-1], 1) + np.diag(be[:-1], -1))
    return al, be, e, u


def ground(M, A, L):
    g = M.ek(0)
    if A == 3:
        e, psi, res = M.m[0].ground()
        return e, psi.reshape(3, -1).astype(complex), res, g
    H = lambda v: M.applyK(v, g) + M.V(v)                              # noqa: E731
    N = L ** 3
    r = np.minimum(M.x, L - M.x)
    f = np.exp(-0.7 * np.sqrt((r ** 2).sum(1)))
    d = np.ravel_multi_index(((M.x[:, None] - M.x[None]) % L).transpose(2, 0, 1), (L, L, L))
    fd = f[d]
    v = np.zeros((2, N ** 3), complex)
    v[0] = (np.einsum("a,b,c,ab,ac,bc->abc", f, f, f, fd, fd, fd, optimize=False) if N <= 64 else
            np.stack([f[a] * fd[a][:, None] * fd[a][None] * f[:, None] * f[None] * fd for a in range(N)])).ravel()
    v /= np.linalg.norm(v)
    start = v.copy()
    al, be, e, u = lanczos(H, v, 90, keep=True)
    c = u[:, 0]
    psi, prev, v = np.zeros_like(start), np.zeros_like(start), start
    for j in range(len(al)):
        psi += c[j] * v
        if j == len(al) - 1:
            break
        w = H(v) - al[j] * v - (be[j - 1] if j else 0) * prev
        prev, v = v, w / be[j]
    psi /= np.linalg.norm(psi)
    hp = H(psi)
    e0 = np.vdot(psi, hp).real
    return e0, psi, float(np.linalg.norm(hp - e0 * psi)), g


def main():
    A, L = int(sys.argv[1]), int(sys.argv[2])
    dts = [float(x) for x in sys.argv[3:]]
    M = Tri(L) if A == 3 else Alpha(L)
    e0, psi, res, g0 = ground(M, A, L)
    print(f"A={A} L={L} E0={e0:.6f} residual {res:.1e}", flush=True)
    # <W>
    Kp, Vp = M.applyK(psi, g0), M.V(psi)
    KKp, VVp, KVp, VKp = M.applyK(Kp, g0), M.V(Vp), M.applyK(Vp, g0), M.V(Kp)
    vvk = 2 * np.vdot(VVp, Kp).real - 2 * np.vdot(Vp, KVp).real         # <[V,[V,K]]>
    kkv = 2 * np.vdot(KKp, Vp).real - 2 * np.vdot(Kp, VKp).real         # <[K,[K,V]]>
    W = vvk / 24 - kkv / 12
    spin1 = float(np.linalg.norm(psi[1]) ** 2) if A == 4 else None
    del KKp, VVp, KVp, VKp
    gq = M.ek(1)
    phi = M.insertion(psi)
    nrm = np.vdot(phi, phi).real
    Hq = lambda v: M.applyK(v, gq) + M.V(v)                            # noqa: E731
    al, be, e, u = lanczos(Hq, phi / np.sqrt(nrm), 70)
    C = {t: nrm * np.sum(u[0] ** 2 * np.exp(-1j * (e - e0) * t)) for t in TAUS}
    # <phi|W|phi>/<phi|phi>, the short-time bias
    Kp, Vp = M.applyK(phi, gq), M.V(phi)
    vvk2 = 2 * np.vdot(M.V(Vp), Kp).real - 2 * np.vdot(Vp, M.applyK(Vp, gq)).real
    kkv2 = 2 * np.vdot(M.applyK(Kp, gq), Vp).real - 2 * np.vdot(Kp, M.V(Kp)).real
    Wq = (vvk2 / 24 - kkv2 / 12) / nrm
    out = dict(A=A, L=L, E0=e0, residual=res, K=float(np.vdot(psi, Kp).real) if A == 3 else None, W_ground=W, W_inserted=Wq,
               VVK=vvk, KKV=kkv, static_strength=nrm, lowest_moving_state=float(e[0]), elastic_weight=float(nrm * u[0, 0] ** 2),
               spin1_weight=spin1, rows=[])
    print(json.dumps({k: v for k, v in out.items() if k != "rows"}), flush=True)
    for dt in dts:
        a, b = phi.copy(), psi.copy()
        pk, p0 = np.exp(-1j * dt * gq), np.exp(-1j * dt * g0)
        for v in (a, b):
            M.expV(v, dt / 2) if A == 4 else None
        if A == 3:
            a, b = M.expV(a, dt / 2), M.expV(b, dt / 2)
        n = round(TAUS[-1] / dt)
        for k in range(1, n + 1):
            a, b = M.applyK(a, pk), M.applyK(b, p0)
            hit = [t for t in TAUS if abs(k * dt - t) < 1e-9]
            if hit:
                a, b = M.expV(a, dt / 2), M.expV(b, dt / 2)
                t = hit[0]
                c = np.vdot(phi, a) * np.exp(1j * e0 * t)
                s0 = np.vdot(psi, b) * np.exp(1j * e0 * t)
                ce = C[t]
                out["rows"].append(dict(tau=t, dt=dt, exact=[ce.real, ce.imag], trotter=[c.real, c.imag], bias=float(abs(c - ce)),
                                        bias_shifted=float(abs(c / (s0 / abs(s0)) - ce)), energy_shift=float(-np.angle(s0) / t),
                                        ground_survival=float(abs(s0)), first_order_phase=float(dt ** 2 * W * t)))
                print(json.dumps(out["rows"][-1]), flush=True)
                a, b = M.expV(a, dt / 2), M.expV(b, dt / 2)
            else:
                a, b = M.expV(a, dt), M.expV(b, dt)
    p = os.path.join(HERE, "trotter_fewbody.json")
    allr = json.load(open(p)) if os.path.exists(p) else {}
    allr[f"A{A}_L{L}"] = out
    json.dump(allr, open(p, "w"), indent=1)


if __name__ == "__main__":
    main()
