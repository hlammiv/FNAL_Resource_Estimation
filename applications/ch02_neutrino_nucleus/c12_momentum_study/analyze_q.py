"""Put the momentum scan together and write momentum_result.json.

Reads fewbody_q.jsonl (exact 3H and 4He at the lattice momenta n 2 pi/(L a)), mc_q_summary.json (fixed-node runs, all momentum
classes at once) and ../c12_step_study/step_result.json (the n = 1 numbers and the exact boxes of the step study).

12C on 8^3, per momentum class: S (forward walking, 40 intervals), A_el (single exponential through the Euclidean correlator in the
windows ADOPT), S_inel = S - A_el, the ratios of the campaign tolerance 0.02 to S and to S_inel, and the step estimate
    c(tau) = sqrt(E_static^2 + (tau A_el dw_el)^2) + I_static + tau S_inel k_in w1
by analyze.c12_estimate of the step study. The three few-body numbers of that estimate (fraction of the current bound, c_w, k_in)
come from the exact 3H and 4He cases nearest in |q|: the matching momentum where the lattice has it, else the two neighbours.
Usage: analyze_q.py    (writes momentum_result.json and prints the tables)
"""
import json
import os
import sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
STEP = os.path.join(HERE, "..", "c12_step_study")
sys.path.insert(0, STEP)
import analyze as sa                # noqa: E402
import model as md                  # noqa: E402
TAU_MAX = sa.TAU_MAX
TOL = 0.02                                                              # campaign tolerance on C(tau)
ALLOW = TOL / 3                                                         # bias allowed for tau <= TAU_MAX: a third of the tolerance (card R7-ch02-03, 2026-12-25). Was md.ALLOWANCE,
sa.ALLOW = ALLOW                                                        # 0.0073, which the step study keeps as its record. Its c12_estimate is called here with the new value
STEPS = (0.004, 0.005, 0.00625)
NAMES = {3: "3H", 4: "4He"}
# windows (MeV^-1) of the elastic fit used for A_el of 12C, per class vector. n = 1 keeps the rule of the step study.
ADOPT = {(1, 0, 0): ((0.15, 0.3), (0.2, 0.5)), (1, 1, 0): ((0.2, 0.5), (0.3, 0.75)), (1, 1, 1): ((0.2, 0.5), (0.3, 0.75)),
         (2, 0, 0): ((0.3, 0.75), (0.5, 1.0)), (3, 0, 0): ((0.3, 0.75), (0.5, 1.0)), (4, 0, 0): ((0.3, 0.75), (0.5, 1.0))}
OMEGA_MARGIN = 1.15                                                     # largest omega_el allowed in the A_el limit, in units of the boost estimate
RESOLVED = 3.0                                                          # the elastic line counts as seen if A_el is this many errors above zero in every adopted fit
CHOSEN = ((3, 0, 0), (4, 0, 0))                                         # momenta of the step estimate that the README quotes first


