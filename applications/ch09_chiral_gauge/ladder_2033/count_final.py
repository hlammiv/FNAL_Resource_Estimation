import sys
sys.dont_write_bytecode = True
from count2033 import *
dt = 0.05
print("Final instances.  dt = 0.05 per sweep.  Ramp time = 6.25 Lx (ramp time x edge level spacing 2 pi v / Lx = 78, ASSUMED, not emulated).")
print("Evolution 47.5 = 1.5 periods of the chiral-count mode at e^2 = 0.0025 (omega = 0.20); 23.75 at e^2 = 0.01.")
for Lx, Ly, lab in [(16, 4, "smaller variant"), (48, 4, "2033 target"), (64, 4, "larger variant")]:
    tr = 6.25 * Lx
    instance(Lx, Ly, 8, int(tr / dt), int(47.5 / dt), 40, 1900, lab + f" (ramp {tr:.0f}, evolution 47.5)")
instance(48, 4, 8, int(300 / dt), int(23.75 / dt), 40, 1900, "2033 target at e^2 = 0.01 (ramp 300, evolution 23.75)")
instance(48, 4, 8, int(150 / dt), int(47.5 / dt), 40, 1900, "2033 target with half the ramp (ramp 150, evolution 47.5)")
instance(48, 4, 8, int(300 / 0.1), int(47.5 / 0.1), 40, 1900, "2033 target at dt = 0.1 (first-order gaps 9% off on the 2x2 test)")
