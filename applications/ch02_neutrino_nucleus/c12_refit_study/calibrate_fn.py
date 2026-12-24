"""Size of the fixed-node error for compact A = 8 and 12 on 8^3: fn.cpp against the sign-free afmc.cpp on resummed family C models.
Usage: calibrate_fn.py bindir ; appends to calibrate_fn.jsonl"""
import json, subprocess, sys
W = sys.argv[1]
for l in open("fits_smeared.jsonl"):
    f = json.loads(l)
    if f["rule"] != "positive" or f["a"] != 1.4 or f["s"] not in (0.1, 0.3):
        continue
    for A in (8, 12):
        p = dict(t=f["t"], st=f["s"], c2=f["c2"], c3=f["c3"], n=A // 4, L=8, orb=f"{W}/vs_a1.4_s{f['s']}_s3{f['s']}_positive_L8_A{A}.orb")
        run = lambda exe, **k: json.loads(subprocess.run([W + exe] + [f"{a}={b}" for a, b in {**p, **k}.items()], capture_output=True, text=True).stdout)    # noqa: E731
        q = run("/afmc", dt=0.002, walkers=400, beta=1.2, eqbeta=0.5, meas=10, out=f"{W}/cal_s{f['s']}_A{A}.tr")
        r = run("/fn", res=1, walkers=1500, beta=0.6, eqbeta=0.3)
        o = dict(s=f["s"], A=A, E_VAP=q["E_trial"], E_AFMC=q["E_mix"], err_AFMC=q["err"], E_growth=q["E_growth"], E_FN=r["E_FN"], err_FN=r["err"], c2=f["c2"], c3=f["c3"])
        open("calibrate_fn.jsonl", "a").write(json.dumps(o) + "\n"); print(o, flush=True)