def few_cases():
    """Latest exact entry per (A, L, n) with the coefficients and the elastic split."""
    out = {}; raw = {}; old = {}
    for name in ("fewbody_exact.jsonl", "elastic_shift.jsonl"):         # n = 1 cases of the step study that were not rerun here
        for line in open(os.path.join(STEP, name)):
            r = json.loads(line); old.setdefault((r["A"], r["L"]), {})[name] = r
    for (A, L), v in old.items():
        if len(v) == 2:
            raw[(A, L, 1)] = dict(A=A, L=L, n=1, q_MeV=float(2 * np.pi / L * np.sqrt(2 * 938.92 * md.T)), exact=v["fewbody_exact.jsonl"], split=v["elastic_shift.jsonl"], source="step study")
    for line in open(os.path.join(HERE, "fewbody_q.jsonl")):
        r = json.loads(line); raw[(r["A"], r["L"], r["n"])] = dict(r, source="this study")
    for r in raw.values():
        e, s = r["exact"], r["split"]; A, L = r["A"], r["L"]; dts = sorted({q["dt"] for q in e["rows"]}); ref = min(dts, key=lambda d: abs(d - 0.005))
        c = {q["tau"]: q["filtered"] / ref ** 2 for q in e["rows"] if q["dt"] == ref}; tmax = max(c, key=c.get); cmax = c[tmax]; S = e["static_strength"]; el = e["elastic_weight"]
        spread = max(abs(q["filtered"] / q["dt"] ** 2 / c[q["tau"]] - 1) for q in e["rows"] if q["tau"] >= 0.05) if len(dts) > 1 else None
        sp = {round(x["tau"], 3): x for x in s["split"]}; w1 = s["W0"] / A; rmax = max(x["inelastic"] for x in s["split"])
        out[(A, L, r["n"])] = dict(name=f"{NAMES[A]} {L}^3", A=A, L=L, n=r["n"], q_MeV=r["q_MeV"], source=r["source"], kinetic=e["kinetic"],
                                   omega_el_boost=float((1 - np.cos(2 * np.pi * r["n"] / L / A)) * (2 * md.T * A - e["kinetic"] / 3)), S=S, A_el=el, S_inel=S - el, omega_el=e["recoil_energy"], W0=s["W0"], dts=dts, dt_ref=ref,
                                   c={f"{t:g}": v for t, v in c.items()}, c0=c[0.0], c_max=cmax, tau_at_max=tmax, dt_max=float(np.sqrt(ALLOW / cmax)), dt2_spread=spread,
                                   inside={f"{d:g}": bool(cmax * d * d <= ALLOW) for d in STEPS}, C_abs_min=min(q["C_abs"] for q in e["rows"]),
                                   a_el_fixed=s["a_el_fixed_current"], a_el_current=s["a_el_current"], current_bound=s["a_el_current_bound"], current_fraction=abs(s["a_el_current"]) / s["a_el_current_bound"],
                                   a_el_over_A_el=abs(s["a_el"]) / s["A_el"], a_el_fixed_over_A_el=abs(s["a_el_fixed_current"]) / s["A_el"],
                                   j1_norm=s["j1_norm"], dw_el=s["dw_el"], dw_el_check=s["dw_el_difference"], boost=s["boost"], c_w=s["dw_el"] / s["boost"] / s["W0"],
                                   static_rotation=s["static_rotation"], static_total=s["static_total"], inelastic_static=sp[0.0]["inelastic"], inelastic_max=rmax,
                                   k_in=(rmax - sp[0.0]["inelastic"]) / (TAU_MAX * (S - el) * w1), check_split_A_el=s["A_el"], check_split_omega=s["omega_el"])
    return [out[k] for k in sorted(out)]


def calibration(few, q):
    """Few-body cases used at |q| (MeV): for each (A, L) the case at the same momentum, else its neighbours below and above."""
    use = []
    for key in sorted({(c["A"], c["L"]) for c in few}):
        mine = sorted((c for c in few if (c["A"], c["L"]) == key), key=lambda c: abs(c["q_MeV"] - q))
        if abs(mine[0]["q_MeV"] - q) < 2:
            use.append(mine[0]); continue
        lo = [c for c in mine if c["q_MeV"] < q]; hi = [c for c in mine if c["q_MeV"] > q]
        use += lo[:1] + hi[:1]
    return use


