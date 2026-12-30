"""Ch. 9 (app06_chiral_gauge.tex, CH91121 redraft 2026-11-21): every number the chapter prints, against the model
and against the chapter text.

The 2028 benchmark is anomaly inflow on the 4 x 16 Wilson slab in a classical U(1) field; the 2033 target is the gauged
3-4-5-0 ladder at 48 x 4, conditional on the mirror gap. Three kinds of test:
  model      the counts, shots and walls from the ported counting logic (v6_count.py, count2033.py), at the printed
             precision, and the emulated constants the model carries (INFLOW_EMULATION, LADDER_EMULATION);
  emulation  the small free-fermion emulations rerun here (estimates/ch09_emulation.py: the 128-mode slab circuit, the
             768-mode static calibration, the 32 x 4 Ehrenfest run) against those constants, and the outputs of the
             runs too large to repeat (applications/ch09_chiral_gauge/*/ *.out) parsed against them;
  text       each printed fragment, built from the model's numbers, must occur in the chapter. They skip when the
             .tex is not beside the tree (sync_paper.sh puts it there).
Printed numbers the model does not reproduce are strict xfails naming the discrepancy, so a fix flips them.
The retired instances are pinned in test_ch09_records.py.
"""

import dataclasses
import inspect
import math
import re
from pathlib import Path

import pytest

from estimates import common as c
from estimates import ch09_chiral_gauge as m

ROOT = Path(m.__file__).resolve().parents[1]
APPS = ROOT / "applications" / "ch09_chiral_gauge"
TEX = Path(m.__file__).resolve().parents[2] / "applications" / "app06_chiral_gauge.tex"


@pytest.fixture(scope="module")
def a():
    return m.Assumptions()


@pytest.fixture(scope="module")
def r28(a):
    return m.model(a, "2028")


@pytest.fixture(scope="module")
def r33(a):
    return m.model(a, "2033")


@pytest.fixture(scope="module")
def i28(r28):
    return r28.intermediates


@pytest.fixture(scope="module")
def i33(r33):
    return r33.intermediates


@pytest.fixture(scope="module")
def tex():
    if not TEX.exists():
        pytest.skip("app06_chiral_gauge.tex is not beside the tree (run through sync_paper.sh)")
    return re.sub(r"[ \t]+", " ", TEX.read_text())


def sci(x, d=1):
    """Chapter spelling of x at d decimals: 9.4\\times 10^{4}."""
    mant, e = c._mantissa(x, d)
    return rf"{mant:.{d}f}\times 10^{{{e}}}"


def r(x, d):
    return f"{x:.{d}f}"


def _half_up(x, d):
    """x at d decimals, halves rounded up on the decimal spelling of x: 1.95 -> 2.0 (the float format gives 1.9)."""
    from decimal import Decimal, ROUND_HALF_UP
    return str(Decimal(repr(x)).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))


def out(path):
    p = APPS / path
    if not p.exists():
        pytest.skip(f"{p} not found")
    return p.read_text()


# =========================================================================================================== #
# Contract, switches, provenance
# =========================================================================================================== #

def test_published_is_the_box_as_printed():
    assert m.PUBLISHED["2028"].lq == (202, 202) and m.PUBLISHED["2028"].hard_ops == (7.4e4, 8.4e4)
    assert m.PUBLISHED["2033"].lq == (833, 833) and m.PUBLISHED["2033"].hard_ops == (7.7e8, 7.7e8)
    assert set(m.PUBLISHED) == {"2028", "2033"} and m.DISPUTED == {}
    assert m.PUBLISHED_RECORD["2028"].lq == (250, 250) and m.PUBLISHED_RECORD["2033"].lq == (1235, 1235)


def test_both_boxes_reproduce(r28, r33):
    for era, res in (("2028", r28), ("2033", r33)):
        p = m.PUBLISHED[era]
        assert c.close(res.lq, p.lq, p.rel_tol) and c.close(res.hard_ops, p.hard_ops, p.rel_tol), (era, res.hard_ops)


def test_default_is_the_redraft_and_the_records_stay_reachable(a, r28, r33):
    assert a.instance_2028.value == "inflow" and a.instance_2033.value == "ladder"
    assert r28.intermediates["instance"] == "inflow" and r33.intermediates["instance"] == "ladder"
    rec = dataclasses.replace(a, instance_2028=c.Assumed("domain_wall", "record"), instance_2033=c.Assumed("su2_higgs", "record"))
    assert m.model(rec, "2028").lq == (250, 250) and m.model(rec, "2033").lq == (1235, 1235)
    with pytest.raises(ValueError):
        dataclasses.replace(a, instance_2028=c.Assumed("vector", "no such instance"))
    with pytest.raises(ValueError):
        m.model(a, "codesign")


def test_every_new_assumption_is_read_by_the_model():
    names = [f.name for f in dataclasses.fields(m.Assumptions)]
    new = names[names.index("instance_2028"):]
    src = "".join(inspect.getsource(f) for f in (
        m.model, m._model_2028_inflow, m._model_2033_ladder, m.inflow_layer_groups, m.inflow_preparation, m.inflow_cost,
        m.inflow_depth, m._shot_wall, m.inflow_shots, m.ladder_fermion_sweep, m.ladder_gauge_sweep, m.ladder_depth, m.ladder_instance,
        m.ladder_physics))
    assert [n for n in new if f"a.{n}" not in src] == []


def test_provenance_of_the_new_constants():
    for table in (m.INFLOW_EMULATION, m.INFLOW_STATED, m.LADDER_EMULATION, m.CH09_ALTERNATIVES):
        for k, v in table.items():
            assert isinstance(v, c.Tagged) and v.src, k
    for k, v in m.INFLOW_EMULATION.items():
        assert v.src.startswith(m.INFLOW_SRC) and v.prov is c.Provenance.STATED, k
    for k, v in m.LADDER_EMULATION.items():
        assert v.src.startswith(m.LADDER_SRC), k
    a = m.Assumptions()
    assert a.ladder_ramp_per_column.prov is c.Provenance.ASSUMED       # 'which we have not emulated'
    assert a.toffoli_convention.value == "textbook" and a.rot_synthesis.value == "rus"      # the records (Ch. 6 reads it)
    assert a.headline_toffoli_convention.value == "and" and c.T_PER_TOFFOLI["and"] == 4    # ruling 2026-12-20 (R1)
    assert a.meas_layer_s.value == c.MEAS_LAYER_TIME_S


def test_breakdowns_sum_to_the_headline(r28, r33):
    assert r28.breakdown_total() == pytest.approx(r28.hard_ops[0], rel=1e-12)
    assert r33.breakdown_total() == pytest.approx(r33.hard_ops[0], rel=1e-12)
    statuses = {p.name: p.status for p in r33.breakdown}
    assert statuses["six_fermion_rotations"] is c.CircuitStatus.CONJECTURE
    assert all(p.status is not c.CircuitStatus.COMPILED for p in r33.breakdown)      # nothing compiled at 2033


def test_depth_exports(r28, r33, i28, i33):
    assert i28["f_star"] == pytest.approx((i28["t_per_shot"][0] / i28["t_depth_per_shot"][1],
                                           i28["t_per_shot"][1] / i28["t_depth_per_shot"][0]))
    assert min(i28["f_star"]) >= 10                       # the printed F* = N_T / D_T at 202 LQ
    d, m_, dr = i28["t_depth_per_shot"], i28["meas_layers_per_shot"], i28["reaction_depth_per_shot"]
    assert dr == pytest.approx((d[0] + m_[0], d[1] + m_[1]))   # D_R = D_T + D_M (ruling 2026-12-20)
    # MD1223-08-N (2026-12-23): was 'serial_t_count_bound' with t_depth_per_shot, f_star, floor_wall_s and
    # factories_for_1yr None
    assert i33["depth_status"] == "layer_schedule"
    d, m_, dr = i33["t_depth_per_shot"], i33["meas_layers_per_shot"], i33["reaction_depth_per_shot"]
    assert dr == pytest.approx((d[0] + m_[0], d[1] + m_[1]))
    assert i33["f_star"] == pytest.approx((r33.hard_ops[0] / d[1], r33.hard_ops[0] / d[0]))
    assert i33["floor_wall_s"] == pytest.approx(tuple(1900 * x * 1e-5 for x in dr))
    assert r33.wall_time_s == i33["wall_campaign_s"]


