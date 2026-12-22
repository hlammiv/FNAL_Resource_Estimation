"""Ch. 8 bath mixing time: the dynamic-exponent heuristic behind `bath_mixing_sweeps`, as far as it is on record.

    python applications/ch08_baryogenesis/mixing/mixing_heuristic.py          # writes mixing_heuristic.json
    python applications/ch08_baryogenesis/mixing/mixing_heuristic.py --check  # recomputes and compares

Record for the referee card R4-ch08-N05 (2026-12-21). The model carries the band 3 to 20 sweeps
(`bath_mixing_sweeps`), an estimate of 2026-10-10 whose scratch file (ch8_heur) is not on disk. What survives is
the note the model kept:

    relaxation time tau = xi^z = 4-4.5 sweeps at xi = 1/m_phi = 2a and z = 2-2.17 (model A),
    warm start from a mean-field thermal state 2-3 tau = 3-14 sweeps,
    cold start to 1% local accuracy 7-21.

This script redoes that arithmetic and says which numbers of the note it reproduces. It is not a measurement of a
mixing time and it adds no new estimate. It changes no input.

The heuristic, as the note states it
  1. One sweep is one dissipative step over every scalar jump operator (the model's `bath_sweep_t`). The heuristic
     counts it as one sweep of a local relaxational (model A) update. That identification is assumed.
  2. The correlation length is xi = 1/m_phi. At a m_phi = 0.5 this is 2 sites.
  3. The relaxation time is tau = xi^z sweeps with xi in sites, prefactor one. z = 2 is the Gaussian value of
     relaxational dynamics. z = 2.17 is the two-dimensional Ising value for single-spin-flip dynamics,
     z = 2.1665(12) (Nightingale and Blote, arXiv:cond-mat/9601059, abstract checked 2026-12-21).
  4. A warm start needs 2 to 3 tau. A cold start to 1% local accuracy needs ln(100) tau. The note gives the warm
     factors. It gives no factor for the cold start. ln(100) is this script's reading of "to 1%" as exponential
     relaxation, e^(-t/tau) = 0.01. It reproduces the note's 21.

What the arithmetic gives
  tau = 2^2 to 2^2.17 = 4.0 to 4.5 sweeps. The note's value is reproduced.
  Cold start: ln(100) tau = 18.4 to 20.7 sweeps. The upper end of the band, 20, and the note's 21 are reproduced.
  Warm start: 2 to 3 tau = 8.0 to 13.5 sweeps. The note's 14 is reproduced. The note's 3 is not.
  The lower ends the note quotes, 3 (warm) and 7 (cold), both correspond to tau = 1.5 sweeps: 2 x 1.5 = 3.0 and
  ln(100) x 1.5 = 6.9. No record gives a relaxation time of 1.5 sweeps. xi^z at 2 sites is 4.0 at the least.

Status of the band
  Upper end 20: on record (cold start to 1% at tau = 4.0 to 4.5).
  Lower end 3: no derivation on record. With the tau of the note the warm start begins at 8 sweeps.

One more fact the model holds. The band was set at a m_phi = 0.5. Since 2026-11-20 the nucleation circuits, the
only ones that use the bath, run on the periodic 12 x 10 lattice at a m_phi = 1 (`nucl_a_mphi`). There xi is 1 site
and xi^z is 1 sweep for any z. The band was not redone for that lattice.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
OUT = HERE / "mixing_heuristic.json"

if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

from estimates import ch08_baryogenesis as m          # noqa: E402

Z_GAUSSIAN = 2.0
Z_ISING_2D = 2.17               # 2.1665(12), arXiv:cond-mat/9601059
WARM_FACTORS = (2.0, 3.0)       # the note: "warm start ... 2-3 tau"
COLD_ACCURACY = 0.01            # the note: "cold start to 1% local accuracy"
NOTE_TAU = (4.0, 4.5)           # the note: "tau = xi^z = 4-4.5 sweeps"
NOTE_WARM = (3.0, 14.0)         # the note: "2-3 tau = 3-14 sweeps"
NOTE_COLD = (7.0, 21.0)         # the note: "cold start ... 7-21"


def tau_sweeps(xi_sites: float, z: float) -> float:
    """Relaxation time in sweeps, tau = xi^z with xi in sites and prefactor one (the heuristic's assumption)."""
    return xi_sites ** z


def derive() -> dict:
    a = m.Assumptions()
    band = (float(a.bath_mixing_sweeps.lo), float(a.bath_mixing_sweeps.hi))
    xi = float(a.beta_mphi.lo) / float(a.a_mphi.lo)            # 1/m_phi in sites at a m_phi = 0.5: 2
    xi_nucl = float(a.beta_mphi.lo) / float(a.nucl_a_mphi.lo)  # on the nucleation lattice, a m_phi = 1: 1
    tau = (tau_sweeps(xi, Z_GAUSSIAN), tau_sweeps(xi, Z_ISING_2D))
    cold_factor = math.log(1.0 / COLD_ACCURACY)
    warm = (WARM_FACTORS[0] * tau[0], WARM_FACTORS[1] * tau[1])
    cold = (cold_factor * tau[0], cold_factor * tau[1])
    implied_tau = {
        "from_warm_low": NOTE_WARM[0] / WARM_FACTORS[0],
        "from_warm_high": NOTE_WARM[1] / WARM_FACTORS[1],
        "from_cold_low": NOTE_COLD[0] / cold_factor,
        "from_cold_high": NOTE_COLD[1] / cold_factor,
    }
    tau_nucl = (tau_sweeps(xi_nucl, Z_GAUSSIAN), tau_sweeps(xi_nucl, Z_ISING_2D))
    upper_ok = cold[0] <= band[1] <= cold[1]
    lower_ok = warm[0] <= band[0]
    return {
        "made_by": "python applications/ch08_baryogenesis/mixing/mixing_heuristic.py",
        "date": "2026-12-21",
        "card": "R4-ch08-N05",
        "model_band_sweeps": list(band),
        "model_central_sweeps": float(a.bath_mixing_sweeps_central.lo),
        "inputs": {"a_mphi": float(a.a_mphi.lo), "beta_mphi": float(a.beta_mphi.lo), "xi_sites": xi,
                   "z": [Z_GAUSSIAN, Z_ISING_2D],
                   "z_source": "z = 2: Gaussian relaxational dynamics. z = 2.17: two-dimensional Ising model, "
                               "single-spin-flip dynamics, 2.1665(12), arXiv:cond-mat/9601059 (abstract checked "
                               "2026-12-21)",
                   "warm_factors": list(WARM_FACTORS), "cold_accuracy": COLD_ACCURACY, "cold_factor": cold_factor},
        "recomputed": {"tau_sweeps": list(tau), "warm_start_sweeps": list(warm), "cold_start_sweeps": list(cold)},
        "note_on_record": {"tau_sweeps": list(NOTE_TAU), "warm_start_sweeps": list(NOTE_WARM),
                           "cold_start_sweeps": list(NOTE_COLD)},
        "tau_implied_by_the_note_products": implied_tau,
        "nucleation_lattice": {"a_mphi": float(a.nucl_a_mphi.lo), "xi_sites": xi_nucl, "tau_sweeps": list(tau_nucl),
                               "warm_start_sweeps": [WARM_FACTORS[0] * tau_nucl[0], WARM_FACTORS[1] * tau_nucl[1]],
                               "cold_start_sweeps": [cold_factor * tau_nucl[0], cold_factor * tau_nucl[1]],
                               "note": "The band was set at a m_phi = 0.5 and was not redone for this lattice."},
        "verdict": {
            "upper_end": "on record" if upper_ok else "not reproduced",
            "lower_end": "on record" if lower_ok else "no derivation on record",
            "text": f"tau = xi^z = {tau[0]:.1f} to {tau[1]:.1f} sweeps at xi = {xi:g} sites. The cold start to 1% is "
                    f"{cold[0]:.1f} to {cold[1]:.1f} sweeps, which holds the upper end of the band, {band[1]:g}. The "
                    f"warm start at 2 to 3 tau is {warm[0]:.1f} to {warm[1]:.1f} sweeps, so the lower end of the band, "
                    f"{band[0]:g}, is not reproduced. The lower ends the note quotes, {NOTE_WARM[0]:g} and "
                    f"{NOTE_COLD[0]:g}, both correspond to tau = {implied_tau['from_warm_low']:.1f} sweeps, a value no "
                    "record gives. The band in the model is unchanged.",
        },
    }


def differences(new: dict, old: dict, rel: float = 1e-9) -> list:
    """Keys whose values differ between a fresh derivation and the stored file."""
    def flat(x, prefix=""):
        if isinstance(x, dict):
            for k, v in x.items():
                yield from flat(v, f"{prefix}{k}.")
        elif isinstance(x, (list, tuple)):
            for n, v in enumerate(x):
                yield from flat(v, f"{prefix}{n}.")
        else:
            yield prefix[:-1], x
    fa, fb = dict(flat(json.loads(json.dumps(new)))), dict(flat(old))
    bad = list(set(fa) ^ set(fb))
    for k in set(fa) & set(fb):
        x, y = fa[k], fb[k]
        if isinstance(x, (int, float)) and isinstance(y, (int, float)) and not isinstance(x, bool):
            if not math.isclose(x, y, rel_tol=rel, abs_tol=1e-12):
                bad.append(k)
        elif x != y:
            bad.append(k)
    return sorted(bad)


def main(argv) -> int:
    res = derive()
    if "--check" in argv:
        bad = differences(res, json.loads(OUT.read_text()))
        print("stored file agrees" if not bad else f"differs in: {bad}")
        return 1 if bad else 0
    OUT.write_text(json.dumps(res, indent=1) + "\n")
    print(res["verdict"]["text"])
    print(f"wrote {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
