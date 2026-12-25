"""Exact product-formula bias at fixed volume for growing A: 2^3 and 3^3 boxes, frozen couplings, exact states.

Each species (two proton and two neutron spin states) holds n_s identical fermions. The state is a tensor over the species
configurations. Two layouts:
  full     psi[c_1, ..., c_m], all total momenta, exp(-iK dt) is a product of one dense matrix per species.
  reduced  the last species holds one nucleon, which is put at the origin (total momentum P fixed). Its hop translates all others.
J = (1/Z) sum over protons exp(iq x), q = 2 pi/L along x. Same three biases and moments as fewbody_exact.py.
Usage: boxes_exact.py L protons neutrons [dt ...]   e.g.  boxes_exact.py 3 2,1 2,1   (A = 6, Z = 3)   appends to boxes_exact.jsonl
Environment: REDUCED=1 forces the reduced layout (default when the last species has one nucleon and L = 3).
"""
import itertools
import json
import os
import sys
import time
import numpy as np
from scipy.linalg import expm
from scipy.sparse.linalg import LinearOperator, eigsh
import model as md


def species(L, n):
    """Configurations of n fermions on L^3, hopping matrix with signs, occupations, and the six translations as signed permutations."""
    N = L ** 3; nb = md.hop_targets(L); st = list(itertools.combinations(range(N), n)); ix = {c: i for i, c in enumerate(st)}; d = len(st)

    def place(new):
        if len(set(new)) < n:
            return None, 0
        o = sorted(range(n), key=lambda i: new[i]); sg = (-1) ** sum(o[i] > o[j] for i in range(n) for j in range(i + 1, n))
        return ix[tuple(new[i] for i in o)], sg
    K = np.zeros((d, d)); occ = np.zeros((d, N)); perm = np.zeros((6, d), int); sign = np.zeros((6, d))
    for c in st:
        i = ix[c]; K[i, i] = 6 * md.T * n; occ[i, list(c)] = 1
        for p in range(n):
            for k in range(6):
                new = list(c); new[p] = nb[c[p], k]; j, sg = place(new)
                if j is not None:
                    K[j, i] -= md.T * sg
        for k in range(6):                                              # T_e |c> = sign |c'>, so (T_e phi)[c'] = sign phi[c]
            j, sg = place([nb[x, k] for x in c]); perm[k, j] = i; sign[k, j] = sg
    return dict(n=n, d=d, K=K, occ=occ, perm=perm, sign=sign, conf=np.array(st))


