"""Ch. 8 baryogenesis: every named intermediate the prose states, so that editing one
number without the others fails loudly. Generic contract tests live in test_common.py."""

import math
from dataclasses import replace

import pytest

from estimates import ch08_baryogenesis as m
from estimates.common import CircuitStatus, Provenance, Stated, close, sci

TEX = __import__("pathlib").Path(__file__).resolve().parents[3] / "applications" / "app05_baryogenesis.tex"


@pytest.fixture(scope="module")
def a():
    return m.Assumptions()


@pytest.fixture(scope="module")
def r28(a):
    return m.model(a, "2028")


@pytest.fixture(scope="module")
def r33(a):
    return m.model(a, "2033")


def _close(x, y, tol):
    assert math.isclose(x, y, rel_tol=tol), (x, y, tol)


def _in(x, rng):
    assert rng[0] <= x <= rng[1], (x, rng)


# --- c_T derivation (R12 item 14; app05:85) ---------------------------------------

def test_scalar_counts_are_the_papers_term_counts():
    # arxiv_2407_13819 Eq. rzTrotter (:1756-1762): |Omega| (C1+C2+C3+C4) + E_D n_q^2 R_Z;
    # arxiv_2210_07985 Eq. trpi2 (:397-407): C(n_q,2) ZZ for pi^2 on the centered grid
    s16 = m.scalar_counts(4, 2, 7)
    assert s16["rot"] == {"onsite_polynomial": 15, "gradient_links": 32, "kinetic_pi2_zz": 6, "qft_controlled_phase": 2}
    assert s16["t_exact"] == {"qft_exact": 64}               # 2 x (3x3 CS + 2x8 CT + 1x7 Toffoli)
    s4 = m.scalar_counts(2, 2, 7)
    assert s4["rot"] == {"onsite_polynomial": 3, "gradient_links": 8, "kinetic_pi2_zz": 1, "qft_controlled_phase": 0}
    assert s4["t_exact"] == {"qft_exact": 6}                 # 2 x one controlled-S
    assert m.qft_cost(4, 7) == (1, 32.0)
    # a 4-qubit AQFT at the paper's formula (Eq. approxQFT_ampTrot, :1769) would cost ~5e2 T, not 32
    eps_qft = 1e-3
    l = math.log2(4 / eps_qft)
    assert 8 * 4 * l + l * math.log2(l / eps_qft) > 500


def test_fermion_counts_are_derived_here():
    f16 = m.fermion_counts(4, 2, 2, 2, 2)
    assert f16["rot"] == {"wilson_hopping": 8, "mass_wilson_onsite": 4, "yukawa_phi_bilinear": 16, "yukawa_phase_frame": 4}
    assert f16["t_exact"] == {"hopping_basis_change": 16}
    assert sum(f16["rot"].values()) == 32
    f4 = m.fermion_counts(2, 2, 2, 2, 2)
    assert sum(f4["rot"].values()) == 24 and f4["t_exact"]["hopping_basis_change"] == 16
    # 4-component spinor doubles every fermion count (rank-2 Wilson projector, 4 bilinears)
    f16x4 = m.fermion_counts(4, 2, 4, 2, 2)
    assert sum(f16x4["rot"].values()) == 64 and f16x4["t_exact"]["hopping_basis_change"] == 32


def test_ct_is_priced_by_rtol_per_instance(a, r28, r33):
    from estimates.common import t_per_rotation, eps_rot_for
    i = r28.intermediates
    assert i["rot_per_site_step"] == 55 and i["t_exact_per_site_step"] == 46   # 64 at 7 T per Toffoli
    assert i["n_rot_shot"] == 55 * 720 == 39600                 # 20 steps (ruling 2026-10-11; 23760 at 12)
    _close(i["eps_rot"], math.sqrt(1e-2 / 39600), 1e-12)
    _close(i["t_per_rotation"], 1.15 * math.log2(1 / i["eps_rot"]) + 9.2, 1e-12)
    _close(i["c_t"], 55 * i["t_per_rotation"] + 46, 1e-12)
    _close(i["c_t"], 1245.13, 1e-4)                             # 1263.1 at 7 T; 1221.8 at 12 steps
    _close(i["c_t"], i["c_t_quoted"], 0.005)
    _close(m.price_instance(a, 36, 12, 16, 0, 2, reduction=3.3)["c_t"], 1221.82, 1e-5)
    j = r33.intermediates
    assert j["rot_per_site_step"] == 87 and j["t_exact_per_site_step"] == 62          # 80 at 7 T per Toffoli
    assert j["n_rot_shot"] == 87 * 120 * 100
    # R13: synthesized to the deepest MLAE circuit's budget, N_rot = m_max x (N_rot(base) + priced preparation, B2)
    assert j["n_rot_budget"] == 33 * (1_044_000 + 1800 + 14400 + 472)
    _close(j["t_per_rotation"], t_per_rotation(eps_rot_for(33 * (1_044_000 + 16672))), 1e-12)
    _close(j["c_t"], 2448.43, 1e-5)                                 # 2466.43 at 7 T
    assert sci(j["c_t"]) == ("2.4", 3)                     # 2.5e3 at 7 T
    assert sci(j["c_t_scalar"]) == ("1.6", 3) and sci(j["c_t_fermion"]) == ("8.9", 2)   # '1.6e3 scalar, 8.9e2 fermion'
    _close(j["c_t"], j["c_t_quoted"], 0.02)
    # the base circuit's own budget (superseded) is recorded: c_T 2212.9, 2.656e7, m_max 37
    _close(j["base_budget_c_t"], 2194.94, 1e-5)                 # 2212.94 at 7 T per Toffoli
    assert j["base_budget_m_max"] == 37


def test_ct_range_is_the_instances(a, r28, r33):
    # app05:85: 'c_T runs from 2.5e2 to 2.5e3 across the instances below'
    i = r28.intermediates
    # the family row is N_phi = 8 since the ruling of 2026-12-19 (c_T 6.2e2). The superseded N_phi = 4 row had 2.5e2.
    instances = (i["c_t"], i["family_8x8_nphi8_c_t"], i["family_8x8_nphi16_c_t"], i["with_fermions_6x6_c_t"],
                 i["interim_c_t"], r33.intermediates["c_t"])
    assert sci(min(instances)) == ("6.2", 2) and sci(max(instances)) == ("2.4", 3)   # 2.5e3 at 7 T
    assert min(instances) == i["family_8x8_nphi8_c_t"]
    assert sci(i["superseded_family_8x8_nphi4_c_t"]) == ("2.5", 2)
    assert (a.c_t_range_quoted.lo, a.c_t_range_quoted.hi) == (1.2e3, 2.4e3)


# --- 2028 box (app05:117-150) and T-count summary (app05:91) ---------------------

def test_2028_register_is_a_component_sum(r28):
    i = r28.intermediates
    assert i["qubits_per_site"] == 4
    assert i["system_qubits"] == 144
    assert i["n_anc"] == 30
    assert i["lq"] == 174
    assert r28.lq == (174, 174)


def test_2028_raw_t_is_the_derived_product(r28):
    i = r28.intermediates
    assert i["site_steps"] == 36 * 20                           # 20 steps (ruling 2026-10-11; was 12)
    _close(i["t_raw_per_shot"], i["c_t"] * 720, 1e-12)
    _close(i["t_raw_per_shot"], 8.9649e5, 1e-4)                # '>~9.0e5' (9.0945e5 at 7 T per Toffoli)
    assert sci(i["t_raw_per_shot"]) == ("9", 5)
    assert sci(1.245e3 * 720) == ("9", 5)                      # c_T at 4 figures reproduces the printed raw


def test_2028_step_count_and_window(a, r28):
    i = r28.intermediates
    assert i["n_trot"] == 20 == int(a.n_trot_2028.lo)           # both slope times in the 1-2/m_phi window
    _close(i["t_window_over_mphi"], 2.0, 1e-9)
    assert i["slope_both_times_in_window"]
    assert i["n_trot_from_prose_window"] == (10.0, 20.0)
    assert i["t_window_within_prose"]


def test_2028_headline_is_unreduced_and_the_assumed_factor_is_a_target(a, r28):
    # RV1118-8d (H. Lamm 2026-11-18): the 2028 benchmark and Table 1.1 use the computed 9.1e5 only; the assumed 3.3x
    # c_site reduction (2.8e5) appears only in the Algorithm development list
    i = r28.intermediates
    assert a.ct_reduction_banked.prov is Provenance.ASSUMED   # R17 (c): assumed development target, not derived or cited
    assert i["ct_reduction_banked"] == 3.3
    t = r28.hard_ops[0]
    assert r28.hard_ops == (t, t)
    _close(t, i["t_raw_per_shot"], 1e-12)                       # 9.095e5
    assert sci(t) == ("9", 5) and i["t_box_quoted"] == 9.0e5   # '>~9.0e5'
    _close(i["t_if_reduced"], i["t_raw_per_shot"] / 3.3, 1e-12)  # 2.756e5
    assert sci(i["t_if_reduced"]) == ("2.7", 5) and i["t_if_reduced_quoted"] == 2.7e5   # Algorithm development list
    lo, hi = i["t_banked_range"]                                # model-internal 3-4x sanity span (not printed)
    assert (sci(lo), sci(hi)) == (("2.2", 5), ("3", 5)) and i["t_reduced_within_banked_range"]
    assert sci(i["t_over_cap"], 1) == ("9", 0)                  # overview: '... to 9.0' (9.1 at 7 T)
    assert round(i["rotation_share_of_c_t"], 2) == 0.96         # Algorithm development list: 'rotations ... 96% of c_site'


def test_2028_box_row_closes(a, r28):
    pub = m.PUBLISHED["2028"]
    assert pub.rel_tol == 0.05
    assert close(r28.hard_ops, pub.hard_ops, pub.rel_tol)
    assert close(r28.lq, pub.lq, pub.rel_tol)


def test_2028_breakdown_is_primitive_level_and_compiled(r28):
    tot = r28.breakdown_total()
    _close(tot, r28.hard_ops[0], 1e-9)
    priced = [p for p in r28.breakdown if p.t_each > 0]
    assert {p.name for p in priced} == {"scalar_onsite_polynomial", "scalar_gradient_links", "scalar_kinetic_pi2_zz",
                                        "scalar_qft_controlled_phase", "scalar_qft_exact"}
    assert all(p.status is CircuitStatus.COMPILED for p in priced)
    assert all("derived here" in p.src or "arxiv_" in p.src for p in priced)
    holes = [p for p in r28.breakdown if p.t_each == 0]
    assert holes and all(p.status is CircuitStatus.UNSOURCED for p in holes)


def test_2028_shots_and_wall_time(r28):
    i = r28.intermediates
    assert i["shots_within_n_rare_range"]
    # R17 g_rate: wall = shots x (T x 1 us + t0), t0 = 0.1 ms; gate-limited, no 1 s^-1 shot rate
    assert i["shot_overhead_s"] == 1e-4
    # r23 single-time record (no longer printed): 5e3 shots at one time, 13.5 min (44.6 raw)
    _close(i["wall_min"] * 60, 5e3 * (r28.hard_ops[0] * 1e-6 + 1e-4), 1e-12)   # 4548 s at 20 steps, unreduced
    assert round(i["wall_min"]) == 75 and round(i["wall_min_raw"]) == 75
    assert i["shot_overhead_fraction"] < 1e-3
    assert round(i["gate_time_min"]) == 75 and round(i["gate_time_min_raw"]) == 75


def test_2028_slope_two_times(a, r28):
    # Ruling 2026-10-11: P_FV at 10 and 20 steps (1.0 and 2.0/m_phi, both in the exponential window). The r23
    # single-time count 5e3 at 1.2/m_phi fixes the decrement 5e-3 there; at 2.0/m_phi it is 8.33e-3, and the
    # two-time slope at r = 1/2 needs 6x the single-time count: 1.8e4 shots at each time.
    i = r28.intermediates
    assert i["slope_early_steps"] == 10 and i["slope_time_ratio"] == 0.5
    _close(i["slope_decrement_ref"], 5e-3, 1e-12)
    _close(i["slope_decrement_late"], 5e-3 * 2.0 / 1.2, 1e-12)
    _close(i["slope_shot_factor"], 6.0, 1e-12)
    _close(i["slope_shots_per_time"], 1.8e4, 1e-12)
    _close(r28.shots[0], 3.6e4, 1e-12)
    early = m.price_instance(a, 36, 10, 16, 0, 2)
    _close(i["slope_t_early"], early["t_raw"], 1e-12)
    assert sci(i["slope_t_early"]) == ("4.4", 5)                # 4.4e5 T at 10 steps (1.3e5 with the assumed 3.3x)
    wall = i["slope_shots_per_time"] * ((r28.hard_ops[0] + i["slope_t_early"]) * 1e-6 + 2e-4)
    _close(i["slope_wall_min"] * 60, wall, 1e-12)
    _close(r28.wall_time_s[0], wall, 1e-12)
    assert round(i["slope_wall_min"] / 60, 1) == 6.7            # '~6.7 h per parameter point' (6.8 at 7 T)
    assert i["slope_wall_min_raw"] == i["slope_wall_min"]
    assert round(i["slope_wall_min_if_reduced"] / 60, 1) == 2.0  # record: the printed wall before RV1118-8d
    # the r25 schedule (t/3 and t) is the r = 1/3 case of the same formula: 3x the single-time count
    _close(m.slope_shots(0.2, 5e-3, 1 / 3), 3 * 5e3, 1e-12)
    _close(m.slope_shots(0.2, 2.5e-3, 1 / 3), 3e4, 1e-12)
    assert round(i["bounce_action_implied_2028"], 1) == 8.0     # record: vacuum S_E the decrement implies on 6^2


def test_2028_depth_exports(a, r28):
    # R9: one tier. Card R4-ch08-N02-F (2026-12-22): the T-depth is the re-derived range of the 20-step shot with 30
    # and 29 rotations in flight, 28,779-30,929, F* 29-31 >= 10. Was factory.json (banked 5.4e3-7.0e3 at 12 steps)
    # x 3.3 unreduced (RV1118-8d), scaled to 20 steps: 2.97e4-3.85e4, printed '3.0e4-3.9e4', F* 23-30
    i = r28.intermediates
    assert i["t_per_shot"] == r28.hard_ops
    _close(i["t_depth_per_shot"][0], 28779.06, 1e-12)
    _close(i["t_depth_per_shot"][1], 30929.25, 1e-12)                # the 2028 benchmark '2.9e4-3.1e4'
    assert (sci(i["t_depth_per_shot"][0]), sci(i["t_depth_per_shot"][1])) == (("2.9", 4), ("3.1", 4))
    assert i["t_depth_per_shot"] == i["t_depth_scaled"]
    assert (round(i["f_star"][0]), round(i["f_star"][1])) == (29, 31)   # 'F* = 29-31' (was 23-30, card R4-ch08-N02-F)
    assert i["baseline_ok"] == (True, True)
    _close(i["floor_wall_s"][0], i["slope_shots_full_equiv"] * 28779.06 * 1e-5, 1e-12)
    _close(i["floor_wall_s"][1], i["slope_shots_full_equiv"] * 30929.25 * 1e-5, 1e-12)
    assert i["wall_first_result_s"] is None
    _close(i["wall_campaign_s"], r28.wall_time_s[0], 1e-12)
    assert i["factories_for_1yr"][0] < 1


def test_wilson_mass_matches_fermion_primitives():
    # R17 (e): Ch.8's mass + Wilson on-site count equals FP section_mass.tex 2N at d = 2 (N = N_c N_f = 2)
    from estimates.groups import wilson_mass_rotations
    fc = m.fermion_counts(n_q=4, n_f=2, components=2, links=2, dims=2)
    assert fc["rot"]["mass_wilson_onsite"] == wilson_mass_rotations(1, 2, 2) == 4


