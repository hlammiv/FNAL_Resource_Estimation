"""Exact tests of afmc.cpp: A = 4, 8, 12 on 2^3 (ed2.py) and A = 4 on 4^3, 6^3 (ed4s). Usage: test_afmc.py bindir"""
import json, subprocess, sys
from ed2 import ed2
from hf import solve
W = sys.argv[1]


import numpy as np
from vap import optimize


def afmc(p, n, L, **k):
    st = solve(n, L, p["t"], Cf=p.get("Cf", 0), s=p.get("s", 0), C0=p.get("C0", 0) + p.get("c2", 0), starts=3, nit=100)[1]
    E, x, _ = optimize(W, n, 1, L, start=st, **p)
    np.ascontiguousarray(np.linalg.qr(x.reshape(n, -1).T)[0].T).tofile(W + "/t.orb")
    a = [f"{x}={y}" for x, y in {**p, **dict(n=n, L=L, orb=W + "/t.orb"), **k}.items()]
    return E, json.loads(subprocess.run([W + "/afmc"] + a, capture_output=True, text=True).stdout)


H = {"family B": dict(t=5.343, Cf=-20.0, s=0.1), "nn": dict(t=5.343, C0=-40.0, C1=-2.0, D=20.0, Q=-15.0), "family C": dict(t=10.5794, st=0.2, c2=-40.0, c3=35.0, res=1)}
for name, p in H.items():
    if len(sys.argv) > 2 and sys.argv[2] != name:
        continue
    for n in (2, 1, 3):
        ex = ed2(n, **p)
        for dt in (0.004, 0.002):
            e, r = afmc(p, n, 2, dt=dt, walkers=400, beta=6 if n == 3 else 2, eqbeta=3 if n == 3 else 0.4, meas=5)
            print(name, "2^3 A", 4 * n, "dt", dt, "exact %.4f VAP %.4f AFMC trial %.4f mixed %.4f(%.4f) growth %.4f(%.4f)" % (ex, e, r["E_trial"], r["E_mix"], r["err"], r["E_growth"], r["err_growth"]), flush=True)
    for L in (4, 6):
        if name == "family C":
            q = p; c = [W + "/ed4t", L, q["t"], q["c2"], q["st"], q["c3"], q["c3"] ** 2 / q["c2"], 300, q["st"]]
        else:
            c = [W + "/ed4s", L, p["t"], p.get("Cf", 0) + p.get("C0", 0), p.get("s", 0), p.get("C1", 0), p.get("D", 0), p.get("Q", 0), 300]
        o = json.loads(subprocess.run(list(map(str, c)), capture_output=True, text=True).stdout)
        for dt in (0.004, 0.002):
            e, r = afmc(p, 1, L, dt=dt, walkers=1000, beta=2, eqbeta=0.4, meas=10)
            print(name, f"{L}^3 A 4 dt", dt, "exact %.4f VAP %.4f AFMC trial %.4f mixed %.4f(%.4f) growth %.4f(%.4f)" % (o["E0"], e, r["E_trial"], r["E_mix"], r["err"], r["E_growth"], r["err_growth"]), flush=True)