def test_instance_rows(a, r28, r33):
    (row28,), (row33,) = m.INSTANCE_ROWS(a, "2028", r28), m.INSTANCE_ROWS(a, "2033", r33)
    assert row28[0] == "2+1D Wilson slab 4x16, anomaly inflow in a classical U(1) field" and row28[1] == (202, 202)
    assert row33[0] == "gauged 3-4-5-0 ladder 48x4, Z_256 holonomy" and row33[1] == (833, 833)
    assert row33[3]["conditional"] is True and "mirror gap" in row33[3]["note"]
    assert not row28[3].get("conditional", False)


# =========================================================================================================== #
# 2028: counts (v6_count.py R1 at 20 sweeps)
# =========================================================================================================== #

def test_2028_register(r28, i28):
    assert (i28["lq_fermion"], i28["lq_adder"], i28["lq_synthesis"]) == (128, 62, 12)
    assert r28.lq == (202, 202) == (128 + 62 + 12,) * 2
    assert i28["lq_adder"] == 2 * c.hwp_ancilla(32) and i28["hwp_chunk"] == 32
    assert i28["n_fermions"] == 64 and i28["n_modes"] == 128


def test_2028_term_counts_by_hand(a):
    lg = m.inflow_layer_groups(a, 1, 2)
    names = [n for n, _ in lg]
    assert names == ["on-site, 2 Z per site", "x-even hops", "x-odd hops", "y-even hops", "link phase before x layers",
                     "link phase after x layers"]                 # one sweep, merged: no y-odd layer, one on-site layer
    full = dict(m.inflow_layer_groups(dataclasses.replace(a, inflow_merged_boundary=c.Assumed(False, "unmerged")), 1, 2))
    assert full["on-site, 2 Z per site"] == [32] * 4 and full["y-odd hops"] == [32] and full["x-even hops"] == [32, 32]
    c20 = m.inflow_cost(a)
    assert (c20["rot_ramp"], c20["tof_ramp"], c20["frames"]) == (1284, 6634, 10240)
    assert c20["per_sweep"]["frame_t"] == 512 == 4 * 64 * 2
    pr = c20["prep"]
    assert (pr["givens"], pr["rot"], pr["t_exact"]) == (256, 640, 576)
    assert c20["n_rot"] == 1924 and c20["eps_rot"] == pytest.approx(math.sqrt(1e-2 / 1924))
    assert c20["t_rot"] == pytest.approx(1.15 * math.log2(1 / c20["eps_rot"]) + 9.2)
    assert c20["T"] == pytest.approx(1284 * c20["t_rot"] + 4 * 6634 + 10240 + 640 * c20["t_rot"] + 576)
    assert round(c20["t_prep"], -2) == 12900                       # 'Preparation 640 rotations + 576 T = 1.29e4 T'


def test_2028_t_per_shot(r28, i28, a):
    # 4 T per AND (ruling 2026-12-20); at 7 T these were 94,375 and 107,896
    assert round(i28["t_per_shot"][0]) == 74473 and round(i28["t_per_shot_dw_control"]) == 84274
    assert r28.hard_ops == (i28["t_per_shot"][0], i28["t_per_shot_dw_control"])
    assert sci(r28.hard_ops[0]) == r"7.4\times 10^{4}" and sci(r28.hard_ops[1]) == r"8.4\times 10^{4}"
    assert r(i28["dw_control_over_target"], 2) == "0.84" and a.envelope_2028.value == 1e5   # the longest circuit fits
    # the v6.out lines
    v6 = out("inflow_2028/v6.out")
    assert "T per shot 7.4473e+04" in v6 and "T per shot 7.0956e+04" in v6
    assert "8.427e+04" in out("inflow_2028/v7.out")


def test_2028_depth_and_variant(i28):
    lo, hi = i28["t_depth_per_shot"]
    assert (round(lo), round(hi)) == (4206, 6978)
    assert (r(lo / 1e3, 1), r(hi / 1e3, 1)) == ("4.2", "7.0")
    assert (round(i28["f_star"][0]), round(i28["f_star"][1])) == (11, 18)
    assert i28["meas_layers_per_shot"] == (1320, 4092)               # one erasure layer per adder layer
    assert tuple(r(x / 1e3, 1) for x in i28["reaction_depth_per_shot"]) == ("5.5", "11.1")
    # printed '14--22' (13.5 to 22.4, rounded; the draft truncated to 13, corrected on card CH9R-5 2026-11-21)
    v = i28["depth_limited_variant"]
    assert sorted(v) == [160, 165]
    assert (r(v[160]["f_star"][0], 1), r(v[160]["f_star"][1], 1)) == ("2.3", "2.7")
    assert (r(v[160]["shot_s"][0], 2), r(v[160]["shot_s"][1], 2)) == ("0.30", "0.39")
    assert (r(v[165]["f_star"][0], 1), r(v[165]["f_star"][1], 1)) == ("6.6", "11.0")
    v6 = out("inflow_2028/v6.out")
    assert "D_T     4206 -     6978" in v6 and "D_M  1320 -  4092; D_R     5526 -    11070" in v6


def test_2028_shots_and_walls(i28, r28, a):
    sh = i28["shots_split"]
    assert sh["first"] == {"signal": 21, "dw_control": 20, "trivial": 8} and i28["shots_first_result"] == 49
    assert sh["campaign"] == {"signal": 181, "dw_control": 180, "trivial": 65, "L3": 65, "L4": 87, "R5": 181}
    assert i28["shots_campaign"] == 759 and sci(759) == r"7.6\times 10^{2}"
    assert sh["sum_allocation_10pct"] == (65, 87, 109)          # the optimal L5 share; the campaign runs R5 at its own 10%
    # walls at both ends of D_R (ruling 2026-12-20): count-limited low end, reaction-limited high end
    assert tuple(round(x * 1e3) for x in i28["shot_time_band_s"]) == (75, 111)
    assert i28["shot_time_s"] == i28["shot_time_band_s"][1]
    assert tuple(r(x, 1) for x in i28["wall_first_result_s"]) == ("3.9", "5.4")
    assert tuple(r(x / 60, 1) for x in i28["wall_campaign_s"]) == ("1.0", "1.4")
    assert tuple(round(x) for x in i28["wall_campaign_s"]) == (58, 84) and r28.wall_time_s == i28["wall_campaign_s"]
    assert (i28["eps_first"], i28["eps_campaign"]) == (0.30, 0.10)
    assert r28.epsilon_l[0] == pytest.approx(0.1 / i28["t_per_shot_dw_control"])
    assert sci(r28.epsilon_l[0]) == r"1.2\times 10^{-6}" and sci(r28.epsilon_l[1]) == r"1.3\times 10^{-6}"
    assert "first result 49 shots 3.9-5.4 s; campaign 759 shots 58-84 s" in out("inflow_2028/v7.out")


# =========================================================================================================== #
# 2028: emulated physics (constants, the .out files, and the rerun)
# =========================================================================================================== #

def test_2028_printed_physics(i28):
    assert r(-i28["dN_wall"], 2) == "1.03" and r(i28["dN_rows12"], 2) == "1.00" and r(i28["dN_far"], 2) == "0.03"
    assert r(-i28["dN_wall_slow_exact"], 2) == "0.99" and r(i28["dN_far_dw_control"], 2) == "1.06"
    assert r(i28["dN_wall_trivial"], 3) == "0.011"
    assert i28["row_mean_ramp_off"] == 16 and r(i28["row_variance"], 1) == "1.9"
    assert r(-i28["trotter_error_wall"], 3) == "0.012"
    assert tuple(r(x, 2) for x in i28["dN_trivial_dt030"]) == ("0.07", "0.09")
    assert round(100 * i28["schedule_spread_rms"][20]) == 5 and round(100 * i28["schedule_spread_rms"][16]) == 11
    assert r(abs(i28["anomaly_sum_free"]), 3) == "0.000" and r(i28["anomaly_sum_same_chirality"], 1) == "-10.3"
    assert i28["anomaly_arithmetic"] == 0 == 9 + 16 - 25
    assert max(i28["linearity"]) - min(i28["linearity"]) < 1e-3   # 'The response is linear in q theta'
    assert r(i28["theta_common"] / math.pi, 1) == "0.4"           # 2 pi / 5
    # card R4-ch09-N04 (2026-12-21): the split is emulated (exact H at this ramp against the slow limit, v8.out and
    # v3.out, and the circuit against exact H, v8.out). It was stated as 4% and 2%.
    assert (i28["quantization_error"], r(i28["ramp_time_error"], 3), r(i28["trotter_error_frac"], 3)) == (0.05, "0.026", "0.012")
    # card R4-ch09-N05-F (2026-12-22): the product of the chapter's 20-sweep ramp, v10.out (was 1.6, the 16-sweep one)
    assert i28["ramp_time_x_level_spacing"] == 1.95 and i28["ramp_time"] == 5.0


