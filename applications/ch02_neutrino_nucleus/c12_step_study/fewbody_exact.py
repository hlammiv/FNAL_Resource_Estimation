"""Exact product-formula bias of the charge correlator for 3H and 4He with the frozen couplings (SU(4) symmetric states).

Relative coordinates r_p - r_A, total momentum 0 for the ground state and one unit along x after the insertion. q = 2 pi/(L a).
3H: the proton is the coordinate origin, so J = exp(iq x_p) only changes the sector. 4He: J = (exp(iq x_1) + exp(iq x_2))/2.
Three biases against the exact correlator (Lanczos): chapter (exact state, exact E0), shifted (exact state, phase of the product
formula on the ground state) and filtered (eigenstate of the product-formula step and its own phase). Also the moments of W.
Usage: fewbody_exact.py A L [dt ...]     appends one line to fewbody_exact.jsonl (default steps: model.DTS)
"""
import json
import os
import sys
import time
import numpy as np
import scipy.fft as sf
from scipy.sparse.linalg import LinearOperator, eigsh
import model as md
NW = int(os.environ.get("OMP_NUM_THREADS", 1))


class Few:
    def __init__(s, A, L):
        s.A, s.L, N = A, L, L ** 3
        x = md.sites(L); sub = md.diff(L); s.x = x
        f2, f3 = md.smear(L, md.S2), md.smear(L, md.S3)
        u = f2 @ f2[sub]; ud = u[sub]                                  # u[a] = sum_n f2(n) f2(n - a)
        F = f3[sub]; T3 = np.einsum("n,na,nb->ab", f3, F, F, optimize=True)     # third nucleon at the origin
        if A == 3:
            V = md.C2 * (u[:, None] + u[None] + ud) + md.C3 * T3
        else:
            V = np.empty((N, N, N))
            for a in range(N):
                V[a] = md.C2 * (u[a] + u[:, None] + u[None] + ud[a][:, None] + ud[a][None] + ud) \
                    + md.C3 * (T3[a][:, None] + T3[a][None] + T3 + T3[np.ix_(sub[:, a], sub[:, a])])
        s.V = V.ravel(); s.shape = (L,) * (3 * (A - 1))
        s.g = [s.ek(0).ravel(), s.ek(1).ravel()]
        ph = np.exp(2j * np.pi * x[:, 0] / L)
        s.w = None if A == 3 else (0.5 * (ph[:, None, None] + ph[None, :, None]) * np.ones(N)).ravel()

    def ek(s, q):
        L, A = s.L, s.A; k = 2 * np.pi * np.arange(L) / L; e = np.zeros(s.shape)
        for ax in range(3):
            tot = np.zeros(s.shape, dtype=np.int64)
            for p in range(A - 1):
                sh = [1] * len(s.shape); sh[3 * p + ax] = L
                e += (2 * md.T * (1 - np.cos(k))).reshape(sh); tot = tot + np.arange(L).reshape(sh)
            e += 2 * md.T * (1 - np.cos(2 * np.pi * ((q if ax == 0 else 0) - tot) / L))
        return e

    def K(s, v, q):
        f = sf.fftn(v.reshape(s.shape), workers=NW); f *= s.g[q].reshape(s.shape)
        return sf.ifftn(f, workers=NW, overwrite_x=True).ravel()

    def J(s, v):
        return v.copy() if s.w is None else v * s.w

    def make_steps(s, dt):
        hv = np.exp(-0.5j * dt * s.V); pk = [np.exp(-1j * dt * g).reshape(s.shape) for g in s.g]

        def step(v, q):
            v *= hv; f = sf.fftn(v.reshape(s.shape), workers=NW, overwrite_x=True); f *= pk[q]
            v = sf.ifftn(f, workers=NW, overwrite_x=True).ravel(); v *= hv
            return v
        return (lambda v: step(v, 0)), (lambda v: step(v, 1))

    def ground(s, k=2):
        x = s.x; M = s.V.size; r = np.exp(-0.7 * np.sqrt((np.minimum(x, s.L - x) ** 2).sum(1)))
        v0 = (r[:, None] * r[None]).ravel() if s.A == 3 else np.einsum("a,b,c->abc", r, r, r).ravel()
        op = LinearOperator((M, M), matvec=lambda v: s.K(v.ravel(), 0).real + s.V * v.ravel(), dtype=float)
        e, v = eigsh(op, k=k, which="SA", v0=v0, tol=1e-10, ncv=max(12, 4 * k))
        o = np.argsort(e); psi = v[:, o[0]].astype(complex); hp = s.K(psi, 0) + s.V * psi; e0 = float(np.vdot(psi, hp).real)
        return e0, psi, float(np.linalg.norm(hp - e0 * psi)), [float(q) for q in e[o]]


def run(A, L, dts=md.DTS, gap=None, lanczos_m=None, log=print, parts=("chapter", "shifted", "filtered")):
    t0 = time.time(); m = Few(A, L); e0, psi, res, ev = m.ground(1 if gap else 2); gap = gap or ev[1] - ev[0]
    out = dict(A=A, L=L, Z=1 if A == 3 else 2, model=md.PAR, residual=res, lowest=ev)
    md.study(out, psi, e0, gap, m.V, lambda v: m.K(v, 0), lambda v: m.K(v, 1), m.J, m.make_steps, dts, lanczos_m or (110 if A == 3 else 130), log=log, parts=parts,
             J2=None if m.w is None else np.abs(m.w) ** 2)
    out["seconds"] = time.time() - t0
    return out


if __name__ == "__main__":
    A, L = int(sys.argv[1]), int(sys.argv[2]); dts = [float(x) for x in sys.argv[3:]] or md.DTS
    g = float(os.environ["GAP"]) if "GAP" in os.environ else None
    r = run(A, L, dts, gap=g, log=lambda s: print(s, flush=True))
    open(os.path.join(md.HERE, os.environ.get("OUT", "fewbody_exact.jsonl")), "a").write(json.dumps(r) + "\n")
