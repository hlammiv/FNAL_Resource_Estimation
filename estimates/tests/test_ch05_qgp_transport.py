"""Ch. 5 (QGP transport): every named number the prose states, pinned.

Rewritten 2026-09-28 for the round-A apply pass (rulings R1-R4, TRACKED_CHANGES.md):
the register is the compiled one (2T 5, Sigma(72x3) 9; Sigma(216x3) 11 at H_I since s648, 2026-10-05), the per-link-step cost is
the cited papers' magnetic + electric terms at H_KS in the papers' convention
(groups.py), eps_l is 0.1 expected faults per shot against the RFI 1e9 ceiling,
and printed numbers are exact products rounded once.

The generic contract tests in test_common.py check shape and the box totals.
These tests pin each intermediate the chapter states on the way, so that a
future edit to one number without the others fails loudly. Tolerances are
stated per assertion: `rel` is the rounding slack the chapter's own wording
implies ("~", "≈", two significant figures in boxes, one in prose).

Chapter statements the stated inputs do not reproduce are xfail(strict=True)
and filed in NEEDS_AUTHOR.md; if an author edit makes one pass, the strict
xfail fails and the item can be closed.
"""

import dataclasses
import math
from pathlib import Path

import pytest

from estimates import common as c
from estimates import ch05_qgp_transport as m
from estimates.groups import GROUPS, PRIMCOST, magnetic_per_link, electric_per_link

TEX = Path(__file__).resolve().parents[3] / "applications" / "app03_qgp_transport.tex"
NA = "NEEDS_AUTHOR.md"
EPS_28 = math.sqrt(1e-2 / 17184)          # R-TOL: 2028 shot, 17,184 synthesized rotations -> 7.628e-4
# card RF3-ch5-s216 (2026-11-12): the hop is the draft's Sigma(216x3) row, 4925 rotations per link-step (was the
# Sigma(72x3) placeholder's 2933: 4702 x 81 x 400 + mass = 1.52388e8, eps 8.101e-6, BE 2.562e-5)
N_ROT_33 = 4870 * 24 * 400 + 4 * 8 * 400   # 2026-12-21 (arXiv:2612.19261 hop, 3101 rotations; was 6694 with the draft's 4925). S648: (1769 H_I gauge + 3101 hop) x 24 x 400 + mass = 6.42752e7 (3^3: 81 links, 27 sites, 2.16929e8)
EPS_33 = math.sqrt(1e-2 / N_ROT_33)       # R-TOL: 2033 evolution -> 6.790e-6 (arxiv_2611_08161 costs)
EPS_BE = math.sqrt(1e-2 / (N_ROT_33 / 10))   # R-TOL: conjectured BE, N_rot / 10 -> 2.147e-5


@pytest.fixture(scope="module")
def a():
    return m.Assumptions()


@pytest.fixture(scope="module")
def r28(a):
    return m.model(a, "2028")


# Card CIRC1118-2 (rev 2): the 2028 headline is the explicit circuit's count (r28). The count from the papers' gate
# tables is the record; the tests that pin it take these two fixtures.
@pytest.fixture(scope="module")
def at(a):
    return dataclasses.replace(a, counting_2028=c.Stated("tables", "test", "the papers' gate tables (record)"))


@pytest.fixture(scope="module")
def r28t(at):
    return m.model(at, "2028")


@pytest.fixture(scope="module")
def r33(a):
    return m.model(a, "2033")


@pytest.fixture(scope="module")
def rcd(a):
    return m.model(a, "codesign")


def near(x, y, rel):
    assert math.isclose(x, y, rel_tol=rel), (x, y, rel)


# --- per-link-step pricing comes from groups.py (rule 3 of the apply pass) ------

def test_per_link_step_costs_are_the_groups_py_numbers(a, r28t, r33):
    """Nothing is retyped: the box's gauge terms ARE groups.py's. s648: Sigma(216x3) at H_I (U_Ph twice)."""
    i28, i33 = r28t.intermediates, r33.intermediates
    assert a.eps_syn.lo == c.EPS_SYN == 1e-2 and a.hamiltonian.value == "KS" and a.hamiltonian_2033.value == "I"
    e28, e33 = i28["eps_rot_2028"], i33["eps_rot_2033"]
    assert i28["magnetic_t_per_link_step_2028"] == magnetic_per_link("2T", "KS", 2, e28)
    assert i28["electric_t_per_link_step_2028"] == electric_per_link("2T", "KS", 2, e28)   # BT FFT is COMPILED
    g = GROUPS["S216x3"]
    # ruling 2026-12-20: the 2033 primitives at 4 T per AND (t_report "and"), the U_FFT held at 7 T
    assert a.toffoli_convention.value == "and" and a.fft_hold_convention.value == "textbook"
    near(i33["magnetic_t_per_link_step_2033"],
         sum(PRIMCOST["I"][p](3) * g.primitives[p].t_report(e33, "and") for p in ("U_mul", "U_inv", "U_Tr")), 1e-12)
    near(i33["magnetic_t_per_link_step_2033_textbook"], magnetic_per_link("S216x3", "I", 3, e33), 1e-12)
    el = 4 * g.primitives["U_FFT"].t(e33) + 2 * g.primitives["U_phi"].t_report(e33, "and")
    near(i33["electric_t_per_link_step_2033_lower_bound"], el, 1e-12)
    near(i33["electric_t_per_link_step_2033_dense"], electric_per_link("S216x3", "I", 3, e33), 1e-12)   # 7-T record
    from estimates.groups import c_t_full
    from estimates.groups import PRIMCOST_TABLE_U_MUL
    half = (PRIMCOST_TABLE_U_MUL["I"](3) - PRIMCOST["I"]["U_mul"](3)) * g.primitives["U_mul"].t(e33)
    tof = sum(PRIMCOST["I"][p](3) * g.primitives[p].toffoli for p in ("U_mul", "U_inv", "U_Tr")) \
        + 2 * g.primitives["U_phi"].toffoli                                     # the converted Toffolis (not U_FFT)
    near(i33["gauge_t_per_link_step_2033"], c_t_full("S216x3", "I", 3, e33) - half - 3 * tof, 1e-12)   # Table 14's closed form less the doubled U_mul (CIRC1118-1), at 4 T per AND
    assert g.has_fft and i33["fft_compiled_2033"] is True and i28["fft_compiled_2028"] is True
    assert PRIMCOST["I"]["U_F"](3) == 4 and m.phi_mult("S216x3", "I") == 2 and m.phi_mult("S72x3", "KS") == 1


def test_papers_convention_and_report_fit_sentence(r28t, r33):
    """E20 (r18): every rotation at the full fit; app03:78 '21.1 T per rotation' (2028) and '28.5 T' (2033).
    The papers' slope-only price is a legacy record (11.91 / 19.34 T); the full fit adds <~10% to the magnetic
    terms and 1.45-1.65x to the electric terms over it (model check only, no longer printed)."""
    i28, i33 = r28t.intermediates, r33.intermediates
    near(i28["t_per_rotation_papers"], 11.91, 0.001)
    near(i33["t_per_rotation_papers"], 18.47, 0.001)   # 2^3 (staggered ruling 2026-11-13): was 19.74   # 2026-12-21 (arXiv:2612.19261): was 18.73
    near(i33["t_per_rotation_full_fit"], 27.67, 0.001)       # s648 + the Sigma(216x3) hop (28.65 with the placeholder)   # 2^3 (staggered ruling 2026-11-13): was 28.94   # 2026-12-21 (arXiv:2612.19261): was 27.93
    near(i28["t_per_rotation_report"], 21.11, 0.001)
    assert 1.0 < i28["magnetic_report_over_papers_2028"] < 1.10
    assert 1.0 < i33["magnetic_report_over_papers_2033"] < 1.10
    assert 1.45 < i28["electric_report_over_papers_2028"] < 1.65      # 1.646
    assert 1.20 < i33["electric_report_over_papers_2033"] < 1.65      # 1.217 (S648: the larger non-rotation T in U_FFT)



# --- ruling R-TOL (H. Lamm 2026-09-29): each circuit sets its own tolerance ----------

def test_rtol_rotation_counts_and_tolerances(a, r28t, r33, rcd):
    """eps_rot = sqrt(1e-2 / N_rot) with N_rot this circuit's synthesized rotations per shot:
    2028 89.5/link-step (U_Tr 11/2 + 2 U_FFT x 42) x 32 x 6 = 17,184; 2033 (S648) 6695.33/link-step
    (H_I: 3 U_Tr x 15 + 4 U_FFT x 426 + 2 U_Ph x 10 = 1769 gauge = 22.5 d + 1701.5, + 4925 hop + 4/3 mass)
    x 81 x 400 = 2.16929e8; BE N/10."""
    i28, i33 = r28t.intermediates, r33.intermediates
    # card R4-ch05-N06 (2026-12-21): the second-order shot holds one more magnetic layer, 5.5 rotations per link
    assert i28["n_rot_per_link_step_2028"] == 89.5 and i28["n_rot_per_shot_2028"] == 17184 + 5.5 * 32 == 17360
    near(i33["n_rot_per_link_step_2033"], 1769 + 3101 + 4 / 3, 1e-12)   # 2026-12-21: hop 3101 (was 4925)
    near(i33["n_rot_per_shot_2033"], N_ROT_33, 1e-12)
    near(i33["n_rot_per_shot_be"], N_ROT_33 / 10, 1e-12)
    near(i28["eps_rot_2028"], c.eps_rot_for(17360), 1e-15)
    near(i28["eps_rot_2028"], 7.590e-4, 1e-3)   # R4-ch05-N06: was 7.628e-4 at 17,184 rotations
    near(i33["eps_rot_2033"], 1.462e-5, 1e-3)   # 2^3 (staggered ruling 2026-11-13): was 6.790e-6   # 2026-12-21 (arXiv:2612.19261): was 1.247e-5
    near(i33["eps_rot_be"], 4.624e-5, 1e-3)   # 2^3 (staggered ruling 2026-11-13): was 2.147e-5   # 2026-12-21 (arXiv:2612.19261): was 3.944e-5
    near(i28["synthesis_error_per_shot_2028"], 1e-2, 1e-12)
    near(i33["synthesis_error_per_shot_2033"], 1e-2, 1e-12)
    assert rcd.intermediates["eps_rot_be"] == i33["eps_rot_be"]


@pytest.mark.parametrize("era,key", [("2028", "n_rot_per_shot_2028"), ("2033", "n_rot_per_shot_2033")])
def test_rtol_rotation_count_is_complete_by_perturbation(a, era, key):
    """Every eps-dependent T in the evolution is counted in N_rot: re-price the same primitives at
    two tolerances; the shot changes by exactly N_rot x 1.15 x log2(eps1/eps2)."""
    if era == "2028":       # the tables count (record since card CIRC1118-2); the circuit's is checked in test_2028_circuit_*
        a = dataclasses.replace(a, counting_2028=c.Stated("tables", "test"))
    r = m.model(a, era)
    n = r.intermediates[key]
    if era == "2028":
        gk, d, links, steps, hop = "2T", 2, 32, 6.0, False
    else:
        gk, d, links, steps, hop = "S216x3", 3, 24, 400.0, True # 2^3 (staggered ruling 2026-11-13): was 3^3
    def shot(eps):
        prims, _ = m.link_step_primitives(a, gk, d, links, steps, eps)
        if era == "2028":   # card R4-ch05-N06: six steps hold seven magnetic layers (the first three primitives)
            prims = tuple(dataclasses.replace(q, count=q.count * 7 / 6) for q in prims[:3]) + prims[3:]
        if hop:
            prims = prims + m.hop_primitives(a, gk, links, steps, eps, sites=8) # 2^3 (staggered ruling 2026-11-13): was 3^3
        return sum(p.count * p.t_each for p in prims)
    e1, e2 = 1e-4, 1e-6
    near(shot(e2) - shot(e1), n * 1.15 * math.log2(e1 / e2), 1e-9)
    extra = 5.5 * links if era == "2028" else 0.0   # the extra magnetic layer's U_Tr/2 (card R4-ch05-N06)
    near(n, m.rotations_per_link_step(a, gk, d, hop) * links * steps + extra, 1e-12)

# --- 2028 box (app03:107-129) ----------------------------------------------

def test_2028_register(r28):
    """R10 (r25): 16 workspace qubits on top of 160 link + 1-2 Hadamard, + 8 RUS (CIRC1118-3); box '186'."""
    i = r28.intermediates
    assert i["n_links_2028"] == 32                  # "32 links"
    assert i["n_plaq_2028"] == 16
    assert i["qubits_per_link_2028"] == GROUPS["2T"].link_qubits == 5
    assert i["gauge_qubits_2028"] == 160            # 32 x 5
    assert i["lq_2028_without_workspace"] == (161, 162)   # "+ 1--2 Hadamard ancilla" (the r23 box '162')
    assert i["workspace_2028"] == 16
    # CIRC1118-3 (rev 2): + 8 repeat-until-success ancillas, one per rotation in flight in the as-compiled schedule
    # (8 U_FFT at once, each serial); the packed schedule would hold 40
    assert i["rus_ancilla_2028"] == 8 and i["rus_in_flight_2028_low_schedule"] == 40
    assert (i["lq_2028_lo"], i["lq_2028_hi"]) == (185, 186)   # box "186" (was 177-178, "178")
    assert r28.lq == (185, 186)


def test_2028_t_count_is_the_printed_product(r28t):
    """The count from the papers' gate tables: the record since card CIRC1118-2 (the box prints the circuit's)."""
    i = r28t.intermediates
    near(i["magnetic_t_per_link_step_2028"], 662.1, 0.001)   # "1.1e3 magnetic" (E20; 1073.5 slope-only)   # CIRC1118-1: was 1124.1
    near(i["electric_t_per_link_step_2028"], 1969.2, 0.001)   # "2.0e3 electric": 2 x (98 + 42 x (1.15 log + 9.2))
    near(i["electric_over_magnetic_2028"], 2.97, 0.01)   # CIRC1118-1: was 1.75
    near(i["t_per_link_step_2028"], 2631.3, 0.001)            # "3.1e3 T/link-step"   # CIRC1118-1: was 3093.3
    near(i["t_per_link_step_2028"], 2.63e3, 0.01)   # CIRC1118-1: was 3.1e3
    near(i["t_per_step_2028"], 8.420e4, 0.002)   # CIRC1118-1: was 9.899e4
    assert i["trotter_steps_2028"] == 6
    # card R4-ch05-N06 (2026-12-21): six steps and one more magnetic layer, 6 x 8.423e4 + 32 x 662.2 (was 5.052e5)
    near(i["t_per_shot_2028"], 6 * i["t_per_step_2028"] + 32 * i["magnetic_t_per_link_step_2028"], 1e-12)
    near(i["t_per_shot_2028"], 5.2655e5, 0.001)
    # r25: hard_ops = (first-result deepest shot, full-benchmark deepest shot) = (9.473e4, 5.939e5)
    assert r28t.hard_ops == (i["t_first_result_shot_2028"], i["t_per_shot_2028"])
    near(r28t.hard_ops[0], 1.01022e5, 1e-4)                   # one step and two magnetic layers (R4-ch05-N06; was 7.9945e4)
    near(r28t.breakdown_total(), i["t_per_shot_2028"], 1e-9)
    assert {p.name for p in r28t.breakdown} == {"U_inv_2T", "U_mul_2T", "U_Tr_2T", "U_FFT_2T"}
    assert all(p.status is c.CircuitStatus.COMPILED for p in r28t.breakdown)


def test_2028_over_the_rfi_envelope(r28t):
    """The tables count (record since card CIRC1118-2): 5.3x the 1e5-T reference count. Card R4-ch05-N06
    (2026-12-21): with the second-order step's extra magnetic layer not even one step fits 1e5 T (1.010e5)."""
    i = r28t.intermediates
    near(i["t_per_shot_2028_over_rfi"], 5.265, 0.001)   # R4-ch05-N06: was 5.05; CIRC1118-1: was 5.9
    assert 0.9 < i["steps_within_rfi_2028"] < 1.0       # R4-ch05-N06: was 1.19
    assert i["t_max_within_rfi_fm"] == 0.0              # R4-ch05-N06: was 0.025, one step of a_t/4
    # ruling (b) 2026-10-01: the benchmark needs >= 5.9x (E20); the levers' 3-10x closes it only at the upper part
    near(i["per_step_cut_needed_2028"], 5.265, 0.002)   # R4-ch05-N06: was 5.052; CIRC1118-1: was 5.939
    assert i["levers_close_2028_lo"] is False and i["levers_close_2028_hi"] is True
    assert i["t_max_within_rfi_at_dt_over_10_fm"] == 0.0
    # the retired working figure (1e3 T/plaquette) gave the old box's 9.6e4
    assert i["legacy_t_per_shot_2028_at_1e3_per_plaq"] == 9.6e4


def test_2028_trotter_conventions(r28):
    i = r28.intermediates
    assert i["dt_2028_fm"] == pytest.approx(0.025)         # Delta t = a_t/4 (step rule, 2026-10-04; was a_t)
    assert i["t_max_2028_fm"] == pytest.approx(0.15)       # "t_max = 0.15 fm/c" (was 0.6)
    assert i["dt_first_2028_fm"] == pytest.approx(0.045)   # "one step of 0.045 fm/c"
    assert i["xi_anisotropy"] == pytest.approx(2.0)        # "xi = a_s/a_t = 2"


def test_2028_temperature_and_momentum(r28):
    i = r28.intermediates
    near(i["Tc_2028_MeV"], 492.8, 1e-6)             # 1.12 x 440
    near(i["T_2028_MeV"], 740, 0.01)                # "T = 1.5 T_c ~ 740 MeV"
    near(i["L_perp_fm"], 0.8, 1e-9)                 # "L_perp = 0.8 fm"
    near(i["k_2028_GeV"], 1.55, 0.01)               # "k = 2 pi / L_perp ~ 1.55 GeV"
    near(i["k_over_T_2028"], 2.1, 0.02)             # "~ 2.1 T"


def test_2028_shots_and_wall_time(r28t):
    """r25 (R1, R4): timeslices t = 0..6 a_t (seven), 1e3 each, every shot at its own depth and tolerance;
    first result t = 0 and one step. One machine, 1 us per T + 0.1 ms per shot. The tables count (record since card
    CIRC1118-2; the box prints the circuit's walls, test_2028_circuit_walls)."""
    i = r28t.intermediates
    assert i["timeslices_2028"] == 7 and i["shots_2028"] == 7e3          # box "7e3 (1e3/timeslice x 7)"
    assert r28t.shots == (7e3, 7e3)
    assert i["shots_first_result_2028"] == 2e3                            # box "2e3"
    assert i["gate_time_from_factories_s"] == pytest.approx(1e-6)         # 10 us / 10 factories
    near(i["shot_time_2028_s"], 0.52665, 0.001)      # R4-ch05-N06: was 0.5053; CIRC1118-1: was 0.594
    t = i["t_per_slice_2028"]
    assert t[0] == 0.0 and t[6] == i["t_per_shot_2028"]
    assert all(t[j] < t[j + 1] for j in range(6))
    for j in range(1, 7):                                                 # each slice is its own R-TOL circuit
        near(i["eps_per_slice_2028"][j], c.eps_rot_for(17184 * j / 6 + 5.5 * 32), 1e-12)   # R4-ch05-N06: + one layer
    near(i["t_first_result_shot_2028"], 1.0102e5, 1e-3)   # R4-ch05-N06: was 7.995e4; CIRC1118-1: was 9.473e4
    near(i["t_first_result_shot_2028_over_rfi"], 1.0102, 1e-3)             # R4-ch05-N06: the tables record is just over 1e5 T (was 0.80)
    near(i["wall_first_result_2028_s"], 101.22, 1e-4)   # R4-ch05-N06: was 82.129
    near(i["wall_first_result_2028_min"], 1.687, 0.001)                   # R4-ch05-N06: was 1.37
    near(r28t.wall_time_s[0], 1910.36, 1e-4)            # R4-ch05-N06: was 1812.70
    near(i["wall_time_2028_min"], 31.84, 0.001)                           # R4-ch05-N06: was 30.21
    near(i["wall_time_2028_min_r23"], 87.77, 0.001)                       # the r23 box (1e4 x 6 steps), record   # R4-ch05-N06: was 84.2
    assert i["shot_overhead_s"] == 1e-4


def test_2028_workspace_restores_factory_feed(at, r28t):
    """R10: with 16 workspace qubits 8 U_FFT run at once and F* = N_T / D_T >= 10 at the high schedule; with the
    2 workspace qubits needed to run any primitive F* ~ 1.7 (factory.json: 1.5). At 64 workspace the schedule is
    factory.json's 628 / 3882 per step."""
    i = r28t.intermediates
    assert 9.5 <= i["f_star_2028_per_step"][0] < 10 and i["f_star_2028_per_step"][1] > 50   # CIRC1118-1: was 10 <= F* < 11
    assert i["f_star_2028_at_2_workspace"] < 2
    b = dataclasses.replace(at, workspace_2028=c.Assumed(64, "test"))
    lo, hi = m.step_depth_2028(b, 21.1098)
    near(lo, 570, 0.002)   # CIRC1118-1: was 628
    near(hi, 3354, 0.001)   # CIRC1118-1: was 3882
    b = dataclasses.replace(at, workspace_2028=c.Assumed(8, "test"))
    assert m.model(b, "2028").intermediates["f_star"][0] < 10           # 8 is too few
    # the R9 exports: full benchmark, shot-averaged
    e = c.depth_exports(i["t_per_shot"], i["t_depth_per_shot"], 7e3, 1e-6, 1e-4)
    for k in c.DEPTH_EXPORTS[:5]:
        assert i[k] == e[k]
    assert i["baseline_ok"] == (False, True)   # CIRC1118-1: the low schedule now has F* = 9.6 < 10; was (True, True)
    assert i["wall_first_result_s"] == i["wall_first_result_2028_s"]
    assert i["wall_campaign_s"] == r28t.wall_time_s[0]
    near(i["wall_serial_s"][0], 1875.91, 1e-4)   # R4-ch05-N06: was 1748.51; the campaign is 1.8% longer (F* < 10)
    assert i["wall_campaign_s"] > i["wall_serial_s"][0]   # was near(wall_serial_s[0], wall_campaign_s)