def test_2028_row0_only(i28):
    # the draft prints 0.55 (test_text_2028_row0_only, strict xfail): that is the 16-sweep value (v2.out E, -0.553);
    # the 20-sweep circuit gives 0.562 (v8.out)
    assert r(-i28["dN_wall_row0_only"], 2) == "0.56"


def test_2028_constants_match_the_outputs():
    v8 = out("inflow_2028/v8.out")
    assert "n=20 4x16 signal circuit: [-1.029  0.495  0.501  0.033]" in v8
    assert "n=20 DW circuit: [-1.063 -0.006  0.006  1.063]" in v8
    assert "n=20 rows (0,): [-0.562  0.524  0.031  0.007]" in v8
    assert "sums: {L3,L4,R5} [-0.     0.002 -0.001 -0.001]  {L3,L4,L5} [-10.295" in v8
    assert "trivial M=-1, n=20, dt=0.25/0.3: 0.01114474101850682 0.06544974361987599" in v8
    v5 = out("inflow_2028/v5.out")
    assert "rms dev from -1: 0.050" in v5 and "rms dev from -1: 0.110" in v5
    assert "sin2    dt=0.25 hold=0: -1.029 +0.997 +0.033 | +1.063 | 0.011 | exact-H wall -1.018 (Trotter error -0.012)" in v5
    v3 = out("inflow_2028/v3.out")
    assert "signal: wall row       var 1.91: 30% ->   21 shots, 10% ->  181 shots" in v3
    assert "standard error 10% of 10.3 on the sum: shots per species L3,L4,L5 = [ 65  87 109]" in v3
    assert "n=32: DW [-1.014 -0.002  0.002  1.014]   signal [-0.991" in v3
    assert "max |N_s - 16| with the ramp off: 3.4283687000424834e-13" in out("inflow_2028/v9.out")


@pytest.fixture(scope="module")
def slab():
    pytest.importorskip("numpy")
    pytest.importorskip("scipy")
    from estimates import ch09_emulation as e
    return e


def test_2028_emulation_rerun(slab):
    """The counted circuit, emulated exactly (128 modes, 20 sweeps): every INFLOW_EMULATION constant."""
    b = slab.slab_benchmark()
    E = {k: v.value for k, v in m.INFLOW_EMULATION.items()}
    for key in ("signal_rows", "dw_rows", "trivial_rows"):
        assert b[key] == pytest.approx(E[key], abs=1e-6), key
    assert b["r5_rows"] == pytest.approx(tuple(-x for x in E["signal_rows"]), abs=1e-6)   # opposite chirality: exactly -
    assert (b["l3_rows"][0], b["l4_rows"][0], b["row0_only_rows"][0], b["exact_pw_rows"][0]) == pytest.approx(
        (E["l3_wall"], E["l4_wall"], E["row0_only_wall"], E["exact_pw_wall"]), abs=1e-6)
    for key in ("var_signal_wall", "var_dw_far", "var_trivial_wall", "var_r5_wall", "var_l3_wall", "var_l4_wall"):
        assert b[key] == pytest.approx(E[key], abs=1e-6), key
    assert max(abs(x) for x in b["ramp_off_rows"]) < 1e-10 and b["ramp_off_var_wall"] == pytest.approx(E["ramp_off_var"], abs=1e-6)
    assert b["trivial_dt030_max"] == pytest.approx(E["trivial_dt030"][0], abs=1e-6)


def test_2028_emulation_controls_and_checks(slab):
    import numpy as np
    L, W = 16, 4
    a_rows = slab._a_of(0.7, L, W, (0, 1))
    assert np.abs(slab.slab_h(L, W, a_rows) - slab.slab_h_literal(L, W, a_rows)).max() < 1e-12   # layers = eq. (e1)
    E = {k: v.value for k, v in m.INFLOW_EMULATION.items()}
    pw32, _ = slab.slab_run(n=32, mode="pw")
    assert pw32[0] == pytest.approx(E["slow_exact_wall"], abs=1e-6)
    t16, _ = slab.slab_run(n=16, dt=0.30, M=-1.0)
    assert float(np.abs(t16).max()) == pytest.approx(E["trivial_dt030"][1], abs=1e-6)
    v, _ = slab.slab_run(n=20, rows=(0, 1), M=-1.0, r=-1.0)
    assert v == pytest.approx(-np.array(E["signal_rows"]), abs=1e-6)
    p0, _ = slab.slab_ground(L, W)
    assert slab.slab_rows(p0, L, W) == pytest.approx([16.0] * 4, abs=1e-12)


def test_2028_schedule_spread_rerun(slab):
    E = m.INFLOW_EMULATION["schedule_spread"].value
    assert slab.slab_schedule_spread(20) == pytest.approx(E[20], abs=1e-5)
    assert slab.slab_schedule_spread(16) == pytest.approx(E[16], abs=1e-5)


# =========================================================================================================== #
# 2033: counts (count2033.py)
# =========================================================================================================== #

def test_2033_register(r33, i33):
    assert (i33["lq_fermion"], i33["lq_holonomy"], i33["lq_arithmetic"], i33["lq_ancilla"]) == (768, 8, 25, 32)
    assert r33.lq == (833, 833) and i33["holonomy_order"] == 256 and i33["n_modes_2033"] == 768


def test_2033_sweep_and_shot(r33, i33, a):
    assert (i33["n_ramp_sweeps"], i33["n_evol_sweeps"]) == (6000, 950)
    assert (i33["rot_per_sweep"], i33["tof_per_sweep"], i33["t_direct_per_sweep"]) == (2856, 7630, 2688)
    assert sci(i33["t_per_sweep"], 2) == r"1.10\times 10^{5}"
    assert round(r33.hard_ops[0], -4) == 769000000 and sci(r33.hard_ops[0]) == r"7.7\times 10^{8}"   # 4 T per AND
    p = i33["parts"]
    assert (sci(p["hops"], 2), sci(p["coulomb"], 2), sci(p["six_fermion"], 1)) == (
        r"3.10\times 10^{8}", r"3.91\times 10^{8}", r"4.7\times 10^{7}")
    assert (round(100 * i33["share_hops"]), round(100 * i33["share_coulomb"])) == (40, 51)   # '40% and 51%'
    assert round(100 * i33["share_six_fermion"]) == 6 and i33["share_ramp"] > 0.8   # '6%', 'most of the 2033 shot'
    assert sci(r33.epsilon_l[0]) == r"1.3\times 10^{-10}"
    assert i33["ramp_time"] == pytest.approx(6.25 * 48) and i33["dt"] == 0.05
    assert i33["evolution_period_check"] == pytest.approx(1.0, abs=0.01)     # 47.5 = 1.5 periods at omega = 0.20
    co = out("ladder_2033/count_final.out")
    assert "T per shot 7.690e+08 = 0.77 x 1e9;  eps_l = 0.1/T = 1.3e-10" in co
    assert "768 fermion + 33 gauge and arithmetic + 32 phasing/synthesis = 833" in co


def test_2033_shots_and_walls(r33, i33):
    assert (i33["shots_first_result"], i33["shots_campaign"]) == (40, 1900)
    assert i33["shots_campaign_split"] == (960, 480, 240, 220)
    # MD1223-08-N (2026-12-23): was '8.5' h and '16.9' d, the serial T-count walls
    assert tuple(r(x / 3600, 0) for x in i33["wall_first_result_s"]) == ("11", "16")
    assert tuple(r(x / 86400, 0) for x in i33["wall_campaign_s"]) == ("22", "32")
    assert tuple(r(x / 60, 0) for x in i33["shot_time_band_s"]) == ("17", "25")
    assert i33["wall_campaign_s"] == pytest.approx(tuple(x + 1900 * 1e-4 for x in i33["floor_wall_s"]))   # depth-limited
    assert (i33["eps_omega_first"], i33["eps_R_first"]) == (0.06, 0.12)
    assert i33["eps_R_first"] == pytest.approx(2 * i33["eps_omega_first"])   # R ~ omega^2 (CH9R-5)
    assert i33["eps_R_from_omega"] == pytest.approx(0.12)   # R ~ omega^2; the printed 11% is the study's
    assert "R to 12%" in m.Assumptions().ladder_shots_first.note   # 2026-12-28: the note quotes the chapter, not the study
    assert i33["g_target"] == 5.5 and i33["g_campaign"] == (4.0, 7.0) and i33["kick_units"] == 2
    assert i33["evolution_periods"] == 1.5


