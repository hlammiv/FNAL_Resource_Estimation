import numpy as np, sys
sys.dont_write_bytecode = True
from slabv import *
np.set_printoptions(linewidth=220, precision=3, suppress=True)
L, W = 16, 4
TWO_PI = 2 * np.pi
p0, _ = ground(L, W)
pt, _ = ground(L, W, -1.0, 1.0)
print("stability of the wall-row number (circuit) under schedule changes; columns: wall, rows1+2, far | DW far | trivial max|dN|")
for n in (16, 20, 24):
    vals = []
    print(f"-- n = {n}")
    for shape in ("sin2", "linear", "smooth"):
        for dt in (0.2, 0.25, 0.3):
            for hold in (0, 2):
                c = rows_occ(trotter(p0, L, W, TWO_PI, (0, 1), n, dt, shape=shape, hold=hold), L, W) - L
                vals.append(c[0])
                if hold == 0:
                    dw = rows_occ(trotter(p0, L, W, TWO_PI, (0, 1, 2, 3), n, dt, shape=shape), L, W) - L
                    tr = rows_occ(trotter(pt, L, W, TWO_PI, (0, 1), n, dt, M=-1.0, shape=shape), L, W) - L
                    ex = rows_occ(exact(p0, L, W, TWO_PI, (0, 1), n, dt, shape=shape, piecewise=True), L, W) - L
                    print(f"   {shape:7s} dt={dt:4.2f} hold=0: {c[0]:+.3f} {c[1]+c[2]:+.3f} {c[3]:+.3f} | {dw[3]:+.3f} | {np.abs(tr).max():.3f} | exact-H wall {ex[0]:+.3f} (Trotter error {c[0]-ex[0]:+.3f})")
                else:
                    print(f"   {shape:7s} dt={dt:4.2f} hold=2: {c[0]:+.3f}")
    vals = np.array(vals)
    print(f"   spread of the wall-row number over these 18 schedules: min {vals.min():+.3f} max {vals.max():+.3f} mean {vals.mean():+.3f} rms dev from -1: {np.sqrt(((vals+1)**2).mean()):.3f}")
# time trace of the wall row during and after the ramp (exact H), to show the transient
print("\nwall row vs time, exact H, sin2 ramps of T = 4, 5, 6 followed by a hold (read every 0.5):")
for T in (4.0, 5.0, 6.0):
    n = int(T / 0.25)
    out = []
    for hold in range(0, 25, 2):
        c = rows_occ(exact(p0, L, W, TWO_PI, (0, 1), n, 0.25, piecewise=True, hold=hold), L, W) - L
        out.append(round(c[0], 3))
    print(f"  T={T}: {out}")
