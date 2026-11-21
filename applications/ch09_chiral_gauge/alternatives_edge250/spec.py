"""Question 2: is the edge mode chiral and gapless at the sizes that fit?  Free single-particle spectra."""
import numpy as np
from wil import H_square, H_strip_k, site_weights, ring_index
np.set_printoptions(linewidth=200, precision=3, suppress=True)

# bulk gap of the infinite lattice at M = r = 1
ks = np.linspace(-np.pi, np.pi, 241)
KX, KY = np.meshgrid(ks, ks)
gap = np.sqrt(np.sin(KX) ** 2 + np.sin(KY) ** 2 + (np.cos(KX) + np.cos(KY) - 1) ** 2).min()
print(f"infinite-lattice bulk gap (half the band gap) at M=r=1: {gap:.3f}")

print("\n== STRIP (periodic x, L sites, antiperiodic; open s, W rows): edge branch per momentum")
for W, L in [(2, 8), (3, 8), (4, 8), (4, 12), (4, 16), (4, 24), (6, 16), (5, 20)]:
    kk = (np.arange(L) + 0.5) * 2 * np.pi / L
    kk = np.where(kk > np.pi, kk - 2 * np.pi, kk)
    rows = []
    for k in sorted(kk):
        e, v = np.linalg.eigh(H_strip_k(W, k))
        i = np.argmin(np.abs(e))            # level closest to zero
        w = (np.abs(v[:, i]) ** 2).reshape(W, 2).sum(1)
        e2 = np.sort(np.abs(e))
        rows.append((k, e[i], w[0], w[-1], e2[2]))   # e2[2]: next level above the +- pair
    n_edge = sum(1 for r_ in rows if abs(r_[1]) < 0.9 * gap and max(r_[2], r_[3]) > 0.7)
    print(f" W={W} L={L}: qubits/species={2*W*L}, momenta with an edge level (|E|<0.9 gap, >70% on one wall row): {n_edge} of {L}")
    for k, e, w0, w1, nxt in rows:
        if abs(k) < np.pi / 2 + 0.05:
            print(f"    k={k:+.3f}  E={e:+.4f}  sin(k)={np.sin(k):+.4f}  weight row0={w0:.3f} rowW-1={w1:.3f}  next |E|={nxt:.3f}")
    # hybridization at k=0 with periodic BC (wall-mirror splitting)
    e0 = np.sort(np.abs(np.linalg.eigvalsh(H_strip_k(W, 0.0))))
    print(f"    k=0 (periodic) wall-mirror splitting 2|E|={2*e0[0]:.2e};  at k=pi/4: {2*np.sort(np.abs(np.linalg.eigvalsh(H_strip_k(W, np.pi/4))))[0]:.4f} vs 2 sin = {2*np.sin(np.pi/4):.4f}")

print("\n== OPEN SQUARE n x n (Kaplan-Sen case iii, no mirror): in-gap levels")
for n in (4, 5, 6, 7, 8, 10, 12):
    H = H_square(n)
    e, v = np.linalg.eigh(H)
    w = site_weights(v, n)
    ring = ring_index(n).ravel()
    w0 = w[ring == 0].sum(0); w01 = w[ring <= 1].sum(0)
    ing = np.abs(e) < 0.9 * gap
    pos = np.where(ing & (e > 0))[0]
    print(f" n={n}: sites={n*n} qubits/species={2*n*n} rim sites={4*(n-1)}  in-gap levels={ing.sum()} "
          f"(2 pi/perimeter={2*np.pi/(4*(n-1)):.3f})")
    print("    E>0 in gap      :", np.round(e[pos], 3))
    print("    spacing         :", np.round(np.diff(np.concatenate([[-e[pos][0]], e[pos]])), 3))
    print("    weight ring 0   :", np.round(w0[pos], 2))
    print("    weight rings 0-1:", np.round(w01[pos], 2))
    # chirality: sign of the circulating current of each in-gap level = d E / d(theta) under a rim holonomy
    dth = 1e-3
    e2 = np.linalg.eigvalsh(H_square(n, theta=dth, c=max(0, (n - 1) // 2 - 0)))  # flux through the centre plaquette(s) only
    sl = (e2 - e) / dth
    allin = np.where(ing)[0]
    print("    dE/dtheta (all in-gap levels, sign = direction of circulation):", np.round(sl[allin] * 4 * (n - 1) / 1.0, 2), "(x perimeter)")
    # trivial insulator control
    et = np.linalg.eigvalsh(H_square(n, M=-1.0))
    print(f"    trivial control M=-1: lowest |E| = {np.abs(et).min():.3f}")