def test_2033_depth(r33, i33, a):
    """MD1223-08-N (2026-12-23): the layers of one sweep on the clean qubits of the 833-LQ register."""
    s, n = i33["layers_per_sweep"], i33["n_sweeps"]
    assert i33["clean_pools"] == (32 + 8 + 9, 32 + 9, 32 + 8)
    assert (s["hops"]["rot"], s["six_fermion"]["rot"], s["coulomb"]["rot"]) == (156, 14, 96)
    assert s["sweep"] == {"rot": 266, "tof": (3720, 7010), "meas": (3712, 7002)}
    assert i33["prep_rotation_layers"] == (2448, 2550)
    for e in (0, 1):
        want = n * (266 * i33["t_per_rotation"] + s["sweep"]["tof"][e]) + i33["prep_rotation_layers"][e] * i33["t_per_rotation"]
        assert i33["t_depth_per_shot"][e] == pytest.approx(want)
    assert tuple(r(x / 1e8, 2) for x in i33["t_depth_per_shot"]) == ("0.76", "0.99")
    assert (r(i33["f_star"][0], 1), r(i33["f_star"][1], 0)) == ("7.8", "10")
    # the register does not move, and the ancillas alone would give one rotation in flight in the hops
    only = m.model(dataclasses.replace(a, ladder_idle_arithmetic=c.Assumed(False, "test")), "2033")
    assert only.lq == r33.lq and only.hard_ops == r33.hard_ops
    assert only.intermediates["layers_per_sweep"]["hops"]["rot"] == 936 == 6 * 156
    assert tuple(r(x / 86400, 0) for x in only.wall_time_s) == ("55", "65")
    assert [m.ladder_e2_rounds(8, pool) for pool in (32, 40, 64)] == [2, 2, 1]


def test_2033_layer_schedule_record(i33):
    """MD1223-08-N (2026-12-23): the model's layers are those the record script derives from ladder.bonds and
    ed_smg.Model.build_int, and the stored json is the script's output."""
    import json
    stored = json.loads(out("ladder_2033/layer_schedule.json"))
    now = json.loads(json.dumps(_script("ladder_2033/layer_schedule.py").derive()))
    layers = json.loads(json.dumps({k: v for k, v in i33["layers_per_sweep"].items() if k != "sweep"}))
    for x in (stored, now):
        assert x["card"] == "MD1223-08-N" and x["date"] == "2026-12-23"
        assert x["layers_per_sweep"]["derived"] == x["layers_per_sweep"]["model"] == layers
        assert tuple(x["clean_pools"]["derived"]) == tuple(x["clean_pools"]["model"]) == i33["clean_pools"]
        assert x["ancillas_if_every_hop_class_ran_at_once"] == 24 * (31 + 6) == 888
        assert len(x["hop_classes"]) == 8 and list(x["six_fermion_classes"].values()) == [24] * 4
    effects = stored.pop("effect_on_2033"), now.pop("effect_on_2033")
    assert stored == now and effects[0].keys() == effects[1].keys()
    for name, e in effects[0].items():
        assert e.keys() == effects[1][name].keys()
        for k, v in e.items():
            assert v == pytest.approx(effects[1][name][k], rel=1e-9), (name, k)


def test_2033_variants(i33):
    v16, v64 = i33["variants"]["16x4"], i33["variants"]["64x4"]
    assert (v16["lq"], sci(v16["t_per_shot"]), r(v16["mirror_gap_needed"], 2)) == (321, r"1.1\times 10^{8}", "0.79")
    assert (v64["lq"], sci(v64["t_per_shot"]), r(v64["mirror_gap_needed"], 2)) == (1089, r"1.3\times 10^{9}", "0.20")
    assert r(v64["over_target"], 1) == "1.3"
    assert r(i33["mirror_gap_needed"], 2) == "0.26"
    co = out("ladder_2033/count_final.out")
    assert "T per shot 1.065e+08" in co and "T per shot 1.332e+09 = 1.33 x 1e9" in co


# =========================================================================================================== #
# 2033: emulations and the classical baseline
# =========================================================================================================== #

def test_2033_printed_physics(i33):
    assert (i33["R_chiral"], i33["R_mirror"]) == (50, 100)
    R = i33["R_free_mirror"]
    assert (r(R[0.01], 1), r(R[0.0025], 1)) == ("94.4", "98.7")
    assert tuple(round(x) for x in i33["edge_slope_ratio"]) == (-3, -4, 5)
    assert (r(i33["far_row_slope_af"], 3), r(i33["far_row_slope_control"], 2)) == ("0.001", "50.85")
    tab = dict(i33["R_vs_mirror_gap"])
    assert [round(R_) for _, R_ in i33["R_vs_mirror_gap"][:3]] == [100, 79, 58]
    gaps = [g for g, _ in i33["R_vs_mirror_gap"]]
    assert [r(g, 2) for g in gaps[1:4]] == ["0.07", "0.14", "0.27"] and r(gaps[4], 1) == "0.5"
    assert (r(tab[gaps[3]], 1), r(tab[gaps[4]], 1)) == ("50.4", "50.0")
    ed = i33["R_ed_4x2"]
    assert (r(ed[("af", 6)], 1), r(ed[("ctl", 6)], 1)) == ("93.1", "105.0")
    assert (r(ed[("af", 0)], 1), r(ed[("af", 4)], 1), r(ed[("ctl", 4)], 1)) == ("118.0", "109.4", "117.8")
    assert r(100 * i33["ehrenfest_error_4x2"], 1) == "1.7"
    assert round(100 * i33["trotter_gap_shift_2x2"]) == 4
    assert r(i33["R_slab_copy_rule"], 1) == "68.5"
    assert i33["ed_mode_limit"] == 32
    assert i33["dmrg_40x2_bond_dim"] == (6000, 8000) and i33["dmrg_8x4_bond_dim"] == 17500


def test_2033_constants_match_the_outputs():
    eh = out("ladder_2033/ehrenfest.out")
    assert "32x4 arm=af mask=all rows e2=0.01 kick=2: omega=0.5481 damping=+0.00005 R=94.38" in eh
    assert "32x4 arm=af mask=all rows e2=0.0025 kick=2: omega=0.2802 damping=+0.00000 R=98.67" in eh
    assert "slopes dN/(theta/2pi): near rows [-3.0508 -4.0677  5.0845]" in eh
    assert "gauge charge slope near -50.846, far +50.846" in eh and "R=68.53" in eh
    ed = out("ladder_2033/ed_table.out")
    assert "g= 6 arm=af : E0=-29.925708  E0''=7.4120  R=  93.14" in ed
    assert "g= 6 arm=ctl: E0=-30.134389  E0''=8.3526  R= 104.96" in ed
    ef = out("ladder_2033/emu_free.out")
    assert "quantum rotor omega = 0.5943" in ef and "Ehrenfest omega = 0.6044" in ef
    assert "first order, step dt: gaps [0.43905 0.67286 1.57393], rel err [0.03963" in out("ladder_2033/trotter_test.out")
    cm = out("ladder_2033/calib_mass.out")
    for line in ("Lx= 48 m= 0.00: R=4.003", "Lx= 48 m= 0.10: R=3.146", "Lx= 48 m= 0.20: R=2.322", "Lx= 48 m= 0.40: R=2.015",
                 "Lx= 48 m= 0.80: R=2.001"):
        assert line in cm, line


def test_2033_calibration_rerun(slab):
    """The solvable gapped mirror at 48 x 4 (768 modes): R against the mirror gap."""
    for (gap, R), mass in zip(m.LADDER_EMULATION["R_vs_mirror_gap"].value, (0.0, 0.1, 0.2, 0.4, 0.8)):
        R_, gB, gA, g_ = slab.calib_static(48, mass)
        assert R_ == pytest.approx(R, abs=0.01) and g_ == pytest.approx(gap, abs=1e-4), mass
        assert gA == pytest.approx(2 * math.pi * 2.0 / 48 / 2, rel=0.01)      # lowest edge level: half the spacing


def test_2033_ehrenfest_rerun(slab):
    """Free mirror, classical holonomy, 32 x 4, e^2 = 0.01, kick 2 (about 20 s)."""
    res = slab.ehrenfest(32, "af", 0.01, 2, 60.0)
    E = m.LADDER_EMULATION
    assert res["R"] == pytest.approx(E["R_free_mirror"].value[0.01], abs=0.01)
    assert res["slopes_near"] == pytest.approx(E["edge_slopes"].value, abs=1e-4)
    assert abs(res["charge_slope_far"]) == pytest.approx(E["far_row_slope_af"].value, abs=1e-4)
    q = (3, 4, 5)
    ctl = sum(qq * abs(s) for qq, s in zip(q, res["slopes_far"]))     # the control flips the charge-5 sign only
    assert ctl == pytest.approx(E["far_row_slope_control"].value, abs=1e-3)


