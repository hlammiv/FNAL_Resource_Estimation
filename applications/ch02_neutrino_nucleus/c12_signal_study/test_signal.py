"""Cheap checks of the signal study. Run: ulimit -v 2000000; OPENBLAS_NUM_THREADS=1 python3 -m pytest -q test_signal.py   (under 30 s)"""
import json
import os
import sys
import numpy as np
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import signal_bounds as sb                                             # noqa: E402
R = json.load(open(os.path.join(HERE, "signal_result.json")))
FW, MIX = R["c12"]["G_forward_40"], R["c12"]["G_forward_0"]


def test_input_is_the_momentum_study():
    b, G, s, x = sb.c12_data()
    assert x["vector"] == [3, 0, 0] and abs(x["q_MeV"] - 332.1) < 0.1
    assert np.allclose(G, FW["G"]) and np.allclose(s, FW["sigma"]) and len(b) == 12 and b[0] == 0 and b[-1] == 1.0
    assert abs(G[0] - 0.1848) < 1e-4 and abs(MIX["G"][0] - 0.1701) < 1e-4


def test_band_reproduces_at_the_first_time():
    b, G, s, _ = sb.c12_data()
    for t in (0.05, 0.10):
        lo, hi = sb.band(b, G, s, taus=(t,))[t]
        assert abs(lo - FW["band"][f"{t}"][0]) < 1e-6 and abs(hi - FW["band"][f"{t}"][1]) < 1e-6


def test_headline_numbers():
    """What the chapter may quote: a floor of 0.05 at the first time, no floor at the later two, models in between."""
    for r in (FW, MIX):
        assert all(r["band"][t][0] >= 0.05 for t in ("0.04", "0.05", "0.052"))            # two standard errors, either estimator
        assert all(r["band"][t][0] < 1e-6 for t in ("0.1", "0.2")) and all(v[1] < 0.195 for v in r["band"].values())
    assert round(FW["band"]["0.04"][0], 3) == 0.077 and round(FW["band"]["0.05"][0], 3) == 0.059 and round(FW["band"]["0.052"][0], 3) == 0.056
    assert round(FW["band_3sigma"]["0.052"][0], 3) == 0.033                                # at three standard errors the floor is 0.03
    at = {t: [m["C"][t] for r in (FW, MIX) for m in r["models"].values()] for t in ("0.1", "0.2")}
    assert 0.04 <= min(at["0.1"]) and max(at["0.1"]) < 0.11 and 0.025 < min(at["0.2"]) and max(at["0.2"]) < 0.125
    assert round(0.02 / max(at["0.1"]), 2) == 0.19 and round(0.02 / min(at["0.2"]), 2) == 0.70  # tolerance over signal: 0.19 to 0.45 at 0.10,
    assert round(0.02 / min(at["0.1"]), 2) == 0.45 and round(0.02 / max(at["0.2"]), 2) == 0.17  # 0.17 to 0.70 at 0.20


def test_band_holds_and_changes_little_with_its_settings():
    for key in ("band_above_recoil", "band_300"):
        assert all(abs(FW[key][t][0] - FW["band"][t][0]) < 2e-3 for t in FW["band"])
    for t in FW["band"]:
        assert FW["band_3sigma"][t][0] <= FW["band"][t][0] <= FW["band_1sigma"][t][0] + 1e-9


def test_exact_cases_lie_inside_their_bands():
    assert len(R["check"]) == 5 and all(c["exact_inside_band"] for c in R["check"])
    c = R["check"][0]
    assert (c["A"], c["L"], c["n"]) == (3, 8, 3) and abs(c["exact"]["0.12"] - 0.005) < 1e-3     # the exact 3H signal nearly vanishes at 0.12
    line = [abs(x["models"]["gamma and a line"]["C"][t] - x["exact"][t]) for x in R["check"] for t in x["exact"]]
    assert max(line) < 0.09                                              # the model with a line follows every exact case within 0.09


def test_exact_spectrum_small_case():
    """The Lanczos spectrum of a small case gives the stored exact correlator of the momentum study (3H on 8^3 would take a minute)."""
    w, S, q = sb.exact_case(3, 4, 1)
    assert abs(S.sum() - 1) < 1e-10 and w.min() > -1e-8
    b, G12, s12, _ = sb.c12_data(); G = np.array([np.sum(S * np.exp(-x * w)) for x in b])
    bd = sb.band(b, G, s12 / G12[0], taus=(0.05,))[0.05]
    assert bd[0] - 1e-6 <= abs(np.sum(S * np.exp(-0.05j * w))) <= bd[1] + 1e-6
