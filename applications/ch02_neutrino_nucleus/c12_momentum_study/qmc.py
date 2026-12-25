"""Estimates with errors from the lines of wmcq.cpp, per momentum class.

Common local estimators: e, hop, v, w, u1, r2, w2. Per class (mean over the equivalent lattice vectors q): jj = |J|^2,
us (Hermitian form of the rotation term), m1 (first moment), j2 = |j1 psi|^2 with j1 = -[[K,V],J]/12. Derived:
  W0 = <w>, S = <jj>, dS_U = <us>/6, omega1 = <m1>/<jj>, j1_norm = sqrt(<j2>), W_rms = sqrt(<w^2> - <w>^2).
G[c][l][b] = <J+(beta_b) J(0)> of class c seen l intervals later (l = 0 mixed, larger l towards pure), normalized by the weight.
Errors: blocks of at least max(MINBLOCK, span/4) intervals (span = forward + lag, the history one sample uses), at least two blocks
per run. MINBLOCK = 60 intervals (0.3 MeV^-1) is where the error of the mean stops growing with the block length in the 12C runs
(README section 2). The step study used 10 to 20 intervals, which gives errors low by a factor 1.3 to 1.5.
Each G entry is (value, error, block means). collect_q.py pools the block means of all runs of one kind.
"""
import os
import sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "c12_step_study"))
import model as md                  # noqa: E402
COMMON = ("e", "hop", "v", "w", "u1", "r2", "w2")
PER = ("jj", "us", "m1", "j2")
GLOBAL = ("E", "W0", "Thop", "r2", "V", "W_rms")
CLASS = ("S", "dS_U", "omega1", "j1_norm")
MINBLOCK = 60


def _derived(s, nc):
    m = dict(zip(COMMON, s[1:8] / s[0])); p = (s[8:] / s[0]).reshape(len(PER), nc)
    g = [m["e"], m["w"], md.T * m["hop"], m["r2"], m["v"], np.sqrt(max(m["w2"] - m["w"] ** 2, 0.0))]
    return np.concatenate([g, p[0], p[1] / 6, p[2] / p[0], np.sqrt(np.maximum(p[3], 0.0))])


def jackknife(rows, nc):
    """rows: lines with 'wt' and weighted sums. Returns {name: (value, error)} for GLOBAL and {name: [(value, error) per class]} for CLASS."""
    a = np.array([[r["wt"]] + [r[k] for k in COMMON] + [r[k][c] for k in PER for c in range(nc)] for r in rows]); tot = a.sum(0); n = len(a)
    full = _derived(tot, nc); jk = np.array([_derived(tot - a[i], nc) for i in range(n)]); err = np.sqrt((n - 1) / n * ((jk - jk.mean(0)) ** 2).sum(0))
    out = {k: (float(full[i]), float(err[i])) for i, k in enumerate(GLOBAL)}; o = len(GLOBAL)
    for j, k in enumerate(CLASS):
        out[k] = [(float(full[o + j * nc + c]), float(err[o + j * nc + c])) for c in range(nc)]
    return out


def blocks(rows, nb, nc):
    out = []
    for part in np.array_split(np.arange(len(rows)), nb):
        if len(part):
            b = {k: sum(rows[i][k] for i in part) for k in ("wt",) + COMMON}
            b.update({k: [sum(rows[i][k][c] for i in part) for c in range(nc)] for k in PER}); out.append(b)
    return out


def estimates(lines):
    end = [x for x in lines if x["kind"] == "end"][0]; eq = round(end["eqbeta"] / end["dbeta"]); nc = len(end["classes"])
    v = [x for x in lines if x["kind"] == "vmc" and x["wt"] > 0]; f = [x for x in lines if x["kind"] == "fn" and x["k"] > eq]
    out = dict(run={k: end[k] for k in ("A", "L", "walkers", "beta", "eqbeta", "dbeta", "lam", "eta", "K", "Ns", "classes", "vectors")}, vmc=jackknife(v, nc))
    nb = max(2, len(f) // MINBLOCK); out["mixed"] = jackknife(blocks(f, nb, nc), nc); ex = {}
    for k in GLOBAL:
        ex[k] = (2 * out["mixed"][k][0] - out["vmc"][k][0], float(np.hypot(2 * out["mixed"][k][1], out["vmc"][k][1])))
    for k in CLASS:
        ex[k] = [(2 * a[0] - b[0], float(np.hypot(2 * a[1], b[1]))) for a, b in zip(out["mixed"][k], out["vmc"][k])]
    out["extrapolated"] = ex
    fl, bl = end["forward"], end["lags"]; gg = np.array([x["gg"] for x in f]).reshape(len(f), nc, len(fl), len(bl))
    wt = np.array([x["wt"] for x in f]); k = np.array([x["k"] for x in f])

    def mean(arr, first, span=0):
        keep = np.flatnonzero(k > first); nblk = len(keep) // int(max(MINBLOCK, span / 4))
        if nblk < 2:
            return None
        parts = [q for q in np.array_split(keep, nblk) if len(q)]; m = [arr[q].sum() / wt[q].sum() for q in parts]
        return (float(arr[keep].sum() / wt[keep].sum()), float(np.std(m, ddof=1) / np.sqrt(len(m))), [float(q) for q in m])
    out["G"] = dict(forward=fl, lags=bl, dbeta=end["dbeta"],
                    values=[[[mean(gg[:, c, i, j], eq + fl[i] + bl[j], fl[i] + bl[j]) for j in range(len(bl))] for i in range(len(fl))] for c in range(nc)])
    e = np.array([x["e"] for x in f]) / wt; m = [q.mean() for q in np.array_split(e, nb)]
    out["E_FN"] = (float(np.array([x["e"] for x in f]).sum() / wt.sum()), float(np.std(m, ddof=1) / np.sqrt(len(m))), [float(q) for q in m])
    return out
