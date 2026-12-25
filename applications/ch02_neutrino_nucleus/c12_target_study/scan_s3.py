"""Variational energies of a fixed basis at every fitted (s3, c2, c3). Usage: scan_s3.py fits.jsonl basis.npz ...   appends scan_s3.jsonl"""
import json, sys
import numpy as np
from mix import Mix
for f in sys.argv[2:]:
    D = np.load(f)["D"]
    for r in map(json.loads, open(sys.argv[1])):
        h = {k: r[k] for k in ("t", "s", "s3", "c2", "c3")}; M = Mix(".", D.shape[1], 8, h); M.reload(D); e = M.solve()[0]
        o = dict(A=4 * D.shape[1], dets=len(D), basis=f, **h, E=[float(v) for v in e[:3]]); print(json.dumps(o), flush=True); open("scan_s3.jsonl", "a").write(json.dumps(o) + "\n")
