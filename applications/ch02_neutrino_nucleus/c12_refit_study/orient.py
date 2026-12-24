"""Cubic images of one determinant: overlaps, generator-coordinate spectrum, one-body shape. Usage: orient.py bindir orbfile n L '{params}'"""
import itertools, json, sys
import numpy as np
from scipy.linalg import eigh
from vap import kernels


def images(phi, L):
    """Distinct images of a determinant under the 48 cubic operations (about site 0), as orbital arrays."""
    N = L ** 3; x = np.array(np.unravel_index(np.arange(N), (L,) * 3)).T
    out = []
    for perm in itertools.permutations(range(3)):
        for sg in itertools.product((1, -1), repeat=3):
            y = (x[:, perm] * np.array(sg)) % L
            out.append(phi[:, np.ravel_multi_index(y.T, (L,) * 3)])
    return out


def distinct(phi, L):
    F = lambda p: np.fft.fftn(p.reshape(-1, L, L, L), axes=(1, 2, 3))    # noqa: E731
    keep = []
    for q in images(phi, L):
        fq = F(q); new = True
        for k in keep:
            fk = F(k); c = np.fft.ifftn(np.einsum("ixyz,jxyz->ijxyz", fk.conj(), fq), axes=(2, 3, 4)).real
            if np.abs(np.linalg.det(np.moveaxis(c.reshape(len(phi), len(phi), -1), 2, 0))).max() > 0.9999:
                new = False
                break
        if new:
            keep.append(q)
    return keep


if __name__ == "__main__":
    W, f, n, L, p = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), json.loads(sys.argv[5])
    phi = np.fromfile(f).reshape(n, -1); im = distinct(phi, L)
    rho = (phi ** 2).sum(0).reshape(L, L, L); print("images", len(im), "largest site densities of one species", np.round(np.sort(rho.ravel())[::-1][:10], 3))
    H, S = kernels(np.array(im), W, n, len(im), L, **p)
    H = (H + H.T) / 2; S = (S + S.T) / 2
    print("S / S00\n", np.round(S / S[0, 0], 4)[:6, :6]); w = eigh(H, S, eigvals_only=True) if np.linalg.eigvalsh(S).min() > 1e-8 * S[0, 0] else None
    print("E of one image", H[0, 0] / S[0, 0], "spectrum of mixed images", w)
