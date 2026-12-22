"""Ramp duration times the edge level spacing of the 4 x 16 slab (card R4-ch09-N05, 2026-12-21).

The chapter said the 2028 ramp is not adiabatic because its duration times the level spacing is 1.6. That number
came from caveat 7 of SUMMARY.md and no script printed it. This script prints the level spacings of the slab at
theta = 0 from slabv.py and the product with the ramp time at 16 and at 20 sweeps of dt = 0.25.
Follow-up card R4-ch09-N05-F (2026-12-22): the chapter prints 2.0 and the model holds 1.95, the 20-sweep product
with the gap that this script prints.

Three readings of "level spacing" are printed:
  gap       the half-filling gap of the full 128-mode Hamiltonian, E[64] - E[63]
  adjacent  the distance between the two lowest edge levels of one wall, |E(k = 3 pi / L)| - |E(k = pi / L)|
  linear    2 pi v / L with the edge velocity v = 1 of the Wilson slab at M = r = 1 (E = sin k on the wall)

Run from this folder: python3 v10_level_spacing.py > v10.out   (under a second)"""
import sys
import numpy as np
sys.dont_write_bytecode = True
from slabv import ground, strip_k

L, W, DT = 16, 4, 0.25
SURVEY_VALUE = 1.6       # caveat 7 of SUMMARY.md, the model's value until 2026-12-22
MODEL_VALUE = 1.95       # INFLOW_STATED["ramp_time_x_level_spacing"] in estimates/ch09_chiral_gauge.py (card R4-ch09-N05-F)

_, e = ground(L, W)
N = L * W
gap = float(e[N] - e[N - 1])

ks = (np.arange(L) + 0.5) * 2 * np.pi / L          # antiperiodic ring
edge = []
for k in ks:
    ek, vk = np.linalg.eigh(strip_k(W, k))
    wt = (np.abs(vk) ** 2).reshape(W, 2, -1).sum(1)
    for i in range(2 * W):
        if ek[i] > 0 and wt[0, i] > 0.7:            # positive-energy levels that sit on wall row 0
            edge.append((float(ek[i]), float(k if k < np.pi else k - 2 * np.pi), float(wt[0, i])))
edge.sort()
adjacent = edge[1][0] - edge[0][0]
linear = 2 * np.pi / L

print(f"slab {W} x {L}, M = r = 1, antiperiodic ring, theta = 0")
print("positive-energy levels with more than 70% of their weight on wall row 0 (E, k, weight):")
for E, k, w in edge:
    print(f"   E = {E:.4f}   k = {k:+.4f}   sin|k| = {abs(np.sin(k)):.4f}   weight on row 0 = {w:.3f}")
print(f"level spacing, gap       (half-filling gap E[{N}] - E[{N - 1}])      = {gap:.4f}")
print(f"level spacing, adjacent  (two lowest edge levels of one wall)    = {adjacent:.4f}")
print(f"level spacing, linear    (2 pi v / L, v = 1)                     = {linear:.4f}")
print()
print("ramp time x level spacing:")
print("   sweeps  ramp time    gap  adjacent  linear")
prod = {}
for n in (16, 20):
    T = n * DT
    prod[n] = (T * gap, T * adjacent, T * linear)
    print(f"   {n:6d}  {T:9.2f}  {prod[n][0]:5.2f}  {prod[n][1]:8.2f}  {prod[n][2]:6.2f}")
print()
print(f"value in the model: {MODEL_VALUE}, printed {prod[20][0]:.1f} in the chapter. Survey value (SUMMARY.md caveat 7): {SURVEY_VALUE}")
print(f"16 sweeps (ramp time 4): {prod[16][0]:.2f} with the gap, {prod[16][2]:.2f} with 2 pi v / L. Both round to 1.6.")
print(f"20 sweeps (ramp time 5, the chapter's ramp): {prod[20][0]:.2f} with the gap, {prod[20][1]:.2f} with the adjacent "
      f"edge levels, {prod[20][2]:.2f} with 2 pi v / L.")
print("RESULT: 1.6 is reproduced at 16 sweeps, the ramp of the survey instance (alternatives_edge250/SUMMARY.md item 1).")
print("For the 20-sweep ramp that the chapter counts the product is 2.0 (1.8 with the adjacent edge levels).")
print("The ramp is not adiabatic at either value. The model takes the 20-sweep product with the gap (card R4-ch09-N05-F,")
print("2026-12-22) and keeps the 16-sweep 1.56 on record.")
