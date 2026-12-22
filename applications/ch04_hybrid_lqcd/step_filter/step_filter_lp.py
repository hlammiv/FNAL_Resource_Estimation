#!/usr/bin/env python3
"""Smallest uniform error of an even step-filter polynomial, for the Banks-Casher row of the Ch. 4 2033 target.

Card R4-ch04-N04, 2026-12-21. The model carries the filter degrees 430 (Lambda = 0.15) and 640 (Lambda = 0.10)
from a study file that is no longer on disk. The model does not record the transition width or the tolerance
that study used, so the degrees cannot be re-derived as they stand. This script is the linear program for the
filter. It stores the error the two carried degrees reach as a function of the transition width, and the
smallest degree for any stated width and tolerance.

Problem. x = sigma / alpha_M is a singular value of M over the subnormalization alpha_M = 4 + am the row uses.
The cut is x_L = Lambda / alpha_M. Over even polynomials p of degree d in the Chebyshev basis T_0, T_2, ..., T_d,

    minimize   e
    subject to | p(x) - 1 | <= e   on the pass band  [0, x_L (1 - w)]
               | p(x) |     <= e   on the stop band  [x_L (1 + w), 1]
               | p(x) |     <= 1   on [0, 1]          (even, so this covers [-1, 1])

w is the half-width of the transition band relative to the cut. The success probability of the block encoding
of p(M / alpha_M) is then the fraction of singular values below Lambda, up to modes inside the transition band
and a stop-band leak of at most e^2 per mode.

Same solver and grids as estimates/apply_log/ch04_r11_lp_odd.py (the odd 1/x polynomial of the same row).

    python step_filter_lp.py                 # the stored table, about 10 minutes
    python step_filter_lp.py --degree 0.15 0.25 3.369e-3     # smallest degree for Lambda, w, tolerance
"""
from __future__ import annotations

import argparse
import json
import math
import time
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

HERE = Path(__file__).resolve().parent
AM = 0.04
ALPHA_M = 4.0 + AM
MODEL = {0.15: 430, 0.10: 640}          # bc_lambda_hi / bc_d_lambda_hi and bc_lambda_lo / bc_d_lambda_lo
WIDTHS = (0.10, 0.15, 0.20, 0.25, 0.30, 0.40, 0.50)
QUICK = (0.6, 0.25, 60)                 # Lambda, w, d of the quick check stored with the table


def cheb_even(x, d):
    theta = np.arccos(np.clip(x, -1.0, 1.0))
    return np.cos(np.outer(theta, np.arange(0, d + 1, 2)))


def grids(x_cut, w, d):
    lo, hi = x_cut * (1.0 - w), x_cut * (1.0 + w)
    n = max(3000, 8 * d)
    k = np.arange(n)
    x_pass = 0.5 * lo * (1.0 - np.cos(np.pi * k / (n - 1)))                        # [0, lo], dense at both ends
    x_stop = hi + (1.0 - hi) * 0.5 * (1.0 - np.cos(np.pi * k / (n - 1)))           # [hi, 1]
    x_near = np.linspace(hi, min(1.0, 6.0 * x_cut), n)                             # dense just above the cut
    x_stop = np.unique(np.concatenate([x_stop, x_near]))
    x_gap = np.linspace(lo, hi, n // 4)                                            # |p| <= 1 inside the gap
    return x_pass, x_stop, x_gap


def min_err(lam, w, d, alpha=ALPHA_M):
    """Smallest uniform error at even degree d for the cut lam and relative half-width w."""
    x_cut = lam / alpha
    x_pass, x_stop, x_gap = grids(x_cut, w, d)
    a_pass, a_stop, a_gap = cheb_even(x_pass, d), cheb_even(x_stop, d), cheb_even(x_gap, d)
    n = a_pass.shape[1]
    cost = np.zeros(n + 1)
    cost[-1] = 1.0
    one_p, one_s = np.ones((len(x_pass), 1)), np.ones((len(x_stop), 1))
    zero_g = np.zeros((len(x_gap), 1))
    a_ub = np.block([[a_pass, -one_p], [-a_pass, -one_p], [a_stop, -one_s], [-a_stop, -one_s],
                     [a_gap, zero_g], [-a_gap, zero_g]])
    b_ub = np.concatenate([np.ones(len(x_pass)), -np.ones(len(x_pass)), np.zeros(len(x_stop)),
                           np.zeros(len(x_stop)), np.ones(len(x_gap)), np.ones(len(x_gap))])
    res = linprog(cost, A_ub=a_ub, b_ub=b_ub, bounds=[(None, None)] * n + [(0, None)], method="highs")
    if res.status != 0:
        return float("inf")
    return float(res.x[-1])


def min_degree(lam, w, tol, d_lo=20, d_hi=2000):
    """Smallest even degree whose error is within tol (bisection, the error falls with the degree)."""
    while d_hi - d_lo > 2:
        mid = 2 * ((d_lo + d_hi) // 4)
        if min_err(lam, w, mid) <= tol:
            d_hi = mid
        else:
            d_lo = mid
    return d_hi


def table():
    out = {"card": "R4-ch04-N04, 2026-12-21", "command": "python step_filter_lp.py",
           "alpha_M": ALPHA_M, "model_degrees": {f"{k:g}": v for k, v in MODEL.items()},
           "note": "w is the half-width of the transition band relative to the cut. The study that produced "
                   "430 and 640 did not leave its w or its tolerance on record.",
           "error_at_model_degree": []}
    lam, w, d = QUICK
    out["quick_check"] = {"Lambda": lam, "w": w, "d": d, "uniform_error": min_err(lam, w, d),
                          "note": "a one-second instance the test suite recomputes"}
    t0 = time.time()
    for lam, d in MODEL.items():
        for w in WIDTHS:
            e = min_err(lam, w, d)
            out["error_at_model_degree"].append({"Lambda": lam, "d": d, "w": w, "uniform_error": e,
                                                 "ln_1_over_error": -math.log(e) if e > 0 else None})
            print(f"Lambda = {lam:g}  d = {d}  w = {w:.2f}  error = {e:.4e}  ({time.time() - t0:.0f} s)", flush=True)
    (HERE / "step_filter_lp.json").write_text(json.dumps(out, indent=1) + "\n")
    print("wrote step_filter_lp.json")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--degree", nargs=3, type=float, metavar=("LAMBDA", "W", "TOL"))
    ap.add_argument("--error", nargs=3, type=float, metavar=("LAMBDA", "W", "D"))
    a = ap.parse_args()
    if a.degree:
        print(min_degree(a.degree[0], a.degree[1], a.degree[2]))
    elif a.error:
        print(min_err(a.error[0], a.error[1], int(a.error[2])))
    else:
        table()
