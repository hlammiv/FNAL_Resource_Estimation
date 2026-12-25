"""Turn the raw lines of mc_runs/*.jsonl into mc_summary.json: one entry per run (mc_tools.estimates) and the combinations used later.

Combinations, for each nucleus tag (c12ref, c12b1, be8b1, he4):
  W0   <W_a>: variational, mixed, extrapolated (2 mixed - variational) and Hellmann-Feynman from the energies at lam = +-LAM
  S    static strength: mixed, and seen 20, 40, 60 intervals later (forward walking, towards the pure value)
  A_el elastic strength and recoil energy from a single exponential through the Euclidean correlator of J in the windows WINDOWS
  dS   d S/d lam at fixed current from the runs at +-LAM (pure and mixed) and the rotation term <us>/6
  dG   d G(beta)/d lam, the Euclidean counterpart of the filtered bias at fixed current (only the elastic line is left at large beta),
       and from the elastic fits at +-LAM: a_el = d A_el/d lam at fixed current, dw_el = d omega_el/d lam
Usage: collect_mc.py     (reads mc_runs/, writes mc_summary.json)
"""
import glob
import json
import os
import numpy as np
import mc_tools as mt
import model as md


WINDOWS = ((0.15, 0.3), (0.2, 0.5))                                     # fit windows in beta for the elastic line


def recoil(A, L=8):
    return 2 * md.T * (1 - np.cos(2 * np.pi / L)) / A


