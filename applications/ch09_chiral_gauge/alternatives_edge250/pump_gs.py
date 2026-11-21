"""Pump from the exact half-filled ground state (Givens-network preparation), Trotterized as the counted circuit.
Finds the shortest pump and tabulates the per-species responses and the controls."""
import numpy as np, sys
from wil import H_square, ring_index
from pump_rt import region_stats
from explore import pump_only, gs, sweep
from pump_rt import sched
np.set_printoptions(linewidth=220, precision=3, suppress=True)

def static(n, c, qth, chir=1, M=1.0):
    ring = ring_index(n).ravel(); reg = [a for a in range(n * n) if ring[a] < c]
    a = region_stats(gs(n, c, M=M, chir=chir, th=qth), n, reg); b = region_stats(gs(n, c, M=M, chir=chir), n, reg)
    return a[0] - b[0], b[1]

for n, c in [(5, 1), (6, 1), (8, 1), (8, 2), (10, 2)]:
    s, v = static(n, c, 2 * np.pi)
    print(f"\n== n={n} c={c}: static dN(q theta = 2 pi) = {s:+.3f}, ground-state Var(N_region) = {v:.2f}")
    for dt, npump in [(0.25, 8), (0.25, 12), (0.25, 16), (0.25, 24), (0.30, 10), (0.30, 14), (0.20, 20)]:
        if n == 10 and (dt, npump) not in [(0.25, 16), (0.25, 24)]:
            continue
        d, var = pump_only(n, c, dt, npump)
        dm, _ = pump_only(n, c, dt, npump, chir=-1)
        dtv, _ = pump_only(n, c, dt, npump, M=-1.0)
        dtv2, _ = pump_only(n, c, dt, npump, M=-0.5)
        print(f"   dt={dt:.2f} sweeps={npump:3d} T={dt*npump:4.1f}: dN chir+ {d:+.3f}  chir- {dm:+.3f}  Var {var:.2f} | trivial M=-1 {dtv:+.4f}  M=-0.5 {dtv2:+.4f}")
    if n in (6, 8):
        dt, npump = 0.25, 16
        print(f"   common background field, theta_max = 2 pi/5 (dt={dt}, {npump} sweeps); static in brackets")
        tot_af = tot_an = 0.0
        for q, chir in [(3, 1), (4, 1), (5, -1), (5, 1)]:
            d, var = pump_only(n, c, dt, npump, chir=chir, qth=2 * np.pi * q / 5)
            s, _ = static(n, c, 2 * np.pi * q / 5, chir=chir)
            print(f"     q={q} chir={chir:+d}: dN = {d:+.3f} [{s:+.3f}]  continuum {-chir*q/5:+.2f}   Var {var:.2f}")
            if (q, chir) != (5, 1): tot_af += q * d
            if (q, chir) != (5, -1): tot_an += q * d
        print(f"     sum q dN: anomaly-free {{L3,L4,R5}} = {tot_af:+.3f}   anomalous {{L3,L4,L5}} = {tot_an:+.3f}   (continuum 0, -10)")
        print(f"   full winding theta_max = 2 pi (q theta = 2 pi q), same circuit length")
        for q, chir in [(3, 1), (4, 1), (5, -1)]:
            d, var = pump_only(n, c, dt, npump, chir=chir, qth=2 * np.pi * q)
            d2, var2 = pump_only(n, c, dt, 3 * npump, chir=chir, qth=2 * np.pi * q)
            print(f"     q={q} chir={chir:+d}: dN = {d:+.3f} ({npump} sweeps), {d2:+.3f} ({3*npump} sweeps)   continuum {-chir*q:+d}")
