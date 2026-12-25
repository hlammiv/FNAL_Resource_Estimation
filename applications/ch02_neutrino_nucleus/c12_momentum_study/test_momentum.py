"""Cheap checks behind the momentum scan. Run: ulimit -v 2000000; OPENBLAS_NUM_THREADS=1 python3 -m pytest -q test_momentum.py   (under 60 s)"""
import json
import os
import subprocess
import sys
import numpy as np
import pytest
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import analyze_q as aq                                                 # noqa: E402
import collect_q as cq                                                 # noqa: E402
import fewbody_q as fq                                                 # noqa: E402
import qmc                                                             # noqa: E402
import mc_tools as mt                                                  # noqa: E402   (from ../c12_step_study, on the path through fewbody_q)
import model as md                                                     # noqa: E402
import fewbody_exact as fe                                             # noqa: E402
quiet = lambda s: None                                                 # noqa: E731
STEP = os.path.join(HERE, "..", "c12_step_study")


def cmax(r, dt):
    return max(x["filtered"] for x in r["exact"]["rows"] if x["dt"] == dt) / dt ** 2


@pytest.fixture(scope="module")
def triton():
    return {n: fq.run(3, 4, n, (0.005, 0.0025), log=quiet) for n in (1, 2, 3)}


def test_frozen_hamiltonian():
    p = json.load(open(os.path.join(HERE, "..", "c12_target_study", "hamiltonian.json")))["parameters"]
    assert (md.T, md.S2, md.S3, md.C2, md.C3) == (p["t"], p["s"], p["s3"], p["c2"], p["c3"]) == (10.5794, 0.3, 0.44, -35.56, 19.35)
    assert abs(fq.q_mev(1, 8) - 110.7) < 0.2 and abs(fq.q_mev(4, 8) - 4 * fq.q_mev(1, 8)) < 1e-9 and abs(fq.q_mev([1, 1, 0], 8) - np.sqrt(2) * fq.q_mev(1, 8)) < 1e-9


def test_n1_is_the_step_study_model(triton):
    """At n = 1 the model with a momentum label is the model of the step study, and the bias is the same number."""
    a = fq.FewQ(3, 4, 1); b = fe.Few(3, 4); assert np.array_equal(a.g[1], b.g[1]) and a.w is None
    a = fq.FewQ(4, 2, 1); b = fe.Few(4, 2); assert np.array_equal(a.w, b.w)
    r = fe.run(3, 4, [0.005], log=quiet, parts=("filtered",)); assert fe.Few is fq.BASE
    assert abs(max(x["filtered"] for x in r["rows"]) / 0.005 ** 2 / cmax(triton[1], 0.005) - 1) < 1e-9


def test_reflection_and_dt2(triton):
    """n and L - n are mirror images: same strengths and same bias. The bias follows dt^2 at every momentum."""
    a, b = triton[1], triton[3]
    assert abs(a["exact"]["elastic_weight"] - b["exact"]["elastic_weight"]) < 1e-8 and abs(cmax(a, 0.005) / cmax(b, 0.005) - 1) < 1e-6
    for n in (1, 2, 3):
        assert abs(cmax(triton[n], 0.005) / cmax(triton[n], 0.0025) - 1) < 0.03, n
    assert triton[2]["exact"]["elastic_weight"] < triton[1]["exact"]["elastic_weight"] < 1          # the form factor falls with q
    assert abs(triton[2]["q_MeV"] - 2 * triton[1]["q_MeV"]) < 1e-9


def test_elastic_line_two_ways(triton):
    """The elastic line of the Lanczos spectrum is the lowest state of the sector with momentum n, and the two forms of dw_el agree."""
    for n in (1, 2):
        e, s = triton[n]["exact"], triton[n]["split"]
        assert abs(e["elastic_weight"] - s["A_el"]) < 1e-6 and abs(e["recoil_energy"] - s["omega_el"]) < 1e-5 and abs(s["dw_el"] / s["dw_el_difference"] - 1) < 2e-3
        assert abs(s["a_el_current"]) <= s["a_el_current_bound"] * (1 + 1e-9) and abs(s["boost"] - (1 - np.cos(2 * np.pi * n / 4 / 3))) < 1e-12
        sp = {round(x["tau"], 3): x for x in s["split"]}; assert abs(sp[0.0]["inelastic"] - abs(s["a_el"])) < 1e-2 * abs(s["a_el"])       # S = 1 for 3H


def test_boost_estimate_of_the_recoil():
    """omega_el against (1 - cos(q/A)) (2tA - K/3), the energy of the ground state with every nucleon boosted by q/A. Within 10% for the
    compact case (4He on 6^3) at a small boost, below it at a large boost, and not a bound: 3H at n = 1 lies above it."""
    few = {(c["A"], c["L"], c["n"]): c for c in aq.few_cases()}; ratio = lambda k: few[k]["omega_el"] / few[k]["omega_el_boost"]      # noqa: E731
    assert 0.9 < ratio((4, 6, 1)) < 1.0 and ratio((3, 8, 1)) > 1.0 and ratio((3, 6, 1)) > 1.0
    assert ratio((3, 8, 4)) < ratio((3, 8, 3)) < ratio((3, 8, 2)) < 1.0
    c12 = json.load(open(os.path.join(HERE, "momentum_result.json")))["c12"]["momenta"]
    for m in c12:
        if m["elastic_line_seen"]:
            assert 0.8 * m["omega_el_boost"] < m["omega_el"] < 1.15 * m["omega_el_boost"], m["vector"]


