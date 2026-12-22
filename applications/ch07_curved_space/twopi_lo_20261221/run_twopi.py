"""Stored run of the Gaussian-truncation comparator twopi_lo against the exact reduced instance
(card R4-ch07-N05, 2026-12-21).

Runs estimates.ch07_curved_space.twopi_lo (Hartree for the quartic term, mean-field Yukawa with the fermion
tadpole acting back on the condensate) for the three coupling sets (lambda, g) = (1, 1), (3, 0.5), (1, 2) and
reads it at m_phi t = 12.5, 25, 50, 100, 200, 400, 700, 1000. The reference is the exact K = 16 run on the same
three-site ring in the comoving register at m_phi dt = 0.0125, stored in ../calibration_20261004/exact_chi_*.json.
The error is |n_truncation / n_exact - 1| on the fermion shell k1 = 2 pi/(3b) and on the scalar shell at k1.
"Late" is m_phi t >= 200 and "early" is every read time for the fermion and m_phi t <= 100 for the scalar, as in
the notes of the four model inputs twopi_lo_*.

Command, from this folder, serial, about half a minute:
    OMP_NUM_THREADS=1 python3 run_twopi.py > run_twopi.txt
Writes twopi_lo.json (every value) and summary.json (the four values the model holds).
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))   # repository root
from estimates import ch07_curved_space as c   # noqa: E402

CAL = HERE.parent / "calibration_20261004"
REC = (12.5, 25.0, 50.0, 100.0, 200.0, 400.0, 700.0, 1000.0)
SETS = [(1.0, 1.0), (3.0, 0.5), (1.0, 2.0)]
LATE = 200.0
REF_DT = "0.0125"

if __name__ == "__main__":
    full, per_set = {}, {}
    for lam, g in SETS:
        ex = json.load(open(CAL / f"exact_chi_l{lam}_g{g}.json"))["runs"][REF_DT]
        tr = c.twopi_lo(lam, g, rec=REC)
        tight = c.twopi_lo(lam, g, rec=REC, rtol=1e-11)     # the same run at a tighter integrator tolerance
        rows = []
        print(f"(lambda, g) = ({lam:g}, {g:g})")
        print("      t    n_f exact  n_f trunc   rel err    n_s exact   n_s trunc   signed rel err   n_f change at rtol 1e-11")
        for e, t, tt in zip(ex, tr, tight):
            assert abs(e["t"] - t["t"]) < 1e-9
            ef = t["n_ferm"][1] / e["n_ferm"][1] - 1
            es = t["n_scalar"] / e["n_scalar"] - 1
            rows.append(dict(t=e["t"], nf_exact=e["n_ferm"][1], nf_trunc=t["n_ferm"][1], nf_rel_err=abs(ef),
                             nf_signed=ef, ns_exact=e["n_scalar"], ns_trunc=t["n_scalar"], ns_rel_err=abs(es),
                             ns_signed=es, nf_k0_exact=e["n_ferm"][0], nf_k0_trunc=t["n_ferm"][0],
                             phibar_exact=e["phibar"], phibar_trunc=t["phibar"],
                             nf_trunc_tight=tt["n_ferm"][1], ns_trunc_tight=tt["n_scalar"]))
            print(f"  {e['t']:7.1f}  {e['n_ferm'][1]:.5f}    {t['n_ferm'][1]:.5f}    {abs(ef):.4f}     {e['n_scalar']:.5f}     "
                  f"{t['n_scalar']:.5f}     {es:+.4f}          {abs(tt['n_ferm'][1] - t['n_ferm'][1]):.1e}")
        key = f"{lam:g},{g:g}"
        full[key] = rows
        late = [r for r in rows if r["t"] >= LATE]
        early_s = [r for r in rows if r["t"] < LATE]
        per_set[key] = dict(
            fermion_err_late=max(r["nf_rel_err"] for r in late),
            fermion_err_t1000=rows[-1]["nf_rel_err"],
            fermion_err_all_times=max(r["nf_rel_err"] for r in rows),
            scalar_err_late=max(r["ns_rel_err"] for r in late),
            scalar_err_late_low=max(-r["ns_signed"] for r in late),
            scalar_late_high_entries=[dict(t=r["t"], signed=r["ns_signed"]) for r in late if r["ns_signed"] > 0],
            scalar_err_early=max(r["ns_rel_err"] for r in early_s),
            integrator_change_nf=max(abs(r["nf_trunc_tight"] - r["nf_trunc"]) for r in rows),
            integrator_change_ns=max(abs(r["ns_trunc_tight"] - r["ns_trunc"]) for r in rows))
    summary = dict(
        card="R4-ch07-N05", date="2026-12-21", reference="calibration_20261004/exact_chi_*.json, runs['0.0125']",
        late_from_t=LATE, per_set=per_set,
        twopi_lo_fermion_err_late=max(v["fermion_err_late"] for v in per_set.values()),
        twopi_lo_fermion_err_early=max(v["fermion_err_all_times"] for v in per_set.values()),
        twopi_lo_scalar_err_late=max(v["scalar_err_late"] for v in per_set.values()),
        twopi_lo_scalar_err_early=max(v["scalar_err_early"] for v in per_set.values()))
    json.dump(full, open(HERE / "twopi_lo.json", "w"), indent=1)
    json.dump(summary, open(HERE / "summary.json", "w"), indent=1)
    print("\nsummary")
    for k in ("twopi_lo_fermion_err_late", "twopi_lo_fermion_err_early", "twopi_lo_scalar_err_late",
              "twopi_lo_scalar_err_early"):
        print(f"  {k:30s} {summary[k]:.4f}")
    for k, v in per_set.items():
        print(f"  set ({k}): fermion late {v['fermion_err_late']:.4f}, at t = 1000 {v['fermion_err_t1000']:.4f}, "
              f"all times {v['fermion_err_all_times']:.4f}. Scalar late {v['scalar_err_late']:.4f}, "
              f"early {v['scalar_err_early']:.4f}. High late entries {v['scalar_late_high_entries']}")
