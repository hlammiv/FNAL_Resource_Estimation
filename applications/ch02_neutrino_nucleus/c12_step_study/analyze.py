"""Put the exact runs and the Monte Carlo inputs together and write step_result.json.

Reads fewbody_exact.jsonl, boxes_exact.jsonl (latest entry of each case), elastic_shift.jsonl and mc_summary.json.

Notation. c(tau) = (filtered bias)/dt^2 in MeV^2, the bias being |C_dt(tau) - C(tau)| for the current J = (1/Z) sum_p exp(i q x_p),
so that C(0) is the static strength S <= 1 and the allowance 0.0073 is an absolute number on that scale. c_max is the largest c on the
grid tau <= TAU_MAX and dt_max = sqrt(allowance/c_max).

12C. With C(tau) = sum_m A_m exp(-i omega_m tau) the bias per dt^2 is D(tau) = sum_m (a_m - i tau A_m dw_m) exp(-i omega_m tau)
(elastic_shift.py). The estimate adds magnitudes, so it leans high:
    c(tau) = sqrt(E_static^2 + (tau A_el dw_el)^2) + I_static + tau S_inel k_in w1
    E_static  |a_el|: change of the elastic strength. Fixed-current part from the fixed-node runs at +-lam, current part bounded by
              2 sqrt(A_el) |j1 psi| (j1_norm of the runs), central value scaled by the fraction of that bound seen in 3H and 4He.
    dw_el     change of the recoil energy per dt^2. Central: c_w (1 - cos(q/A)) <W_a> with c_w from 3H and 4He (the boost per nucleon is q/A).
              Unfavorable: the larger of the largest c_w and the fixed-node response at two standard errors.
    I_static  |a_inel|: change of the inelastic strength, |dS/dlam - a_el(fixed)| + |rotation term|, plus the bound of the current part at the unfavorable end.
    k_in      growth of the inelastic part of the exact 3H and 4He bias in units of tau S_inel w1, w1 = <W_a>/A.
Usage: analyze.py    (writes step_result.json and prints the tables)
"""
import json
import os
import numpy as np
import model as md
TAU_MAX = 0.2                                                           # largest time of the chapter grid, MeV^-1
ALLOW = md.ALLOWANCE
NAMES = {(3, 1): "3H", (4, 2): "4He"}
GRID = (0.003, 0.004, 0.005, 0.006, 0.007, 0.008)


def latest(fname):
    out = {}
    path = os.path.join(md.HERE, fname)
    if not os.path.exists(path):
        return out
    for line in open(path):
        r = json.loads(line); key = (r["A"], r["L"], tuple(r.get("protons", ())), tuple(r.get("neutrons", ())), r.get("layout", "relative"))
        out[key] = r
    return out


def coefficient(r, tau, dt, which="filtered"):
    x = [q for q in r["rows"] if abs(q["tau"] - tau) < 1e-9 and q["dt"] == dt]
    return x[0][which] / dt ** 2 if x else None


