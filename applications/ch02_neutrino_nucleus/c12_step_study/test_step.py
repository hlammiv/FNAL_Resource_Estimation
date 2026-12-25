"""Cheap identities behind the step study. Run: ulimit -v 2000000; OPENBLAS_NUM_THREADS=1 python3 -m pytest -q test_step.py   (under 60 s)"""
import json
import os
import shutil
import subprocess
import sys
import numpy as np
import pytest
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import boxes_exact as bx                                               # noqa: E402
import fewbody_exact as fe                                             # noqa: E402
import mc_tools as mt                                                  # noqa: E402
import model as md                                                     # noqa: E402
quiet = lambda s: None                                                 # noqa: E731


def at(r, tau, dt, key):
    return [x[key] for x in r["rows"] if abs(x["tau"] - tau) < 1e-9 and abs(x["dt"] - dt) < 1e-12][0]


@pytest.fixture(scope="module")
def triton():
    return fe.run(3, 4, [0.005, 0.0025], log=quiet)


@pytest.fixture(scope="module")
def alpha2():
    return fe.run(4, 2, [0.005], log=quiet)


def test_frozen_couplings():
    assert (md.T, md.S2, md.S3, md.C2, md.C3) == (10.5794, 0.3, 0.44, -35.56, 19.35)


def test_dt2_scaling(triton):
    """All three biases fall by four when the step is halved (3H on 4^3)."""
    for key in ("chapter", "shifted", "filtered"):
        for tau in (0.05, 0.1, 0.2):
            assert abs(at(triton, tau, 0.005, key) / at(triton, tau, 0.0025, key) - 4) < 0.06, (key, tau)
    assert at(triton, 0.2, 0.005, "eigen_residual") < 1e-6
    assert abs(at(triton, 0.2, 0.005, "E0_shift") / at(triton, 0.2, 0.005, "first_order_shift") - 1) < 2e-3      # energy shift = dt^2 <W>


def test_filtered_below_chapter(triton):
    """The common energy shift is the larger part of the chapter-style bias at short times."""
    assert at(triton, 0.05, 0.005, "filtered") < 0.5 * at(triton, 0.05, 0.005, "chapter")


def test_eigenstate_identity(triton, alpha2):
    """<W> = -<[V,[V,K]]>/24 in the ground state, and <J+ W J> = <J+ W_a J> + Re <J+ [K,V] [K,J]>/6."""
    for r in (triton, alpha2):
        W = r["W"]
        assert abs(W["ground_full"] - W["ground_local"]) < 1e-6 * abs(W["ground_full"])
        assert abs(W["moment"] - W["moment_local"]) < 1e-6 * abs(W["ground_full"])
        assert r["lanczos_check"] < 1e-10


def test_three_codes_agree(alpha2):
    """4He on 2^3: relative coordinates with FFT, full species tensor, and the reduced layout."""
    full = bx.run(2, [1, 1], [1, 1], [0.005], reduced=False, log=quiet); red = bx.run(2, [1, 1], [1, 1], [0.005], reduced=True, log=quiet)
    for r in (full, red):
        assert abs(r["E0"] - alpha2["E0"]) < 1e-8 and abs(r["static_strength"] - alpha2["static_strength"]) < 1e-9
        assert abs(r["W"]["moment"] - alpha2["W"]["moment"]) < 1e-5 and abs(r["W"]["static_rotation"] - alpha2["W"]["static_rotation"]) < 1e-6
        for key in ("chapter", "shifted", "filtered"):
            assert abs(at(r, 0.2, 0.005, key) / at(alpha2, 0.2, 0.005, key) - 1) < 2e-3, key
        assert abs(r["elastic_weight"] - alpha2["elastic_weight"]) < 1e-6


