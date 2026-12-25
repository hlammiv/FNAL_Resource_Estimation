#!/usr/bin/env python3
"""Size of the 12C charge correlator |C(tau)| at the measured real times, from the imaginary-time data of the momentum study.

No new Monte Carlo. Input: G(beta) = sum_n S_n exp(-beta w_n) of 12C on 8^3 at q = (3,0,0) 2 pi/(8a) = 332 MeV, twelve values of beta
with errors (forward walking, 40 intervals; the mixed estimate as a variant), from c12_momentum_study/momentum_result.json.

Two answers for |C(tau)| = |sum_n S_n exp(-i w_n tau)|:
  band    the smallest and the largest |C(tau)| over ALL spectra S_n >= 0 on a grid of w that reproduce G(beta) within K sigma at every beta.
          A linear program for each direction in the complex plane: max |C| = max_phi max_S Re(e^{i phi} C), min |C| = max_phi min_S Re(e^{i phi} C).
          No model of the spectrum. Positivity and the data only.
  models  smooth spectra fitted to G(beta): a gamma distribution, a gamma distribution above a threshold, one with an elastic line, two of them.

Check: the same two answers from the exact G(beta) of few-body cases with the same Hamiltonian (Lanczos spectrum of J|0>), given the relative
errors of the 12C data, against their exact |C(tau)|.

Usage: signal_bounds.py [c12] [check]      writes signal_result.json next to this file (about 5 minutes on one core, under 1 GB)
"""
import json
import os
import sys
import numpy as np
from scipy.optimize import least_squares, linprog
HERE = os.path.dirname(os.path.abspath(__file__))
CH02 = os.path.join(HERE, "..")
TAUS = (0.02, 0.04, 0.05, 0.052, 0.06, 0.08, 0.10, 0.12, 0.16, 0.20)     # 0.052 is 13 steps of 0.004, the count of the first time
K_SIGMA, NPHI = 2.0, 24


def band(beta, G, sig, taus=TAUS, k=K_SIGMA, wmin=0.0, wmax=1500.0, dw=0.25):
    """{tau: (min |C|, max |C|)} over nonnegative spectra on [wmin, wmax] with |sum S exp(-beta w) - G| <= k sig. None if no spectrum fits."""
    w = np.arange(wmin, wmax + dw / 2, dw); A = np.exp(-np.outer(beta, w))
    A_ub = np.vstack([A, -A]); b_ub = np.concatenate([G + k * sig, -(G - k * sig)])
    if linprog(np.zeros(len(w)), A_ub=A_ub, b_ub=b_ub, bounds=(0, None), method="highs").status != 0:
        return None
    out = {}
    for t in taus:
        lo, hi = 0.0, 0.0
        for phi in np.linspace(0, 2 * np.pi, NPHI, endpoint=False):
            c = np.cos(phi - w * t)
            hi = max(hi, -linprog(-c, A_ub=A_ub, b_ub=b_ub, bounds=(0, None), method="highs").fun)
            lo = max(lo, linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=(0, None), method="highs").fun)
        out[t] = (float(lo), float(hi / np.cos(np.pi / NPHI)))          # the finite set of directions can only miss upward by 1/cos
    return out


def gamma_G(b, s, kk, th):
    return s * (1 + b * th) ** (-kk)


MODELS = {
    # name: (G(beta; p), |C(tau; p)|, start, lower, upper)
    "gamma": (lambda b, p: gamma_G(b, *p), lambda t, p: p[0] * (1 + (t * p[2]) ** 2) ** (-p[1] / 2), [1, 2, 10], [0, 0.2, 0.1], [np.inf, 30, 300]),
    "gamma above a threshold": (lambda b, p: np.exp(-b * p[3]) * gamma_G(b, *p[:3]), lambda t, p: p[0] * (1 + (t * p[2]) ** 2) ** (-p[1] / 2),
                                [1, 2, 10, 2], [0, 0.2, 0.1, 0], [np.inf, 30, 300, 30]),
    "gamma and a line": (lambda b, p: gamma_G(b, *p[:3]) + p[3] * np.exp(-b * p[4]),
                         lambda t, p: abs(p[0] * (1 + 1j * t * p[2]) ** (-p[1]) + p[3] * np.exp(-1j * t * p[4])), [1, 2, 10, 0.05, 3], [0, 0.2, 0.1, 0, 0], [np.inf, 30, 300, np.inf, 30]),
    "two gammas": (lambda b, p: gamma_G(b, *p[:3]) + gamma_G(b, *p[3:]),
                   lambda t, p: abs(p[0] * (1 + 1j * t * p[2]) ** (-p[1]) + p[3] * (1 + 1j * t * p[5]) ** (-p[4])), [0.7, 2, 5, 0.3, 2, 30], [0, 0.2, 0.1] * 2, [np.inf, 30, 300] * 2),
}


