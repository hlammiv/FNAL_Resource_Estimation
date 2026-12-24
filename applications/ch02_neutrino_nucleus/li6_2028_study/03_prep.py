"""Layered preparation exp(-i b K) exp(-i a V) ... on the free start state, angles from an energy minimization with the
exact gradient (L-BFGS-B), as in neutrino_feasibility/unitary_prep.py.
usage: 03_prep.py NUCLEUS MODE layers...    NUCLEUS he4|li6
MODE 2: one V angle and one K angle per layer (the ansatz of the present benchmark).
MODE 3: separate pair and triple angles (same gates, same count).
Angles are in units 1/(100 MeV).  Results are appended to prep_<nucleus>_mode<m>.json after every layer number."""
import json, os, sys, time
from engine import *
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__))
nuc, mode, layers = sys.argv[1], int(sys.argv[2]), [int(x) for x in sys.argv[3:]]
MAXIT = int(os.environ.get("MAXIT", 400))
occ = dict(he4=HE4, li6=LI6)[nuc]
P = Sector(occ)
e, v, res = P.lanczos(2)
E0, psi = e[0], v[:, 0]
gens = [P.V / 100] if mode == 2 else [C0 * P.f2 / 100, D0 * P.f3 / 100]
psi0 = start_state(P)
nv = len(gens)
def apply(s, th):
    s = np.exp(-1j * sum(a * g for a, g in zip(th[:nv], gens))) * s
    return P.expK(s, th[nv] / 100)
def state(theta):
    s = psi0
    for th in theta.reshape(-1, nv + 1):
        s = apply(s, th)
    return s
def objective(theta):
    th = theta.reshape(-1, nv + 1)
    mid, s = [], psi0
    for t in th:
        m = np.exp(-1j * sum(a * g for a, g in zip(t[:nv], gens))) * s
        s = P.expK(m, t[nv] / 100)
        mid.append(m)
    b = P.H(s) / 100
    E = np.vdot(s, b).real
    g = np.empty_like(th)
    b = P.expK(b, -th[-1, nv] / 100)
    for i in reversed(range(len(th))):
        m = mid[i]
        g[i, nv] = 2 * np.vdot(b, -1j * P.Kx(m)).real / 100
        for k in range(nv):
            g[i, k] = 2 * np.vdot(b, -1j * gens[k] * m).real
        b = np.exp(1j * sum(a * x for a, x in zip(th[i, :nv], gens))) * b
        if i:
            b = P.expK(b, -th[i - 1, nv] / 100)
    return E, g.ravel()
def fid(theta):
    s = state(theta)
    return float(abs(np.vdot(psi, s)) ** 2), float(np.vdot(s, P.H(s)).real), float(np.linalg.norm(s))
fn = f"{HERE}/prep_{nuc}_mode{mode}.json"
out = json.load(open(fn)) if os.path.exists(fn) else dict(nucleus=nuc, mode=mode, E0_MeV=float(E0), residual=res, dim=P.n, runs=[])
out["start_overlap2"] = float(abs(np.vdot(psi, psi0)) ** 2)
# gradient check against finite differences
th = np.random.default_rng(1).uniform(.1, 1.2, 2 * (nv + 1)); val, g = objective(th)
fd = [(objective(th + 1e-6 * d)[0] - objective(th - 1e-6 * d)[0]) / 2e-6 for d in np.eye(len(th))]
out["gradient_check_max_error"] = float(np.abs(fd - g).max())
saved = json.load(open(HERE + "/../neutrino_feasibility/unitary_prep_results.json"))
if nuc == "he4" and mode == 2:
    f = fid(np.array(saved[-1]["theta"]))
    out["check_saved_8_layer_angles"] = dict(overlap2=f[0], E_MeV=f[1], saved_overlap2=saved[-1]["fidelity"], saved_E=saved[-1]["energy_MeV"])
    print(out["check_saved_8_layer_angles"], flush=True)
print("E0", E0, "start", out["start_overlap2"], "grad check", out["gradient_check_max_error"], flush=True)
def interp(prev, n):
    p = prev.reshape(-1, nv + 1); m = len(p)
    x = (np.arange(n) + .5) / n; xp = (np.arange(m) + .5) / m
    return np.array([np.interp(x, xp, p[:, k]) for k in range(nv + 1)]).T
best_by = {r["layers"]: r for r in out["runs"]}
for n in layers:
    seeds = {}
    if n in best_by: seeds["restart"] = np.array(best_by[n]["theta"])
    smaller = [m for m in best_by if m < n]
    if smaller:
        prev = np.array(best_by[max(smaller)]["theta"])
        seeds["interpolated"] = interp(prev, n).ravel()
        seeds["padded"] = np.r_[prev, [.02] * ((nv + 1) * (n - max(smaller)))]
    if mode == 3 and n not in best_by:
        f2 = f"{HERE}/prep_{nuc}_mode2.json"
        if os.path.exists(f2):
            for r in json.load(open(f2))["runs"]:
                if r["layers"] == n: seeds["mode2"] = np.array(r["theta"]).reshape(-1, 2)[:, [0, 0, 1]].ravel()
    if not seeds or n <= 6:
        for tot in (2., 5.):
            s = np.empty((n, nv + 1)); s[:, :nv] = (tot / n * (np.arange(n) + .5) / n)[:, None]; s[:, nv] = tot / n
            seeds[f"ramp{tot:g}"] = s.ravel()
        s = np.empty((n, nv + 1)); s[:, :nv] = np.linspace(.3, 1.1, n)[:, None]; s[:, nv] = np.linspace(1.75, .6, n)
        seeds["he4like"] = s.ravel()
    only = os.environ.get("SEEDS")                    # e.g. SEEDS=interpolated for the long runs
    if only: seeds = {k: v for k, v in seeds.items() if k in only.split(",")} or seeds
    for nm, sd in seeds.items():
        t0 = time.time()
        o = minimize(objective, sd, jac=True, method="L-BFGS-B", bounds=[(-8, 8)] * len(sd), options=dict(maxiter=MAXIT, ftol=1e-11, gtol=1e-6, maxls=30))
        f = fid(o.x)
        r = dict(layers=n, seed=nm, overlap2=f[0], E_MeV=f[1], norm=f[2], iterations=int(o.nit), evaluations=int(o.nfev), converged=bool(o.success), message=str(o.message),
                 gradient_norm=float(np.linalg.norm(o.jac)), seconds=time.time() - t0, theta=o.x.tolist())
        print(n, nm, "E", round(f[1], 5), "F", round(f[0], 6), "it", o.nit, "nfev", o.nfev, round(r["seconds"]), "s", o.success, flush=True)
        out.setdefault("all_seeds", []).append({k: r[k] for k in ("layers", "seed", "overlap2", "E_MeV", "iterations", "converged", "seconds")})
        if n not in best_by or r["E_MeV"] < best_by[n]["E_MeV"]:
            best_by[n] = r
        out["runs"] = [best_by[k] for k in sorted(best_by)]
        json.dump(out, open(fn, "w"), indent=1)