# --- 2028 box: the explicit circuit's count (card CIRC1118-2, rev 2) ------------------------------------

def test_2028_circuit_counts(a, r28, r28t):
    """The box prints the explicit link-step circuit's count: 44 Toffoli + 20 T + 13 rotations per link-step, each
    timeslice at its own R-TOL tolerance. The tables count is carried beside it as the record."""
    i = r28.intermediates
    assert a.counting_2028.value == "circuit" and i["counting_2028"] == "circuit"
    assert (i["n_toffoli_per_link_step_2028"], i["n_t_fixed_per_link_step_2028"], i["n_rot_per_link_step_2028"]) == (44, 20, 13)
    assert m.circuit_rotations_per_link_step_2028() == 13 == 8 / 2 + 2 * 2 + 5
    # card R4-ch05-N06 (2026-12-21): second-order step, six electric and seven magnetic layers (4 rotations per link)
    assert a.trotter_order_2028.value == 2 and i["trotter_order_2028"] == 2 and i["extra_magnetic_layers_2028"] == 1
    assert m.circuit_magnetic_rotations_per_link_2028() == 4
    assert i["n_rot_per_shot_2028"] == (13 * 6 + 4) * 32 == 2624          # was 2496
    near(i["eps_rot_2028"], c.eps_rot_for(2624), 1e-15)                  # 1.952e-3 (was 2.002e-3)
    near(i["synthesis_error_per_shot_2028"], 1e-2, 1e-12)
    near(i["t_per_rotation_report"], 19.551, 1e-4)                       # box "19.6 T per rotation" (was 19.509, "19.5")
    t_rot = i["t_per_rotation_report"]
    # ruling 2026-12-20: 4 T per AND; the 36 in-place Toffolis as AND into idle workspace + measured erase, the
    # electric flags (2 x 1 + 2 of their 8 Toffolis are uncomputes) measured at 0 T
    assert i["n_and_uncompute_per_link_step_2028"] == 4
    near(i["magnetic_t_per_link_step_2028"], 4 * (3 * 8 + 3 * 4) + 4 * t_rot, 1e-12)        # 222.0 -> "2.2e2"
    near(i["electric_t_per_link_step_2028"], 4 * (2 * 1 + 2) + 20 + 9 * t_rot, 1e-12)       # 211.6 -> "2.1e2"
    near(i["t_per_link_step_2028"], 434.16, 1e-4)                        # box "4.3e2" (433.62 before R4-ch05-N06)
    near(i["t_extra_magnetic_layer_2028"], 32 * i["magnetic_t_per_link_step_2028"], 1e-12)   # 7.11e3 T
    assert c.tex_hard_ops(i["magnetic_t_per_link_step_2028"]) == r"$2.2{\times}10^{2}$"
    assert c.tex_hard_ops(i["electric_t_per_link_step_2028"]) == r"$2.1{\times}10^{2}$"
    assert c.tex_hard_ops(i["t_per_link_step_2028"]) == r"$4.3{\times}10^{2}$"
    near(i["t_per_shot_2028"], 90469.32, 1e-6)                           # box "9.0e4" (8.3e4 with the first-order step)
    near(i["t_first_result_shot_2028"], 20293.56, 1e-6)                  # box "2.0e4" (1.3e4 with the first-order step)
    assert r28.hard_ops == (i["t_first_result_shot_2028"], i["t_per_shot_2028"])
    for j in range(1, 7):                                                # each slice is its own R-TOL circuit
        nr = 416 * j + 128                                               # j steps and one more magnetic layer
        tr = c.t_per_rotation(c.eps_rot_for(nr))
        near(i["eps_per_slice_2028"][j], c.eps_rot_for(nr), 1e-12)
        near(i["t_per_slice_2028"][j], 32 * (j * (4 * 40 + 20 + 13 * tr) + 4 * 36 + 4 * tr), 1e-12)
    # trotter_order_2028 = 1 returns the first-order count the model held until the card
    r1 = m.model(dataclasses.replace(a, trotter_order_2028=c.Stated(1, "test")), "2028")
    near(r1.hard_ops[0], 13257.56, 1e-6)
    near(r1.hard_ops[1], 83255.27, 1e-6)
    assert r1.intermediates["n_rot_per_shot_2028"] == 2496 and r1.intermediates["extra_magnetic_layers_2028"] == 0
    near(i["t_per_shot_2028"] - 6 * i["t_per_step_2028"], i["t_extra_magnetic_layer_2028"], 1e-9)
    with pytest.raises(ValueError):
        dataclasses.replace(a, trotter_order_2028=c.Stated(4, "test"))
    near(r28.breakdown_total(), i["t_per_shot_2028"], 1e-12)
    assert {p.name for p in r28.breakdown} == {f"{k}_circuit" for k in ("U_mul", "U_inv", "U_Tr", "U_F", "U_phase")}
    assert all(p.status is c.CircuitStatus.COMPILED and "CIRC1118-2" in p.note for p in r28.breakdown)
    # the 1e5-T reference count
    near(i["t_per_shot_2028_over_rfi"], 0.9047, 1e-3)                    # fits (0.8326 with the first-order step)
    near(i["per_step_cut_needed_2028"], 0.9047, 1e-3)                    # no per-step cut needed
    assert i["levers_close_2028_lo"] is True and i["levers_close_2028_hi"] is True
    # R4-ch05-N06: 1e5 T allows six 2028 steps (seven with the first-order step, 7.21)
    assert 6.0 < i["steps_within_rfi_2028"] < 7.0 and i["t_per_slice_2028"][6] < 1e5
    assert m.evolution_2028(a, 7)["t"] > 1e5                             # seven steps: 1.047e5
    assert i["t_max_within_rfi_fm"] == pytest.approx(0.15)
    near(i["t_first_result_shot_2028_over_rfi"], 0.2029, 1e-3)           # was 0.1326
    near(i["quench_first_result_over_rfi_2028"][0], 4.551, 1e-3)         # "4.6-11 times the 2028 target" (was 4.477)
    near(i["quench_first_result_over_rfi_2028"][1], 11.44, 1e-3)         # was 11.36
    # the record: the count from the papers' gate tables, and the ratio
    ti = r28t.intermediates
    assert ti["counting_2028"] == "tables" and not any(k.startswith("tables_") for k in ti)
    for k in m.TABLES_RECORD_2028:
        assert i[f"tables_{k}"] == ti[k], k
    assert i["tables_hard_ops_2028"] == r28t.hard_ops
    near(i["circuit_over_tables_2028"][0], 0.2009, 1e-3)                 # circuit at 4 T per AND, tables at 7 T (R4-ch05-N06: was 0.1658)
    near(i["circuit_over_tables_2028"][1], 0.1718, 1e-3)                 # was 0.1648
    near(i["tables_over_circuit_2028"], 5.820, 1e-3)                     # was 6.068
    # the register does not depend on the count (CIRC1118-3)
    assert r28.lq == r28t.lq == (185, 186)
    # the other instance inputs follow the same switch
    assert m.evolution_2028(a, 6)["t"] == r28.hard_ops[1] and m.evolution_2028(a, 6, "tables")["t"] == r28t.hard_ops[1]
    with pytest.raises(ValueError):
        m.evolution_2028(a, 6, "papers")
    with pytest.raises(ValueError):
        dataclasses.replace(a, counting_2028=c.Stated("papers", "test"))
    with pytest.raises(ValueError):                                      # the circuit is built for H_KS only
        dataclasses.replace(a, hamiltonian=c.Stated("I", "test"))
    with pytest.raises(ValueError):                                      # and for d = 2
        dataclasses.replace(a, dim_2028=c.Stated(3, "test"))
    # the 2033 target keeps the tables
    assert m.model(dataclasses.replace(a, counting_2028=c.Stated("tables", "test")), "2033").hard_ops == m.model(a, "2033").hard_ops


def test_2028_circuit_walls(a, r28, r28t):
    """Card CIRC1118-2: 'the wall times are scaled from the model at the new T count'. Each slice's T-depth is the
    tables schedule's times the slice's T ratio at 7 T per Toffoli (a Toffoli is one layer whatever its T price).
    Ruling 2026-12-20: that depth is scaled by the circuit walk's own ratios, T-depth without the measured AND
    uncomputes and reaction depth with one layer per measurement layer; each shot pays max(N_T t_gate, D_R t_r)."""
    i, ti = r28.intermediates, r28t.intermediates
    tr = c.REACTION_TIME_S
    a7 = dataclasses.replace(a, toffoli_convention=c.Cited("textbook", "test"))
    wall = 0.0
    for j in range(7):
        t, tt = i["t_per_slice_2028"][j], ti["t_per_slice_2028"][j]
        t7 = m.evolution_2028(a7, j, "circuit")["t"] if j else 0.0
        rr = (a.circuit_depth_ratio_first_2028 if j == 1 else a.circuit_depth_ratio_full_2028).value[1]
        dep_hi = m.shot_depth_2028(a, j, c.t_per_rotation(ti["eps_per_slice_2028"][j]))[1] * t7 / tt * rr if j else 0.0
        wall += 1e3 * (max(t * 1e-6, dep_hi * tr) + 1e-4)
        if j == 1:
            near(i["wall_first_result_2028_s"], wall, 1e-12)
    near(r28.wall_time_s[0], wall, 1e-12)
    # card R4-ch05-N06 (2026-12-21): second-order step. With the first-order step: 19.625 s, 420.52 s (7.0 min)
    near(i["wall_first_result_2028_s"], 29.658, 1e-4)
    near(i["wall_first_result_2028_min"], 0.4943, 1e-3)                  # box "0.5 min" (was "0.3 min")
    near(r28.wall_time_s[0], 482.09, 1e-4)
    near(i["wall_time_2028_min"], 8.035, 1e-3)                           # box "8.0 min" (was "7.0 min")
    assert round(i["wall_first_result_2028_min"], 1) == 0.5 and round(i["wall_time_2028_min"], 1) == 8.0
    near(i["shot_time_2028_s"], 0.090569, 1e-3)                          # box "longest shot ~0.1 s" (was 0.083355)
    assert r28.shots == (7e3, 7e3) and i["shots_first_result_2028"] == 2e3
    near(i["f_star"][0], 7.284, 1e-3)                                     # F* = N_T / D_T, below 10: depth-bound (was 7.229)
    near(i["f_star"][1], 38.69, 1e-3)                                     # was 37.78
    r1 = m.model(dataclasses.replace(a, trotter_order_2028=c.Stated(1, "test")), "2028")
    near(r1.intermediates["wall_first_result_2028_s"], 19.625, 1e-4)     # the first-order walls are returned by the switch
    near(r1.wall_time_s[0], 420.53, 1e-4)
    assert i["f_star_2028_per_step"] == ti["f_star_2028_per_step"]
    assert i["baseline_ok"] == (False, True) and ti["baseline_ok"] == (False, True)
    assert i["wall_first_result_s"] == i["wall_first_result_2028_s"] and i["wall_campaign_s"] == r28.wall_time_s[0]
    e = c.depth_exports(i["t_per_shot"], i["t_depth_per_shot"], 7e3, 1e-6, 1e-4)
    for k in c.DEPTH_EXPORTS[:5]:
        if k != "floor_wall_s":                   # 2026-12-21: the floor takes D_R, shots x D_R x t_r
            assert i[k] == e[k]
    near(i["floor_wall_s"][1], 481.39, 1e-4)      # = the wall less 7e3 x 0.1 ms: every shot is depth-bound (was 419.83)
    # the reaction depth rises 4.9-7.7% over the 7-T schedule (counts.json circuit.{first,full}; first order 4.4-5.3%)
    assert 1.04 < a.circuit_depth_ratio_full_2028.value[1] < 1.05 < 1.07 < a.circuit_depth_ratio_first_2028.value[1] < 1.08
    assert 0.99 < a.circuit_depth_ratio_full_2028.value[0] < 1.0
    o1 = m.CIRCUIT_DEPTH_RATIO_ORDER1_2028
    assert 1.04 < o1["full"][1] < o1["first"][1] < 1.06 and 0.99 < o1["full"][0] < 1.0
    # record: the circuit's own as-soon-as-possible T-depth needs more than 8 rotations in flight
    assert i["circuit_asap_t_depth_2028"] == (m.CIRCUIT_ASAP_T_DEPTH_2028[1], m.CIRCUIT_ASAP_T_DEPTH_2028[6])
    assert 14.0 < i["circuit_asap_f_star_2028"][1] < 14.5 and 15.5 < i["circuit_asap_f_star_2028"][0] < 16.0   # were 13.96, 14.16


def test_2028_circuit_counts_are_counts_json(a, r28, r28t):
    """The model's circuit table is circuits/ch05_bt_link_step/counts.json, block by block, and the totals the model
    derives from it are the walked totals. counts.json's own 'model' columns are the tables count.
    Card R4-ch05-N06 (2026-12-21, files rebuilt 2026-12-22): circuit.first and circuit.full are the stored
    second-order benchmark files, the model's headline. The first-order circuits are walked under first_order and
    compared with the model at trotter_order_2028 = 1."""
    import json
    f = Path(__file__).resolve().parents[2] / "circuits" / "ch05_bt_link_step" / "counts.json"
    if not f.is_file():
        pytest.skip("circuits/ not beside the package (paper-tree layout)")
    x = json.loads(f.read_text())
    assert x["model"]["trotter_order"] == r28.intermediates["trotter_order_2028"] == 2
    a1 = dataclasses.replace(a, trotter_order_2028=c.Stated(1, "test", "first-order step, counts.json first_order"))
    r1 = m.model(a1, "2028")
    cases = ((x["circuit"], 2, r28, m.CIRCUIT_ASAP_T_DEPTH_2028,
              {"first": a.circuit_depth_ratio_first_2028.value, "full": a.circuit_depth_ratio_full_2028.value}),
             (x["first_order"], 1, r1, m.CIRCUIT_ASAP_T_DEPTH_ORDER1_2028, m.CIRCUIT_DEPTH_RATIO_ORDER1_2028))
    for rows, order, res, asap, ratios in cases:
        i = res.intermediates
        for tier, n, t in (("first", 1, res.hard_ops[0]), ("full", 6, res.hard_ops[1])):
            cc = rows[tier]
            x_mag = order - 1                 # the extra magnetic layer of a second-order shot
            assert cc["steps"] == n and cc["n_links"] == 32 and cc["logical_qubits"] == 176
            assert cc["order"] == order and cc["electric_layers"] == n and cc["magnetic_layers"] == n + x_mag
            assert set(cc["blocks"]) == set(m.CIRCUIT_2028)
            for name, (pc, calls, term) in m.CIRCUIT_2028.items():
                b = cc["blocks"][name]
                assert (b["per_call"]["n_toffoli"], b["per_call"]["n_rot"], b["per_call"]["n_t_fixed"]) == (pc.toffoli, pc.n_rot, pc.t_gates), name
                # a link-step is one electric and one magnetic layer on one link
                assert b["calls_per_link_step"] == calls, name
                assert b["calls"] == calls * 32 * (n + (x_mag if term == "magnetic" else 0)), name
                assert b["per_call"]["n_and_uncompute"] == m.CIRCUIT_AND_UNCOMPUTE_2028[name], name
            near(cc["t_total"], t, 1e-12)
            near(cc["eps_rot"], i["eps_per_slice_2028"][n], 1e-12)
            assert cc["n_rot"] == 416 * n + 128 * x_mag and cc["n_toffoli"] == 1408 * n + 1152 * x_mag
            assert cc["n_t_fixed"] == 640 * n
            near(cc["t_depth_unitary_uncompute"], asap[n], 1e-9)
            near(cc["t_depth"] / cc["t_depth_unitary_uncompute"], ratios[tier][0], 1e-12)      # ruling 2026-12-20
            near(cc["reaction_depth"] / cc["t_depth_unitary_uncompute"], ratios[tier][1], 1e-12)
        full = rows["full"]
        near(full["t_magnetic_per_link_step"], i["magnetic_t_per_link_step_2028"], 1e-12)
        near(full["t_electric_per_link_step"], i["electric_t_per_link_step_2028"], 1e-12)
        near(full["t_per_link_step"], i["t_per_link_step_2028"], 1e-12)
        near(full["c_t"], i["t_per_rotation_report"], 1e-12)
    i = r28.intermediates
    for tier, k in (("first", 0), ("full", 1)):
        # counts.json's model columns are the tables count the model keeps as its record
        near(x["model"][tier]["t_total"], r28t.hard_ops[k], 1e-12)
        near(x["ratios_circuit_over_model"][tier]["t_total"], i["circuit_over_tables_2028"][k], 1e-12)
        # the headline model beside the stored files, and the first-order model beside the first-order circuits
        near(x["model_headline"][tier]["t_total"], r28.hard_ops[k], 1e-12)
        for row in (x["model_headline"][tier]["ratios_circuit_over_model"],
                    x["first_order"]["ratios_circuit_over_model"][tier]):
            assert row["n_rot"] == 1.0
            near(row["t_total"], 1.0, 1e-12)
        near(x["first_order"]["model"][tier]["t_total"], r1.hard_ops[k], 1e-12)
        m_row = x["measured"][tier]              # the measured file is the headline count
        near(m_row["comparison"]["t_total"]["ratio"], 1.0, 1e-12)
        assert m_row["comparison"]["and_gates"]["ratio"] == 1.0
    assert tuple(x["model"]["lq"]) == r28.lq
    # the circuit has no Hadamard-test or synthesis ancilla: 176 = 160 link + 16 workspace
    assert 176 == i["gauge_qubits_2028"] + i["workspace_2028"] == r28.lq[1] - 2 - i["rus_ancilla_2028"]


# --- 2033 box (app03:131-171) ----------------------------------------------

def test_2033_register_from_eq_Nq(r33):
    i = r33.intermediates
    g = GROUPS["S216x3"]
    assert i["qubits_per_link_2033"] == g.link_qubits == 11      # s648: the paper's qubit register
    assert i["ceil_log2_order_2033"] == 10                       # "a dense ceil(log2 648) = 10 encoding would save 81 LQ"
    assert i["n_links_2033"] == 24 and i["n_plaq_2033"] == 24 # 2^3 (staggered ruling 2026-11-13): was 3^3
    assert i["gauge_qubits_2033"] == 264            # "264 gauge (3 . 8 . 11)", was 891 # 2^3 (staggered ruling 2026-11-13): was 3^3
    assert i["fermion_qubits_2033"] == 72          # "72 fermion (3 . 3 . 8)", was 243 # 2^3 (staggered ruling 2026-11-13): was 3^3
    # 2026-12-21 (arXiv:2612.19261): the ancilla is max(N_anc, hop workspace 283), so 264 + 72 + 283 = 619 (was 436-536)
    assert i["hop_workspace_lq_2033"] == 283
    assert (i["lq_2033_lo"], i["lq_2033_hi"]) == (619, 619)   # was (436, 536), box "~490 (436-536)"; (1234, 1334) on 3^3
    assert r33.lq == (619, 619)   # was (436, 536)
    assert i["lq_2033_mid"] == 619   # was 486
    near(i["lq_2033_lo_over_1000_limit"], 0.619, 1e-9)   # "overfill it by a quarter to a third"; box "1.2-1.3x"   # 2^3 (staggered ruling 2026-11-13): was 1.234   # 2026-12-21 (arXiv:2612.19261): was 0.436
    near(i["log10_hilbert_dim_2033"], 24 * math.log10(648) + 72 * math.log10(2), 1e-12)  # 648^24 2^72 # 2^3 (staggered ruling 2026-11-13): was 3^3
    assert round(i["log10_hilbert_dim_2033"]) == 89                                       # "~10^89" (2^3; was 301)


