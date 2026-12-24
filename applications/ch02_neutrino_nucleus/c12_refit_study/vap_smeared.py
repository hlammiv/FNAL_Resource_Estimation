"""Variational A = 4, 8, 12 for the family C fits. Usage: vap_smeared.py bindir L starts [spacing]; appends to vap_smeared.jsonl"""
import json, os, sys
import numpy as np
from vap_scan import best
from shape import shape

W, L, m = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
done = {tuple(json.loads(l)["key"]) for l in open("vap_smeared.jsonl")} if os.path.exists("vap_smeared.jsonl") else set()
for l in open("fits_smeared.jsonl"):
    f = json.loads(l); key = (L, f["a"], f["s"], f.get("s3", f["s"]), f["rule"], round(f["c2"], 3))
    if not f["converged"] or key in done or (len(sys.argv) > 4 and f["a"] != float(sys.argv[4])):
        continue
    done.add(key); p = dict(t=f["t"], st=f["s"], c2=f["c2"], c3=f["c3"], c4=f["c4"], s3=f.get("s3", f["s"]), res=int(f["rule"] == "positive")); e = {}
    for n in (1, 2, 3):
        E, x, al = best(W, n, L, p, m=3 if n == 1 else m); r, occ = shape(x, L, f["a"])
        e[str(4 * n)] = dict(E=E, r_fm=r, occ=[round(float(v), 3) for v in occ[:8]], hits=sum(abs(v - E) < 0.05 for v in al))
        np.save(f"{W}/vs_a{f['a']}_s{f['s']}_s3{f.get('s3', f['s'])}_{f['rule']}_L{L}_A{4*n}.npy", x)
    open("vap_smeared.jsonl", "a").write(json.dumps(dict(key=key, model=f, L=L, vap=e)) + "\n")
    print("a %.2f s %.2f s3 %.2f %s c3/|c2| %.2f |" % (f["a"], f["s"], f.get("s3", f["s"]), f["rule"], -f["c3"] / f["c2"]), " | ".join("A=%s %.2f (%+.2f) r %.2f occ %s" % (A, v["E"], v["E"] + 28.3 * int(A) / 4, v["r_fm"], v["occ"][:4]) for A, v in e.items()), flush=True)
