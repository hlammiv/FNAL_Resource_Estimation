"""Exact engine for A nucleons with SU(4) pair and triple contacts on a periodic 3^d lattice.

Species are (p up, p down, n up, n down) with occupations 0, 1 or 2.  The Fock basis of a doubly occupied species
is the set of ordered site pairs a < b, so antisymmetry is built in and signs come from reordering.
Translations are removed by fixing the last species (occupied once) at the origin:
    Psi(r, x_last) = exp(i Q x_last) g(r - x_last),  total momentum Q.
Point-group operations that fix the origin and Q are removed by symmetrized orbits (trivial representation).

    H = sum_coordinates 3t (1 - |s><s|) + C0 sum_pairs delta + D0 sum_triples delta     (3^d lattice, |s> uniform)

which is the Hamiltonian of the present 2028 benchmark (6t per nucleon on the diagonal, -t per hop).
"""
import itertools, math, os
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS"):
    os.environ.setdefault(_k, "4")
import numpy as np
import numba as nb
from scipy.sparse import csr_matrix

T, C0, D0 = 10.5794, -98.2265511, 127.839693
L = int(os.environ.get("NL", 3))          # sites per axis.  L = 4 is used for ground energies only (05_volume.py)
KTOP = 3 if L == 3 else 4                  # largest 2(1 - cos p)
HE4, LI6 = (1, 1, 1, 1), (2, 1, 2, 1)


@nb.njit(parallel=True, fastmath=True, cache=True)
def spmv_real(ptr, col, val, x, y):
    for i in nb.prange(len(ptr) - 1):
        s = 0j
        for k in range(ptr[i], ptr[i + 1]):
            s += val[k] * x[col[k]]
        y[i] = s
    return y