def case(r, group):
    A, L, Z = r["A"], r["L"], r["Z"]; dts = sorted({q["dt"] for q in r["rows"]}); taus = sorted({q["tau"] for q in r["rows"]}); small = dts[0]
    ref = min(dts, key=lambda d: abs(d - 0.005))                         # coefficients are quoted at the step nearest 0.005
    S = r["static_strength"]; el = r["elastic_weight"]; W0 = r["W"]["ground_full"]; w1 = W0 / A
    c = {f"{t:g}": coefficient(r, t, ref) for t in taus}; c0 = c["0"]; cmax = max(v for v in c.values()); c02 = c[f"{TAU_MAX:g}"]
    full = [d for d in dts if coefficient(r, TAU_MAX, d) is not None]
    spread = max(abs(coefficient(r, t, d) / coefficient(r, t, small) - 1) for d in full for t in (0.1, 0.2)) if len(full) > 1 else None
    name = NAMES.get((A, Z), f"A={A} ({','.join(map(str, r['protons']))}|{','.join(map(str, r['neutrons']))})" if "protons" in r else f"A={A}")
    worst = {d: max(q["filtered"] for q in r["rows"] if q["dt"] == d) for d in full}
    return dict(name=f"{name} {L}^3", group=group, A=A, Z=Z, L=L, layout=r.get("layout", "relative"), E0=r["E0"], gap=r["gap"], S=S, A_el=el, S_inel=S - el,
                recoil=r["recoil_energy"], W0=W0, w1=w1, dts=dts, dt_ref=ref, c=c, c0=c0, c_max=cmax, c_tau_max=c02,
                chapter=coefficient(r, TAU_MAX, ref, "chapter"), shifted=coefficient(r, TAU_MAX, ref, "shifted"),
                dt2_spread=spread, energy_shift_ratio=[q["E0_shift"] / q["first_order_shift"] for q in r["rows"] if q["tau"] == 0 and q["dt"] == ref][0],
                dt_max=float(np.sqrt(ALLOW / cmax)), largest_computed_dt_inside=max([d for d in full if worst[d] <= ALLOW], default=None),
                smallest_computed_dt_outside=min([d for d in full if worst[d] > ALLOW], default=None),
                moment=r["W"]["moment"], moment_slope=r["W"]["moment"] * S, mean_growth=(c02 - c0) / TAU_MAX,
                static_rotation=r["W"].get("static_rotation"), ground_rms=r["W"].get("ground_rms"))


def first(q):
    return None if q is None else q[0]


def splits():
    """Elastic and inelastic parts of the exact few-body bias (elastic_shift.jsonl, latest entry per case)."""
    path = os.path.join(md.HERE, "elastic_shift.jsonl"); out = {}
    if not os.path.exists(path):
        return []
    for line in open(path):
        r = json.loads(line); sp = {round(x["tau"], 3): x for x in r["split"]}; w1 = r["W0"] / r["A"]; rmax = max(x["inelastic"] for x in r["split"])
        out[(r["A"], r["L"])] = dict(name=f"{NAMES[(r['A'], 1 if r['A'] == 3 else 2)]} {r['L']}^3", A=r["A"], L=r["L"], omega_el=r["omega_el"], free_recoil=2 * md.T * (1 - np.cos(2 * np.pi / r["L"])) / r["A"],
                                    A_el=r["A_el"], S_inel=r["S_inel"], W0=r["W0"], a_el_fixed=r["a_el_fixed_current"], a_el_current=r["a_el_current"],
                                    current_bound=r["a_el_current_bound"], current_fraction=abs(r["a_el_current"]) / r["a_el_current_bound"], j1_norm=r["j1_norm"],
                                    dw_el=r["dw_el"], dw_el_check=r["dw_el_difference"], boost=r["boost"], c_w=r["dw_el"] / r["boost"] / r["W0"],
                                    total=sp[TAU_MAX]["total"], elastic=sp[TAU_MAX]["elastic"], inelastic=sp[TAU_MAX]["inelastic"], inelastic_static=sp[0.0]["inelastic"],
                                    inelastic_max=rmax, k_in=(rmax - sp[0.0]["inelastic"]) / (TAU_MAX * r["S_inel"] * w1),
                                    closure=(sp[TAU_MAX]["elastic"] + sp[TAU_MAX]["inelastic"]) / sp[TAU_MAX]["total"],
                                    closure_max=max((x["elastic"] + x["inelastic"]) / max(x["total"], 1e-12) for x in r["split"] if x["tau"] >= 0.05),
                                    static_rotation=r.get("static_rotation"), static_total=r.get("static_total"))
    return [out[k] for k in sorted(out)]