def mc_checks(mc, few):
    """Monte Carlo against the exact 4He values at each momentum along an axis (no nodes for 4He)."""
    out = []
    for L in (4, 6):
        n = mc["nuclei"].get(f"he4_L{L}")
        for d in (n["classes"] if n else []):
            v = d["vector"]; e = next((c for c in few if (c["A"], c["L"], c["n"]) == (4, L, v[0])), None) if v[1] == v[2] == 0 else None
            if e is None:
                continue
            fits = [q for q in d["fits"]["0"] if (q["first"], q["last"]) in ((0.15, 0.3), (0.2, 0.5))]; resp = (d.get("elastic_response", {}).get("0") or [None])[0]; dS = d.get("dS_dlam", {}).get("pure_20")
            row = dict(name=f"4He {L}^3", n=v[0], q_MeV=d["q_MeV"], S=dict(exact=e["S"], mc=d["S"]["forward_40"][:2]), A_el=dict(exact=e["A_el"], mc=[[q["A_el"], q["A_el_err"]] for q in fits]),
                       omega_el=dict(exact=e["omega_el"], mc=[[q["omega"], q["omega_err"]] for q in fits]), rotation=dict(exact=e["static_rotation"], mc=d["rotation"]["extrapolated"][:2]),
                       j1_norm=dict(exact=e["j1_norm"], mc=d["j1_norm"]["mixed"][:2], mc_extrapolated=d["j1_norm"]["extrapolated"][:2]))
            if dS is not None:
                row["static_fixed_current"] = dict(exact=e["static_total"] - e["static_rotation"], mc=list(dS))
            if resp is not None:
                row["a_el_fixed"] = dict(exact=e["a_el_fixed"], mc=[resp["a_el"], resp["a_el_err"]]); row["dw_el"] = dict(exact=e["dw_el"], mc=[resp["dw_el"], resp["dw_el_err"]])
            out.append(row)
    return out


def omega_boost(n, vec):
    """Estimate of the recoil energy of the elastic line: the ground state with every nucleon boosted by q/A has the energy
    E0 + sum_axes (1 - cos(q_a/A)) Thop/3 (Thop = hop part of the kinetic energy, K = 6tA - Thop). The boosted state is single valued
    on the torus only where the nucleus is small against the box, so this is an estimate and not a bound (few_cases: it fails for 3H)."""
    hop = max(v[0] for v in n["Thop"].values() if v is not None)
    return float(sum(1 - np.cos(2 * np.pi * v / n["L"] / n["A"]) for v in vec) * hop / 3)


