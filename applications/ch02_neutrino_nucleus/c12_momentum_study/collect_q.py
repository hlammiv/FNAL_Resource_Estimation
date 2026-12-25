"""Turn the raw lines of mc_runs/*.jsonl into mc_q_summary.json: for each nucleus and each momentum class

  S        static strength: mixed, and seen 20 and 40 intervals later (forward walking, towards the pure value)
  G        Euclidean correlator of J on the lags 0 to 1.5 MeV^-1 (three forward rows)
  fits     single exponential A_el exp(-omega_el beta) through G in the windows WINDOWS, with chi^2
  w_eff    effective energy ln(G_j/G_j+1)/(beta_j+1 - beta_j) between neighbouring lags
  rotation <us>/6, j1_norm, omega1 (mean excitation energy of J|0>)
  with runs at +-lam: dS/dlam at fixed current, d G(beta)/d lam, and from the fits a_el = d A_el/d lam, dw_el = d omega_el/d lam.

Common to all classes: fixed-node energy, <W_a> (variational, mixed, extrapolated, Hellmann-Feynman).
Usage: collect_q.py     (reads mc_runs/*.jsonl and *.jsonl.gz, writes mc_q_summary.json)
"""
import glob
import gzip
import json
import os
import sys
import numpy as np
import qmc
HERE = qmc.HERE
sys.path.insert(0, os.path.join(HERE, "..", "c12_step_study"))
import mc_tools as mt               # noqa: E402
import model as md                  # noqa: E402
WINDOWS = ((0.15, 0.3), (0.2, 0.5), (0.3, 0.75), (0.5, 1.0), (0.75, 1.5))     # fit windows in beta, MeV^-1
Q1 = float(np.sqrt(2 * 938.92 * md.T))                                         # hbar c / a, MeV


def avg(get, es):
    """Weighted mean over runs of (value, error) pairs. Returns (mean, error, scatter) or None."""
    v = [get(e) for e in es]; v = [q for q in v if q is not None]
    if not v:
        return None
    w = np.array([1 / max(q[1], 1e-12) ** 2 for q in v]); m = float(sum(w * [q[0] for q in v]) / w.sum())
    return (m, float(1 / np.sqrt(w.sum())), float(np.std([q[0] for q in v], ddof=1)) if len(v) > 1 else None)


def pool(get, es):
    """Mean and error from the pooled block means of all runs (entries of qmc.estimates()["G"]). At least four blocks, else None."""
    m = [x for e in es for q in [get(e)] if q is not None for x in q[2]]
    if len(m) < 4:
        return None
    return (float(np.mean(m)), float(np.std(m, ddof=1) / np.sqrt(len(m))), len(m))


def fit(pts, win):
    """Elastic fit in one window with its chi^2. pts: list of (beta, (G, err, ...))."""
    b = [p[0] for p in pts]; g = [p[1][0] for p in pts]; e = [p[1][1] for p in pts]; q = mt.fit_elastic(b, g, e, *win)
    if q is None or q["points"] < 2:
        return None
    use = [(x, y, z) for x, y, z in zip(b, g, e) if win[0] - 1e-12 <= x <= win[1] + 1e-12 and y > 0]
    q["chi2"] = float(sum(((y - q["A_el"] * np.exp(-q["omega"] * x)) / z) ** 2 for x, y, z in use)); q["dof"] = len(use) - 2
    q["dropped"] = sum(1 for x, y in zip(b, g) if win[0] - 1e-12 <= x <= win[1] + 1e-12 and y <= 0)     # points at or below zero are not fitted
    return q