class Sector:
    """occ: species occupations, last entry must be 1.  Q: integer momentum vector (units 2 pi/3).
    group: 'little' (all operations fixing Q) or 'none'."""

    def __init__(self, occ, Q=(0, 0, 0), group="little", dim=3, build=True):
        assert occ[-1] == 1 and max(occ) <= 2
        self.occ, self.Q, self.dim = tuple(occ), np.array(Q[:dim]), dim
        M = self.M = L ** dim
        self.xyz = np.array([[(s // L ** k) % L for k in range(dim)] for s in range(M)])
        self.site = lambda c: (np.asarray(c) % L) @ (L ** np.arange(dim))
        self.pairs = np.array(list(itertools.combinations(range(M), 2)))
        self.pid = np.zeros((M, M), dtype=np.int32)
        self.psg = np.zeros((M, M), dtype=np.int8)
        for i, (a, b) in enumerate(self.pairs):
            self.pid[a, b] = self.pid[b, a] = i
            self.psg[a, b], self.psg[b, a] = 1, -1
        self.free = self.occ[:-1]
        self.sizes = [M if n == 1 else len(self.pairs) if n == 2 else 1 for n in self.free]
        self.N = int(np.prod(self.sizes))
        self._orbits(group)
        if build:
            self._matrix()

    # ---- single-species index maps -------------------------------------------------------------------------------
    def _map(self, n, perm):
        """index and sign of the image of every single-species configuration under a site permutation."""
        if n == 0:
            return np.zeros(1, int), np.ones(1, np.int8)
        if n == 1:
            return perm.copy(), np.ones(self.M, np.int8)
        a, b = perm[self.pairs[:, 0]], perm[self.pairs[:, 1]]
        return self.pid[a, b].astype(int), self.psg[a, b]

    def _image(self, perm):
        idx, sg = np.zeros(1, np.int64), np.ones(1, np.int8)
        for n, m in zip(self.free, self.sizes):
            i, s = self._map(n, perm)
            idx = (idx[:, None] * m + i[None, :]).ravel()
            sg = (sg[:, None] * s[None, :]).ravel()
        return idx, sg

    def _orbits(self, group):
        ops = []
        d = self.dim
        for p in itertools.permutations(range(d)):
            for s in itertools.product((1, -1), repeat=d):
                R = np.zeros((d, d), int)
                for i in range(d):
                    R[i, p[i]] = s[i]
                if np.all((R @ self.Q - self.Q) % L == 0):
                    ops.append(R)
        if group == "none":
            ops = [np.eye(d, dtype=int)]
        self.nops = len(ops)
        best = np.full(self.N, self.N, np.int64)        # smallest image, defines the orbit
        sgn = np.ones(self.N, np.int8)
        dead = np.zeros(self.N, bool)
        for R in ops:
            idx, sg = self._image(self.site(self.xyz @ R.T))
            new = idx < best
            dead[new] = False
            sgn[new] = sg[new]
            best[new] = idx[new]
            dead |= (idx == best) & (sg != sgn)
        dead = dead[best] | dead
        reps, inv, cnt = np.unique(best, return_inverse=True, return_counts=True)
        alive = ~dead[reps]
        newid = np.cumsum(alive) - 1
        self.orb = np.where(alive[inv], newid[inv], -1).astype(np.int32)
        self.sgn = sgn
        self.reps, self.size = reps[alive], cnt[alive].astype(float)
        self.n = len(self.reps)

    def positions(self, idx):
        """site index of every nucleon (free species in order, then the last one at the origin); species labels."""
        idx = np.asarray(idx)
        out = []
        for n, m in reversed(list(zip(self.free, self.sizes))):
            i = idx % m
            idx = idx // m
            if n == 1:
                out.append([i])
            elif n == 2:
                out.append([self.pairs[i, 0], self.pairs[i, 1]])
            else:
                out.append([])
        out.reverse()
        pos, spec = [], []
        for f, o in enumerate(out):
            for z in o:
                pos.append(z)
                spec.append(f)
        pos.append(np.zeros_like(pos[0]))
        spec.append(len(self.occ) - 1)
        return np.array(pos), spec

    def features(self, idx):
        pos, spec = self.positions(idx)
        A = len(spec)
        eq = {(a, b): pos[a] == pos[b] for a, b in itertools.combinations(range(A), 2)}
        f2 = sum(eq[p].astype(float) for p in eq)
        f3 = sum(((eq[a, b]) & (eq[b, c])).astype(float) for a, b, c in itertools.combinations(range(A), 3)) if A > 2 else 0 * f2
        return f2, f3

    def _encode(self, pos):
        idx, sg, j = 0, 1, 0
        for n, m in zip(self.free, self.sizes):
            if n == 1:
                idx = idx * m + pos[j]
                j += 1
            elif n == 2:
                a, b = pos[j], pos[j + 1]
                idx = idx * m + self.pid[a, b]
                sg = sg * self.psg[a, b]          # 0 when the two nucleons coincide (Pauli)
                j += 2
        return idx, sg

    def _matrix(self):
        self.f2, self.f3 = self.features(self.reps)
        self.V = C0 * self.f2 + D0 * self.f3
        pos, spec = self.positions(self.reps)
        A = len(spec)
        self.A = A
        real = np.all(self.Q % L == 0)
        rows, cols, vals = [], [], []
        r = np.arange(self.n)
        for p in range(A):
            for ax in range(self.dim):
                for e in (1, L - 1):
                    step = np.zeros(self.dim, int)
                    step[ax] = e
                    new = pos.copy()
                    ph = 1.0
                    if p < A - 1:
                        new[p] = self.site(self.xyz[pos[p]] + step)
                    else:
                        sh = self.site(self.xyz - step)
                        new[:-1] = sh[pos[:-1]]
                        if not real:
                            ph = np.exp(2j * np.pi * (self.Q @ step) / L)
                    idx, sg = self._encode(new)
                    o = self.orb[idx]
                    ok = (sg != 0) & (o >= 0)
                    rows.append(r[ok])
                    cols.append(o[ok])
                    vals.append(-T * ph * (sg * self.sgn[idx])[ok] * np.sqrt(self.size[ok] / self.size[o[ok]]))
        n = self.n
        K = csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n))
        K.sum_duplicates()
        K.data = np.where(np.abs(K.data) < 1e-13, 0, K.data)
        K.eliminate_zeros()
        K = K + csr_matrix((np.full(n, 2.0 * self.dim * A * T), (r, r)), shape=(n, n))
        K.sort_indices()
        self.K = K
        self.herm = float(abs(K - K.conj().T).max())
        self.ptr, self.col, self.val = K.indptr.astype(np.int64), K.indices.astype(np.int32), K.data
        # K = 3t m with m = number of coordinates with nonzero momentum, 0 <= m <= dim*A

    # ---- operators ----------------------------------------------------------------------------------------------
    def Kx(self, x):
        x = x.astype(complex)
        return spmv_real(self.ptr, self.col, self.val, x, np.empty_like(x))

    def H(self, x):
        y = self.Kx(x) + self.V * x
        return y

    def expK(self, x, beta):
        """exp(-i beta K) x.  Chebyshev series on the exact spectral interval [0, 3 t dim A]."""
        c = KTOP / 2 * T * self.dim * self.A
        return self._cheb(x, beta, lambda v: self.Kx(v) - c * v, c, c)

    def expH(self, x, tau):
        """exp(-i tau H) x by Chebyshev."""
        lo, hi = self.V.min(), KTOP * T * self.dim * self.A + self.V.max()
        c, r = (hi + lo) / 2, (hi - lo) / 2 * 1.001
        return self._cheb(x, tau, lambda v: self.H(v) - c * v, c, r)

    @staticmethod
    def _cheb(x, tau, op, c, r):
        from scipy.special import jv
        z = tau * r
        m = int(abs(z) + 12 + 8 * abs(z) ** (1 / 3)) + 4
        J = jv(np.arange(m + 1), z)
        a, b = x.astype(complex), None
        out = J[0] * a
        b = op(a) / r
        out = out - 2j * J[1] * b
        f = -1j
        for k in range(2, m + 1):
            a, b = b, 2 * op(b) / r - a
            f *= -1j
            out += 2 * f * J[k] * b
            if k > abs(z) and abs(J[k]) < 1e-15:
                break
        return np.exp(-1j * tau * c) * out

    def to_full(self, x):
        ok = self.orb >= 0
        out = np.zeros(self.N, x.dtype)
        out[ok] = x[self.orb[ok]] * self.sgn[ok] / np.sqrt(self.size[self.orb[ok]])
        return out

    def from_full(self, f):
        return f[self.reps] * np.sqrt(self.size)

    def lanczos(self, k=2, seed=0, v0=None, tol=1e-11, **kw):
        from scipy.sparse.linalg import eigsh, LinearOperator
        rng = np.random.default_rng(seed)
        real = not np.iscomplexobj(self.val)
        v0 = rng.normal(size=self.n) if v0 is None else v0
        mv = (lambda x: self.K @ x.ravel() + self.V * x.ravel())
        e, v = eigsh(LinearOperator((self.n, self.n), matvec=mv, dtype=float if real else complex), k=k, which="SA", tol=tol, v0=v0, **kw)
        o = np.argsort(e)
        e, v = e[o], v[:, o]
        res = [float(np.linalg.norm(mv(v[:, j]) - e[j] * v[:, j])) for j in range(k)]
        return e, v, res


def current(P, S, psi):
    """J psi for J = (1/Z) sum_protons exp(i q x_p), q = (2 pi/3, 0, 0); P: Q = 0 sector, S: Q = (1,0,0) sector.
    Protons are species 0 and 1.  Returns the vector in S."""
    pos, spec = P.positions(S.reps)
    x = P.xyz[pos][:, :, 0]
    pr = [i for i, s in enumerate(spec) if s in (0, 1)]
    J = sum(np.exp(2j * np.pi * x[i] / L) for i in pr) / len(pr)
    ok = P.orb[S.reps] >= 0
    amp = np.zeros(S.n, complex)
    o = P.orb[S.reps]
    amp[ok] = psi[o[ok]] * P.sgn[S.reps][ok] / np.sqrt(P.size[o[ok]])
    return J * amp * np.sqrt(S.size)


def start_state(P):
    """Free start state in the Q = 0 sector.
    4He: product of uniform states.  6Li: sum over the six lowest momenta k of the Slater pairs {0,k} for species 0
    and {0,-k} for species 2, species 1 and 3 at zero momentum.  Total momentum zero, cubic invariant."""
    pos, spec = P.positions(P.reps)
    if P.occ == LI6 or P.occ[0] == 2 and P.occ[2] == 2:
        amp = np.zeros(P.n, complex)
        x = P.xyz[pos]
        for ax in range(P.dim):
            for s in (1, -1):
                w = np.exp(2j * np.pi * s * x[:, :, ax] / L)
                amp += (w[1] - w[0]) * (w[4].conj() - w[3].conj())
        assert np.abs(amp.imag).max() < 1e-9
        amp = amp.real
    else:
        amp = np.ones(P.n)
    amp = amp * np.sqrt(P.size)
    return (amp / np.linalg.norm(amp)).astype(complex)