def strengths(n, d, wins=None, c=None):
    """S, A_el and S_inel of one class of one nucleus with ranges, and what the Euclidean correlator says about the elastic line.
    The line counts as seen if a fit of the adopted windows (mixed row) has A_el above RESOLVED errors and a recoil energy below
    OMEGA_MARGIN times the boost estimate. Then A_el is the mean of the adopted fits of the three forward rows whose error is below
    2.5 times the smallest one (at n = 1 this is the rule of the step study). Else A_el is only limited: G(beta) >= A_el exp(-omega_el beta)
    at every beta, so with omega_el <= OMEGA_MARGIN times the boost estimate each point beta >= 0.3 gives a limit. The limit quoted is the
    smallest one at two standard errors, and the value used is half of it."""
    vec = tuple(d["vector"]); wins = wins or ADOPT.get(vec, ((0.3, 0.75), (0.5, 1.0))); S = d["S"]["forward_40"]; Sall = [d["S"][k][0] for k in ("mixed", "forward_20", "forward_40")]
    drift = None
    if c is not None and n.get("halves"):                                # forward-walked S before and after beta = split: the range covers both
        h = n["halves"]; drift = dict(split=h["split"], early=[h["early"]["S_forward_40"][0][c], h["early"]["S_forward_40"][1][c]], late=[h["late"]["S_forward_40"][0][c], h["late"]["S_forward_40"][1][c]],
                                      mixed_early=h["early"]["S_mixed"][0][c], mixed_late=h["late"]["S_mixed"][0][c])
        Sall += [drift["early"][0], drift["late"][0]]
    boost = omega_boost(n, vec); wb = OMEGA_MARGIN * boost; G0 = d["G"]["0"]; G40 = d["G"]["40"]
    fits = [dict(q, forward=int(l)) for l in ("0", "20", "40") for q in d["fits"][l] if (q["first"], q["last"]) in wins and q["dof"] >= 0 and not q["dropped"]]
    ok = lambda q: q["A_el"] > RESOLVED * q["A_el_err"] and q["omega"] - 2 * q["omega_err"] <= wb       # noqa: E731
    seen = any(ok(q) for q in fits if q["forward"] == 0) and all(ok(q) or q["A_el_err"] > 0.25 * q["A_el"] for q in fits if q["forward"] == 0)
    con = [dict(beta=p["beta"], value=p["value"] * float(np.exp(wb * p["beta"])), err=p["err"] * float(np.exp(wb * p["beta"]))) for p in G0 if 0.3 - 1e-9 <= p["beta"] <= 1.0 + 1e-9]
    ub = min(max(c["value"], 0.0) + 2 * c["err"] for c in con)
    out = dict(vector=list(vec), q_MeV=d["q_MeV"], S=S[0], S_err=S[1], S_mixed=d["S"]["mixed"][:2], S_forward_20=d["S"]["forward_20"][:2], S_range=[min(Sall), max(Sall)], S_drift=drift, windows=wins, elastic_fits=fits,
               elastic_line_seen=bool(seen), free_recoil=d["free_recoil"], omega_el_boost=boost, omega_el_assumed_max=wb, A_el_limit_points=con, A_el_upper=float(ub),
               omega1=d["omega1"]["mixed"][:2], G_forward_0=[[p["beta"], p["value"], p["err"]] for p in G0], G_forward_40=[[p["beta"], p["value"], p["err"]] for p in G40],
               w_eff_forward_0=[[p["beta"][0], p["beta"][1], p["value"], p["err"]] for p in d["w_eff"]["0"]])
    short = next((q for q in d["fits"]["0"] if (q["first"], q["last"]) == (0.15, 0.3)), None)      # the first window of the step study: shows the inelastic part still present there
    out["fit_0p15_0p3"] = None if short is None else [short["A_el"], short["A_el_err"], short["omega"], short["omega_err"]]
    if seen:
        good = [q for q in fits if ok(q)]; best = min(q["A_el_err"] for q in good); use = [q for q in good if q["A_el_err"] <= 2.5 * best]
        el = float(np.mean([q["A_el"] for q in use])); lo = min(q["A_el"] - q["A_el_err"] for q in use); hi = max(q["A_el"] + q["A_el_err"] for q in use)
        out.update(A_el=el, A_el_range=[max(lo, 0.0), hi], A_el_err=(hi - max(lo, 0.0)) / 2, fits_used=len(use), omega_el=float(np.mean([q["omega"] for q in use])),
                   omega_el_range=[min(q["omega"] - q["omega_err"] for q in use), max(q["omega"] + q["omega_err"] for q in use)])
    else:
        out.update(A_el=float(ub) / 2, A_el_range=[0.0, float(ub)], A_el_err=float(ub) / 2, fits_used=0, omega_el=None, omega_el_range=None)
    hi_el = out["A_el_range"][1]; lo_el = out["A_el_range"][0]
    # S and A_el from the same forward row share most of the difference between the mixed and the forward-walked estimate
    out.update(S_inel=out["S"] - out["A_el"], S_inel_range=[max(min(Sall) - hi_el, 0.0), max(Sall) - lo_el])
    out["S_inel_err"] = (out["S_inel_range"][1] - out["S_inel_range"][0]) / 2
    out.update(tolerance_over_S=TOL / out["S"], tolerance_over_S_inel=TOL / out["S_inel"] if out["S_inel"] > 0 else None, tolerance_over_A_el=TOL / out["A_el"] if out["A_el"] > 0 else None,
               tolerance_over_S_inel_range=[TOL / out["S_inel_range"][1], TOL / out["S_inel_range"][0] if out["S_inel_range"][0] > 0 else None],
               S_inel_over_tolerance=out["S_inel"] / TOL, S_over_tolerance=out["S"] / TOL)
    return out


