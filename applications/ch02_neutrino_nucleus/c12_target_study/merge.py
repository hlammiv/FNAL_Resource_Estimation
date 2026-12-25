"""Joins two bases with the same H and prints the spectrum. Usage: merge.py big.npz small.npz out.npz"""
import json, sys
import numpy as np
from mix import Mix
z = np.load(sys.argv[1]); h = json.loads(str(z["h"])); n = z["D"].shape[1]; M = Mix(".", n, 8, h); M.load(sys.argv[1]); E = np.load(sys.argv[2])["D"]; H, S = M.H, M.S
print(len(M.D), np.round(M.solve()[0][:5], 3), flush=True)
for x in E:
    if (np.abs(np.linalg.det(np.einsum("kia,ja->kij", M.D, x))) > 0.99999).any():
        continue                                                          # already in the basis
    y, yh = M.images(x); M.D = np.concatenate([M.D, x[None]]); M.Y = np.concatenate([M.Y, y[None]]); M.Yh = np.concatenate([M.Yh, yh[None]])
    hh, ss, _, _ = M.kern(x, M.Y, M.Yh, 0); m = len(M.D); H2, S2 = np.zeros((m, m)), np.zeros((m, m)); H2[:-1, :-1], S2[:-1, :-1] = H, S; H2[-1], H2[:, -1], S2[-1], S2[:, -1] = hh, hh, ss, ss; H, S = H2, S2
M.H, M.S = H, S; M.save(sys.argv[3]); print(len(M.D), np.round(M.solve()[0][:5], 3))
