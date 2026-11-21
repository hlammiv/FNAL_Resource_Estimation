"""Static (adiabatic, fixed particle number) anomaly inflow on the open square.
Rim holonomy theta is extended into the bulk (a) uniformly, Sen 2610.11035 eq. aphibar, A_phi ~ r (c = 0),
(b) with an unflowed collar of c plaquette rings (Dang-Karur-Sen 2606.05305: r A_phi const near the rim).
Species of charge q sees q*theta.  Reports the fermion number that leaves the outer site rings."""
import numpy as np, sys
from wil import H_square, site_weights, ring_index, flux_links
np.set_printoptions(linewidth=200, precision=3, suppress=True)


def ring_occ(n, **kw):
    e, v = np.linalg.eigh(H_square(n, **kw))
    N = n * n
    w = site_weights(v[:, :N], n).sum(1)          # half filling: lowest n^2 of 2 n^2 levels
    ring = ring_index(n).ravel()
    gapF = e[N] - e[N - 1]
    return np.array([w[ring == k].sum() for k in range((n + 1) // 2)]), gapF, e


for n in (5, 6, 8, 10):
    print(f"\n==== open square n={n} (sites {n*n}, rings {(n+1)//2}) ====")
    base, g0, _ = ring_occ(n)
    print(f"  theta=0: ring occupations {base}, gap at half filling {g0:.3f}")
    for c in (0, 1, 2):
        if n - 1 - 2 * c < 1:
            continue
        ncore = flux_links(n, 1.0, c)[1]
        for chir, q in [(+1, 1), (+1, 3), (+1, 4), (-1, 5)]:
            out = []
            mingap = 9
            minbulk = 9
            for f in (0.25, 0.5, 0.75, 1.0):
                occ, g, e = ring_occ(n, chir=chir, q=q, theta=2 * np.pi * f, c=c)
                b0, _, _ = ring_occ(n, chir=chir, q=q, theta=0.0, c=c)
                d = occ - b0
                out.append((f, d))
                mingap = min(mingap, g)
            kc = min(c + 1, len(base))            # collar = site rings 0..c  (edge mode + zero-field region)
            s = "  ".join(f"f={f:.2f}: dN(rings<= {kc-1})={d[:kc].sum():+.3f}" for f, d in out)
            print(f"  c={c} (core plaquettes {ncore:3d}, flux/plaq at theta=2pi: {q/ncore:.3f} x 2pi) chir={chir:+d} q={q}: {s}  [min level gap at filling {mingap:.3f}]")
    # controls
    for name, kw in [("trivial M=-1", dict(M=-1.0)), ("no hopping", dict(lam=0.0))]:
        b0, _, _ = ring_occ(n, **kw)
        occ, g, _ = ring_occ(n, q=3, theta=2 * np.pi, c=1, **kw)
        print(f"  CONTROL {name}: q=3, c=1, theta=2pi: dN(rings<=1)={ (occ-b0)[:2].sum():+.4f}, dN(ring0)={(occ-b0)[0]:+.4f}")
    # 3-4-5-0 gauge charge that leaves the collar, and the anomalous set 3,4,5 all one chirality
    c = 1
    tot = {}
    for chir, q in [(+1, 3), (+1, 4), (-1, 5), (+1, 5)]:
        b0, _, _ = ring_occ(n, chir=chir, q=q, theta=0.0, c=c)
        occ, _, _ = ring_occ(n, chir=chir, q=q, theta=2 * np.pi, c=c)
        tot[(chir, q)] = (occ - b0)[:2].sum()
    af = 3 * tot[(1, 3)] + 4 * tot[(1, 4)] + 5 * tot[(-1, 5)]
    an = 3 * tot[(1, 3)] + 4 * tot[(1, 4)] + 5 * tot[(1, 5)]
    print(f"  per-species dN_collar at theta=2pi (c=1): L3 {tot[(1,3)]:+.3f}  L4 {tot[(1,4)]:+.3f}  R5 {tot[(-1,5)]:+.3f}  L5 {tot[(1,5)]:+.3f}")
    print(f"  gauge charge leaving collar: anomaly-free {{L3,L4,R5}}: {af:+.3f}   anomalous {{L3,L4,L5}}: {an:+.3f}  (continuum 0 and -50 or +50)")