def test_first_order_theory():
    """A = 3 on 2^3 with dense matrices. H_eff = U (H + dt^2 W_a) U+ up to dt^4, U = exp(dt^2 [K,V]/12), W_a = -[V,[V,K]]/24 has only
    one-hop elements t (V' - V)^2/24, and the filtered bias is the bias of H + dt^2 W_a with the current U+ J U."""
    from scipy.linalg import expm, logm
    b = bx.Box(2, [1, 0], [1, 1], reduced=False); M = int(np.prod(b.shape)); I = np.eye(M)
    K = np.array([b.K(I[:, i]) for i in range(M)]).T.real; v = b.V.ravel(); V = np.diag(v); J = np.diag(b.Jd.ravel()); H = K + V
    com = lambda a, c: a @ c - c @ a                                    # noqa: E731
    Wa = -com(V, com(V, K)) / 24
    assert np.abs(Wa + K * (v[:, None] - v[None]) ** 2 / 24).max() < 1e-9
    err = []

    def corr(Hm, Jm, taus=(0.05, 0.1, 0.2)):
        e, u = np.linalg.eigh(Hm); a = u.conj().T @ (Jm @ u[:, 0])
        return np.array([np.sum(np.abs(a) ** 2 * np.exp(-1j * (e - e[0]) * t)) for t in taus])
    for dt in (0.004, 0.002):
        S = expm(-0.5j * dt * V) @ expm(-1j * dt * K) @ expm(-0.5j * dt * V); Heff = 1j / dt * logm(S); Heff = (Heff + Heff.conj().T) / 2
        U = expm(dt ** 2 / 12 * com(K, V)); err.append(np.linalg.norm(Heff - U @ (H + dt ** 2 * Wa) @ U.T))
    assert abs(err[0] / err[1] - 16) < 1.0                              # the remainder is of order dt^4
    exact, filt, model, plain = corr(H, J), corr(Heff, J), corr(H + dt ** 2 * Wa, U.T @ J @ U), corr(H + dt ** 2 * Wa, J)
    assert np.all(np.abs(np.abs(model - exact) / np.abs(filt - exact) - 1) < 5e-3)
    assert np.abs(plain - exact)[2] < 0.8 * np.abs(filt - exact)[2]     # the change of the current is not negligible
    r = bx.run(2, [1, 0], [1, 1], [0.002], reduced=False, log=quiet)   # the filter of the scripts finds the same eigenstate
    assert abs(at(r, 0.2, 0.002, "filtered") / np.abs(filt - exact)[2] - 1) < 5e-3


def test_local_estimators_on_exact_state(alpha2):
    """The hop estimators used in the Monte Carlo, evaluated on the exact 4He state on 2^3 by enumeration, give the operator values."""
    b = bx.Box(2, [1, 1], [1, 1], reduced=False); e0, psi, res, ev, g = b.ground(); m = mt.local_a4(2, psi.real.reshape(b.shape)); d = mt.derived(m)
    W = alpha2["W"]
    assert abs(d["E"] - alpha2["E0"]) < 1e-6 and abs(d["S"] - alpha2["static_strength"]) < 1e-8
    assert abs(d["W0"] - W["ground_full"]) < 1e-5 and abs(d["moment"] - W["moment"]) < 1e-4 and abs(d["moment_b_product"] - W["inserted_b"]) < 1e-4
    assert abs(d["dS_U"] - W["static_rotation"]) < 1e-5 and abs(d["W_rms"] - W["ground_rms"]) < 1e-4
    assert abs(m["m1"] - alpha2["first_moment"]) < 1e-6 and abs(m["u1"]) < 1e-6


def test_connected_moment_is_a_poor_predictor(triton):
    """The short-time moment <J+ (W - <W>) J> has the wrong sign and size for the filtered bias of 3H: recorded so that it is not reused."""
    slope = at(triton, 0.2, 0.0025, "filtered") / (0.2 * 0.0025 ** 2)
    assert triton["W"]["moment"] < 0 and slope > 2 * abs(triton["W"]["moment"])


@pytest.mark.skipif(shutil.which("g++") is None, reason="no compiler")
def test_wmc_against_enumeration(tmp_path):
    """wmc.cpp on 4He, 2^3: variational averages of every local estimator against the exact trial-state values."""
    exe = str(tmp_path / "wmc"); subprocess.run(["g++", "-O2", "-fopenmp", "-o", exe, os.path.join(HERE, "wmc.cpp")], check=True)
    x = md.sites(2); phi = np.exp(-0.9 * np.sqrt((np.minimum(x, 2 - x) ** 2).sum(1))); phi /= np.linalg.norm(phi); f = str(tmp_path / "phi.orb"); phi.tofile(f)
    ex = mt.trial_a4(2, phi); assert abs(ex["th"] - ex["pf"]) < 1e-8 * abs(ex["w"]) and abs(ex["u1"]) < 1e-9
    v = [x for x in mt.run(exe, 1, L=2, n=1, K=1, orb=f, walkers=200, therm=4000, vmc=500, beta=0, two=1, seed=4) if x["kind"] == "vmc"]
    for k in mt.NAMES:
        g = np.array([x[k] / x["wt"] for x in v]); pull = (g.mean() - ex[k]) / (g.std(ddof=1) / np.sqrt(len(g)))
        assert abs(pull) < 5, (k, pull)


