"""Exact tests of fn.cpp: A = 8, 12 on 2^3 (exact), A = 4 on 4^3. The fixed-node energy must lie at or above the exact one.
Usage: test_fn.py bindir"""
import json, subprocess, sys
import numpy as np
from ed2 import ed2
from hf import solve
from vap import optimize
W = sys.argv[1]
H = {"family C, triples only": dict(t=10.5794, st=0.1, c2=-30.0, c3=30.0, c4=0.0), "family C, resummed": dict(t=10.5794, st=0.2, c2=-40.0, c3=35.0, res=1),
     "nn": dict(t=5.343, C0=-40.0, C1=-2.0, D=20.0, Q=-15.0)}
for name, p in H.items():
    for n, L in ((1, 2), (2, 2), (3, 2), (1, 4)):
        if L == 2:
            ex = ed2(n, **p)
        elif "c2" in p:
            c4 = p["c3"] ** 2 / p["c2"] if p.get("res") else 0.0
            ex = json.loads(subprocess.run(list(map(str, [W + "/ed4t", L, p["t"], p["c2"], p["st"], p["c3"], c4, 300, p["st"]])), capture_output=True, text=True).stdout)["E0"]
        else:
            ex = json.loads(subprocess.run(list(map(str, [W + "/ed4s", L, p["t"], p["C0"], 0, p["C1"], p["D"], p["Q"], 300])), capture_output=True, text=True).stdout)["E0"]
        st = solve(n, L, p["t"], C0=p.get("C0", 0) + p.get("c2", 0), starts=3, nit=100)[1]
        E, x, _ = optimize(W, n, 1, L, start=st, **p)
        np.ascontiguousarray(np.linalg.qr(x.reshape(n, -1).T)[0].T).tofile(W + "/tf.orb")
        a = [f"{k}={v}" for k, v in {**p, **dict(n=n, L=L, orb=W + "/tf.orb", walkers=2000, beta=0.6, eqbeta=0.3)}.items()]
        r = json.loads(subprocess.run([W + "/fn"] + a, capture_output=True, text=True).stdout)
        print(name, f"{L}^3 A {4*n} exact {ex:.4f} VAP {E:.4f} VMC {r['E_vmc']:.4f}({r['err_vmc']:.4f}) fixed node {r['E_FN']:.4f}({r['err']:.4f})", flush=True)