class Box:
    def __init__(s, L, protons, neutrons, reduced=None):
        s.L, N = L, L ** 3; occ = [n for n in list(protons) + list(neutrons) if n > 0]; s.Z, s.A = sum(protons), sum(occ)
        s.reduced = (occ[-1] == 1 and L == 3) if reduced is None else reduced
        assert not s.reduced or (occ[-1] == 1 and neutrons[-1] == 1), "the reduced layout needs one neutron in the last species"
        cache = {}; s.sp = [cache.setdefault(n, species(L, n)) for n in (occ[:-1] if s.reduced else occ)]
        s.m = len(s.sp); s.shape = tuple(q["d"] for q in s.sp); npro = sum(1 for n in protons if n > 0)
        x = md.sites(L); sub = md.diff(L); ph = np.exp(2j * np.pi * x[:, 0] / L)
        # potential, one lattice site at a time
        V = np.zeros(s.shape)
        for c, sm, order in ((md.C2, md.S2, 2), (md.C3, md.S3, 3)):
            F = md.smear(L, sm)[sub]                                    # F[n, x] = f(n - x)
            for n in range(N):
                p = [float(F[n, 0]) ** k if s.reduced else 0.0 for k in (1, 2, 3)]
                for a, q in enumerate(s.sp):
                    for k in range(order):
                        p[k] = p[k] + s.ax(q["occ"] @ F[n] ** (k + 1), a)
                V += c * ((p[0] ** 2 - p[1]) / 2 if order == 2 else (p[0] ** 3 - 3 * p[0] * p[1] + 2 * p[2]) / 6)
        s.V = V
        J = 0
        for a in range(npro):
            J = J + s.ax(s.sp[a]["occ"] @ ph, a)
        s.Jd = (J * np.ones(s.shape)) / s.Z
        s.phase = [np.exp(1j * q * 2 * np.pi / L * np.array([1, -1, 0, 0, 0, 0])) for q in (0, 1)]     # exp(iP.e) for the six hops

    def ax(s, v, a):
        sh = [1] * s.m; sh[a] = -1
        return v.reshape(sh)

    def on(s, M, v, a):
        return np.moveaxis(np.tensordot(M, v, axes=(1, a)), 0, a)

    def shift(s, v, k):
        """(T_e on every species) v for hop direction k."""
        w = v[np.ix_(*[q["perm"][k] for q in s.sp])]
        for a, q in enumerate(s.sp):
            w = w * s.ax(q["sign"][k], a)
        return w

    def K(s, v, q=0):
        v = v.reshape(s.shape); y = np.zeros_like(v)
        for a, sp in enumerate(s.sp):
            y += s.on(sp["K"], v, a)
        if s.reduced:
            y += 6 * md.T * v
            for k in range(6):
                y -= md.T * (s.phase[q][k] if q else 1.0) * s.shift(v, k)
        return y.ravel()

    def J(s, v):
        return v * s.Jd.ravel()

    def make_steps(s, dt):
        hv = np.exp(-0.5j * dt * s.V); U = {id(sp): expm(-1j * dt * sp["K"]) for sp in s.sp}; L = s.L
        j = np.arange(L); co = {}
        for q in (0, 1):                                                # exp(-i dt K_last) = prod over axes sum_m c_m T^m, T^L = 1
            for a in range(3):
                P = 2 * np.pi * q / L if a == 0 else 0.0
                f = np.exp(2j * md.T * dt * np.cos(P + 2 * np.pi * j / L))
                co[q, a] = [np.sum(f * np.exp(-2j * np.pi * j * m / L)) / L for m in range(L)]

        def step(v, q):
            v = v.reshape(s.shape) * hv
            for a, sp in enumerate(s.sp):
                v = s.on(U[id(sp)], v, a)
            if s.reduced:
                for a in range(3):
                    w, acc = v, co[q, a][0] * v
                    for m in range(1, L):
                        w = s.shift(w, 2 * a); acc = acc + co[q, a][m] * w
                    v = acc
                v = v * np.exp(-6j * md.T * dt)
            return (v * hv).ravel()
        return (lambda v: step(v, 0)), (lambda v: step(v, 1))

    def project(s, v):
        """Zero total momentum component (full layout): average over the translations."""
        v = v.reshape(s.shape)
        for a in range(3):
            w, acc = v, v
            for m in range(1, s.L):
                w = s.shift(w, 2 * a); acc = acc + w
            v = acc / s.L
        return v.ravel()

    def ground(s, k=6):
        """Lowest states at zero total momentum. In the full layout the operator is P (H - c) P with the projector P on zero momentum."""
        M = int(np.prod(s.shape)); v0 = np.random.default_rng(1).normal(size=M); c = 0.0 if s.reduced else 2000.0
        P = (lambda v: v) if s.reduced else s.project
        v0 = P(v0)
        op = LinearOperator((M, M), matvec=lambda v: P(s.K(P(v.ravel())).real + (s.V.ravel() - c) * P(v.ravel())), dtype=float)
        e, v = eigsh(op, k=min(k, M - 2), which="SA", v0=v0, tol=1e-11, ncv=min(M - 1, max(24, 4 * k)))
        o = np.argsort(e); e, v = e[o] + c, v[:, o]; g = int(np.sum(e < e[0] + 1e-6))
        if g > 1:                                                       # degenerate: take the member with the largest static strength
            B = v[:, :g]; jj = (np.abs(s.Jd.ravel()) ** 2)[:, None] * B; w, u = np.linalg.eigh(B.T @ jj); psi = B @ u[:, -1]
        else:
            psi = v[:, 0]
        psi = P(psi).astype(complex); psi /= np.linalg.norm(psi); hp = s.K(psi) + s.V.ravel() * psi; e0 = float(np.vdot(psi, hp).real)
        return e0, psi, float(np.linalg.norm(hp - e0 * psi)), [float(x) for x in e], g


def run(L, protons, neutrons, dts=md.DTS, reduced=None, lanczos_m=None, log=print, parts=("chapter", "shifted", "filtered")):
    t0 = time.time(); b = Box(L, protons, neutrons, reduced); e0, psi, res, ev, g = b.ground()
    gap = ev[g] - ev[0]
    out = dict(L=L, A=b.A, Z=b.Z, protons=list(protons), neutrons=list(neutrons), layout="reduced" if b.reduced else "full", dimension=int(psi.size),
               model=md.PAR, residual=res, lowest=ev, degeneracy=g)
    md.study(out, psi, e0, gap, b.V.ravel(), lambda v: b.K(v, 0), lambda v: b.K(v, 1), b.J, b.make_steps, dts,
             lanczos_m or min(psi.size - 1, 60 + 12 * b.A), log=log, parts=parts, J2=np.abs(b.Jd.ravel()) ** 2)
    out["seconds"] = time.time() - t0
    return out


if __name__ == "__main__":
    L, pr, ne = int(sys.argv[1]), [int(x) for x in sys.argv[2].split(",")], [int(x) for x in sys.argv[3].split(",")]
    dts = [float(x) for x in sys.argv[4:]] or md.DTS
    r = run(L, pr, ne, dts, reduced=bool(int(os.environ["REDUCED"])) if "REDUCED" in os.environ else None, log=lambda q: print(q, flush=True))
    open(os.path.join(md.HERE, os.environ.get("OUT", "boxes_exact.jsonl")), "a").write(json.dumps(r) + "\n")