def test_2028_family_rows(r28):
    # r16 sweep: the family numbers moved from the 2028 box to the T-count summary prose
    i = r28.intermediates
    # family-row ruling 2026-12-19: N_phi = 8 replaces N_phi = 4 (kept as superseded_family_8x8_nphi4_*)
    assert i["family_8x8_nphi8_lq"] == 222 and i["family_8x8_nphi8_lq_within_rfi_2028"] is True
    _close(i["family_8x8_nphi8_t_banked"], i["family_8x8_nphi8_t_raw"] / 3.3, 1e-12)
    assert sci(i["family_8x8_nphi8_t_raw"]) == ("4.7", 5) and sci(i["family_8x8_nphi8_t_banked"]) == ("1.4", 5)   # 1.5e5 at 7 T
    assert i["superseded_family_8x8_nphi4_lq"] == 158
    _close(i["superseded_family_8x8_nphi4_t_banked"], i["superseded_family_8x8_nphi4_t_raw"] / 3.3, 1e-12)
    assert sci(i["superseded_family_8x8_nphi4_t_banked"]) == ("5.9", 4)    # '5.9e4 T'
    assert i["family_8x8_nphi16_lq"] == 286
    _close(i["family_8x8_nphi16_t_banked"], i["family_8x8_nphi16_t_raw"] / 3.3, 1e-12)
    assert sci(i["family_8x8_nphi16_t_banked"]) == ("2.9", 5)   # '2.9e5 T'
    # AUD1121-3 (2026-11-21): Fig. 1.2 plots the two family points unreduced, as the benchmark is since RV1118-8d
    assert sci(i["superseded_family_8x8_nphi4_t_raw"]) == ("1.9", 5) and sci(i["family_8x8_nphi16_t_raw"]) == ("9.6", 5)
    fam = {row[0]: row[2] for row in m.INSTANCE_ROWS(m.Assumptions(), "2028", r28) if "family" in row[0]}
    assert sorted(v[0] for v in fam.values()) == [i["family_8x8_nphi8_t_raw"], i["family_8x8_nphi16_t_raw"]]
    assert set(fam) == {r"family $8^2$, $N_\phi{=}8$", r"family $8^2$, $N_\phi{=}16$"}


def test_2028_fermion_arm_numbers_are_facts(r28):
    # app05:91 (R12 light touch): the fermion arm enters at N_phi=16 and waits for 2033 (resolution);
    # '288 system qubits and c_T ~ 2.0e3, or 8.5e5 T raw and ~2.6e5 T with the same reduction applied to every sector'
    i = r28.intermediates
    assert i["with_fermions_6x6_system_qubits"] == 288
    assert i["with_fermions_6x6_rot_per_site_step"] == 87
    assert round(i["with_fermions_6x6_c_t"], -2) == 2000
    assert sci(i["with_fermions_6x6_t_raw"]) == ("8.4", 5) and i["with_fermions_6x6_t_raw_quoted"] == 8.5e5   # record quote at 7 T
    _close(i["with_fermions_6x6_t_banked_all_sectors_point"], i["with_fermions_6x6_t_raw"] / 3.3, 1e-12)
    assert sci(i["with_fermions_6x6_t_banked_all_sectors_point"]) == ("2.6", 5)
    assert i["with_fermions_6x6_t_quoted"] == 2.6e5


def test_interim_variant(r28):
    i = r28.intermediates
    assert i["interim_qubits_per_site"] == 6
    assert i["interim_system_qubits"] == 96
    assert i["interim_phase_register_bits"] == 11       # eps_c 3e-3 since 2026-10-12 (13 at 1e-3)
    assert i["interim_workspace"] == 17 and i["interim_workspace_from_prior"] == 19   # the record keeps 17; the prior-derived value follows the 11-bit register at eps_c 3e-3
    assert i["interim_lq"] == 113 and i["interim_lq_quoted"] == 115
    assert i["interim_lq_with_2028_ancilla"] == 143
    assert i["interim_two_register_lq_quoted"] == 190
    assert i["interim_two_register_lq_candidates"] == (192, 130)
    # c_T ~ 7.5e2: 2.5e2 scalar + 5.0e2 fermions; x 16 x 12 = 1.449e5, printed '~1.4e5'; gap '~1.4'
    assert i["interim_site_steps"] == 192 and i["interim_rot_per_site_step"] == 36
    assert sci(i["interim_c_t"]) == ("7.5", 2)
    assert sci(i["interim_c_t_scalar"]) == ("2.5", 2) and round(i["interim_c_t_fermion"], -1) == 500
    _close(i["interim_t_from_inputs"], i["interim_c_t"] * 192, 1e-12)
    assert sci(i["interim_t_from_inputs"]) == ("1.4", 5) and i["interim_t_quoted"] == 1.4e5
    assert sci(i["gap_factor_vs_cap"]) == ("1.4", 0) and i["gap_factor_vs_cap_quoted"] == 1.4
    assert sci(i["interim_t_banked_all_sectors"]) == ("4.4", 4) and i["interim_fits_cap_with_banked_reduction"]
    assert sci(i["interim_t_banked_scalar_only"]) == ("1.1", 5)
    assert not i["interim_fits_cap_scalar_share_only"]
    assert i["interim_scalar_share_le_benchmark"]               # 'below the benchmark's 1.6e5'


# --- 2033 box (app05:152-174) and T-count summary (app05:91) ---------------------

def a_generic_range():
    g = m.Assumptions().n_anc_generic
    return (g.lo, g.hi)


def test_2033_register_is_a_component_sum(r33):
    i = r33.intermediates
    assert i["volume"] == 120
    assert i["qubits_per_site"] == 8
    assert i["system_qubits"] == 960
    assert i["n_anc"] == 40
    assert i["n_anc_within_generic_range"]
    assert a_generic_range() == (10, 40)
    assert i["workspace_anc_implied"] == 10
    assert i["lq"] == 1000 and r33.lq == (1000, 1000)
    assert i["four_component_system_qubits"] == 1440
    _close(i["lz_over_mphi"], 7.5, 1e-9)


def test_2033_t_is_the_derived_product(r33):
    i = r33.intermediates
    assert i["n_trot"] == 100
    _close(i["t_per_step"], i["c_t"] * 120, 1e-12)
    assert sci(i["t_per_step"]) == ("2.9", 5)                 # 2.9e5/step (3.0e5 at 7 T)
    t = i["t_per_shot"][0]
    assert i["t_per_shot"] == (i["base_circuit_t"], i["base_circuit_t"])
    _close(t, i["t_per_step"] * 100, 1e-12)
    assert sci(t) == ("2.9", 7)                               # evolution 2.9e7 (3.0e7 at 7 T)
    _close(t, 2.9381e7, 1e-4)                                 # evolution (2.9597e7 at 7 T)
    assert 0.02 < i["fraction_of_envelope"] < 0.03              # base circuit / 1e9 (no longer printed)
    # B2 (2026-10-05): one application of A = evolution + priced free preparation, 'Base circuit 3.0e7'
    _close(i["t_A"], t + i["free_prep_t"], 1e-12)
    assert sci(i["t_A"]) == ("3", 7)
    # G2: the headline is the deepest executed circuit, 33 applications of A + 16 reflection pairs, '>~9.9e8'
    assert r33.hard_ops[0] == i["deepest_mlae_circuit_t"] == i["headline_t"]   # RV1118-8b-mark: hard_ops[1] is the nucleation circuit with the dissipator
    _close(r33.hard_ops[0], 33 * i["t_A"] + 16 * i["mlae_reflection_t_per_iterate"], 1e-12)
    assert sci(r33.hard_ops[0]) == ("9.9", 8) and r33.hard_ops[0] <= 1e9
    _close(r33.breakdown_total(), r33.hard_ops[0], 1e-9)
    assert close(r33.hard_ops, m.PUBLISHED["2033"].hard_ops, m.PUBLISHED["2033"].rel_tol)
    assert m.PUBLISHED["2033"].hard_ops == (9.9e8, 1.3e10)   # RV1118-8b-mark: upper end the nucleation circuit with the dissipator
    # shots are depth-33 circuits, so shots x headline = (queries / 33) x headline
    _close(r33.shots[0] * 33, i["queries_total"], 1e-9)
    # 'Maximum circuit time ... ~17 min (2033 deepest MLAE circuit)'
    assert round(i["deepest_circuit_s"] / 60) == 16          # 17 min at 7 T


def test_2033_breakdown_shows_the_unpriced_pieces(r33):
    names = {p.name: p for p in r33.breakdown}
    for hole in ("gibbs_state_prep", "lindblad_dissipator_step", "vacuum_prep_dressing"):
        assert names[hole].t_each == 0 and names[hole].status is CircuitStatus.UNSOURCED
    # B2 (2026-10-05): the free preparation and the reflections are priced in the deepest circuit
    for priced in ("vacuum_prep_scalar_product", "vacuum_prep_slater_ky", "vacuum_prep_fft_transverse", "packet_prep",
                   "mlae_reflections"):
        assert names[priced].t_each > 0 and names[priced].status is CircuitStatus.COMPILED
    assert names["mlae_reflections"].count == 16 and names["vacuum_prep_slater_ky"].count == 33 * 14400
    # the deepest circuit is 33 base circuits (G2)
    fermion = sum(p.t_total for p in r33.breakdown if p.name.startswith("fermion_"))
    scalar = sum(p.t_total for p in r33.breakdown if p.name.startswith("scalar_"))
    _close(fermion, r33.intermediates["c_t_fermion"] * 12000 * 33, 1e-9)
    _close(scalar, r33.intermediates["c_t_scalar"] * 12000 * 33, 1e-9)
    assert all(p.status is CircuitStatus.COMPILED for p in r33.breakdown if p.t_each > 0)


def test_2033_m_max_is_the_fixed_point(r33):
    # R13: m_max = largest m with m T_A(m) + (m-1)/2 refl <= 1e9, each depth priced at its own budget; downward
    # scan from m0 = floor((1e9 + refl/2) / (T_A(1) + refl/2)) = 37 (T_A(1) = 2.6980e7)
    i = r33.intermediates
    it = i["m_max_iterations"]
    assert [x[0] for x in it] == [37, 36, 35, 34, 33] and [x[2] for x in it] == [False] * 4 + [True]
    _close(it[0][1] / 37 - 18 / 37 * i["mlae_reflection_t_per_iterate"], 2.9941e7, 1e-4)   # T_A(37) (3.0157e7 at 7 T)
    _close(it[-1][1], i["deepest_mlae_circuit_t"], 1e-12)
    t, refl = i["t_A"], i["mlae_reflection_t_per_iterate"]
    _close(t, 2.9840e7, 1e-4)                                   # 3.0056e7 at 7 T
    assert math.floor((1e9 + refl / 2) / (t + refl / 2)) == i["m_max"]
    assert 34 * t + 16 * refl > 1e9 >= i["deepest_mlae_circuit_t"]
    # B3: the depth-33 circuit leaves less than one Trotter step of room per application for the dressing ramp
    assert 1 < i["ramp_steps_left_at_depth33"] < 2                          # 4-T AND: 1.5 steps (0.5-1 at 7 T)
    assert round(i["prep_r_depth33_exceeds_envelope"], 3) == 0.015          # 'any r > 0.015' (0.007 at 7 T)


def test_2033_mlae_schedule(r33):
    i = r33.intermediates
    assert i["m_max"] == 33 == i["m_max_quoted"]                # 'm_max = floor(1e9/3.0e7) = 33'
    assert math.floor(1e9 / 2.9583e7) == 33
    assert i["mlae_depths"] == (33,)                           # R16: every circuit at depth 33
    assert sci(i["per_bin_mlae"]) == ("7.8", 3)               # '~8e3 queries per momentum bin' (eps_c 3e-3; was 7.0e4)
    _close(i["per_bin_mlae"], i["per_bin_mlae_quoted"], 0.02)
    _close(i["per_bin_mlae"], 1 / (9e-6 * 33 * i["flag_contrast_p0"] ** 2), 1e-12)   # B2 flag contrast, eps_c = 3e-3
    _close(i["per_bin_unit_contrast_r26"], (1 / 9e-6) / 33, 1e-12)
    # ruling 2026-10-11 (batch 4 item 3b): 8 bins, the distinct |k_z| on the 15-site axis (was 100)
    # SR-ch8-1 (2026-11-09): 7 incident bins, k_z = 2 pi n/15, n = 1..7; k_z = 0 (v_g = 0) is not an incident packet
    assert i["n_bin"] == 7 == i["n_bin_incident_kz"] == 15 // 2 and i["n_bin_distinct_kz"] == 8
    assert sci(i["queries_total"]) == ("5.4", 4)              # box and :63: 5.4e4 (6.2e4 at 8 bins; 5.6e5 at eps_c = 1e-3)
    assert sci(i["mlae_circuits_per_bin"]) == ("2.4", 2)      # 235 circuits per bin at depth 33 (was 2.1e3 at eps_c = 1e-3)
    assert sci(i["mlae_circuits_per_bin"] * i_bins(i)) == ("1.6", 3)   # 1.6e3 circuits per campaign point (1.9e3 at 8 bins)
    with pytest.raises(ValueError):
        m.Assumptions(n_bin=Stated(100, "test"))                 # more bins than the axis resolves
    with pytest.raises(ValueError):
        m.Assumptions(n_bin=Stated(8, "test"))                   # k_z = 0 is not an incident bin (SR-ch8-1)
    assert round(i["mlae_overhead_vs_heisenberg"]) == 23    # was 70 at eps_c = 1e-3
    _close(i["per_bin_shot_noise"], 1 / 9e-6, 1e-9)    # eps_c 3e-3 (1e6 at 1e-3)
    _close(i["per_bin_heisenberg"], 1 / 3e-3, 1e-9)    # eps_c 3e-3 (1e3 at 1e-3)
    _close(i["queries_heisenberg_total"], 7 / 3e-3, 1e-9)    # eps_c 3e-3, 7 bins: 2.3e3, prose "~2e3" (8e3 at 1e-3)                # eps_C^-1 N_bin, prose "~1e4" (1e5 at 100 bins)
    _close(r33.shots[0], i["mlae_circuits_total"], 1e-9)          # G2: shots are depth-33 circuits
    _close(i["queries_total"] * i["flag_contrast_p0"] ** 2, i["queries_total_single_depth_r13"], 1e-12)
    # LIS sensitivity (not priced): 1.46x the queries
    _close(i["mlae_lis_queries_total"] / i["queries_total"], 33 * 289 / 6545, 1e-12)
    assert f"{i['mlae_lis_query_constant']:.2f}" == "1.46"    # prose: '1.46 times as many queries'


def i_bins(i):
    return i["queries_total"] / i["per_bin_mlae"]


# --- MLAE estimator constant (R15) -------------------------------------------------------

def test_lis_constant_is_suzukis_fisher_ratio():
    # Suzuki :271: LIS with M = 16 iterates: I = N (2M+3)(2M+1)(M+1)/(3 a(1-a)), N_q = N (M+1)^2
    big_m = 16
    fisher = (2 * big_m + 3) * (2 * big_m + 1) * (big_m + 1) // 3
    nq = (big_m + 1) ** 2
    assert fisher == 6545 and nq == 289
    _close(m.lis_query_constant(33), 33 * nq / fisher, 1e-15)   # 1.45714, printed 1.46
    assert f"{m.lis_query_constant(33):.2f}" == "1.46"
    _close(m.lis_circuit_constant(33), 17 * 33 ** 2 / 6545, 1e-15)   # 2.83 (circuits)
    assert m.lis_query_constant(1) == 1.0
    # Ch. 3's depths (r14), in queries, for the record: 13 -> 1.4, 5 -> 1.286
    _close(m.lis_query_constant(13), 13 * 49 / 455, 1e-15)
    _close(m.lis_query_constant(5), 5 * 9 / 35, 1e-15)
    _close(m.lis_circuit_constant(13), 2.6, 1e-12)


def test_balanced_encoding_gives_constant_one_at_a_single_depth():
    # a = (1+D)/2, p(D) = sin^2(m theta), theta = arcsin sqrt(a): Fisher per circuit for D is m^2/(1-D^2)
    for mm in (1, 5, 33):
        for d in (1e-3, 0.02, -0.03):
            h = 1e-7
            p = lambda x: math.sin(mm * math.asin(math.sqrt((1 + x) / 2))) ** 2
            dp = (p(d + h) - p(d - h)) / (2 * h)
            fisher = dp ** 2 / (p(d) * (1 - p(d)))
            _close(fisher, mm ** 2 / (1 - d ** 2), 1e-5)


