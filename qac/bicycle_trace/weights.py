"""Support of the Pauli rotations by register, and how it grows along the circuit.
usage, from the work folder: weights.py <slug>   (reads out/<slug>.pbc.jsonl and its .meta.json)"""
import json, sys, numpy as np, re
slug = sys.argv[1]
meta = json.load(open(f"out/{slug}.pbc.jsonl.meta.json"))
names = meta["qubit_names"]; regs = [re.sub(r"\[\d+\]", "", x) for x in names]
order = list(dict.fromkeys(regs)); ridx = np.array([order.index(r) for r in regs])
W = []; XZ = []
with open(f"out/{slug}.pbc.jsonl") as f:
    for line in f:
        (kind, body), = json.loads(line).items()
        b = np.frombuffer("".join(body["basis"]).encode(), dtype=np.uint8)
        nz = b != ord("I")
        W.append(np.bincount(ridx[nz], minlength=len(order)))
        XZ.append(((b == ord("X")).sum(), (b == ord("Y")).sum(), (b == ord("Z")).sum()))
W = np.array(W); XZ = np.array(XZ); tot = W.sum(1)
print(slug, "registers", {r: int((ridx == i).sum()) for i, r in enumerate(order)})
print(" mean support per rotation by register", {r: round(float(W[:, i].mean()), 2) for i, r in enumerate(order)})
print(" mean X,Y,Z letters per rotation", XZ.mean(0).round(2).tolist())
print(" weight: mean %.2f, share with weight<=3 %.3f, >=10 %.3f, >=20 %.3f" % (tot.mean(), (tot <= 3).mean(), (tot >= 10).mean(), (tot >= 20).mean()))
q = np.array_split(np.arange(len(tot)), 10)
print(" mean weight by tenth of the list", [round(float(tot[i].mean()), 1) for i in q])
for i, r in enumerate(order):
    print("  ", r, "by tenth", [round(float(W[j, i].mean()), 1) for j in q])