def enumerate_q(L, phi, vec):
    """Exact trial-state means of the per-momentum estimators of wmcq.cpp for 4He, by enumeration of all positions."""
    N = L ** 3; x = md.sites(L); nb = md.hop_targets(L); t = md.T; P = phi[md.diff(L)]; psi = np.einsum("ia,ja,ka,la->ijkl", P, P, P, P)
    idx = np.indices((N,) * 4).reshape(4, -1).T; V = md.potential_positions(L, idx).reshape((N,) * 4); p = psi ** 2 / (psi ** 2).sum()
    ph = np.exp(2j * np.pi * (x @ np.array(vec)) / L); J = 0.5 * (ph[:, None, None, None] + ph[None, :, None, None]) * np.ones((N,) * 4)
    sj = left = sn = 0
    for i in range(4):
        for k in range(6):
            q = np.take(psi, nb[:, k], axis=i) / psi; dv = np.take(V, nb[:, k], axis=i) - V; Jy = np.take(J, nb[:, k], axis=i)
            sj = sj + q * (Jy - J); left = left + q * dv * (Jy - J); sn = sn + q * dv * (np.abs(Jy) ** 2 - np.abs(J) ** 2)
    return dict(jj=(p * np.abs(J) ** 2).sum(), us=(p * t / 2 * sn).sum(), m1=(p * (-t * (np.conj(J) * sj).real)).sum(), j2=(p * np.abs(t / 12 * left) ** 2).sum())


@pytest.fixture(scope="module")
def binaries(tmp_path_factory):
    d = tmp_path_factory.mktemp("bin"); a, b = str(d / "wmcq"), str(d / "wmc")
    subprocess.run(["g++", "-O2", "-fopenmp", "-w", "-o", a, os.path.join(HERE, "wmcq.cpp")], check=True)
    subprocess.run(["g++", "-O2", "-fopenmp", "-w", "-o", b, os.path.join(STEP, "wmc.cpp")], check=True)
    return d, a, b


def test_wmcq_against_enumeration(binaries):
    """wmcq.cpp on 4He, 2^3: variational averages of the estimators of every momentum class against the exact trial-state values."""
    d, exe, _ = binaries; x = md.sites(2); phi = np.exp(-0.9 * np.sqrt((np.minimum(x, 2 - x) ** 2).sum(1))); phi /= np.linalg.norm(phi); f = str(d / "phi.orb"); phi.tofile(f)
    lines = mt.run(exe, 1, L=2, n=1, K=1, orb=f, walkers=200, therm=4000, vmc=500, beta=0, seed=4); v = [q for q in lines if q["kind"] == "vmc"]
    cls = [q for q in lines if q["kind"] == "end"][0]["classes"]; assert cls == [[1, 0, 0], [1, 1, 0], [1, 1, 1]]
    for c, vec in enumerate(cls):
        ex = enumerate_q(2, phi, vec)
        for k in qmc.PER:
            g = np.array([q[k][c] / q["wt"] for q in v]); pull = (g.mean() - ex[k]) / (g.std(ddof=1) / np.sqrt(len(g)))
            assert abs(pull) < 5, (vec, k, pull)


def test_wmcq_is_wmc_at_n1(binaries):
    """Same walk and same random numbers: the first class of wmcq.cpp gives the sums of wmc.cpp of the step study, line by line."""
    d, exe, old = binaries; x = md.sites(4); phi = np.exp(-1.5 * np.sqrt((np.minimum(x, 4 - x) ** 2).sum(1))); f = str(d / "phi4.orb"); (phi / np.linalg.norm(phi)).tofile(f)
    kw = dict(L=4, n=1, K=1, orb=f, Ns=64, walkers=60, therm=300, vmc=3, beta=0.3, eqbeta=0.1, seed=3, lam=2e-4)
    a = mt.run(old, 1, **kw); b = mt.run(exe, 1, **kw); assert len(a) == len(b) > 50
    for p, q in zip(a, b):
        if p["kind"] == "end":
            assert q["classes"][:2] == [[1, 0, 0], [2, 0, 0]] and q["lags"][-1] == 300
            continue
        for k in ("e", "w", "wt"):
            assert abs(p[k] - q[k]) <= 1e-7 * abs(p[k]) + 1e-9
        for k in qmc.PER:
            assert abs(p[k] - q[k][0]) <= 1e-7 * abs(p[k]) + 1e-9, k
        if p["kind"] == "fn":
            g1 = np.array(p["gg"]).reshape(4, 10); g2 = np.array(q["gg"]).reshape(len(b[-1]["classes"]), 3, 13)
            assert np.abs(g1[:3] - g2[0][:, :10]).max() <= 1e-6 * np.abs(g1).max()