def test_2033_evolution_t_count(r33):
    i = r33.intermediates
    assert i["dt_2033_fm"] == pytest.approx(0.01)   # Delta t = a_t/10
    assert i["trotter_steps_2033"] == pytest.approx(400)   # "4 x 10^2 2nd-order Trotter steps"
    near(i["magnetic_t_per_link_step_2033"], 1.2312e+05, 0.001)   # "2.9e5": 56 U_mul + 24 U_inv + 3 U_Tr (H_I)   # CIRC1118-1: was 2.8590e5   # 2026-12-20 (4 T/AND): was 2.1452e5
    near(i["electric_t_per_link_step_2033_lower_bound"], 86688.1, 0.001)   # "8.9e4": 4 U_FFT + 2 U_Ph   # 2^3 (staggered ruling 2026-11-13): was 8.9087e4   # 2026-12-20 (4 T/AND): was 87347   # 2026-12-21 (arXiv:2612.19261): was 87143
    near(i["gauge_t_per_link_step_2033"], 2.0980e+5, 0.001)   # "3.7e5 T in all"   # 2^3 (staggered ruling 2026-11-13): was 3.7500e5   # CIRC1118-1: was 3.7321e5   # 2026-12-20 (4 T/AND): was 3.0187e5   # 2026-12-21 (arXiv:2612.19261): was 2.1026e+05
    # card RF3-ch5-s216 (2026-11-12): the draft's Sigma(216x3) hop row (was the Sigma(72x3) placeholder: hop 1.10095e5,
    # link-step 4.8463e5, step 3.9255e7, hop 22.7%, reference shot 1.5702e10, share='draft' 1.8116e10, BE 1.5411e9)
    near(i["hop_t_per_link_step_2033"], 225707, 1e-4)     # Sigma(216x3) draft counts at 4 T per AND (2026-12-20; was 278845 at 7 T)   # 2^3 (staggered ruling 2026-11-13): was 2.83815e5   # 2026-12-21 (arXiv:2612.19261): was 218641
    near(i["mass_t_per_site_step_2033"], 138.68, 1e-4)       # one HWP(9) at 4 T per adder (2026-12-20; was 160.74)   # 2^3 (staggered ruling 2026-11-13): was 164.77   # 2026-12-21 (arXiv:2612.19261): was 139.74
    near(i["t_per_link_step_2033"], 4.3555e+5, 0.001)         # "6.6e5 per link-step"   # 2^3 (staggered ruling 2026-11-13): was 6.5886e5   # CIRC1118-1: was 6.5211e5   # 2026-12-20 (4 T/AND): was 5.8076e5   # 2026-12-21 (arXiv:2612.19261): was 4.2895e+05
    near(i["t_per_step_2033"], 1.0453e+7, 0.001)              # "5.3e7 T"   # 2^3 (staggered ruling 2026-11-13): was 5.3368e7   # CIRC1118-1: was 1.5651e7   # 2026-12-20 (4 T/AND): was 1.3938e7   # 2026-12-21 (arXiv:2612.19261): was 1.0295e+07
    near(i["hop_share_of_step_2033"], 0.51821, 0.002)          # "43% of the step"   # 2^3 (staggered ruling 2026-11-13): was 0.4308   # CIRC1118-1: was 0.4276   # 2026-12-20 (4 T/AND): was 0.4801   # 2026-12-21 (arXiv:2612.19261): was 0.50971
    assert i["mass_share_of_step_2033"] < 1e-3               # "under 0.1% of the step"
    near(i["t_per_shot_2033_mu0_evolution"], 4.1813e+9, 0.001)   # reference shot to 4 fm/c "2.1e10"   # 2^3 (staggered ruling 2026-11-13): was 2.1347e10   # CIRC1118-1: was 6.2602e9   # 2026-12-20 (4 T/AND): was 5.5753e9   # 2026-12-21 (arXiv:2612.19261): was 4.1179e+09
    near(i["t_per_shot_2033_mu0_evolution_share_link"], 3.3568e+09, 0.001)   # 2026-12-21: share='link' sensitivity (was share='draft' 6.317e9)   # gap bullet "3.4e10"   # 2^3 (staggered ruling 2026-11-13): was 3.4336e10   # CIRC1118-1: was 1.0109e10   # 2026-12-20 (4 T/AND): was 9.4238e9
    near(i["t_per_shot_2033_be"], 4.0920e+8, 0.001)  # route (a) "~2.1e9 T/shot" with BE, at the BE's own eps   # 2^3 (staggered ruling 2026-11-13): was 2.0933e9   # CIRC1118-1: was 6.1375e8   # 2026-12-20 (4 T/AND): was 5.4526e8   # 2026-12-21 (arXiv:2612.19261): was 3.9952e+08
    # quench ruling (2026-10-05): the box prints the deepest shot at a_s = 0.2 fm, one circuit of quench prep + fit
    # evolution, at the corners (T = 300 MeV, 1/k, c = 2) and (225 MeV, 1/(2 pi T), c = 2 pi) (temperature ruling
    # 2026-10-05: T = 1.5 T_c^lat, T_c^lat = 150-200 MeV; was 1.05086e10, 3.14203e10 at T = 160 MeV)
    assert r33.hard_ops == (pytest.approx(1.70014e9, rel=1e-3), pytest.approx(6.28493e9, rel=1e-3))   # 2026-12-21 (arXiv:2612.19261): were 1.66886e9, 6.19885e9; 2026-12-20 (4 T/AND, U_FFT at 7): were 2.26640e9, 8.38131e9; CIRC1118-1: were 2.54721e9, 9.40696e9; 2^3; were 9.06056e9, 3.23463e10 on 3^3;   # were 6.66665e9, 2.37886e10 (placeholder hop)
    # the retired working figure (5e3 T/plaquette) gave the old box's 1.62e8
    assert i["legacy_t_per_shot_2033_at_5e3_per_plaq"] == pytest.approx(4.8e7)   # 2^3; was 1.62e8 on 3^3


def test_2033_hop_is_the_fermion_primitives_paper(a, r33, r28):
    """The 2033 hop is groups.hop_link_cost on the Sigma(216x3) row of arXiv:2612.19261 (ruling H. Lamm 2026-12-21,
    "full alignment with the citation"; until 2026-12-20 the unpublished draft's row): squish T as printed, flags as
    ANDs at 4 T, squish and flags per field (FP's N_f copies), the frame undo kept, rotations at the full fit; the
    mass is one HWP(9) per site. 2028 is pure gauge and has neither."""
    from estimates.groups import FERMION_PRIMITIVES, hop_link_cost, hop_workspace, staggered_mass_site, rhop_link
    assert a.hop_group_2033.value == "S216x3" and a.hop_group_2033.prov is c.Provenance.CITED
    assert a.hop_group_2033.src == "arxiv_2612_19261"
    assert m.hop_group(a, "S216x3") == "S216x3" and m.hop_group(a, "S36x3") == "S36x3" and m.hop_group(a, "S72x3") == "S72x3"
    assert "S216x3" in FERMION_PRIMITIVES and a.group_2033.value == "S216x3"   # the hop group IS the gauge group
    i = r33.intermediates
    near(i["eps_rot_2033"], EPS_33, 1e-12)
    h = hop_link_cost("S216x3", 3, eps=EPS_33, synthesis="rus", toffoli_convention="and")
    assert a.fermion_synthesis.value == "rus"
    near(i["hop_t_per_link_step_2033"], h["t"], 1e-12)
    assert (i["hop_toffoli_per_link_step_2033"], i["hop_t_direct_per_link_step_2033"],
            i["hop_n_rot_per_link_step_2033"]) == (3232, 126972, 3101)
    # 4 x 3 x 213 color ANDs + 3 x 220 hop flags + 16 HWP; 3 x 2 x (18778 + 2252) + 3 x 132 x 2; 12 x 126 + 3 x 132 x 4 + 5
    assert 4 * 3 * 213 + 3 * 220 + 16 == 3232 and 6 * (18778 + 2252) + 792 == 126972 and 12 * 126 + 1584 + 5 == 3101
    t_rot = 1.15 * math.log2(1 / EPS_33) + 9.2
    near(i["hop_t_per_link_step_2033"], 4 * 3232 + 126972 + 3101 * t_rot, 1e-12)
    near(i["hop_undo_t_per_link_step_2033"], 4 * 2 * 3 * 213 + 756 * t_rot, 1e-9)   # V_C^dag: 6 flag sets + 756 rotations
    near(i["hop_undo_t_per_link_step_2033"], 26031, 0.002)
    near(i["hop_t_per_link_step_2033_share_link"], 4 * (2556 + 220 + 16) + 2 * (18778 + 2252) + 792 + 3101 * t_rot, 1e-12)   # hop flags once
    near(i["hop_t_per_link_step_2033_share_link"], 1.3983e5, 0.001)
    near(i["hop_t_per_link_step_2033_no_undo"], 1.9968e5, 0.002)
    assert hop_link_cost("S216x3", 3, eps=EPS_33, share="field", toffoli_convention="and")["t"] == h["t"]   # the default IS share='field'
    near(i["hop_over_rhop_2033"], 14.57, 0.005)                                   # model-only comparison
    near(i["rhop_t_per_link_step_2033_retired"], rhop_link("S216x3", 3, 3, EPS_33, synthesis="rus-slope",
                                                           toffoli_convention="and")["t"], 1e-12)
    # the hop's peak workspace (FP Tab. 5: 32-bit angle register + 251 squish scratch) sets the ancilla: LQ 619
    assert i["hop_workspace_lq_2033"] == hop_workspace("S216x3")["peak"] == 283
    assert 283 > a.anc_2033.hi and r33.lq == (619, 619)
    ms = staggered_mass_site(3, 3, eps=EPS_33, toffoli_convention="and")
    near(i["mass_t_per_site_step_2033"], ms["t"], 1e-12)
    near(i["mass_t_per_site_step_2033"], 4 * t_rot + 28, 1e-12)   # 7 adder Toffolis at 4 T (was 49 at 7 T)
    # E26 (r22): a phasing group of k holds k - w(k) ancilla (was 21 and 11 with the weight register added on top)
    assert i["hop_phasing_hwp_ancilla_2033"] == c.hwp_ancilla(18) == 16 < a.anc_2033.lo   # LQ unchanged
    assert i["mass_hwp_ancilla_2033"] == c.hwp_ancilla(9) == 7
    near(i["t_per_link_step_2033"], i["gauge_t_per_link_step_2033"] + i["hop_t_per_link_step_2033"]
         + i["mass_t_per_site_step_2033"] / 3, 1e-12)
    names = {p.name for p in r33.breakdown}
    assert {"hop_colour_squish_and_parity_S216x3", "hop_colour_rotations_S216x3", "hop_hop_squish_and_flags_S216x3",
            "hop_hop_diagonalizers_S216x3", "hop_hop_phasing_hwp_S216x3", "mass_hwp_S216x3"} <= names
    assert all("arxiv_2612_19261" in (p.src + p.note) for p in r33.breakdown if p.name.startswith("hop_"))
    near(r33.breakdown_total(), r33.hard_ops[1], 1e-12)
    assert not any(p.name.startswith(("hop_", "mass_")) for p in r28.breakdown)
    near(i["t_per_link_step_2033_at_papers_fiducial_eps"], 7.2879e+5, 0.001)   # 2026-12-20 (4 T/AND): was 8.5966e5   # record (eps_T=1e-8 split over N_rot)   # 2^3 (staggered ruling 2026-11-13): was 9.4452e5   # CIRC1118-1: was 9.3101e5   # 2026-12-21 (arXiv:2612.19261): was 7.9946e5
    near(i["t_per_shot_2033_mu0_evolution_at_papers_fiducial_eps"], 6.9963e+9, 0.001)   # 2026-12-20 (4 T/AND): was 8.2528e9   # 2^3 (staggered ruling 2026-11-13): was 3.0602e10   # CIRC1118-1: was 8.9377e9   # 2026-12-21 (arXiv:2612.19261): was 7.6750e9
    with pytest.raises(ValueError):
        dataclasses.replace(a, fermion_synthesis=c.Cited("rus-slope", "x"))   # never slope-only for new prices


def test_2033_electric_is_the_compiled_s216_fft(r33):
    """s648: the Sigma(216x3) paper constructs the fast transform (COMPILED in groups.py), so there is no
    floor / dense split; the old Sigma(72x3) dense fallback (~3.0e11 T/shot) is retired."""
    i = r33.intermediates
    # the dense record is priced at the papers' 7 T; the box's electric term converts U_Phi only (2026-12-20)
    near(i["electric_dense_over_magnetic_2033"], i["electric_over_magnetic_2033"], 3e-3)
    near(i["t_per_shot_2033_mu0_evolution_dense_fourier"], i["t_per_shot_2033_mu0_evolution"], 1e-3)
    rows = {p.name: p for p in r33.breakdown}
    for name in ("U_inv_S216x3", "U_mul_S216x3", "U_Tr_S216x3", "U_FFT_S216x3", "U_phi_S216x3"):
        assert rows[name].status is c.CircuitStatus.COMPILED
    assert "COMPILED fast transform" in rows["U_FFT_S216x3"].note


def test_2033_breakdown_is_one_quench_plus_fit_shot(a, r33):
    """Contract rule 2: the breakdown sums to a per-shot total: ONE shot at a_s = 0.2 fm at the slow corner (tau =
    1/(2 pi T), c = 2 pi, T = 225 MeV), 572 quench steps + 32 fit steps of the same primitives (quench ruling 2026-10-05; the Gibbs
    and E-rho-OQ preparation rows are retired). s648: H_I multiplicities, 56 U_mul, 24 U_inv, 3 U_Tr, 4 U_FFT, 2 U_Ph
    per link-step at d = 3."""
    i = r33.intermediates
    rows = {p.name: p for p in r33.breakdown}
    hop_rows = {"hop_colour_squish_and_parity_S216x3", "hop_colour_rotations_S216x3", "hop_hop_squish_and_flags_S216x3",
                "hop_hop_diagonalizers_S216x3", "hop_hop_phasing_hwp_S216x3"}
    assert set(rows) == {"U_inv_S216x3", "U_mul_S216x3", "U_Tr_S216x3", "U_FFT_S216x3", "U_phi_S216x3",
                         "mass_hwp_S216x3"} | hop_rows
    steps = i["quench_prep_steps"][1] + i["fit_steps"][1][1]
    assert steps == 572 + 27 == 599   # 2^3; was 572 + 32 = 604 on 3^3
    for n in hop_rows:
        assert rows[n].count == pytest.approx(24 * steps) # 2^3 (staggered ruling 2026-11-13): was 3^3
    assert rows["mass_hwp_S216x3"].count == pytest.approx(8 * steps) # 2^3 (staggered ruling 2026-11-13): was 3^3
    near(r33.breakdown_total(), i["t_deepest"][1], 1e-9)
    near(r33.breakdown_total(), r33.hard_ops[1], 1e-9)
    for name, mult in (("U_mul_S216x3", 28), ("U_inv_S216x3", 24),   # CIRC1118-1: U_mul was 56
                        ("U_Tr_S216x3", 3), ("U_FFT_S216x3", 4),
                       ("U_phi_S216x3", 2)):
        assert rows[name].count == pytest.approx(mult * 24 * steps) # 2^3 (staggered ruling 2026-11-13): was 3^3
    assert rows["U_mul_S216x3"].t_each == GROUPS["S216x3"].primitives["U_mul"].t_report(EPS_33, "and") == 4 * 364   # Toffoli-only, 4 T per AND (2026-12-20; 2548 at 7 T)
    assert rows["U_FFT_S216x3"].t_each == GROUPS["S216x3"].primitives["U_FFT"].t(c.eps_rot_for(N_ROT_33 * 599 / 400))   # held at 7 T
    eps604 = c.eps_rot_for(N_ROT_33 * 599 / 400)   # 2^3: 599 steps (was 604)
                                  # its own R-TOL tolerance (604 steps)
    near(rows["U_Tr_S216x3"].t_each, GROUPS["S216x3"].primitives["U_Tr"].t_report(eps604, "and"), 1e-12)
    assert not any("gibbs" in n or "eroq" in n for n in rows)


def test_2033_momentum_and_decay_times(r33):
    i = r33.intermediates
    near(i["L_2033_fm"], 0.4, 1e-9)                 # "L = 0.4 fm" (2^3; was 0.6)
    near(i["k_min_2033_GeV"], 3.1, 0.02)            # "k_min = 2 pi / L ~ 3.1 GeV" (2^3; was 2.1)
    # temperature ruling (2026-10-05): T = 1.5 T_c^lat, T_c^lat = 150-200 MeV -> T = 225-300 MeV; pairs are (T lo, T hi)
    assert i["T_c_lat_2033_MeV"] == (150, 200) and i["T_2033_MeV"] == (225, 300)
    near(i["T_a_s_2033"][0], 0.228, 0.002) and near(i["T_a_s_2033"][1], 0.304, 0.002)
    near(i["LT_2033"][0], 0.456, 0.002)                 # "LT ~ 0.5-0.6" (2^3; was 0.684, "0.7-0.9"), below 1: a small hot box, not a medium
    near(i["LT_2033"][1], 0.608, 0.002)   # was 0.912
    assert max(i["LT_2033"]) < 1.0
    near(i["k_min_over_T_2033"][0], 13.78, 0.002)        # "k_min ~ 10-14 T" (2^3; was 9.18, "7-9 T") (was ~13 T at 160 MeV)
    near(i["k_min_over_T_2033"][1], 10.33, 0.002)   # was 6.89
    # the hydrodynamic tau = T/((eta/s) k^2) at eta/s = 0.15 is a record the chapter says has no basis at this k
    assert i["eta_s_assumed"] == 0.15
    near(i["tau_decay_at_eta_s_assumed_fm"][0], 0.0308, 0.002)   # "~0.07-0.09 fm/c" (was 0.049)   # 2^3 (staggered ruling 2026-11-13): was 0.0693
    near(i["tau_decay_at_eta_s_assumed_fm"][1], 0.0411, 0.002)   # was 0.0924
    near(i["n_decay_times_at_eta_s_assumed"][0], 129.8, 0.002)   # was 57.7
    near(i["n_decay_times_at_eta_s_assumed"][1], 97.4, 0.002)   # was 43.3


def test_temperature_is_1p5_tc_lat(a):
    """Author ruling 2026-10-05: the 2033 target is T = 1.5 T_c^lat (the 2028 convention), T_c^lat the crossover of the
    simulated lattice theory, unknown, bracketed 150-200 MeV from the HotQCD chiral-limit and physical crossovers; no
    T_2033_MeV input remains. The ruling measured T_c^lat in situ. Since 2026-11-12 (card RF3-ch5-M2) the chapter takes
    it from Euclidean simulation and the in-situ scan (tc_diag_*) is a record."""
    assert a.eta_s_assumed.prov is c.Provenance.STATED and a.eta_s_assumed.lo == 0.15
    assert not hasattr(a, "T_2033_MeV") and not hasattr(a, "tau_decay_fm")
    assert a.Tc_lat_2033_MeV.prov is c.Provenance.ASSUMED and (a.Tc_lat_2033_MeV.lo, a.Tc_lat_2033_MeV.hi) == (150, 200)
    assert "arxiv_1903_04801" in a.Tc_lat_2033_MeV.src and "arxiv_1812_08235" in a.Tc_lat_2033_MeV.src
    assert a.T_over_Tc_2033.prov is c.Provenance.STATED and a.T_over_Tc_2033.lo == 1.5 == a.T_over_Tc_2028.lo
    assert a.T_2033() == (225, 300)
    for bad in (dict(Tc_lat_2033_MeV=c.Assumed((200.0, 150.0), "x")), dict(T_over_Tc_2033=c.Stated(0.0, "x")),
                dict(tc_diag_points=c.Assumed(-1, "x"))):
        with pytest.raises(ValueError):
            dataclasses.replace(a, **bad)
    tex = TEX.read_text()
    assert r"$T=1.5\,T_c^{\rm lat}$" in tex and r"$T_c^{\rm lat}$" in tex
    assert r"\cite{arxiv_1903_04801}" in tex and r"\cite{arxiv_1812_08235}" in tex
    assert "160" not in tex.replace("$160$ T per site-step", "")      # no physical-QCD 160 MeV left in the chapter
    assert r"$LT\approx 0.5$--$0.6$" in tex   # 2^3; was 0.7--0.9
    assert True and r"With $LT<1$ the lattice is shorter than the thermal length $1/T$, so no hydrodynamic modes $k\ll T$ exist" in tex   # re-pinned 2026-12-23 (markup card): was 'the box is smaller than the thermal wavelength, so it cannot hold a hydrodynamic medium'   # MD1117-16 2026-11-17: was '... so it is not a medium'
    # re-pinned 2026-11-09 (referee cards, Q5-6): the decay-time sentence became Fig. (eta/s = 0.15 is in the plot label); T stays in the prose
    assert r"The counts are for $T=225$--$300$ MeV ($1.5\,T_c^{\rm lat}$ over that range)" in tex


def test_2033_volume_requirements(r33):
    i = r33.intermediates
    assert 0.6 <= i["m_pi_L_2033_lo"] <= 0.61 and 0.81 <= i["m_pi_L_2033_hi"] <= 0.82   # "m_pi L ~ 0.6-0.8" (2^3; was 0.9-1.3, "~1")
    near(i["L_for_mpiL4_fm"], 2.3, 0.03)            # "L >~ 2.3 fm" (at m_pi = 350 MeV)
    near(i["L_ext_sites"], 12, 0.07)                # "~12^3 lattice"
    assert i["lq_12cubed_lo"] == 3 * 1728 * 11 + 9 * 1728 + 283 == 72859  # Eq. (Nq) at 11 qubits/link (s648); 2026-12-21: hop workspace 283 (was + 100 = 72676)
    near(i["lq_12cubed_lo"], 7e4, 0.04)             # "~7e4 LQ"
    near(i["factor_beyond_2033"], 70, 0.04)         # "factor of ~70" beyond the 1000-LQ limit
    near(i["lq_12cubed_over_lanl"], 2.0, 0.02)      # "about twice the 36,000-LQ LANL estimate"
    assert (i["lq_4cubed_lo"], i["lq_4cubed_hi"]) == (2971, 2971)   # 2026-12-21: hop workspace 283 (was (2788, 2888), "4^3, 2788--2888 LQ")
    near(i["k_min_over_T_at_L_ext_fm"][0], 2.40, 0.005)   # "k_min ~ 1.8-2.4 T" at L ~ 2.3 fm (T = 225-300 MeV)
    near(i["k_min_over_T_at_L_ext_fm"][1], 1.80, 0.005)
    near(i["k_min_over_T_at_12cubed"][0], 2.30, 0.005)    # "(1.7-2.3 T on the 12^3 lattice)"
    near(i["k_min_over_T_at_12cubed"][1], 1.72, 0.005)
    near(i["L_for_kmin_eq_T_fm"][0], 5.51, 0.005)         # "requires L >~ 4-6 fm" (was 7.75 at 160 MeV)
    near(i["L_for_kmin_eq_T_fm"][1], 4.13, 0.005)
    assert i["sigma360_qubits_per_link_dense"] == 11   # "ceil(log2 1080) = 11 dense"
    assert i["sigma360_qubits_per_link"] == 12      # "12 qubits/link in its compiled encoding"
    assert i["sigma360_extra_lq"] == 24             # "+24 LQ on the 2^3 lattice": 24 x (12 - 11); was 81 on 3^3


def test_2033_eps_l_requirement_r3(r33):
    """R3: RFI 1e9 is the ceiling; eps_l is a requirement at 0.1 expected faults per shot. These keys are the 4 fm/c
    reference shot (the r23 box), kept as model records; r25 numbers are in test_2033_own_depth_*. s648 values."""
    i = r33.intermediates
    assert i["ceiling_2033_t"] == 1e9
    near(i["ratio_reference_to_ceiling"], 4.1813, 0.001)   # 2^3 (staggered ruling 2026-11-13): was 21.35   # CIRC1118-1: was 6.26   # 2026-12-20 (4 T/AND): was 5.575   # 2026-12-21 (arXiv:2612.19261): was 4.1179
    near(i["eps_l_required_reference"], 2.3916e-11, 0.001)   # 2^3 (staggered ruling 2026-11-13): was 4.684e-12   # CIRC1118-1: was 1.597e-11   # 2026-12-20 (4 T/AND): was 1.794e-11   # 2026-12-21 (arXiv:2612.19261): was 2.4284e-11
    # the reference-shot (4 fm/c) keys above are records; the box's eps_l are the deepest quench + fit shots
    assert r33.epsilon_l == (i["eps_l_deepest"][1], i["eps_l_deepest"][0])
    near(0.1 / i["t_per_shot_2033_be"], 2.444e-10, 0.001)   # 2026-12-20 (4 T/AND): was 1.834e-10   # 2^3 (staggered ruling 2026-11-13): was 4.777e-11   # CIRC1118-1: was 1.629e-10   # 2026-12-21 (arXiv:2612.19261): was 2.503e-10