def mc_checks(mc, cases, sp):
    """Monte Carlo against exact values for 4He (no nodes, so the projection is exact)."""
    out = []
    for c in cases:
        n = mc["nuclei"].get(f"he4_L{c['L']}")
        if n is None or (c["A"], c["Z"]) != (4, 2) or c["group"] != "few-body":
            continue
        e = next((x for x in sp if (x["A"], x["L"]) == (4, c["L"])), None); fit = (n["elastic_fit"].get("20") or n["elastic_fit"].get("0") or [None])[-1]
        resp = (n.get("elastic_response", {}).get("0") or [None])[0]; dS = n.get("dS_dlam", {})      # the same row as used for 12C
        row = dict(name=c["name"], E=dict(exact=c["E0"], mc=n["E_FN"][:2]), W0=dict(exact=c["W0"], extrapolated=first(n["W0"]["extrapolated"]), err=n["W0"]["extrapolated"][1],
                                                                                    hellmann_feynman=n["W0"].get("hellmann_feynman")),
                   S=dict(exact=c["S"], mc=n["S"]["forward"]["40"][:2]), rotation=dict(exact=None if e is None else e["static_rotation"], mc=n["dS_U"]["extrapolated"][:2]),
                   static_fixed_current=dict(exact=None if e is None or e["static_rotation"] is None else e["static_total"] - e["static_rotation"], mc=dS.get("pure_40") or dS.get("pure_20")),
                   A_el=dict(exact=c["A_el"], mc=None if fit is None else [fit["A_el"], fit["A_el_err"]]), omega_el=dict(exact=c["recoil"], mc=None if fit is None else [fit["omega"], fit["omega_err"]]),
                   moment=dict(exact=c["moment"], vmc=first(n["moment"]["vmc"]), mixed=first(n["moment"]["mixed"]), extrapolated=first(n["moment"]["extrapolated"])))
        if e is not None:
            row["j1_norm"] = dict(exact=e["j1_norm"], mc=first(n["j1_norm"]["extrapolated"]))
            if resp is not None:
                row["a_el_fixed"] = dict(exact=e["a_el_fixed"], mc=[resp["a_el"], resp["a_el_err"]]); row["dw_el"] = dict(exact=e["dw_el"], mc=[resp["dw_el"], resp["dw_el_err"]])
        out.append(row)
    return out


def c12_inputs(mc, tag="c12ref"):
    """12C inputs from mc_summary.json, each with the spread used for the range."""
    n = mc["nuclei"][tag]; A = n["A"]; W = {k: v for k, v in n["W0"].items() if v is not None}
    w_c = W["extrapolated"][0]; w_all = [W[k][0] for k in ("extrapolated", "hellmann_feynman", "mixed") if k in W]
    Sf = {k: v for k, v in n["S"]["forward"].items() if v is not None}; S_c = Sf["40"]; S_all = [v[0] for v in Sf.values()]
    fits = [q for l in ("0", "20", "40") for q in n["elastic_fit"].get(l, [])]
    el_c = float(np.mean([q["A_el"] for q in fits])); el_lo = min(q["A_el"] - q["A_el_err"] for q in fits); el_hi = max(q["A_el"] + q["A_el_err"] for q in fits)
    resp = n.get("elastic_response", {}).get("0", [None])[0]; dS = n.get("dS_dlam", {}); dSp = dS.get("pure_20") or dS.get("mixed")
    rot = n["dS_U"]; j1 = n["j1_norm"]
    return dict(tag=tag, A=A, runs=n["runs"], E_FN=n["E_FN"][:2], W0=W, W0_central=w_c, W0_range=[min(w_all), max(w_all)], w1=w_c / A,
                S=S_c[0], S_err=S_c[1], S_range=[min(S_all), max(S_all)], A_el=el_c, A_el_range=[el_lo, el_hi], elastic_fits=fits,
                omega_el=float(np.mean([q["omega"] for q in fits])), free_recoil=n["recoil"],
                S_inel=S_c[0] - el_c, S_inel_range=[max(min(S_all) - el_hi, 0.0), max(S_all) - el_lo],
                a_el_fixed=None if resp is None else [resp["a_el"], resp["a_el_err"]], dw_el_fixed_node=None if resp is None else [resp["dw_el"], resp["dw_el_err"]],
                dS_dlam=dSp, dS_dlam_all=dS, rotation=rot["extrapolated"][0], rotation_all={k: first(v) for k, v in rot.items()},
                j1_norm=j1["mixed"][0], j1_norm_max=max(first(v) for v in j1.values()), boost=float(1 - np.cos(2 * np.pi / n["L"] / A)),
                moment=n["moment"], moment_a=n["moment_a"], W_rms=n["W_rms"])


