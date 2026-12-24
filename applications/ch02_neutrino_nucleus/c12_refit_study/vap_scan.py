"""Variational upper bounds for A = 4, 8, 12 with one momentum-projected determinant, for the models in fits.jsonl.
Many starts, best kept. Usage: vap_scan.py bindir L [converged-only models are used]; appends to vap_scan.jsonl"""
import json, os, sys
import numpy as np
from vap import optimize


def starts(n, L, rng, m):
    x = np.array(np.unravel_index(np.arange(L ** 3), (L,) * 3)).T
    for i in range(m):
        c = {1: [[0, 0, 0]], 2: [[0, 0, 0], [1, 0, 0]], 3: [[0, 0, 0], [1, 0, 0], [0, 1, 0]]}[n]
        c = np.array(c, float) + (0 if i == 0 else rng.normal(size=(n, 3)) * rng.choice([0.3, 0.8, 1.6]))
        d = (x[None] - c[:, None] + L / 2) % L - L / 2
        v = np.exp(-(d ** 2).sum(2) / (2 * rng.choice([0.6, 1.0, 1.6])))
        yield v / np.linalg.norm(v, axis=1)[:, None]


def best(bindir, n, L, p, m=12, seed=1):
    rng, b, al = np.random.default_rng(seed), None, []
    for v in starts(n, L, rng, m):
        r = optimize(bindir, n, 1, L, start=v, maxiter=400, **p)
        al.append(round(r[0], 3))
        if b is None or r[0] < b[0]:
            b = r
    return b[0], b[1], al


def params(f):
    return dict(t=f["t"], Cf=0.0 if f["s"] == 0 else f["C"], s=f["s"], C0=f.get("C0", 0.0) + (f["C"] if f["s"] == 0 else 0), C1=f["C1"], D=f["D"], Q=f["Q"])


if __name__ == "__main__":
    W, L = sys.argv[1], int(sys.argv[2]); done = {tuple(json.loads(l)['key']) for l in open('vap_scan.jsonl')} if os.path.exists('vap_scan.jsonl') else set()
    for l in open("fits.jsonl"):
        f = json.loads(l); key = (L, f["a"], f["s"], f["C1"], f["Qrule"], f.get("C0", 0))
        if not f["converged"] or key in done:
            continue
        done.add(key); p = params(f); e = {}
        for n in (1, 2, 3):
            E, x, al = best(W, n, L, p, m=2 if n == 1 else 12); e[4 * n] = E; e[f"all{4*n}"] = al
            np.save(f"{W}/vap_a{f['a']}_s{f['s']}_C1{f['C1']/f['t']:.2f}_{f['Qrule']}_C0{f.get('C0',0):.0f}_L{L}_A{4*n}.npy", x)
        r = dict(key=key, model=f, L=L, vap={str(k): v for k, v in e.items()})
        open("vap_scan.jsonl", "a").write(json.dumps(r) + "\n")
        print("a %.2f s %.2f C1/t %.2f Q %s: VAP A=4 %.2f  A=8 %.2f (vs 2x-28.3: %+.2f) A=12 %.2f (vs 3x-28.3: %+.2f)" % (f["a"], f["s"], f["C1"] / f["t"], f["Qrule"], e[4], e[8], e[8] + 56.6, e[12], e[12] + 84.9), flush=True)
