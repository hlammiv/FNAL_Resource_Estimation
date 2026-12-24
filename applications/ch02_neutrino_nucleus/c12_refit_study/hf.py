"""Hartree-Fock for A = 4n, same n orbitals for four species, with the pair table U, triples D and quadruples Q of afmc.cpp.
E = 4 tr(KG) + 8 sum U n n - 2 sum U |G|^2 + 4 D sum n^3 + Q sum n^4. Dense self-consistent field on L^3.
Usage: from hf import solve"""
import numpy as np
from fewbody import pair_table


def tables(L, t, Cf, s, C0, C1):
    N = L ** 3
    U = pair_table(L, Cf, s, C1); U[0, 0, 0] += C0
    x = np.array(np.unravel_index(np.arange(N), (L,) * 3)).T
    d = (x[:, None] - x[None]) % L
    UU = U[d[..., 0], d[..., 1], d[..., 2]]
    K = 6 * t * np.eye(N)
    for ax in range(3):
        for sg in (1, -1):
            K[np.arange(N), np.ravel_multi_index(((x + sg * np.eye(3, dtype=int)[ax]) % L).T, (L,) * 3)] -= t
    return x, UU, K


def solve(n, L, t, Cf=0.0, s=0.0, C0=0.0, C1=0.0, D=0.0, Q=0.0, starts=6, nit=400, seed=1):
    x, UU, K = tables(L, t, Cf, s, C0, C1)
    N, rng, best = L ** 3, np.random.default_rng(seed), None
    allE = []
    for st in range(starts):
        c = np.zeros((n, 3)) if st == 0 else rng.normal(size=(n, 3)) * (0.5 + 0.5 * st)
        r = (x[None] - (L // 2) - c[:, None] + L / 2) % L - L / 2
        phi = np.exp(-(r ** 2).sum(2) / 3) * (1 + 0.3 * (r * rng.normal(size=(n, 1, 3))).sum(2))
        phi = np.linalg.qr((phi + 1e-3 * rng.normal(size=phi.shape)).T)[0].T
        G, last = phi.T @ phi, 1e9
        for it in range(nit):
            nn = np.diag(G)
            h = K - UU * G
            h[np.arange(N), np.arange(N)] += 4 * UU @ nn + 3 * D * nn ** 2 + Q * nn ** 3
            # level shift keeps the iteration stable
            w, v = np.linalg.eigh(h - 20 * G)
            phi = v[:, :n].T
            G = 0.3 * G + 0.7 * phi.T @ phi
            g = phi.T @ phi; q = np.diag(g)
            E = 4 * (K * g).sum() + 8 * q @ UU @ q - 2 * (UU * g * g).sum() + 4 * D * (q ** 3).sum() + Q * (q ** 4).sum()
            if abs(E - last) < 1e-7:
                break
            last = E
        allE.append(float(E))
        if best is None or E < best[0] - 1e-6:
            best = (float(E), phi.copy())
    return best[0], best[1], allE
