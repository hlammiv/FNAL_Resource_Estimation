import numpy as np, sys
sys.dont_write_bytecode = True
from slabv import *
L, W = 16, 4
for M, r, nm in ((1, 1, "signal"), (-1, 1, "trivial"), (-1, -1, "R")):
    p0, _ = ground(L, W, M, r)
    for n in (16, 20, 24):
        p = trotter(p0, L, W, 0.0, (0, 1), n, 0.25, M, r)
        print(nm, n, "max |N_s - 16| with the ramp off:", np.abs(rows_occ(p, L, W) - L).max(), " max site density dev:", np.abs((np.abs(p)**2).reshape(L*W, 2, -1).sum((1, 2)) - 1).max())
