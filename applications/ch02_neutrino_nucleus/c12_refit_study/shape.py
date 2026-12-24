"""Point radius and site occupation of a localized determinant (one image, translations ignored)."""
import numpy as np


def shape(x, L, a):
    """x: orbitals (n, L^3), any normalization. Returns rms point radius about the center of mass in fm, and the sorted
    probability that a site holds a nucleon of a given species."""
    q = np.linalg.qr(np.asarray(x).reshape(-1, L ** 3).T)[0].T
    G = q.T @ q; n = np.diag(G); A = 4 * len(q)
    X = np.array(np.unravel_index(np.arange(L ** 3), (L,) * 3)).T
    d = np.abs(X[:, None] - X[None]); d2 = (np.minimum(d, L - d) ** 2).sum(-1)
    s = 0.5 * (d2 * (16 * np.outer(n, n) - 4 * G * G)).sum()
    return a * np.sqrt(s) / A, np.sort(n)[::-1]
