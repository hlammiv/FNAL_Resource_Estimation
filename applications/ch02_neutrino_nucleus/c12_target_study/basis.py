"""Grow a basis of optimized determinants (P = 0, A1). Usage: basis.py bindir n L '{h}' out.npz K_root0 K_root1 seed seconds start.orb|start.npz ...
The first K_root0 determinants lower root 0, the next K_root1 lower root 1 (roots 0 and 1 are both upper bounds at every size).
Each new determinant is the best of several short trials, then optimized further. Prints one JSON line per determinant."""
import json, sys, time
import numpy as np
from mix import Mix
b, n, L, h, out, k0, k1, seed, tmax = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), json.loads(sys.argv[4]), sys.argv[5], int(sys.argv[6]), int(sys.argv[7]), int(sys.argv[8]), float(sys.argv[9])
M = Mix(b, n, L, h); rng = np.random.default_rng(seed); t0 = time.time(); st = []
for f in sys.argv[10:]:
    if f.endswith(".npz"):
        M.reload(np.load(f)["D"])
    else:
        st += list(np.fromfile(f).reshape(-1, n, L ** 3))
import mix as mx   # noqa: E402


def short(x0, root, it):
    m = len(M.D)
    if m:
        M.Yb = np.concatenate([M.Y, np.zeros((1, 48, n, L ** 3))]); M.Yhb = np.concatenate([M.Yh, np.zeros((1, 48, n, 2, L ** 3))])
    r = mx.minimize(lambda v: M.objective(v, root)[:2], M.norm(x0).ravel(), jac=True, method="L-BFGS-B", options=dict(maxiter=it, maxcor=15)); return r.fun, r.x.reshape(n, -1)


while len(M.D) < k0 + k1 and time.time() - t0 < tmax:
    m = len(M.D); root = 0 if m < k0 else 1; nt = 5 if m < 3 else 3; c = []
    for j in range(nt):
        x0 = st.pop(0) if st else M.start(rng, "distort" if m and (j or m % 2) else "cluster")
        c.append(short(x0, root, 8))
    c.sort(key=lambda q: q[0]); E = M.add(c[0][1], root, 40); e, u = M.solve()
    print(json.dumps(dict(m=m + 1, root=root, E=[round(float(v), 3) for v in e[:4]], trials=[round(float(q[0]), 2) for q in c], sec=round(time.time() - t0))), flush=True); M.save(out)
