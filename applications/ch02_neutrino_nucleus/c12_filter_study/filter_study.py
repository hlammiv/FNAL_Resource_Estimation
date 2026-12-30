"""Rodeo filter of the 12C target: leftover interference with the ground state, and the scan that finds its energy.

Cards R12-ch02-02 and R12-ch02-03, 2026-12-29. Two-level model: the ground state with weight equal to the squared
overlap and one excited state a gap above it. Ten cycles, Gaussian times of rms 3 / gap, the two branches of the control
run forward and backward, so a cycle multiplies a state at distance E from the filter center by cos(E t / 2).

1. The accepted state has an excited weight w and an interference term c. A bounded observable shifts by at most
   2 (w + |c|). With fixed times c is first order in the amplitude. Redrawn each shot it averages out.
2. A filter center off by a fraction of the gap lowers the accepted fraction.
3. Scan: steps of a tenth of the gap, ATTEMPTS attempts per point, each paying the preparation and the cycles run before
   the first rejection. The range and ATTEMPTS are assumptions.
Not done: the exact spectra of the small nuclei.

Run: python3 filter_study.py    (under a minute, writes filter_study.json)"""
import json
import sys
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
from estimates import ch02_nu_nucleus as m  # noqa: E402

CYCLES, SAMPLES, ATTEMPTS, SEED = 10, 100000, 300, 20261229


def accepted(p, det, rng, n=SAMPLES, cycles=CYCLES):
    t = rng.normal(0, 3, (n, cycles))                                  # in units of 1 / gap
    g, e = np.sqrt(p) * np.cos(det * t / 2).prod(1), np.sqrt(1 - p) * np.cos((1 - det) * t / 2).prod(1)
    acc = g * g + e * e
    M = acc.mean()
    w, c = (e * e).mean() / M, abs((g * e).mean()) / M
    return dict(overlap2=p, detuning=det, cycles=cycles, relative_acceptance=M / p, excited_weight=w, interference_redrawn=c,
                interference_fixed_rms=float(np.sqrt(np.average((g * e / acc) ** 2, weights=acc))), shift_bound=2 * (w + c))


def scan(half, gap, p, shot, rng):
    points = np.arange(-half, half + 1e-9, 0.1 * gap)
    T = 0.0
    for d in points / gap:
        t = rng.normal(0, 3, (10000, CYCLES))
        alive = p * np.cumprod(np.cos(d * t / 2) ** 2, 1) + (1 - p) * np.cumprod(np.cos((1 - d) * t / 2) ** 2, 1)
        T += ATTEMPTS * (shot["T_preparation"] + shot["T_filter"] / CYCLES * (1 + alive[:, :-1].sum(1).mean()))
    return dict(half_range_mev=half, gap_mev=gap, overlap2=p, points=len(points), T=T, days=T * 1e-6 / 86400,
                share_of_campaign=T / shot["campaign_T"])


def run():
    rng = np.random.default_rng(SEED)
    shot = m.c12_shot(m.Assumptions())
    assert shot["filter_cycles"] == CYCLES
    rows = [accepted(p, d, rng) for p in (0.35, 0.57, 0.74) for d in (0, 0.05, 0.1, 0.15, 0.2)]
    scans = [scan(10, 7.5, 0.57, shot, rng), scan(10, 4, 0.35, shot, rng)]
    # the model's unfavorable case lengthens the filter to hold the excited weight at 1e-3 (card R13-ch02-01)
    long = m.c12_shot(m.Assumptions(), "unfavorable")["filter_cycles"]
    rows += [accepted(0.35, d, rng, cycles=long) for d in (0, 0.1)]
    return json.loads(json.dumps(dict(cards="R12-ch02-02, R12-ch02-03", filter=rows, scan=scans), default=float))


if __name__ == "__main__":
    out = run()
    (HERE / "filter_study.json").write_text(json.dumps(out, indent=1) + "\n")
    for r in out["filter"] + out["scan"]:
        print({k: float(f"{v:.3g}") for k, v in r.items()})
