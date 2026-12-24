"""Exact A = 2, 3 energies (SU(4) symmetric states, zero total momentum) on L^3 for the smeared contact model of ed4s.cpp.

H = K + (C/2) sum_n :rt(n)^2: + C1 (nearest-neighbor pairs) + D (on-site triples), rt(n) = rho(n) + s sum_nn rho(n'), t = hbar^2/(2 m a^2).
"""
import numpy as np
from scipy.sparse.linalg import LinearOperator, eigsh

T14 = 10.5794                               # chapter hop at a = 1.4 fm (MeV)


def hop(a):
    return T14 * (1.4 / a) ** 2


def pair_table(L, C, s, C1=0.0):
    f = np.zeros((L, L, L)); f[0, 0, 0] = 1
    for ax in range(3):
        for d in (1, -1):
            i = [0, 0, 0]; i[ax] = d % L; f[tuple(i)] += s
    k = np.fft.fftn(f)
    U = C * np.fft.ifftn(k * k.conj()).real
    for ax in range(3):
        for d in (1, -1):
            i = [0, 0, 0]; i[ax] = d % L; U[tuple(i)] += C1
    return U


def eps(L, t):
    c = 2 * t * (1 - np.cos(2 * np.pi * np.arange(L) / L))
    return c[:, None, None] + c[None, :, None] + c[None, None, :]


def two(L, t, C, s, C1=0.0):
    U, e = pair_table(L, C, s, C1), 2 * eps(L, t)
    n = L ** 3
    mv = lambda v: (np.fft.ifftn(e * np.fft.fftn(v.reshape(L, L, L))).real + U * v.reshape(L, L, L)).ravel()    # noqa: E731
    return float(eigsh(LinearOperator((n, n), matvec=mv, dtype=float), k=2, which="SA", v0=np.ones(n) + 9 * (np.arange(n) == 0))[0].min())


def three(L, t, C, s, C1=0.0, D=0.0, grad=False):
    U = pair_table(L, C, s, C1)
    m = L ** 3
    x = np.array(np.unravel_index(np.arange(m), (L,) * 3)).T
    d = (x[:, None] - x[None]) % L
    V = U.ravel()[:, None] + U.ravel()[None] + U[d[..., 0], d[..., 1], d[..., 2]]
    V[0, 0] += D
    nb = [np.ravel_multi_index(((x + sg * np.eye(3, dtype=int)[ax]) % L).T, (L,) * 3) for ax in range(3) for sg in (1, -1)]

    def mv(v):
        v = v.reshape(m, m)
        y = (18 * t + V) * v
        for p in nb:
            w = v[p]
            y -= t * (w + v[:, p] + w[:, p])
        return y.ravel()
    r = np.minimum(x, L - x); r = np.exp(-0.7 * np.sqrt((r ** 2).sum(1)))
    v0 = (r[:, None] * r[None]).ravel()
    E, v = eigsh(LinearOperator((m * m, m * m), matvec=mv, dtype=float), k=1, which="SA", v0=v0, tol=1e-7)
    if not grad:
        return float(E[0])
    q = (v[:, 0] ** 2).reshape(m, m)
    u = pair_table(L, 1.0, s).ravel(); W = u[:, None] + u[None] + u[np.ravel_multi_index(np.moveaxis(d, 2, 0), (L,) * 3)]
    return float(E[0]), float((q * W).sum()), float(q[0, 0])



def three_smeared(L, t, C, s, D, s3=None):
    """A = 3 with V = sum_n [C/2 :rt^2: + D/6 :rt3^3:], rt3 smeared with s3 (default s). Returns E, dE/dC, dE/dD, mean square radius in lattice units."""
    m = L ** 3

    def smear(s):
        f = np.zeros((L, L, L)); f[0, 0, 0] = 1
        for ax in range(3):
            for d in (1, -1):
                i = [0, 0, 0]; i[ax] = d % L; f[tuple(i)] += s
        return f
    f = smear(s); s3 = s if s3 is None else s3
    x = np.array(np.unravel_index(np.arange(m), (L,) * 3)).T
    d = (x[:, None] - x[None]) % L; dd = np.ravel_multi_index(np.moveaxis(d, 2, 0), (L,) * 3)
    F = f.ravel()[dd]                                       # F[n, r] = f(n - r)
    u = F.T @ f.ravel(); P = u[:, None] + u[None] + u[dd]
    f = smear(s3); F = f.ravel()[dd]; T = np.zeros((m, m))
    for n in np.nonzero(f.ravel())[0]:
        T += f.ravel()[n] * np.outer(F[n], F[n])
    V = C * P + D * T
    nb = [np.ravel_multi_index(((x + sg * np.eye(3, dtype=int)[ax]) % L).T, (L,) * 3) for ax in range(3) for sg in (1, -1)]

    def mv(v):
        v = v.reshape(m, m); y = (18 * t + V) * v
        for p in nb:
            w = v[p]; y -= t * (w + v[:, p] + w[:, p])
        return y.ravel()
    r2 = (np.minimum(x, L - x) ** 2).sum(1); r = np.exp(-0.7 * np.sqrt(r2))
    E, v = eigsh(LinearOperator((m * m, m * m), matvec=mv, dtype=float), k=1, which="SA", v0=(r[:, None] * r[None]).ravel(), tol=1e-7)
    q = (v[:, 0] ** 2).reshape(m, m)
    return float(E[0]), float((q * P).sum()), float((q * T).sum()), float((q * (r2[:, None] + r2[None] + r2[dd])).sum() / 9)


if __name__ == "__main__":
    print("3H on-site SU(4), 6^3, stage 1 value -8.041:", three(6, T14, -87.91095963, 0, 0, 126.95408872))
