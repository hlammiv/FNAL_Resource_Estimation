import numpy as np, sys
sys.dont_write_bytecode = True
from slabv import *
np.set_printoptions(linewidth=220, precision=3, suppress=True)
TWO_PI = 2 * np.pi


def run(L, W, rows, n, dt, M=1.0, r=1.0, shape="sin2", qth=TWO_PI, mode="trotter", hold=0, alternate=True, order=ORDER):
    p0, _ = ground(L, W, M, r)
    if mode == "trotter":
        p = trotter(p0, L, W, qth, rows, n, dt, M, r, 1.0, shape, alternate=alternate, hold=hold, order=order)
    elif mode == "pw":
        p = exact(p0, L, W, qth, rows, n, dt, M, r, shape, piecewise=True, hold=hold)
    else:
        p = exact(p0, L, W, qth, rows, n, dt, M, r, shape, sub=20, hold=hold)
    return rows_occ(p, L, W) - L, p


L, W = 16, 4
print("== A. sweeps at dt=0.25 (4x16, rows 0,1, sin2): Trotter circuit | exact H, theta piecewise | exact H, continuous ramp")
print("   n   T   | circuit dN rows                 | piecewise-exact                 | continuous-exact                | DW circuit far wall | trivial circuit max|dN|")
for n in (8, 10, 12, 14, 16, 18, 20, 24, 28, 32, 40, 48):
    c, _ = run(L, W, (0, 1), n, 0.25)
    pw, _ = run(L, W, (0, 1), n, 0.25, mode="pw")
    ex, _ = run(L, W, (0, 1), n, 0.25, mode="ex") if n <= 32 else (np.full(4, np.nan), None)
    dw, _ = run(L, W, (0, 1, 2, 3), n, 0.25)
    tr, _ = run(L, W, (0, 1), n, 0.25, M=-1.0)
    print(f"  {n:3d} {n*0.25:5.2f} | {c} | {pw} | {ex} | {dw[0]:+.3f} {dw[3]:+.3f} | {np.abs(tr).max():.3f}")

print("\n== B. dt at fixed n (rows 0,1, sin2): circuit / piecewise-exact wall row, far wall;  DW far wall;  trivial max")
for n, dts in [(8, (0.5, 0.6, 0.75)), (12, (0.25, 0.35, 0.5)), (16, (0.15, 0.2, 0.25, 0.3, 0.375, 0.5)), (24, (0.2, 0.25, 0.3))]:
    for dt in dts:
        c, _ = run(L, W, (0, 1), n, dt); pw, _ = run(L, W, (0, 1), n, dt, mode="pw")
        dw, _ = run(L, W, (0, 1, 2, 3), n, dt); tr, _ = run(L, W, (0, 1), n, dt, M=-1.0)
        print(f"  n={n:2d} dt={dt:5.3f} T={n*dt:5.2f} | circuit {c} | pw-exact wall {pw[0]:+.3f} far {pw[3]:+.3f} | DW {dw[0]:+.3f} {dw[3]:+.3f} | trivial {np.abs(tr).max():.3f}")

print("\n== C. ramp shape, dt=0.25 (circuit): wall, rows1+2, far")
for shape in ("sin2", "linear", "smooth"):
    for n in (12, 16, 24, 32):
        c, _ = run(L, W, (0, 1), n, 0.25, shape=shape)
        print(f"  {shape:7s} n={n:2d}: wall {c[0]:+.3f} rows1+2 {c[1]+c[2]:+.3f} far {c[3]:+.3f}")
print("   with a hold after the ramp (sin2, n=16): wall row vs hold sweeps:",
      [round(run(L, W, (0, 1), 16, 0.25, hold=h)[0][0], 3) for h in (0, 2, 4, 8, 16)])
print("   with a hold after the ramp (sin2, n=12): wall row vs hold sweeps:",
      [round(run(L, W, (0, 1), 12, 0.25, hold=h)[0][0], 3) for h in (0, 2, 4, 8, 16)])

print("\n== D. lattice (circuit, dt=0.25, sin2, holonomy on the lower half of the rows)")
for (W2, L2, rows) in [(4, 16, (0, 1)), (6, 16, (0, 1, 2)), (4, 24, (0, 1)), (4, 8, (0, 1)), (4, 12, (0, 1)), (3, 16, (0, 1)), (5, 16, (0, 1))]:
    for n in (12, 16, 24, 32):
        c, _ = run(L2, W2, rows, n, 0.25)
        print(f"  W={W2} L={L2} rows {rows} n={n:2d}: {c}")

print("\n== E. which rows carry the holonomy (4x16, circuit, dt=0.25)")
for rows in [(0,), (0, 1), (0, 1, 2), (0, 1, 2, 3), (1, 2), (3,), (2, 3), (1,)]:
    for n in (16, 24):
        c, _ = run(L, W, rows, n, 0.25)
        print(f"  rows {str(rows):14s} n={n}: {c}")

print("\n== F. alternation and order (4x16, rows 0,1, n=16, dt=0.25)")
print("   alternating:", run(L, W, (0, 1), 16, 0.25)[0])
print("   not alternating (first order):", run(L, W, (0, 1), 16, 0.25, alternate=False)[0])
print("   order hops first, on-site last:", run(L, W, (0, 1), 16, 0.25, order=["xe", "xo", "ye", "yo", "on"])[0])
print("   order y first:", run(L, W, (0, 1), 16, 0.25, order=["ye", "yo", "on", "xe", "xo"])[0])
print("   partial pump q theta = pi, 2pi, 4pi (n=16):", [np.round(run(L, W, (0, 1), 16, 0.25, qth=f * np.pi)[0], 3) for f in (1, 2, 4)])
