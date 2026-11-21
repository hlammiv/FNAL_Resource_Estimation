import numpy as np, sys
sys.dont_write_bytecode = True
from slabv import *
np.set_printoptions(linewidth=200, precision=3, suppress=True)
L, W = 16, 4
# 0. construction cross-check
a = a_of(0.7, L, W, (0, 1))
print("H(pieces) == H(e1 literal):", np.abs(H_full(L, W, a) - H_e1_direct(L, W, a)).max())
B = s3 @ (s1 + s0) / 2
print("rank of hop matrix s3(s1+1)/2:", np.linalg.matrix_rank(B), " s3(s2+1)/2:", np.linalg.matrix_rank(s3 @ (s2 + s0) / 2))

# 1. edge spectrum
print("\n== edge spectrum, W=4, L=16 antiperiodic")
ks = (np.arange(L) + 0.5) * 2 * np.pi / L
ks = np.sort(np.where(ks > np.pi, ks - 2 * np.pi, ks))
nwall = {0: 0, W - 1: 0}
for k in ks:
    e, v = np.linalg.eigh(strip_k(W, k))
    wt = (np.abs(v) ** 2).reshape(W, 2, -1).sum(1)
    assert (e < 0).sum() == W
    ln = []
    for i in np.argsort(np.abs(e))[:2]:
        ln.append(f"E={e[i]:+.4f} row0={wt[0, i]:.3f} row3={wt[-1, i]:.3f}")
        for wall in (0, W - 1):
            if abs(e[i]) < 0.9 and wt[wall, i] > 0.7:
                nwall[wall] += 1
    print(f"  k={k:+.3f} sin k={np.sin(k):+.4f} | " + " | ".join(ln) + f" | third |E|={np.sort(np.abs(e))[2]:.3f}")
print("  edge momenta (|E|<0.9 and >70% on the wall row): row 0:", nwall[0], " row 3:", nwall[W - 1])
phi0, e = ground(L, W)
N = L * W
print(f"  half-filling gap {e[N]-e[N-1]:.4f}; levels with |E|<0.9: {(np.abs(e)<0.9).sum()}; exactly W filled per k: yes (asserted)")
print("  ground-state row occupations:", rows_occ(phi0, L, W), " site density uniform?",
      np.abs((np.abs(phi0) ** 2).reshape(N, 2, -1).sum((1, 2)) - 1).max())

# 2. the three arms at 16 sweeps dt 0.25, and the designer's subtraction (theta=0 Trotter reference)
def dN(L, W, qth, rows, n=16, dt=0.25, M=1.0, r=1.0, hop=1.0, shape="sin2", ref="trotter0", **kw):
    p0, _ = ground(L, W, M, r, hop)
    p1 = trotter(p0, L, W, qth, rows, n, dt, M, r, hop, shape, **kw)
    if ref == "trotter0":
        pr = trotter(p0, L, W, 0.0, rows, n, dt, M, r, hop, shape, **kw)
    else:
        pr = p0
    return rows_occ(p1, L, W) - rows_occ(pr, L, W), p1, pr

print("\n== arms, 4x16, 16 sweeps, dt=0.25, q theta_max = 2 pi")
for name, kw in [("signal: holonomy rows 0,1", dict(rows=(0, 1))),
                 ("control DW: holonomy all rows", dict(rows=(0, 1, 2, 3))),
                 ("control trivial M=-1 (r=1)", dict(rows=(0, 1), M=-1.0)),
                 ("control hopping off", dict(rows=(0, 1), hop=0.0)),
                 ("opposite chirality (M,r)=(-1,-1)", dict(rows=(0, 1), M=-1.0, r=-1.0))]:
    d, p1, pr = dN(L, W, 2 * np.pi, **kw)
    d2, _, _ = dN(L, W, 2 * np.pi, ref="gs", **kw)
    print(f"  {name:34s} dN rows {d}  (vs untouched ground state: {d2});  theta=0 Trotter drift of rows: {rows_occ(pr, L, W) - 16}")

print("\n== common field theta_max = 2 pi/5, rows 0,1, 16 sweeps")
res = {}
for q, ch in [(3, 1), (4, 1), (5, 1), (5, -1)]:
    d, p1, pr = dN(L, W, 2 * np.pi * q / 5, (0, 1), M=ch * 1.0, r=ch * 1.0)
    res[(q, ch)] = d
    print(f"  q={q} chir={ch:+d}: {d}")
af = 3 * res[(3, 1)] + 4 * res[(4, 1)] + 5 * res[(5, -1)]
an = 3 * res[(3, 1)] + 4 * res[(4, 1)] + 5 * res[(5, 1)]
print("  sum q dN by row, {L3,L4,R5}:", af)
print("  sum q dN by row, {L3,L4,L5}:", an)
# vector-like content {L3, R3}: also zero
d3r, _, _ = dN(L, W, 2 * np.pi * 3 / 5, (0, 1), M=-1.0, r=-1.0)
print("  sum q dN by row, vector-like {L3,R3}:", 3 * res[(3, 1)] + 3 * d3r)
# linearity in q theta
print("  wall row dN / (q theta/2pi):", [round(res[(q, 1)][0] / (q / 5), 4) for q in (3, 4, 5)])