def c12_estimate(i, sp):
    """Central and unfavorable 12C coefficient from the terms of the module docstring."""
    frac = [x["current_fraction"] for x in sp]; cw = [x["c_w"] for x in sp]; kin = [x["k_in"] for x in sp]; out = {}
    af, afe = i["a_el_fixed"]; ds, dse = i["dS_dlam"][:2]; B = 2 * np.sqrt(i["A_el"]); dwf, dwfe = i["dw_el_fixed_node"]
    for name in ("central", "unfavorable"):
        u = name == "unfavorable"; A_el = i["A_el_range"][1] if u else i["A_el"]; S_in = i["S_inel_range"][1] if u else i["S_inel"]; W0 = max(i["W0_range"]) if u else i["W0_central"]
        cur = B * i["j1_norm_max"] if u else float(np.mean(frac)) * B * i["j1_norm"]
        e_static = abs(af) + (2 * afe if u else 0.0) + cur
        dw = max(max(cw) * i["boost"] * W0, abs(dwf) + 2 * dwfe) if u else float(np.mean(cw)) * i["boost"] * W0
        i_static = abs(ds - af) + abs(i["rotation"]) + ((2 * float(np.hypot(dse, afe)) + B * i["j1_norm_max"]) if u else 0.0)
        k = max(kin) if u else float(np.mean(kin)); rate = S_in * k * W0 / i["A"]
        c = lambda t: float(np.hypot(e_static, t * A_el * dw) + i_static + t * rate)      # noqa: E731
        out[name] = dict(E_static=e_static, current_part=cur, dw_el=dw, elastic_shift=TAU_MAX * A_el * dw, elastic=float(np.hypot(e_static, TAU_MAX * A_el * dw)),
                         I_static=i_static, k_in=k, inelastic_growth=TAU_MAX * rate, c_max=c(TAU_MAX), dt_max=float(np.sqrt(ALLOW / c(TAU_MAX))),
                         c={f"{t:g}": c(t) for t in (0.0, 0.05, 0.1, 0.2)}, bias={f"{dt:g}": {f"{t:g}": dt ** 2 * c(t) for t in (0.05, 0.1, 0.2)} for dt in GRID})
    out["calibration"] = dict(current_fraction=frac, c_w=cw, k_in=kin, cases=[x["name"] for x in sp])
    return out