def test_branch_condition_and_author_prior(a, r33):
    i = r33.intermediates
    b = m.balanced_branch_bound(33)
    _close(b, math.sin(math.pi / 66), 1e-15)
    assert f"{b:.3f}" == "0.048"                               # printed 'sin(pi/66) = 0.048'
    # m theta just below / above the bound stays inside / leaves the branch [8 pi, 8.5 pi]
    for d, inside in ((0.999 * b, True), (1.001 * b, False)):
        th = math.pi / 4 + 0.5 * math.asin(d)
        assert (8 * math.pi < 33 * th < 8.5 * math.pi) is inside
    # R15: no derived bound; R16: the authors adopt |A_R| < sin(pi/66) = 0.048 as the prior
    assert a.dn_state_independent_bound.prov is Provenance.ASSUMED and a.dn_state_independent_bound.lo == 1.0
    assert i["mlae_derived_bound_ok"] is False and i["mlae_author_prior_ok"] is True
    assert a.c_est.prov is Provenance.STATED and a.c_est.lo == 1.0
    assert a.dn_branch_prior.prov is Provenance.STATED and f"{b:.3f}" == f"{a.dn_branch_prior.lo:.3f}"
    assert i["mlae_single_depth"] is True and i["mlae_estimator_constant"] == 1.0
    assert round(i["dn_estimate_headroom"], 1) == 1.3           # 'p0 A_R = 0.037 is 1.3 times below it' (comparator bin 0.056)
    # without the prior: 'below Delta theta_C' taken as a bound (0.1) is ~2x the branch condition, so LIS
    no_prior = replace(a, mlae_schedule=m.Cited("LIS", "test"), c_est=Stated(m.lis_query_constant(33), "test"))
    r01 = m.model(replace(no_prior, dn_state_independent_bound=Stated(0.1, "test", "test")), "2033").intermediates
    assert r01["mlae_single_depth"] is False and round(0.1 / b) == 2
    _close(r01["mlae_estimator_constant"], 33 * 289 / 6545, 1e-12)
    _close(r01["per_bin_mlae"], i["mlae_lis_per_bin"], 1e-12)
    assert r01["mlae_depths"] == tuple(range(1, 34, 2))
    # a derived bound under 0.048 would also give constant one
    r1 = m.model(replace(no_prior, dn_state_independent_bound=Stated(0.01, "test", "test")), "2033").intermediates
    assert r1["mlae_single_depth"] is True and r1["mlae_estimator_constant"] == 1.0
    _close(r1["per_bin_mlae"], 1 / (9e-6 * 33 * i["flag_contrast_p0"] ** 2), 1e-12)


def test_lis_resolves_the_branch(r33):
    i = r33.intermediates
    # LIS sensitivity (R15 record; 6.5x before the B2 flag contrast): the ladder resolves the branch with ~9.8x margin
    assert round(i["mlae_lis_branch_margin_sigma"], 1) == 3.3   # was 9.8 at eps_c = 1e-3
    # the binding step is the first one: m = 1 shots, next depth 3
    n = i["mlae_lis_circuits_per_depth_per_bin"]
    assert round(n) == 39      # was 350 at eps_c = 1e-3
    _close(i["mlae_lis_branch_margin_sigma"], (math.pi / 12) * 2 * math.sqrt(n), 1e-12)


def test_2033_wall_time_and_campaign(a, r33):
    # E27 (r23): one machine everywhere; every wall time is serial, shots x (T x 1 us + t0)
    i = r33.intermediates
    assert round(i["base_circuit_s"]) == 30                     # base circuit '~30 s'
    assert i["shot_overhead_s"] == 1e-4
    _close(i["mlae_circuits_total"], i["mlae_circuits_per_bin"] * 7, 1e-12)     # 1.6e3 circuits (7 bins, SR-ch8-1)
    wall = i["mlae_circuits_total"] * (i["deepest_mlae_circuit_t"] * 1e-6 + 1e-4)
    _close(r33.wall_time_s[0], wall, 1e-12)
    _close(i["dn_arm_yr"] * 365.25 * 86400, wall, 1e-12)
    assert i["mlae_circuits_total"] * 1e-4 / wall < 1e-6        # 'the ~0.1 ms per-shot overhead is negligible'
    assert round(i["dn_arm_yr"], 2) == 0.05                     # 0.05 yr per campaign Delta-n point (7 bins; 0.06 at 8, was 0.53)
    # r23 single-time nucleation record (no longer printed): 1e4 x 29.6 s = 3.4 d
    _close(i["nucleation_point_days_single_time_r23"] * 86400, 1e4 * (i["base_circuit_t"] * 1e-6 + 1e-4), 1e-12)
    # R25 slope at 33 and 100 steps, shots from slope_shots at the decrement the box's 1e4 single-time count fixes
    # (2.5e-3 at 10/m_phi): (1 + 0.33)/(0.04 x 2.5e-3 x 0.67^2) = 2.96e4 -> '3e4'; each circuit at its own budget
    _close(i["nucleation_decrement_late"], 2.5e-3, 1e-12)
    _close(i["nucleation_shots_per_time"], m.slope_shots(0.2, 2.5e-3, 0.33), 1e-12)
    assert sci(i["nucleation_shots_per_time"]) == ("3", 4) and i["nucleation_early_steps"] == 33
    _close(i["nucleation_t_late_own_budget"], i["base_budget_t_per_shot"], 1e-12)      # 2.656e7
    assert sci(i["nucleation_t_early"]) == ("8.4", 6)            # '8.4e6 T'
    _close(i["nucleation_point_days"] * 86400,
           i["nucleation_shots_per_time"] * ((i["nucleation_t_late_own_budget"] + i["nucleation_t_early"]) * 1e-6 + 2e-4), 1e-12)
    assert round(i["nucleation_point_days"]) == 12              # '~12 days per nucleation point' (T_c)
    _close(i["dn_campaign_serial_yr"], 10 * i["dn_arm_yr"], 1e-12)
    assert round(i["dn_campaign_serial_yr"], 1) == 0.5          # the ten Delta-n points at 7 bins, 0.52 yr (0.59 at 8 bins; was 5.3)
    # ruling 2026-11-12 (card RF3-ch8-M3): 10 temperatures at one Delta theta_C, Delta n at each (was 100 points, 10 with Delta n)
    assert a.n_scan_points.value == 10 == a.n_dn_points.value and a.n_scan_points.prov is Provenance.STATED
    assert "RF3-ch8-M3" in a.n_scan_points.note and "2026-11-12" in a.n_scan_points.note
    _close(i["nucleation_scan_serial_yr"], 10 * i["nucleation_point_days"] / 365.25, 1e-12)
    assert round(i["nucleation_scan_serial_yr"], 2) == 0.33     # the nucleation scan, 10 temperatures (3.3 yr at 100 points)
    _close(i["campaign_serial_yr"], i["dn_campaign_serial_yr"] + i["nucleation_scan_serial_yr"], 1e-12)
    assert round(i["campaign_serial_yr"], 2) == 0.84            # 'campaign >~0.84 yr' (0.85 at 7 T) (3.8 with the 100-point scan)
    assert round(i["campaign_shots_full_equiv"], -4) == 9.0e5   # full-circuit equivalents (4.06e6 with the 100-point scan)
    assert i["horizon_yr"] == 5
    _close(i["campaign_over_horizon"], i["campaign_serial_yr"] / 5, 1e-12)
    assert round(i["campaign_over_horizon"], 2) == 0.17         # inside the five-year window (0.76 with the 100-point scan)
    # what fits in 5 years on one machine: the scan, the first result and three campaign Delta-n points
    assert i["dn_points_in_horizon"] == 10     # was 3 at eps_c = 1e-3
    _close(i["fits_in_horizon_yr"], i["nucleation_scan_serial_yr"] + (2 * i["first_dn_point_days"] + i["second_point_extra_days"]) / 365.25, 1e-12)
    assert round(i["fits_in_horizon_yr"], 2) == 0.36            # box: 'nucleation scan and first result >~0.36 yr' (R14-ch08-02, 2026-12-29: was 0.33, without the second point's doubled shots)
    # R14-ch08-01 (2026-12-29): what the campaign time omits
    assert round(2 * i["first_dn_point_days"]) == 2 and round(i["second_point_extra_days"]) == 12
    assert round(i["campaign_null_yr"], 1) == 2.4
    _close(i["campaign_null_yr"], 4 * i["dn_campaign_serial_yr"] + i["nucleation_scan_serial_yr"], 1e-12)
    assert i["nucleation_scan_serial_yr"] + 10 * i["dn_arm_yr"] < 5      # inside the window since 2026-10-12
    # LIS sensitivity (not printed): 0.78 yr per point, 11 yr serial, 2.2x the horizon
    assert round(i["mlae_lis_dn_arm_yr"], 2) == 0.07             # 7 bins (0.08 at 7 T, 0.09 at 8 bins)
    assert round(i["mlae_lis_campaign_serial_yr"], 1) == 1.1     # 10-temperature scan (4.0 at 100 points)
    assert round(i["mlae_lis_campaign_over_horizon"], 1) == 0.2   # was 0.8 at 100 points


def test_2033_first_result_tier(a, r33):
    # R1/R2: 3-sigma detection of Delta n at T_c and 0.9 T_c, plus the nucleation slope at both temperatures
    i = r33.intermediates
    assert i["first_points"] == 2 and i["first_detection_sigma"] == 3
    assert i["s_int_taken"] == 1.6e-2 and a.s_int.prov is Provenance.ASSUMED    # computed 2026-11-09 on the 15-site axis at t_max (sint/scatter15.py)
    assert i["s_int_long_chain"] == 2.14e-2 and i["s_int_readout_band"] == (0.6e-2, 1.6e-2)   # records: 800-site chain; readout sweep t = 10-20 a
    # B2: label-controlled packets lengthen A, so the first-result circuits run at depth 31; queries x 1/p0^2
    assert i["first_m_top"] == 31 and sci(i["label_packets_t"]) == ("1.7", 6)
    _close(i["first_queries_per_point"], 9 / (1.6e-2 ** 2 * 31 * i["flag_contrast_p0"] ** 2), 1e-12)
    assert sci(i["first_queries_per_point"]) == ("2.6", 3)      # '2.6e3 queries' (1.5e3 at S_int 2.14e-2; was 6.7e5)
    assert sci(i["first_circuits_per_point"]) == ("8.4", 1)      # 47 at 2.14e-2; was 2.2e4
    assert round(i["first_dn_point_days"], 1) == 1.0            # 1.0 days (0.5 at 2.14e-2; was ~250)
    # the 0.9 T_c nucleation point costs twice the T_c one (slab saddle, decrement x 0.50): 12 + 24 d
    _close(i["first_result_days"], 2 * i["first_dn_point_days"] + i["nucleation_point_days"]
           + i["nucleation_point_days_0p9tc"], 1e-12)
    assert round(i["nucleation_point_days_0p9tc"]) == 24
    assert round(i["first_result_days"]) == 38                  # '>~38 d' (37 at S_int 2.14e-2; was 1.4 yr, 528 d)
    _close(i["wall_first_result_s"], i["first_result_days"] * 86400, 1e-12)
    # the Delta-n wall scales as (1e-3 / S_int)^2
    half = m.model(replace(a, s_int=Stated(0.8e-2, "test")), "2033").intermediates
    _close(half["first_dn_point_days"], 4 * i["first_dn_point_days"], 1e-6)
    assert i["first_label_register"] == 7 and i["first_workspace_left"] == 3


def test_2033_depth_exports(r33):
    # R9: T-depth per base circuit from factory.json, 7.2e5 (A = 40) to 2.87e6 (A = 10); F* 10-41
    i = r33.intermediates
    assert i["t_depth_per_shot"] == (7.2e5, 2.87e6)
    assert (round(i["f_star"][0]), round(i["f_star"][1])) == (10, 41)   # 'F* = 10-41'
    assert i["baseline_ok"] == (True, True)
    _close(i["wall_campaign_s"], i["campaign_serial_yr"] * 365.25 * 86400, 1e-12)
    _close(i["campaign_serial_yr_check"][0], i["campaign_serial_yr"], 1e-4)   # full-circuit equivalents agree
    _close(i["floor_wall_s"][1], i["campaign_shots_full_equiv"] * 2.87e6 * 1e-5, 1e-12)
    assert round(i["factories_for_1yr"][0], 1) == 8.4 < i["f_star"][0]       # a 1-yr campaign needs fewer than the 10 baseline factories at 10 temperatures (38 with the 100-point scan)
    # a campaign Delta-n point at 7 bins: 0.5 factories for a year (0.6 at 8 bins)
    assert round(i["dn_point_factories_for_1yr"][0], 1) == 0.5
    _close(i["dn_point_floor_wall_s"][1],
           i["mlae_circuits_total"] * i["deepest_mlae_circuit_t"] / i["t_per_shot"][0] * 2.87e6 * 1e-5, 1e-9)


def test_2033_first_result_depth(r33):
    # verifier r25 issue 1: the 7-qubit label leaves A = 3; borrowing the bath gives A = 33
    i = r33.intermediates
    assert i["first_t_depth_per_shot"] == (8.7e5, 9.6e6)
    _close(8.7e5, 7.2e5 * 317 / 261, 0.01)                                # ceil(10440/33) / ceil(10440/40)
    _close(9.6e6, 2.87e6 * 3480 / 1044, 0.01)                             # ceil(10440/3) / ceil(10440/10)
    assert round(i["first_f_star"][1]) == 34                              # 'F* ~ 34'
    assert round(i["first_f_star"][0], 1) == 3.1 and i["first_baseline_ok"] == (False, True)
    assert round(i["first_result_yr_unborrowed"] / i["first_result_yr"], 2) == 1.12   # 'about 11% longer' (1.11 before the 4-T AND and the measurement layers) without borrowing (6% at S_int 2.14e-2; was ~3x)
    import pathlib


def test_no_machine_count_anywhere(r28, r33):
    # E27 ruling (H. Lamm 2026-10-02): the report never assumes more than one machine
    for r in (r28, r33):
        assert not [k for k in r.intermediates if "machine" in k]
    import pathlib, re
    tex = (pathlib.Path(__file__).resolve().parents[3] / "applications" / "app05_baryogenesis.tex").read_text()
    assert not re.search(r"machine-yr|machine-year|\d+\s+machines|shot-parallel|machines (inside|needed|over)", tex)
    assert "on one machine" in tex


def test_2033_unbanked_reduction_is_visible(r33):
    _close(r33.intermediates["t_per_shot_if_reduction_banked_point"], r33.intermediates["base_circuit_t"] / 3.3, 1e-12)


# --- R3: 0.1 expected faults per shot --------------------------------------------

def test_epsilon_l_follows_r3(a, r28, r33):
    assert float(a.fault_budget_per_shot.lo) == 0.1 and a.fault_budget_per_shot.prov is Provenance.ASSUMED
    e28 = r28.intermediates["epsilon_l_required"]
    _close(e28, 0.1 / r28.hard_ops[0], 1e-12)
    assert r28.epsilon_l == (e28, e28)
    assert sci(e28, 0) == ("1", -7) and r28.intermediates["epsilon_l_quoted"] == 1e-7   # box '<~1e-7' (1.1e-7; RV1118-8d)
    i = r33.intermediates
    _close(i["epsilon_l_required_base_circuit"], 0.1 / i["base_circuit_t"], 1e-12)
    _close(i["deepest_mlae_circuit_t"], 33 * i["t_A"] + 16 * i["mlae_reflection_t_per_iterate"], 1e-12)
    _close(i["epsilon_l_required_deepest_mlae_circuit"], 0.1 / r33.hard_ops[0], 1e-12)
    assert i["deepest_mlae_circuit_t"] <= 1e9
    assert r33.epsilon_l == (i["epsilon_l_required_deepest_mlae_circuit"], i["epsilon_l_required_base_circuit"])
    assert sci(i["epsilon_l_required_deepest_mlae_circuit"], 0) == ("1", -10)
    assert sci(i["epsilon_l_required_base_circuit"], 0) == ("3", -9)
    # r16 sweep: the box prints only the deepest-circuit eps_l (R-TOL); the base-circuit value is computed above, no longer quoted
    assert i["epsilon_l_quoted_deepest_mlae_circuit"] == 1e-10


