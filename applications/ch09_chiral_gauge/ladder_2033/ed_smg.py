"""Exact diagonalization of the 3-4-5-0 ladder of Zeng et al. 2202.12355 / Chi et al. 2610.42103 (hops of ladder.py,
six-fermion terms on edge B, g1 = g2 = g) with a background U(1)^(1) holonomy theta (charges 3,4,5,0), uniform link
phase theta/Lx, antiperiodic fermions.  Ground-state energy E0(theta) in the half-filling charge sector and the
stiffness count  R = 2 pi Lx E0''(0) / v  (v = 2), whose free continuum value is sum over gapless Weyl modes of q^2.
The six-fermion terms move gauge charge 4 (channel 1) and 2 (channel 2) from column r to r+1 and carry the link phase.
arm 'af': Chern signs (+,+,-,-) (anomaly-free 3-4-5-0 on each edge).  arm 'ctl': (+,+,+,-) (edge A = L3 L4 L5 R0).
State = blocks over flavor-number sectors, each block a (d1,d2,d3,d4) tensor; hops act as dense matrices on one axis,
six-fermion terms as partial permutations with signs."""
import numpy as np, sys, itertools, time, math
import scipy.sparse as sp
sys.dont_write_bytecode = True
from ladder import bonds, T1, T2
Q = (3, 4, 5, 0)
L1 = (1, -2, 1, 2); L2 = (2, 1, -2, 1)


