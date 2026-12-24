"""Exact A = 4, 8, 12 on 2^3 for the Hamiltonian of afmc.cpp (adapted from ../c12_2033_study/ed2cubed.py). Tests only."""
import itertools
import numpy as np
from scipy.sparse.linalg import LinearOperator, eigsh
from fewbody import pair_table


def ed2(n, t, Cf=0.0, s=0.0, C0=0.0, C1=0.0, D=0.0, Q=0.0, st=0.0, c2=0.0, c3=0.0, c4=0.0, res=0):
    states = list(itertools.combinations(range(8), n)); idx = {q: i for i, q in enumerate(states)}; d = len(states)
    K = np.zeros((d, d))
    for q in states:
        K[idx[q], idx[q]] = 6 * t * n
        for p, a in enumerate(q):
            for ax in range(3):
                b = a ^ (1 << ax)
                if b in q:
                    continue
                new = list(q); new[p] = b
                perm = sorted(range(n), key=lambda i: new[i])
                K[idx[tuple(sorted(new))], idx[q]] -= 2 * t * (-1) ** sum(perm[i] > perm[j] for i in range(n) for j in range(i + 1, n))
    occ = np.zeros((d, 8))
    for q in states:
        occ[idx[q], list(q)] = 1
    U = pair_table(2, Cf, s, C1); U[0, 0, 0] += C0; U = U.ravel()
    M = np.array([[U[i ^ j] for j in range(8)] for i in range(8)])
    o2 = (occ[:, None] + occ[None]).reshape(d * d, 8)
    V = np.empty((d * d, d * d), np.float32)
    f = lambda o: 0.5 * ((o @ M) * o).sum(-1) - 0.5 * U[0] * o.sum(-1) + D * (o * (o - 1) * (o - 2)).sum(-1) / 6 + Q * (o * (o - 1) * (o - 2) * (o - 3)).sum(-1) / 24    # noqa: E731
    fs = np.array([[1.0 if i == j else (2 * st if bin(i ^ j).count("1") == 1 else 0.0) for j in range(8)] for i in range(8)])

    def g(o):
        # :rt^k:/k! is the elementary symmetric polynomial of the weights f(n-x), one factor (1 + z f) per particle
        if c2 == 0:
            return 0.0
        if res:
            ph = c3 / c2; lam = -c2 / ph ** 2
            return sum(-lam * (np.prod((1 + ph * fs[n]) ** o, axis=1) - 1 - ph * (o @ fs[n])) for n in range(8))
        tot = 0.0
        for n in range(8):
            p = [np.ones(len(o))] + [np.zeros(len(o)) for _ in range(4)]
            for x in range(8):
                y = fs[n, x]; m = o[:, x]
                if y == 0:
                    continue
                b = [1, m * y, m * (m - 1) / 2 * y ** 2, m * (m - 1) * (m - 2) / 6 * y ** 3, m * (m - 1) * (m - 2) * (m - 3) / 24 * y ** 4]
                p = [sum(p[i] * b[k - i] for i in range(k + 1)) for k in range(5)]
            tot = tot + c2 * p[2] + c3 * p[3] + c4 * p[4]
        return tot
    for i in range(d * d):
        V[i] = f(o2[i] + o2) + g(o2[i] + o2)
    V = V.reshape((d,) * 4)

    def mv(v):
        v = v.reshape((d,) * 4); y = V * v
        for ax in range(4):
            y = y + np.moveaxis(np.tensordot(K, v, axes=(1, ax)), 0, ax)
        return y.ravel()
    from hf import solve
    phi = solve(n, 2, t, Cf, s, C0 + c2, C1, D + c3, Q, starts=3)[1]              # start vector: the Hartree-Fock determinant
    det = np.array([np.linalg.det(phi[:, list(q)]) for q in states])
    v0 = np.einsum('i,j,k,l->ijkl', det, det, det, det).ravel()
    return float(eigsh(LinearOperator((d ** 4,) * 2, matvec=mv, dtype=float), k=1, which="SA", v0=v0, tol=1e-6 if n < 3 else 1e-3, ncv=20 if n == 3 else 12)[0][0])
