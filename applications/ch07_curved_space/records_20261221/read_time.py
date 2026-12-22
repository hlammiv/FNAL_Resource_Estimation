"""Which observable still changes late in the 2033 run (card R4-ch07-S02, 2026-12-21).

The 2033 run reads at m_phi t = 1000, which is T_phys = 10/H_inf. This script collects what the stored runs say
about a read at an earlier time.

Part 1 reads the stored exact runs of the reduced instance, ../calibration_20261004/exact_chi_*.json (ring of three
sites, K = 16, comoving register, m_phi dt = 0.05 and 0.0125). It prints the fermion shell k1, the fermion k = 0
shell, the scalar shell and the condensate mean at m_phi t = 100, 200, 400, 700, 1000, each with its change against
the value at 1000. Nothing is rerun for part 1.

Part 2 runs the mean-field proxy of the 5^3 instance, estimates.ch07_curved_space.verlet_proxy, to the same five
read times at m_phi dt = 0.05. The proxy has a classical condensate with linear fluctuations and no back-reaction,
so part 2 is a check on the trend of part 1 and not a second measurement. It takes about a minute on one core.

Run from this folder:  python3 read_time.py > read_time.txt   (also writes read_time.json)
"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))   # repository root
from estimates import ch07_curved_space as c   # noqa: E402

CAL = HERE.parent / "calibration_20261004"
SETS = [(1.0, 1.0), (3.0, 0.5), (1.0, 2.0)]
T = (100.0, 200.0, 400.0, 700.0, 1000.0)
out = dict(card="R4-ch07-S02", date="2026-12-21", read_times=list(T), exact_ring={}, proxy_5cubed={})

print("== part 1: exact reduced instance, comoving register (stored runs of 2026-10-04)")
a_of = lambda t: (1 + 1.5 * 0.01 * t) ** (2 / 3)
print(f"  a = 1.8 at m_phi t = {((1.8 ** 1.5) - 1) / 0.015:.1f}.  a at the read times: "
      + ", ".join(f"{a_of(t):.2f}" for t in T))
worst = dict(nf_after_400=0.0, ns_after_400=0.0, nf_after_100=0.0, ns_after_100=0.0, ns_700=0.0)
for lam, g in SETS:
    d = json.load(open(CAL / f"exact_chi_l{lam}_g{g}.json"))
    for h in ("0.05", "0.0125"):
        rr = {x["t"]: x for x in d["runs"][h]}
        ref = rr[1000.0]
        rows = []
        print(f"  (lambda, g) = ({lam:g}, {g:g}), m_phi dt = {h}")
        print("      t    n_f(k1)   vs 1000    n_f(k0)    n_s(k1)   vs 1000    phibar   g phibar/m_psi")
        for t in T:
            x = rr[t]
            df = x["n_ferm"][1] / ref["n_ferm"][1] - 1
            ds = x["n_scalar"] / ref["n_scalar"] - 1
            rows.append(dict(t=t, a=x["a"], nf_k1=x["n_ferm"][1], nf_k0=x["n_ferm"][0], ns=x["n_scalar"],
                             phibar=x["phibar"], d_nf_k1=df, d_ns=ds))
            print(f"  {t:6.0f}  {x['n_ferm'][1]:.5f}  {df:+8.2%}   {x['n_ferm'][0]:.5f}   {x['n_scalar']:.5f}  "
                  f"{ds:+8.1%}   {x['phibar']:+.4f}   {g * x['phibar'] / 0.1:+.2f}")
            if h == "0.05":
                if t in (400.0, 700.0):
                    worst["nf_after_400"] = max(worst["nf_after_400"], abs(df))
                    worst["ns_after_400"] = max(worst["ns_after_400"], abs(ds))
                if t < 1000.0:
                    worst["nf_after_100"] = max(worst["nf_after_100"], abs(df))
                    worst["ns_after_100"] = max(worst["ns_after_100"], abs(ds))
                if t == 700.0:
                    worst["ns_700"] = max(worst["ns_700"], abs(ds))
        out["exact_ring"][f"{lam:g},{g:g},{h}"] = rows
at400 = [abs(r["d_ns"]) for k, v in out["exact_ring"].items() if k.endswith(",0.05") for r in v if r["t"] == 400.0]
at400f = [abs(r["d_nf_k1"]) for k, v in out["exact_ring"].items() if k.endswith(",0.05") for r in v if r["t"] == 400.0]
at700 = [abs(r["d_ns"]) for k, v in out["exact_ring"].items() if k.endswith(",0.05") for r in v if r["t"] == 700.0]
at200 = [abs(r["d_ns"]) for k, v in out["exact_ring"].items() if k.endswith(",0.05") for r in v if r["t"] == 200.0]
at100 = [abs(r["d_ns"]) for k, v in out["exact_ring"].items() if k.endswith(",0.05") for r in v if r["t"] == 100.0]
out["exact_ring_summary"] = dict(
    ns_change_100_to_1000=[min(at100), max(at100)], ns_change_200_to_1000=[min(at200), max(at200)],
    ns_change_400_to_1000=[min(at400), max(at400)], ns_change_700_to_1000=[min(at700), max(at700)],
    nf_k1_change_400_to_1000=[min(at400f), max(at400f)], nf_k1_worst_change_100_on=worst["nf_after_100"])
s = out["exact_ring_summary"]
print("  summary at m_phi dt = 0.05, change against the value at m_phi t = 1000, range over the three sets:")
print(f"    scalar shell  read at 100: {s['ns_change_100_to_1000'][0]:.1%} to {s['ns_change_100_to_1000'][1]:.1%}"
      f"   at 200: {s['ns_change_200_to_1000'][0]:.1%} to {s['ns_change_200_to_1000'][1]:.1%}"
      f"   at 400: {s['ns_change_400_to_1000'][0]:.1%} to {s['ns_change_400_to_1000'][1]:.1%}"
      f"   at 700: {s['ns_change_700_to_1000'][0]:.1%} to {s['ns_change_700_to_1000'][1]:.1%}")
print(f"    fermion k1    read at 400: {s['nf_k1_change_400_to_1000'][0]:.2%} to {s['nf_k1_change_400_to_1000'][1]:.2%}"
      f"   worst at any read time from 100 on: {s['nf_k1_worst_change_100_on']:.2%}")

print()
print("== part 2: mean-field proxy of the 5^3 instance, eight shells, m_phi dt = 0.05 (run here)")
for lam, g in SETS:
    res = {t: c.verlet_proxy(0.05, lam, 0.31, g, T_m=t) for t in T}
    ns_ref, nf_ref = res[1000.0]
    print(f"  (lambda, g) = ({lam:g}, {g:g})")
    rows = []
    for t in T:
        ns, nf = res[t]
        big = nf_ref > 0.05
        dfm = float(np.max(np.abs(nf[big] / nf_ref[big] - 1))) if big.any() else float("nan")
        i = int(np.argmax(ns_ref))
        dsm = float(ns[i] / ns_ref[i] - 1)
        rows.append(dict(t=t, ns=ns.tolist(), nf=nf.tolist(), worst_d_nf_shells_above_0p05=dfm,
                         most_occupied_scalar_shell=i, d_ns_most_occupied=dsm))
        print(f"  {t:6.0f}  n_f shells {np.round(nf, 3)}  worst change of shells above 0.05: {dfm:.1%}")
        print(f"          n_s shells {np.round(ns, 4)}  most occupied shell at 1000 (index {i}): {dsm:+.0%}")
    out["proxy_5cubed"][f"{lam:g},{g:g}"] = rows
json.dump(out, open(HERE / "read_time.json", "w"), indent=1)
