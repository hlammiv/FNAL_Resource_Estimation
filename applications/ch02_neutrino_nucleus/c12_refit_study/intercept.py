"""Overlap^2 of the start determinant with the projected state: ln Z(beta) = ln c0^2 - E0 beta at large beta. Usage: intercept.py file bmin ..."""
import sys
import numpy as np
f = sys.argv[1]; d = np.loadtxt(f)
for b in map(float, sys.argv[2:]):
    k = d[:, 0] > b; x, y = d[k, 0], d[k, 2]
    p, cov = np.polyfit(x, y, 1, cov=True)
    # jackknife over 6 blocks of increments for a realistic error
    inc = np.diff(np.concatenate([[0], d[:, 2]])); m = len(inc); r = []
    for i in range(6):
        z = inc.copy(); s = slice(int(k.argmax() + i * k.sum() / 6), int(k.argmax() + (i + 1) * k.sum() / 6)); q = np.ones(m, bool); q[s] = False
        e = -inc[q & k].mean() / (x[1] - x[0]); r.append(np.log(1) + d[k.argmax(), 2] + e * d[k.argmax(), 0])
    E = -inc[k].mean() / (x[1] - x[0]); l = d[k.argmax(), 2] + E * d[k.argmax(), 0]; er = np.sqrt(5 / 6 * ((np.array(r) - np.mean(r)) ** 2).sum())
    print(f.split("/")[-1], "beta >", b, "E_growth %.2f" % E, "ln c0^2 = %.2f +- %.2f, c0^2 = %.3f" % (l, er, np.exp(l)))
