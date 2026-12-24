"""Charge correlator C(tau) = <0|J^dag exp(-i(H-E0)tau) J|0>, J = (1/Z) sum_protons exp(iqx), q = 2 pi/(3a) along x.
usage: 04_correlator.py NUCLEUS MODE layers...    (layers 0: exact state only)
Exact spectrum of J|0> by Lanczos (full reorthogonalization), exact and prepared correlators by Chebyshev evolution,
product formula K/2 (V K)^(n-1) V K/2 with exact K, as in the present circuit.  Writes correlator_<nucleus>.json."""
import json, os, sys, time
from engine import *
from scipy.linalg import eigh_tridiagonal
HERE = os.path.dirname(os.path.abspath(__file__))
nuc, mode, layers = sys.argv[1], int(sys.argv[2]), [int(x) for x in sys.argv[3:]]
occ = dict(he4=HE4, li6=LI6)[nuc]
fn = f"{HERE}/correlator_{nuc}.json"
out = json.load(open(fn)) if os.path.exists(fn) else {}
def save(): json.dump(out, open(fn, "w"), indent=1)
P, S = Sector(occ), Sector(occ, (1, 0, 0))
e, v, res = P.lanczos(1)
E0, psi = float(e[0]), v[:, 0].astype(complex)
c2 = lambda z: [float(z.real), float(z.imag)]
TAUS = [0.005, .01, .02, .03, .04, .05, .06, .08, .10]
def series(vec):
    """exact evolution at all TAUS"""
    r, s, t = {0.0: complex(np.vdot(vec, vec))}, vec, 0.0
    for tau in TAUS:
        s = S.expH(s, tau - t); t = tau
        r[tau] = complex(np.vdot(vec, s) * np.exp(1j * E0 * tau))
    return r
def split(vec, tau, n):
    dt = tau / n
    s = S.expK(vec, dt / 2)
    for j in range(n):
        s = np.exp(-1j * dt * S.V) * s
        s = S.expK(s, dt if j < n - 1 else dt / 2)
    return complex(np.vdot(vec, s) * np.exp(1j * E0 * tau))
g = current(P, S, psi)
n0 = float(np.vdot(g, g).real)
free = current(P, S, start_state(P)) 
if "exact" not in out:
    # check of the map: norm of J psi from the P sector
    pos, spec = P.positions(P.reps)
    # spectral function
    V, al, be = [g / np.sqrt(n0)], [], []
    for k in range(120):
        w = S.H(V[-1]); al.append(float(np.vdot(V[-1], w).real))
        for _ in range(2):
            for u in V: w = w - np.vdot(u, w) * u
        b = float(np.linalg.norm(w)); be.append(b)
        if b < 1e-9 or len(V) * S.n * 16 > 1.6e9: break
        V.append(w / b)
    del w
    ev, U = eigh_tridiagonal(al, be[:len(al) - 1])
    wt = n0 * U[0] ** 2
    low = [dict(E_MeV=float(a), excitation_MeV=float(a - E0), weight=float(b), ritz_residual=float(be[len(al) - 1] * abs(U[-1, i])))
           for i, (a, b) in enumerate(zip(ev, wt)) if b > 1e-4][:25]
    del V
    ser = series(g)
    f0 = float(np.vdot(free, free).real)
    el = low[0]
    ex = dict(E0_MeV=E0, residual=res, dim_response_sector=S.n, static_strength=n0, static_strength_start_state=f0, spectrum_low=low,
              elastic=dict(excitation_MeV=el["excitation_MeV"], weight=el["weight"], fraction_of_static=el["weight"] / n0),
              energy_weighted_mean_MeV=float((wt * (ev - E0)).sum() / n0), rms_width_MeV=float(np.sqrt((wt * (ev - E0) ** 2).sum() / n0 - ((wt * (ev - E0)).sum() / n0) ** 2)),
              C={str(t): c2(z) for t, z in ser.items()}, lanczos_steps=len(al),
              C_minus_elastic={str(t): c2(z - el["weight"] * np.exp(-1j * el["excitation_MeV"] * t)) for t, z in ser.items()},
              max_difference_krylov_chebyshev=float(max(abs(z - (wt * np.exp(-1j * (ev - E0) * t)).sum()) for t, z in ser.items())))
    out["exact"] = ex; save()
    print({k: ex[k] for k in ex if k not in ("spectrum_low", "C", "C_minus_elastic")}, flush=True)
    for q in low[:8]: print(q)
exact = {float(t): complex(*z) for t, z in out["exact"]["C"].items()}
els = {float(t): complex(*z) for t, z in out["exact"]["C_minus_elastic"].items()}
for t in exact: print(f"tau {t:5.3f} C {exact[t]:.5f} |C| {abs(exact[t]):.4f} |C-el| {abs(els[t]):.4f}", flush=True)
prep = {r["layers"]: r for r in json.load(open(f"{HERE}/prep_{nuc}_mode{mode}.json"))["runs"]}
for n in layers:
    if n == 0: continue
    th = np.array(prep[n]["theta"]).reshape(n, -1)
    s = start_state(P)
    for t in th:
        ph = t[0] * P.V if mode == 2 else t[0] * C0 * P.f2 + t[1] * D0 * P.f3
        s = P.expK(np.exp(-1j * ph / 100) * s, t[-1] / 100)
    F = float(abs(np.vdot(psi, s)) ** 2)
    gp = current(P, S, s)
    pe = series(gp)
    rows = []
    GRID = {.01: (1, 2, 3, 4), .02: (2, 3, 4, 5, 6, 8), .03: (3, 4, 5, 6, 7, 8, 9, 10, 12), .04: (6, 8, 10, 12), .05: (8, 10, 12, 16), .06: (10, 12, 16, 20), .08: (16, 24), .10: (20, 32)}
    if n != layers[-1]: GRID = {t: GRID[t] for t in (.01, .02, .03)}
    for tau, ns in GRID.items():
        for m in ns:
            z = split(gp, tau, m)
            rows.append(dict(tau=tau, steps=m, dt=tau / m, C=c2(z), bias=abs(z - exact[tau]), prep_bias=abs(pe[tau] - exact[tau]), product_formula=abs(z - pe[tau]),
                             bias_over_absC=abs(z - exact[tau]) / abs(exact[tau])))
            print(n, f"tau {tau} steps {m} bias {rows[-1]['bias']:.5f} prep {rows[-1]['prep_bias']:.5f} PF {rows[-1]['product_formula']:.5f}", flush=True)
    out[f"prep_mode{mode}_{n}"] = dict(layers=n, overlap2=F, E_MeV=prep[n]["E_MeV"], static_strength=float(pe[0.0].real), rows=rows)
    save()