# =========================================================================================================== #
# Alternatives and the 3+1D paragraph
# =========================================================================================================== #

def test_alternatives(i33):
    alt = i33["alternatives"]
    # card R4-ch09-N02-F (2026-12-22): the recount of count_chain.out, T per sweep at 4 T per Toffoli (was the survey's
    # (113, 147) LQ and 7.6e5-1.15e6 T per shot, which stay in SUMMARY.md below)
    assert alt["zn_chain_lq"] == (79, 115) and alt["zn_chain_t"] == (8.425e3, 2.838e4)
    assert tuple(r(x / 1e4, 1) for x in alt["zn_chain_t"]) == ("0.8", "2.8")                # the chapter's print
    cc = out("alternatives_edge250/count_chain.out")
    assert "+ 1 RUS = 79 LQ" in cc and "+ 1 RUS = 115 LQ" in cc
    assert "one sweep alone: 8.425e+03 T at 4 T per Toffoli" in cc and "one sweep alone: 2.838e+04 T at 4 T per Toffoli" in cc
    assert alt["slab_4x8_dyn_lq"] == 234 and alt["slab_4x8_dyn_t"] == (9.825e4, 1.715e5)   # rerun at 4 T per AND
    cs = out("alternatives_edge250/count_strip.out")
    assert "TOTAL T per shot 9.825e+04 = 0.98 x target 1e+05;  logical qubits 234" in cs
    assert "TOTAL T per shot 1.715e+05 = 1.71 x target 1e+05;  logical qubits 234" in cs
    # 2026-12-28: the source of the T range is the file read above (was a path under SUMMARY.md, which is a file)
    assert (ROOT / m.CH09_ALTERNATIVES["slab_4x8_dyn_t"].src).is_file()
    lo, hi = alt["lq_3p1d_slab"]
    assert (r(lo / 1e4, 1), r(hi / 1e4, 1)) == ("1.4", "3.2") and round(math.log10(lo)) == 4
    assert tuple(r(x / 1e5, 1) for x in alt["lq_3p1d_mirror"]) == ("1.3", "2.2")
    assert alt["classical_mirror_study_L"] == (8, 16) and alt["condition_number_hw"] == (1e3, 1e4)
    s = out("alternatives_edge250/SUMMARY.md")
    assert "113-147 LQ, 7.6e5-1.15e6 T" in s and "234 LQ, 1.1e5 (8 sweeps) to 2.0e5 T (16)" in s


# =========================================================================================================== #
# Records of the referee round of 2026-12-21 (cards R4-ch09-N01, N02, N03, N05, N06, N07)
# =========================================================================================================== #
# Each accepted card asked for a record behind a stated value, not for a new value. The scripts sit beside the
# studies, their stored outputs are parsed here, and a quick recomputation is compared with CH09_RECORD_CHECKS.
# The stated values of the model must not move.

def _script(path):
    """Load a record script of the study folders as a module, without writing bytecode beside it."""
    import importlib.util
    import sys
    p = APPS / path
    if not p.exists():
        pytest.skip(f"{p} not found")
    spec = importlib.util.spec_from_file_location("ch09_record_" + p.stem, p)
    mod = importlib.util.module_from_spec(spec)
    old = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        spec.loader.exec_module(mod)
    finally:
        sys.dont_write_bytecode = old
    return mod


def test_record_checks_name_their_scripts():
    for k, v in m.CH09_RECORD_CHECKS.items():
        assert isinstance(v, c.Tagged) and v.src, k
        if v.prov is c.Provenance.CITED:
            assert v.src.startswith("arXiv:"), k
            continue
        folder, files = v.src.rsplit("/", 1)
        for f in files.split(", "):
            assert (ROOT / folder / f).exists(), (k, f)
    cards = {"N01": m.CH09_ALTERNATIVES["lq_3p1d_slab"], "N02": m.CH09_ALTERNATIVES["zn_chain_lq"],
             "N03": m.CH09_ALTERNATIVES["classical_mirror_study_L"], "N05": m.INFLOW_STATED["ramp_time_x_level_spacing"],
             "N06": m.Assumptions().ladder_shots_first, "N07": m.LADDER_STATED["ed_mode_limit"]}
    for card, tagged in cards.items():
        assert f"R4-ch09-{card} (2026-12-21)" in tagged.note and tagged.prov is c.Provenance.STATED, card
    # follow-up cards of 2026-12-22: the model takes the script's value, the script is the source, the old value is in the note
    follow = {"N02-F": ("zn_chain_lq", m.CH09_ALTERNATIVES, "count_chain.out", "(113, 147)"),
              "N05-F": ("ramp_time_x_level_spacing", m.INFLOW_STATED, "v10.out", "Was 1.6")}
    for card, (key, table, record, old) in follow.items():
        tagged = table[key]
        assert f"R4-ch09-{card} (2026-12-22)" in tagged.note and old in tagged.note and tagged.src.endswith(record), card
        folder, files = tagged.src.rsplit("/", 1)
        assert all((ROOT / folder / f).exists() for f in files.split(", ")), card
    assert "R4-ch09-N02-F (2026-12-22)" in m.CH09_ALTERNATIVES["zn_chain_t"].note
    assert "(7.6e5, 1.15e6)" in m.CH09_ALTERNATIVES["zn_chain_t"].note


def test_record_level_spacing(slab, i28):
    """Cards R4-ch09-N05 and N05-F: ramp time x level spacing. 1.6 was the 16-sweep product, the chapter's 20 sweeps
    give 1.95, printed 2.0, and the model takes it since 2026-12-22."""
    chk = m.CH09_RECORD_CHECKS
    _, e = slab.slab_ground(16, 4)
    gap = float(e[64] - e[63])
    assert r(gap, 4) == r(chk["slab_level_spacing"].value["gap"], 4) == "0.3902"
    for n in (16, 20):
        assert r(n * 0.25 * gap, 2) == r(chk["ramp_time_x_gap"].value[n], 2)
    assert r(chk["ramp_time_x_gap"].value[16], 1) == "1.6"                                            # the survey's value
    assert r(chk["ramp_time_x_gap"].value[20], 1) == "2.0" and i28["ramp_time"] == 5.0                # the chapter's ramp
    # card R4-ch09-N05-F (2026-12-22): the model holds the 20-sweep product at the two decimals of v10.out
    assert r(chk["ramp_time_x_gap"].value[20], 2) == str(i28["ramp_time_x_level_spacing"]) == "1.95"
    assert i28["ramp_time_x_level_spacing"] == pytest.approx(i28["ramp_time"] * gap, abs=5e-3)
    assert _half_up(i28["ramp_time_x_level_spacing"], 1) == "2.0"                                     # the chapter's print
    v10 = out("inflow_2028/v10.out")
    assert "       16       4.00   1.56      1.44    1.57" in v10 and "       20       5.00   1.95      1.80    1.96" in v10
    assert "level spacing, adjacent  (two lowest edge levels of one wall)    = 0.3605" in v10


def test_record_shots_omega(a):
    """Card R4-ch09-N06: omega fitted to sampled shots. The stated 6% at 40 shots is not reproduced (1.9% to 4.1%)."""
    np = pytest.importorskip("numpy")
    chk = m.CH09_RECORD_CHECKS
    s = out("ladder_2033/shots_omega.out")
    assert "48 x 4, R = 50, cosine                  0.1995     1.51    0.912     40    1.9%    1.9%    4.1%" in s
    assert "48 x 4, R = 50, cosine                  0.1995     1.51    0.912    240    0.8%    0.8%    1.6%" in s
    assert "<E^2> = 8.2551, harmonic omega / (2 e^2 Lx) = 7.6637, ratio 1.077" in s
    e2, v, kick, T = float(a.ladder_e2.value), float(a.ladder_velocity.value), int(a.ladder_kick_units.value), \
        float(a.ladder_evolution_time.value)
    om = math.sqrt(e2 * v * 50 / (2 * math.pi))
    sig = math.sqrt(om / (2 * e2 * int(a.ladder_Lx.value)))
    assert sig == pytest.approx(chk["sigma_E_zero_point"].value, abs=1e-3)
    n = int(a.ladder_shots_first.value)
    t = T * (np.arange(n) + 0.5) / n
    cramer_rao = sig / (om * math.sqrt(float(((kick * t * np.sin(om * t)) ** 2).sum())))     # omega alone
    eps = chk["eps_omega_40_shots"].value
    assert cramer_rao == pytest.approx(eps["omega_only"], rel=0.1)
    assert eps["omega_only"] < eps["four_parameter"] < float(a.ladder_eps_omega_first.value) == 0.06
    assert chk["eps_omega_240_shots"].value == pytest.approx(eps["four_parameter"] * math.sqrt(40 / 240), rel=0.1)
    split = a.ladder_shots_campaign.value                                                       # the stated values stay
    assert n == 40 and sum(split) == 1900 and split[0] / 4 == split[1] / 2 == split[2] == 240