def test_utility_box_has_no_unsourced_dollar_figure(a, r33):
    # referee G5 ruling (2026-10-04): the unsourced LISA dollar figure is gone from the model and the box
    assert "utility_usd" not in r33.intermediates and not hasattr(a, "lisa_us_contribution_usd")
    from pathlib import Path
    p = Path(__file__).resolve().parents[3] / "applications" / "app05_baryogenesis.tex"
    if not p.exists():
        pytest.skip("chapter .tex not on disk")
    box = p.read_text().split("begin{utilitybox}")[1].split("end{utilitybox}")[0]
    assert "\\$" not in box and "several-hundred-million" not in box
    assert "LISA" in box


# --- scaling hooks ---------------------------------------------------------------

def test_2033_t_grows_with_volume_near_linearly(a, r33):
    # 'T-gates scale with volume, linearly apart from the slow log2 growth of the per-rotation cost'
    big = m.model(replace(a, lz_sites=Stated(30, "x")), "2033")
    assert big.intermediates["volume"] == 240
    ratio = big.intermediates["base_circuit_t"] / r33.intermediates["base_circuit_t"]
    # at the deepest-circuit budget m_max halves (33 -> 16), which offsets the log2 growth: 1.998
    assert big.intermediates["m_max"] == 16
    assert 1.95 < ratio < 2.05
    assert big.lq == (2 * 960 + 40, 2 * 960 + 40)


def test_2033_four_component_spinor(a, r33):
    four = m.model(replace(a, spinor_components=Stated(4, "x")), "2033")
    assert four.intermediates["system_qubits"] == 1440 and four.lq == (1480, 1480)
    assert four.intermediates["rot_per_site_step"] == 55 + 64
    assert four.intermediates["c_t_fermion"] > 1.9 * r33.intermediates["c_t_fermion"]


def test_envelope_below_per_shot_t_is_refused(a):
    with pytest.raises(ValueError):
        m.model(replace(a, envelope_2033=Stated(1e7, "x")), "2033")


# --- provenance and structure ------------------------------------------------------

def test_uses_the_report_pricing_helpers():
    import inspect
    src = inspect.getsource(m)
    assert "t_per_rotation(" in src and "eps_rot_for(" in src and "toffoli_t(" in src


def test_model_does_not_read_published():
    import inspect
    for fn in (m._model_2028, m._model_2033):
        assert "PUBLISHED" not in inspect.getsource(fn)


def test_provenance_is_honest(a):
    assert a.t_2028_box.prov is Provenance.STATED
    assert a.ct_reduction.prov is Provenance.ASSUMED
    assert a.ct_reduction_banked.prov is Provenance.ASSUMED   # R17 (c): assumed development target, not derived or cited
    assert a.toffoli_convention.prov is Provenance.CITED and a.toffoli_convention.value == "and"
    assert a.s0_toffoli_convention.prov is Provenance.ASSUMED and a.s0_toffoli_convention.value == "textbook"
    assert a.eps_syn.prov is Provenance.CITED and a.eps_syn.value == 1e-2
    assert a.links_per_site.prov is Provenance.ASSUMED
    assert a.envelope_2033.prov is Provenance.CITED


def test_codesign_is_refused(a):
    with pytest.raises(ValueError):
        m.model(a, "codesign")


def test_instance_rows(a, r28, r33):
    rows28 = m.INSTANCE_ROWS(a, "2028", r28)
    assert len(rows28) == 3            # the interim 4^2 variant is no longer published (2026-10-08)
    for _, lq, t, extra in rows28:
        assert lq[0] <= lq[1] and t[0] <= t[1]
        assert {"t_bound", "conditional", "codesign", "reconciled"} <= set(extra)
    main = rows28[0]
    assert main[1] == (174, 174) and main[2] == r28.hard_ops and main[3]["reconciled"]
    assert not [row for row in rows28 if "interim" in row[0]]
    rows33 = m.INSTANCE_ROWS(a, "2033", r33)
    assert len(rows33) == 1
    lbl, lq, t, extra = rows33[0]
    assert (lbl, lq, t) == (r"wall scattering $15{\times}8$", (1000, 1000), r33.hard_ops)
    # G2/B3: the deepest circuit is a lower bound while preparation is unpriced -> conditional mark
    assert {k: extra[k] for k in ("t_bound", "conditional", "codesign", "reconciled")} == \
        dict(t_bound=None, conditional=True, codesign=False, reconciled=True)


def test_assumption_validation_rejects_nonsense():
    for bad in (dict(n_phi=Stated(12, "x")), dict(n_phi=Stated(1, "x")), dict(ct_reduction=Stated((4, 3), "x")),
                dict(ct_reduction_banked=Stated(2.5, "x")), dict(fault_budget_per_shot=Stated(1.5, "x")),
                dict(shots_2028=Stated(0, "x")), dict(v_2028=Stated(0, "x")),
                dict(n_bath_anc_2033=Stated(45, "x")), dict(spinor_components=Stated(3, "x")),
                dict(wilson_r=Stated(0.5, "x")), dict(links_per_site=Stated(0, "x"))):
        with pytest.raises(ValueError):
            replace(m.Assumptions(), **bad)


# --- referee revision 2026-10-04: B2 construction, B3 preparation sensitivity, editorial max circuit time ---

def test_b2_construction_priced(r33):
    # app05:83 (2026-10-05): S_chi counts <= 480 occupations into a 9-bit register (<= 10 Toffolis each), computed
    # and uncomputed, + S_0 on the 1000-LQ input: ~7e4 T per iterate, 0.25%. U_vac: 15 rotations per scalar site;
    # 8 k_y sectors x 30 x 30 Givens (arxiv_1711_05395); rotation-free 8-point FFFT; packet <= 59 Givens per charge.
    i = r33.intermediates
    assert i["n_fermion_modes"] == 480 == 120 * 2 * 2 and i["sector_modes"] == 60
    assert (480).bit_length() == 9 and m.COUNTER_TOF_PER_INPUT == 10
    assert i["mlae_reflection_t_per_iterate"] == 2 * 480 * 10 * 4 + 998 * 7      # S_chi at 4 T per AND, S_0 held at 7 T
    assert sci(i["mlae_reflection_t_per_iterate"], 0) == ("5", 4)
    assert round(100 * i["mlae_reflection_fraction"], 2) == 0.15
    assert m.slater_rotations_ky(15, 8, 2, 2) == 8 * 30 * 30 * 2 == 14400
    assert m.scalar_product_rotations(120, 16) == 1800 and m.packet_rotations(60) == 472
    assert m.fft_transverse_t(8, 60) == 60 * (12 * 2 + 8) == 1920
    _close(i["slater_t"], 14400 * i["t_per_rotation"], 1e-12)
    _close(i["free_prep_t"], (1800 + 14400 + 472) * i["t_per_rotation"] + 1920, 1e-12)
    assert sci(i["free_prep_t"]) == ("4.6", 5) and round(100 * i["r_free"], 1) == 1.6     # '4.6e5 T, 1.6%'
    # the superseded dense bound (480 x 479 / 2 Givens) was 6.3e6 T, 16x the k_y construction
    assert sci(i["slater_dense_bound_t_r26"]) == ("6.3", 6)
    assert i["first_m_top"] == 31 and i["first_t_A"] > i["t_A"]


def test_b2_flag_contrast_and_c_prime(a, r33):
    # a = 1/2 + p0 A_R / 2; p0 = P(q = 0) of the free-vacuum incident-half charge; delta = 0 by C'
    i = r33.intermediates
    assert round(i["flag_contrast_p0"], 2) == 0.66 and round(i["query_factor_contrast"], 1) == 2.3   # '0.66', '2.3'
    assert abs(i["flag_vacuum_background"]) < 1e-12
    lo, hi = (m.flag_contrast(a, x)["p0"] for x in (0.25, 1.0))
    assert (round(lo, 2), round(hi, 2)) == (0.57, 0.77)                     # '0.57--0.77 for am_f = 0.25--1'
    # p0 >= 1 - var (q integer, mean 0): the FCS respects the Chebyshev bound
    assert i["flag_contrast_p0"] >= 1 - i["flag_contrast_var"]
    # C' = charge conjugation x flavor swap x spinor swap commutes with H on a C-violating wall; plain C does not
    assert i["c_prime_residual"] == 0.0
    h = m._wilson_h(a, 0.5, 0.5, 0.1)
    assert abs(h.conj() + h).max() > 0.1
    assert a.am_f.prov is Provenance.ASSUMED


def test_b3_preparation_sensitivity(a, r33):
    # r = 0 reproduces the printed schedule; the dressing ramp r lowers the depth: r = 1 -> depth 15, ~29 yr per
    # campaign Delta-n point instead of 6.7; r = 0.2 -> depth 27
    i = r33.intermediates
    s0 = m.prep_sensitivity(a, 0.0)
    assert s0["m_max"] == 33 == s0["m_top"] and s0["first_m_top"] == 31
    _close(s0["dn_point_yr"], i["dn_arm_yr"], 1e-12)
    _close(s0["first_dn_point_days"], i["first_dn_point_days"], 1e-12)
    _close(s0["deepest_t"], r33.hard_ops[0], 1e-12)
    assert (i["prep_r1_m_max"], i["prep_r1_m_top"]) == (16, 15)
    assert round(i["prep_r1_dn_point_yr"], 2) == 0.22          # 7 bins at eps_c 3e-3 (0.26 at 8 bins; was 2.3)
    # chapter: 'to a ~2.6 yr campaign at r = 1': ten dressed Delta-n points plus the 10-temperature scan (5.5 at 100 points)
    _close(i["prep_r1_campaign_serial_yr"], 10 * i["prep_r1_dn_point_yr"] + i["nucleation_scan_serial_yr"], 1e-12)
    assert round(i["prep_r1_campaign_serial_yr"], 1) == 2.6
    assert i["prep_r02_m_top"] == 27
    # walls grow roughly as (1 + r)^2
    assert 3.5 < i["prep_r1_dn_wall_ratio"] < 5
    with pytest.raises(ValueError):
        m.prep_sensitivity(a, -0.5)


def test_dn_schedule_depth_never_rises_with_r(a):
    # verifier 2026-10-05: the old fixed-point loop cycled (33 -> 32 -> 33) for r near 0.007, 0.0175, 0.039, 0.054.
    # The downward scan gives a depth for every r, nonincreasing in r, and every reported circuit fits.
    prev = prev1 = 10 ** 6
    for k in range(121):
        r = 0.0005 * k
        s = m.dn_schedule(a, m.free_prep(a), r)
        s1 = m.dn_schedule(a, m.free_prep(a, int(a.label_register_first.lo)), r)
        for x in (s, s1):
            assert x["m_top"] % 2 == 1 and x["deepest"] <= 1e9
            assert x["m_top"] in (x["m_max"], x["m_max"] - 1)
        assert s["m_top"] <= prev and s1["m_top"] <= prev1
        prev, prev1 = s["m_top"], s1["m_top"]
    assert m.dn_schedule(a, m.free_prep(a), 0.0065)["m_top"] == 33
    assert [m.dn_schedule(a, m.free_prep(a), r)["m_top"] for r in (0.0072, 0.0075, 0.01)] == [33, 33, 33]   # 4-T AND: the drop moves to r ~ 0.0147
    assert [m.dn_schedule(a, m.free_prep(a), r)["m_top"] for r in (0.0147, 0.016, 0.02)] == [31, 31, 31]


def test_flag_contrast_in_wall_background(a, r33):
    # verifier 2026-10-05: U_vac prepares the wall-background vacuum; p0 0.60-0.65 for |y| phi <= 2 m_f, so the free
    # p0^-2 = 2.3 is a lower bound (up to 2.75). wall -> 0 reproduces the free k_y-sector value.
    i = r33.intermediates
    _close(m.flag_contrast(a, wall=1e-9)["p0"], i["flag_contrast_p0"], 1e-9)
    w = i["flag_contrast_p0_wall"]
    assert i["flag_contrast_p0"] > w[0.3] > w[0.5] > w[1.0]
    assert (round(w[1.0], 2), round(w[0.3], 2)) == (0.60, 0.65)
    assert round(i["query_factor_contrast_wall_max"], 2) == 2.75
    assert abs(m.flag_contrast(a, wall=0.5, dtheta=1.0)["delta"]) < 1e-12        # C' holds on the wall too


def test_g4_fault_bias_model(a, r33):
    # app05:91: 0.1 expected faults -> p_f = 0.095; scale 1 - p_f; shift <= p_f / (m p0) = 4e-3; bias below the
    # first result's 3.3e-4 needs p_f <= 6.8e-3, eps_l <~ 7e-12 per T; idle qubit-cycles 9.9e10 at 10 us
    i = r33.intermediates
    _close(i["fault_prob_per_circuit"], 1 - math.exp(-0.1), 1e-12)
    _close(i["fault_bias_worst_A_R"], i["fault_prob_per_circuit"] / (33 * i["flag_contrast_p0"]), 1e-12)
    assert sci(i["fault_bias_worst_A_R"], 0) == ("4", -3)
    _close(i["fault_prob_for_bias_below_first_sigma"], 31 * i["flag_contrast_p0"] * 1.6e-2 / 3, 1e-12)
    assert sci(i["epsilon_l_bias_first"], 0) == ("1", -10)      # bias budget at S_int 1.6e-2 (2e-10 at 2.14e-2; 7e-12 at 1e-3)
    assert sci(i["epsilon_l_bias_bin"], 0) == ("7", -11)      # eps_c 3e-3 (2e-11 at 1e-3)
    _close(i["idle_qubit_cycles_deepest"], 1000 * r33.hard_ops[0] * 1e-6 / 1e-5, 1e-12)
    assert sci(i["idle_qubit_cycles_deepest"]) == ("9.9", 10)
    assert round(i["idle_faults_at_box_epsilon_l"]) == 10
    assert sci(i["epsilon_l_with_idle"], 0) == ("1", -12)
    assert sci(i["epsilon_l_with_idle_first_bias"], 0) == ("1", -12)   # S_int 1.6e-2 (2e-12 at 2.14e-2; 7e-14 at 1e-3)
    assert i["null_control_query_factor"] == 4.0
    # null route costed (verifier 2026-10-05): first result ~5.5 yr, ~8.7 yr with the scan, past the horizon
    assert round(i["first_result_null_yr"], 2) == 0.12 and round(i["scan_plus_first_null_yr"], 2) == 0.38   # 0.11 at S_int 2.14e-2; 3.3 with the 100-point scan
    assert i["scan_plus_first_null_yr"] < i["horizon_yr"]
    tex = TEX.read_text()
    assert "7\\times 10^{-13}$ per location" not in tex and "7\\times 10^{-14}" not in tex   # OR2-R2-01 2026-11-15: the near-zero bound is no longer printed; G4 model redo pending
    box = tex.split("2033 target: wall scattering")[1].split("end{benchmarkbox}")[0]
    assert "idle qubit-cycle" not in box and "10^{-14}" not in box


def test_b5_filtered_bath_estimate(a, r33):
    # app05:99: ~beta of patch evolution per unit Lindblad time (arxiv_2311_09207): 25 sites x 10 steps x c_T;
    # >= 2V = 240 scalar jumps per sweep: 1.3e8 T, five nucleation circuits; about seven sweeps fit 1e9
    i = r33.intermediates
    _close(i["filtered_jump_t"], 25 * 10 * i["base_budget_c_t"], 1e-12)
    assert sci(i["filtered_jump_t"]) == ("5.5", 5)
    assert i["bath_jumps_min"] == 240 and sci(i["bath_sweep_t"]) == ("1.3", 8)
    assert round(i["bath_sweep_over_nucleation_circuit"]) == 5
    assert round(i["bath_sweeps_in_envelope"]) == 7
    assert a.gibbs_cost_model.prov is Provenance.CITED and a.lr_patch_radius.prov is Provenance.ASSUMED