def models(beta, G, sig, taus=TAUS):
    out = {}
    for name, (g, c, p0, lo, hi) in MODELS.items():
        p0 = np.array(p0, float); p0[0] *= G[0]
        if name in ("gamma and a line", "two gammas"):
            p0[3] *= G[0]
        r = least_squares(lambda p: (g(beta, p) - G) / sig, p0, bounds=(lo, hi), x_scale="jac", max_nfev=4000)
        out[name] = dict(chi2=float(2 * r.cost), dof=len(beta) - len(p0), p=[float(x) for x in r.x], C={t: float(c(t, r.x)) for t in taus})
    return out


def c12_data(which="G_forward_40"):
    d = json.load(open(os.path.join(CH02, "c12_momentum_study", "momentum_result.json")))
    x = next(m for m in d["c12"]["momenta"] if m["vector"] == [3, 0, 0])
    b, G, s = np.array(x[which]).T
    return b, G, s, x


def c12():
    out = {}
    for which in ("G_forward_40", "G_forward_0"):
        b, G, s, x = c12_data(which); r = dict(beta=b.tolist(), G=G.tolist(), sigma=s.tolist(), models=models(b, G, s))
        r["band"] = band(b, G, s)
        if which == "G_forward_40":
            r["band_above_recoil"] = band(b, G, s, wmin=x["free_recoil"]); r["band_300"] = band(b, G, s, wmax=300.0); r["band_1sigma"] = band(b, G, s, k=1.0)
            r["band_3sigma"] = band(b, G, s, k=3.0)
        out[which] = r
        print(which, "S =", G[0])
        for name, m in r["models"].items():
            print(f"  {name:26s} chi2 {m['chi2']:6.2f}/{m['dof']}  " + " ".join(f"{m['C'][t]:.3f}" for t in TAUS), " p", np.round(m["p"], 3))
        for key in [k for k in r if k.startswith("band")]:
            print(f"  {key:26s}", "no spectrum fits" if r[key] is None else " ".join(f"{r[key][t][0]:.3f}-{r[key][t][1]:.3f}" for t in TAUS))
    return out


def exact_case(A, L, n):
    """Spectrum of J|0> for one exact case: excitation energies and weights."""
    sys.path.insert(0, os.path.join(CH02, "c12_momentum_study")); sys.path.insert(0, os.path.join(CH02, "c12_step_study"))
    import fewbody_q as fq
    import model as md
    m = fq.FewQ(A, L, n); e0, psi, _, _ = m.ground(1); phi = m.J(psi); S0 = float(np.vdot(phi, phi).real)
    _, (e, w) = md.lanczos_spectrum(lambda v: m.K(v, 1) + m.V * v, phi / np.sqrt(S0), 110 if A == 3 else 130)
    return e - e0, S0 * w, fq.q_mev(n, L)


def check(cases=((3, 8, 3), (3, 8, 2), (3, 8, 4), (4, 4, 1), (4, 4, 2))):
    b, G12, s12, _ = c12_data(); rel = s12 / G12[0]; out = []
    for A, L, n in cases:
        w, S, q = exact_case(A, L, n); G = np.array([np.sum(S * np.exp(-x * w)) for x in b]); sig = rel * G[0]
        ex = {t: float(abs(np.sum(S * np.exp(-1j * w * t)))) for t in TAUS}
        bd = band(b, G, sig); mo = models(b, G, sig)
        inside = all(bd[t][0] - 1e-6 <= ex[t] <= bd[t][1] + 1e-6 for t in TAUS)
        out.append(dict(A=A, L=L, n=n, q_MeV=q, S=float(G[0]), exact=ex, band=bd, models=mo, exact_inside_band=inside))
        print(f"{'3H' if A == 3 else '4He'} {L}^3 q = {q:.0f} MeV, S = {G[0]:.3f}, exact inside the band: {inside}")
        print(f"  {'exact':26s}             " + " ".join(f"{ex[t]:.3f}" for t in TAUS))
        print(f"  {'band':26s}", " ".join(f"{bd[t][0]:.3f}-{bd[t][1]:.3f}" for t in TAUS))
        for name, m in mo.items():
            print(f"  {name:26s} chi2 {m['chi2']:8.2f}  " + " ".join(f"{m['C'][t]:.3f}" for t in TAUS))
    return out


if __name__ == "__main__":
    what = sys.argv[1:] or ["c12", "check"]; path = os.path.join(HERE, "signal_result.json")
    res = json.load(open(path)) if os.path.exists(path) else {}
    print("tau:", TAUS)
    if "c12" in what:
        res["c12"] = c12()
    if "check" in what:
        res["check"] = check()
    res["taus"] = TAUS; res["k_sigma"] = K_SIGMA; res["directions"] = NPHI
    json.dump(res, open(path, "w"), indent=1)