def test_record_ed_state_count(i33):
    """Card R4-ch09-N07: 32 modes were diagonalized, the next ring length (48 modes) is above a 50-spin record run."""
    chk = m.CH09_RECORD_CHECKS
    mod = _script("ladder_2033/ed_state_count.py")
    dims = chk["ed_dimension"].value
    assert mod.dimension(4, 2) == (13, dims[32]) and mod.dimension(6, 2)[1] == dims[48]
    assert "# Lx=4 Ly=2 arm=af sectors=13 dim=3.465e+07" in out("ladder_2033/ed_out/af_g0.out") and f"{dims[32]:.3e}" == "3.465e+07"
    assert dims[32] < chk["ed_reference_dimension"].value < dims[48]
    assert i33["ed_mode_limit"] == 32 and i33["n_modes_2033"] == 768
    s = out("ladder_2033/ed_state_count.out")
    assert "  6 x 2     48       29  1.471e+12" in s and "4.6 times the 50-spin run of arXiv:1804.05028" in s


def test_record_chain_count(i33):
    """Cards R4-ch09-N02 and N02-F: a new count of the clock chain. It does not reproduce the survey's 113-147 LQ, and
    the model takes the recount since 2026-12-22."""
    chk = m.CH09_RECORD_CHECKS
    mod = _script("alternatives_edge250/count_chain.py")
    assert mod.chirp_check(4, -2) < 1e-9 and mod.chirp_check(4, -8) < 1e-9
    s4, s8 = mod.sweep(4), mod.sweep(6)
    assert (s4["comps"], s8["comps"]) == (8, 32)                           # 2^(b - 1) Walsh components
    # N = 4 by hand: 3 on-site diagonals in groups of 8, 2 bond diagonals in two layers of 4, 12 additions and 10
    # transforms per site on 8 sites
    assert s4["rot"] == 3 * 8 * 4 + 2 * 8 * 2 * 3 == 192 and s4["tof_hwp"] == 3 * 8 * 7 + 2 * 8 * 2 * 3 == 264
    assert (s4["tof_add"], s4["tof_ft"]) == (8 * 12 * 3, 8 * 10 * 9) and s4["tof"] == 1272 and s8["tof"] == 3536
    lq = (mod.register(4)["lq"], mod.register(6)["lq"])
    assert lq == chk["zn_chain_lq_recount"].value == (79, 115)
    assert (mod.register(4, True)["lq"], mod.register(6, True)["lq"]) == chk["zn_chain_lq_recount_standing"].value
    for b, t in zip((4, 6), chk["zn_chain_t_per_sweep"].value):
        assert mod.t_shot(b, 1, 4)[0] == pytest.approx(t, rel=1e-3)
    s = out("alternatives_edge250/count_chain.out")
    assert "this count, N = 4 to 8: 79-115 LQ (103-139 with the standing phasing ancilla), preparation not counted" in s
    assert "the survey's T range is 58-88 sweeps at N = 4 and 18-27 at N = 8" in s
    alt = i33["alternatives"]                    # card R4-ch09-N02-F (2026-12-22): the model takes the recount
    assert alt["zn_chain_lq"] == lq == (79, 115) and alt["zn_chain_t"] == chk["zn_chain_t_per_sweep"].value
    assert (mod.SURVEY_LQ, mod.SURVEY_T) == ((113, 147), (7.6e5, 1.15e6))   # the survey's values stay on record


def test_record_3p1d_registers(i33):
    """Cards R4-ch09-N01 and N03: the fermion registers are 64 per slab site, the gauge additions have no record."""
    chk = m.CH09_RECORD_CHECKS
    mod = _script("registers_3p1d/count_3p1d.py")
    ferm = tuple(mod.fermion_register(ext, ls) for _, ext, ls in mod.SLAB + mod.MIRROR)
    assert ferm == chk["lq_3p1d_fermion"].value == (12544, 27648, 131072, 221184)
    alt = i33["alternatives"]
    lo, hi = alt["lq_3p1d_slab"]
    assert (lo - ferm[0], hi - ferm[1]) == (1182, 3897)                    # the additions, not reproduced
    assert tuple(r(x / 1e5, 2) for x in ferm[2:]) == tuple(r(x / 1e5, 2) for x in alt["lq_3p1d_mirror"])
    s = out("registers_3p1d/count_3p1d.out")
    assert "all four fermion registers reproduced: True" in s and "NOT REPRODUCED" in s
    assert "6 qubits x 196 links = 1176, remainder 6" in s and "6 qubits x 648 links = 3888, remainder 9" in s
    assert chk["mirror_study_published_L"].value[1] == alt["classical_mirror_study_L"][1] == 16
    note = out("registers_3p1d/README.md")
    for key in ("arXiv:1609.08541", "arXiv:1810.06117", "arXiv:1606.06312", "R4-ch09-N01", "R4-ch09-N03"):
        assert key in note, key


# =========================================================================================================== #
# The chapter text
# =========================================================================================================== #

def _all_in(tex, frags):
    missing = [f for f in frags if f not in tex]
    assert not missing, missing


def _box28(r28, i28):
    lo, hi = i28["t_depth_per_shot"]
    return [
        r"one two-component Wilson species per shot, $M=r=1$, antiperiodic ring of $16$ sites, $4$ open rows",
        r"classical holonomy on rows $0$--$1$, $\sin^2$ ramp to one flux quantum in $20$ second-order sweeps, $\Delta t=0.25$",
        rf"change of the wall-row occupation (${r(i28['dN_wall'], 2)}$ emulated)",
        # MD1223-90-ch09-1 (2026-12-24): First result and Campaign rows, were "to $30\%$ in the first result and $10\%$ in the
        # campaign" in the observable row and "Shots & first result $49$, campaign ..."
        rf"First result & the change and both controls to $30\%$: ${i28['shots_first_result']}$ shots",
        rf"Campaign & the same to $10\%$, adding charges $3$, $4$ and opposite-chirality $5$ in a common field $2\pi/5$: "
        rf"${sci(i28['shots_campaign'])}$ shots",
        rf"(every row ${i28['row_mean_ramp_off']:.0f}$, variance ${r(i28['row_variance'], 1)}$)",
        rf"ramp time ${i28['ramp_time_error'] * 100:.0f}\%$, Trotter ${i28['trotter_error_frac'] * 100:.0f}\%$, schedule "
        rf"spread ${i28['schedule_spread_rms'][20] * 100:.0f}\%$ rms",
        rf"Logical qubits & ${r28.lq[0]} = {i28['lq_fermion']}$ fermion $+\,{i28['lq_adder']}$ adder $+\,{i28['lq_synthesis']}$ synthesis",
        rf"Per-shot T & ${sci(r28.hard_ops[0])}$ (${sci(r28.hard_ops[1])}$ for the domain-wall control)",
        rf"T-depth & ${r(lo / 1e3, 1)}$--${r(hi / 1e3, 1)}\times 10^{{3}}$ ($F^*={round(i28['f_star'][0])}$--"
        rf"${round(i28['f_star'][1])}$), ${r(i28['reaction_depth_per_shot'][0] / 1e3, 1)}$--"
        rf"${r(i28['reaction_depth_per_shot'][1] / 1e3, 0)}\times 10^{{3}}$ with measurements",
        rf"Required $\epsilon_l$ & $\lesssim {sci(r28.epsilon_l[0])}$ at the longest circuit",
        rf"shot ${i28['shot_time_band_s'][0] * 1e3:.0f}$--${i28['shot_time_band_s'][1] * 1e3:.0f}$~ms, first result "
        rf"${r(i28['wall_first_result_s'][0], 1)}$--${r(i28['wall_first_result_s'][1], 1)}$~s, campaign "
        rf"${r(i28['wall_campaign_s'][0] / 60, 1)}$--${r(i28['wall_campaign_s'][1] / 60, 1)}$~min",
    ]


def test_text_2028_box(tex, r28, i28):
    _all_in(tex, _box28(r28, i28))