def test_maximum_circuit_time(r28, r33):
    # records: 0.91 s per 2028 shot (20 steps, unreduced; 0.28 s with the assumed 3.3x); ~17 min for the 2033 deepest MLAE circuit
    assert round(r28.intermediates["shot_s"], 2) == 0.9
    assert round(r33.intermediates["deepest_circuit_s"] / 60) == 16          # 17 min at 7 T


def test_referee_text_hooks():
    import pathlib
    tex = (pathlib.Path(__file__).resolve().parents[3] / "applications" / "app05_baryogenesis.tex").read_text()
    assert r"${\gtrsim}\,9.9\times 10^{8}$ T at depth $33$" in tex              # G2 box headline
    assert r"Any dressing with $r>0.015$ forces a shallower schedule" in tex   # 0.007 at 7 T              # B3: bound at the priced schedule
    assert r"$p_0=0.66$" in tex                                                   # B2 flag contrast (box)
    assert "flavor-summed asymmetry vanishes" in tex                               # C'
    assert "unquantified" not in tex and "is not priced. We write $r$ for the full" not in tex
    assert r"$\gtrsim 1.3\times 10^{8}$ T" in tex                                  # B5
    assert r"cannot fake it" in tex or r"not mimic the first result" in tex       # OR2-R2-01 2026-11-15 (was the 7e-13 per-location bound)
    assert "break down for the fermions" not in tex                                 # B1
    assert "where no classical method is established" not in tex                    # B1
    assert "imprint a bubble profile" not in tex                                    # B2
    assert "476 Toffolis" not in tex                                                # B2 ancilla budget
    assert r"\beta/H = -T\,d\ln(\Gamma/V)/dT" in tex                           # B4 sign
    assert r"e^{-S_3(T)/T}" in tex and r"/\hbar}" not in tex                      # B4 convention
    assert "Maximum subroutine time & N/A" not in tex                               # editorial
    assert "only known method" not in tex                                           # B1


# --- ruling 2026-10-11: finite-volume saddle, bath mixing band, text hooks --------------------

def test_slab_saddle_reproduces_the_assumed_decrement(a, r33):
    # RECORD since card RV1118-8a rev 3 (2026-11-20): the nucleation circuits use the periodic lattice of
    # test_critical_bubble_point, and the second point's factor 2 is an assumption, no longer the slab's 0.499.
    # On 15 x 8 no critical bubble fits (its minimum S/T 21.9 > the wall pair's 10.6), the saddle is a wall pair
    # wrapping L_perp, and sigma = 1.32 m_phi^2 reproduces the decrement 2.5e-3 at t = 10/m_phi behind 1e4 shots.
    i = r33.intermediates
    assert a.sigma_over_mphi2.prov is Provenance.ASSUMED and a.latent_heat_ell.prov is Provenance.ASSUMED
    _close(i["slab_action_over_t_tc"], 2 * 1.32 * 4.0, 1e-12)
    assert i["slab_reproduces_assumed_decrement"] and i["slab_dominates"]
    _close(i["slab_decrement_tc"], i["nucleation_decrement_late"], 0.02)
    assert round(i["bubble_min_action_over_t_tc"], 1) == 21.9
    assert round(i["lambda_over_mphi_thin_wall"], 2) == 0.25
    # 0.9 T_c: S/T grows from 10.56 to 11.29 and the decrement halves, so that point costs 2x the shots
    _close(i["slab_action_over_t_0p9tc"], (10.56 - 0.1 * 4.0) / 0.9, 1e-12)
    assert round(i["slab_decrement_ratio_0p9tc_record"], 2) == 0.5
    assert i["decrement_ratio_0p9tc"] == a.nucl_second_point_decrement_ratio.lo == 0.5
    _close(i["nucleation_shots_per_time_0p9tc"], i["nucleation_shots_per_time"] / i["decrement_ratio_0p9tc"], 1e-12)
    # the knob moves the point: a stiffer wall (sigma 1.6) gives a decrement ~10x smaller
    stiff = m.slab_saddle(a, 1.0, 10.0, sigma=1.6)
    assert 8 < i["slab_decrement_tc"] / stiff["decrement"] < 10
    # the 2028 record: a vacuum bounce action of about 8 on 6^2
    assert round(r33.intermediates["slab_action_over_t_tc"]) == 11


def test_critical_bubble_point(a, r33):
    """Card RV1118-8a rev 3 (2026-11-20, bubble/critical_bubble.py): at a m_phi = 0.5 no 120-site lattice has a bubble
    saddle for any potential shape; on the periodic 12 x 10 lattice at a m_phi = 1 the critical bubble at alpha = 0.5
    is the saddle, and lambda = 0.0853 m_phi reproduces the assumed decrement at E_c/T = 13.9."""
    import json
    from pathlib import Path
    i = r33.intermediates
    j = json.loads((Path(__file__).resolve().parents[2] / "applications" / "ch08_baryogenesis" / "bubble"
                    / "bubble_results.json").read_text())
    # same register: 120 sites, so the nucleation T counts and the 1000 LQ do not move
    assert a.nucl_lz_sites.lo * a.nucl_lperp_sites.lo == a.lz_sites.lo * a.lperp_sites.lo == 120
    assert sci(i["nucleation_t_late_own_budget"]) == ("2.6", 7) and r33.lq == (1000, 1000)
    assert i["nucl_lattice_matches_register"]
    assert not m.model(replace(a, nucl_lz_sites=Stated(11, "test")), "2033").intermediates["nucl_lattice_matches_register"]
    # no bubble at a m_phi = 0.5 on the cylinder or on any periodic reshaping of it, at any alpha computed
    half = [r for r in j["lattice"] if r["a_mphi"] == 0.5 and r["nz"] * r["ny"] <= 144]
    assert len(half) == 40 and all(r["bubble"] is None for r in half)
    _close(j["l_star_min_over_m"], m.L_STAR_MIN_MPHI, 1e-5)
    assert round(m.L_STAR_MIN_MPHI, 1) == 5.6                               # text: 'above $5.6/m_\phi$'
    assert not i["bubble_fits_cylinder"] and i["bubble_fits_nucleation_lattice"]
    _close(i["cylinder_over_l_star_min"], 4.0 / m.L_STAR_MIN_MPHI, 1e-12)
    # with the 15-site axis open, the cylinder's lowest saddle sits at an open end at half the stripe's energy
    cyl = [r for r in j["lattice"] if r["geometry"] == "15x8 cylinder" and r["a_mphi"] == 0.5]
    assert all(0.5 < r["edge"]["e"] / r["stripe"]["e"] < 0.6 for r in cyl)
    # the point: periodic 12 x 10, a m_phi = 1, alpha = 0.5
    rec = next(r for r in j["lattice"] if r["geometry"] == "12x10 torus" and r["a_mphi"] == 1.0 and r["alpha"] == 0.5)
    pt = next(p for p in j["points"] if p["a_mphi"] == 1.0 and p["alpha"] == 0.5)
    cont = next(c for c in j["continuum"] if c["alpha"] == 0.5)
    ref = next(r for r in j["reference"] if r["a_mphi"] == 1.0 and r["alpha"] == 0.5)
    assert round(rec["bubble"]["e"], 4) == a.nucl_bubble_energy.lo and round(cont["e_2d"], 4) == a.nucl_bubble_energy_continuum.lo
    assert a.nucl_bubble_energy.prov is Provenance.ASSUMED and a.nucl_lambda_over_mphi.prov is Provenance.ASSUMED
    assert rec["stripe"]["n_neg"] > 1 and rec["stripe"]["e"] > rec["bubble"]["e"]      # the stripe is not the saddle here
    assert round(i["bubble_energy_over_continuum"], 3) == 0.936                # 6% below the continuum droplet (not printed)
    assert abs(ref["finite_volume"]) < 0.005 and round(ref["discretization"], 2) == -0.06
    assert (rec["bubble"]["extent_z_sites"], rec["bubble"]["extent_y_sites"]) == (4, 4)   # text: 'four sites wide'
    assert round(pt["diameter_half_sites"], 1) == 3.5 and round(pt["diameter_10pct_sites"]) == 7
    assert rec["bubble"]["chi_far_over_max"] < 0.05 and pt["pn_barrier_over_t"] < 0.02
    # the coupling: lambda tuned to the decrement, as sigma was for the slab
    assert round(pt["lambda_over_m"], 4) == a.nucl_lambda_over_mphi.lo == 0.0853          # text: '0.085'
    assert round(i["bubble_action_over_t"], 1) == 13.9 and i["bubble_reproduces_assumed_decrement"]   # text: 'S_2/T approx 14'
    _close(i["bubble_decrement"], i["nucleation_decrement_late"], 0.01)
    assert round(i["bubble_cubic_over_mphi32"], 2) == 0.29
    assert round(i["bubble_shots_factor_10pct"], 1) == 3.6                    # text: 'about $3.6$-fold'
    _close(m.bubble_saddle(a, 10.0, lam=0.0853 / 1.1)["action_over_t"], 1.1 * i["bubble_action_over_t"], 1e-12)
    # thermal activation, Trotter step and field range at the point (script estimates)
    assert pt["t_crossover_over_m"] < 0.2 and round(i["nucl_omega_max_dt"], 2) == 0.3
    assert round(pt["n_sigma_bubble"], 1) == 4.9 and round(pt["n_sigma_true_vacuum"], 1) == 3.3
    assert round(j["current_point"]["n_sigma_true_vacuum"], 1) == 5.7
    # bubbles are saddles on this lattice up to alpha = 0.8
    tor = {r["alpha"]: r["bubble"] for r in j["lattice"] if r["geometry"] == "12x10 torus" and r["a_mphi"] == 1.0}
    assert all(tor[al] is not None for al in (0.0, 0.2, 0.4, 0.5, 0.6, 0.7, 0.8)) and tor[0.9] is None
    # 2028 record: on 6^2 at a m_phi = 0.5 (3/m_phi a side) the vacuum-decay path is spatially uniform
    v0 = next(v for v in j["vacuum_2028"] if v["alpha"] == 0.0)
    assert v0["l_localized_exists"] > 3.0 and round(v0["L3"]["uniform"], 1) == 4.8 and round(v0["s_o3"], 1) == 19.4


def test_nucleation_circuit_with_dissipator_is_the_upper_end(r33):
    # RV1118-8b: one dissipative step (a sweep over the 240 scalar jumps, 1.33e8 T) in each of the 100 Trotter steps;
    # RV1118-8b-mark: it is the upper end of the 2033 band, so the Table 1.1 cell reads '>~1e10' and is marked 'no'
    i = r33.intermediates
    _close(i["nucleation_t_with_dissipator"], i["nucleation_t_late_own_budget"] + 100 * i["bath_sweep_t"], 1e-12)
    assert sci(i["nucleation_t_with_dissipator"]) == ("1.3", 10)       # note under the 2033 target: '>~1.3e10 T'
    assert r33.hard_ops == (i["deepest_mlae_circuit_t"], i["nucleation_t_with_dissipator"])
    assert 10 <= r33.hard_ops[1] / 1e9 < 44


def test_bath_mixing_band_is_words_only(a, r33):
    # heuristic 3-20 sweeps (tau = xi^z ~ 4 sweeps; warm start 2-3 tau, cold start to 1% 7-21); at any value the
    # Gibbs preparation (1.3e8 T per sweep) dominates the 2.7e7-T nucleation circuit. Nothing printed is priced on it.
    i = r33.intermediates
    assert a.bath_mixing_sweeps.prov is Provenance.ASSUMED and i["bath_mixing_sweeps"] == (3.0, 20.0)
    assert i["bath_prep_dominates_nucleation_shot"]
    lo, hi = i["nucleation_shot_t_with_prep_band"]
    assert sci(lo) == ("4.2", 8) and sci(hi) == ("2.7", 9)       # omission sentence: '0.4-2.7e9 T'
    assert not i["bath_mixing_sensitivity"]["central"]["fits_envelope"]   # 8 sweeps: 1.1e9 > 1e9
    assert i["bath_mixing_sensitivity"]["lo"]["fits_envelope"]
    s_lo, s_hi = i["nucleation_scan_yr_with_prep_band"]
    assert round(s_lo, 1) == 7.7 and round(s_hi) == 50           # '7.7--50 yr' (7.8 at 7 T) (78-500 with the 100-point scan)
    assert s_lo > i["horizon_yr"]                                # the scan with the preparation still misses the window
    f_lo, f_hi = i["first_result_yr_with_prep_band"]
    assert round(f_lo, 1) == 2.3 and round(f_hi) == 15                           # box '2.3--15 yr' (2.35 -> 2.348 with the second nucleation point at exactly half the decrement, RV1118-8a rev 3; was '2.4')
    # the printed walls do not carry the preparation
    assert r33.hard_ops[0] < 1e9 and round(i["nucleation_point_days"]) == 12
    with pytest.raises(ValueError):
        m.Assumptions(bath_mixing_sweeps_central=Stated(30, "test"))


def test_ruling_2026_10_11_text_hooks():
    if not TEX.exists():
        pytest.skip("chapter .tex not on disk")
    tex = TEX.read_text()
    box28 = tex.split("2028 benchmark: pure-scalar")[1].split("end{benchmarkbox}")[0]
    assert r"Per-shot T & ${\gtrsim}\,9.0\times 10^{5}$ \\" in box28 and r"($10$ and $20$ steps)" in box28   # RV1118-8d
    assert "3.3" not in box28 and "reduction" not in box28
    assert r"$1.8\times 10^{4}$ at each of two times" in box28 and r"$\lesssim 1\times 10^{-7}$" in box28
    assert r"$\sim 6.7$ h per parameter point \\" in box28
    assert r"$2.9\times 10^{4}$--$3.1\times 10^{4}$ ($F^*=29$--$31$)" in box28       # card R4-ch08-N02-F, 2026-12-22
    assert r"would bring the 2028 benchmark to $2.7\times 10^{5}$ T" in tex and r"$96\%$ of $c_{\rm site}$" in tex
    assert "the 2028 benchmark takes $20$ steps" in tex
    assert r"$5.4\times 10^{4}$ queries over the $N_{\rm bin}=7$ bins" in tex and r"on a $10$-temperature scan; $A_R$ to $\pm 3\times 10^{-3}$ in $7$ $k_z$ bins ($k_y{=}0$) at each" in tex   # RN-P2-05 2026-11-14: bins labelled k_z at k_y=0
    assert "$10$ temperatures, all at $\\Delta\\theta_C=0.1$" in tex and "100$-point" not in tex and "$(T,\\Delta\\theta_C)$ scan" not in tex   # card RF3-ch8-M3, 2026-11-12
    # retired 2026-11-13: sentence cut in the accepted cut pass (CUT3) -- "to a $\sim 2.6$~yr campaign at $r=1$ ($m_{\max}=16$)"
    assert r"$\Delta n$ wall times grow roughly as $(1+r)^2$" in tex and "5.5$~yr" not in tex
    assert r"nucleation scan and first result ${\gtrsim}\,0.36$ yr; campaign ${\gtrsim}\,0.84$ yr, all without Gibbs preparation" in tex and r"scan ${\gtrsim}\,7.7$--$50$ yr" in tex and "$78$--$500$" not in tex and "3.8$ yr" not in tex and "$70$ yr" not in tex and "$14$ times" not in tex
    assert r"$S_{\rm int}=1.6\times 10^{-2}$ on the 15-site axis at $t_{\max}$" in tex and r"$2.6\times 10^{3}$ queries" in tex
    # card RV1118-8a rev 3 (2026-11-20): the nucleation circuits moved to a lattice that holds a critical bubble
    assert r"\lambda\approx 0.085\,m_\phi" in tex and r"periodic $12\times 10$ lattice at $a m_\phi=1$" in tex
    assert r"above $5.6/m_\phi$" in tex and r"$S_2/T\approx 14$" in tex and r"about $3.6$-fold" in tex
    assert "stays finite at $T_c$" not in tex and r"\sigma\approx 1.3" not in tex and "that of this coarse lattice" in tex
    assert r"nucleation on periodic $12\times 10$, $a m_\phi{=}1$" in tex and r"$\Gamma/V$ to 20\% at two supercooled points" in tex
    assert r"($6\times 10^{4}$ at the second point) at two times per point" in tex
    assert r"first result ${\gtrsim}\,2.3$--$15$ yr" in tex and "at two supercooled points, with exponential decay assumed" in tex
    assert "$3$--$20$ sweeps" in tex and "the mixing time is unknown" not in tex