def test_2033_shots_campaign_and_wall_time_reference_records(r33):
    """The r23 pricing (every shot to 4 fm/c, 1e3 shots per grid point, 96 points), kept as model records only; the
    chapter no longer prints it (r25, R4). s648 values."""
    i = r33.intermediates
    assert i["n_grid_2033"] == 96 and i["shots_2033"] == pytest.approx(9.6e4)
    assert not any("machine" in k for k in i)
    near(i["n_subroutine_calls"], 1.92e5, 1e-9)


def test_2033_own_depth_design_and_shots(a, r33):
    """r25 (R1, R4): two fit points at Gamma t = 0.5 and 1.8 (20/80), rounded up onto the 0.01 fm/c grid, over the
    decay band 1/k = 0.0955 .. 1/(2 pi T) = 0.140 fm/c at T = 225 MeV (temperature ruling 2026-10-05; was 0.196 at
    160 MeV); shots from the Fisher information (c0, Gamma free, Cbar = 0.16): 30% first result, 20% campaign.
    s648: the H_I step rule binds both deepest shots."""
    i = r33.intermediates
    assert i["T_corners_MeV"] == (300, 225)                                   # cheap corner at T hi, expensive at T lo
    near(i["tau_band_fm"][0], 197.327 / (2 * math.pi * 197.327 / 0.4), 1e-12)   # T1: fast end 1/k = 0.0637 fm/c (2^3; was 0.0955 on 3^3)
    near(i["tau_band_fm"][0], 0.0637, 1e-3)                                    # "1/k ~ 0.06 fm/c" (was 0.0955)
    near(i["tau_band_fm"][1], 197.327 / (2 * math.pi * 225), 1e-12)          # "1/(2 pi T) ~ 0.14 fm/c"
    assert i["fit_steps_grid"] == ((4, 12), (7, 26))                          # the a_t/10 grid (2^3; was ((5, 18), (7, 26)))
    assert i["fit_steps"] == ((4, 12), (7, 27))                               # step rule (H_I): 26 -> 27 (2^3; was ((5, 19), (7, 32)))
    near(i["fit_t_fm"][1][1], 0.26, 1e-9)                                      # "0.18-0.26 fm/c"
    near(i["fit_t_fm"][0][1], 0.12, 1e-9)   # 2^3 (staggered ruling 2026-11-13): was 0.18
    assert all(x >= 0.5 for pair in i["fit_x_realized"] for x in pair)        # the transient is excluded
    near(i["shots_per_point_campaign_design_nominal"], 3.42e4, 0.001)         # shot audit design B
    near(i["shots_per_point_campaign"][0], 4.43e4, 0.001)                     # "3.4-3.6e4 per point" (a_s = 0.2 fm)   # 2^3 (staggered ruling 2026-11-13): was 3.599e4
    near(i["shots_per_point_campaign"][1], 3.443e4, 0.001)
    near(i["shots_first_result"][0], 1.969e4, 0.001)                           # "1.5-2.0e4" (2^3; was 1.600e4, "1.5-1.6e4")
    near(i["shots_first_result"][1], 1.530e4, 0.001)
    for k in (0, 1):                                                          # 30% vs 20%: Fisher scales as 1/target^2
        near(i["shots_first_result"][k] / i["shots_per_point_campaign"][k], (0.2 / 0.3) ** 2, 1e-12)
    near(i["design_A_over_B"], 0.366, 0.002)                                   # "0.37x"
    near(i["design_C_over_B"], 2.72, 0.002)                                    # "2.7x"
    assert (i["n_points_campaign"], i["n_points_mu0"], i["n_points_mupos"]) == (16, 4, 12)
    near(i["shots_campaign"][0], 1.4175e6, 0.001)                              # "1.1e6" (both spacings)   # 2^3 (staggered ruling 2026-11-13): was 1.1518e6
    near(i["shots_campaign"][1], 1.1406e6, 0.001)
    assert r33.shots == (i["shots_campaign"][1], i["shots_campaign"][0])
    # each shot is its own R-TOL circuit: quench prep + fit steps (quench ruling 2026-10-05)
    for q, (n1, n2), (e1, e2) in zip(i["quench_prep_steps"], i["fit_steps"], i["eps_rot_fit_points"]):
        near(e1, c.eps_rot_for(N_ROT_33 * (q + n1) / 400), 1e-12)
        near(e2, c.eps_rot_for(N_ROT_33 * (q + n2) / 400), 1e-12)
    near(i["eps_rot_fit_points"][0][0], 2.342e-5, 0.01)                        # 152 + 5 steps   # 2^3 (staggered ruling 2026-11-13): was 1.084e-5   # 2026-12-21 (arXiv:2612.19261): was 1.997e-5
    near(i["eps_rot_fit_points"][1][1], 1.195e-5, 0.01)                        # 572 + 32 steps   # 2^3 (staggered ruling 2026-11-13): was 5.525e-6   # 2026-12-21 (arXiv:2612.19261): was 1.019e-5
    near(i["t_rot_fit_points"][0][0], 26.89, 0.002)                            # 28.2-29.3 T per rotation   # 2^3 (staggered ruling 2026-11-13): was 28.17   # 2026-12-21 (arXiv:2612.19261): was 27.15
    near(i["t_rot_fit_points"][1][1], 28.01, 0.002)   # 2^3 (staggered ruling 2026-11-13): was 29.29   # 2026-12-21 (arXiv:2612.19261): was 28.27
    o = m.own_depth_2033(m.Assumptions())
    p2 = o["second"]["r"][1]["pts"][-1]                                        # the second spacing's late shot
    assert p2["steps"] == 40 and p2["prep_steps"] == 755   # 2^3; was 48
    near(p2["eps"], c.eps_rot_for(N_ROT_33 * 795 / 400), 1e-12)   # 2^3: 755 + 40 (was 803)


def test_2033_own_depth_per_shot_and_eps_l(r33):
    """Box per-shot row and eps_l (R3 at 0.1 faults per shot) with the quench preparation in every shot (author ruling
    2026-10-05): ramp 20 steps + c / T at the a_t/10 grid step, c = 2 at T = 300 MeV (132 steps) to 2 pi at 225 MeV
    (552), then the fit evolution
    (19 / 52 steps), one circuit at its own eps. Shots unchanged."""
    i = r33.intermediates
    near(i["quench_inv_T_steps"][0], 65.776, 1e-4)                 # 1/T = 0.658 fm/c at 300 MeV, dt = 0.01 fm/c
    near(i["quench_inv_T_steps"][1], 87.701, 1e-4)                 # 0.877 fm/c at 225 MeV (was 123.3 at 160 MeV)
    assert i["quench_ramp_steps"] == 20                            # one a_s = 0.2 fm/c
    assert i["quench_th_steps"] == (132, 552)                      # ceil(2 x 65.78), ceil(2 pi x 87.70)
    assert i["quench_prep_steps"] == (152, 572)                    # box "152-572 steps"
    near(i["quench_t_th_fm"][0], 1.3155, 1e-3)
    near(i["quench_t_th_fm"][1], 5.5104, 1e-3)
    # card RF3-ch5-s216 (2026-11-12), Sigma(216x3) hop row; with the placeholder: 5.9259e9, 2.2528e10; 7.4074e8,
    # 1.2603e9; 6.66665e9, 2.37886e10 ("6.7e9-2.4e10")
    near(i["quench_prep_t"][0], 1.5757e+9, 1e-3)                    # "8.1e9-3.1e10 quench"   # 2^3 (staggered ruling 2026-11-13): was 8.0538e9   # CIRC1118-1: was 2.3608e9   # 2026-12-20 (4 T/AND): was 2.1006e9   # 2026-12-21 (arXiv:2612.19261): was 1.5468e+09
    near(i["quench_prep_t"][1], 6.0016e+9, 1e-3)   # 2^3 (staggered ruling 2026-11-13): was 3.0633e10   # CIRC1118-1: was 8.9829e9   # 2026-12-20 (4 T/AND): was 8.0035e9   # 2026-12-21 (arXiv:2612.19261): was 5.9194e+09
    near(i["t_fit_deepest"][0], 1.2440e+8, 1e-3)                   # "1.0e9-1.7e9 fit evolution"   # 2^3 (staggered ruling 2026-11-13): was 1.00673e9   # CIRC1118-1: was 1.86381e8   # 2026-12-20 (4 T/AND): was 1.65834e8   # 2026-12-21 (arXiv:2612.19261): was 1.2211e+08
    near(i["t_fit_deepest"][1], 2.8329e+8, 1e-3)   # 2^3 (staggered ruling 2026-11-13): was 1.71371e9   # CIRC1118-1: was 4.2402e8   # 2026-12-20 (4 T/AND): was 3.7779e8   # 2026-12-21 (arXiv:2612.19261): was 2.7941e+08
    near(i["t_deepest"][0], 1.7001e+9, 1e-3)                       # box "9.1e9-3.2e10" at a_s = 0.2 fm   # 2^3 (staggered ruling 2026-11-13): was 9.06056e9   # CIRC1118-1: was 2.54721e9   # 2026-12-20 (4 T/AND): was 2.26640e9   # 2026-12-21 (arXiv:2612.19261): was 1.6689e+09
    near(i["t_deepest"][1], 6.2849e+9, 1e-3)   # 2^3 (staggered ruling 2026-11-13): was 3.23463e10   # CIRC1118-1: was 9.40696e9   # 2026-12-20 (4 T/AND): was 8.38131e9   # 2026-12-21 (arXiv:2612.19261): was 6.1989e+09
    for k in (0, 1):
        near(i["t_deepest"][k], i["quench_prep_t"][k] + i["t_fit_deepest"][k], 1e-12)
    near(i["ratio_deepest_to_budget"][0], 1.7001, 0.002)            # "9-32 times the 2033 target"   # 2^3 (staggered ruling 2026-11-13): was 9.061   # CIRC1118-1: was 2.547   # 2026-12-20 (4 T/AND): was 2.266   # 2026-12-21 (arXiv:2612.19261): was 1.6689
    near(i["ratio_deepest_to_budget"][1], 6.2849, 0.002)   # 2^3 (staggered ruling 2026-11-13): was 32.35   # CIRC1118-1: was 9.407   # 2026-12-20 (4 T/AND): was 8.381   # 2026-12-21 (arXiv:2612.19261): was 6.1989
    near(i["quench_prep_over_fit"][0], 12.67, 0.002)                # "13-21 times the fit evolution" (2^3; was 8.00, "8-18")
    near(i["quench_prep_over_fit"][1], 21.19, 0.002)   # was 17.88
    assert i["t_deepest"][0] > 1.5 * 1e9                           # both corners are past the 1.5x line: a co-design gap
    near(i["eps_l_deepest"][1], 1.5911e-11, 0.002)                 # box "<~ 1.1e-11" (2^3; was 3.0915e-12)   # CIRC1118-1: was 1.0630e-11   # 2026-12-20 (4 T/AND): was 1.1931e-11   # 2026-12-21 (arXiv:2612.19261): was 1.6132e-11
    near(i["eps_l_deepest"][0], 5.8819e-11, 0.002)                 # "3.9e-11 at the fast corner" (was 1.1037e-11)   # CIRC1118-1: was 3.9259e-11   # 2026-12-20 (4 T/AND): was 4.4123e-11   # 2026-12-21 (arXiv:2612.19261): was 5.9921e-11
    near(i["shot_time_deepest_s"][0] / 3600, 0.47226, 0.001)   # 2026-12-20 (4 T/AND): was 0.6296         # box "shot 0.7-2.6 h" (2^3; was 2.517, "2.5-9.0 h")   # CIRC1118-1: was 0.7076   # 2026-12-21 (arXiv:2612.19261): was 0.46357
    near(i["shot_time_deepest_s"][1], 6284.9, 0.001)   # 2026-12-20 (4 T/AND): was 8381.3                # 9.4e3 s = 2.6 h at a_s = 0.2 fm (was 32346)   # CIRC1118-1: was 9407.1   # 2026-12-21 (arXiv:2612.19261): was 6198.9
    # T3: the second spacing's late shot (own step, dt = 0.0075 fm/c): 755 quench steps + 40 fit steps (48 on 3^3)
    assert i["second_spacing_quench_prep_steps"] == (196, 755)
    assert i["quench_prep_steps_deepest_campaign"] == (196, 755)
    near(i["t_deepest_campaign"][1], 8.3633e+9, 1e-3)              # box "second spacing 8.4e9" ("1.3e10 on the second spacing's late shot" on 2^3 until CIRC1118-1; was 4.3106e10)   # CIRC1118-1: was 1.2515e10   # 2026-12-20 (4 T/AND): was 1.1154e10   # 2026-12-21 (arXiv:2612.19261): was 8.2572e+09
    near(i["eps_l_deepest_campaign"][1], 1.1957e-11, 0.002)        # "8.0e-12 on the second spacing" (2^3; was 2.3198e-12)   # CIRC1118-1: was 7.990e-12   # 2026-12-20 (4 T/AND): was 8.966e-12   # 2026-12-21 (arXiv:2612.19261): was 1.2111e-11
    assert i["deepest_shot_spacing_fm"] == (0.15, 0.15)
    near(i["second_spacing_own_step_t_deepest"][1], i["t_deepest_campaign"][1], 1e-12)
    # the eight corners of the (T, tau, c) band: the box quotes (300, 1/k, 2) and (225, 1/(2 pi T), 2 pi)
    tc = i["t_deepest_corners"]
    assert len(tc) == 8 and min(tc.values()) == i["t_deepest"][0] and max(tc.values()) == i["t_deepest"][1]
    near(tc[(300.0, "2piT", round(2 * math.pi, 4))], 4.7408e+9, 0.002)   # 2026-12-20 (4 T/AND): was 6.322e9   # 2^3; was 2.4255e10   # CIRC1118-1: was 7.097e9   # 2026-12-21 (arXiv:2612.19261): was 4.6711e9
      # the ruling's "~17x" is this corner (T hi only)
    # in-situ T_c^lat diagnostic (a record since 2026-11-12, in no wall time): 10 energies x 100 prep-only shots,
    # 5-6% of the first result's wall
    assert i["tc_diag_shots"] == 1000
    near(i["tc_diag_t_per_shot"][0], 1.5746e+9, 0.002)                  # prep-only circuit at its own eps   # 2^3 (staggered ruling 2026-11-13): was 8.0458e9   # CIRC1118-1: was 2.3593e9   # 2026-12-20 (4 T/AND): was 2.0990e9   # 2026-12-21 (arXiv:2612.19261): was 1.5452e+09
    near(i["tc_diag_t_per_shot"][1], 5.9991e+9, 0.002)   # 2^3 (staggered ruling 2026-11-13): was 3.0619e10   # CIRC1118-1: was 8.9794e9   # 2026-12-20 (4 T/AND): was 8.0000e9   # 2026-12-21 (arXiv:2612.19261): was 5.9159e+09
    near(i["tc_diag_wall_yr"][0], 0.201777, 0.005)   # R4-ch05-N01-F (24 hop rounds, 2026-12-22): was 0.151760   # 2026-12-21 (D_M from the circuit walk): was 0.10509;                        # 0.25-0.97 yr (model record)   # 2^3 (staggered ruling 2026-11-13): was 0.2550   # CIRC1118-1: was 0.07791   # 2026-12-20 (4 T/AND): was 0.07251   # 2026-12-21 (arXiv:2612.19261): was 0.099944   # 2026-12-21 (measured squish): was 0.119213
    near(i["tc_diag_wall_yr"][1], 0.77459, 0.005)   # R4-ch05-N01-F (24 hop rounds, 2026-12-22): was 0.58204   # 2026-12-21 (D_M from the circuit walk): was 0.40148;   # 2^3 (staggered ruling 2026-11-13): was 0.9702   # CIRC1118-1: was 0.2992   # 2026-12-20 (4 T/AND): was 0.2789   # 2026-12-21 (arXiv:2612.19261): was 0.38212   # 2026-12-21 (measured squish): was 0.45956
    assert 0.045 < min(i["tc_diag_over_first_result"]) and max(i["tc_diag_over_first_result"]) < 0.07   # 2^3: 4.7-6.3% (was > 5%)


def test_2033_own_depth_walls(r33):
    """One machine, each shot max(N_T x 1 us, D_R x 10 us) + 0.1 ms at the high depth schedule, D_R = D_T + D_M with
    D_M the measurement layers of step_meas_layers_2033 (ruling 2026-12-20). F* = N_T / D_T = 6.7 < 10, so every shot
    is depth-bound. Quench ruling: the walls carry the preparation."""
    i = r33.intermediates
    # card RF3-ch5-s216 (2026-11-12): were 3.324, 11.44 ("3.3-11 yr"); 270.9, 998.5; 54.18, 199.7; 7.478, 25.74; 0.6647
    near(i["wall_first_result_yr"][0], 4.24847, 0.002)   # R4-ch05-N01-F (24 hop rounds, 2026-12-22): was 3.1952   # 2026-12-21 (D_M from the circuit walk): was 2.2121;              # "4.5-16 yr"   # 2^3 (staggered ruling 2026-11-13): was 4.517   # CIRC1118-1: was 1.64   # 2026-12-20 (4 T/AND): was 1.527   # 2026-12-21 (arXiv:2612.19261): was 2.1039   # 2026-12-21 (measured squish): was 2.5106
    near(i["wall_first_result_yr"][1], 12.3382, 0.002)   # R4-ch05-N01-F (24 hop rounds, 2026-12-22): was 9.2709   # 2026-12-21 (D_M from the circuit walk): was 6.3941;   # 2^3 (staggered ruling 2026-11-13): was 15.556   # CIRC1118-1: was 4.766   # 2026-12-20 (4 T/AND): was 4.442   # 2026-12-21 (arXiv:2612.19261): was 6.0859   # 2026-12-21 (measured squish): was 7.3212
    # 2^3: the fast-end shot is depth-limited (F* = 9.6 < 10 at the high schedule), so the wall exceeds the serial
    # baseline there (was equal on 3^3)
    assert i["wall_first_result_d"][0] > i["wall_first_result_d_baseline"][0]
    assert i["wall_first_result_d"][1] > i["wall_first_result_d_baseline"][1]
    fc = i["first_result_corners"]
    assert len(fc) == 8 and 3.95 < min(fc.values()) < 3.96 and 15.52 < max(fc.values()) < 15.54   # R4-ch05-N01-F (24 hop rounds, 2026-12-22): was 2.97-2.98, 11.66-11.68;   # 2026-12-21 (measured squish): was 2.33-2.34, 9.21-9.22; 2026-12-21 (arXiv:2612.19261): was 1.95-1.96, 7.65-7.67; 2026-12-21 (D_M from the circuit walk): was 2.05-2.06, 8.04-8.06;   # 2026-12-20 (4 T/AND, D_M): was 1.42-1.43, 5.58-5.60   # CIRC1118-1: was 1.52-1.53, 5.99-6.01;   # 2^3; was 4.5-4.55, 15.95-16.0
      # (225, 1/k, 2 pi) 15.96 is not a box corner; the box quotes (225, 1/(2 pi T), 2 pi), 15.56
    near(i["campaign_two_spacings_yr_own"][0], 348.034, 0.001)   # R4-ch05-N01-F (24 hop rounds, 2026-12-22): was 261.73   # 2026-12-21 (D_M from the circuit walk): was 181.13;      # "130-420 yr" (2^3; was 368.2, "370-1400 yr")   # CIRC1118-1: was 134.4   # 2026-12-20 (4 T/AND): was 125.1   # 2026-12-21 (arXiv:2612.19261): was 172.28   # 2026-12-21 (measured squish): was 205.76
    near(i["campaign_two_spacings_yr_own"][1], 1077.24, 0.001)   # R4-ch05-N01-F (24 hop rounds, 2026-12-22): was 809.34   # 2026-12-21 (D_M from the circuit walk): was 557.93;   # was 1357.8   # CIRC1118-1: was 416.1   # 2026-12-20 (4 T/AND): was 388   # 2026-12-21 (arXiv:2612.19261): was 531.09   # 2026-12-21 (measured squish): was 639.53
    # 2^3: the fast-end campaign is depth-limited (F* 9.5-9.6 < 10); on 3^3 it equalled the baseline with F* > 10
    assert i["campaign_two_spacings_yr_own"][0] > i["campaign_two_spacings_yr_own_baseline"][0]
    assert 3.1 < min(i["f_star_min_shot_hi"]) < 3.2   # R4-ch05-N01-F (24 hop rounds, 2026-12-22): was 4.2-4.3;   # 2026-12-21 (measured squish): was 4.6-4.7; 2026-12-21 (arXiv:2612.19261, D_M): was 6.5-7; 2026-12-20 (4 T/AND): was 9-10
    near(i["campaign_reduction_needed_own"][0], 69.6069, 0.002)   # R4-ch05-N01-F (24 hop rounds, 2026-12-22): was 52.345   # 2026-12-21 (D_M from the circuit walk): was 36.225;     # "27-83x the five-year window" (2^3; was 73.64, "74-270x")   # CIRC1118-1: was 26.88   # 2026-12-20 (4 T/AND): was 25.02   # 2026-12-21 (arXiv:2612.19261): was 34.456   # 2026-12-21 (measured squish): was 41.151
    near(i["campaign_reduction_needed_own"][1], 215.447, 0.002)   # R4-ch05-N01-F (24 hop rounds, 2026-12-22): was 161.87   # 2026-12-21 (D_M from the circuit walk): was 111.59;   # was 271.6   # CIRC1118-1: was 83.23   # 2026-12-20 (4 T/AND): was 77.59   # 2026-12-21 (arXiv:2612.19261): was 106.22   # 2026-12-21 (measured squish): was 127.91
    near(i["grid_point_yr_own"][0], 9.55905, 0.002)   # R4-ch05-N01-F (24 hop rounds, 2026-12-22): was 7.1892   # 2026-12-21 (D_M from the circuit walk): was 4.9772;                 # one 20% grid point takes 3.7-11 yr (2^3; was 10.16)   # CIRC1118-1: was 3.691   # 2026-12-20 (4 T/AND): was 3.435   # 2026-12-21 (arXiv:2612.19261): was 4.7338   # 2026-12-21 (measured squish): was 5.6489
    near(i["grid_point_yr_own"][1], 27.761, 0.002)   # R4-ch05-N01-F (24 hop rounds, 2026-12-22): was 20.860   # 2026-12-21 (D_M from the circuit walk): was 14.387;   # was 35.00   # CIRC1118-1: was 10.72   # 2026-12-20 (4 T/AND): was 9.996   # 2026-12-21 (arXiv:2612.19261): was 13.693   # 2026-12-21 (measured squish): was 16.473
    assert i["grid_points_in_horizon_own"] == (0, 0)             # 2026-12-21 (arXiv:2612.19261): a point takes 5.6 yr, none fits (was (1, 0); before 2^3 (0, 0))
    near(i["first_result_over_horizon"][0], 0.849693, 0.002)   # R4-ch05-N01-F (24 hop rounds, 2026-12-22): was 0.63904   # 2026-12-21 (D_M from the circuit walk): was 0.44242;   # 2^3; was 0.9034   # CIRC1118-1: was 0.3281   # 2026-12-20 (4 T/AND): was 0.3054   # 2026-12-21 (arXiv:2612.19261): was 0.42078   # 2026-12-21 (measured squish): was 0.50212
            # the fast corner's first result still fits the window (4.5 yr)
    assert i["first_result_over_horizon"][0] < 1 < i["first_result_over_horizon"][1]   # 2026-12-20: fits only at the fast end (6.1 yr at the slow end; 6.4 before 2026-12-21)
    assert r33.wall_time_s == i["wall_campaign_s"]
    yr = m.SECONDS_PER_YEAR          # common.SECONDS_PER_YEAR since 2026-10-09 (was 3.156e7 here)
    near(i["wall_campaign_s"][1] / yr, i["campaign_two_spacings_yr_own"][1], 1e-12)