def test_text_2028_prose(tex, i28):
    _all_in(tex, [
        r"the longest circuit, the domain-wall control, fits the 2028 target.",          # 0.84 (4 T per AND)
        r"the measurements that erase their carries set the longer shot",
        rf"We take ${i28['n_sweeps']}$ sweeps, since at $16$ the spread over ramp shape, step and hold time is "
        rf"${i28['schedule_spread_rms'][16] * 100:.0f}\%$ rms",   # CUT9-3 2026-11-22: the 5% at 20 sweeps is the box's Systematics row
        r"The register runs two phasing groups at once",
        # prose pin retired 2026-12-23 (markup card, sentence cut from the chapter): 'a determinant of $64$ fermions' (n_fermions stays in 'keep the shots with' below)
        # prose pin retired 2026-12-23 (markup card, sentence cut from the chapter): 'over $20$ Trotter sweeps of step $\Delta t=0.25$' (the 2028 Setup row and 'We take $20$ sweeps' carry n_sweeps and dt)
        rf"keep the shots with ${i28['n_fermions']}$ fermions",
        r"The 2028 slab is an antiperiodic ring of $16$ sites with $4$ open rows",
        r"The field sits on rows $0$ and $1$, rows $2$ and $3$ carry identity links",
        rf"the wall row loses ${r(-i28['dN_wall'], 2)}$ fermions, against ${r(-i28['dN_wall_slow_exact'], 2)}$ for a slow ramp",
        rf"rows $1$ and $2$ gain ${r(i28['dN_rows12'], 2)}$ and the far wall gains ${r(i28['dN_far'], 2)}$",
        rf"a standard domain wall, the far wall gains ${r(i28['dN_far_dw_control'], 2)}$",
        rf"With a trivial bulk, $M={i28['M_trivial']:.0f}$, the wall row changes by ${r(i28['dN_wall_trivial'], 3)}$",
        rf"the mean occupation of every row is exactly ${i28['row_mean_ramp_off']:.0f}$ with variance ${r(i28['row_variance'], 1)}$",
        rf"only to about ${i28['quantization_error'] * 100:.0f}\%$.",   # CUT9-3 2026-11-22: the 4% / 2% split is the box's Systematics row
        rf"its duration times the level spacing is ${_half_up(i28['ramp_time_x_level_spacing'], 1)}$",   # N05-F: 1.95 prints 2.0
        r"in a common field $\theta=2\pi/5$",
        rf"The charge-weighted sum of the three wall-row changes is then ${r(abs(i28['anomaly_sum_free']), 3)}$, against "
        rf"${r(i28['anomaly_sum_same_chirality'], 1)}$",
        r"the arithmetic $9+16-25$",
        rf"At $\Delta t=0.25$ the Trotter error on the wall row is ${r(-i28['trotter_error_wall'], 3)}$",
        rf"at $\Delta t=0.30$ the trivial control already shows a spurious change of ${r(i28['dN_trivial_dt030'][0], 2)}$--"
        rf"${r(i28['dN_trivial_dt030'][1], 2)}$",
        r"$M=r=1$, on a ring of $L$ sites",
        r"The reduction to $4\times 16$ sites",   # R11-ch09-01 (2026-12-29): the form of the 2028 benchmark's title, was '$16\times 4$'

        r"Check anomaly inflow in real time on a $4\times 16$ Wilson slab",   # MD1229-V03 (2026-12-29): was "Verify"
    ])


def test_text_2028_depth_limited_variant(tex, i28):
    # CH9R-5 (2026-11-21): the chapter quotes the 160-LQ variant only (one group, one RUS ancilla); the draft's
    # '160--165 LQ, F* 2.4--3.4, 0.27--0.48 s' mixed in the designer's 16-sweep circuit.
    v = i28["depth_limited_variant"][160]
    # prose pin retired 2026-12-24 (markup card, sentence cut from the chapter): 'On $160$ LQ the circuit is limited by its
    # T-depth, at $F^*=2.3$--$2.7$ and $0.30$--$0.39$ s per shot'; the model values the sentence printed stay pinned
    assert (r(v['f_star'][0], 1), r(v['f_star'][1], 1), r(v['shot_s'][0], 2), r(v['shot_s'][1], 2)) == ("2.3", "2.7", "0.30", "0.39")


def test_text_2028_row0_only(tex, i28):
    assert rf"with the field on row $0$ alone the wall row loses ${r(-i28['dN_wall_row0_only'], 2)}$" in tex


def _box33(r33, i33):
    return [
        r"four-leg ladder, $48\times 4$ sites, four spinless flavors of charge $3$, $4$, $5$, $0$, six-fermion terms on "
        rf"edge B at $g\approx {i33['g_target']}$",
        rf"one $\mathbb{{Z}}_{{{i33['holonomy_order']}}}$ holonomy with Coulomb term, kick of two units of $E_w$, "
        rf"${i33['evolution_periods']}$ periods at $e^2=0.0025$, $\Delta t={i33['dt']}/t_1$",   # R5-ch09-K02 (2026-12-23): the coupling of the counted instance (ladder_e2) is printed
        # MD1223-90-ch09-2 (2026-12-24): First result and Campaign rows, were "$\omega$ to $6\%$ and $R$ to $12\%$ in the
        # first result, $50$ against $100$" and "Shots & first result $40$, campaign $1900$"
        rf"Target observable & $\omega$ and $R$, ${i33['R_chiral']:.0f}$ against ${i33['R_mirror']:.0f}$",
        rf"First result & $\omega$ to ${i33['eps_omega_first'] * 100:.0f}\%$ and $R$ to ${i33['eps_R_first'] * 100:.0f}\%$: "
        rf"${i33['shots_first_result']}$ shots",
        rf"one strong kick, $g=0$ calibration: ${i33['shots_campaign']}$ shots",
        rf"$g={i33['g_campaign'][0]:.0f}$ and ${i33['g_campaign'][1]:.0f}$",
        r"the continuum mass $5e/\sqrt{\pi}$~\cite{arxiv_2608_02728}",
        r"edge-A flavor numbers in the ratio $3:4:-5$",
        rf"mirror gap above ${r(i33['mirror_gap_needed'], 2)}\,t_1$ and $\omega$ required and not computed, Trotter "   # MD1223-91-ch09 (2026-12-24): "and $\omega$" added
        rf"${i33['trotter_gap_shift_2x2'] * 100:.0f}\%$ on $2\times 2$",
        rf"Logical qubits & ${r33.lq[0]} = {i33['lq_fermion']}$ fermion $+\,{i33['lq_holonomy']}$ holonomy "
        rf"$+\,{i33['lq_arithmetic']}$ arithmetic $+\,{i33['lq_ancilla']}$ ancilla",
        rf"Per-shot T & ${sci(r33.hard_ops[0])}$ (${i33['n_ramp_sweeps']}$ ramp and ${i33['n_evol_sweeps']}$ evolution sweeps "
        rf"of ${sci(i33['t_per_sweep'], 2)}$ T)",
        rf"Required $\epsilon_l$ & $\lesssim {sci(r33.epsilon_l[0])}$",
        # MD1223-08-N (2026-12-23): new T-depth row, and the wall row was 'first result $8.5$~h, campaign $16.9$~d'
        rf"T-depth & ${r(i33['t_depth_per_shot'][0] / 1e8, 2)}$--${r(i33['t_depth_per_shot'][1] / 1e8, 2)}\times10^{{8}}$ "
        rf"($F^*={r(i33['f_star'][0], 1)}$--${r(i33['f_star'][1], 0)}$), "   # MD1223-08-M (2026-12-24): measurement layers added
        rf"${r(i33['reaction_depth_per_shot'][0] / 1e8, 1)}$--${r(i33['reaction_depth_per_shot'][1] / 1e8, 1)}\times10^{{8}}$ with measurements",
        rf"first result ${r(i33['wall_first_result_s'][0] / 3600, 0)}$--${r(i33['wall_first_result_s'][1] / 3600, 0)}$~h, "
        rf"campaign ${r(i33['wall_campaign_s'][0] / 86400, 0)}$--${r(i33['wall_campaign_s'][1] / 86400, 0)}$~d",
    ]


def test_text_2033_box(tex, r33, i33):
    _all_in(tex, _box33(r33, i33))