def main():
    runs = {}
    for f in sorted(glob.glob(os.path.join(md.HERE, "mc_runs", "*.jsonl"))):
        lines = [json.loads(x) for x in open(f) if x.startswith("{")]; cmd = lines[0]
        if not any(x["kind"] == "end" for x in lines):
            continue
        e = mt.estimates(lines); e["trial"] = cmd["trial"]; e["args"] = cmd["args"]; runs[cmd["tag"]] = e
    out = dict(runs=runs, nuclei={})
    for trial in sorted({e["trial"] for e in runs.values()}):
        mine = {t: e for t, e in runs.items() if e["trial"] == trial}; A = next(iter(mine.values()))["run"]["A"]; L = next(iter(mine.values()))["run"]["L"]
        zero = [e for e in mine.values() if e["run"]["lam"] == 0 and e["run"]["eta"] == 0]
        plus = [e for e in mine.values() if e["run"]["lam"] > 0]; minus = [e for e in mine.values() if e["run"]["lam"] < 0]
        if not zero:
            continue

        def avg(get, es=zero):
            v = [get(e) for e in es]; v = [q for q in v if q is not None]
            if not v:
                return None
            w = np.array([1 / max(q[1], 1e-12) ** 2 for q in v]); m = float(sum(w * [q[0] for q in v]) / w.sum())
            return (m, float(1 / np.sqrt(w.sum())), float(np.std([q[0] for q in v], ddof=1)) if len(v) > 1 else None)
        n = dict(A=A, L=L, runs=sorted(mine), recoil=recoil(A, L), E_FN=avg(lambda e: e["E_FN"]), E_vmc=avg(lambda e: e["vmc"]["E"]))
        for k in ("W0", "S", "Thop", "kappa", "dS_U", "omega1", "moment", "moment_a", "moment_b", "W_rms", "j1_norm", "r2"):
            n[k] = {kind: avg(lambda e: e[kind].get(k)) for kind in ("vmc", "mixed", "extrapolated")}
        n["S"]["forward"] = {str(l): avg(lambda e: e["G"]["values"][i][0]) for i, l in enumerate(zero[0]["G"]["forward"])}
        n["G"] = dict(lags=zero[0]["G"]["lags"], dbeta=zero[0]["G"]["dbeta"], forward=zero[0]["G"]["forward"],
                      values=[[avg(lambda e: e["G"]["values"][i][j]) for j in range(len(zero[0]["G"]["lags"]))] for i in range(len(zero[0]["G"]["forward"]))])
        n["elastic_fit"] = {}
        for i, l in enumerate(n["G"]["forward"][:3]):
            pts = [(b * n["G"]["dbeta"], v) for b, v in zip(n["G"]["lags"], n["G"]["values"][i]) if v is not None]
            n["elastic_fit"][str(l)] = [q for q in (mt.fit_elastic([p[0] for p in pts], [p[1][0] for p in pts], [p[1][1] for p in pts], *w) for w in WINDOWS) if q]
        if plus and minus:
            lam = plus[0]["run"]["lam"]; ep, em = avg(lambda e: e["E_FN"], plus), avg(lambda e: e["E_FN"], minus)
            n["W0"]["hellmann_feynman"] = ((ep[0] - em[0]) / 2 / lam, float(np.hypot(ep[1], em[1]) / 2 / lam)); n["lam"] = lam; n["E_lam"] = [em, ep]
            for name, get in (("pure_20", lambda e: e["G"]["values"][1][0]), ("pure_40", lambda e: e["G"]["values"][2][0]), ("mixed", lambda e: e["mixed"]["S"])):
                sp, sm = avg(get, plus), avg(get, minus)
                n.setdefault("dS_dlam", {})[name] = ((sp[0] - sm[0]) / 2 / lam, float(np.hypot(sp[1], sm[1]) / 2 / lam))
            resp = {}                                                   # response of the Euclidean correlator, d G(beta)/d lam, per forward row
            for i, l in enumerate(zero[0]["G"]["forward"][:3]):
                row = []
                for j, b in enumerate(zero[0]["G"]["lags"]):
                    gp, gm = avg(lambda e: e["G"]["values"][i][j], plus), avg(lambda e: e["G"]["values"][i][j], minus)
                    if gp is not None and gm is not None:
                        row.append(dict(beta=b * n["G"]["dbeta"], value=(gp[0] - gm[0]) / 2 / lam, err=float(np.hypot(gp[1], gm[1]) / 2 / lam)))
                resp[str(l)] = row
            n["dG_dlam"] = resp
            n["elastic_response"] = {}                                  # d A_el/d lam at fixed current and d omega_el/d lam from the fits at +-lam
            for i, l in enumerate(zero[0]["G"]["forward"][:3]):
                rows = []
                for win in WINDOWS:
                    fit = []
                    for es in (plus, minus):
                        pts = [(b * n["G"]["dbeta"], avg(lambda e: e["G"]["values"][i][j], es)) for j, b in enumerate(zero[0]["G"]["lags"])]
                        pts = [p for p in pts if p[1] is not None]; fit.append(mt.fit_elastic([p[0] for p in pts], [p[1][0] for p in pts], [p[1][1] for p in pts], *win))
                    if None in fit:
                        continue
                    rows.append(dict(first=win[0], last=win[1], a_el=(fit[0]["A_el"] - fit[1]["A_el"]) / 2 / lam, a_el_err=float(np.hypot(fit[0]["A_el_err"], fit[1]["A_el_err"]) / 2 / lam),
                                     dw_el=(fit[0]["omega"] - fit[1]["omega"]) / 2 / lam, dw_el_err=float(np.hypot(fit[0]["omega_err"], fit[1]["omega_err"]) / 2 / lam)))
                n["elastic_response"][str(l)] = rows
            rp, rm = avg(lambda e: e["r2_forward"][2], plus), avg(lambda e: e["r2_forward"][2], minus)
            if rp is not None and rm is not None:
                n["dr2_dlam"] = ((rp[0] - rm[0]) / 2 / lam, float(np.hypot(rp[1], rm[1]) / 2 / lam))
        out["nuclei"][trial] = n
    json.dump(out, open(os.path.join(md.HERE, "mc_summary.json"), "w"), indent=1)
    for t, n in out["nuclei"].items():
        f = lambda q: "none" if q is None else f"{q[0]:.5g}({q[1]:.2g})"   # noqa: E731
        print(t, "E_FN", f(n["E_FN"]), "W0", {k: f(v) for k, v in n["W0"].items()}, "S", {k: (f(v) if not isinstance(v, dict) else {a: f(b) for a, b in v.items()}) for k, v in n["S"].items()})
        print("   moment", {k: f(v) for k, v in n["moment"].items()}, "moment_a", {k: f(v) for k, v in n["moment_a"].items()}, "dS_U", {k: f(v) for k, v in n["dS_U"].items()}, "dS_dlam", {k: f(v) for k, v in n.get("dS_dlam", {}).items()})
        for l, row in n.get("dG_dlam", {}).items():
            print(f"   dG/dlam forward {l}:", [(round(q["beta"], 3), round(q["value"], 1), round(q["err"], 1)) for q in row])
        for l, rows in n.get("elastic_response", {}).items():
            print(f"   elastic response forward {l}:", [f"beta {q['first']}-{q['last']}: a_el {q['a_el']:.1f}({q['a_el_err']:.1f}) dw_el {q['dw_el']:.0f}({q['dw_el_err']:.0f})" for q in rows])
        print("   j1_norm", {k: f(v) for k, v in n["j1_norm"].items()}, "W_rms", {k: f(v) for k, v in n["W_rms"].items()}, "runs", n["runs"])
        print("   r2 forward", [f(avg(lambda e: e["r2_forward"][i])) for i in range(len(zero[0]["r2_forward"]))], "d r2/d lam", f(n.get("dr2_dlam")))
        print("   G (forward 40):", [(round(b * n["G"]["dbeta"], 3), f(v)) for b, v in zip(n["G"]["lags"], n["G"]["values"][2]) if v is not None])
        for l, fits in n["elastic_fit"].items():
            print(f"   elastic fit forward {l}:", [f"beta {q['first']}-{q['last']}: A_el {q['A_el']:.4f}({q['A_el_err']:.4f}) omega {q['omega']:.3f}({q['omega_err']:.3f})" for q in fits], "free recoil", round(n["recoil"], 3))


if __name__ == "__main__":
    main()
