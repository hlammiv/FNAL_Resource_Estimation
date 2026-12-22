"""Reads the stored runs of grid_rows.py and writes summary.json (card R4-ch07-N04, 2026-12-21).

chi row: the largest difference between the two squeeze circuits (enc = chi and enc = shear) at the same step,
over the eight read times and the three coupling sets, for the fermion shell k1 = 2 pi/(3b), the fermion k = 0
shell and the scalar shell. Absolute differences in n_k and differences relative to the chi value.
K = 32 row: the fixed K = 32 grid against the comoving K = 16 register (enc = chi of this folder) at
m_phi t = 12.5 to 100.
The chi runs are also compared with the 2026-10-04 calibration run at the same step, which used its own script.
"""
import json
from pathlib import Path

D = Path(__file__).resolve().parent
CAL = D.parent / "calibration_20261004"
SETS = [(1.0, 1.0), (3.0, 0.5), (1.0, 2.0)]

out = {"card": "R4-ch07-N04", "date": "2026-12-21", "dt": 0.05, "chi_vs_shear": {}, "fixed_K32_vs_chi_K16": {}}
worst = dict(abs_nf_k1=0.0, rel_nf_k1=0.0, abs_nf_k0=0.0, abs_ns=0.0, rel_ns=0.0, chi_vs_calibration_abs=0.0)
print("== chi register, K = 16: explicit squeeze (chi) against merged phases (shear), m_phi dt = 0.05")
for lam, g in SETS:
    c = json.load(open(D / f"squeeze_chi_l{lam}_g{g}.json"))["runs"]
    s = json.load(open(D / f"squeeze_shear_l{lam}_g{g}.json"))["runs"]
    cal = json.load(open(CAL / f"exact_chi_l{lam}_g{g}.json"))["runs"]["0.05"]
    rows = []
    print(f"  (lambda, g) = ({lam:g}, {g:g})")
    print("     t     n_f(k1) chi   n_f(k1) shear   |diff|     rel      n_f(k0) |diff|   n_s chi    n_s shear  |diff|")
    for rc, rs, rk in zip(c, s, cal):
        assert rc["t"] == rs["t"] == rk["t"]
        d1 = abs(rc["n_ferm"][1] - rs["n_ferm"][1])
        d0 = abs(rc["n_ferm"][0] - rs["n_ferm"][0])
        ds = abs(rc["n_scalar"] - rs["n_scalar"])
        dc = max(abs(rc["n_ferm"][1] - rk["n_ferm"][1]), abs(rc["n_scalar"] - rk["n_scalar"]))
        rows.append(dict(t=rc["t"], nf_k1_chi=rc["n_ferm"][1], nf_k1_shear=rs["n_ferm"][1], abs_nf_k1=d1,
                         rel_nf_k1=d1 / rc["n_ferm"][1], nf_k0_chi=rc["n_ferm"][0], nf_k0_shear=rs["n_ferm"][0],
                         abs_nf_k0=d0, ns_chi=rc["n_scalar"], ns_shear=rs["n_scalar"], abs_ns=ds,
                         rel_ns=ds / abs(rc["n_scalar"]), chi_vs_calibration_abs=dc))
        print(f"  {rc['t']:7.1f}  {rc['n_ferm'][1]:.7f}    {rs['n_ferm'][1]:.7f}    {d1:.2e}  {d1 / rc['n_ferm'][1]:.2e}   "
              f"{d0:.2e}       {rc['n_scalar']:.6f}   {rs['n_scalar']:.6f}  {ds:.2e}")
        for k in worst:
            worst[k] = max(worst[k], rows[-1][k])
    out["chi_vs_shear"][f"{lam:g},{g:g}"] = rows
out["chi_vs_shear_worst"] = worst
print("  worst over sets and times:", {k: float(f"{v:.3g}") for k, v in worst.items()})

print("\n== fixed grid, K = 32, against the comoving K = 16 register (enc = chi), m_phi dt = 0.05")
w32 = dict(rel_nf_k1_t100=0.0, rel_nf_k1_any=0.0, ns_fixed32_t100=[], ns_chi_t100=[])
missing = []
for lam, g in SETS:
    if not (D / f"fixed32_l{lam}_g{g}.json").exists():
        missing.append(f"python3 grid_rows.py fixed32 {lam:g} {g:g}")
        print(f"  (lambda, g) = ({lam:g}, {g:g}): no stored run")
        continue
    f = json.load(open(D / f"fixed32_l{lam}_g{g}.json"))["runs"]
    c = {r["t"]: r for r in json.load(open(D / f"squeeze_chi_l{lam}_g{g}.json"))["runs"]}
    rows = []
    print(f"  (lambda, g) = ({lam:g}, {g:g})")
    print("     t     n_f(k1) K32 fixed  n_f(k1) chi   rel       n_s K32 fixed   n_s chi")
    for rf in f:
        rc = c[rf["t"]]
        rel = abs(rf["n_ferm"][1] / rc["n_ferm"][1] - 1)
        rows.append(dict(t=rf["t"], nf_k1_fixed32=rf["n_ferm"][1], nf_k1_chi=rc["n_ferm"][1], rel_nf_k1=rel,
                         ns_fixed32=rf["n_scalar"], ns_chi=rc["n_scalar"]))
        print(f"  {rf['t']:7.1f}  {rf['n_ferm'][1]:.5f}            {rc['n_ferm'][1]:.5f}       {rel:.3f}     "
              f"{rf['n_scalar']:.4f}          {rc['n_scalar']:.4f}")
        w32["rel_nf_k1_any"] = max(w32["rel_nf_k1_any"], rel)
        if rf["t"] == 100.0:
            w32["rel_nf_k1_t100"] = max(w32["rel_nf_k1_t100"], rel)
            w32["ns_fixed32_t100"].append(rf["n_scalar"])
            w32["ns_chi_t100"].append(rc["n_scalar"])
    out["fixed_K32_vs_chi_K16"][f"{lam:g},{g:g}"] = rows
out["fixed_K32_worst"] = w32
out["fixed_K32_runs_missing"] = missing
print("  at m_phi t = 100:", w32)
json.dump(out, open(D / "summary.json", "w"), indent=1)
