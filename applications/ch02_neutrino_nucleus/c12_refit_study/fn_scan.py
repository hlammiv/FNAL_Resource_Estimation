"""Fixed-node energies for the family C models of fits_smeared.jsonl, with the determinants found by vap_smeared.py.
Usage: fn_scan.py bindir orbdir rule spacing L "s:s3,..." walkers beta eqbeta ; appends to fn_scan.jsonl"""
import json, os, subprocess, sys
B, O, rule, a, L, sel, w, beta, eq = sys.argv[1:10]
want = {tuple(map(float, x.split(":"))) for x in sel.split(",")} if sel != "all" else None
for l in open("fits_smeared.jsonl"):
    f = json.loads(l); s3 = f.get("s3", f["s"])
    if not f["converged"] or f["rule"] != rule or f["a"] != float(a) or (want and (f["s"], s3) not in want):
        continue
    e = {}
    for A in (4, 8, 12):
        o = f"{O}/vs_a{f['a']}_s{f['s']}_s3{s3}_{rule}_L{L}_A{A}.orb"
        if not os.path.exists(o):
            continue
        p = dict(t=f["t"], st=f["s"], s3=s3, c2=f["c2"], c3=f["c3"], c4=0, res=int(rule == "positive"), n=A // 4, L=L, orb=o, walkers=int(w) * (2 if A == 4 else 1), beta=beta, eqbeta=eq, therm=1000, vmc=20)
        r = json.loads(subprocess.run([B + "/fn"] + [f"{k}={v}" for k, v in p.items()], capture_output=True, text=True).stdout); e[str(A)] = r
    if "12" not in e:
        continue
    open("fn_scan.jsonl", "a").write(json.dumps(dict(model=f, L=int(L), fn=e)) + "\n")
    E = {A: e[A]["E_FN"] for A in e}
    print("s %.3f s3 %.3f %s | " % (f["s"], s3, rule), " ".join("E%s %.2f(%.2f)" % (A, r["E_FN"], r["err"]) for A, r in e.items()), "| 12-3x4 %.2f  12-(8+4) %.2f  8-2x4 %.2f | r12 %.2f fm r4 %.2f" % (E["12"] - 3 * E["4"], E["12"] - E["8"] - E["4"], E["8"] - 2 * E["4"], f["a"] * e["12"]["r2_mixed"] ** .5, f["a"] * e["4"]["r2_mixed"] ** .5), flush=True)