def test_elastic_line_first_order(triton):
    """3H on 2^3 with dense matrices: the elastic strength and the recoil energy of the product-formula eigenstates move by dt^2 a_el and
    dt^2 dw_el of elastic_shift.py. On 4^3 the Hellmann-Feynman and the difference form of dw_el agree and the elastic line is the Lanczos one."""
    from scipy.linalg import expm, logm
    import elastic_shift as es
    r = es.run(3, 2, log=quiet); m = fe.Few(3, 2); M = m.V.size; I = np.eye(M, dtype=complex); V = np.diag(m.V); dt = 0.002; low = []
    for q in (0, 1):
        K = np.array([m.K(I[:, i].copy(), q) for i in range(M)]).T
        S = expm(-0.5j * dt * V) @ expm(-1j * dt * K) @ expm(-0.5j * dt * V); H = 1j / dt * logm(S); e, u = np.linalg.eigh((H + H.conj().T) / 2); low.append((e[0], u[:, 0]))
    A_dt = abs(np.vdot(low[1][1], m.J(low[0][1]))) ** 2; om_dt = low[1][0] - low[0][0]
    assert abs((A_dt - r["A_el"]) / dt ** 2 / r["a_el"] - 1) < 0.02 and abs((om_dt - r["omega_el"]) / dt ** 2 / r["dw_el"] - 1) < 0.02
    assert abs(r["a_el_current"]) <= r["a_el_current_bound"] * (1 + 1e-9)
    r4 = es.run(3, 4, triton, log=quiet)
    assert abs(r4["dw_el"] / r4["dw_el_difference"] - 1) < 1e-3 and abs(r4["A_el"] - triton["elastic_weight"]) < 1e-6 and abs(r4["omega_el"] - triton["recoil_energy"]) < 1e-5
    sp = {round(x["tau"], 3): x for x in r4["split"]}
    assert abs(sp[0.0]["inelastic"] - abs(r4["a_el"])) < 1e-2 * abs(r4["a_el"])           # S = 1 for 3H: the static parts cancel
    assert sp[0.2]["elastic"] + sp[0.2]["inelastic"] >= sp[0.2]["total"]


def test_elastic_fit():
    """A single exponential is returned by the fit used for the Euclidean correlator."""
    b = np.array([0.1, 0.15, 0.2, 0.3, 0.4, 0.5]); f = mt.fit_elastic(b, 0.62 * np.exp(-0.3 * b), 0.002 * np.ones(6), 0.2, 0.5)
    assert abs(f["A_el"] - 0.62) < 1e-9 and abs(f["omega"] - 0.3) < 1e-9 and f["points"] == 4


def test_result_files():
    """The step in the rerun inputs is the one of step_result.json, nothing else differs from the committed inputs, and the stated margins hold."""
    p = os.path.join(HERE, "step_result.json")
    if not os.path.exists(p) or not os.path.exists(os.path.join(HERE, "inputs", "c12_target_inputs.json")):
        pytest.skip("analysis not run")
    res = json.load(open(p)); new = json.load(open(os.path.join(HERE, "inputs", "c12_target_inputs.json")))
    old = json.load(open(os.path.join(HERE, "..", "c12_target_study", "c12_target_inputs.json")))
    assert new["dt"] == [res["dt"]["central"], res["dt"]["unfavorable"], res["dt"]["favorable"]]
    assert all(new[k] == old[k] for k in ("w", "gamma2", "gap"))
    assert res["dt"]["unfavorable"] <= res["dt"]["central"] <= res["dt"]["favorable"]
    c = res["dt"]["central"]
    assert all(x["c_max"] * c ** 2 <= res["allowance"] for x in res["cases"])               # every exact case is inside at the central step
    assert res["c12"]["unfavorable"]["c_max"] * c ** 2 <= res["allowance"]                 # and so is the unfavorable 12C estimate
    assert res["c12"]["unfavorable"]["c_max"] < max(x["c_max"] for x in res["cases"])
    rows = json.load(open(os.path.join(HERE, "counts_step.json")))["rows"]
    assert rows["best | central"]["T_shot"] < 2.56e7 and rows["best | central"]["campaign_yr"] < 0.175