def test_2033_meas_layers_from_the_circuit_walk(a, r33):
    """2026-12-21: D_M of the 2033 step. The plaquette chain's in-place-AND erasures count at the share the 2028
    circuit's walk leaves on its longest path (counts.json), the U_phi flags one layer per measured uncompute, the
    hop and mass one per Toffoli layer. Was one per non-FFT Toffoli layer (6.41e4, 6.76e5)."""
    import json
    i = r33.intermediates
    assert a.erasure_on_path_packed_2028.lo == 60 / 71 and a.erasure_on_path_serial_2028.lo == 785 / 1152
    f = Path(__file__).resolve().parents[2] / "circuits" / "ch05_bt_link_step" / "counts.json"
    if f.is_file():
        # the first-order circuits, the walk these shares were read from (counts.json first_order). The stored
        # second-order one-step file gives the same packed share and 1569 / 2304 = 0.6810 one gate at a time
        x = json.loads(f.read_text())
        fo = x["first_order"]
        packed = max(fo[t]["erasures_on_path"]["asap"]["in_place_per_layer"] for t in ("first", "full"))
        serial = max(fo[t]["erasures_on_path"]["serial"]["in_place_per_and"] for t in ("first", "full"))
        near(a.erasure_on_path_packed_2028.lo, packed, 1e-12)
        near(a.erasure_on_path_serial_2028.lo, serial, 1e-12)
        assert "first_order.first.erasures_on_path.asap" in a.erasure_on_path_packed_2028.src
        assert "first_order.first.erasures_on_path.serial" in a.erasure_on_path_serial_2028.src
        e2 = x["circuit"]["first"]["erasures_on_path"]
        near(e2["asap"]["in_place_per_layer"], packed, 1e-12)
        assert (e2["serial"]["in_place_on_path"], e2["n_in_place"]) == (1569, 2304)
    lo, hi = i["meas_layers_per_step_2033"]
    near(lo, 86123.55, 1e-6)   # 2026-12-21 (arXiv:2612.19261): was 61385.55   # 2026-12-21 (measured squish): was 22101.55
    near(hi, 964484, 1e-6)   # R4-ch05-N01-F (24 hop rounds, 2026-12-22): was 749793.77   # 2026-12-21 (arXiv:2612.19261): was 569559.77   # 2026-12-21 (measured squish): was 283347.77
    # the hop alone keeps one layer per AND: 24 rounds (17 before card R4-ch05-N01-F) x 3232 at the high schedule (was 20068 under the draft)
    one = m.step_meas_layers_2033(dataclasses.replace(a, erasure_on_path_packed_2028=c.Assumed(1.0, "t", "t"),
                                          erasure_on_path_serial_2028=c.Assumed(1.0, "t", "t")))
    near(one[0], 88792.62, 1e-6)   # 2026-12-21 (arXiv:2612.19261): was 64054.62   # 2026-12-21 (measured squish): was 24770.62
    near(one[1], 1071247.0, 1e-9)   # R4-ch05-N01-F (24 hop rounds, 2026-12-22): was 856557.0   # 2026-12-21 (arXiv:2612.19261 hop, 17 rounds x 3232 ANDs): was 676357.0 - 34   # 2026-12-21 (measured squish): was 390111.0
    # the box's per-shot wall (first result): the shot is charged its reaction depth
    near(i["wall_per_shot_first_result_2033_h"][0], 1.8917, 1e-4)   # R4-ch05-N01-F (24 hop rounds, 2026-12-22): was 1.42271   # 2026-12-21 (arXiv:2612.19261): was 0.93680   # 2026-12-21 (measured squish): was 1.11789
    near(i["wall_per_shot_first_result_2033_h"][1], 7.06724, 1e-4)   # R4-ch05-N01-F (24 hop rounds, 2026-12-22): was 5.3103   # 2026-12-21 (arXiv:2612.19261): was 3.4860   # 2026-12-21 (measured squish): was 4.1935
    assert (round(i["wall_per_shot_first_result_2033_h"][0], 1), round(i["wall_per_shot_first_result_2033_h"][1], 1)) == (1.9, 7.1)   # R4-ch05-N01-F (24 hop rounds, 2026-12-22): was (1.4, 5.3);   # 2026-12-21 (measured squish): was (1.1, 4.2); 2026-12-21: was (0.9, 3.5)


def test_2033_r9_exports(r33):
    """R9: the five depth exports are the campaign at the chapter's tau = 0.049 fm/c, shot-averaged (low/high
    schedule); the two walls are bands over the decay band."""
    i = r33.intermediates
    e = c.depth_exports(i["t_per_shot"], i["t_depth_per_shot"], i["shots_campaign"][0], 1e-6, 1e-4)
    for k in c.DEPTH_EXPORTS[:5]:
        if k != "floor_wall_s":                   # 2026-12-21: the floor takes D_R (below)
            assert i[k] == e[k]
    assert i["floor_wall_s"][0] > e["floor_wall_s"][0] and i["floor_wall_s"][1] > e["floor_wall_s"][1]
    near(i["t_per_shot"][0], 1.9139e+9, 0.001)              # over both spacings, quench prep included (was 7.422e9)   # 2^3 (staggered ruling 2026-11-13): was 1.00876e10   # CIRC1118-1: was 2.86712e9   # 2026-12-20 (4 T/AND): was 2.55138e9   # 2026-12-21 (arXiv:2612.19261): was 1.8795e+09
    near(i["f_star"][0], 3.20584, 0.002)   # R4-ch05-N01-F (24 hop rounds, 2026-12-22): was 4.3064   # were 37.26, 548.5   # 2^3 (staggered ruling 2026-11-13): was 32.07   # CIRC1118-1: was 9.583   # 2026-12-20 (4 T/AND): was 9.16   # 2026-12-21 (arXiv:2612.19261): was 6.7481   # 2026-12-21 (measured squish): was 4.7158
    near(i["f_star"][1], 75.886, 0.002)   # 2^3 (staggered ruling 2026-11-13): was 401.5   # CIRC1118-1: was 119.7   # 2026-12-20 (4 T/AND): was 110.7   # 2026-12-21 (arXiv:2612.19261): was 81.534   # 2026-12-21 (measured squish): was 96.061
    near(i["wall_serial_s"][0], i["campaign_two_spacings_yr_own_baseline"][0] * m.SECONDS_PER_YEAR, 1e-9)
    near(i["factories_for_1yr"][0], 859.64, 0.002)             # was 2709   # 2^3 (staggered ruling 2026-11-13): was 3682   # CIRC1118-1: was 1288   # 2026-12-20 (4 T/AND): was 1146   # 2026-12-21 (arXiv:2612.19261): was 844.22
    near(i["floor_wall_s"][1] / 3.156e7, 348.008, 0.002)   # R4-ch05-N01-F (24 hop rounds, 2026-12-22): was 261.71   # 2026-12-21: the floor is shots x D_R x t_r, the overview's bound as in Ch. 10 (was 125.1, D_T)       # was 72.70   # 2^3 (staggered ruling 2026-11-13): was 114.8   # CIRC1118-1: was 134.4   # 2026-12-21 (arXiv:2612.19261): was 172.27   # 2026-12-21 (measured squish): was 205.74
    assert i["baseline_ok"] == (False, True)   # 2^3: F* 9.58 at the high schedule (was (True, True))
    assert i["wall_first_result_s"][0] < i["wall_first_result_s"][1]


def test_2033_depth_schedule_reproduces_factory_json(a):
    """step_depth_2033 at the Sigma(72x3) / H_KS reference t_rot (28.54) gives factory.json's 4.68e4 / 6.05e5 per step;
    s648: at H_I the layers scale with the multiplicities; with the Sigma(216x3) hop row (card RF3-ch5-s216) the
    step is 1.334e5 / 1.672e6 at 28.94 (7.20e4 / 1.06e6 at 28.65 with the Sigma(72x3) placeholder hop)."""
    b = dataclasses.replace(a, group_2033=c.Stated("S72x3", "t"), hamiltonian_2033=c.Stated("KS", "t"))
    lo, hi = m.step_depth_2033(b, 1.15 * math.log2(1 / math.sqrt(1e-2 / 132624000)) + 9.2)
    near(lo, 43692, 0.002)   # MD1223-55 (2026-12-23): was 44923   # CIRC1118-1: was 4.68e4   # 2026-12-21 (arXiv:2612.19261): was 4.64e4   # 2026-12-21 (measured squish): was 3.75e+4   # 2026-12-21 (340-T Sigma(72x3) hop squish): was 45903
    near(hi, 1.36395e+06, 0.002)   # MD1223-55 (2026-12-23): was 1.37746e+06   # R4-ch05-N01-F (24 hop rounds, 2026-12-22): was 991487   # CIRC1118-1: was 6.05e5   # 2026-12-21 (arXiv:2612.19261): was 5.945e5   # 2026-12-21 (measured squish): was 9.373e+5   # 2026-12-21 (340-T Sigma(72x3) hop squish): was 998627
    lo, hi = m.step_depth_2033(a, 1.15 * math.log2(1 / EPS_33) + 9.2)
    near(lo, 137681, 0.002)   # 2^3 (staggered ruling 2026-11-13): was 1.3339e5   # CIRC1118-1: was 1.3123e5   # 2026-12-21 (arXiv:2612.19261): was 1.2637e5   # 2026-12-21 (arXiv:2612.19261): was 1.0933e+5   # 2026-12-21 (measured squish): was 1.0896e+5
    near(hi, 3.28624e+06, 0.002)   # R4-ch05-N01-F (24 hop rounds, 2026-12-22): was 2.4451e+6   # 2^3 (staggered ruling 2026-11-13): was 1.6722e6   # CIRC1118-1: was 1.6418e6   # 2026-12-21 (arXiv:2612.19261): was 1.5297e6   # 2026-12-21 (arXiv:2612.19261): was 2.2503e+6   # 2026-12-21 (measured squish): was 2.2358e+6


def test_2033_campaign_split_is_stated(a):
    """ch05-mub-split (R11, option A): 1 of 4 grid values at zero baryon number, Stated. The grid was mu_B in
    {0,200,400,600} MeV until card SR-ch5-1 (2026-11-10) and is the canonical sectors N_B = 0-3 since. Since the
    quench ruling (2026-10-05) one thermal route serves every point, so the split moves no cost."""
    assert a.mu_b_zero_fraction.prov is c.Provenance.STATED
    assert r"$4$ points at $N_B=0$ and $12$ at $N_B=1$--$3$" in TEX.read_text()   # SR-ch5-1 (2026-11-10): canonical N_B sectors
    assert a.mu_b_zero_fraction.lo == 1.0 / a.grid_muB.lo == 0.25
    r0 = m.model(a, "2033")
    for f in (0.0, 1.0):
        b = dataclasses.replace(a, mu_b_zero_fraction=c.Uncited(f))
        r = m.model(b, "2033")
        assert r.hard_ops == r0.hard_ops and r.wall_time_s == pytest.approx(r0.wall_time_s)




# --- codesign: the box's own BE-trim line, not a separate box -----------------

def test_codesign_is_the_be_trim(rcd, r33):
    i = rcd.intermediates
    assert rcd.lq == r33.lq
    near(rcd.hard_ops[0], 4.0920e+8, 0.001)   # 2026-12-20 (4 T/AND): was 5.4526e8;                   # R-TOL at the BE's own N_rot/10 (route (a) "~2.1e9"; 1.5411e9 with the placeholder hop)   # 2^3 (staggered ruling 2026-11-13): was 2.0933e9   # CIRC1118-1: was 6.1375e8   # 2026-12-21 (arXiv:2612.19261): was 3.9952e8
    near(i["eps_rot_be"], EPS_BE, 1e-12)
    near(i["t_per_rotation_papers_be"], 16.56, 0.001)   # 2^3 (staggered ruling 2026-11-13): was 17.83   # 2026-12-21 (arXiv:2612.19261): was 16.82
    assert rcd.hard_ops[0] == rcd.hard_ops[1]
    near(rcd.breakdown_total(), rcd.hard_ops[0], 1e-9)        # the BE walk alone (no thermal preparation in route (a))
    assert {p.name for p in rcd.breakdown} == {"be_walk_S216x3"}
    near(i["eps_l_required_codesign"], 2.444e-10, 0.01)   # 2026-12-20 (4 T/AND): was 1.834e-10   # 2^3 (staggered ruling 2026-11-13): was 4.777e-11   # CIRC1118-1: was 1.629e-10   # 2026-12-21 (arXiv:2612.19261): was 2.503e-10
    assert rcd.epsilon_l == (i["eps_l_required_codesign"], i["eps_l_required_codesign"])
    assert any("No codesign box" in n for n in rcd.notes)
    assert "NOT A BOX" in m.PUBLISHED["codesign"].src


# --- provenance and conflict surfacing ---------------------------------------

def test_register_and_costs_follow_the_group(a):
    """Changing the group changes the register and the per-link-step cost together, from groups.py."""
    b = dataclasses.replace(a, group_2033=c.Stated("S36x3", "test"), hamiltonian_2033=c.Stated("KS", "test"))
    r = m.model(b, "2033")
    assert r.intermediates["qubits_per_link_2033"] == GROUPS["S36x3"].link_qubits == 8
    assert r.intermediates["gauge_qubits_2033"] == 24 * 8 # 2^3 (staggered ruling 2026-11-13): was 3^3
    near(r.intermediates["magnetic_t_per_link_step_2033_textbook"],
         magnetic_per_link("S36x3", "KS", 3, r.intermediates["eps_rot_2033"]), 1e-12)   # its own R-TOL eps (7-T record)
    assert r.intermediates["fft_compiled_2033"] is True     # Sigma(36x3) has a COMPILED FFT
    near(r.intermediates["magnetic_t_per_link_step_2033_textbook"], 3.13e3, 0.02)   # the number the old '5e3' was   # CIRC1118-1: was 4.9e3
    # a group with no primitive table is refused, not silently priced (Z3 has a complete table since Ch. 6
    # round E added its U_FFT, 2026-09-29; Z2 has none)
    with pytest.raises(ValueError):
        dataclasses.replace(a, group_2033=c.Stated("Z2", "test"))
    with pytest.raises(ValueError):
        dataclasses.replace(a, group_2028=c.Stated("Z2", "test"))


def test_r3_fault_budget_is_a_cited_input(a):
    assert a.faults_per_shot.lo == 0.1 and a.faults_per_shot.prov is c.Provenance.CITED
    assert "R3" in a.faults_per_shot.src
    assert a.ceiling_2033_t.lo == 1e9 and a.rfi_eps_l.lo == 1e-8
    b = dataclasses.replace(a, faults_per_shot=c.Cited(1.0, "test"))
    r = m.model(b, "2033")
    near(r.epsilon_l[1], 1 / 1.70014e9, 0.001)   # 2026-12-21: was 1 / 1.66886e9   # 2026-12-20 (4 T/AND): was 1 / 2.26640e9   # CIRC1118-1: was 1 / 2.54721e9; 2^3; was 1 / 9.06056e9
   
    near(r.intermediates["eps_l_required_reference"], 2.392e-10, 0.01)   # 2026-12-20 (4 T/AND): was 1.794e-10   # 2^3 (staggered ruling 2026-11-13): was 4.684e-11   # CIRC1118-1: was 1.597e-10   # 2026-12-21 (arXiv:2612.19261): was 2.428e-10


def test_s648_assumptions_are_noted(a, r33, rcd):
    """s648: the group, Hamiltonian, hop source and freezing assumption are named in the notes and Assumptions.
    Card RF3-ch5-s216 (2026-11-12): the hop note names the draft's Sigma(216x3) row; no note calls the hop a
    PLACEHOLDER any more (the retired Sigma(72x3) stand-in is mentioned as history only)."""
    for r in (r33, rcd):
        assert any("s648" in n and "Sigma(216x3)" in n for n in r.notes)
    assert any("arXiv:2612.19261" in n and "FERMION_PRIMITIVES['S216x3']" in n and "3,232 AND" in n for n in r33.notes)
    assert not any("PLACEHOLDER" in n for n in r33.notes + rcd.notes)
    assert a.nonfreezing_HI_assumed.prov is c.Provenance.ASSUMED and "arxiv_1906_11213" in a.nonfreezing_HI_assumed.src
    assert (a.beta_f_S72x3.lo, a.beta_f_S216x3.lo) == (3.18, 3.80)
    near(6 / a.beta_f_S72x3.lo, 1.89, 0.002)
    near(6 / a.beta_f_S216x3.lo, 1.58, 0.002)
    tex = TEX.read_text()
    # RV1118-9d (2026-11-19): the beta_f values are cut from the prose, the g^2_f stay
    # re-pinned 2026-12-24 (markup card): was '$\Sigma(72\times 3)$ at $g^2_f=1.89$~\cite{arxiv_2511_17437} and $\Sigma(216\times 3)$ at $1.58$~\cite{...}';
    # the Sigma(72x3) value is cut from the chapter and stays pinned on the model above (6 / beta_f = 1.89)
    assert r"$\Sigma(216\times 3)$ at $g^2_f=1.58$~\cite{arxiv_2611_08161}" in tex
    assert r"one extra single-plaquette term" in tex and r"$H_I$ is a different modification" in tex   # re-pinned 2026-12-24 (markup card): was '..., an $\mathcal O(a^2)$ improvement.'
    assert r"\cite{arxiv_1906_11213,arxiv_2203_02330}" in tex and r"\cite{arxiv_2611_08161}" in tex


def test_instance_rows(a, r28, r33, rcd):
    rows28 = m.INSTANCE_ROWS(a, "2028", r28)
    assert len(rows28) == 2
    assert rows28[0][2][0] == pytest.approx(2.0294e4, rel=1e-3) and not rows28[0][3].get("conditional")   # R4-ch05-N06 (second-order step): was 1.3258e4   # 2026-12-20 (4 T/AND): was 1.7994e4   # CIRC1118-2: the circuit; tables 7.995e4 (CIRC1118-1; 9.473e4 before)
    assert rows28[1][2] == (r28.hard_ops[1], r28.hard_ops[1]) and "(0.90x the 1e5-T reference count)" in rows28[1][0]   # R4-ch05-N06: was 0.83x
    assert not rows28[1][3].get("conditional")   # 2026-12-20 (4 T/AND): the full benchmark fits (was >=1.1x per-step cut)
    assert all(x[1] == (185, 186) for x in rows28)
    rows33 = m.INSTANCE_ROWS(a, "2033", r33)
    i33 = r33.intermediates
    assert len(rows33) == 1 and i33["t_deepest"] == r33.hard_ops
    # R12-ch01-01 (2026-12-29): the row runs to the campaign's longest circuit, the second spacing's late shot
    assert rows33[0][2] == (i33["t_deepest"][0], i33["t_deepest_campaign"][1])
    assert not rows33[0][3].get("conditional") and "ETH" in rows33[0][3]["condition"]
    assert rows33[0][3]["route"].startswith("quench")
    # 2026-12-28: the band reads the second spacing's late shot from the model (the literal said 1.3e10), and the
    # condition follows the chapter's Euclidean T_c^lat (it said 'measured in situ')
    assert "late shot is 8.4e9 (t_deepest_campaign)" in rows33[0][3]["band"]
    assert m._sci(r33.intermediates["t_deepest_campaign"][1], 2) == "8.4e9"
    assert "Euclidean" in rows33[0][3]["condition"] and "in situ" not in rows33[0][3]["condition"]
    assert m.INSTANCE_ROWS(a, "codesign", rcd) == []


def test_bad_inputs_rejected(a):
    with pytest.raises(ValueError):
        dataclasses.replace(a, mu_b_zero_fraction=c.Uncited(1.5))
    with pytest.raises(ValueError):
        dataclasses.replace(a, anc_2033=c.Stated(100, "x"))
    with pytest.raises(ValueError):
        dataclasses.replace(a, quench_c=c.Assumed((2.0, 1.0), "x"))
    with pytest.raises(ValueError):
        dataclasses.replace(a, quench_ramp_a_s=c.Assumed(-1.0, "x"))
    with pytest.raises(ValueError):
        dataclasses.replace(a, hamiltonian=c.Stated("XX", "x"))
    with pytest.raises(ValueError):
        dataclasses.replace(a, faults_per_shot=c.Cited(0.0, "x"))
    with pytest.raises(ValueError):
        m.model(a, "2040")


# --- the .tex still says what the model encodes -----------------------------

