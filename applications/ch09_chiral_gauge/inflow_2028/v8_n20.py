import numpy as np, sys
sys.dont_write_bytecode = True
from slabv import *
np.set_printoptions(linewidth=220, precision=3, suppress=True)
TP = 2*np.pi
def r(L, W, rows, n, dt=0.25, M=1.0, rr=1.0, mode="t", qth=TP, **kw):
    p0, _ = ground(L, W, M, rr)
    if mode == "t": p = trotter(p0, L, W, qth, rows, n, dt, M, rr, **kw)
    elif mode == "pw": p = exact(p0, L, W, qth, rows, n, dt, M, rr, piecewise=True)
    else: p = exact(p0, L, W, qth, rows, n, dt, M, rr, sub=20)
    return rows_occ(p, L, W) - L
n = 20
print("n=20 4x16 signal circuit:", r(16, 4, (0, 1), n), " exact-H piecewise:", r(16, 4, (0, 1), n, mode="pw"), " continuous:", r(16, 4, (0, 1), n, mode="ex"))
print("n=20 DW circuit:", r(16, 4, (0, 1, 2, 3), n), " exact-H:", r(16, 4, (0, 1, 2, 3), n, mode="pw"))
print("n=20 trivial:", r(16, 4, (0, 1), n, M=-1.0), "  R species:", r(16, 4, (0, 1), n, M=-1.0, rr=-1.0))
print("n=20 first order (no alternation):", r(16, 4, (0, 1), n, alternate=False))
print("n=20 6x16 rows 0-2:", r(16, 6, (0, 1, 2), n), "  4x24:", r(24, 4, (0, 1), n), " 4x8:", r(8, 4, (0, 1), n))
for rows in [(0,), (0, 1, 2), (1,), (2, 3)]:
    print(f"n=20 rows {rows}:", r(16, 4, rows, n))
res = {q: r(16, 4, (0, 1), n, qth=TP*q/5) for q in (3, 4, 5)}
r5 = r(16, 4, (0, 1), n, M=-1.0, rr=-1.0)
print("n=20 common field: L3", res[3], "L4", res[4], "L5", res[5])
print("   sums: {L3,L4,R5}", 3*res[3]+4*res[4]+5*r5, " {L3,L4,L5}", 3*res[3]+4*res[4]+5*res[5])
print("   linearity:", [round(res[q][0]/(q/5), 4) for q in (3, 4, 5)])
# nonlinearity check: beyond one flux quantum
print("n=20 q theta = 4 pi:", r(16, 4, (0, 1), n, qth=2*TP), " n=40:", r(16, 4, (0, 1), 40, qth=2*TP))
# trivial control with M=-1 vs dt
print("trivial M=-1, n=20, dt=0.25/0.3:", np.abs(r(16, 4, (0, 1), 20, M=-1.0)).max(), np.abs(r(16, 4, (0, 1), 20, dt=0.3, M=-1.0)).max())
# single-row Wilson ring (1+1D vector-like Dirac fermion): nothing to measure by row; check edge-resolved? total N conserved
