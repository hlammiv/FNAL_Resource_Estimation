import numpy as np, sys
sys.dont_write_bytecode = True
from ed_smg import *
m = Model(2, 2, "af")
def spec(g, th, mv=None):
    if mv is not None:
        for i, t in enumerate(m.terms): t["move"] = mv[i % 2]
    mats = m.hop_mats(th); dim = m.dim; Hd = np.zeros((dim, dim), complex)
    for i in range(dim):
        e = np.zeros(dim, complex); e[i] = 1; Hd[:, i] = m.flat(m.matvec(m.unflat(e), mats, g, th))
    return np.linalg.eigvalsh(Hd)
for mv in ((4, 2), (-4, -2), (4, -2), (0, 0)):
    a = spec(3.0, 0.37, mv); b = spec(3.0, 0.37 + 2 * np.pi, mv)
    print("link charge on the six-fermion terms", mv, ": max |spec(theta) - spec(theta + 2 pi)| =", np.max(np.abs(a - b)))