@pytest.mark.skipif(not TEX.exists(), reason="chapter .tex not beside the scripts tree")
@pytest.mark.parametrize("phrase", [
    # r16 sweep: box derivation rows moved to the prose; pins follow them there
    r"Logical qubits & $186$ \\",
    r"Cross-checks & Turro--Ciavarella--Yao~\cite{arxiv_2402_04221,arxiv_2502_17551}, and the explicit 176-qubit circuit~\cite{FNAL_Resource_Estimation_repo} \\",   # CIRC1118-2
    # prose pin retired 2026-12-24 (markup card, sentence cut from the chapter): the 2028 box row "T per link-step & $4.3\times 10^{2}$ (magnetic $2.2\times 10^{2}$, electric $2.1\times 10^{2}$; $19.6$ T per rotation at the six-step tolerance) \\" (the values stay pinned on the model tests above)   # R4-ch05-N06 (2026-12-21): was 19.5   # CIRC1118-2: the explicit circuit; tables 2.6e3 (6.6e2, 2.0e3; 21.1)
    r"Per-shot T & first result: $2.0\times 10^{4}$ (one $0.045$ fm/$c$ step, two magnetic layers)",   # R5-ch05-K01 (2026-12-23): was "(one step of $0.045$ fm/$c$)"   # R4-ch05-N06 (2026-12-21): was 1.3e4   # CIRC1118-2: was 8.0e4;   # style pass 2026-10-08: box row reworded, numbers unchanged
    r"full benchmark: $9.0\times 10^{4}$ ($6$ steps of $a_t/4$, seven magnetic layers)",   # R5-ch05-K01 (2026-12-23): was "($6$ Trotter steps of $a_t/4$ to $t_{\max} = 0.15$ fm/$c$)"   # CIRC1118-2: was 5.1e5;   # style pass 2026-10-08: box row reworded, numbers unchanged
    r"First result & $2\times 10^{3}$ shots ($8.5\times 10^{4}$ for $30\%$) \\", r"Campaign & full benchmark: $7\times 10^{3}$ shots ($7$ measurements) \\",   # MD1223-90-ch05-1 (2026-12-24): was one row "Shots & first result ...; full benchmark ..."   # MD1117-19 2026-11-17: was '($7$ measurement times)';   # re-pinned 2026-11-12 (batch 6): the 30% count added (shots_first_result_2028_at_30pct = 8.458e4);   # style pass 2026-10-08: box row reworded, numbers unchanged
    r"first result $0.5$ min ($21$ min for $30\%$); full benchmark $8.0$ min per $k$; longest shot $\sim 0.1$ s \\",   # R4-ch05-N06 (2026-12-21): was 0.3 min, 7.0 min   # CIRC1118-2: was 1.4 min, 30 min, 0.5 s;   # MD1117-20b 2026-11-17: was 'per $k$ on one machine;';   # style pass 2026-10-08: box row reworded, numbers unchanged
    r"Logical qubits & $619$, within the 2033 target \\",   # 2026-12-21 (arXiv:2612.19261 hop workspace 283): was ~490 (436-536)   # staggered ruling 2026-11-13 (2^3): was the 3^3 numbers   # Q5-9 (markup board 2026-11-09): box trimmed to the other chapters' rows, numbers unchanged
    r"Per-shot T & $1.7\times 10^{9}$--$6.3\times 10^{9}$, mostly the quench (Fig.~\ref{fig:budget_split}); second spacing $8.4\times 10^{9}$ \\",   # 2026-12-21: was 6.2e9, 8.3e9   # ruling 2026-12-20 (4 T per AND): was 2.3e9-8.4e9, 1.1e10   # staggered ruling 2026-11-13 (2^3): was the 3^3 numbers   # re-pinned 2026-11-12 (card RF3-ch5-s216: Sigma(216x3) hop row; was 6.7e9-2.4e10, 3.2e10);   # Q5-9 (markup board 2026-11-09): box trimmed to the other chapters' rows, numbers unchanged
    # prose pin retired 2026-12-23 (markup card, sentence cut from the chapter): 'The hydrodynamic decay time (bar) has no basis at this $k$' (caption of Fig. ch05_measurement)
    # retired 2026-11-13: sentence cut in the accepted cut pass (CUT3) -- "with $3.4$--$3.6\times 10^{4}$ shots per point"
    r"$4$ points at $N_B=0$ and $12$ at $N_B=1$--$3$, at two spacings, each estimated at $T=1.5\,T_c^{\rm lat}$.",   # re-pinned 2026-11-09 (referee cards)
    r"Required $\epsilon_l$ & $\lesssim 1.6\times 10^{-11}$ ($1.2\times 10^{-11}$ at the second spacing) \\",   # ruling 2026-12-20: was 1.2e-11, 9.0e-12   # staggered ruling 2026-11-13 (2^3): was the 3^3 numbers   # re-pinned 2026-11-12 (card RF3-ch5-s216; was 4.2e-12, 3.2e-12);   # Q5-9 (markup board 2026-11-09): box trimmed to the other chapters' rows, numbers unchanged
    r"First result & $2.0$--$1.5\times 10^{4}$ shots \\", r"Campaign & $1.4$--$1.1\times 10^{6}$ shots \\",   # MD1223-90-ch05-2 (2026-12-24): was one row "Shots & first result ...; campaign ..."   # R5-ch05-K02 (2026-12-23): ends in (fast, slow) order, was 1.5--2.0 and 1.1--1.4   # staggered ruling 2026-11-13 (2^3): was the 3^3 numbers   # Q5-9 (markup board 2026-11-09): box trimmed to the other chapters' rows, numbers unchanged
    # verifier r25 items 1, 3, 8, 9, 10
    r"the eventual first-principles (continuum, larger-volume) $\eta/s$ and $\zeta/s$ at $20\%$",
    r"so it adds up to $1\times$ the $\eta/s$ campaign's shots, and the subtraction for $\zeta$ is not counted.",
    r"\textbf{Wall time} & shot $1.9$--$7.1$ h, first result $4.2$--$12.3$ yr;",   # 2026-12-21 (arXiv:2612.19261): was 0.9-3.5 h, 2.1-6.1 yr   # 2026-12-21 (D_M from the circuit walk; the shot is its wall, D_R x 10 us, was its T time): was 0.5-1.7 h, 2.2-6.4 yr   # ruling 2026-12-20 (4 T per AND, measurement layers): was 0.6-2.3 h, 1.5-4.4 yr   # MD1117-20b 2026-11-17: was '... yr on one machine;';   # staggered ruling 2026-11-13 (2^3): was the 3^3 numbers   # re-pinned 2026-11-12 (card RF3-ch5-s216; was 1.9-6.6 h, 3.3-11 yr);   # re-pinned 2026-11-12 (batch 6): per-shot wall added to the row;   # style pass 2026-10-08: box row reworded, numbers unchanged
    r"campaign $350$--$1080$ yr \\",   # 2026-12-21 (arXiv:2612.19261): was 170-530 yr   # 2026-12-21: was 180-560 yr   # ruling 2026-12-20: was 130-390 yr   # MD1117-19 2026-11-17: was 'campaign $130$--$420$ yr, $27$--$83\times$ the five-year window'; the box check of 27-83x is retired, the prose pin below keeps it;   # staggered ruling 2026-11-13 (2^3): was the 3^3 numbers   # re-pinned 2026-11-12 (card RF3-ch5-s216; was 270-1000 yr, 54-200x);   # Q5-9 (markup board 2026-11-09): box trimmed to the other chapters' rows, numbers unchanged
    # R-TOL (H. Lamm 2026-09-29): the rule and each circuit's tolerance and T per rotation
    # card RF3-ch5-s216 (2026-11-12): the hop sentence, its share, the reference circuit, the BE line and the gap bullet
    r"The $\Sigma(216\times 3)$ hopping term uses the gate counts of Ref.~\cite{arxiv_2612_19261}, with a color basis change on the link",   # R5-ch05-V02, R5-ch05-T07 (2026-12-23): was "of~\cite{arxiv_2612_19261}."   # 2026-12-21: was unpublished gate counts~\cite{FermionPrimitives_unpub}
    r"and a register map for each field.",   # R5-ch05-T07 (2026-12-23): was "the register map is computed for each field,"   # 2026-12-21: the share sentence is in the gap bullet only (was "At 2033 the hopping term is $51\%$ of the step.")   # ruling 2026-12-20: was 48%
    r"each $1.0\times 10^{7}$ T ($4.4\times 10^{5}$ per link-step), or $4.2\times 10^{9}$ T in total.",   # 2026-12-21: was 4.3e5, 4.1e9   # ruling 2026-12-20: was 1.4e7, 5.8e5, 5.6e9   # staggered ruling 2026-11-13 (2^3); VP2-ch5 2026-11-15 wording
    # retired R5-ch05-T04 (2026-12-23), sentence cut, the multiple stays in the next pin: "so the longest shot is $1.7$--$6.3$ times the 2033 target of $10^{9}$ T"   # 2026-12-21: was 1.7-6.2   # ruling 2026-12-20: was 2.3-8.4   # staggered ruling 2026-11-13 (2^3): was the 3^3 numbers
    r"puts every 2033 shot $1.7$--$6.3$ times above the 2033 target.",   # 2026-12-21: was 1.7-6.2   # staggered ruling 2026-11-13 (2^3): was the 3^3 numbers
    r"the campaign is $70$--$215$ times the five-year window",   # 2026-12-21 (arXiv:2612.19261): was 34-106   # 2026-12-21: was 36-112   # ruling 2026-12-20: was 25-78
    r"the first result fits the five-year window only at the fast end of the band.",   # ruling 2026-12-20: 2.2-6.4 yr   # staggered ruling 2026-11-13 (2^3): was the 3^3 numbers
    r"the 4 fm/$c$ reference circuit would be $\sim 4.1\times 10^{8}$ T.",   # 2026-12-21: was 4.0e8   # ruling 2026-12-20: was 5.5e8   # staggered ruling 2026-11-13 (2^3): was the 3^3 numbers
    r"The $\Sigma(216\times 3)$ hop is $52\%$ of the 2033 step.  Sharing its register map among the three fields gives $3.4\times 10^{9}$ T at 4 fm/$c$.  The inverse color basis change ($2.6\times 10^{4}$ T per link-step) may be unnecessary.",   # 2026-12-21 (arXiv:2612.19261): was 51%, recomputing ... 6.3e9, 4.7e4;   # staggered ruling 2026-11-13 (2^3): was the 3^3 numbers
    r"(the second spacing's late circuit) is $5.8\times 10^{9}$ T.",   # 2026-12-21: was 5.7e9   # ruling 2026-12-20: was 7.3e9
    r"Its Fourier transform stays at 7 T per Toffoli.",   # re-pinned 2026-12-24 (markup card): was "..., since the source does not split its T-count into Toffolis."   # ruling 2026-12-20 (R1 hold)   # staggered ruling 2026-11-13 (2^3): was the 3^3 numbers
    r"on $\Sigma(216\times 3)$ (11 qubits/link)",   # Q5-9 (markup board 2026-11-09): box trimmed to the other chapters' rows, numbers unchanged

    # E27 (2026-10-02): one machine, serial; the excess over the horizon is an algorithmic reduction, never a machine count
    # referee verifier 2026-10-04 (T3, G8)
    # prose pin retired 2026-12-24 (markup card, sentence cut from the chapter): "so $\Sigma(72\times 3)$ under $H_{\rm KS}$ would give a coarse, confined lattice."
    # prose pin retired 2026-12-24 (markup card, sentence cut from the chapter): "The Hamiltonian limit moves freezing to stronger coupling, and freezing persists in that limit~\cite{arxiv_2609_07886}, so"   # AUD1121-5b 2026-11-21: the paper shows persistence only; the direction is uncited by ruling (E)
    # quench thermal route (author ruling 2026-10-05)
    r"\cite{arxiv_cond-mat_9403051,arxiv_0708_1324,arxiv_1509_06411,arxiv_0902_0927}",
    r"\cite{arxiv_2303_14264,arxiv_2308_16202,arxiv_2610_36608,Vaia_2026_D3_ETH}",
    r"$Z_2$ gauge theory up to $5\times 3$, $2T$ up to $2\times 2$ and a $Z_2$-plus-staggered-fermion chain of $16$ sites",
    r"reproduce canonical local observables to $1$--$4\%$ ($6\%$ on $3\times 3$) and the $k_{\min}$ decay rate",
])
def test_tex_still_states_the_inputs(phrase):
    text = TEX.read_text()
    assert phrase in text, f"chapter no longer says: {phrase}"


@pytest.mark.skipif(not TEX.exists(), reason="chapter .tex not beside the scripts tree")
@pytest.mark.parametrize("phrase", [
    r"T/plaq.",                                   # the retired per-plaquette figures
    r"$\lceil\log_2 216\rceil=8$ qubits/link, and",
    r"$= 648$ gauge",
    r"$20$ min per",
    r"$\sim 8\times 10^{13}$",
    r"Gibbs prep-dominated",
    r"both arms therefore require either",                       # D2: false for the mu_B>0 arm
    r"need the $10\times$ BE trim or $\gtrsim 3$ machines",    # D1: BE alone leaves 5.4 yr
    r"$1.2\times 10^{9}$ T/shot sits at the RFI",              # R-HOP: the mu_B=0 rail is 1.4x over
    r"The $\epsilon=10^{-4}$ per rotation is the report's working tolerance",   # R-TOL: no fixed tolerance
    r"$\epsilon=10^{-4}$",                                     # R-TOL: no fixed 1e-4 anywhere in the chapter
    r"contingent on the $3$--$10\times$ per-step cut",          # ruling (b): needs >= 4.4x
    r"Any one of these by 2028 brings",                        # ruling (b)
    r"by the rule of Ch.~\ref{ch:collider}: two link-controlled color moves",   # r17: R-HOP retired here
    r"split roughly evenly",                                   # r17: evolution dominates both rails
    r"only halves the on-device-thermal rail",                 # r17: BE cuts it 4.9x
    r"with no offset",                                          # E20: no slope-only gauge pricing
    r"in their convention (7 T per Toffoli",                    # E20
    r"Fermion-term rotations are priced at the full fit",      # E20: one sentence covers every rotation
    r"$4.4\times$",                                           # E20: 2028 needs >= 5.9x
    r"$14{,}314$ Toffolis",                                     # E21 (1): squish held per link, 3,672
    r"The draft counts the frame change once per site.",       # E21: replaced by drawn-but-not-counted
    r"the second uncompute of the $\Sigma(72\times 3)$ register map that the draft omits",   # E21
    r"$7.8\times 10^{4}$ T",                                  # E21: the undo is 3.2e4
    r"cuts it from $1.8\times 10^{5}$ to $1.1\times 10^{5}$",   # E21: share='link' is now the price
    r"just inside",                                            # E21: 3.5 yr, comfortably inside
    r"$8.7\times 10^{9}$",                                    # E21: mu_B>0 shot 6.3e9
    r"machines",                                               # E27: no machine count anywhere (one machine, serial)
    r"serialized",                                             # E27: "serial on one machine"
    r"to fit the 5-year horizon; the BE trim alone leaves",    # E27: the old requirements row
    # r25 (R1, R4, R5, R10, 2026-10-02): each shot at its own depth; two tiers; Gibbs cut required; 2028 workspace
    r"Logical qubits & $162$",
    r"$99$ min",
    r"$\sim 18$ yr",
    r"$\sim 37$ yr",
    r"$7.3\times$",
    r"carry $78\%$",
    r"$\mu_B{=}0$ rail: $5.3\times 10^{9}$ T",
    r"$t_{\max} = 4$ fm/$c$ \\",
    r"ample for the decay-rate fit",
    r"$10^3$ shots per grid point",
    r"estimator-variance factor of $\sim 40$",
    r"$\lesssim 1.9\times 10^{-11}$",
    r"$\eta/s$ to 20\%]",
    r"$10^4$ ($10^3$/timeslice $\times\, 10$ timeslices)",
    r"evolution still dominates",
    # verifier r25
    r"bounded against the $k\to 0$ Kubo channel",
    r"rides the $\eta/s$ campaign",
    r"a superconducting-modality assumption",
    r"Shear and bulk viscosities $\eta$, $\zeta$ \\",
    r"$10^3$/timeslice",
    r"per point $\times$ $16$ points",
    r"the 2028 shot's",
    # referee report 2026-10-04 (T1-T3, G7, G8, editorial)
    r"rail",                                                    # terminology: route
    r"ceiling",                                                 # G3: reference budget
    r"a floor",                                                 # lower bound
    r"The draft draws",                                         # drafting history
    r"We retire",                                               # drafting history
    r"$5\%$ assumed by analogy",                                # T3: no subgroup estimate
    r"$20$--$40\%$ at $L=0.6$ fm",                              # T3: finite volume uncontrolled
    r"$30$--$50\%$ at $a_s=0.2$ fm",                            # T3: discretization not quantified
    r"(the $12^3$ extension) \\",                               # T1: 12^3 still has k_min ~ 3.2 T
    r"This finite-$k$ law is what is measured here",            # T1
    r"licenses $3$--$10\times$ larger $a_t$ for free",          # G7: sqrt of the slack at 2nd order
    r"to hold Trotter error below",                             # G7: chosen step
    r"stochastic / E$\rho$OQ",                                  # G8: the estimator is stated
    r"would mean $100\times$",                                   # G8 verifier: source estimate n_eff^-V, not 0.1
    r"assumed improvements, estimated at",                      # G7 verifier: assumed, not derived
    r"(method validation at fixed volume;",                     # T3: the two spacings differ in volume
    # 2026-10-05: T1 fast end, T3 second spacing, G6 phase bracket, G8 computed penalty
    r"the fast end is optimistic",                              # T1: fast end now 1/k
    r"fast end hydrodynamic",                                   # T1
    r"the second priced at the first's per-shot cost",          # T3: own step
    r"$\geq 0.17$",                                             # G6: hop-free value is not a bound (as Ch. 10)
    r"average phase of $1$ at zero coupling",                   # G6: Gauss's law keeps a singlet projection
    r"conditional on signal-to-noise mitigation",               # G8: penalty computed, not a mitigation away
    # quench ruling (2026-10-05): E-rho-OQ as a route and the Gibbs sampler as a priced route are gone
    r"eq:erhooq",
    r"\langle\delta_{ij}\rangle_\rho",
    r"Gibbs prep",
    r"Gibbs-prep",
    r"heat-reset",
    r"$10\times$ Gibbs",
    r"$\mu_B{>}0$ route",
    r"$\mu_B{=}0$ route",
    r"Thermal-pure-quantum",
    r"causal",
    r"moves freezing to stronger coupling~\cite{Gustafson_S648_inprep}",   # ruling (E): clause uncited
    r"n_{\rm eff}^{-V}",                                        # G8: replaced by the computed value
    # s648 (2026-10-05): Sigma(216x3) / H_I at a_s = 0.2 fm; the rulings2 g^2 = 3.5 / 0.69 fm instance retired
    r"$0.69$ fm",
    r"$g^2=3.5$",
    r"hot starts",
    r"conditional on a fast $\Sigma(72\times 3)$ transform",
    r"compiled dense transform",
    r"($|G|=216$, 9 qubits/link)",
    r"$1072$--$1172$",
    r"we charge them their circuit depth",
    # card RF3-ch5-s216 (2026-11-12): the Sigma(72x3) placeholder hop and its numbers are gone from the chapter
    r"No hopping-term circuit exists",
    r"placeholder",
    r"likely low",
    r"$23\%$",
    r"$6.7\times 10^{9}$--$2.4\times 10^{10}$",
    r"$3.3$--$11$ yr",
    r"$270$--$1000$ yr",
    r"$54$--$200",
    r"$7$--$24$ times",
    r"$4.8\times 10^{5}$ per link-step",
])
def test_tex_no_longer_states_the_retired_inputs(phrase):
    assert phrase not in TEX.read_text(), f"chapter still says: {phrase}"


@pytest.mark.skipif(not TEX.exists(), reason="chapter .tex not beside the scripts tree")
def test_tex_assumes_one_machine():
    """E27 (H. Lamm 2026-10-02): the report never assumes more than one quantum machine. The only 'parallel' left in
    the chapter is the magic-state factories inside the one machine; every 'machine' is singular."""
    import re
    tex = TEX.read_text()
    for pat in (r"\bmachines\b", r"machine-years", r"shot-parallel", r"embarrassingly", r"fold parallelism",
                r"across machines", r"per machine", r"\d\s*\$?\s*machines"):
        assert not re.search(pat, tex), f"multi-machine wording: {pat}"
    assert not re.search(r"parallel(?! magic-state factories)", tex) and tex.count("parallel") <= 1   # CUT-pinned 2026-11-11: the schedule sentence with the factories went
    assert tex.count("on one machine") >= 1   # Q5-9: the box campaign row no longer repeats it
    # MD1117-20b 2026-11-17: the box wall rows dropped 'on one machine' (was >= 3 here); Ch. 1 states it once for all chapters
    assert "Every wall time is serial on one machine" in (TEX.parents[1] / "main-overview.tex").read_text()


def test_shots_from_fisher_not_the_old_gloss(a):
    """r25: shots come from the Fisher information of the two-point fit at Cbar = 0.16 (Stated; 1/Cbar^2 = 39, the
    old '~40' factor). The r23 gloss '1e3 = eps^-2 x ~40' is retired from the chapter; shots_per_gridpt is a record."""
    assert a.cbar.prov is c.Provenance.STATED and a.cbar.lo == 0.16
    near(1 / a.cbar.lo ** 2, 39.06, 0.001)
    assert a.shots_per_gridpt.lo == 1e3                      # record (r23 reference campaign)
    assert a.target_first.lo == 0.3 and a.target_campaign.lo == 0.2
    tex = TEX.read_text()
    assert r"\epsilon^{-2}=25$ at $\epsilon=20\%$" not in tex
    assert r"$\bar C\approx 0.16$" in tex


