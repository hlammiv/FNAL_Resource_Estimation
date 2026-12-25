"""Fixed-node energy with the leading determinants of a basis file, all cubic images, coefficients of root ROOT (environment, default 0).
For ROOT = 1 the nodes are those of the excited trial state. The energy is then an estimate and not a bound.
Usage: fnrun.py fnbinary basis.npz K walkers beta eqbeta seed tag [Ns]    appends to fn_target.jsonl, trace in traces/tag.tr"""
import json, os, subprocess, sys
import numpy as np
from mix import Mix
fn, f, K, w, beta, eq, seed, tag = sys.argv[1], sys.argv[2], int(sys.argv[3]), *sys.argv[4:9]; Ns = sys.argv[9] if len(sys.argv) > 9 else "64"
z = np.load(f); h = json.loads(str(z["h"])); D, H, S = z["D"], z["H"], z["S"]; n = D.shape[1]; L = round(D.shape[2] ** (1 / 3)); M = Mix(".", n, L, h)
R = int(os.environ.get("ROOT", 0)); e, u = M.solve(H, S); full = float(e[R]); left = list(range(len(D))); sel = []
while len(sel) < min(K, len(D)):                                             # greedy choice of the K determinants with the lowest energy
    b = min(left, key=lambda i: M.solve(H[np.ix_(sel + [i], sel + [i])], S[np.ix_(sel + [i], sel + [i])])[0][min(R, len(sel))]); sel.append(b); left.remove(b)
e, u = M.solve(H[np.ix_(sel, sel)], S[np.ix_(sel, sel)]); orb, co = [], []
for a, i in zip(u[:, R], sel):
    y, _ = M.images(D[i]); keep = []
    k = {}
    for g in y:
        rho = np.round((g ** 2).sum(0), 6).tobytes(); k.setdefault(rho, []).append(g)      # images with equal density are the same up to a rotation of the orbitals (det^4)
    for q in k.values():
        orb.append(q[0]); co.append(a * len(q))
os.makedirs("traces", exist_ok=True); o = f"traces/{tag}"; np.array(orb).tofile(o + ".orb"); (np.array(co) / max(map(abs, co))).tofile(o + ".coef")
a = [fn, f"L={L}", f"n={n}", f"K={len(orb)}", f"orb={o}.orb", f"coef={o}.coef", f"st={h['s']}", *(f"{k}={h[k]}" for k in ("t", "s3", "c2", "c3")), f"Ns={Ns}", "therm=600", "vmc=10", f"walkers={w}", f"beta={beta}", f"eqbeta={eq}", f"seed={seed}", f"out={o}.tr"]
r = json.loads(subprocess.run(a, capture_output=True, text=True).stdout)
r.update(tag=tag, basis=os.path.basename(f), dets=len(sel), images=len(orb), root=R, E_var=float(e[R]), E_var_full=full, m_full=len(D), h=h, seed=int(seed)); print(json.dumps(r), flush=True); open("fn_target.jsonl", "a").write(json.dumps(r) + "\n")