def test_text_2033_prose(tex, i33):
    R = i33["R_free_mirror"]
    gaps = i33["R_vs_mirror_gap"]
    ed = i33["R_ed_4x2"]
    v16, v64 = i33["variants"]["16x4"], i33["variants"]["64x4"]
    _all_in(tex, [
        r"The nearest-neighbor amplitude is $t_1e^{i\pi/4}$ and the diagonal one $\pm t_1/2$",
        r"since $3^2+4^2=5^2+0^2$",
        rf"which is ${i33['R_chiral']:.0f}$ if only edge A is light and ${i33['R_mirror']:.0f}$ if the mirrors survive",
        rf"The target is conditional on a mirror gap above ${r(i33['mirror_gap_needed'], 2)}\,t_1$",
        r"separates a chiral edge at $R=50$ from surviving mirrors at $R=100$",
        r"the wall times assume the ramp length and a layer schedule",   # MD1223-08-N (2026-12-23): was 'apply no T-depth correction'
        # prose pin retired 2026-12-23 (markup card, sentence cut from the chapter): 'ramps $g$ from zero to about $5.5$' (g_target stays in the box pin 'edge B at $g\approx 5.5$')
        # prose pin retired 2026-12-23 (markup card, sentence cut from the chapter): 'Each shot shifts $E_w$ by two units, evolves for up to $1.5$ periods' (evolution_periods stays in the box pin)
        rf"exact diagonalization stops near ${i33['ed_mode_limit']}$ fermion modes, against ${i33['n_modes_2033']}$",
        rf"reproduces the frequency of the exact quantum evolution to ${r(100 * i33['ehrenfest_error_4x2'], 1)}\%$",
        r"Published DMRG reaches $40\times 2$ sites at bond dimension $6000$--$8000$",
        r"and $8\times 4$ at up to $17500$",
        r"while the ladder has $n_c=4$ flavors and a $\mathbb{Z}_{256}$ holonomy on $N_\theta=8$ qubits",
        rf"The assumed ramp time of ${i33['ramp_time_per_column']}\,L/t_1$ is not emulated",
        r"in groups of at most $32$",
        rf"make up ${i33['share_hops'] * 100:.0f}\%$ and ${i33['share_coulomb'] * 100:.0f}\%$ of the sweep, and the "
        rf"six-fermion terms ${i33['share_six_fermion'] * 100:.0f}\%$",
        rf"With a two-row rule we find the same frequency with and without the anomaly, $R={r(i33['R_slab_copy_rule'], 1)}$",
        r"Link registers on all $48$ columns",
        rf"The ladder uses first-order sweeps at $\Delta t={i33['dt']}/t_1$, which shift the lowest gaps of a $2\times 2$ "
        rf"ladder by ${i33['trotter_gap_shift_2x2'] * 100:.0f}\%$",
        rf"we find $R={r(R[0.01], 1)}$ at $e^2=0.01$ and ${r(R[0.0025], 1)}$ at $e^2=0.0025$, against $100$",
        r"The flavor numbers of edge A change in the ratio $3:4:-5$ per winding",
        rf"the gauge charge of the far row by ${r(i33['far_row_slope_af'], 3)}$, against ${r(i33['far_row_slope_control'], 2)}$ "
        r"in the control",
        rf"$R\propto\partial_\theta^2E_0$ falls from ${gaps[0][1]:.0f}$ to ${r(gaps[3][1], 1)}$ once the mirror gap reaches ${r(gaps[3][0], 2)}\,t_1$",
        rf"gives static $R={r(ed[('af', 6)], 1)}$ at $g=6$, against ${r(ed[('ctl', 6)], 1)}$ in the control",
        rf"opening a mirror gap above ${r(i33['mirror_gap_needed'], 2)}\,t_1$ at $48$ columns",   # re-pinned 2026-12-23 (markup card): was 'which requires a mirror gap above ...'
        rf"A $16\times 4$ ladder at ${v16['lq']}$ LQ and ${sci(v16['t_per_shot'])}$ T checks the circuit but needs an "
        rf"unreachable mirror gap of ${r(v16['mirror_gap_needed'], 2)}\,t_1$. A $64\times 4$ ladder needs "
        rf"${r(v64['mirror_gap_needed'], 2)}\,t_1$ at ${v64['lq']}$ LQ and ${sci(v64['t_per_shot'])}$ T, "
        rf"${r(v64['over_target'], 1)}$ times the 2033 target",   # CUT9-3 2026-11-22: one sentence
        rf"Its assumed ${i33['n_ramp_sweeps']}$ sweeps are most of the 2033 shot",
        r"by DMRG on $16\times 4$ and a longer ladder, to extrapolate to $48$ columns",   # R12-ch09-02 (2026-12-29): was 'on at least $16\times 4$ by DMRG'
        r"a Trotter estimate beyond $2\times 2$",
        r"Measure $R$ on the gauged 3-4-5-0 ladder at $48\times 4$ as the 2033 target",
    ])


def test_text_alternatives_and_3p1d(tex, i33):
    alt = i33["alternatives"]
    lo, hi = alt["lq_3p1d_slab"]
    _all_in(tex, [
        # card R4-ch09-N02-F (2026-12-22): the recount, T per sweep
        rf"A $\theta$ ramp on eight of its sites needs ${alt['zn_chain_lq'][0]}$--${alt['zn_chain_lq'][1]}$ LQ and "
        rf"${r(alt['zn_chain_t'][0] / 1e4, 1)}$--${r(alt['zn_chain_t'][1] / 1e4, 1)}\times 10^{{4}}$ T per sweep.",
        rf"A $4\times 8$ slab with three species and a dynamical $\mathbb{{Z}}_{{32}}$ holonomy fits ${alt['slab_4x8_dyn_lq']}$ LQ "
        rf"at ${sci(alt['slab_4x8_dyn_t'][0])}$--${sci(alt['slab_4x8_dyn_t'][1])}$ T",
        r"begins near $10^{4}$ logical qubits.",   # voice pass 2026-11-21 split the sentence
        rf"on the slab needs ${r(lo / 1e4, 1)}$--${r(hi / 1e4, 1)}\times 10^{{4}}$",
        rf"a test of mirror decoupling needs ${r(alt['lq_3p1d_mirror'][0] / 1e5, 1)}$--"
        rf"${r(alt['lq_3p1d_mirror'][1] / 1e5, 1)}\times 10^{{5}}$",
        rf"on ${alt['classical_mirror_study_L'][0]}^3$ to ${alt['classical_mirror_study_L'][1]}^3$ lattices",
        r"more than $10^{4}$ logical qubits",
        r"registers beyond $10^{4}$ logical qubits",
        r"which reaches $10^3$--$10^4$ on production ensembles",
        r"on slabs of $24\times 12$ and $24\times 20$ sites",
        r"The $4\times 16$ and $48\times 4$ instances do not deliver it",
    ])


def test_text_wall_rows_and_figures(tex):
    """No retired figure, no dollar figure in the utility box, the two wall rows without a machine count."""
    assert "ch09_t_per_shot" not in tex and "tab:ch09_routes" not in tex
    box = tex.split("begin{utilitybox}")[1].split("end{utilitybox}")[0]
    assert "\\$" not in box
    assert not re.search(r"machines|shot-parallel|machine-years|embarrassingly", tex)
    assert "Figures/ch09_benchmarks.pdf" in tex   # MD1229-13 (2026-12-29): the figure of the two instances replaced ch09_chiral.pdf


def test_text_every_box_number_has_a_pin(tex, r28, i28, r33, i33):
    """Every number printed inside the two benchmark boxes occurs in one of the pinned box fragments, so a number
    added to a box without a model source fails here."""
    frags = " ".join(_box28(r28, i28) + _box33(r33, i33))
    pinned = set(re.findall(r"\d+(?:\.\d+)?", frags))
    boxes = tex.split(r"\begin{benchmarkbox}")[1:]
    assert len(boxes) == 2
    nums = set()
    for b in boxes:
        body = b.split(r"\end{benchmarkbox}")[0].split(r"\hline", 1)[1]
        body = re.sub(r"\\cite\{[^}]*\}|p\{1\.45in\}", " ", body)
        nums |= set(re.findall(r"\d+(?:\.\d+)?", body))
    assert nums <= pinned, sorted(nums - pinned)


def test_record_fit_search():
    """R13-ch09-01 (2026-12-29): 4% and 8% from a blind search over one grid of omega, for R = 50 and 100."""
    import re
    from pathlib import Path
    p = Path(__file__).resolve().parents[2] / "applications/ch09_chiral_gauge/ladder_2033/fit_search.out"
    if not p.exists():
        import pytest
        pytest.skip("study folder not in this tree")
    rows = re.findall(r"^(50|100) four-parameter rms all ([0-9.]+) .*R rms inside ([0-9.]+) wrong side of midpoint ([0-9.]+)$",
                      p.read_text(), re.M)
    assert [r[0] for r in rows] == ["50", "100"]
    assert all(round(100 * float(r[1])) == 4 and float(r[2]) < 0.085 and float(r[3]) == 0 for r in rows)