class Model:
    def __init__(self, Lx, Ly=2, arm="af"):
        self.Lx, self.Ly = Lx, Ly; self.ns = Lx * Ly
        self.conj = (False, False, True, True) if arm == "af" else (False, False, False, True)
        ns = self.ns
        self.cfg = {n: [s for s in range(1 << ns) if bin(s).count("1") == n] for n in range(ns + 1)}
        self.rank = {n: {s: i for i, s in enumerate(self.cfg[n])} for n in range(ns + 1)}
        half = ns // 2
        secs = set(); frontier = [(half,) * 4]
        while frontier:
            s = frontier.pop()
            if s in secs or min(s) < 0 or max(s) > ns:
                continue
            secs.add(s)
            for l in (L1, L2):
                for sg in (1, -1):
                    frontier.append(tuple(a + sg * b for a, b in zip(s, l)))
        self.secs = sorted(secs)
        self.dims = {s: tuple(len(self.cfg[n]) for n in s) for s in self.secs}
        self.dim = sum(int(np.prod(d)) for d in self.dims.values())
        self.site = lambda x, y: (x % Lx) * Ly + y
        self._local_cache = {}
        self.build_int()

    # ---- single-flavor many-body hop matrices in each N sector
    def hop_mats(self, theta):
        Lx, Ly, ns = self.Lx, self.Ly, self.ns
        out = []
        need = sorted({(I, s[I]) for s in self.secs for I in range(4)})
        mats = {}
        for I in range(4):
            a = (Q[I] * theta + np.pi) / Lx
            h = np.zeros((ns, ns), complex)
            for (x, y, xp, yp, amp, dx) in bonds(Lx, Ly):
                t = np.conj(amp) if self.conj[I] else amp
                if dx:
                    t = t * np.exp(1j * a)
                h[self.site(xp, yp), self.site(x, y)] += t
                h[self.site(x, y), self.site(xp, yp)] += np.conj(t)
            for n in sorted({s[I] for s in self.secs}):
                cf = self.cfg[n]; rk = self.rank[n]; M = np.zeros((len(cf), len(cf)), complex)
                for i in range(ns):
                    for j in range(ns):
                        if h[i, j] == 0:
                            continue
                        for s in cf:
                            r = self.loc_apply(s, [(i, 1), (j, 0)])
                            if r is not None:
                                M[rk[r[0]], rk[s]] += h[i, j] * r[1]
                mats[(I, n)] = M
        return mats

    @staticmethod
    def loc_apply(s, ops):
        """apply a product of single-flavor operators (site, dagger) given left-to-right; acts right-to-left. JW within the flavor."""
        sg = 1
        for (i, dag) in reversed(ops):
            occ = (s >> i) & 1
            if occ == dag:
                return None
            sg *= (-1) ** bin(s & ((1 << i) - 1)).count("1")
            s ^= (1 << i)
        return s, sg

    def build_int(self):
        """six-fermion terms on edge B (row Ly-1), bonds r -> r+1 around the ring.  Each term: list over flavors of local op lists
        in the ORDER written in the Hamiltonian; channel charge moved (4 or 2); cross-flavor JW sign per source sector."""
        Lx, Ly = self.Lx, self.Ly
        self.terms = []
        for r in range(Lx):
            a = self.site(r, Ly - 1); b = self.site(r + 1, Ly - 1)
            # channel 1: Psi_1r Psi^dag_2r Psi^dag_2,r+1 Psi_3r Psi_4r Psi_4,r+1
            self.terms.append(dict(ops=[(0, a, 0), (1, a, 1), (1, b, 1), (2, a, 0), (3, a, 0), (3, b, 0)], dN=tuple(-x for x in L1), move=4))
            # channel 2: Psi_1r Psi_1,r+1 Psi_2r Psi^dag_3r Psi^dag_3,r+1 Psi_4r
            self.terms.append(dict(ops=[(0, a, 0), (0, b, 0), (1, a, 0), (2, a, 1), (2, b, 1), (3, a, 0)], dN=tuple(-x for x in L2), move=2))
        for t in self.terms:
            loc = [[(s, d) for (I, s, d) in t["ops"] if I == J] for J in range(4)]
            t["loc"] = loc
            # cross-flavor sign: operator Psi_{I,s} = (prod_{J<I} (-1)^{N_J}) c_{I,s}; apply right-to-left tracking N
            t["xsign"] = {}
            for sec in self.secs:
                N = list(sec); sg = 1; ok = True
                for (I, s, d) in reversed(t["ops"]):
                    sg *= (-1) ** (sum(N[:I]) % 2)
                    N[I] += 1 if d else -1
                    if N[I] < 0 or N[I] > self.ns:
                        ok = False; break
                if ok and tuple(N) in self.dims:
                    # reorder: the flavor-grouped product equals the written product up to the sign of permuting fermion operators
                    perm = [I for (I, s, d) in t["ops"]]
                    inv = sum(1 for i in range(6) for j in range(i + 1, 6) if perm[i] > perm[j])
                    # operators of different flavors: c^{(I)} with strings anticommute as fermions; grouped order sign:
                    t["xsign"][sec] = (sg, tuple(N))
            # local partial permutations per flavor and sector
            t["maps"] = {}
            for J in range(4):
                for n in sorted({s[J] for s in self.secs}):
                    src, dst, sgn = [], [], []
                    for s in self.cfg[n]:
                        r = self.loc_apply(s, loc[J])
                        if r is not None:
                            n2 = bin(r[0]).count("1")
                            src.append(self.rank[n][s]); dst.append(self.rank[n2][r[0]]); sgn.append(r[1])
                    t["maps"][(J, n)] = (np.array(src, int), np.array(dst, int), np.array(sgn, float))

    def _sparse(self, mats, I, n):
        key = (id(mats), I, n)
        if key not in self._local_cache:
            self._local_cache[key] = sp.csr_matrix(mats[(I, n)])
        return self._local_cache[key]

    def zeros(self):
        return {s: np.zeros(self.dims[s], complex) for s in self.secs}

    def matvec(self, v, mats, g, theta):
        out = self.zeros()
        for s in self.secs:
            x = v[s]
            if x.size < 4096:
                for I in range(4):
                    out[s] += np.moveaxis(np.tensordot(mats[(I, s[I])], x, axes=(1, I)), 0, I)
            else:
                for I in range(4):
                    M = self._sparse(mats, I, s[I])
                    xm = np.ascontiguousarray(np.moveaxis(x, I, 0)).reshape(x.shape[I], -1)
                    y = (M @ xm).reshape((x.shape[I],) + tuple(d for j, d in enumerate(x.shape) if j != I))
                    out[s] += np.moveaxis(y, 0, I)
        if g != 0:
            a = theta / self.Lx
            for t in self.terms:
                ph = g * np.exp(1j * t["move"] * a)
                for s, (xs, s2) in t["xsign"].items():
                    m = [t["maps"][(J, s[J])] for J in range(4)]
                    if min(len(mm[0]) for mm in m) == 0:
                        continue
                    sub = v[s][np.ix_(m[0][0], m[1][0], m[2][0], m[3][0])]
                    sg = xs * m[0][2][:, None, None, None] * m[1][2][None, :, None, None] * m[2][2][None, None, :, None] * m[3][2][None, None, None, :]
                    out[s2][np.ix_(m[0][1], m[1][1], m[2][1], m[3][1])] += ph * sg * sub
                    # hermitian conjugate
                    sub2 = v[s2][np.ix_(m[0][1], m[1][1], m[2][1], m[3][1])]
                    out[s][np.ix_(m[0][0], m[1][0], m[2][0], m[3][0])] += np.conj(ph) * sg * sub2
        return out

    # vector utilities
    def dot(self, a, b):
        return sum(np.vdot(a[s], b[s]) for s in self.secs)

    def axpy(self, a, x, y):
        for s in self.secs:
            y[s] += a * x[s]

    def flat(self, v):
        return np.concatenate([v[s].ravel() for s in self.secs])

    def unflat(self, f):
        out = {}; o = 0
        for s in self.secs:
            n = int(np.prod(self.dims[s])); out[s] = f[o:o + n].reshape(self.dims[s]); o += n
        return out


