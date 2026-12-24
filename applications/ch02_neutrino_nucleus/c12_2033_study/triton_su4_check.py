"""Exact A=2,3 numbers in the chapter model: full spin-dependent contact against its SU(4) average.

Uses the repository's Triton class (2033_model_study/triton.py). Writes triton_su4_check.json.
"""
import json, os, sys
sys.dont_write_bytecode = True
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "2033_model_study"))
from triton import Triton                                          # noqa: E402
CT, CS, D = -93.62603676576626, -82.19588249227264, 126.95408872270792
CB = (CT + CS) / 2
out = {}
for L in (4, 6, 8):
    row = {}
    for name, (a, b) in dict(full=(CT, CS), su4=(CB, CB)).items():
        m = Triton(L, a, b, D)
        e, psi, res = m.ground()
        row[name] = dict(E0=e, residual=res)
        if name == "su4":
            psi_su4 = psi
        else:
            psi_full = psi
    row["overlap2_full_su4"] = float(abs(np.vdot(psi_full, psi_su4)) ** 2)
    row["spin_shift"] = row["full"]["E0"] - row["su4"]["E0"]
    # two-body ground energies in the box (relative coordinate)
    N = L ** 3
    k = 2 * np.pi * np.arange(L) / L
    e1 = 1 - np.cos(k)
    ek = 4 * 10.5794 * (e1[:, None, None] + e1[None, :, None] + e1[None, None, :]).ravel()
    from scipy.optimize import brentq
    f = lambda E, c: 1 / c - np.mean(1 / (E - ek))                 # noqa: E731
    row["two_body"] = {n: float(brentq(lambda E: f(E, c), -60, -1e-6)) for n, c in dict(triplet=CT, singlet=CS, su4=CB).items()}
    out[f"L{L}"] = row
    print(L, json.dumps(row), flush=True)
    json.dump(out, open(os.path.join(HERE, "triton_su4_check.json"), "w"), indent=1)