def step_inputs(n, d, st, cal):
    """Inputs of analyze.c12_estimate for one class (same keys as c12_inputs of the step study)."""
    A, L = n["A"], n["L"]; vec = st["vector"]; W = {k: v for k, v in n["W0"].items() if v is not None}; w_all = [W[k][0] for k in ("extrapolated", "hellmann_feynman", "mixed") if k in W]
    wins = [tuple(w) for w in st["windows"]]; rows = [q for q in d["elastic_response"]["0"] if (q["first"], q["last"]) in wins] if st["elastic_line_seen"] else []
    ratio = max(c["a_el_fixed_over_A_el"] for c in cal); mean = float(np.mean([c["a_el_fixed_over_A_el"] for c in cal]))
    # without a usable fit: a_el(fixed) = -(mean few-body |a_el|/A_el) A_el, and at two standard errors the largest few-body ratio times the upper A_el
    few = [-mean * st["A_el"], max(ratio * st["A_el_range"][1] - mean * st["A_el"], 0.0) / 2]
    if rows:                                                            # the adopted window with the smaller error
        r = min(rows, key=lambda q: q["a_el_err"]); af = [r["a_el"], r["a_el_err"]]; dw = [r["dw_el"], r["dw_el_err"]]; src = f"fit window {r['first']}-{r['last']}"
        if abs(af[0]) + 2 * af[1] > 2 * ratio * st["A_el_range"][1]:    # the fit response is noisier than twice the largest few-body size of a_el
            af = few; src = "few-body ratio |a_el|/A_el (the fit response is noisier than that)"
    else:
        af = few; dw = [0.0, 0.0]; src = "few-body ratio |a_el|/A_el (no elastic fit)"
    j1 = d["j1_norm"]; rot = d["rotation"]; dS = d["dS_dlam"]
    return dict(A=A, vector=vec, q_MeV=st["q_MeV"], W0=W, W0_central=W["extrapolated"][0], W0_range=[min(w_all), max(w_all)], w1=W["extrapolated"][0] / A, S=st["S"], A_el=st["A_el"], A_el_range=st["A_el_range"],
                S_inel=st["S_inel"], S_inel_range=st["S_inel_range"], a_el_fixed=af, a_el_fixed_source=src, dw_el_fixed_node=dw, dS_dlam=list(dS["pure_20"]), dS_dlam_all={k: list(v) for k, v in dS.items()},
                rotation=rot["extrapolated"][0], rotation_all={k: v[0] for k, v in rot.items()}, j1_norm=j1["mixed"][0], j1_norm_max=max(v[0] for v in j1.values()),
                boost=float(sum(1 - np.cos(2 * np.pi * v / L / A) for v in vec)), few_body_ratio=ratio, few_body_ratio_mean=mean)


def estimate(n, d, st, few):
    cal = calibration(few, st["q_MeV"]); i = step_inputs(n, d, st, cal); e = sa.c12_estimate(i, cal)
    e["calibration"]["cases"] = [f"{c['name']} n={c['n']} ({c['q_MeV']:.0f} MeV)" for c in cal]; e["inputs"] = i
    for k in ("central", "unfavorable"):
        e[k]["inside"] = {f"{dt:g}": bool(e[k]["c_max"] * dt * dt <= ALLOW) for dt in STEPS}; e[k]["bias_at_0p005"] = e[k]["c_max"] * 0.005 ** 2
    return e


def count_line():
    """The line of the circuit count that sets the cost of the two insertions (it has no momentum in it)."""
    path = os.path.join(HERE, "..", "c12_circuit", "c12_circuit_counts.py"); out = []
    for k, line in enumerate(open(path), 1):
        if "ins = B(" in line:
            out.append(dict(file="c12_circuit/c12_circuit_counts.py", line=k, text=line.strip()))
    return out