def test_readout_study_supports_s_int_and_p0():
    """Referee follow-up F2 (2026-11-11, sint/window_study.py): far-end returns are < 2% of the first-result signal at
    t_max, the signal equals the model's s_int, and the exact many-body flag efficiency at the readout times is within
    3% of the model's free-vacuum p0."""
    import json
    from pathlib import Path
    from estimates import ch08_baryogenesis as m
    a = m.Assumptions()
    s = json.loads((Path(__file__).resolve().parents[2] / "applications" / "ch08_baryogenesis" / "sint" / "window_study.json").read_text())["summary"]["Tc"]
    assert abs(s["return_part_tmax"]) < 0.02 * s["S15_tmax"]
    assert round(s["S15_tmax"], 3) == a.s_int.lo
    p0 = m.flag_contrast(a)["p0"]
    for key in ("p_eff_first", "p_eff_campaign"):
        assert abs(s[key] / p0 - 1) < 0.03


# --- ruling 2026-12-19, after the explicit circuit (circuits/ch08_scalar_bubble, R1 to R5) ----------------------
# No earlier pin of this file moved: the register stays 174 and the three T counts stay 909,451.66, 194,392.39 and
# 972,343.21. The tests below pin what the ruling added, and compare the model with the explicit circuit's
# counts.json line item by line item when the circuits folder is beside the package. The family-row ruling of the
# same day replaced the N_phi = 4 row (194,392.39 T, now a superseded record) by N_phi = 8 (479,448.88 T).

CIRCUIT = __import__("pathlib").Path(m.__file__).resolve().parents[1] / "circuits" / "ch08_scalar_bubble"
CIRCUIT_INSTANCES = {      # counts.json name -> (V, steps, N_phi, INSTANCE_ROWS label or None for a record)
    "bubble_6x6_nphi16": ("v_2028", "n_trot_2028", "n_phi", r"scalar bubble $6^2$"),
    "family_8x8_nphi8": ("v_family", "n_trot_family", "n_phi_family", r"family $8^2$, $N_\phi{=}8$"),
    "family_8x8_nphi4": ("v_family", "n_trot_family", "n_phi_small", None),       # superseded 2026-12-19
    "family_8x8_nphi16": ("v_family", "n_trot_family", "n_phi", r"family $8^2$, $N_\phi{=}16$"),
}


def _model_row(a, r28, name):
    """(lq pair, t pair) of the model for a circuit instance: its INSTANCE_ROWS row, or for the superseded N_phi = 4
    family row its recorded intermediates."""
    label = CIRCUIT_INSTANCES[name][3]
    if label is None:
        i = r28.intermediates
        return (i["superseded_family_8x8_nphi4_lq"],) * 2, (i["superseded_family_8x8_nphi4_t_raw"],) * 2
    rows = {lbl: (lq, t) for lbl, lq, t, _ in m.INSTANCE_ROWS(a, "2028", r28)}
    return rows[label]


def _circuit_json(name):
    f = CIRCUIT / name
    if not f.is_file():
        pytest.skip("circuits/ not beside the package (paper-tree layout)")
    return __import__("json").loads(f.read_text())


def test_ruling_2026_12_19_second_order_field_basis_form(a, r28):
    """R1 and R2: the 2028 circuits are (K V)^(n-1) K V^(1/2) under one stated assumption, a field-basis readout.
    The counts are those of n steps, so no headline moves."""
    i = r28.intermediates
    f = a.trotter_form_2028
    assert f.value == "second_order_field_basis" and f.prov is Provenance.STATED and "2026-12-19" in f.src
    assert "(K V)^(n-1) K V^(1/2)" in f.note and "readout is in the field basis" in f.note
    assert "last centering layer" in f.note and "Was first order" in f.note
    assert i["trotter_form"] == f.value and i["trotter_order"] == 2 and i["readout_basis_assumed"] == "field"
    # the headline is the count of 20 steps U_K U_V, as before the ruling
    assert r28.lq == (174, 174)
    _close(r28.hard_ops[0], 896491.6611215536, 1e-12)                  # 909,451.66 at 7 T per Toffoli
    _close(r28.hard_ops[0], i["c_t"] * 36 * 20, 1e-12)
    # the centering layer as its own gates: S on the top qubit, T on the next, rotations below
    assert [m.last_centering_counts(n) for n in (1, 2, 3, 4)] == [(0, 0), (0, 1), (1, 1), (2, 1)]
    assert (i["last_centering_rot"], i["last_centering_t"]) == (72, 36)
    # record: the first-order circuit of before the ruling kept the last centering layer (911,117 T)
    assert i["n_rot_with_last_centering_layer"] == 39600 + 72
    _close(i["t_with_last_centering_layer"], 898157.21, 1e-8)
    t_rot = m.t_per_rotation(m.eps_rot_for(39672, 1e-2), "rus")
    _close(i["t_with_last_centering_layer"], 39672 * t_rot + 33120 + 36, 1e-12)
    assert round(i["t_with_last_centering_layer_over_headline"], 4) == 1.0019
    _close(i["superseded_family_8x8_nphi4_t_with_last_centering_layer"], i["superseded_family_8x8_nphi4_t_raw"] + 64,
           1e-12)                                                                                     # 64 T gates
    _close(i["family_8x8_nphi8_t_with_last_centering_layer"], 476320.98, 1e-8)       # 64 rotations and 64 T gates
    _close(i["family_8x8_nphi16_t_with_last_centering_layer"], 961487.11, 1e-8)
    # a readout outside the field basis needs one more diagonal layer and the last centering layer (model call only)
    assert i["half_diagonal_layer_rot"] == 36 * (15 + 32) == 1692
    t_rot = m.t_per_rotation(m.eps_rot_for(39600 + 1692 + 72, 1e-2), "rus")
    _close(i["t_second_order_any_readout"], (39600 + 1692 + 72) * t_rot + 33120 + 36, 1e-12)
    assert round(i["t_second_order_any_readout_over_headline"], 3) == 1.045
    assert any("second-order field-basis product" in n and "field basis" in n for n in r28.notes)
    row = m.INSTANCE_ROWS(a, "2028", r28)[0]
    assert "ruling 2026-12-19" in row[3]["note"] and row[2] == r28.hard_ops


def test_ruling_2026_12_19_workspace_is_fourier_transform_workspace(a, r28):
    """R3: the 30 ancillas are the AND ancillas of the QFTs. The count stays 30 and the register 174. The circuit's
    own depths are records. The ruling kept the T-depth input. Card R4-ch08-N02-F (2026-12-22) reversed that: the
    input is now the re-derived range, which holds the circuit's two rotation-layer depths."""
    i = r28.intermediates
    n = a.n_anc_2028
    assert n.value == 30 and n.prov is Provenance.STATED
    assert n.note.startswith("30 ancillas: Fourier-transform workspace") and "AND ancillas" in n.note
    assert "was '~30 ancilla: Trotter control, basin projector'" in n.note        # the superseded label, kept
    assert i["n_anc"] == 30 and i["lq"] == 174 == i["system_qubits"] + 30
    assert (i["lq_one_ancilla"], i["lq_one_ancilla_per_site"]) == (145, 180)
    # the depth input: the re-derived range since card R4-ch08-N02-F (2026-12-22). Was the factory.json input
    # (5.4e3, 7.0e3) at 12 steps, 29,700-38,500 scaled, which this ruling had kept
    assert a.t_depth_2028.value == (28779.06, 30929.25) and a.t_depth_2028_ref_steps.value == 20
    _close(i["t_depth_scaled"][0], 28779.06, 1e-12)
    _close(i["t_depth_scaled"][1], 30929.25, 1e-12)
    assert i["t_depth_per_shot"] == i["t_depth_scaled"]
    assert i["t_depth_scaled"][0] <= i["t_depth_circuit"][0] <= i["t_depth_circuit"][1] <= i["t_depth_scaled"][1]
    # the circuit's depths: records with a source, used by no wall
    for f in (a.t_depth_circuit_unlimited_2028, a.rotation_layers_circuit_2028):
        assert f.prov is Provenance.ASSUMED and f.src == "circuits/ch08_scalar_bubble/counts.json"
        assert "RECORD, not used by any wall" in f.note
    assert a.rotation_layers_circuit_2028.value == (1322, 1369)
    _close(i["t_depth_circuit"][0], 1322 * i["t_per_rotation"], 1e-12)       # 28,823 with 30 rotations in flight
    _close(i["t_depth_circuit"][1], 1369 * i["t_per_rotation"], 1e-12)       # 29,847 with 29
    assert [round(x) for x in i["t_depth_circuit"]] == [28823, 29847]
    # repinned by card R4-ch08-N02-F (2026-12-22): were [0.970, 1.005] and [0.563, 0.435] at the old input
    assert [round(x, 3) for x in i["t_depth_circuit_over_input_low"]] == [1.002, 1.037]
    assert [round(x, 3) for x in i["t_depth_circuit_unlimited_over_input"]] == [0.582, 0.541]
    moved = replace(a, rotation_layers_circuit_2028=m.Assumed((2000, 3000)), t_depth_circuit_unlimited_2028=m.Assumed(5e4))
    r = m.model(moved, "2028")
    assert r.wall_time_s == r28.wall_time_s and r.hard_ops == r28.hard_ops and r.lq == r28.lq
    assert r.intermediates["f_star"] == i["f_star"] and r.intermediates["floor_wall_s"] == i["floor_wall_s"]
    # against the explicit circuit
    c = _circuit_json("counts.json")
    inst = c["instances"]["bubble_6x6_nphi16"]
    head = inst["variants"][c["headline"]["variant"]]
    assert head["logical_qubits"] == 174 and head["workspace_qubits"] == 30
    _close(head["t_depth"], float(a.t_depth_circuit_unlimited_2028.lo), 1e-6)
    assert head["rotation_layers"] == 740
    assert (head["rotation_layers_width_capped"]["30"], head["rotation_layers_width_capped"]["29"]) == (1322, 1369)
    _close(head["t_depth_width_capped_estimate"]["30"], i["t_depth_circuit"][0], 1e-12)
    _close(head["t_depth_width_capped_estimate"]["29"], i["t_depth_circuit"][1], 1e-12)
    sweep = inst["workspace_sweep"]
    assert sweep["1"]["logical_qubits"] == i["lq_one_ancilla"] and sweep["36"]["logical_qubits"] == i["lq_one_ancilla_per_site"]
    for w in sweep.values():                                 # the workspace changes the depth and no count
        _close(w["t_total"], r28.hard_ops[0], 1e-12)


def test_ruling_2026_12_19_nphi4_row_is_a_gate_count_only(a, r28):
    """R4: the N_phi = 4 family row is a gate count only. Superseded the same day by N_phi = 8: its numbers are kept
    as superseded_family_8x8_nphi4_* records and the row left INSTANCE_ROWS."""
    i = r28.intermediates
    rows = {label: (lq, t, extra) for label, lq, t, extra in m.INSTANCE_ROWS(a, "2028", r28)}
    assert r"family $8^2$, $N_\phi{=}4$" not in rows
    assert not [k for k in i if k.startswith("family_8x8_nphi4")]
    assert i["superseded_family_8x8_nphi4_lq"] == 158
    _close(i["superseded_family_8x8_nphi4_t_raw"], 194392.3892884973, 1e-12)
    assert "superseded 2026-12-19" in i["superseded_family_8x8_nphi4_note"]
    assert "61% first-gap error" in i["superseded_family_8x8_nphi4_note"]
    assert "Gate count only" not in rows[r"family $8^2$, $N_\phi{=}16$"][2]["note"]
    assert i["superseded_family_8x8_nphi4_gate_count_only"] is True
    assert (i["superseded_family_8x8_nphi4_grid_spacing"], i["superseded_family_8x8_nphi4_site_width"]) == (1.58, 0.53)
    assert round(i["superseded_family_8x8_nphi4_grid_spacing_over_site_width"], 1) == 3.0
    assert i["superseded_family_8x8_nphi4_first_gap_error"] == 0.61
    # no Toffoli at two qubits per site, so the circuit uses no ancilla: 128 qubits against the row's 158
    assert i["superseded_family_8x8_nphi4_n_toffoli"] == 0 and i["superseded_family_8x8_nphi4_system_qubits"] == 128
    assert i["superseded_family_8x8_nphi4_lq"] - i["superseded_family_8x8_nphi4_system_qubits"] == int(a.n_anc_2028.lo)
    for f in (a.family_nphi4_grid_spacing, a.family_nphi4_site_width, a.family_nphi4_first_gap_error):
        assert f.prov is Provenance.ASSUMED and f.src.startswith("circuits/ch08_scalar_bubble/")
        assert f.note.startswith("SUPERSEDED 2026-12-19")
    # against the explicit circuit and its independent check
    d = _circuit_json("counts.json")["instances"]["family_8x8_nphi4"]["digitization"]
    assert round(d["dphi"], 2) == a.family_nphi4_grid_spacing.value
    assert round(d["sigma_phi"], 2) == a.family_nphi4_site_width.value
    osc = _circuit_json("independent_check.json")["physics"]["oscillator_family_8x8_nphi4"]
    assert round(-osc["relative_error_of_first_gap"], 2) == a.family_nphi4_first_gap_error.value
    fine = _circuit_json("independent_check.json")["physics"]["oscillator_bubble_6x6_nphi16"]
    assert abs(fine["relative_error_of_first_gap"]) < 1e-4            # N_phi = 16 resolves the same oscillator


def test_family_row_ruling_2026_12_19_nphi8(a, r28):
    """The family row at N_phi = 8 (3 qubits per site, 12 steps): 192 field qubits + 30 = 222 LQ, inside the DOE
    2028 range. Grid spacing 0.96 against a site width of 0.53, first oscillator gap 8.6% low."""
    i = r28.intermediates
    n = a.n_phi_family
    assert n.value == 8 and n.prov is Provenance.STATED and "2026-12-19" in n.src
    assert a.n_phi_small.value == 4 and "interim" in a.n_phi_small.note        # the interim row keeps N_phi = 4
    rows = {label: (lq, t, extra) for label, lq, t, extra in m.INSTANCE_ROWS(a, "2028", r28)}
    lq, t, extra = rows[r"family $8^2$, $N_\phi{=}8$"]
    assert lq == (222, 222) and m.qubits_per_site(8, 0) == 3
    assert i["family_8x8_nphi8_system_qubits"] == 64 * 3 == 192
    assert i["family_8x8_nphi8_lq"] - i["family_8x8_nphi8_system_qubits"] == int(a.n_anc_2028.lo)
    assert m.RFI_LQ_2028[0] <= i["family_8x8_nphi8_lq"] <= m.RFI_LQ_2028[1]
    p = m.price_instance(a, 64, 12, 8, 0, 2)
    assert (p["n_rot_site_step"], p["t_exact_scalar"]) == (28, 22.0)              # 7 + 18 + 3 rotations, 2 x 11 T
    assert p["n_rot_shot"] == 28 * 768 == 21504
    _close(t[0], p["t_raw"], 1e-12)
    _close(t[0], 474840.8794845013, 1e-12)                                    # 479,448.88 at 7 T
    _close(i["family_8x8_nphi8_c_t"], 618.28, 1e-5)
    assert i["family_8x8_nphi8_n_toffoli"] == 2 * 1 * 768 == 1536            # one controlled-T per QFT at n_q = 3
    assert "ruling 2026-12-19" in extra["note"] and "8.6%" in extra["note"] and "61%" in extra["note"]
    assert (i["family_8x8_nphi8_grid_spacing"], i["family_8x8_nphi8_site_width"]) == (0.96, 0.53)
    assert round(i["family_8x8_nphi8_grid_spacing_over_site_width"], 1) == 1.8
    assert i["family_8x8_nphi8_first_gap_error"] == 0.086
    for f in (a.family_nphi8_grid_spacing, a.family_nphi8_site_width, a.family_nphi8_first_gap_error):
        assert f.prov is Provenance.ASSUMED and f.src.startswith("circuits/ch08_scalar_bubble/")
    # against the explicit circuit and its independent check
    d = _circuit_json("counts.json")["instances"]["family_8x8_nphi8"]["digitization"]
    assert round(d["dphi"], 2) == a.family_nphi8_grid_spacing.value
    assert round(d["sigma_phi"], 2) == a.family_nphi8_site_width.value
    assert round(d["dphi"] / d["sigma_phi"], 1) == 1.8
    osc = _circuit_json("independent_check.json")["physics"]["oscillator_family_8x8_nphi8"]
    assert round(-osc["relative_error_of_first_gap"], 3) == a.family_nphi8_first_gap_error.value


