"""Error of the degree-501 inverse polynomial on the success probability P of the Ch. 4 2033 target.

Card R12-ch04-01, 2026-12-29. The model's poly_bias_bound_on_P (23-45%) assumes that the polynomial error has one sign
over the spectrum. The linear-program polynomial alternates, so its average over a spectrum is far smaller. This script
solves the program of estimates/apply_log/ch04_r11_lp_odd.py for kappa = (4 + am) / am = 101 and averages p^2 / f^2 over
  (1) the exact free staggered spectrum on 8^3 x 16, antiperiodic in time, and
  (2) low modes spread evenly in |lambda| below a cutoff.
poly_error_gauge.py runs the interacting spectrum. A single mode can be off by far more than the trace: about 2 eps_rel =
1.4% only near the lowest modes, and between -64% and +93% over the range up to sigma = 2.24, where f is small.

Run: python3 poly_error.py    (about a minute, writes poly_error.json with the coefficients)"""
import json
import math
import sys
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "estimates" / "apply_log"))
from ch04_r11_lp_odd import cheb_odd, grids  # noqa: E402

AM, D, DEGREE = 0.04, 4, 501
ALPHA = D + AM
KAPPA = ALPHA / AM
CUTS = (0.05, 0.1, 0.2, 0.5)


def solve(d=DEGREE, n_in=1600, n_all=2000):
    from scipy.optimize import linprog
    x_in, x_all = grids(KAPPA, n_in, n_all)
    f = 1 / (2 * KAPPA * x_in)
    a, b = cheb_odd(x_in, d), cheb_odd(x_all, d)
    one, zero = np.ones((len(x_in), 1)), np.zeros((len(x_all), 1))
    res = linprog(np.r_[np.zeros(a.shape[1]), 1], A_ub=np.block([[a, -one], [-a, -one], [b, zero], [-b, zero]]),
                  b_ub=np.r_[f, -f, np.ones(2 * len(x_all))], bounds=[(None, None)] * a.shape[1] + [(0, None)],
                  method="highs")
    return res.x[:-1], float(res.x[-1])


def free_lambda2():
    s, t = np.sin(2 * np.pi * np.arange(8) / 8) ** 2, np.sin(2 * np.pi * (np.arange(16) + 0.5) / 16) ** 2
    return (s[:, None, None, None] + s[None, :, None, None] + s[None, None, :, None] + t).ravel()


def error_on_P(coef, lambda2, d=DEGREE):
    x = np.sqrt(AM ** 2 + lambda2) / ALPHA
    f, p = 1 / (2 * KAPPA * x), cheb_odd(x, d) @ coef
    return float(np.mean(p ** 2) / np.mean(f ** 2) - 1), float(np.mean(f ** 2))


def summary(coef, err):
    free, P = error_on_P(coef, free_lambda2())
    return dict(degree=DEGREE, kappa=KAPPA, eps_rel=err / 0.5, P_free=P, error_free=free,
                error_low_modes={f"{c:g}": error_on_P(coef, np.linspace(0, c, 4001) ** 2)[0] for c in CUTS},
                worst_case_free=2 * err / math.sqrt(P))


if __name__ == "__main__":
    coef, err = solve()
    out = dict(card="R12-ch04-01, 2026-12-29", uniform_error=err, **summary(coef, err), coefficients=list(map(float, coef)))
    (HERE / "poly_error.json").write_text(json.dumps(out, indent=1) + "\n")
    print({k: v for k, v in out.items() if k != "coefficients"})