def main():
    few = few_cases(); mc = json.load(open(os.path.join(HERE, "mc_q_summary.json"))); step = json.load(open(os.path.join(STEP, "step_result.json")))
    out = dict(allowance=ALLOW, tau_max=TAU_MAX, tolerance=TOL, few_body=few, mc_against_exact=mc_checks(mc, few))
    print(f"{'case':9s} n   q    S    A_el  S_inel w_el | c(0) c_max at  | dt_max | dt2 | a_fix a_cur frac  dw_el  c_w  k_in | inside 0.004 0.005 0.00625")
    for c in few:
        print(f"{c['name']:9s} {c['n']} {c['q_MeV']:4.0f} {c['S']:.3f} {c['A_el']:.3f} {c['S_inel']:.3f} {c['omega_el']:5.2f} | {c['c0']:4.0f} {c['c_max']:4.0f} {c['tau_at_max']:.3f} | {c['dt_max']:.4f} |"
              f" {'' if c['dt2_spread'] is None else format(c['dt2_spread'], '.3f'):>5s} | {c['a_el_fixed']:5.0f} {c['a_el_current']:5.0f} {c['current_fraction']:.2f} {c['dw_el']:6.0f} {c['c_w']:.2f} {c['k_in']:5.2f} | {' '.join(str(c['inside'][f'{d:g}'])[0] for d in STEPS)}")
    for r in out["mc_against_exact"]:
        print(f"MC check {r['name']} n={r['n']} ({r['q_MeV']:.0f} MeV): S {r['S']['mc'][0]:.4f}({r['S']['mc'][1]:.4f}) exact {r['S']['exact']:.4f} | A_el", " ".join(f"{a:.3f}({b:.3f})" for a, b in r["A_el"]["mc"]),
              f"exact {r['A_el']['exact']:.3f} | omega_el", " ".join(f"{a:.2f}({b:.2f})" for a, b in r["omega_el"]["mc"]), f"exact {r['omega_el']['exact']:.2f} | rotation {r['rotation']['mc'][0]:.1f} exact {r['rotation']['exact']:.1f}"
              f" | j1 {r['j1_norm']['mc'][0]:.1f} exact {r['j1_norm']['exact']:.1f}", {k: r[k] for k in ("static_fixed_current", "a_el_fixed", "dw_el") if k in r})
    ci = step["c12_inputs"]; old_mc = json.load(open(os.path.join(STEP, "mc_summary.json")))["nuclei"]["c12ref"]
    out["step_study"] = dict(c12=dict(E_FN=ci["E_FN"], W0=ci["W0_central"], rotation=ci["rotation"], j1_norm=ci["j1_norm"], omega_el=ci["omega_el"], S_mixed=old_mc["S"]["mixed"][:2],
                                      a_el_fixed=ci["a_el_fixed"], dS_dlam=ci["dS_dlam"], S=step["c12_inputs"]["S"], S_err=step["c12_inputs"]["S_err"], A_el=step["c12_inputs"]["A_el"], A_el_range=step["c12_inputs"]["A_el_range"], S_inel=step["c12_inputs"]["S_inel"],
                                      S_inel_range=step["c12_inputs"]["S_inel_range"], c_max_central=step["c12"]["central"]["c_max"], c_max_unfavorable=step["c12"]["unfavorable"]["c_max"]),
                             dt=dict(central=step["dt"]["central"], unfavorable=step["dt"]["unfavorable"], favorable=step["dt"]["favorable"]),
                             boxes=[dict(name=c["name"], A=c["A"], L=c["L"], q_MeV=float(2 * np.pi / c["L"] * np.sqrt(2 * 938.92 * md.T)), S=c["S"], A_el=c["A_el"], c_max=c["c_max"], dt_max=float(np.sqrt(ALLOW / c["c_max"])))
                                    for c in step["cases"] if c["group"] == "box"])
    n = mc["nuclei"].get("c12ref")
    if n is not None:
        rows = [strengths(n, d, c=c) for c, d in enumerate(n["classes"])]
        out["c12"] = dict(E_FN=n["E_FN"][:2], halves=n.get("halves"), blocking=n.get("blocking"), W0={k: v[:2] for k, v in n["W0"].items() if v}, Thop={k: v[:2] for k, v in n["Thop"].items() if v}, runs=n["runs"], momenta=rows)
        print(f"12C E_FN {n['E_FN'][0]:.2f}({n['E_FN'][1]:.2f}) W0", {k: round(v[0]) for k, v in n["W0"].items() if v})
        print(f"{'q':10s} MeV    S           A_el (range)          S_inel (range)        omega_el  line | tol/S tol/S_inel | omega1")
        for r in rows:
            print(f"{str(tuple(r['vector'])):10s} {r['q_MeV']:4.0f} {r['S']:.4f}({r['S_err']:.4f}) {r['A_el']:.4f} ({r['A_el_range'][0]:.4f}-{r['A_el_range'][1]:.4f}) {r['S_inel']:.4f} ({r['S_inel_range'][0]:.4f}-{r['S_inel_range'][1]:.4f})"
                  f" {r['omega_el'] or float('nan'):.2f} boost {r['omega_el_boost']:.2f} {'seen' if r['elastic_line_seen'] else 'none'} upper {r['A_el_upper']:.3f} | {r['tolerance_over_S']:.3f} {r['tolerance_over_S_inel'] or float('nan'):.3f} | {r['omega1'][0]:.1f}"
                  f" | limit points: " + " ".join(f"{c['beta']:g}:{c['value']:.3f}({c['err']:.3f})" for c in r["A_el_limit_points"]))
        if "dS_dlam" in n["classes"][0]:
            out["c12_step"] = {}
            for d, st in zip(n["classes"], rows):
                e = estimate(n, d, st, few); key = "".join(map(str, st["vector"])); out["c12_step"][key] = e
                for k in ("central", "unfavorable"):
                    p = e[k]
                    print(f"12C {key} {st['q_MeV']:.0f} MeV {k:12s} E_static {p['E_static']:.1f} (current {p['current_part']:.1f}) dw_el {p['dw_el']:.0f} shift {p['elastic_shift']:.1f} I_static {p['I_static']:.1f} k_in {p['k_in']:.2f}"
                          f" growth {p['inelastic_growth']:.1f} c_max {p['c_max']:.1f} dt_max {p['dt_max']:.4f} inside {p['inside']}")
                i = e["inputs"]; print("    inputs: a_el fixed", [round(x, 1) for x in i["a_el_fixed"]], f"({i['a_el_fixed_source']})", "dS/dlam", {k: [round(x, 1) for x in v] for k, v in i["dS_dlam_all"].items()},
                                       "rotation", round(i["rotation"], 1), "j1", round(i["j1_norm"], 1), "calibration", e["calibration"]["cases"])
            out["chosen"] = ["".join(map(str, v)) for v in CHOSEN]
        # the same estimate from Monte Carlo inputs for 4He, against the exact c_max at the same momentum
        out["estimate_check"] = []
        for L in (4, 6):
            h = mc["nuclei"].get(f"he4_L{L}")
            if h is None or "dS_dlam" not in h["classes"][0]:
                continue
            for d in h["classes"]:
                v = d["vector"]; ex = next((c for c in few if (c["A"], c["L"], c["n"]) == (4, L, v[0])), None) if v[1] == v[2] == 0 else None
                if ex is None:
                    continue
                hs = strengths(h, d, ((0.15, 0.3), (0.2, 0.5)))                         # short windows: the 4He line dies fast (large recoil energy)
                e = estimate(h, d, hs, few); out["estimate_check"].append(dict(name=f"4He {L}^3", n=v[0], q_MeV=d["q_MeV"], exact_c_max=ex["c_max"], central=e["central"]["c_max"], unfavorable=e["unfavorable"]["c_max"], inputs=e["inputs"]))
                print(f"estimate check 4He {L}^3 n={v[0]} ({d['q_MeV']:.0f} MeV): exact c_max {ex['c_max']:.0f}, estimate central {e['central']['c_max']:.0f} unfavorable {e['unfavorable']['c_max']:.0f}")
    out["count"] = dict(depends_on_q=False, lines=count_line())
    json.dump(out, open(os.path.join(HERE, "momentum_result.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