def test_ruling_2026_12_19_conventions_kept(a, r28):
    """R5 (2026-12-19) kept measured uncompute of the controlled phases as the model's convention. The 4-T AND
    ruling of 2026-12-20 replaced its 7 T per Toffoli: each AND is 4 T, the S_0 reflection stays at 7 T."""
    i = r28.intermediates
    assert a.toffoli_convention.value == "and" and m.toffoli_t(1, a.toffoli_convention.value) == 4
    assert "2026-12-20" in a.toffoli_convention.src and "arxiv_1709_06648" in a.toffoli_convention.note
    assert a.s0_toffoli_convention.value == "textbook" and "clean ancillas" in a.s0_toffoli_convention.note
    assert "model's convention" in m.qft_cost.__doc__ and "uncomputed by measurement (0 T)" in m.qft_cost.__doc__
    assert [m.qft_toffolis(n) for n in (1, 2, 3, 4, 5)] == [0, 0, 1, 3, 6]
    assert m.qft_cost(4, 4.0) == (1, 3 * 3 + 2 * 5 + 1 * 4)              # one AND per controlled phase at k >= 2
    assert i["n_toffoli"] == 2 * 3 * 720 == 4320
    assert i["n_t_exact"] == 33120 and i["n_t_gates"] == 33120 - 4 * 4320 == 15840
    # a unitary uncompute is a second AND per controlled phase
    _close(i["t_unitary_uncompute"], r28.hard_ops[0] + 4 * 4320, 1e-12)
    assert round(i["t_unitary_uncompute"]) == 913772 and round(i["t_unitary_uncompute_over_headline"], 3) == 1.019


@pytest.mark.parametrize("name", list(CIRCUIT_INSTANCES))
def test_model_equals_the_explicit_circuit_line_item_by_line_item(a, r28, name):
    """Ruling 2026-12-19: with the last centering layer omitted the headline circuit and the model agree on every
    line item. The circuit side is the gate walk recorded in circuits/ch08_scalar_bubble/counts.json, the model
    side is computed here. One item differs and is not forced: the superseded N_phi = 4 circuit uses no ancilla."""
    c = _circuit_json("counts.json")
    assert c["headline"]["variant"] == "measure_second_order_readout_dropped"
    assert (c["headline"]["cphase"], c["headline"]["boundary"], c["headline"]["product"]) == \
        ("measure", "readout_dropped", "second_order")
    inst = c["instances"][name]
    w = inst["variants"][c["headline"]["variant"]]
    v_key, steps_key, n_phi_key, label = CIRCUIT_INSTANCES[name]
    v, steps, n_phi = (int(getattr(a, k).lo) for k in (v_key, steps_key, n_phi_key))
    assert (inst["n_steps"], inst["n_phi"], math.prod(inst["dims"])) == (steps, n_phi, v)
    p = m.price_instance(a, v, steps, n_phi, 0, 2)
    ss, n_q = p["site_steps"], p["n_q"]
    b = w["blocks"]
    assert set(b) == {"onsite", "link", "pi2", "qft", "qft_inv"}          # no centering layer of its own
    # rotations term by term
    assert b["onsite"]["n_rot"] == p["rot_by_term"]["scalar_onsite_polynomial"] * ss
    assert b["link"]["n_rot"] == p["rot_by_term"]["scalar_gradient_links"] * ss
    assert b["pi2"]["n_rot"] == p["rot_by_term"]["scalar_kinetic_pi2_zz"] * ss
    assert b["qft"]["n_rot"] + b["qft_inv"]["n_rot"] == p["rot_by_term"]["scalar_qft_controlled_phase"] * ss
    assert all(b[k]["n_toffoli"] == 0 and b[k]["n_t_fixed"] == 0 for k in ("onsite", "link", "pi2"))
    # Toffolis and T gates of the Fourier transforms
    assert w["n_toffoli"] == b["qft"]["n_toffoli"] + b["qft_inv"]["n_toffoli"] == 2 * m.qft_toffolis(n_q) * ss
    assert 4 * w["n_toffoli"] + w["n_t_fixed"] == p["t_exact_scalar"] * ss
    # totals
    assert w["n_rot"] == p["n_rot_shot"]
    _close(w["eps_rot"], p["eps_rot"], 1e-12)
    _close(w["c_rot"], p["t_rot"], 1e-12)
    _close(w["t_per_site_step"], p["c_t"], 1e-12)
    _close(w["t_total"], p["t_raw"], 1e-12)
    _close(w["t_total"], 4 * w["n_toffoli"] + w["n_t_fixed"] + w["n_rot"] * p["t_rot"], 1e-12)
    row_lq, row_t = _model_row(a, r28, name)
    _close(w["t_total"], row_t[0], 1e-12)
    assert w["data_qubits"] == v * m.qubits_per_site(n_phi, 0)
    if name == "family_8x8_nphi4":
        assert w["logical_qubits"] == 128 and row_lq == (158, 158)
        assert w["line_items_differing_from_model"] == ["logical qubits"]
    else:
        assert (w["logical_qubits"],) * 2 == row_lq
        assert w["line_items_differing_from_model"] == []
    # the variants the ruling did not adopt, against the model's records
    i = r28.intermediates
    keep = {"bubble_6x6_nphi16": i["t_with_last_centering_layer"],
            "family_8x8_nphi8": i["family_8x8_nphi8_t_with_last_centering_layer"],
            "family_8x8_nphi4": i["superseded_family_8x8_nphi4_t_with_last_centering_layer"],
            "family_8x8_nphi16": i["family_8x8_nphi16_t_with_last_centering_layer"]}[name]
    first = inst["variants"]["measure_exact"]                  # the first-order circuit of before the ruling
    assert (first["product"], first["boundary"]) == ("first_order", "exact")
    _close(first["t_total"], keep, 1e-12)
    _close(inst["variants"]["measure_second_order_exact"]["t_total"], keep, 1e-12)
    rot, t = m.last_centering_counts(n_q)
    assert (first["blocks"]["centering_out"]["n_rot"], first["blocks"]["centering_out"]["n_t_fixed"]) == (v * rot, v * t)
    unitary = inst["variants"].get("toffoli_second_order_readout_dropped")
    if unitary is None:                                        # no Toffoli at N_phi = 4, so no unitary variant
        assert name == "family_8x8_nphi4" and w["n_toffoli"] == 0
    else:
        assert unitary["n_toffoli"] == 2 * w["n_toffoli"] and unitary["n_rot"] == w["n_rot"]
        _close(unitary["t_total"], p["t_raw"] + 4 * w["n_toffoli"], 1e-12)
    if name == "bubble_6x6_nphi16":
        _close(unitary["t_total"], i["t_unitary_uncompute"], 1e-12)
        early = inst["early_time_circuit"]
        assert early["n_steps"] == i["slope_early_steps"] == 10
        _close(early[c["headline"]["variant"]]["t_total"], i["slope_t_early"], 1e-12)
        _close(early["campaign_seconds"]["circuit"], r28.wall_time_s[0], 1e-12)



def test_ruling_2026_12_20_measurement_time_couplings_boundary(a, r28):
    """Ruling of 2026-12-20. (1) The 4,320 measured uncomputes take one reaction time per layer. The circuit has
    240 layers in sequence, the reaction depth is the T-depth plus 240, N_T / D_R is still above 10, and the wall
    stays 6.7 h (6.8 at 7 T). The printed F* stays N_T / D_T. (2) The couplings are stand-ins and the counts do not depend on
    them. (3) The lattice is periodic. The chapter states (2) and (3) in the Setup row."""
    from estimates import common as c
    i = r28.intermediates
    assert a.meas_layer_s.value == c.MEAS_LAYER_TIME_S == c.REACTION_TIME_S
    assert a.meas_layer_s.prov is Provenance.ASSUMED and "2026-12-20" in a.meas_layer_s.src
    assert i["n_mid_circuit_measurements"] == i["n_toffoli"] == 4320
    assert i["family_8x8_nphi8_n_mid_circuit_measurements"] == 1536
    assert i["meas_layers"] == 240 and i["meas_layers_early"] == 120 and i["family_8x8_nphi8_meas_layers"] == 72
    _close(i["reaction_depth_per_shot"][0], i["t_depth_per_shot"][0] + 240, 1e-12)
    _close(i["reaction_depth_per_shot"][1], i["t_depth_per_shot"][1] + 240, 1e-12)
    # repinned by card R4-ch08-N02-F (2026-12-22): were (23.1, 29.9) and (23, 30) at the old T-depth input
    assert tuple(round(x, 1) for x in i["f_star_reaction"]) == (28.8, 30.9)
    assert [round(x, 2) for x in i["reaction_depth_per_shot"]] == [29019.06, 31169.25]   # the QAC record reads the upper end
    assert (round(i["f_star"][0]), round(i["f_star"][1])) == (29, 31)          # printed F*, N_T / D_T
    assert min(i["f_star_reaction"]) > 10
    _close(i["slope_wall_min_with_measurement_layers"], i["slope_wall_min"], 1e-12)
    _close(r28.wall_time_s[0], i["slope_wall_min"] * 60, 1e-12)
    assert i["alpha_stand_in"] == 0.5 and i["lambda_over_mphi_stand_in"] == 0.194
    assert a.links_per_site.lo == 2
    cj = _circuit_json("counts.json")
    head = cj["instances"]["bubble_6x6_nphi16"]["variants"]["measure_second_order_readout_dropped"]
    assert head["n_measure"] == 4320 and head["measurement_layers"] == a.meas_layers_circuit_2028.value
    assert abs(head["reaction_depth"] - head["t_depth"] - 240) < 1e-6
    fam = cj["instances"]["family_8x8_nphi8"]["variants"]["measure_second_order_readout_dropped"]
    assert fam["n_measure"] == 1536 and fam["measurement_layers"] == a.meas_layers_family_2028.value
    assert (cj["stand_ins"]["alpha"], cj["stand_ins"]["lam_over_mphi"]) == (a.alpha_stand_in_2028.value,
                                                                          a.lambda_stand_in_2028.value)


def test_ruling_2026_12_20_text():
    if not TEX.exists():
        pytest.skip("chapter .tex not on disk")
    box28 = TEX.read_text().split("2028 benchmark: pure-scalar")[1].split("end{benchmarkbox}")[0]
    assert (r"periodic $6^2$ 2+1D lattice, $am_\phi{=}0.5$, stand-in couplings $\lambda m_\phi^2/2g^2{=}0.5$, "
            r"$\lambda{=}0.194\,m_\phi$ (counts independent of them)") in box28
    assert "uniform-path Euclidean action and the explicit circuit" in box28


# --- records of 2026-12-21 (referee cards R4-ch08-N02 to N06, each accepted as "keep, record the source") ----------
# No exported number moved. The audit files behind the T-depths (factory.json, shot_audit.json) and the scratch file
# behind the mixing band (ch8_heur) are not on disk. What the repository can derive again is stored under
# applications/ch08_baryogenesis/ and compared here with the inputs.
# Card R4-ch08-N02-F (2026-12-22, option (a)) then moved one input: t_depth_2028 takes the re-derived range of the
# N02 record. The 2028 T-depth, F*, depth bound and reaction depth moved with it. The wall time did not.

RECORDS = __import__("pathlib").Path(__file__).resolve().parents[2] / "applications" / "ch08_baryogenesis"


def _record_script(rel):
    """A record script under applications/ch08_baryogenesis/, loaded as a module."""
    import importlib.util
    import sys
    path = RECORDS / rel
    name = "ch08_record_" + path.stem
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def _stored(rel):
    f = RECORDS / rel
    assert f.is_file(), f"stored record {rel} is missing"
    return __import__("json").loads(f.read_text())


def test_rotation_layer_depth_rule():
    assert m.rotation_layer_depth(1980, 30, 20, 1.0) == 20 * 66
    assert m.rotation_layer_depth(1980, 29, 20, 1.0) == 20 * 69
    assert m.rotation_layer_depth(10440, 40, 100, 2.0) == 100 * 261 * 2.0
    assert m.rotation_layer_depth(10440, 3, 100, 1.0) == 100 * 3480
    with pytest.raises(ValueError):
        m.rotation_layer_depth(10440, 0, 100, 1.0)


def test_card_n02_t_depth_2028_record(a, r28):
    """Card R4-ch08-N02 (2026-12-21): the 2028 T-depth input of that date (factory.json) against the step structure
    and the built circuit. Its lower end agreed and its upper end was not reproduced. Card R4-ch08-N02-F
    (2026-12-22, option (a)): the input is now the derived range and the former input is a record."""
    i = r28.intermediates
    # repinned by card R4-ch08-N02-F: were (5.4e3, 7.0e3) at 12 steps, 29,700-38,500 scaled, F* (23, 30)
    assert a.t_depth_2028.value == (28779.06, 30929.25) and a.t_depth_2028_ref_steps.value == 20
    _close(i["t_depth_per_shot"][0], 28779.06, 1e-12)
    _close(i["t_depth_per_shot"][1], 30929.25, 1e-12)
    assert (round(i["f_star"][0]), round(i["f_star"][1])) == (29, 31)          # printed
    assert [round(x, 1) for x in i["f_star"]] == [29.0, 31.2]
    # the step structure, 30 and 29 rotations in flight
    assert i["n_rot_per_step"] == 55 * 36 == 1980
    _close(i["t_depth_step_structure"][0], 20 * 66 * i["t_per_rotation"], 1e-12)
    _close(i["t_depth_step_structure"][1], 20 * 69 * i["t_per_rotation"], 1e-12)
    assert [round(x) for x in i["t_depth_step_structure"]] == [28779, 30087]
    # repinned by card R4-ch08-N02-F: were [0.969, 0.781] and [22.4, 29.1] at the old input
    assert [round(x, 3) for x in i["t_depth_step_structure_over_input"]] == [1.000, 0.973]
    assert [round(x, 1) for x in i["t_depth_input_mean_rotations_in_flight"]] == [27.9, 30.0]
    # the stored record
    s = _stored("tdepth/tdepth_results.json")
    y = s["y2028"]
    assert s["cards"] == ["R4-ch08-N02", "R4-ch08-N03", "R4-ch08-N04", "R4-ch08-N02-F"] and y["card"] == "R4-ch08-N02"
    b = y["by_rotations_in_flight"]
    for k, n in (("30", 0), ("29", 1)):
        _close(b[k]["step_structure_t_depth"], i["t_depth_step_structure"][n], 1e-12)
        _close(b[k]["circuit_rotation_layer_t_depth"], i["t_depth_circuit"][n], 1e-12)      # 28,823 and 29,847
        assert b[k]["circuit_slot_schedule_t_depth"] >= b[k]["floor_n_rot_t_rot_over_a"]      # no schedule beats N t / A
    assert [round(b[k]["circuit_slot_schedule_t_depth"]) for k in ("30", "29")] == [29731, 30929]
    lo, hi = y["derived_band"]
    assert (round(lo), round(hi)) == (28779, 30929)
    # the model input is the derived band, stored to two decimals
    assert a.t_depth_2028.value == (round(lo, 2), round(hi, 2))
    _close(i["t_depth_per_shot"][0], lo, 1e-6)
    _close(i["t_depth_per_shot"][1], hi, 1e-6)
    assert y["model_input_scaled"] == list(i["t_depth_per_shot"])
    for n in (0, 1):
        _close(y["model_f_star"][n], i["f_star"][n], 1e-12)
        _close(y["model_input_over_derived"][n], 1.0, 1e-6)
    assert [round(x) for x in y["derived_f_star"]] == [29, 31]                 # the printed 29-31
    assert [round(x, 1) for x in y["derived_f_star"]] == [29.0, 31.2]
    # the former input, kept as a record: lower end inside the derived band, upper end outside
    o = y["former_input"]
    assert o["per_ref_steps"] == [5.4e3, 7.0e3] and o["ref_steps"] == 12 and o["reduction"] == 3.3
    _close(o["scaled"][0], 29700.0, 1e-12)
    _close(o["scaled"][1], 38500.0, 1e-12)
    assert [round(x) for x in o["f_star"]] == [23, 30]                         # printed until 2026-12-22
    assert lo <= o["scaled"][0] <= hi < o["scaled"][1]
    assert y["verdict"]["former_low_end"] == "agrees" and y["verdict"]["former_high_end"] == "differs"
    assert y["verdict"]["model_input"] == "is the derived band"
    n = o["note_check"]
    assert round(n["low_end_from_note"]) == 5364 and abs(n["low_end_ratio"] - 1) < 0.01     # ceil(1980/29) x 21.38 x 12 / 3.3
    assert round(n["high_end_rotation_layers_per_step"]) == 90 and round(n["high_end_rotations_in_flight"]) == 22
    assert (o["largest_in_flight_at_or_above_high"], o["smallest_in_flight_at_or_below_high"]) == (22, 23)
    assert y["circuit"] == {"instance": "bubble_6x6_nphi16", "n_rot": 39600, "n_toffoli": 4320, "n_t_fixed": 15840,
                            "exact_gate_layers": 720.0, "rotation_layers_no_limit": 740}
    # the tag says where the value comes from and what it replaced
    t = a.t_depth_2028
    assert t.prov is Provenance.ASSUMED and t.src.startswith("applications/ch08_baryogenesis/tdepth/derive_tdepth.py")
    assert "R4-ch08-N02-F" in t.src and "2026-12-22" in t.src and "not on disk" in t.src
    assert "y2028.derived_band" in t.note and "R4-ch08-N02-F" in t.note
    assert "Was (5.4e3, 7.0e3) per 12-step shot" in t.note and "29,700-38,500" in t.note     # the old value, on record
    assert "reverses the rulings of 2026-12-19 and 2026-12-21" in t.note
    assert "R4-ch08-N02-F" in a.t_depth_2028_ref_steps.note and "Was 12" in a.t_depth_2028_ref_steps.note
    # the walls did not move: F* stays above 10, so the T supply sets each shot
    assert round(i["slope_wall_min"] / 60, 1) == 6.7 and i["baseline_ok"] == (True, True)
    _close(r28.wall_time_s[0], i["slope_wall_min"] * 60, 1e-12)
    old = replace(a, t_depth_2028=m.Assumed((5.4e3 * 3.3, 7.0e3 * 3.3)), t_depth_2028_ref_steps=m.Assumed(12))
    r_old = m.model(old, "2028")
    _close(r_old.intermediates["t_depth_per_shot"][0], 29700.0, 1e-12)
    _close(r_old.intermediates["t_depth_per_shot"][1], 38500.0, 1e-12)
    assert r_old.wall_time_s == r28.wall_time_s and r_old.hard_ops == r28.hard_ops and r_old.lq == r28.lq
    # a fresh derivation gives the stored file (needs the circuit builder)
    if not (CIRCUIT / "build.py").is_file():
        pytest.skip("circuits/ not beside the package (paper-tree layout)")
    mod = _record_script("tdepth/derive_tdepth.py")
    assert mod.differences(mod.derive(), s) == []


