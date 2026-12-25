"""Helpers for wmc.cpp: run it, turn its lines into estimates with errors, and exact expectation values in an A = 4 trial state.

Names of the local estimators are those of the header of wmc.cpp. Derived quantities:
  W0      <W_a> = <w>                     ground-state shift per dt^2 (eigenstate identity <W> = <W_a>)
  Thop    t <hop>                         hop part of the kinetic energy, K = 6tA - Thop
  kappa   W0/Thop                         hop-weighted mean of (V' - V)^2/24, MeV^2
  S       <jj>                            static strength
  moment  (<wa> + <th + tb>/12)/<jj> - <w>     connected first moment <J+ (W - <W>) J>/<J+ J>, eigenstate form of the [K,[K,V]] part
  W_rms   sqrt(<w^2> - <w>^2)             norm of (W_a - <W_a>) psi, exact for |psi|^2 sampling only
  j1_norm sqrt(<j2>)                      norm of j1 psi, j1 = -[[K,V],J]/12 the first-order change of the current
  dS_U    <us>/6                          part of d S/d dt^2 that comes from the rotation exp(dt^2 [K,V]/12), Hermitian form
  omega1  <m1>/<jj>                       mean excitation energy of J|0>
"""
import json
import os
import subprocess
import numpy as np
import model as md
NAMES = ("e", "hop", "v", "w", "u1", "jj", "wa", "us", "pf", "r2", "m1", "th", "w2", "j2", "tb")


def model_args():
    return [f"t={md.T}", f"st={md.S2}", f"s3={md.S3}", f"c2={md.C2}", f"c3={md.C3}"]


def run(binary, threads=1, **kw):
    env = dict(os.environ, OMP_NUM_THREADS=str(threads))
    out = subprocess.run([binary] + model_args() + [f"{k}={v}" for k, v in kw.items()], capture_output=True, text=True, env=env).stdout
    return [json.loads(x) for x in out.splitlines() if x.startswith("{")]


def derived(m):
    """m: dict of weighted means of the local estimators."""
    d = dict(E=m["e"], W0=m["w"], Thop=md.T * m["hop"], kappa=m["w"] / (md.T * m["hop"]), S=m["jj"], dS_U=m["us"] / 6, omega1=m["m1"] / m["jj"],
             r2=m["r2"], V=m["v"], moment_a=m["wa"] / m["jj"] - m["w"], moment_b_product=m["pf"] / 6 / m["jj"],
             W_rms=float(np.sqrt(max(m["w2"] - m["w"] ** 2, 0.0))), j1_norm=float(np.sqrt(m["j2"])))
    if "th" in m:
        d["moment_b"] = (m["th"] + m["tb"]) / 12 / m["jj"]; d["moment"] = d["moment_a"] + d["moment_b"]
        d["moment_b_one_ordering"] = m["th"] / 6 / m["jj"]
    return d


def jackknife(rows, two=False):
    """rows: list of dicts with 'wt' and weighted sums. Returns {name: (value, error)} of the derived quantities, delete-one-block jackknife."""
    keys = [k for k in NAMES if two or k not in ("th", "tb")]; a = np.array([[r["wt"]] + [r[k] for k in keys] for r in rows]); tot = a.sum(0); n = len(a)
    f = lambda s: derived(dict(zip(keys, s[1:] / s[0])))                 # noqa: E731
    full = f(tot); jk = [f(tot - a[i]) for i in range(n)]
    return {k: (float(full[k]), float(np.sqrt((n - 1) / n * sum((j[k] - np.mean([q[k] for q in jk])) ** 2 for j in jk)))) for k in full}


def blocks(rows, nb):
    """Sum consecutive rows into nb blocks (rows are dicts of sums)."""
    out = []
    for part in np.array_split(np.arange(len(rows)), nb):
        if len(part):
            out.append({k: sum(rows[i][k] for i in part) for k in ("wt",) + NAMES})
    return out