def test_r25_verifier_2028_first_result_at_30pct():
    """Verifier r25 item 1: the 2028 first result at R1's 30% on a relative fall-off delta = 0.1 (prose only)."""
    i = m.model(m.Assumptions(), "2028").intermediates
    assert i["shots_first_result_2028_at_30pct"] == pytest.approx(2 * (1 - 0.16**2) / (0.16**2 * 0.3**2 * 0.1**2))
    assert i["shots_first_result_2028_at_30pct"] == pytest.approx(8.458e4, rel=1e-3)      # "~8.5e4"
    assert i["wall_first_result_2028_at_30pct_h"] == pytest.approx(0.34842, rel=1e-3)   # R4-ch05-N06 (second-order step): was 0.23055   # 2026-12-20 (measurement layers): was 0.2190;        # CIRC1118-2: the circuit; tables 0.9648 (CIRC1118-1; 1.115 before)
    assert round(i["wall_first_result_2028_at_30pct_even_falloff_h"]) == 9      # R14-ch05-01 (2026-12-29): "about nine hours"
    assert i["wall_first_result_2028_at_30pct_all_one_step_h"] == pytest.approx(0.69448, rel=1e-3)   # R4-ch05-N06: was 0.45869   # was 0.4356   # CIRC1118-2: tables 1.927
    assert i["shots_first_result_2028"] == 2e3                                             # box unchanged


def test_r25_verifier_r9_naming_and_exports_note():
    a = m.Assumptions()
    assert not hasattr(a, "logical_cycle_us") and not hasattr(a, "logical_cycle_s")    # R9: legacy names dropped
    r = m.model(a, "2033")
    rows = m.INSTANCE_ROWS(a, "2033", r)
    assert "tau = 1/k = 0.0637" in rows[0][3]["exports_note"]   # 2^3; was 0.0955


def test_referee_t1_t3_g8_numbers(r33):
    i = r33.intermediates
    (f0, f1), (s0, s1) = i["corr_rel_err_first_at_fit_times"]
    near(f0, 0.19, 0.03)                                                 # "19% at the early time"
    near(s0, 0.19, 0.03)
    assert 0.360 <= s1 <= 0.365 and 0.325 <= f1 <= 0.330                 # 33-36% at the late one (2^3; fast corner was 36%)
    near(i["tau_free_streaming_fm"], 0.0637, 0.001)                       # "1/k ~ 0.06 fm/c" (2^3; was 0.0955)
    near(i["second_spacing_kmin_over_T_on_3cubed"][0], 18.4, 0.005)       # "k_min ~ 14-18 T" on 2^3 (key name kept; was 12.2 on 3^3)
    near(i["second_spacing_kmin_over_T_on_3cubed"][1], 13.78, 0.005)   # was 9.18
    lo, hi = i["second_spacing_mpiL_on_3cubed"]
    assert 0.45 <= lo <= 0.46 and 0.60 <= hi <= 0.61                    # "m_pi L ~ 0.5--0.6" (2^3; was 0.7--0.9)
    assert i["fixed_volume_4cubed_lq"] == (2971, 2971)                   # 2026-12-21: hop workspace 283 (was (2788, 2888), "2788--2888 LQ")
    assert i["fixed_volume_4cubed_a_s_fm"] == 0.1                        # 2^3: the fixed 0.4 fm box is 4^3 at 0.1 fm (was 0.15 on 3^3)


def test_referee_verifier_t3_g8_numbers(r33):
    """Verifier (2026-10-04): the second spacing is an Assumed example; priced at its own step (Delta t ||H|| held,
    step rule at that spacing) the slow late shot needs 48 fit steps at H_I after a 755-step quench (80 after 1054 at
    the retired 160 MeV), and the campaign's slow end is ~1400 yr (1120 yr with the second spacing at the first's
    per-shot cost; ~1000 and 820 yr with the Sigma(72x3) placeholder hop, before card RF3-ch5-s216)."""
    a = m.Assumptions()
    assert a.second_spacing_a_s_fm.prov is c.Provenance.ASSUMED and a.second_spacing_a_s_fm.lo == 0.15
    i = r33.intermediates
    assert i["second_spacing_own_step_fit_steps"][1] == (10, 40)          # grid 35 = 4/3 x 26; the H_I rule needs 40 (2^3; was 48)
    near(i["campaign_yr_second_spacing_own_step"][1], 1077.24, 0.01)   # R4-ch05-N01-F (24 hop rounds, 2026-12-22): was 809.34   # 2026-12-21 (D_M from the circuit walk): was 557.9;   # 2026-12-20 (4 T/AND, D_M): was 388   # 2^3; was 1357.8 (998.5 placeholder hop)   # CIRC1118-1: was 416.1   # 2026-12-21 (arXiv:2612.19261): was 531.09   # 2026-12-21 (measured squish): was 639.53
    assert i["campaign_yr_second_spacing_own_step"][1] > i["campaign_per_spacing_yr_own"][1] * 2


# --------------------------------------------------------------------------- #
# Referee G7 (2026-10-04): Trotter error at the chosen 2033 step
# --------------------------------------------------------------------------- #

def _free_staggered_infidelity(dims, m_lat, dt, n, temp):
    """1 - |Tr rho U^dag S^N| for ONE free staggered field (U = 1), exact: single-particle Strang step over the mass
    and the 2d hop groups (direction, parity of x_mu), many-body overlap det((1 - n_F) + n_F w)."""
    import itertools
    np = pytest.importorskip("numpy")
    sites = list(itertools.product(*[range(L) for L in dims]))
    idx = {s: i for i, s in enumerate(sites)}
    V = len(sites)
    M = np.diag([m_lat * (-1) ** sum(s) for s in sites]).astype(complex)
    groups = []
    for mu in range(len(dims)):
        for p in (0, 1):
            G = np.zeros((V, V), complex)
            for s in sites:
                if s[mu] % 2 != p:
                    continue
                t = list(s)
                t[mu] = (t[mu] + 1) % dims[mu]
                eta = (-1) ** sum(s[:mu])
                G[idx[s], idx[tuple(t)]] += -0.5j * eta
                G[idx[tuple(t)], idx[s]] += 0.5j * eta
            groups.append(G)

    def ex(X, tau):
        e, v = np.linalg.eigh(X)
        return (v * np.exp(-1j * e * tau)) @ v.conj().T
    terms = [M] + groups
    S = ex(terms[-1], dt)
    for X in reversed(terms[:-1]):
        h = ex(X, dt / 2)
        S = h @ S @ h
    H = sum(terms)
    e, v = np.linalg.eigh(H)
    f = 1 / (1 + np.exp(e / temp)) if temp > 0 else (e < 0).astype(float)
    nF = (v * f) @ v.conj().T
    w = ex(H, n * dt).conj().T @ np.linalg.matrix_power(S, n)
    return 1 - abs(np.linalg.det(np.eye(V) - nF + nF @ w))


def test_g7_free_field_reproduces_ch9():
    """The exact free-gauge-field error reproduces Ch. 9's r22 numbers (3^3, 3 colors, T a = 0.5, t = 10 a)."""
    for n, err in ((450, 0.0044), (200, 0.022), (107, 0.078)):
        near(m.free_gauge_trotter_error((3, 3, 3), 3, 10 / n, n, 0.5), err, 0.03)


def test_g7_free_field_matches_fock_space():
    """The closed form of one mode against a truncated Fock-space product of the three exponentials."""
    np = pytest.importorskip("numpy")
    w, dt, n, temp, D = 2.4, 0.3, 7, 1.1, 90
    a_ = np.diag(np.sqrt(np.arange(1, D)), 1)
    x, p = (a_ + a_.T) / np.sqrt(2 * w), 1j * np.sqrt(w / 2) * (a_.T - a_)

    def ex(X, tau):
        e, v = np.linalg.eigh(X)
        return (v * np.exp(-1j * e * tau)) @ v.conj().T
    S = ex(w * w * x @ x / 2, dt / 2) @ ex((p @ p).real / 2, dt) @ ex(w * w * x @ x / 2, dt / 2)
    U = np.diag(np.exp(-1j * w * (np.arange(D) + 0.5) * n * dt))
    rho = np.diag(np.exp(-w * np.arange(D) / temp))
    rho /= rho.trace()
    K = 60                                       # keep the trace away from the truncation edge
    f = abs(np.trace((rho @ U.conj().T @ np.linalg.matrix_power(S, n))[:K, :K]))
    near(m.free_gauge_mode_overlap(w, dt, n, temp), f, 1e-6)


def test_g7_2033_step_numbers(r33):
    """Step rule (2026-10-04): the state-dependent estimate sets the step at eps = 0.1, the exact free field is the
    check, the worst case is quoted once. s648: at H_I both use the tree-level improved dispersion (Lambda_sd 45.8 vs
    32.8 at H_KS, 1.4x); temperature ruling 2026-10-05 (T a_s = 0.30 / 0.23 at the two corners): the deepest fast
    shot runs 19 steps (0.092), the deepest slow shot 32 (0.098); free field 0.015-0.019; worst case 64-68 at g^2 = 1
    with the H_I norms."""
    i = r33.intermediates
    near(i["trotter_dt_over_a_s"], 0.05, 1e-9)
    near(i["trotter_temp_lat"][0], 0.304, 0.002) and near(i["trotter_temp_lat"][1], 0.228, 0.002)
    assert i["trotter_rule"] == "state" and i["trotter_steps_deepest"] == (12, 27)   # 2^3; was (19, 32)
    s0, s1 = i["trotter_sd_err_deepest"]
    assert round(s0, 3) == 0.048 and round(s1, 3) == 0.096 and i["trotter_rule_meets_eps"]   # 2^3; was 0.092, 0.098
    g0, g1 = i["trotter_sd_err_deepest_grid"]
    assert g0 < 0.1 < g1                                                      # 2^3: the a_t/10 grid fails at the slow end only (was both)
    assert i["trotter_sd_steps_deepest_grid"] == (9, 27)                      # the fewest steps that meet it (2^3; was (19, 32))
    w0, w1 = i["trotter_worst_err_deepest"]
    assert round(w0) == 14 and round(w1) == 28   # 2^3; was 64, 68
    assert min(i["trotter_worst_err_min_g2_deepest"]) > 1                   # no g^2 rescues the bound
    f0, f1 = i["trotter_free_err_deepest"]
    assert round(f0, 3) == 0.020 and round(f1, 3) == 0.018   # 2^3; was 0.015, 0.019
    assert i["trotter_meets_eps"]
    for lam, lamk in zip(i["trotter_sd_lambda"], i["trotter_sd_lambda_ks"]):
        near(lam / lamk, 1.54, 0.003)                                          # "raises the estimate 1.5x over H_KS" (2^3; was 1.40)
        near(lamk, 20.79, 0.001)   # 2^3; was 32.76
    tex = TEX.read_text()
    assert r"\frac{1}{g^2 a}\sum_{\Box}" in tex
    assert "raises the estimate $1.5\\times$ over $H_{\\rm KS}$" in tex   # staggered ruling 2026-11-13 (2^3): was the 3^3 numbers
    assert "the fundamental carries the SU(3) Casimir $4/3$" in tex
    # the 4 fm/c reference shot is a pricing basis: the rule would need 1601 steps ("1.6e3"; 1914, "1.9e3", on 3^3)
    assert i["trotter_sd_steps_ref"][0] == 1601   # 2^3 (staggered ruling 2026-11-13)
    # Lambda_sd at T a_s = 0.23-0.30 is almost all zero-point: the T = 0 value differs by < 1e-2 (verifier 2026-10-04)
    lam0 = m.trotter_state_dependent((2, 2, 2), 8, 0.0, 1.0, 0.05, 0.1, "I")["lambda"]   # 2^3 (was (3, 3, 3), 45.8)
    assert max(abs(x - lam0) for x in i["trotter_sd_lambda"]) < 1e-2 and round(lam0, 1) == 32.0
    assert round(m.trotter_state_dependent((3, 3, 3), 8, 0.0, 1.0, 0.05, 0.1, "I")["lambda"], 1) == 45.8   # the 3^3 record
    lam0k = m.trotter_state_dependent((3, 3, 3), 8, 0.0, 1.0, 0.05, 0.1)["lambda"]
    assert round(lam0k, 1) == 32.8                                            # the H_KS default is unchanged (Ch. 6 uses it)
    assert "We estimate the Trotter error in the thermal state." in tex   # Q5-5: the rule is defined once in Ch. 1  # MD1117-15 2026-11-17: was 'with the estimate taken in the thermal state'


def test_g7_improved_dispersion_matches_ch6():
    """s648: the H_I free dispersion is the same tree-level Symanzik reading Ch. 6 uses."""
    from estimates import ch06_collider as ch6
    for dims in ((3, 3, 3), (4, 4, 6)):
        assert m.free_gauge_frequencies(dims, "I") == pytest.approx(ch6.free_gauge_frequencies_h(dims, "I"))
        assert m.free_gauge_frequencies(dims) == pytest.approx(ch6.free_gauge_frequencies_h(dims, "KS"))
    # worst case at H_I: electric half-range x 4/3, plaquette part of b x 23/12
    ks = m.trotter_worst_case(81, 3, 1.0, 8 / 3, 4.5, 1.0, 0.05, 0.1)
    hi = m.trotter_worst_case(81, 3, 1.0, 8 / 3, 4.5, 1.0, 0.05, 0.1, "I")
    e, b = 0.5 * 0.5 * 8 / 3 * 4 / 3, 4.5 + 4 * 6.0 * 23 / 12
    near(hi["lambda"], 81 * (e * e * b / 3 + e * b * b / 6), 1e-12)
    assert hi["lambda"] > ks["lambda"]


def test_g7_2028_step_rule(r28):
    """Step rule at 2028 (2T on 4^2, 3 color copies, T a_s = 0.75): Delta t = a_t gave 0.88 (state-dependent) / 0.77
    (free field) after one step; six steps of a_t/4 reach 0.15 fm/c at 0.083 (free field 0.044); the one-step first
    result at 0.045 fm/c is 0.081 (largest one-step Delta t 0.048 fm/c). The T per shot does not change."""
    i = r28.intermediates
    assert round(m.free_gauge_trotter_error((4, 4), 3, 0.5, 1, 0.75), 1) == 0.8
    assert round(i["trotter_2028_sd_err_old"][0], 2) == 0.88 and i["trotter_2028_sd_steps_old_tmax"] == 44
    assert round(i["trotter_2028_sd_err_full"], 3) == 0.083 and round(i["trotter_2028_free_err_full"], 3) == 0.044
    assert round(i["trotter_2028_sd_err_first"], 3) == 0.081 and i["trotter_2028_free_err_first"] < 0.1
    assert round(i["trotter_2028_dt_first_max_fm"], 3) == 0.048
    near(i["t_per_shot_2028"], 9.0469e4, 1e-3)   # R4-ch05-N06 (second-order step): was 8.3255e4   # 2026-12-20 (4 T/AND): was 1.1167e5; CIRC1118-2: the circuit; tables 5.052e5 (CIRC1118-1; 5.939e5 before)
    near(i["t_first_result_shot_2028"], 2.0294e4, 1e-3)   # R4-ch05-N06: was 1.3258e4   # 2026-12-20 (4 T/AND): was 1.7994e4
    tex = TEX.read_text()
    # re-pinned 2026-11-09 (referee cards, Q5-6): both sentences became rows of Table tab:ch05_trotter
    assert r"2028 benchmark, six steps of $a_t/4$ & $6$ & $0.08$ & $0.04$ & -- \\" in tex
    assert r"2028 first result, one step of $0.045$ fm/$c$ & $1$ & $0.08$ & $0.08$ & -- \\" in tex
    assert r"One 2028 step may be up to $0.048$ fm/$c$" in tex


def test_g7_fermions_negligible_in_2033_check():
    """Three free staggered fields x 3 colors change the free-field error by about 1% (27 sites, density from 4^3)."""
    dens = _free_staggered_infidelity((4, 4, 4), 0.023, 0.05, 36, 0.162) / 64
    gauge = m.free_gauge_trotter_error((3, 3, 3), 8, 0.05, 36, 0.162) ** 2 / 2
    assert 9 * 27 * dens < 0.05 * gauge


def test_eham_normalization():
    """eq:Hks normalization (2026-10-04, confirmed by the author 2026-12-21): for Sigma(72x3), E^a E^a is the Cayley-graph Laplacian
    f(rho) = |Gamma| - Re sum_Gamma chi_rho / dim rho of arxiv_2511_17437 (Gamma = elements of maximal Re Tr), scaled
    so the 3 carries C_F = 4/3. Built from the paper's generators: |G| = 216, Gamma = 54 elements of trace 1,
    f(3) = 36 and f(8) = 54 as in tab:eham, so f(8)/f(3) = 1.5 (not the Casimir 9/4) is a property of the group.
    The worst-case bound uses the top of the spectrum, f = 72 -> (4/3) 72 / 36 = 8/3."""
    np = pytest.importorskip("numpy")
    w = np.exp(2j * np.pi / 3)
    gens = [np.diag([1, w, w * w]), np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0]], complex),
            np.array([[1, 1, 1], [1, w, w * w], [1, w * w, w]]) / (np.sqrt(3) * 1j),
            np.array([[1, 1, w * w], [1, w, w], [w, 1, w]]) / (np.sqrt(3) * 1j)]
    G = {tuple(np.round(np.eye(3).flatten(), 6)): np.eye(3, dtype=complex)}
    front = list(G.values())
    while front:
        new = []
        for A in front:
            for g in gens:
                B = A @ g
                k = tuple(np.round(B.flatten(), 6))
                if k not in G:
                    G[k] = B
                    new.append(B)
        front = new
    els = [M for M in G.values() if not np.allclose(M, np.eye(3))]
    assert len(G) == 216
    mx = max(np.trace(M).real for M in els)
    gam = [M for M in els if np.isclose(np.trace(M).real, mx)]
    assert len(gam) == 54 and np.isclose(mx, 1.0) and all(np.isclose(np.trace(M), 1.0) for M in gam)
    f3 = len(gam) - sum(np.trace(M) for M in gam).real / 3
    f8 = len(gam) - sum(abs(np.trace(M)) ** 2 - 1 for M in gam) / 8
    assert np.isclose(f3, 36) and np.isclose(f8, 54)
    a = m.Assumptions()
    near(a.sigma72_emax_over_fund.lo * 4 / 3, 8 / 3, 1e-12)               # 72/36 x C_F (s648: a proxy for Sigma(216x3))
    assert "is its Cayley-graph Laplacian~\\cite{arxiv_2511_17437}, scaled so that the fundamental carries the SU(3) Casimir $4/3$." in TEX.read_text()


# --------------------------------------------------------------------------- #
# 2026-10-05 (referee T1, T3, G6, G8 follow-up)
# --------------------------------------------------------------------------- #

def test_t1_free_streaming_1e_time(r33):
    """T1 verifier (2026-10-05): 1/k is a dephasing scale; free streaming reaches 1/e at kt = 2.93 (0.28 fm/c),
    beyond the slow end 1/(2 pi T) = 0.140 fm/c (225 MeV; 0.196 at the retired 160 MeV)."""
    i = r33.intermediates
    near(i["free_streaming_1e_kt"], 2.926, 0.001)
    near(i["free_streaming_1e_fm"], 0.186, 0.005)   # 2^3 (staggered ruling 2026-11-13): was 0.279
    assert i["free_streaming_1e_fm"] > i["tau_band_fm"][1]


def test_t1_fast_end_is_free_streaming(a, r33):
    """T1: the fast end of the decay band is the collisionless dephasing time 1/k_min, not the hydrodynamic
    T/((eta/s) k^2), which stays a record."""
    assert a.tau_fast_1k.prov is c.Provenance.ASSUMED and a.tau_fast_1k.lo == 1.0
    i = r33.intermediates
    near(i["tau_band_fm"][0], i["tau_free_streaming_fm"], 1e-12)
    near(i["tau_decay_at_eta_s_assumed_fm"][0], 0.0308, 0.002)           # record: "0.07-0.09 fm/c ... has no basis"   # 2^3 (staggered ruling 2026-11-13): was 0.0693
    (s0, s1), (f0, f1) = i["test_time_sigma_lnC"], i["test_time_campaign_fraction"]
    assert 0.26 <= min(s0, s1) and max(s0, s1) <= 0.30                   # "+-0.3 in ln C" (2^3: 0.26-0.29; was 0.28-0.30)
    assert round(100 * f1) == 20 and round(100 * f0) == 20    # 2026-12-20: test shots at the depth rule too (was 18); CIRC1118-1: was 19;               # "add a fifth to the campaign" (2^3: 19%; was 20%)


def test_t3_second_spacing_at_its_own_step(a, r33):
    """T3: the campaign is the first spacing plus the second at its own step (Delta t ||H|| held); the old convention
    (second at the first's per-shot cost) is a record."""
    assert a.second_spacing_own_step.prov is c.Provenance.ASSUMED and a.second_spacing_own_step.value is True
    i = r33.intermediates
    o = m.own_depth_2033(a)
    yr = a.seconds_per_year.lo
    for k in (0, 1):
        near(i["campaign_two_spacings_yr_own"][k],
             (o["r"][k]["per_spacing_s"] + o["second"]["r"][k]["per_spacing_s"]) / yr, 1e-12)
    assert i["second_spacing_own_step_fit_steps"] == ((4, 12), (10, 40))   # 2^3; was ((5, 19), (10, 48))
    near(i["campaign_yr_second_spacing_same_cost"][1], 888.351, 0.001)   # R4-ch05-N01-F (24 hop rounds, 2026-12-22): was 667.51   # 2026-12-21 (D_M from the circuit walk): was 460.37;   # 2026-12-20 (4 T/AND, D_M): was 319.86    # the pre-T3 convention (record; 2^3, was 1120.0)   # CIRC1118-1: was 343.15   # 2026-12-21 (arXiv:2612.19261): was 438.19   # 2026-12-21 (measured squish): was 527.12
    b = dataclasses.replace(a, second_spacing_own_step=c.Assumed(False, "x"))
    rb = m.model(b, "2033")
    near(rb.intermediates["campaign_two_spacings_yr_own"][1], 888.351, 0.001)   # R4-ch05-N01-F (24 hop rounds, 2026-12-22): was 667.51   # 2026-12-21 (D_M from the circuit walk): was 460.37;   # 2026-12-20: was 319.86   # 2^3; was 1120.0   # CIRC1118-1: was 343.15   # 2026-12-21 (arXiv:2612.19261): was 438.19   # 2026-12-21 (measured squish): was 527.12
    assert rb.hard_ops == r33.hard_ops                                   # the box shot is the first spacing's either way
    near(rb.intermediates["t_deepest_campaign"][1], r33.hard_ops[1], 1e-12)
    assert i["deepest_shot_spacing_fm"] == (0.15, 0.15)