def test_fit_and_pool():
    """The single-exponential fit recovers its input, a second line at short lags pushes A_el up, and pooled blocks give the plain mean."""
    b = np.array([0.15, 0.2, 0.3, 0.4, 0.5, 0.75, 1.0]); pts = [(x, (0.1 * np.exp(-1.2 * x), 1e-3)) for x in b]
    q = cq.fit(pts, (0.3, 0.75)); assert abs(q["A_el"] - 0.1) < 1e-9 and abs(q["omega"] - 1.2) < 1e-9 and q["chi2"] < 1e-12 and q["dof"] == 2
    two = [(x, (0.1 * np.exp(-1.2 * x) + 0.05 * np.exp(-8 * x), 1e-3)) for x in b]
    assert cq.fit(two, (0.15, 0.3))["A_el"] > 0.11 > cq.fit(two, (0.5, 1.0))["A_el"] > 0.1
    runs = [dict(v=(1.0, 0.1, [0.9, 1.1, 1.0])), dict(v=(2.0, 0.1, [2.1, 1.9, 2.0])), dict(v=None)]
    m = cq.pool(lambda e: e["v"], runs); assert abs(m[0] - 1.5) < 1e-12 and m[2] == 6 and cq.pool(lambda e: e["v"], runs[:1]) is None and cq.pool(lambda e: e["v"], runs[2:]) is None


def test_calibration_rule():
    """The few-body cases behind the 12C estimate are those at the same |q|, or the two neighbours where the lattice has no such momentum."""
    few = aq.few_cases(); pick = lambda q: {(c["A"], c["L"], c["n"]) for c in aq.calibration(few, q)}          # noqa: E731
    assert {(3, 8, 2), (4, 4, 1)} <= pick(fq.q_mev(2, 8)) and (3, 8, 1) not in pick(fq.q_mev(2, 8))
    assert {(3, 8, 4), (3, 6, 3), (4, 4, 2)} <= pick(fq.q_mev(4, 8)) and (3, 6, 2) not in pick(fq.q_mev(4, 8))
    assert {(3, 8, 1), (3, 6, 1), (4, 4, 1)} <= pick(fq.q_mev(1, 8))


def test_result_files():
    """The stored results: n = 1 against the step study, the exact cases follow dt^2, 4He Monte Carlo agrees with exact, and the count line has no q."""
    r = json.load(open(os.path.join(HERE, "momentum_result.json"))); st = r["step_study"]["c12"]; rows = {tuple(m["vector"]): m for m in r["c12"]["momenta"]}
    one = rows[(1, 0, 0)]
    old = json.load(open(os.path.join(STEP, "mc_summary.json")))["nuclei"]["c12ref"]["S"]["mixed"]
    assert abs(one["S_mixed"][0] - old[0]) < 3 * np.hypot(one["S_mixed"][1], old[1])               # the mixed estimate repeats
    assert abs(one["S"] - st["S"]) < 0.02          # the forward-walked value is lower here than in the step study, by more than the old error (README section 2)
    assert one["A_el_range"][0] < st["A_el_range"][1] and st["A_el_range"][0] < one["A_el_range"][1] and abs(one["A_el"] - st["A_el"]) < 0.015
    assert one["S_inel_range"][0] < st["S_inel"] < one["S_inel_range"][1]
    for v in ((2, 0, 0), (3, 0, 0), (4, 0, 0)):
        m = rows[v]; assert m["S"] < one["S"] and m["A_el"] < one["A_el"] and m["S_inel"] > 3 * one["S_inel"] and abs(m["tolerance_over_S"] - 0.02 / m["S"]) < 1e-12
    for c in r["few_body"]:
        assert c["dt2_spread"] is None or c["dt2_spread"] < 0.03, c["name"]
        assert abs(c["A_el"] - c["check_split_A_el"]) < 1e-5 and abs(c["dt_max"] - np.sqrt(0.02 / 3 / c["c_max"])) < 1e-12
    old = {c["name"]: c for c in json.load(open(os.path.join(STEP, "step_result.json")))["cases"] if c["group"] == "few-body"}
    for c in r["few_body"]:
        if c["n"] == 1:
            assert abs(c["c_max"] / old[c["name"]]["c_max"] - 1) < 0.01, c["name"]
    for m in r["mc_against_exact"]:
        assert abs(m["S"]["mc"][0] - m["S"]["exact"]) < 4 * m["S"]["mc"][1] + 0.003, (m["name"], m["n"])
    assert r["count"]["depends_on_q"] is False and len(r["count"]["lines"]) == 1 and "ins = B(fix=16, dep=8)" in r["count"]["lines"][0]["text"]
    for key in r.get("chosen", []):
        e = r["c12_step"][key]; assert e["central"]["c_max"] <= e["unfavorable"]["c_max"] and e["central"]["dt_max"] >= e["unfavorable"]["dt_max"]