def lanczos_ground(model, mats, g, theta, v0=None, maxit=300, tol=1e-9, seed=1, verbose=False):
    rng = np.random.default_rng(seed)
    if v0 is None:
        v = {s: (rng.standard_normal(model.dims[s]) + 1j * rng.standard_normal(model.dims[s])) for s in model.secs}
    else:
        v = {s: v0[s].copy() for s in model.secs}
    nrm = math.sqrt(model.dot(v, v).real)
    for s in model.secs:
        v[s] /= nrm
    vprev = None; al = []; be = []; Eold = 1e9
    for it in range(maxit):
        w = model.matvec(v, mats, g, theta)
        a = model.dot(v, w).real; al.append(a)
        model.axpy(-a, v, w)
        if vprev is not None:
            model.axpy(-be[-1], vprev, w)
        b = math.sqrt(model.dot(w, w).real)
        Tm = np.diag(al) + np.diag(be, 1) + np.diag(be, -1)
        ev = np.linalg.eigvalsh(Tm)
        E = ev[0]
        if verbose and it % 10 == 0:
            print(f"      it {it} E0 {E:.10f} E1 {ev[1] if len(ev)>1 else float('nan'):.6f}", flush=True)
        if abs(E - Eold) < tol or b < 1e-12:
            break
        Eold = E; be.append(b)
        vprev = v; v = w
        for s in model.secs:
            v[s] = v[s] / b
    return E, (ev[1] if len(ev) > 1 else np.nan), it + 1


if __name__ == "__main__":
    Lx = int(sys.argv[1]); arm = sys.argv[2]; gs = [float(x) for x in sys.argv[3].split(",")]
    d = float(sys.argv[4]) if len(sys.argv) > 4 else 0.08
    m = Model(Lx, 2, arm)
    print(f"# Lx={Lx} Ly=2 arm={arm} sectors={len(m.secs)} dim={m.dim:.3e}", flush=True)
    for g in gs:
        Es = []
        sym = len(sys.argv) > 5 and sys.argv[5] == "sym"
        for th in ((0.0, d) if sym else (0.0, d, -d)):
            t0 = time.time(); mats = m.hop_mats(th)
            E, E1, nit = lanczos_ground(m, mats, g, th, tol=2e-8, maxit=220)
            Es.append(E)
            print(f"   g={g} theta={th:+.3f} E0={E:.9f} (Lanczos E1 estimate {E1:.5f}) its={nit} time={time.time()-t0:.0f}s", flush=True)
        if sym:
            Es.append(Es[1])
        k2 = (Es[1] + Es[2] - 2 * Es[0]) / d ** 2
        print(f"g={g:6.2f} arm={arm}  E0={Es[0]:.8f}  E0''={k2:.6f}  R = 2 pi Lx E0''/2 = {2*np.pi*Lx*k2/2:.4f}  asym={(Es[1]-Es[2]):.2e}", flush=True)