# --------------------------------------------------------------------------- #
# Thermal state by quench (author ruling 2026-10-05): E-rho-OQ and the Gibbs sampler retired as priced routes
# --------------------------------------------------------------------------- #

def test_quench_assumptions_and_2028_record(a, r28t):
    """quench_c = (2, 2 pi) and a one-a_s ramp are Assumed with the ETH sources; the 2028 box stays non-thermal and
    the prose prices the quench there as a record: 8 + 22-68 = 30-76 prep steps in front of the one-step first
    result, 3.2e6-8.1e6 T, 32-81x the 1e5-T target (ruling (C))."""
    assert a.quench_c.prov is c.Provenance.ASSUMED and a.quench_c.lo == 2.0 and a.quench_c.hi == pytest.approx(2 * math.pi)
    for k in ("arxiv_cond-mat_9403051", "arxiv_0708_1324", "arxiv_1509_06411", "arxiv_0902_0927", "arxiv_2303_14264",
              "arxiv_2308_16202", "arxiv_2011_09814"):
        assert k in a.quench_c.src
    assert a.quench_ramp_a_s.prov is c.Provenance.ASSUMED and a.quench_ramp_a_s.lo == 1.0
    assert not hasattr(a, "gibbs_prep_t") and not hasattr(a, "eroq_prep_t") and not hasattr(a, "eroq_shot_penalty")
    q = m.quench_steps(a, 0.01, 160.0, 2.0)                               # the retired 160 MeV record
    assert (q["ramp"], q["th"], q["prep"]) == (20, 247, 267)
    assert m.quench_steps(a, 0.01, 300.0, 2.0)["prep"] == 152 and m.quench_steps(a, 0.01, 225.0, 2 * math.pi)["prep"] == 572
    i = r28t.intermediates
    near(i["quench_inv_T_steps_2028"], 10.68, 1e-3)
    assert i["quench_ramp_steps_2028"] == 8 and i["quench_th_steps_2028"] == (22, 68)
    assert i["quench_prep_steps_2028"] == (30, 76)
    near(i["quench_first_result_shot_2028"][0], 2.7528e6, 1e-3)          # R4-ch05-N06 (one more magnetic layer): was 2.7312e6
    near(i["quench_first_result_shot_2028"][1], 6.9722e6, 1e-3)          # R4-ch05-N06: was 6.9505e6
    near(i["quench_first_result_over_rfi_2028"][0], 27.5, 0.003)         # R4-ch05-N06: was 27.3
    near(i["quench_first_result_over_rfi_2028"][1], 69.7, 0.003)         # R4-ch05-N06: was 69.5
    assert r28t.hard_ops == (pytest.approx(1.01022e5, rel=1e-3), pytest.approx(5.2655e5, rel=1e-3))   # R4-ch05-N06: was 7.9945e4, 5.0521e5
    assert i["shots_first_result_2028"] == 2e3 and i["shots_2028"] == 7e3


def test_quench_shot_is_one_circuit(a, r33):
    """Each 2033 shot is one circuit, prep + fit, at its own R-TOL eps: the prep T is the per-link-step price at that
    eps times the prep steps, and the fit T the rest; the shots and the register do not move with the quench."""
    i = r33.intermediates
    o = m.own_depth_2033(a)
    for r in o["r"]:
        for p in r["pts"]:
            e = m.evolution_2033(a, p["prep_steps"] + p["steps"])
            near(p["t"], e["t"], 1e-12)
            near(p["t_prep"], e["per_link"] * 24 * p["prep_steps"], 1e-12) # 2^3 (staggered ruling 2026-11-13): was 3^3
            near(p["t_prep"] + p["t_fit"], p["t"], 1e-9)
    b = dataclasses.replace(a, quench_c=c.Assumed((1.0, 1.0), "x"))
    rb = m.model(b, "2033")
    assert rb.shots == r33.shots and rb.lq == r33.lq
    assert rb.intermediates["quench_th_steps"] == (66, 88)              # ceil(1/T) at 300 / 225 MeV
    assert rb.hard_ops[1] < r33.hard_ops[0]                               # c = 1 at both corners: cheaper than c = 2
    tex = TEX.read_text()
    assert "E$\\rho$OQ" in tex and tex.count("E$\\rho$OQ") == 1       # one sentence names the method (ruling (A))
    assert tex.count("KMS") == 1


def test_systematics_row_2026_10_12(a):
    """Author decision 2026-10-12 (option 1): the three systematics the referee pass removed come back as model
    differences scaled from Euclidean lattice results, in the 2033 box and the text, with citations."""
    import math
    i = m.model(a, "2033").intermediates
    s = i["systematics_2033"]
    assert s["discretization_0p2fm"] == (0.5, 1.0) and s["discretization_0p15fm"] == (0.35, 0.7)
    assert s["discretization_improved_0p2fm"] == (0.3, 0.6)
    assert s["finite_volume_floor"] == 0.5 and s["subgroup"] == (0.05, 0.1)
    lo, hi = i["pi_a_s_T_sq_2033"]
    assert math.isclose(lo, 0.51, rel_tol=0.02) and math.isclose(hi, 0.91, rel_tol=0.02)     # "(pi a_s T)^2 = 0.5-0.9"
    for lo_, hi_ in (s["discretization_0p2fm"], s["discretization_0p15fm"], s["subgroup"]):
        assert 0 < lo_ < hi_ <= 1
    if not TEX.exists():
        pytest.skip("chapter .tex not on disk")
    tex = TEX.read_text()
    for frag in ("Systematics & model differences and not error bars (Table~\\ref{tab:ch05_systematics}); finite volume not "
                 "estimated at $LT<1$",   # MD1229-V11 (2026-12-29): was "not quantified"   # Q5-9: the percentages stay in Table 5.2
                 "$50$--$100\\%$ at $0.2$ fm, $35$--$70\\%$ at $0.15$ fm; $30$--$60\\%$ and $20$--$40\\%$ with an improved taste sector",
                 "from $SU(3)$ & not estimated",   # SR-ch5-3 (2026-11-10); MD1229-V11 (2026-12-29): was the bare "not quantified"
                 "Neither spacing is in the $a^2$ scaling regime, since $(\\pi a_s T)^2=0.5$--$0.9$ at $0.2$ fm, so the two give neither an $a^2$ slope nor a continuum limit.",
                 # retired 2026-11-13: sentence cut in the accepted cut pass (CUT3) -- ", and we assign it no percentage" (prose clause; the Table 5.2 cell stays)
                 "a method test with no $\\eta/s$ limit.",   # OR2-Human-voice-5 2026-11-15; was   # R2-lqcd-8 2026-11-15 (was "relation to infinite-volume eta/s is uncontrolled at order one")
                 "a few percent or less & no percentage \\\\",
                 "\\cite{arxiv_1802_07718}", "\\cite{arxiv_2401_01169}", "\\cite{Bhanot_1982_S648,arxiv_1906_11213}"):
        assert frag in tex, frag



# --- referee round of 2026-12-21: records behind cards R4-ch05-N01, N03, N04 -----------------------------------------

APP = Path(__file__).resolve().parents[2] / "applications" / "ch05_qgp_transport"


def _load(path, name):
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_sched_2033_record_card_n01(a):
    """Card R4-ch05-N01: the stored re-derivation of the 2033 layer schedule, and the source of each constant.
    The stored splits into classes and rounds are checked here. The script was not allowed to change the model."""
    import json
    f = APP / "depth_schedule" / "sched_2033.json"
    if not f.is_file():
        pytest.skip("applications/ not beside the package (paper-tree layout)")
    x = json.loads(f.read_text())
    assert x["card"] == "R4-ch05-N01" and x["model_sched_2033"] == m.SCHED_2033
    # every constant has a source, with the value the model uses
    assert set(m.SCHED_2033_SOURCE) == set(m.SCHED_2033)
    for k, tag in m.SCHED_2033_SOURCE.items():
        assert tag.value == m.SCHED_2033[k] and "R4-ch05-N01" in tag.note, k
        assert ("no derivation on record" in tag.note) == x["constants"][k]["status"].startswith("no derivation"), k
    D = _load(APP / "depth_schedule" / "derive_sched_2033.py", "ch05_derive_sched_2033")
    for key, L in (("lattice_schedule_was_built_on", 3), ("lattice_model_uses", int(a.L_2033.lo))):
        lat = x[key]
        sites, links, ends, plaqs = D.lattice(L, 3)
        assert (lat["n_sites"], lat["n_links"], lat["n_plaquettes"]) == (len(sites), len(links), len(plaqs))
        on_link = [[j for j, q in enumerate(plaqs) if l in q] for l in links]
        on_site = [[j for j, l in enumerate(links) if t in ends[l]] for t in sites]
        pc, hm = lat["plaquette_classes"], lat["hop_matchings"]
        assert D.check_coloring(pc["classes"], on_link, pc["fewest_classes"])        # the stored split is valid
        assert D.check_coloring(hm["rounds"], on_site, hm["fewest_rounds"])
        # and no smaller one exists: the bounds the script proved
        assert pc["fewest_classes"] == max(pc["lower_bound_clique"], pc["lower_bound_largest_class"])
        assert hm["fewest_rounds"] == max(hm["lower_bound_degree"], hm["lower_bound_packing"])
        assert hm["lower_bound_packing"] == math.ceil(len(links) / (len(sites) // 2))
    b, n = x["lattice_schedule_was_built_on"], x["lattice_model_uses"]
    assert (b["plaquette_classes"]["fewest_classes"], b["plaquette_classes"]["largest_class"]) == (6, 15)
    assert b["hop_matchings"]["fewest_rounds"] == 7 == m.SCHED_2033["hop_rounds_lo"]
    assert (n["plaquette_classes"]["fewest_classes"], n["hop_matchings"]["fewest_rounds"]) == (4, 6)
    assert m.SCHED_2033["classes_lo"] == 5                        # differs: 6 on 3^3 and 4 on 2^3, the 5 is kept
    cst = x["constants"]
    assert cst["mul_tree"]["rederived"] == m.SCHED_2033["mul_tree"] == 4
    assert cst["n_fields_parallel"]["rederived"] == m.SCHED_2033["n_fields_parallel"] == int(a.n_stag.lo)
    hop = cst["hop_rounds_hi"]
    assert hop["hop_workspace_peak"] == hop["ancilla_2033"] == m.hop_ws_2033(a) == 283
    assert hop["rounds_at_model_workspace"] == 24 == m.SCHED_2033["hop_rounds_hi"]      # card R4-ch05-N01-F (2026-12-22): was 17
    assert hop["model_workspace"] == "agrees"
    # the stored model walls are the model's, which since card R4-ch05-N01-F are the 24-round case
    r = m.model(a, "2033")
    w = x["walls"]
    near(w["model"]["wall_first_result_yr"][0], r.intermediates["wall_first_result_yr"][0], 1e-12)
    near(w["model"]["wall_first_result_yr"][1], r.intermediates["wall_first_result_yr"][1], 1e-12)
    assert w["model"]["hard_ops"] == list(r.hard_ops)
    near(w["hop_rounds_hi_at_model_workspace"]["wall_first_result_yr"][0], 4.248, 1e-3)
    near(w["hop_rounds_hi_at_model_workspace"]["wall_first_result_yr"][1], 12.338, 1e-3)
    assert m.SCHED_2033 == x["model_sched_2033"]                  # the script restores the model's schedule


def test_sigma360_register_record_card_n03(a, r33):
    """Card R4-ch05-N03: 12 qubits per Sigma(360x3) link = the published 8-qubit Sigma(36x3) register plus a 4-qubit
    label for the 10 cosets. The stored derivation is recomputed (about 1 s)."""
    import json
    f = APP / "sigma360_register" / "register.json"
    if not f.is_file():
        pytest.skip("applications/ not beside the package (paper-tree layout)")
    x = json.loads(f.read_text())
    assert x["card"] == "R4-ch05-N03" and x["agrees_with_model"] is True
    assert (x["group_order"], x["normalizer_order"], x["index"]) == (1080, 108, 10)
    assert x["ordered_product_full_distinct"] == 1080 and x["ordered_product_full_is_group"] is True
    assert x["element_orders_match_table3"] is True
    assert x["qubits_sigma36_part"] == x["qubits_sigma36_published"] == GROUPS["S36x3"].link_qubits == 8
    assert x["qubits_coset_label"] == math.ceil(math.log2(10)) == 4
    assert x["qubits_per_link"] == 12 == a.sigma360_qubits_compiled.lo
    assert x["qubits_per_link_dense"] == 11 == math.ceil(math.log2(a.sigma360_order.lo))
    tag = a.sigma360_qubits_compiled
    assert tag.prov is c.Provenance.ASSUMED and "sigma360_register/derive.py" in tag.src and "arxiv_2405_05973" in tag.src
    assert "R4-ch05-N03" in tag.note and "paper_s1080" not in tag.src
    assert x["extra_lq_over_sigma216"] == r33.intermediates["sigma360_extra_lq"] == 24
    fresh = _load(APP / "sigma360_register" / "derive.py", "ch05_sigma360_derive").derive()
    for k in ("group_order", "center_order", "element_orders", "normalizer_order", "index", "qubits_per_index",
              "ordered_product_sigma36_distinct", "ordered_product_full_distinct", "qubits_per_link"):
        assert {str(q): v for q, v in fresh[k].items()} == x[k] if isinstance(x[k], dict) else fresh[k] == x[k], k


def test_quench_coarser_step_record_card_n04(a, r33):
    """Card R4-ch05-N04: the 2-5x coarser quench step, read from the stored Trotterized toy quench. The summary is
    rebuilt from the stored run (no evolution) and the pinned shifts agree. The field is a record: no count reads it."""
    import json
    f = APP / "eth_quench" / "output" / "coarse_step_summary.json"
    if not f.is_file():
        pytest.skip("applications/ not beside the package (paper-tree layout)")
    x = json.loads(f.read_text())
    assert x["card"] == "R4-ch05-N04" and (APP / "eth_quench" / "output" / "out_z2trot_4x4_h0.5.json").is_file()
    tag = a.quench_step_coarser
    assert tag.value == (2.0, 5.0) and tag.prov is c.Provenance.ASSUMED and "coarse_step.py" in tag.src
    assert "R4-ch05-N04" in tag.note and "assumption" in tag.note
    rng = x["range_2_to_5"]
    assert (rng["lo"]["factor"], rng["hi"]["factor"]) == (tag.lo, tag.hi)
    near(rng["lo"]["rel_energy_shift"], -0.0048, 0.01)
    near(rng["hi"]["rel_energy_shift"], -0.0293, 0.01)
    near(rng["hi"]["rel_T_shift"], -0.0483, 0.01)
    near(rng["coarsest_stable_stored"]["rel_energy_shift"], -0.0752, 0.01)
    near(rng["coarsest_stable_stored"]["factor"], 10.0, 1e-9)
    near(rng["first_heated_stored"]["factor"], 20.0, 1e-9)
    near(x["chapter"]["theta_grid"], 0.2, 1e-9)                   # omega_max a_s = 4 on 2^3 at H_I, step 0.05 a_s
    rr = x["rerun"]
    assert rr["max_abs_difference_from_stored_run"] < 1e-12 and 0.5 <= rr["coarsest_stable_dt"] < rr["finest_heated_dt"] <= 0.6
    fresh = _load(APP / "eth_quench" / "coarse_step.py", "ch05_coarse_step").summarize()
    for k in ("lo", "hi", "coarsest_stable_stored"):
        near(fresh["range_2_to_5"][k]["rel_energy_shift"], rng[k]["rel_energy_shift"], 1e-12)
    # a record only: the 2033 count does not move with it
    b = dataclasses.replace(a, quench_step_coarser=c.Assumed((1.0, 1.0), "test"))
    assert m.model(b, "2033").hard_ops == r33.hard_ops and "coarser prep step is not counted" in a.quench_c.note


def test_ideal_gas_mu_b_of_one_baryon(a, r33):
    """Card R5-ch05-N01 (2026-12-23): the "ideal-gas mu_B >~ 1.5 GeV" of method (c) is one baryon in the 2^3 box as an
    ideal gas of the six massless tastes, at the two ends of the temperature band."""
    i = r33.intermediates
    assert math.isclose(i["n_B_one_baryon_2033_fm3"], 1 / 0.4 ** 3, rel_tol=1e-12)            # 15.6 fm^-3
    lo_T, hi_T = i["mu_B_ideal_gas_one_baryon_2033_MeV"]                                      # at 225 and 300 MeV
    assert round(lo_T) == 1938 and round(hi_T) == 1542
    # the closed form inverts: n_B = 2 mu_q T^2 + 2 mu_q^3 / pi^2 for six tastes
    for mu_b, T in zip((lo_T, hi_T), i["T_2033_MeV"]):
        mu_q = mu_b / 3
        assert math.isclose((2 * mu_q * T ** 2 + 2 * mu_q ** 3 / math.pi ** 2) / a.hbarc.lo ** 3, 1 / 0.4 ** 3, rel_tol=1e-9)
    assert r"has ideal-gas $\mu_B\gtrsim 1.5$ GeV, over twice the BES maximum" in TEX.read_text()
    assert "15.6 fm^-3 on the 0.4 fm box" in a.mu_b_zero_fraction.note


def test_gauge_step_hi_over_ks_and_ks_campaign_circuit(a, r33):
    """Records added 2026-12-28 for the gap bullet 'An H_I step with fewer gates', which prints three numbers that
    had no key: the H_I gauge step over the H_KS one at the reference shot's tolerance, the share of the group
    multiplications in the H_I gauge step, and the campaign's longest circuit with the H_KS multiplicities."""
    i = r33.intermediates
    ks = dataclasses.replace(a, hamiltonian_2033=c.Stated("KS", "test"))
    rks = m.model(ks, "2033")
    # the H_KS gauge step at the H_I reference shot's tolerance (the record), and through the whole model with only
    # the Hamiltonian switched, where the H_KS reference shot has fewer rotations and so its own tolerance: 0.2% apart,
    # the same printed ratio
    near(i["gauge_t_per_link_step_2033_ks"], 7.7167e4, 1e-3)
    near(rks.intermediates["gauge_t_per_link_step_2033"], 7.7020e4, 1e-3)
    assert f"{i['gauge_t_per_link_step_2033'] / rks.intermediates['gauge_t_per_link_step_2033']:.1f}" == "2.7"
    near(i["gauge_hi_over_ks_2033"], i["gauge_t_per_link_step_2033"] / i["gauge_t_per_link_step_2033_ks"], 1e-12)
    assert f"{i['gauge_hi_over_ks_2033']:.1f}" == "2.7"                                         # "$2.7\times$"
    # 2 + 13(d-1) = 28 U_mul per link-step at H_I, 364 Toffoli each at 4 T per AND
    assert PRIMCOST["I"]["U_mul"](3) == 28
    near(i["mul_share_of_gauge_step_2033"], 28 * 364 * 4 / i["gauge_t_per_link_step_2033"], 1e-9)
    assert f"{100 * i['mul_share_of_gauge_step_2033']:.0f}" == "19"                             # "$19\%$"
    # the campaign's longest circuit with H_KS: the second spacing's late shot, as t_deepest_campaign
    assert i["t_deepest_campaign_ks"] == rks.intermediates["t_deepest_campaign"]
    assert f"{i['t_deepest_campaign_ks'][1]:.1e}" == "5.8e+09"                                  # "$5.8\times 10^{9}$"
    assert i["t_deepest_campaign_ks"][1] < i["t_deepest_campaign"][1]
    # the record keeps the improved dispersion in the step rule; with the H_KS dispersion too the figure still
    # rounds to the printed one
    ksd = dataclasses.replace(ks, trotter_dispersion_2033=c.Assumed("KS", "test"))
    assert f"{m.model(ksd, '2033').intermediates['t_deepest_campaign'][1]:.1e}" == "5.8e+09"
    # the notes read the same keys
    assert any("2.72x less" in n and "U_mul is 19% of the H_I gauge step" in n for n in r33.notes)
    tex = TEX.read_text()
    assert r"Its gauge step is $2.7\times$ the $H_{\rm KS}$ one ($19\%$ group multiplications)." in tex
    assert (r"With $H_{\rm KS}$ the campaign's longest circuit (the second spacing's late circuit) is "
            r"$5.8\times 10^{9}$ T.") in tex


def test_2033_notes_follow_the_model(a, r33, rcd):
    """2026-12-28: the notes printed under the 2033 and codesign exports are built from the intermediates. Until then
    they were literals of the 3^3 lattice (1234-1334 LQ, 2.135e10, F* = 31.8-32.1) printed under 2^3 exports."""
    i = r33.intermediates
    text = " ".join(r33.notes)
    for frag in ("24 links x 11 qubits = 264 gauge + 72 fermion + 283 ancilla",
                 f"= ({m._sci(r33.hard_ops[0])}, {m._sci(r33.hard_ops[1])})",
                 f"is {m._sci(i['t_deepest_campaign'][1])} (t_deepest_campaign)",
                 f"x 400 = {m._sci(i['t_per_shot_2033_mu0_evolution'])}",
                 "Deepest fit shots (12, 27) steps on the (12, 26)-step a_t/10 grid",
                 "LT = 0.46-0.61", "k_min = 10.3-13.8 T", "tau = 1/k = 0.0637 fm/c",
                 "F* = N_T / D_T is 3.2 for the least-fed shot",
                 "first result 4.2-12.3 yr, campaign 348-1077 yr"):
        assert frag in text, frag
    assert i["fit_steps"] == ((4, 12), (7, 27)) and i["fit_steps_grid"] == ((4, 12), (7, 26))
    assert f"{m._sci(rcd.hard_ops[0])} T" in rcd.notes[0] and m._sci(rcd.hard_ops[0]) == "4.092e8"
    # a changed input changes the notes: at H_KS the register note stays and the shot totals move
    ks = m.model(dataclasses.replace(a, hamiltonian_2033=c.Stated("KS", "test")), "2033")
    assert f"= ({m._sci(ks.hard_ops[0])}, {m._sci(ks.hard_ops[1])})" in " ".join(ks.notes)
    assert ks.hard_ops != r33.hard_ops