def main():
    few = [case(r, "few-body") for r in latest("fewbody_exact.jsonl").values()]
    box = [case(r, "box") for r in latest("boxes_exact.jsonl").values()]
    cases = sorted(few, key=lambda c: (c["A"], c["L"])) + sorted(box, key=lambda c: (c["L"], c["A"]))
    out = dict(allowance=ALLOW, tau_max=TAU_MAX, cases=cases)
    print(f"{'case':22s} {'E0':>8s} {'gap':>6s} {'S':>6s} {'A_el':>6s} {'S_inel':>6s} {'W0':>7s} | c(0) c(.05) c(.1) c(.2) c_max | {'dt_max':>6s} | chap shifted | dt2 spread | moment*S vs (c(.2)-c(0))/.2")
    for c in cases:
        f = lambda t: f"{c['c'].get(t, float('nan')):6.1f}"            # noqa: E731
        print(f"{c['name']:22s} {c['E0']:8.2f} {c['gap']:6.2f} {c['S']:6.3f} {c['A_el']:6.3f} {c['S_inel']:6.3f} {c['W0']:7.0f} | {f('0')} {f('0.05')} {f('0.1')} {f('0.2')} {c['c_max']:6.1f} |"
              f" {c['dt_max']:.4f} | {c['chapter']:6.0f} {c['shifted']:6.0f} | {'' if c['dt2_spread'] is None else format(c['dt2_spread'], '.3f'):>6s} |"
              f" {c['moment_slope']:8.0f} {c['mean_growth']:8.0f} | in {c['largest_computed_dt_inside']} out {c['smallest_computed_dt_outside']}")
    worst = max(cases, key=lambda c: c["c_max"])
    out["exact_summary"] = dict(smallest_dt_max=worst["dt_max"], smallest_dt_max_case=worst["name"], largest_c_max=worst["c_max"],
                                all_inside_at_0p005=all(c["c_max"] * 0.005 ** 2 <= ALLOW for c in cases),
                                outside_at_0p00625=[c["name"] for c in cases if c["c_max"] * 0.00625 ** 2 > ALLOW],
                                dt_max={c["name"]: c["dt_max"] for c in cases})
    sp = splits(); out["elastic_split"] = sp
    for x in sp:
        print(f"split {x['name']:9s} omega_el {x['omega_el']:.3f} (free {x['free_recoil']:.3f}) a_el fixed {x['a_el_fixed']:7.1f} current {x['a_el_current']:6.1f} (bound {x['current_bound']:.1f}, fraction {x['current_fraction']:.2f})"
              f" dw_el {x['dw_el']:6.1f} c_w {x['c_w']:.2f} | at {TAU_MAX}: total {x['total']:.1f} elastic {x['elastic']:.1f} inelastic {x['inelastic']:.1f} (static {x['inelastic_static']:.1f}) k_in {x['k_in']:.2f} closure {x['closure']:.2f}")
    mcf = os.path.join(md.HERE, "mc_summary.json")
    if os.path.exists(mcf) and sp:
        mc = json.load(open(mcf)); out["mc_against_exact"] = mc_checks(mc, cases, sp)
        for r in out["mc_against_exact"]:
            print("MC check", r["name"], {k: v for k, v in r.items() if k != "name"})
        out["mc_other"] = {t: dict(E_FN=n["E_FN"][:2], W0={k: v[:2] for k, v in n["W0"].items() if v}, S=n["S"]["forward"].get("40", [None])[:2] if n["S"]["forward"].get("40") else None,
                                   elastic_fit=n["elastic_fit"], rotation=n["dS_U"]["extrapolated"][:2], j1_norm=first(n["j1_norm"]["mixed"]), runs=n["runs"]) for t, n in mc["nuclei"].items()}
        out["estimate_check"] = {}                                      # the same estimate from Monte Carlo inputs for 4He, against the exact c_max where there is one
        for L in (4, 6, 8):
            if f"he4_L{L}" in mc["nuclei"] and "elastic_response" in mc["nuclei"][f"he4_L{L}"]:
                ih = c12_inputs(mc, f"he4_L{L}"); eh = c12_estimate(ih, sp); ex = next((c["c_max"] for c in cases if (c["A"], c["Z"], c["L"], c["group"]) == (4, 2, L, "few-body")), None)
                out["estimate_check"][f"4He {L}^3"] = dict(exact_c_max=ex, central=eh["central"], unfavorable=eh["unfavorable"],
                                                           inputs={k: ih[k] for k in ("E_FN", "W0_central", "S", "A_el", "S_inel", "a_el_fixed", "dw_el_fixed_node", "dS_dlam", "rotation", "j1_norm", "omega_el", "free_recoil")})
                print(f"estimate check 4He {L}^3: exact c_max {ex}, estimate central {eh['central']['c_max']:.0f} unfavorable {eh['unfavorable']['c_max']:.0f}",
                      {k: (round(v, 1) if isinstance(v, float) else v) for k, v in eh["central"].items() if k in ("E_static", "elastic_shift", "I_static", "inelastic_growth")})
        inp = c12_inputs(mc); out["c12_inputs"] = inp
        if inp["a_el_fixed"] is not None:
            est = c12_estimate(inp, sp); out["c12"] = est
            for nme in ("central", "unfavorable"):
                p = est[nme]
                print(f"12C {nme:12s} E_static {p['E_static']:.1f} (current {p['current_part']:.1f}) dw_el {p['dw_el']:.0f} shift {p['elastic_shift']:.1f} elastic {p['elastic']:.1f} I_static {p['I_static']:.1f} growth {p['inelastic_growth']:.1f}"
                      f" c_max {p['c_max']:.1f} dt_max {p['dt_max']:.4f}")
            # the connected first moment at A = 12 (not a predictor, kept for the record) and the Cauchy-Schwarz size of the static change
            out["c12_first_moment"] = {k: (None if v is None else dict(value=v[0], err=v[1])) for k, v in inp["moment"].items()}
            out["c12_first_moment_a_part"] = {k: (None if v is None else dict(value=v[0], err=v[1])) for k, v in inp["moment_a"].items()}
            rms = first(inp["W_rms"]["vmc"]); gap = 7.5
            he = [c for c in cases if (c["A"], c["Z"], c["group"]) == (4, 2, "few-body") and c["ground_rms"]]
            out["c12_loose_bound"] = dict(W_rms_vmc=rms, gap=gap, static=2 * np.sqrt(inp["S"]) * rms / gap, dt=float(np.sqrt(ALLOW / (2 * np.sqrt(inp["S"]) * rms / gap))),
                                          same_expression_over_exact_static={c["name"]: 2 * np.sqrt(c["S"]) * c["ground_rms"] / c["gap"] / c["c0"] for c in he},
                                          note="2 sqrt(S) |(W_a - <W_a>) psi| / gap with the variational rms and the central gap of the target study. Not a strict bound (trial state).")
            cen, unf = est["central"], est["unfavorable"]
            central = 0.005 if out["exact_summary"]["all_inside_at_0p005"] and unf["c_max"] * 0.005 ** 2 <= ALLOW else 0.004
            favorable = 0.00625 if unf["c_max"] * 0.00625 ** 2 <= ALLOW else (0.00625 if cen["c_max"] * 0.00625 ** 2 <= ALLOW else central)
            m = dict(central_vs_12C_central=ALLOW / (cen["c_max"] * central ** 2), central_vs_12C_unfavorable=ALLOW / (unf["c_max"] * central ** 2),
                     unfavorable_step_allows_c=ALLOW / 0.004 ** 2, unfavorable_vs_largest_exact=ALLOW / 0.004 ** 2 / worst["c_max"], unfavorable_vs_12C_unfavorable=ALLOW / 0.004 ** 2 / unf["c_max"],
                     favorable_vs_12C_unfavorable=ALLOW / (unf["c_max"] * favorable ** 2), favorable_vs_12C_central=ALLOW / (cen["c_max"] * favorable ** 2))
            out["dt"] = dict(central=central, unfavorable=0.004, favorable=favorable, margin=m,
                             basis=dict(central=f"computed for A = 3 to 10: every exact case is inside the allowance at {central} for all tau <= {TAU_MAX}. estimated for 12C: "
                                                f"inside by a factor {m['central_vs_12C_central']:.1f} (central estimate) and {m['central_vs_12C_unfavorable']:.1f} (unfavorable estimate)",
                                        unfavorable=f"estimated: allows a coefficient of {m['unfavorable_step_allows_c']:.0f} MeV^2, {m['unfavorable_vs_largest_exact']:.1f} times the largest exact one "
                                                    f"and {m['unfavorable_vs_12C_unfavorable']:.1f} times the unfavorable 12C estimate",
                                        favorable=f"estimated: the largest step at which the dt^2 law was computed. The 12C estimate is inside by a factor {m['favorable_vs_12C_central']:.1f} (central) "
                                                  f"and {m['favorable_vs_12C_unfavorable']:.1f} (unfavorable). Outside (computed): " + ", ".join(out["exact_summary"]["outside_at_0p00625"])))
            print("dt:", {k: v for k, v in out["dt"].items() if k != "basis"})
    json.dump(out, open(os.path.join(md.HERE, "step_result.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
