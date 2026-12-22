"""Full pf, 48Ca -> 48Ti: what the GXPF1A interaction would cost against KB3G, which the model uses.

Card R4-ch03-N05, 2026-12-21. The paper prints "in full pf the GXPF1A interaction costs 2% more per shot and
1.4 times the projection shots" (app11:148). This script computes both numbers from stored runs and writes them
to gxpf1a_vs_kb3g_pf.json. reproduce.sh runs it after the gap runs.

Inputs, all stored in the repository:
  gap_{kb3g,gxpf1a}_pf_{48Ca,48Ti}_J0.0.json   0+ spectra from run_gaps.py (exact M-scheme Lanczos)
  ../kb3g/lam_{kb3g,gxpf1a}_pf.json            lambda/|M| of the two-body operator from kb3g_lam.py

Two numbers are formed.
  per shot:  the T count of the two projections, 48Ca and 48Ti, each at its own 0+ gap. The model function
             simplified_0nubb gives it for KB3G. The same function is called with the GXPF1A gaps in place.
             The ratio follows the sum 1/Delta_Ca + 1/Delta_Ti up to the rotation synthesis, which is refit.
  shots:     the projection readout needs (lambda/|M|)^2 / (4 eps^2) shots, so the ratio is the square of the
             ratio of lambda/|M|.

Usage: python3 gxpf1a_vs_kb3g_pf.py
"""
import dataclasses
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
from estimates import ch03_mu2e_0nubb as ch3  # noqa: E402

OUT = HERE / "gxpf1a_vs_kb3g_pf.json"


def gap(snt, nuc):
    d = json.loads((HERE / f"gap_{snt}_pf_{nuc}_J0.0.json").read_text())
    assert all(abs(j) < 1e-6 for j in d["J"]), d["J"]
    return d["E"][1] - d["E"][0], d["dim"]


def lam(snt):
    return json.loads((HERE.parent / "kb3g" / f"lam_{snt}_pf.json").read_text())


def compute():
    a = ch3.Assumptions()
    g = {snt: {nuc: gap(snt, nuc) for nuc in ("48Ca", "48Ti")} for snt in ("kb3g", "gxpf1a")}
    inv = {snt: sum(1.0 / g[snt][nuc][0] for nuc in ("48Ca", "48Ti")) for snt in g}
    lm = {snt: lam(snt) for snt in g}
    # the model holds the KB3G values
    assert abs(g["kb3g"]["48Ca"][0] - a.gap_0plus_pf_ca48_mev.value) < 1e-5
    assert abs(g["kb3g"]["48Ti"][0] - a.gap_0plus_pf_ti48_mev.value) < 1e-5
    assert abs(abs(lm["kb3g"]["lam_over_M"]) - a.lam_over_m_pf.value) < 1e-2
    rep = dataclasses.replace
    a_gx = rep(a,
               gap_0plus_pf_ca48_mev=rep(a.gap_0plus_pf_ca48_mev, value=round(g["gxpf1a"]["48Ca"][0], 6)),
               gap_0plus_pf_ti48_mev=rep(a.gap_0plus_pf_ti48_mev, value=round(g["gxpf1a"]["48Ti"][0], 6)),
               lam_over_m_pf=rep(a.lam_over_m_pf, value=round(abs(lm["gxpf1a"]["lam_over_M"]), 4)))
    kb = ch3.simplified_0nubb(a)["pf_projection_0plus"]
    gx = ch3.simplified_0nubb(a_gx)["pf_projection_0plus"]
    t_ratio = tuple(x / y for x, y in zip(gx["t"], kb["t"]))
    shots_ratio = gx["shots_lower_bound"][0] / kb["shots_lower_bound"][0]
    lam_ratio = abs(lm["gxpf1a"]["lam_over_M"]) / abs(lm["kb3g"]["lam_over_M"])
    return {
        "card": "R4-ch03-N05", "date": "2026-12-21",
        "what": "48Ca -> 48Ti in full pf. GXPF1A against KB3G, the interaction the model uses.",
        "gap_0plus_mev": {snt: {nuc: g[snt][nuc][0] for nuc in g[snt]} for snt in g},
        "m_scheme_dim": {nuc: g["kb3g"][nuc][1] for nuc in ("48Ca", "48Ti")},
        "inverse_gap_sum_per_mev": inv,
        "inverse_gap_sum_ratio_gxpf1a_over_kb3g": inv["gxpf1a"] / inv["kb3g"],
        "t_per_shot_two_projections": {"kb3g": list(kb["t"]), "gxpf1a": list(gx["t"])},
        "t_per_shot_ratio_gxpf1a_over_kb3g": list(t_ratio),
        "lam_over_m": {snt: abs(lm[snt]["lam_over_M"]) for snt in lm},
        "lam_over_m_ratio_gxpf1a_over_kb3g": lam_ratio,
        "projection_shots_lower_bound": {"kb3g": kb["shots_lower_bound"][0], "gxpf1a": gx["shots_lower_bound"][0]},
        "projection_shots_ratio_gxpf1a_over_kb3g": shots_ratio,
        "printed": {"per_shot_percent_more": round(100 * (max(t_ratio) - 1)),
                    "projection_shots_times": round(shots_ratio, 1),
                    "paper": "app11:148 'the GXPF1A interaction costs 2% more per shot and 1.4x the projection shots'"},
        "inputs": [f"gap_{snt}_pf_{nuc}_J0.0.json" for snt in ("kb3g", "gxpf1a") for nuc in ("48Ca", "48Ti")]
                  + ["../kb3g/lam_kb3g_pf.json", "../kb3g/lam_gxpf1a_pf.json"],
    }


if __name__ == "__main__":
    out = compute()
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    print(f"GXPF1A / KB3G in full pf: 1/Delta sum {out['inverse_gap_sum_ratio_gxpf1a_over_kb3g']:.4f}, "
          f"T per shot {out['t_per_shot_ratio_gxpf1a_over_kb3g'][0]:.4f}-{out['t_per_shot_ratio_gxpf1a_over_kb3g'][1]:.4f}, "
          f"projection shots {out['projection_shots_ratio_gxpf1a_over_kb3g']:.3f}")
    print("wrote", OUT.name)