def halves(raw, split=1.2):
    """Energy and static strength before and after beta = split, from blocks of qmc.MINBLOCK intervals of the runs at lam = 0.
    A check for a slow drift of the fixed-node walk. raw: list of the line lists of the runs."""
    out = {}
    for name in ("early", "late"):
        E, Sm, Sf, Rm, Rf = [], [], [], [], []
        for lines in raw:
            end = [x for x in lines if x["kind"] == "end"][0]; db = end["dbeta"]; first = round(end["eqbeta"] / db) + end["forward"][-1]; nc = len(end["classes"])
            f = [x for x in lines if x["kind"] == "fn" and x["k"] > first and ((x["k"] * db <= split) if name == "early" else (x["k"] * db > split))]
            if len(f) < 2 * qmc.MINBLOCK:
                continue
            wt = np.array([x["wt"] for x in f]); e = np.array([x["e"] for x in f]); jj = np.array([x["jj"] for x in f]); gg = np.array([x["gg"] for x in f]).reshape(len(f), nc, len(end["forward"]), len(end["lags"]))
            r2 = np.array([x["r2"] for x in f]); rf = np.array([x["r2_lag"][-1] for x in f])
            for part in np.array_split(np.arange(len(f)), len(f) // qmc.MINBLOCK):
                w = wt[part].sum(); E.append(e[part].sum() / w); Sm.append(jj[part].sum(0) / w); Sf.append(gg[part, :, -1, 0].sum(0) / w); Rm.append(r2[part].sum() / w); Rf.append(rf[part].sum() / w)
        if len(E) < 3:
            return None
        sem = lambda x: (np.std(x, axis=0, ddof=1) / np.sqrt(len(x))).tolist()      # noqa: E731
        out[name] = dict(blocks=len(E), E=[float(np.mean(E)), float(sem(E))], S_mixed=[np.mean(Sm, 0).tolist(), sem(Sm)], S_forward_40=[np.mean(Sf, 0).tolist(), sem(Sf)],
                         r2_mixed=[float(np.mean(Rm)), float(sem(Rm))], r2_forward_40=[float(np.mean(Rf)), float(sem(Rf))])
    out["split"] = split
    return out


def blocking(raw, lengths=(10, 20, 40, 60, 90, 120)):
    """Error of the mean against the block length (intervals) for the energy and the n = 1 and n = 3 strengths, runs at lam = 0 pooled."""
    series = {}
    for lines in raw:
        end = [x for x in lines if x["kind"] == "end"][0]; first = round(end["eqbeta"] / end["dbeta"]) + end["forward"][-1]; nc = len(end["classes"])
        f = [x for x in lines if x["kind"] == "fn" and x["k"] > first]; wt = np.array([x["wt"] for x in f]); gg = np.array([x["gg"] for x in f]).reshape(len(f), nc, len(end["forward"]), len(end["lags"]))
        for name, v in (("E", np.array([x["e"] for x in f])), ("S mixed, n = 1", np.array([x["jj"][0] for x in f])), ("S forward-walked, n = 1", gg[:, 0, -1, 0]),
                        ("S forward-walked, n = 3", gg[:, min(2, nc - 1), -1, 0])):
            series.setdefault(name, []).append(v / wt)
    out = {}
    for name, v in series.items():
        out[name] = {}
        for b in lengths:
            m = np.concatenate([[q.mean() for q in np.array_split(x, max(len(x) // b, 1))] for x in v])
            out[name][str(b)] = float(m.std(ddof=1) / np.sqrt(len(m))) if len(m) > 3 else None
    return out


def nucleus(mine):
    first = next(iter(mine.values())); A, L = first["run"]["A"], first["run"]["L"]; cls = first["run"]["classes"]; nc = len(cls)
    zero = [e for e in mine.values() if e["run"]["lam"] == 0]; plus = [e for e in mine.values() if e["run"]["lam"] > 0]; minus = [e for e in mine.values() if e["run"]["lam"] < 0]
    if not zero:
        return None
    G0 = zero[0]["G"]; lags = G0["lags"]; fw = G0["forward"]; db = G0["dbeta"]; beta = [b * db for b in lags]
    n = dict(A=A, L=L, runs=sorted(mine), E_FN=pool(lambda e: e["E_FN"], zero), E_vmc=avg(lambda e: e["vmc"]["E"], zero), lags=lags, forward=fw, dbeta=db,
             W0={k: avg(lambda e: e[k]["W0"], zero) for k in ("vmc", "mixed", "extrapolated")}, Thop={k: avg(lambda e: e[k]["Thop"], zero) for k in ("vmc", "mixed", "extrapolated")}, W_rms=avg(lambda e: e["vmc"]["W_rms"], zero), classes=[])
    if plus and minus:
        lam = plus[0]["run"]["lam"]; ep, em = pool(lambda e: e["E_FN"], plus), pool(lambda e: e["E_FN"], minus); n["lam"] = lam; n["E_lam"] = [em, ep]
        n["W0"]["hellmann_feynman"] = ((ep[0] - em[0]) / 2 / lam, float(np.hypot(ep[1], em[1]) / 2 / lam))
    for c in range(nc):
        vec = cls[c]; G = lambda es, i: [(beta[j], pool(lambda e: e["G"]["values"][c][i][j], es)) for j in range(len(lags))]      # noqa: E731
        d = dict(vector=vec, q_MeV=float(2 * np.pi * np.linalg.norm(vec) / L * Q1), free_recoil=float(2 * md.T * sum(1 - np.cos(2 * np.pi * v / L) for v in vec) / A),
                 S=dict(mixed=avg(lambda e: e["mixed"]["S"][c], zero), **{f"forward_{l}": pool(lambda e: e["G"]["values"][c][i][0], zero) for i, l in enumerate(fw)}),
                 rotation={k: avg(lambda e: e[k]["dS_U"][c], zero) for k in ("vmc", "mixed", "extrapolated")},
                 j1_norm={k: avg(lambda e: e[k]["j1_norm"][c], zero) for k in ("vmc", "mixed", "extrapolated")},
                 omega1={k: avg(lambda e: e[k]["omega1"][c], zero) for k in ("vmc", "mixed", "extrapolated")}, G={}, fits={}, w_eff={})
        for i, l in enumerate(fw):
            pts = [p for p in G(zero, i) if p[1] is not None]; d["G"][str(l)] = [dict(beta=p[0], value=p[1][0], err=p[1][1], blocks=p[1][2]) for p in pts]
            d["fits"][str(l)] = [q for q in (fit(pts, w) for w in WINDOWS) if q]
            d["w_eff"][str(l)] = [dict(beta=[a[0], b[0]], value=float(np.log(a[1][0] / b[1][0]) / (b[0] - a[0])), err=float(np.hypot(a[1][1] / a[1][0], b[1][1] / b[1][0]) / (b[0] - a[0])))
                                  for a, b in zip(pts[1:-1], pts[2:]) if a[1][0] > 0 and b[1][0] > 0]
        if plus and minus:
            d["dS_dlam"] = {}
            for name, get in (("pure_20", lambda e: e["G"]["values"][c][1][0]), ("pure_40", lambda e: e["G"]["values"][c][2][0]), ("mixed", lambda e: e["mixed"]["S"][c])):
                sp, sm = (pool if name != "mixed" else avg)(get, plus), (pool if name != "mixed" else avg)(get, minus)
                if sp is not None and sm is not None:
                    d["dS_dlam"][name] = ((sp[0] - sm[0]) / 2 / lam, float(np.hypot(sp[1], sm[1]) / 2 / lam))
            d["dG_dlam"] = {}; d["elastic_response"] = {}
            for i, l in enumerate(fw):
                gp, gm = G(plus, i), G(minus, i)
                d["dG_dlam"][str(l)] = [dict(beta=a[0], value=(a[1][0] - b[1][0]) / 2 / lam, err=float(np.hypot(a[1][1], b[1][1]) / 2 / lam)) for a, b in zip(gp, gm) if a[1] is not None and b[1] is not None]
                rows = []
                for win in WINDOWS:
                    f = [fit([p for p in g if p[1] is not None], win) for g in (gp, gm)]
                    if None in f or f[0]["dropped"] or f[1]["dropped"]:
                        continue
                    rows.append(dict(first=win[0], last=win[1], a_el=(f[0]["A_el"] - f[1]["A_el"]) / 2 / lam, a_el_err=float(np.hypot(f[0]["A_el_err"], f[1]["A_el_err"]) / 2 / lam),
                                     dw_el=(f[0]["omega"] - f[1]["omega"]) / 2 / lam, dw_el_err=float(np.hypot(f[0]["omega_err"], f[1]["omega_err"]) / 2 / lam)))
                d["elastic_response"][str(l)] = rows
        n["classes"].append(d)
    return n


def main():
    runs = {}; raw = {}
    for f in sorted(glob.glob(os.path.join(HERE, "mc_runs", "*.jsonl*"))):
        lines = [json.loads(x) for x in (gzip.open(f, "rt") if f.endswith(".gz") else open(f)) if x.startswith("{")]; cmd = lines[0]
        if not any(x["kind"] == "end" for x in lines):
            continue
        e = qmc.estimates(lines); e["trial"] = cmd["trial"]; e["args"] = cmd["args"]; runs[cmd["tag"]] = e
        if e["run"]["lam"] == 0:
            raw.setdefault(cmd["trial"], []).append(lines)
    out = dict(windows=WINDOWS, nuclei={})
    for trial in sorted({e["trial"] for e in runs.values()}):
        n = nucleus({t: e for t, e in runs.items() if e["trial"] == trial})
        if n is not None:
            n["halves"] = halves(raw.get(trial, [])); n["blocking"] = blocking(raw.get(trial, [])); out["nuclei"][trial] = n
    json.dump(out, open(os.path.join(HERE, "mc_q_summary.json"), "w"), indent=1)
    f = lambda q: "none" if q is None else f"{q[0]:.5g}({q[1]:.2g})"       # noqa: E731
    for t, n in out["nuclei"].items():
        print(t, "E_FN", f(n["E_FN"]), "W0", {k: f(v) for k, v in n["W0"].items()}, "runs", n["runs"])
        for h in ("early", "late"):
            if n["halves"]:
                q = n["halves"][h]; print(f"  {h} (beta {'<' if h == 'early' else '>'} {n['halves']['split']}, {q['blocks']} blocks): E {q['E'][0]:.2f}({q['E'][1]:.2f}) S mixed", " ".join(f"{a:.4f}({b:.4f})" for a, b in zip(*q["S_mixed"])),
                                                 "S forward 40", " ".join(f"{a:.4f}({b:.4f})" for a, b in zip(*q["S_forward_40"])))
        for d in n["classes"]:
            print(f"  q {d['vector']} {d['q_MeV']:.0f} MeV: S", {k: f(v) for k, v in d["S"].items()}, "rotation", f(d["rotation"]["extrapolated"]), "j1", f(d["j1_norm"]["mixed"]), "omega1", f(d["omega1"]["mixed"]),
                  "dS/dlam", {k: f(v) for k, v in d.get("dS_dlam", {}).items()})
            for l in ("0", "40"):
                print(f"     G fwd {l}:", " ".join(f"{p['beta']:g}:{p['value']:.4f}({p['err']:.4f})" for p in d["G"][l]))
                print(f"     w_eff fwd {l}:", " ".join(f"{p['beta'][0]:g}-{p['beta'][1]:g}:{p['value']:.2f}({p['err']:.2f})" for p in d["w_eff"][l]))
                print(f"     fits fwd {l}:", " | ".join(f"{q['first']}-{q['last']}: A {q['A_el']:.4f}({q['A_el_err']:.4f}) w {q['omega']:.2f}({q['omega_err']:.2f}) chi2 {q['chi2']:.1f}/{q['dof']}" + (f" drop {q['dropped']}" if q["dropped"] else "") for q in d["fits"][l]))
                if "elastic_response" in d:
                    print(f"     response fwd {l}:", " | ".join(f"{q['first']}-{q['last']}: a_el {q['a_el']:.1f}({q['a_el_err']:.1f}) dw {q['dw_el']:.0f}({q['dw_el_err']:.0f})" for q in d["elastic_response"][l]))


if __name__ == "__main__":
    main()