def estimates(lines, nb=20):
    """VMC, mixed and extrapolated (2 mixed - VMC) estimates from the lines of one run, and the Euclidean correlator of J.
    G[l][b] = <J+(beta_b) J(0)> seen l intervals later (l = 0 mixed, larger l towards pure), normalized by the weight."""
    end = [x for x in lines if x["kind"] == "end"][0]; eq = round(end["eqbeta"] / end["dbeta"])
    v = [x for x in lines if x["kind"] == "vmc" and x["wt"] > 0]; f = [x for x in lines if x["kind"] == "fn" and x["k"] > eq]
    out = dict(run={k: end[k] for k in ("A", "L", "walkers", "beta", "eqbeta", "dbeta", "lam", "eta", "K", "Ns")}, vmc=jackknife(v, two=any(x["th"] != 0 for x in v)))
    if f:
        f2 = [x for x in f if x["two"]]
        out["mixed"] = jackknife(blocks(f, nb))
        if len(f2) > 1:
            out["mixed"].update({k: q for k, q in jackknife(blocks(f2, min(nb, len(f2))), two=True).items() if k in ("moment", "moment_b", "moment_b_one_ordering")})
        out["extrapolated"] = {k: (2 * out["mixed"][k][0] - out["vmc"][k][0], float(np.hypot(2 * out["mixed"][k][1], out["vmc"][k][1]))) for k in out["mixed"] if k in out["vmc"]}
        fl, bl = end["forward"], end["lags"]; gg = np.array([x["gg"] for x in f]).reshape(len(f), len(fl), len(bl)); r2 = np.array([x["r2_lag"] for x in f])
        wt = np.array([x["wt"] for x in f]); k = np.array([x["k"] for x in f])

        def mean(arr, first, span=0):
            """Weighted mean over the intervals after `first`. Blocks are at least max(10, span/4) intervals long (span = forward + lag, the
            history one sample uses), and fewer than four blocks give no value."""
            keep = np.flatnonzero(k > first); nblk = min(nb, len(keep) // int(max(10, span / 4)))
            if nblk < 4:
                return None
            parts = [q for q in np.array_split(keep, nblk) if len(q)]
            m = [arr[q].sum() / wt[q].sum() for q in parts]
            return (float(arr[keep].sum() / wt[keep].sum()), float(np.std(m, ddof=1) / np.sqrt(len(m))))
        out["G"] = dict(forward=fl, lags=bl, dbeta=end["dbeta"], values=[[mean(gg[:, i, j], eq + fl[i] + bl[j], fl[i] + bl[j]) for j in range(len(bl))] for i in range(len(fl))])
        out["r2_forward"] = [mean(r2[:, i], eq + fl[i], fl[i]) for i in range(len(fl))]
        e = np.array([x["e"] for x in f]) / wt; m = [q.mean() for q in np.array_split(e, nb)]
        out["E_FN"] = (float((np.array([x["e"] for x in f]).sum()) / wt.sum()), float(np.std(m, ddof=1) / np.sqrt(len(m))))
    return out


def trial_a4(L, phi, two=True):
    """Exact expectation values of the local estimators in psi_T(r1..r4) = sum_a prod_s phi(r_s - a), protons r1, r2. Returns the means."""
    P = phi[md.diff(L)]                                                 # P[r, a] = phi(r - a)
    return local_a4(L, np.einsum("ia,ja,ka,la->ijkl", P, P, P, P), two)


def local_a4(L, psi, two=True):
    """Means of the local estimators of wmc.cpp over |psi|^2 for any real A = 4 state psi[r1, r2, r3, r4] (protons r1, r2), by enumeration."""
    N = L ** 3; sub = md.diff(L); nb = md.hop_targets(L); x = md.sites(L); t = md.T; idx = np.indices((N,) * 4).reshape(4, -1).T
    V = md.potential_positions(L, idx).reshape((N,) * 4); p = psi ** 2 / (psi ** 2).sum()
    Jax = [0.5 * (np.exp(2j * np.pi * x[:, a] / L)[:, None, None, None] + np.exp(2j * np.pi * x[:, a] / L)[None, :, None, None]) * np.ones((N,) * 4) for a in range(3)]
    hop = w = u1 = 0.0; s2 = [0, 0, 0]; sv = [0, 0, 0]; sj = [0, 0, 0]; left = [0, 0, 0]; sn = [0, 0, 0]
    for i in range(4):
        for k in range(6):
            q = np.take(psi, nb[:, k], axis=i) / psi; dv = np.take(V, nb[:, k], axis=i) - V
            hop = hop + q; w = w + t / 24 * q * dv ** 2; u1 = u1 - t * q * dv
            for a in range(3):
                Jy = np.take(Jax[a], nb[:, k], axis=i); s2[a] = s2[a] + q * dv ** 2 * Jy; sj[a] = sj[a] + q * (Jy - Jax[a]); left[a] = left[a] + q * dv * Jy; sn[a] = sn[a] + q * dv * (np.abs(Jy) ** 2 - np.abs(Jax[a]) ** 2)
    d = np.minimum(x, L - x); d2 = (d ** 2).sum(1)[sub]; r2 = sum(d2[idx[:, i], idx[:, j]] for i in range(4) for j in range(i + 1, 4)).reshape((N,) * 4) / 16
    m = dict(e=(p * (24 * t + V - t * hop)).sum(), hop=(p * hop).sum(), v=(p * V).sum(), w=(p * w).sum(), u1=(p * u1).sum(), r2=(p * r2).sum())
    Kf = lambda v: 24 * t * v - t * sum(np.take(v, nb[:, k], axis=i) for i in range(4) for k in range(6))     # noqa: E731
    m["w2"] = (p * w ** 2).sum()
    for name in ("jj", "wa", "us", "pf", "m1", "th", "j2"):
        m[name] = 0.0
    for a in range(3):
        J = Jax[a]; jj = np.abs(J) ** 2
        m["jj"] += (p * jj).sum() / 3; m["wa"] += (p * (t / 24 * (np.conj(J) * s2[a]).real)).sum() / 3; m["us"] += (p * t / 2 * sn[a]).sum() / 3; m["us_plain"] = m.get("us_plain", 0.0) + (p * jj * u1).sum() / 3
        m["pf"] += (p * (-t * t * (np.conj(left[a]) * sj[a]).real)).sum() / 3; m["m1"] += (p * (-t * (np.conj(J) * sj[a]).real)).sum() / 3
        m["j2"] += (p * np.abs(t / 12 * (left[a] - J * (-u1 / t))) ** 2).sum() / 3
        if two:
            chi = Kf(J * psi) - J * Kf(psi); y = Kf(V * chi) - V * Kf(chi); m["th"] += float(np.vdot(J * psi, y).real / (psi ** 2).sum()) / 3
    m["tb"] = m["th"]                                                   # the adjoint ordering has the same real expectation value
    return {k: float(v) for k, v in m.items()}


def fit_elastic(beta, G, err, first=0.2, last=0.5):
    """Elastic line from the Euclidean correlator: weighted straight line through ln G(beta) for first <= beta <= last.
    Returns dict(A_el, A_el_err, omega, omega_err). The recoil energy is fitted because the bound nucleus is heavier on the lattice than A free nucleons."""
    b = np.array(beta, float); g = np.array(G, float); e = np.array(err, float); keep = (b >= first - 1e-12) & (b <= last + 1e-12) & (g > 0); b, g, e = b[keep], g[keep], e[keep]
    if len(b) < 2:
        return None
    w = (g / e) ** 2; X = np.stack([np.ones_like(b), -b], 1); cov = np.linalg.inv(X.T @ (w[:, None] * X)); p = cov @ (X.T @ (w * np.log(g)))
    return dict(first=first, last=last, points=int(len(b)), A_el=float(np.exp(p[0])), A_el_err=float(np.exp(p[0]) * np.sqrt(cov[0, 0])), omega=float(p[1]), omega_err=float(np.sqrt(cov[1, 1])))