def test_card_n03_t_depth_2033_record(a, r33):
    """Card R4-ch08-N03: the 2033 T-depth band (factory.json) from the step structure. Both ends agree to 1%."""
    i = r33.intermediates
    assert a.t_depth_2033.value == (7.2e5, 2.87e6) and i["t_depth_per_shot"] == (7.2e5, 2.87e6)
    assert i["n_rot_per_step"] == 87 * 120 == 10440
    _close(i["t_depth_step_structure"][0], 100 * 261 * i["t_per_rotation"], 1e-12)     # A = 40
    _close(i["t_depth_step_structure"][1], 100 * 1044 * i["t_per_rotation"], 1e-12)    # A = 10
    assert [sci(x) for x in i["t_depth_step_structure"]] == [("7.2", 5), ("2.9", 6)]   # the printed '0.72-2.9e6'
    for ratio in i["t_depth_step_structure_over_input"]:
        assert 0.99 < ratio < 1.0
    assert [round(x, 1) for x in i["f_star_step_structure"]] == [10.3, 41.0]           # input: 10.2, 40.8, printed 10-41
    assert (round(i["f_star"][0]), round(i["f_star"][1])) == (10, 41)
    # F* = A (1 + exact T over rotation T) when A divides the rotations of a step
    exact_over_rot = i["t_exact_per_site_step"] / (i["rot_per_site_step"] * i["t_per_rotation"])
    _close(i["f_star_step_structure"][0], 10 * (1 + exact_over_rot), 1e-12)
    _close(i["f_star_step_structure"][1], 40 * (1 + exact_over_rot), 1e-12)
    s = _stored("tdepth/tdepth_results.json")
    z = s["y2033"]
    assert z["card"] == "R4-ch08-N03" and z["verdict"]["both_ends"] == "agree"
    assert z["rotations_in_flight"] == [40, 10] and z["rotation_layers_per_step"] == [261, 1044]
    mod = _record_script("tdepth/derive_tdepth.py")
    assert mod.differences({"y2033": mod.derive_2033(a, i)}, {"y2033": z}) == []
    t = a.t_depth_2033
    assert t.prov is Provenance.ASSUMED and t.src.startswith("applications/ch08_baryogenesis/tdepth/derive_tdepth.py")
    assert "R4-ch08-N03" in t.src and "not on disk" in t.src and t.note.endswith("The two agree. Value unchanged")


def test_card_n04_first_result_depth_and_workspace_record(a, r33):
    """Card R4-ch08-N04: the first-result T-depth and the 'about 11% longer' from the step structure. The label
    register of 7 has no derivation on record."""
    i = r33.intermediates
    assert a.t_depth_2033_first.value == (8.7e5, 9.6e6) and a.label_register_first.value == 7
    assert i["first_workspace_in_flight"] == (33, 3)
    d = i["first_t_depth_step_structure"]
    assert [sci(x) for x in d] == [("8.7", 5), ("9.5", 6)]                     # 100 x 317 and 100 x 3,480 layers
    _close(d[1] / d[0], 3480 / 317, 1e-12)
    for ratio in i["first_t_depth_step_structure_over_input"]:
        assert 0.99 < ratio < 1.0
    assert [round(x, 1) for x in i["first_f_star_step_structure"]] == [3.1, 33.8]
    # without the borrowed bath ancillas: 11.5% longer at the input, 11.4% at the derived depth, printed 'about 11%'
    _close(i["first_result_unborrowed_over_borrowed"], i["first_result_yr_unborrowed"] / i["first_result_yr"], 1e-12)
    assert round(i["first_result_unborrowed_over_borrowed"], 3) == 1.115
    assert round(i["first_result_unborrowed_over_borrowed_step_structure"], 3) == 1.114
    assert i["first_result_yr_unborrowed_step_structure"] < i["first_result_yr_unborrowed"]
    # the label: 56 bins need 6 qubits, the model keeps 7
    assert i["first_label_bins"] == 56 and i["first_label_bits_for_bins"] == 6 < i["first_label_register"] == 7
    lab = a.label_register_first
    assert lab.prov is Provenance.ASSUMED and "not on disk" in lab.src and "R4-ch08-N04" in lab.src
    assert "No derivation on record" in lab.src and lab.note.endswith("Value unchanged")
    s = _stored("tdepth/tdepth_results.json")
    f = s["first_result"]
    assert f["card"] == "R4-ch08-N04" and f["printed_percent"] == 11
    assert round(f["percent_longer_model"], 1) == 11.5 and round(f["percent_longer_step_structure"], 1) == 11.4
    assert f["verdict"] == dict(f["verdict"], t_depth="agrees", workspace_statement="agrees",
                                label_register="no derivation on record")
    mod = _record_script("tdepth/derive_tdepth.py")
    assert mod.differences({"f": mod.derive_first(a, i)}, {"f": f}) == []
    t = a.t_depth_2033_first
    assert t.src.startswith("applications/ch08_baryogenesis/tdepth/derive_tdepth.py") and "R4-ch08-N04" in t.src
    assert t.note.endswith("The two agree. Value unchanged")


def test_card_n05_mixing_heuristic_record(a, r33):
    """Card R4-ch08-N05: the dynamic-exponent heuristic behind the 3-20 sweeps, as far as it is on record. The upper
    end is reproduced, the lower end is not. The band is unchanged."""
    assert a.bath_mixing_sweeps.value == (3, 20) and r33.intermediates["bath_mixing_sweeps"] == (3.0, 20.0)
    s = _stored("mixing/mixing_heuristic.json")
    assert s["card"] == "R4-ch08-N05" and s["model_band_sweeps"] == [3.0, 20.0]
    rec = s["recomputed"]
    assert [round(x, 1) for x in rec["tau_sweeps"]] == [4.0, 4.5] == s["note_on_record"]["tau_sweeps"]   # xi^z at 2 sites
    assert [round(x, 1) for x in rec["cold_start_sweeps"]] == [18.4, 20.7]       # ln(100) tau: holds the upper end 20
    assert rec["cold_start_sweeps"][0] <= 20 <= rec["cold_start_sweeps"][1]
    assert [round(x, 1) for x in rec["warm_start_sweeps"]] == [8.0, 13.5]        # 2-3 tau: starts above the lower end 3
    assert rec["warm_start_sweeps"][0] > 3
    imp = s["tau_implied_by_the_note_products"]
    assert round(imp["from_warm_low"], 1) == round(imp["from_cold_low"], 1) == 1.5     # the tau the lower ends need
    assert s["verdict"]["upper_end"] == "on record" and s["verdict"]["lower_end"] == "no derivation on record"
    assert s["nucleation_lattice"]["xi_sites"] == 1.0 and s["nucleation_lattice"]["tau_sweeps"] == [1.0, 1.0]
    mod = _record_script("mixing/mixing_heuristic.py")
    assert mod.differences(mod.derive(), s) == []
    t = a.bath_mixing_sweeps
    assert t.prov is Provenance.ASSUMED and "mixing/mixing_heuristic.py" in t.src and "R4-ch08-N05" in t.src
    assert "not on disk" in t.src and "no derivation on record" in t.src and t.note.endswith("Value unchanged")


def test_card_n06_bath_ancillas_are_assumed(a, r33):
    """Card R4-ch08-N06: the 30 shared bath ancillas are the chapter's allocation, not a count. Tagged Assumed with
    the reason. The register does not move."""
    n = a.n_bath_anc_2033
    assert n.value == 30 and n.prov is Provenance.ASSUMED
    assert "R4-ch08-N06" in n.note and "2026-12-21" in n.note and "No derivation on record" in n.note
    assert "arxiv_2311_09207" in n.note and "gives no number" in n.note
    i = r33.intermediates
    assert r33.lq == (1000, 1000) and i["n_anc"] == 40 and i["workspace_anc_implied"] == 10
    assert a.n_anc_2033.prov is Provenance.STATED
    by_tag = __import__("collections").Counter(getattr(a, f).prov for f in a.__dataclass_fields__)
    assert (by_tag[Provenance.CITED], by_tag[Provenance.ASSUMED], by_tag[Provenance.STATED]) == (9, 48, 62)


# --- repository check of 2026-12-28 ----------------------------------------------------------------------------------
# No exported value moved. One intermediate was added (faults_over_decays, 2028), and three printed numbers and one
# printed wording got a pin: 'faults outnumber decays twelvefold', 'N_nucl ~ (1.8-6)e4 shots per time', 'a ninth of
# the largest 15-site bin' and the 2028 'diabatic ramp along the metastable branch'.

def test_repo_check_2026_12_28_printed_numbers_have_a_record(a, r28, r33):
    """The numbers are checked first. The sentences of the chapter are checked last and only that part ends in a skip
    when the chapter .tex is absent."""
    i, j = r28.intermediates, r33.intermediates
    # 'twelvefold': 0.1 expected faults per shot over the ln P_FV decrement at the late time, 8.33e-3
    _close(i["faults_over_decays"], float(a.fault_budget_per_shot.lo) / i["slope_decrement_late"], 1e-12)
    _close(i["faults_over_decays"], 12.0, 1e-12)
    assert any("faults outnumber decays twelvefold" in n and "'<~1e-7'" in n for n in r28.notes)
    # 'N_nucl ~ (1.8-6)e4 shots per time': the two-time slope counts of the 2028 point and the two 2033 points
    n_nucl = (i["slope_shots_per_time"], j["nucleation_shots_per_time"], j["nucleation_shots_per_time_0p9tc"])
    assert list(n_nucl) == sorted(n_nucl)
    assert sci(n_nucl[0]) == ("1.8", 4) and sci(n_nucl[1], 0) == ("3", 4) and sci(n_nucl[2], 0) == ("6", 4)
    # n_rare_range is the record of the earlier equation, and the single-time count still lies in it
    assert a.n_rare_range.value == (1e3, 1e4) and a.n_rare_range.note.startswith("RECORD")
    assert "N_nucl ~ (1.8-6)e4 shots per time" in a.n_rare_range.note and i["shots_within_n_rare_range"]
    # 'a ninth of the largest 15-site bin': eps_c against the largest per-bin |A_R| of the 15-site reference run at t_max
    ref = _stored("sint/sint15_results.json")[0]
    assert (ref["n_sites"], ref["wall"], ref["dtheta"], ref["width"], ref["sigma"]) == (15, 0.5, 0.1, 2.0, 1.5)
    assert round(ref["max_abs_A"], 3) == 0.027
    assert round(ref["max_abs_A"] / float(a.eps_c.lo), 1) == 8.9 and round(ref["max_abs_A"] / float(a.eps_c.lo)) == 9
    assert "a ninth of the largest 15-site bin" in a.eps_c.note and "sint/sint15_results.json" in a.eps_c.note
    # the 2028 preparation is a diabatic ramp along the metastable branch, carried at 0 T
    prep = {p.name: p for p in r28.breakdown}["adiabatic_state_prep"]
    assert prep.t_each == 0 and prep.status is CircuitStatus.UNSOURCED
    assert prep.note.startswith("diabatic ramp along the metastable branch")
    assert any("diabatic ramp along the metastable branch" in n for n in r28.notes)
    # the 2033 strings that go to resources.json carry the arithmetic of the stored value
    row33 = m.INSTANCE_ROWS(a, "2033", r33)[0]
    _close(row33[2][0], 33 * 2.9840e7 + 16 * 4.5386e4, 1e-4)
    assert "33 x 2.9840e7 + 16 x 4.5386e4 = 9.855e8" in row33[3]["note"]
    assert "33 x 2.9840e7 + 16 x 4.5386e4 = 9.855e8" in m.PUBLISHED["2033"].src
    fam16 = {r[0]: r for r in m.INSTANCE_ROWS(a, "2028", r28)}[r"family $8^2$, $N_\phi{=}16$"]
    assert sci(fam16[2][0]) == ("9.6", 5) and "286 LQ, 9.6e5 T" in fam16[3]["note"]
    if not TEX.exists():
        pytest.skip("chapter .tex not on disk")
    tex = TEX.read_text()
    box28 = tex.split("2028 benchmark: pure-scalar")[1].split("end{benchmarkbox}")[0]
    assert r"$\lesssim 1\times 10^{-7}$ (faults outnumber decays twelvefold) \\" in box28
    assert r"assumed $\delta_2=8\times 10^{-3}$" in box28
    assert r"N_{\rm nucl} \;&\sim\; (1.8\text{--}6)\times 10^{4}\text{ shots per time}" in tex and r"N_{\rm rare}" not in tex
    assert r"This gives each bin to $\pm 3\times 10^{-3}$, a ninth of the largest 15-site bin." in tex
    assert "tenth of the comparator" not in tex
    assert "The false vacuum comes from a diabatic ramp along the metastable branch" in tex
    assert "an adiabatic ramp" not in tex and "adiabatic preparation" not in tex
