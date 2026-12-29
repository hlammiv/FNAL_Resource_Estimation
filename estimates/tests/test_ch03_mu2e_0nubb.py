"""Ch. 3 (Mu2e / 0nubb): every named number in app11_mu2e_0nubb.tex, as the chapter
states it, so that editing one without the others fails loudly.

The generic contract tests (test_common.py) already check provenance, the breakdown
sum, and closeness to PUBLISHED. These pin the prose intermediates. Tolerances are
stated per assertion: 1e-9 where the chapter quotes an exact product, 5% where it
prints two significant figures, 10% where one. Numbers the chapter's own inputs do
not reproduce are strict xfails pointing at NEEDS_AUTHOR.md; if an edit makes
them pass, the XPASS fails the suite and the item must be re-examined.

2026-09-28 pass (rulings R3, R4 + the mechanical batch; apply_log/ch03.md): epsilon_l is
0.1/N per shot; every band carries the exact N_Trotter = 1000pi-4000pi and rounds once at
print. The rounding-chain xfails are gone; `test_printed_strings_are_in_the_tex` pins the
model's printed strings to the chapter verbatim.

2026-09-30 pass (R11 rulings; apply_log/r11_ch03.md): QROM passes and Delta_small are stated,
the 2028 headline prints 5.4-5.7e4 with the oracle load separate, the 2033 box counts 27Al shots
only, the flagship register is 'at the envelope', the utility fraction is 0.8%, the full-Gamma
multiple is x8.4-14. The strict xfails those rulings resolve are now passing asserts.

2026-09-30 follow-up (R11b; apply_log/r11b_ch03.md): the QROM load is priced at R5's 7 T per
Toffoli, 7(D-1) per pass; the priced condition is D <~ 2e3 (0.82-0.99x) and the cap crossing
D = 2.0-3.3e3 is derived in the model (d_break is no longer a Stated input).

2026-09-30 R12 item 13 (apply_log/r12_ch03.md): the Gamma<=128 insertion is counted gate by gate
(rotation-tree PREPARE, controlled unary-iteration SELECT, d = 2-4 QSP queries, R-TOL, 7 T/Toffoli):
1.1-2.3e4 T (was the unsourced 5.4-5.7e4). Gamma = 256 / 512 / full, the QROM composed fractions,
the D crossing (3.7-6.3e3), the wall times and the 55-LQ insertion peak follow.

2026-09-30 R13 'one phase' ruling (apply_log/r13_ch03.md): the benchmark's <Psi_0|O|Psi_0> is the
degree-1 polynomial, one controlled BE query and no QSP phases (GSLW 1806.01838, Martyn 2105.02859).
Headline 5.4e3 T (0.054x); Gamma = 256 / 512 at 0.11x / 0.23x; full real one-body 0.93x, complex x1.9;
composed 0.33-0.47x, D crossing 4.5-6.8e3, load-stage peak 65 LQ, wall 4-16 s. The R12 reading
(d = 2-4 queries) is kept as the qsp_reading_* sensitivity (0.11-0.23x, doubled 0.23-0.47x).

2026-09-30 R14 (apply_log/r14_ch03.md): (1a) the 4He dipole shot factor (lambda/|<O>|)^2 = 77 is derived
(Gamma = 25, lambda = 15.4, <O> = 1.75; 70-130 for any state in the space), shots 4.6e4; (1d) depth-capped
MLAE, m_max = 13-5 at D ~ 1e2-1e3, 2.8e2-1.9e3 circuits; (2) option A: 0nubb by daughter projection in one
register (N_proj = 2 unchanged in T, registers halved); (3) QROM address sized to D <~ 2e3, peak 61 LQ.

2026-10-01 R15 (apply_log/r15_ch03.md): (1) the identity term is subtracted classically: Gamma = 24,
lambda' = 7.79, shot factor (lambda'/|<O>|)^2 = 20 (18-33 any state), 2.0e4 Hadamard-test shots at the band top (R16); 27Al sd 1.45,
3.5e3 shots per scan. (2) The complete sparse load of Fomichev et al. 2310.18410, one per shot: D <~ 600
(fits to 603, crosses at 604), load-stage peak 87 LQ, MLAE m_max = 5 at D = 1e2 (S_0 on 58 qubits, peak 114). (3) Mo/Ru
is jj44 protons + jj55 neutrons = 54 modes: x6-25 (x3-6 large gap, x25-51 small). (4) The 2033 insertions
are one controlled BE query with Gamma counted by selection rules: jj44 0nubb Gamma = 40016 (2501 terms),
4.0-4.1e6 T, 0.04-0.2% of the pair prep; 27Al sd Mu2e two-body 12900 strings, 9.3e5-3.9e6 T.

2026-10-02 r23 (author ruling "we don't want to anywhere assume we have multiple machines";
apply_log/r23_ch03.md): every wall time is shots x per-shot time, serial on one machine. The chapter no
longer says "shot-parallel", "serialized" or "divides across ... machines"; the 2033 27Al campaign
(8.5 days-1.8 months) is printed as at most 2.9% of the 5-year campaign horizon. No T, LQ or shot count moves.

2026-12-19 ruling, after the explicit circuit of the 2028 shot (circuits/ch03_he4_dipole_hadamard, R1 to R6):
the 2028 headline counts the dipole's own 24 strings (R1), no PREPARE^dag in the plain Hadamard-test shot (R2),
the load as built (R3), measured AND erasure as the chapter's convention (R4), the AND-tree T-depth as an input
that is not built (R5), and everything downstream recomputed (R6): 11658.1-89498.1 T per shot at D = 1e2-600
(was 17020.3-100516.3), largest D under 1e5 671 (was 596), 231-1761 s (was 470-1978 s), MLAE m_max = 7 and 401
circuits at D = 1e2 (was 5 and 786). The tests below that pinned the old values now pin the new ones on the
headline names and the old ones on the intermediate superseded_2026_12_19, each with a comment naming the ruling.

2026-12-20 rulings (H. Lamm): R1, every Toffoli of the 2028 shot is a temporary AND with measured uncompute, 4 T
(was 7 T). R3, the MLAE depth is capped at m_max = 11, the deepest depth whose window stays in one branch. The
shot is 6945.1-51425.1 T (was 11658.1-89498.1), it fits to D = 1075 (was 671), MLAE m_max = 11 and 162 circuits
at D = 1e2 (was 7 and 401). The walls are reaction-limited and do not move. The records (superseded_*) are
computed at 7 T (ch3.at_7t) and keep their values. superseded_and4_2026_12_20 holds what the ruling replaced.
"""

import math
import pathlib

import pytest

from estimates import common as c
from estimates import ch03_mu2e_0nubb as ch3

NA = "see NEEDS_AUTHOR.md"
TEX = pathlib.Path(__file__).resolve().parents[3] / "applications" / "app11_mu2e_0nubb.tex"


@pytest.fixture(scope="module")
def a():
    return ch3.Assumptions()


@pytest.fixture(scope="module")
def tex():
    return TEX.read_text() if TEX.exists() else None


@pytest.fixture(scope="module")
def r28(a):
    return ch3.model(a, "2028")


@pytest.fixture(scope="module")
def r33(a):
    return ch3.model(a, "2033")


@pytest.fixture(scope="module")
def rcd(a):
    return ch3.model(a, "codesign")


def _is(x, y, rel=1e-9):
    assert math.isclose(x, y, rel_tol=rel), (x, y)


def _div(r, k):
    return (r[0] / k, r[1] / k)


def _rng(model, quoted, rel):
    assert len(model) == 2 and len(quoted) == 2
    for m, q in zip(model, quoted):
        assert math.isclose(m, q, rel_tol=rel), (model, quoted, rel)


# ---------------------------------------------------------------- provenance

def test_every_input_is_tagged(a):
    import dataclasses
    for f in dataclasses.fields(a):
        assert isinstance(getattr(a, f.name), c.Tagged), f.name


def test_stated_and_uncited_inputs_are_tagged_honestly(a):
    # the jj44 insertion and the gap bands are asserted, not derived; the Gamma<=128 insertion is
    # derived since R12 (no stated fraction input remains)
    assert not hasattr(a, "gamma_trunc_fraction")
    # R13: one BE query is derived here (Hadamard test on the controlled BE), declared as an assumption
    assert a.be_queries_2028.prov is c.Provenance.ASSUMED and a.be_queries_2028.value == 1
    assert a.select_and_deficit.prov is c.Provenance.CITED and a.select_and_deficit.value == 1
    assert a.insertion_t_per_toffoli.value == c.T_PER_TOFFOLI["and"] == 4      # ruling 2026-12-20 (R1): was 7
    assert a.insertion_t_per_toffoli.prov is c.Provenance.ASSUMED and "2026-12-20" in a.insertion_t_per_toffoli.src
    assert a.mlae_m_max_cap.value == 11 and a.mlae_m_max_cap.prov is c.Provenance.ASSUMED       # R3 (2026-12-20)
    # R15 ruling 4: the 2033 insertions are derived; the stated 5.4-5.6e7 / 4.4-4.6e8 survive only as a record
    assert not hasattr(a, "insertion_jj44_sym") and not hasattr(a, "insertion_jj44_dense")
    assert ch3.INSERTION_JJ44_PRE_R15["symmetry_restricted"] == (5.4e7, 5.6e7)
    # card R4-ch03-N02 (2026-12-21): the band stands for measured 0+ levels (ENSDF), the 4 MeV case is a bound
    assert a.gap_mev.prov is c.Provenance.CITED and a.gap_mev.src == "ENSDF" and a.gap_mev.value == (1.0, 2.0)
    assert a.gap_large_mev.prov is c.Provenance.ASSUMED and a.gap_large_mev.value == 4.0
    # R11 (2026-09-30): the small gap is printed (app11:162); R15: the lookup pass count is a record only,
    # the load is one complete load per shot (derived, declared as an assumption)
    assert a.gap_small_mev.prov is c.Provenance.STATED and a.gap_small_mev.value == 0.5
    assert a.qrom_passes.prov is c.Provenance.ASSUMED and a.qrom_passes.value == (2, 3)
    assert a.loads_per_shot.prov is c.Provenance.ASSUMED and a.loads_per_shot.value == 1
    assert a.d_amplitudes.prov is c.Provenance.STATED and a.d_amplitudes.value == 600
    # R11b: D-1 Toffolis from the source, at the source's own 4 T per AND since 2026-12-20 (R5 priced 7)
    assert a.qrom_t_per_amplitude.prov is c.Provenance.CITED and a.qrom_t_per_amplitude.value == 4
    assert a.qrom_t_per_amplitude.value == c.T_PER_TOFFOLI["and"]
    assert ch3.at_7t(a).qrom_t_per_amplitude.value == ch3.at_7t(a).insertion_t_per_toffoli.value == 7   # records
    assert not hasattr(a, "d_break")
    # the synthesis budget (R-TOL, report-wide) and the fault budget are stated in the prose (app11:90, :93)
    assert a.eps_synth_total.prov is c.Provenance.STATED and a.eps_synth_total.value == 0.01
    assert a.fault_budget.prov is c.Provenance.STATED and a.fault_budget.value == 0.1


def test_fault_budget_is_applied_everywhere(a, r28, r33, rcd):
    # "the quoted eps_l is 0.1/N_gate^shot" (app11:93, ruling R3)
    for r in (r28, r33, rcd):
        _is(r.epsilon_l[0], 0.1 / r.hard_ops[1])
        _is(r.epsilon_l[1], 0.1 / r.hard_ops[0])
    with pytest.raises(ValueError, match="fault_budget"):
        ch3.Assumptions(fault_budget=c.Stated(2.0, "x"))


def test_c_T_goes_through_common_synthesis(a, r33):
    # R-TOL (2026-09-29): no fixed c_T; each circuit's c_T is the RUS fit at eps_rot_for(N_rot)  app11:90
    assert not hasattr(a, "c_T")
    assert a.eps_synth_total.value == c.EPS_SYN == 1e-2
    i = r33.intermediates
    _is(i["c_T_rus_at_eps_1e4"], c.t_per_rotation(1e-4))
    # "giving eps_rot = 2.5e-6-5.0e-5 and c_T = 26-31 T per rotation across the survey's cells" (R15: the
    # top end is the jj55 pair, the largest cell once Mo/Ru is 54 modes)
    lo, hi = i["c_T_survey_range"]
    assert 27.4 <= lo <= 27.5 and 31.6 <= hi <= 31.7, (lo, hi)        # RV1118-3d (27Al at the USDB gap): was 27.5-27.6; 2026-11-13 was 25.6-25.7 / 30.6-30.7
    _rng(i["eps_rot_survey"], (1.6947e-5, 1.3570e-6), 1e-3)            # RV1118-3d 2026-11-18: 27Al at the USDB gap 2.33 MeV; was 1.5708e-5 (2026-11-13); 4.956e-5 / 2.464e-6
    # "Were the errors instead to add coherently, c_T would rise to 42-52 ... by ~70%"
    clo, chi = i["c_T_coherent_range"]
    assert 45.6 <= clo <= 45.7 and 54.0 <= chi <= 54.1, (clo, chi)    # RV1118-3d (27Al at the USDB gap): was 45.8-46.0; 2026-11-13 was 42-42.2 / 52.0-52.1
    for x in i["c_T_coherent_over_randomized"]:
        assert 1.6 <= x <= 1.8                                      # "~70%"


def test_rtol_each_band_end_is_its_own_circuit(a, r33, rcd):
    # every band end: N_rot = N_reg N_Trotter N_str (Pauli strings per step; was N_orb^4 until 2026-11-13),
    # eps_rot = sqrt(1e-2/N_rot), c_T = 1.15 log2(1/eps) + 9.2
    nt = r33.intermediates["n_trotter"]
    nt_al = r33.intermediates["n_trotter_al_sd"]          # RV1118-3d: 27Al at the USDB gap, the pairs on the band
    for key, n_reg, n_str in (("prep_al_sd", 1, 12900), ("prep_pf", 2, 82940), ("prep_jj44", 2, 53854),
                              ("prep_jj55", 2, 216072), ("prep_mo_ru", 2, 114909)):
        for end in (0, 1):
            n = n_reg * (nt_al if key == "prep_al_sd" else nt)[end] * n_str
            eps = math.sqrt(1e-2 / n)
            _is(r33.intermediates[key][end], n * (1.15 * math.log2(1 / eps) + 9.2))
    # inventory values (apply_log/rtol_shared.md)
    # re-pinned 2026-11-13 (Pauli-string Trotter step): every c_T rises with the ~3-10x larger rotation count (old values in the comments)
    _rng(r33.intermediates["eps_rot_al_sd"], (1.6947e-5, 1.1983e-5), 1e-3)     # RV1118-3d 2026-11-18: 27Al at the USDB gap 2.33 MeV; was 1.5708e-5 / 7.854e-6 (4.956e-5 / 2.478e-5)
    _rng(r33.intermediates["c_T_al_sd"], (27.426, 28.001), 1e-4)               # RV1118-3d 2026-11-18: 27Al at the USDB gap 2.33 MeV; was 27.552 / 28.702 (25.646 / 26.796)
    _rng(r33.intermediates["c_T_pf"], (29.671, 30.821), 1e-4)                  # was 27.916 / 29.066
    _rng(r33.intermediates["c_T_jj44"], (29.312, 30.462), 1e-4)                # was 28.232 / 29.382
    _rng(rcd.intermediates["c_T_jj55"], (30.465, 31.615), 1e-4)                # was 29.475 / 30.625
    _rng(rcd.intermediates["c_T_mo_ru"], (29.941, 31.091), 1e-4)              # R15: 54 modes; was 28.911 / 30.061
    _rng(rcd.intermediates["c_T_flagship"], (37.443, 40.279), 1e-4)            # was 36.643 / 39.618
    _rng(rcd.intermediates["eps_rot_flagship"], (4.046e-8, 7.322e-9), 1e-3)    # was 6.553e-8 / 1.091e-8
    # the 2028 insertion. Ruling 2026-12-19 (R1, R2, R6): the dipole's 24 strings and PREPARE only, 31 rotations
    # and 23 Toffolis, at the one tolerance of the shot's 41 rotations (the tree's 31 and the Fourier state's 10).
    # The Gamma <= 128 bound (R13: one query, 254 rotations and 127 Toffolis, its own eps_rot) is the record.
    # the R12 sensitivity ends (511/272, 1021/538) are their own circuits too
    r28 = ch3.model(a, "2028")
    for end in (0, 1):
        eps = math.sqrt(1e-2 / 41)
        _is(r28.intermediates["t_insertion"][end], 31 * (1.15 * math.log2(1 / eps) + 9.2) + 4 * 23)
        eps = math.sqrt(1e-2 / 254)       # the Gamma <= 128 bound is a record, at 7 T
        _is(r28.intermediates["t_insertion_gamma128_bound"][end], 254 * (1.15 * math.log2(1 / eps) + 9.2) + 7 * 127)
    for end, n_rot, n_tof in ((0, 511, 272), (1, 1021, 538)):     # record, at 7 T
        eps = math.sqrt(1e-2 / n_rot)
        _is(r28.intermediates["qsp_reading_t"][end], n_rot * (1.15 * math.log2(1 / eps) + 9.2) + 7 * n_tof)
    # a gap variant is its own circuit: Delta = 4 MeV carries its own eps
    n = 2 * math.pi * 250 / 0.5 * 216072
    _is(ch3.prep_t(a, 2, 216072, (4.0, 4.0))[0], n * c.t_per_rotation(c.eps_rot_for(n)))


def test_c_proj_is_the_declared_working_assumption(a):
    assert a.c_proj.prov is c.Provenance.ASSUMED
    _is(a.c_proj.lo, math.pi)
    _is(a.c_proj.hi, 2 * math.pi)


def test_no_breakdown_primitive_claims_compiled(r28, r33, rcd):
    # the 2028 insertion is an explicit gate-level count since R12: COMPILED, 'derived here' except
    # SELECT, whose L-1 Toffolis are Babbush's circuit; the state-prep lines stay SCALING. R15: the 2033
    # sd insertion is a gate-level count too (one controlled query at the derived Gamma)
    for p in r28.breakdown:
        assert p.status is c.CircuitStatus.COMPILED, p
        assert p.src in ("derived here", "Babbush_PRX_2018", "arxiv_2310_18410", "arxiv_1812_00954"), p   # G2 + M3
    for r in (r33, rcd):
        for p in r.breakdown:
            if p.name.startswith("operator_insertion"):
                assert p.status is c.CircuitStatus.COMPILED and p.src in ("derived here", "Babbush_PRX_2018"), p
            else:
                assert p.status is c.CircuitStatus.SCALING, p


def test_bad_era_rejected(a):
    with pytest.raises(ValueError):
        ch3.model(a, "2040")


def test_gap_ordering_enforced():
    with pytest.raises(ValueError):
        ch3.Assumptions(gap_small_mev=c.Uncited(3.0))


def test_scalar_inputs_reject_ranges():
    # the formulas use eps_synth_total and qubits_per_orb as scalars; a range must fail loudly, not TypeError
    with pytest.raises(ValueError, match="eps_synth_total"):
        ch3.Assumptions(eps_synth_total=c.Stated((1e-3, 1e-2), "x"))
    with pytest.raises(ValueError, match="qubits_per_orb"):
        ch3.Assumptions(qubits_per_orb=c.Stated((2, 4), "x"))


# ------------------------------------------------------- the formula itself

def test_ho_ladder_orbital_counts(rcd):
    # "An e_max = 8 (10) harmonic-oscillator basis carries 165 (286) spatial orbitals"  app11:135
    i = rcd.intermediates
    assert i["ho_orbitals"] == {3: 20, 4: 35, 8: 165, 10: 286, 14: 680}
    assert i["ho_orbitals_converged"] == i["ho_orbitals_quoted"] == (165, 286)


def test_state_prep_horizon(r33):
    i = r33.intermediates
    _is(i["tau_gs_gev_inv"][0], 500)              # "tau_gs ~ 1/Delta ~ 500-1000 GeV^-1"   app11:87
    _is(i["tau_gs_gev_inv"][1], 1000)
    _rng(i["tau_gs_over_ch2_horizon"], (5, 10), 1e-9)   # "5-10x the response horizon of Ch. 2"
    # "N_Trotter = c_proj tau_gs / dt = 1000pi-4000pi ~ 3.1e3-1.3e4"                   app11:88
    _is(i["n_trotter"][0], 1000 * math.pi)
    _is(i["n_trotter"][1], 4000 * math.pi)
    _rng(i["n_trotter"], (3.1e3, 1.3e4), 0.05)
    assert i["n_trotter_quoted"] == (3.1e3, 1.3e4)


def test_worked_line_27al(r33):
    # RV1118-3d (2026-11-18): 27Al at the USDB gap 2.33 MeV, N_Trotter = c_proj 1000 / (2.33 x 0.5) = 2697-5395
    # 27Al: N_reg=1, 12900 Pauli strings per step, N_Trotter = 1000pi-4000pi -> 1.1-4.7e9 T (R-TOL; re-pinned 2026-11-13 (Pauli-string Trotter step),
    # was N_orb^4 = 1296 rotations per step and 1.0-4.4e8)
    i = r33.intermediates
    assert i["worked_line"] == i["prep_al_sd"]                    # exact carry (R4)
    g = 2.327866
    n = (2000 * math.pi / g * 12900, 4000 * math.pi / g * 12900)
    _rng(i["n_trotter_al_sd"], (2000 * math.pi / g, 4000 * math.pi / g), 1e-12)
    _is(i["worked_line"][0], n[0] * c.t_per_rotation(c.eps_rot_for(n[0])))
    _is(i["worked_line"][1], n[1] * c.t_per_rotation(c.eps_rot_for(n[1])))
    _rng(i["worked_line"], (9.5493e8, 1.9499e9), 1e-3)          # RV1118-3d 2026-11-18: 27Al at the USDB gap 2.33 MeV; was 1.1166e9 / 4.6527e9 (generic band, 2026-11-13); 1.044e8 / 4.364e8
    # the record of what rounding N_Trotter first would give (each end at its own eps)
    _rng(i["worked_line_round_first"], (1.10e9, 4.82e9), 0.01)  # re-pinned 2026-11-13 (Pauli-string Trotter step); was 1.03e8 / 4.52e8


# ------------------------------------------------------------- 2028 register

def test_2028_register(r28):
    i = r28.intermediates
    assert i["system_qubits"] == 40               # "4 N_orb = 40 system qubits"          app11:130
    # card R4-ch03-N08-F (2026-12-22): the counted workspace 51-66 replaces the allowance 80-130, and the register
    # is the built 91-106 (was 120-170). The old values are the *_superseded_2026_12_22 intermediates
    assert i["n_anc"] == a_default().n_anc_2028.value == (51, 66)
    assert i["lq_sum"] == r28.lq == (91, 106) == a_default().circuit_logical_qubits.value
    assert i["n_anc_allowance_superseded_2026_12_22"] == ch3.N_ANC_ALLOWANCE_BEFORE_N08F["2028"] == (80, 130)
    assert i["lq_allowance_superseded_2026_12_22"] == (120, 170)
    assert i["superseded_2026_12_19"]["hard_ops"][0] > r28.hard_ops[0]       # the record before 2026-12-19 is untouched
    # R15 ruling 2 + the R14 sizing rule: the complete load is sized to the printed D <~ 600: L = 10
    # enumeration qubits, 5L - 3 = 47 ancillae (Fomichev initial.tex:355): 10 + 19 + 18
    assert i["load_address_qubits"] == 10 and 2 ** 9 < 600 <= 2 ** 10
    assert i["load_ancillae"] == 47 == 10 + (2 * 10 - 1) + (2 * 10 - 2)
    assert i["peak_lq_load_no_angles"] == 40 + 47 == 87
    # M3 ruling (2026-10-04): the angle step holds 10 enumeration + 3b - 1 = 38 qubits (37 of them idle load ancillae)
    assert i["peak_lq_load"] == 40 + 10 + 38 == 88
    # ruling 2026-12-19 (R1): the dipole's 24 strings need 5 address qubits (the Gamma <= 128 bound needed 7).
    # insertion stage 40 system + 5 LCU address + 5 unary-iteration workspace + 1 test = 51 (was 55). No phase ancilla
    one = i["insertion_counts"]
    assert one["address_qubits"] == 5 and one["select_and_ancillae"] == 5
    assert i["peak_lq_insertion"] == 40 + 5 + 5 + 1 == 51
    # ruling 2026-12-20: the peak is the explicit circuit's allocation, 91 and 106 at D = 1e2 and 600. The layout
    # above (85 and 88) was not built and is the record peak_lq_layout_superseded
    assert i["peak_lq"] == i["peak_lq_circuit"] == a_default().circuit_logical_qubits.value == (91, 106)
    assert i["peak_lq_layout_superseded"] == (85, 88) == i["superseded_2026_12_20"]["peak_lq_layout"]
    assert i["superseded_2026_12_20"]["peak_lq"] == 88
    assert max(i["peak_lq"]) < i["mlae_peak_lq"]          # the 123 under amplitude estimation stays the larger
    # MLAE: S_0 on 40 system + 10 enumeration + 5 LCU address + 1 test = 56 (the identification register is
    # CNOT-computed and CNOT-uncomputed from the unchanged system, clean for any input), 54 AND ancillae
    assert i["mlae_peak_lq_reflection"] == 56 + 54 == 110        # ruling 2026-12-19 (R1): was 58 + 56 = 114
    assert i["mlae_peak_lq"] == 110 + 13 == 123   # + the reused phase-gradient state (M3 ruling). It was 127
    old = i["superseded_2026_12_19"]              # the values before the ruling, kept as the record
    assert old["insertion_counts"]["address_qubits"] == 7 and old["peak_lq_insertion"] == 40 + 7 + 7 + 1 == 55
    assert old["mlae_peak_lq_reflection"] == 58 + 56 == 114 and old["mlae_peak_lq"] == 127 and old["peak_lq"] == 88
    assert i["rfi_lq_2028"] == (150, 250)
    assert r28.lq[1] <= i["rfi_lq_2028"][1]     # "sits far inside a [150,250]-LQ machine"  app11:130
    assert max(i["peak_lq"]) < i["rfi_lq_2028"][0]   # "the envelope sets the machine size, not a floor"

# ------------------------------------------------------------ 2028 hard ops

def test_2028_topdown_estimate(r28):
    # R13: the Hadamard test on the controlled BE is one query, so T_shot ~ T_BE ~ 1e3-1e4    app11:122
    i = r28.intermediates
    assert i["be_queries"] == 1 and i["qsp_phase_steps"] == 0
    _rng(i["t_shot_topdown"], (1e3, 1e4), 1e-9)


def test_2028_bottom_up_costing_is_the_box(r28):
    # counted gate by gate, "derived here"; one controlled query (R13)               app11:124
    i = r28.intermediates
    # the Gamma <= 128 bound, the headline insertion until the ruling of 2026-12-19, now the record
    one = i["insertion_counts_gamma128_bound"]
    assert one is i["superseded_2026_12_19"]["insertion_counts"]
    assert (one["k"], one["rot_per_prepare"]) == (7, 127)            # k = ceil(log2 128), 2^k - 1
    assert one["n_rot"] == 254 and one["n_rot_phase"] == 0           # "2 x 127 = 254 rotations"
    assert one["n_toffoli"] == 127 and one["toffoli_phase"] == 0     # "127 Toffolis"
    assert round(one["c_T"], 1) == 17.6                              # "(17.6 T each)"
    _is(one["eps_rot"], math.sqrt(1e-2 / 254))
    _rng(i["t_insertion_gamma128_bound"], (5362.88, 5362.88), 1e-6)
    assert ch3.round_sig(i["t_insertion_gamma128_bound"][0] / 1e3) == 5.4    # "5.4e3"   app11:122,124,181,236
    assert ch3.round_sig(i["gamma_trunc_fraction"][0]) == 0.054              # "0.054x the cap"  app11:124,182
    # ruling 2026-12-19 (R1, R2, R6): the headline insertion is the dipole's own 24 strings, PREPARE only
    new = i["insertion_counts"]
    assert i["gamma_lcu"] == 24 and i["gamma_bound"] == 128
    assert (new["k"], new["rot_per_prepare"], new["n_rot"], new["n_toffoli"]) == (5, 31, 31, 23)
    assert new["unprepare"] is False and one["unprepare"] is True
    _is(new["eps_rot"], math.sqrt(1e-2 / 41))                        # one tolerance for the shot's 41 rotations
    assert round(new["c_T"], 2) == 16.10                             # was 17.61 (insertion) and 17.65 (Fourier state)
    _rng(i["t_insertion"], (591.1251, 591.1251), 1e-6)               # 4-T AND (2026-12-20): was 660.1251, and 5362.88
    _is(i["insertion_fraction"][0], 591.1251 / 1e5, 1e-6)
    assert i["superseded_and4_2026_12_20"]["t_insertion"][0] == pytest.approx(660.1251, abs=1e-4)
    # referee G2 + M3 ruling (2026-10-04): the headline is the executed shot, insertion + one complete load with
    # its angle rotations at D = 1e2 .. 600. Ruling 2026-12-19: 0.895x the reference count at D = 600 (was
    # 1.005x), largest D under it 671 (was 596)
    _rng(r28.hard_ops, (i["t_insertion"][0] + i["load_t_range"][0] + i["load_angle_t"][0],
                        i["t_insertion"][1] + i["load_t_range"][1] + i["load_angle_t"][1]), 1e-12)
    _rng(r28.hard_ops, (6945.1332, 51425.1332), 1e-7)                # 4-T AND (2026-12-20): was 11658.1332, 89498.1332
    _rng(i["superseded_and4_2026_12_20"]["hard_ops"], (11658.1332, 89498.1332), 1e-7)   # ruling 2026-12-19: was 17020.34, 100516.34
    _rng(i["superseded_2026_12_19"]["hard_ops"], (17020.34, 100516.34), 1e-7)
    assert i["hard_ops_gamma128_pair_source_load"] == i["superseded_2026_12_19"]["hard_ops"]
    _is(r28.breakdown_total(), r28.hard_ops[0])
    assert r28.hard_ops[1] < 0.9e5                                   # ruling 2026-12-19: under the reference count
    assert round(i["fraction_with_load_angles"][1], 3) == 0.514                  # 4-T AND (2026-12-20): was 0.895
    # the top-down band 1e3-1e4 (app11:122) contains the Gamma <= 128 bound and the dipole's block-encoding
    # query with its PREPARE pair (1181 T). The headline insertion without PREPARE^dag is below it (591 T).
    t128 = i["t_insertion_gamma128_bound"]
    assert i["t_shot_topdown"][0] <= t128[0] <= t128[1] <= i["t_shot_topdown"][1]
    assert i["t_shot_topdown"][0] <= i["dipole_insertion_counts"]["t"] <= i["t_shot_topdown"][1]
    assert i["t_insertion"][0] < i["t_shot_topdown"][0]


def test_2028_qsp_reading_sensitivity(r28):
    # the R12 reading, kept as a sensitivity: d = 2-4 queries plus d + 1 phase steps (printed at app11:124
    # as the counterfactual '1.1-2.3e4 T (0.11-0.23x)'); doubled degree 0.23-0.47x
    i = r28.intermediates
    assert i["qsp_reading_degree"] == (2, 4)
    lo, hi = i["qsp_reading_counts"]
    assert (lo["n_rot"], hi["n_rot"]) == (511, 1021) and (lo["n_toffoli"], hi["n_toffoli"]) == (272, 538)
    _rng(i["qsp_reading_t"], (11200.93, 22927.91), 1e-6)
    assert ch3.print_range(_div(i["qsp_reading_t"], 1e4)) == "1.1--2.3"
    assert ch3.print_range(i["qsp_reading_fraction"]) == "0.11--0.23"
    assert ch3.print_range(i["qsp_reading_doubled_fraction"]) == "0.23--0.47"


def test_2028_pre_r12_print_is_reconstructed(r28):
    # the unsourced 0.54-0.57x is 8 queries x (254 rotations at a fixed eps_rot = 1e-4 + 127 Toffolis
    # at 4 T / 7 T); under the current rules the same 8 queries give ~0.47x (triage reconstruction)
    i = r28.intermediates
    assert tuple(round(x, 2) for x in i["pre_r12_printed_reconstruction"]) == (0.54, 0.57)
    assert round(i["gamma128_fraction_at_8_queries"], 2) == 0.47


def test_2028_gamma_scaling(r28):
    # the same one-query count at larger Gamma (not linear: tree padding, c_T grows with N_rot)
    i = r28.intermediates
    assert ch3.round_sig(i["gamma_256_fraction"][0]) == 0.11     # "0.11x at Gamma = 256"  app11:124
    assert ch3.round_sig(i["gamma_512_fraction"][0]) == 0.23     # "0.23x at Gamma = 512"  app11:124,183
    # full one-body Gamma from the 40 JW modes: real 2 C(40,2) + 40, complex 4 C(40,2) + 40
    assert i["gamma_full"] == (1600, 3160)
    lo, hi = i["gamma_full_counts"]
    assert (lo["k"], lo["n_rot"], lo["n_toffoli"]) == (11, 4094, 1599)     # Gamma = 1600, one query
    assert (hi["k"], hi["n_rot"], hi["n_toffoli"]) == (12, 8190, 3159)     # Gamma = 3160, one query


def test_2028_gamma_full_upper_multiple(r28):
    # "fits at 0.93x" (real) and "exceeds the cap by x1.9" (complex)                     app11:124,183
    lo, hi = r28.intermediates["gamma_full_multiple"]
    assert (round(lo, 2), round(hi, 1)) == (0.93, 1.9), (lo, hi)
    assert lo < 1.0 < hi


def test_2028_oracle_load(r28):
    # R15 ruling 2: the complete sparse load (Fomichev 2310.18410), (2L-2)D + 2^(L+1) + D Toffolis, one load per
    # shot. 4 T per AND since 2026-12-20. The source's bound and its compositions are records at 7 T
    i = r28.intermediates
    assert i["loads_per_shot"] == 1
    # the source's bound, the load of the headline until the ruling of 2026-12-19, now the record
    src = i["load_t_at_d_source_bound"]
    assert src[100.0] == 7 * (12 * 100 + 256 + 100) == 10892                   # "1.1e4 T at D = 1e2"
    assert src[600] == 7 * (18 * 600 + 2048 + 600) == 94136
    assert ch3.round_sig(src[100.0]) == 1.1e4
    assert round(i["sos_over_lookup_pass"][100.0]) == 16                      # "the price of 16 bare lookups"
    # ruling 2026-12-19 (R3): the load as built, 178 + 98 + 1188 and 1168 + 598 + 10782 Toffolis, at 4 T since
    # 2026-12-20 (was 10248 and 87836 at 7 T)
    assert i["load_t_at_d"][100.0] == 4 * (178 + 98 + 99 * 12) == 5856
    assert i["load_t_at_d"][600] == 4 * (1168 + 598 + 599 * 18) == 50192
    assert i["load_t_range"] == (5856, 50192)
    assert i["superseded_and4_2026_12_20"]["load_t_range"] == (10248, 87836)
    # composed with the 5362.9-T insertion (record without the angle term): 0.16 at D = 1e2 to 0.99 at D = 600;
    # fits to 603, crosses at 604. With the angle term (M3 ruling, the headline until 2026-12-19): fits to 596,
    # crosses at 597
    t0, t1 = i["t_insertion_gamma128_bound"]
    _rng(i["hard_ops_with_oracle_load"], (t0 + 10892, t1 + 94136), 1e-12)
    assert i["hard_ops_no_angles"] == i["hard_ops_with_oracle_load"]
    assert r28.hard_ops == i["hard_ops_with_load_angles"]                     # M3 ruling: the headline
    assert ch3.print_range(i["composed_fraction_range"]) == "0.16--0.99"
    assert i["d_break_no_angles"] == 603 and i["d_cross_no_angles"] == 604 and i["d_priced"] == 600
    assert t0 + 7 * ch3.sos_load_toffoli(603) <= 1e5 < t0 + 7 * ch3.sos_load_toffoli(604)
    old = i["superseded_2026_12_19"]
    assert old["d_break"] == 596 and old["d_cross"] == 597 and i["d_break_gamma128_pair_source_load"] == 596
    # 4-T AND (2026-12-20): the shot fits to D = 1075 and crosses at 1076 (was 671, 672, and 596, 597)
    assert i["d_break"] == 1075 and i["d_cross"] == 1076
    assert ch3.hadamard_shot_2028(ch3.Assumptions(), 24, 1075)["t"] <= 1e5 < ch3.hadamard_shot_2028(ch3.Assumptions(), 24, 1076)["t"]
    assert i["superseded_and4_2026_12_20"]["d_break"] == 671
    # record (retired print since referee M3): at D = 1e3 the load alone was 1.5x the cap at 7 T, at either
    # count. At 4 T the load as built is 0.84x
    assert round(src[1000.0] / 1e5, 1) == 1.5 and round(i["load_t_at_d"][1000.0] / 1e5, 2) == 0.84
    assert i["composed_fraction_at_d_hi"] > 1
    # the R11b-R14 lookup-only record
    lk = i["lookup_r14"]
    assert lk["passes"] == (2, 3) and lk["load_plausible"] == (1386, 20979)
    assert ch3.print_range(lk["composed_fraction_at_2e3"]) == "0.33--0.47"
    assert (ch3.round_sig(lk["d_break"][0] / 1e3), ch3.round_sig(lk["d_break"][1] / 1e3)) == (4.5, 6.8)



def test_2028_oracle_load_is_printed_separately(r28, tex):
    # R11 ruling 2028-headline-oracle-load (A): the headline is the insertion and the box prints the
    # oracle load on its own. R15: one complete load, 1.1e4 at D = 1e2 to 9.4e4 at D = 600
    i = r28.intermediates
    # ruling 2026-12-19 (R3): the load as built, 5.9e3-5.0e4 T at 4 T per AND (2026-12-20, was 1.0e4-8.8e4).
    # The source's bound 1.1e4-9.4e4 at 7 T is the record
    assert tuple(ch3.round_sig(x) for x in i["load_t_range"]) == (5.9e3, 5.0e4)
    assert tuple(ch3.round_sig(x) for x in i["load_t_range_source_bound"]) == (1.1e4, 9.4e4)
    # referee G2 (2026-10-04): the load IS in the headline now (was the insertion alone). M3 ruling: + angles.
    # Ruling 2026-12-19 (R1 to R3): 1.2e4-8.9e4 (was 1.7e4-1.0e5). 4-T AND (2026-12-20): 6.9e3-5.1e4
    assert tuple(ch3.round_sig(x) for x in r28.hard_ops) == (6.9e3, 5.1e4)
    assert tuple(ch3.round_sig(x) for x in i["superseded_2026_12_19"]["hard_ops"]) == (1.7e4, 1.0e5)
    assert tuple(ch3.round_sig(x) for x in i["hard_ops_no_angles"]) == (1.6e4, 9.9e4)
    if tex is None:
        pytest.skip("chapter .tex not on disk")
    # re-pinned 2026-12-19 with the chapter (ruling R1 to R3), and 2026-12-20 (4-T AND)
    # R16 sweep: box shows final numbers only
    # style pass 2026-10-08: box wording follows rule 10/12 (numbers unchanged)
    # 2026-12-21: the low end adds up at printed precision (591 + 5856 + 498 = 6945; was 5.9e2 + 5.9e3 + 5.0e2)
    assert ("$6.9\\times 10^{3}$--$5.1\\times 10^{4}$: $5.9\\times 10^{2}$ (insertion) $+$ "
            "$5.86\\times 10^{3}$--$5.0\\times 10^{4}$ (state preparation, $D=10^{2}$--$600$) $+$ "
            "$4.98\\times 10^{2}$--$6.4\\times 10^{2}$ (amplitude rotations)") in tex
    assert round(i["t_insertion"][0], -1) + round(i["load_t_range"][0], -1) + round(i["load_angle_t"][0]) < 6950
    # cut pass 2026-10-06: the requirements rows that restated the boxes are gone; one row points at the boxes
    # style pass 2026-10-08: retired, the sentence was cut (rule 1/2); the value stays pinned on the model
    assert "$91$--$106$ LQ as built, $123$ under amplitude estimation" in tex   # ruling 2026-12-20: was 'peak $88$ LQ'
    assert "peak $88$ LQ" not in tex
    assert "lower bound" not in tex.split("Concrete instantiations}")[1].split("The 2033 target (1000+")[0]   # restructure 2026-10-22
    assert "$61$ LQ" not in tex and "$65$ LQ" not in tex
    assert "$63$ LQ" not in tex and "QROM address" not in tex
    # retired 2026-11-13: sentence cut in the accepted cut pass (CUT3) -- "the register needs $55$ LQ during the insertion"
    assert "a peak of $116$" not in tex
    assert "2 QROM work" not in tex and "$2$ work at load" not in tex
    assert "$5.4$--$5.7" not in tex and "0.54" not in tex and "walk-PREPARE" not in tex
    # R13: 'query' and 'phase' defined; one query, no phases
    assert "one \\emph{query} of the BE unitary" in tex   # re-pinned 2026-12-24 (markup card): was 'A \\emph{query} is one application of the BE unitary'
    # style pass 2026-10-08: retired, the sentence was cut (rule 1/2); the value stays pinned on the model
    assert "\\emph{query} of the BE unitary and no QSP phases" in tex   # re-pinned 2026-12-24 (markup card): was 'with one query and no QSP phases'
    assert "wrapped in $\\mathcal{O}(\\log 1/\\epsilon)$ QSP phases" not in tex
    assert "T_{\\rm BE}\\cdot\\lceil\\log_2(1/\\epsilon)\\rceil" not in tex
    # style pass 2026-10-08: retired, the sentence was cut (rule 1/2); the value stays pinned on the model
    assert "T_{\\rm shot}^{2028}\\sim T_{\\rm BE}" not in tex
    # style pass 2026-10-08: retired, the sentence was cut (rule 1/2); the value stays pinned on the model
    # retired 2026-11-13: sentence cut in the accepted cut pass (CUT3) -- "the insertion is $0.054\\times$ the 2028 target"
    # E30 cap pass: the Gamma = 256/512/1600/3160 what-ifs and the d = 2-4 QSP counterfactual are no longer
    # printed; their values stay pinned on the model above (gamma_*_fraction, qsp_reading_*)
    assert "2000$--$3200" not in tex
    assert "$254d+d+1" not in tex
    assert "\\sim 5\\times 10^{4}$ T/Toffoli" not in tex and "unqualified $5\\times 10^{4}$" not in tex
    # R15: the complete load prices the box; the lookup-only wording is gone
    # style pass 2026-10-08: wording follows rules 7/12 (oracle load -> state preparation, cap -> 2028 target)
    assert "(state preparation, $D=10^{2}$--$600$)" in tex   # re-pinned 2026-12-24 (markup card): the row's 'state preparation $D\\lesssim 600$ configurations' was cut, the Per-shot T row carries the range
    # retired 2026-11-13: sentence cut in the accepted cut pass (CUT3) -- "The executed shot is then $0.17\\times$ the 2028 target at $D=10^{2}$"
    # retired 2026-11-13: sentence cut in the accepted cut pass (CUT3) -- "and $1.005\\times$ at $D=600$, above it by less than the precision of the count"
    # retired 2026-11-14 (RN-P1-01 / 7Li): the prose fit sentence is cut; the box keeps "fits to $D=596$"
    assert "; fits to $D=1075$ \\\\" in tex and "$D=671$" not in tex and "$D=603$" not in tex and "$D=604$" not in tex
    assert "lookup passes" not in tex and "lookup-only price" not in tex and "2--3" not in tex.split("insertion LCU $\\Gamma=24$")[1][:400]
    assert "4D-4" not in tex and "D\\sim 10^{4}" not in tex
    # R16 sweep: the Gamma = 512 / 1600 what-ifs and the 0.054x fraction live in the prose only (pinned above)
    assert "insertion LCU $\\Gamma=24$;" in tex



def test_2028_shots_and_wall_time(r28, tex):
    # R15 ruling 1: shots carry (lambda'/|<O>|)^2 with the identity subtracted classically; R16: at the upper
    # end of the any-state band (32.76), the 27Al convention, not the closed-shell 19.85
    i = r28.intermediates
    _is(i["dipole_shot_factor"], i["dipole_shot_factor_band"][1])
    assert round(i["dipole_shot_factor"], 2) == 32.76 and round(i["dipole_shot_factor_closed_shell"], 2) == 19.85
    assert ch3.round_sig(i["shots_closed_shell"]) == 12000                       # R15 print, record
    assert i["shots_per_operator_bare"] == 100 and i["shots_bare"] == 600        # the R13 eps^-2 x 6
    _is(i["shots_per_operator"], 100 * i["dipole_shot_factor"])
    _is(i["shots"], 600 * i["dipole_shot_factor"])
    assert ch3.round_sig(i["shots_per_operator"]) == 3300                        # "3.3e3 shots per operator"
    assert ch3.round_sig(i["shots"]) == 20000                                    # "2.0e4"   app11:123,box
    assert ch3.round_sig(i["shots_r14"]) == 46000                                # the R14 print, record
    assert r28.shots == (i["shots"], i["shots"])
    # R8: 1 us per T-gate. A shot is the insertion plus one complete load at D = 1e2 .. 600
    load = i["load_t_range"]
    # r25 (R9, author approved): 0.1 ms per shot (init + readout + decode), was the 1 ms bound of r17
    assert i["shot_overhead_s"] == 1e-4 and a_default().t_gate_s.value == 1e-6
    ins = i["t_insertion"]
    ang = i["load_angle_t"]                                                  # M3 ruling: in the shot
    _rng(i["t_shot_s"], ((ins[0] + load[0] + ang[0]) / 1e6 + 1e-4, (ins[1] + load[1] + ang[1]) / 1e6 + 1e-4), 1e-12)
    _rng(i["t_shot_s"], (r28.hard_ops[0] / 1e6 + 1e-4, r28.hard_ops[1] / 1e6 + 1e-4), 1e-12)   # referee G2
    _rng(i["t_shot_insertion_only_s"], _div(ins, 1e6), 1e-12)
    # T supply alone. 4-T AND (2026-12-20): 0.0070-0.0515 s per shot, 138-1013 s. Ruling 2026-12-19:
    # 0.0118-0.0896 s, 231-1761 s (was 0.017-0.10 s, 337-1978 s)
    lo, hi = i["wall_time_serial_supply_s"]
    assert round(lo) == 138 and round(hi) == 1013, (lo, hi)
    old = i["superseded_2026_12_19"]
    assert tuple(round(x) for x in old["wall_time_serial_supply_s"]) == (337, 1978)
    # r25 (R9/R10) with the ruling of 2026-12-19: the compiled T-depth is 795 at D = 1e2 and 4920 at D = 600,
    # F* = 14.7 and 18.2. Ruling 2026-12-20: each AND layer on the path brings one layer of erasure measurements
    # at one reaction time, the reaction depth is 1574 and 9824, N_T / D_R = 7.4 and 9.1 < 10, so the depth sets
    # the shot at both ends (0.0158 and 0.0983 s) and the wall is 311-1933 s = 5.2-32 min. Before: the T supply
    # set it, 0.0118 and 0.0896 s, 231-1761 s = 3.9-29 min. Before the ruling of 2026-12-19: F* = 7.1 < 10 at
    # D = 1e2 (0.024 s), F* = 14.3 at D = 600 (0.1006 s), wall 470-1978 s = 7.8-33 min.
    lo, hi = r28.wall_time_s
    assert r28.wall_time_s == i["wall_campaign_s"] == i["wall_time_corrected_s"]
    assert round(lo) == 311 and round(hi) == 1933 and round(lo / 60) == 5 and round(hi / 60) == 32, (lo, hi)
    # 4-T AND (2026-12-20): F* = 8.7 and 10.5 (was 14.7 and 18.2), N_T / D_R = 4.4 and 5.2 (was 7.4 and 9.1).
    # The depth sets the shot either way, so the shot time and the wall do not move
    assert (round(i["f_star_per_end"][0], 1), round(i["f_star_per_end"][1], 1)) == (8.7, 10.5)
    assert tuple(round(x, 1) for x in i["superseded_and4_2026_12_20"]["f_star_per_end"]) == (14.7, 18.2)
    assert tuple(round(x, 1) for x in i["t_depth_per_shot"]) == (795.1, 4920.1)
    assert tuple(round(x, 1) for x in i["reaction_depth_hadamard"]) == (1574.1, 9824.1)
    assert i["meas_layers_hadamard"] == (779, 4904)
    assert tuple(round(x, 1) for x in i["f_star_reaction_per_end"]) == (4.4, 5.2)
    assert tuple(round(x, 1) for x in i["superseded_and4_2026_12_20"]["f_star_reaction_per_end"]) == (7.4, 9.1)
    for end in (0, 1):
        _is(i["t_shot_corrected_s"][end], i["reaction_depth_hadamard"][end] * 1e-5 + 1e-4)
    assert (round(i["max_subroutine_time_s"][0], 4), round(i["max_subroutine_time_s"][1], 4)) == (0.0158, 0.0983)
    s20 = i["superseded_2026_12_20"]                       # computed at 7 T (the record keeps its values)
    assert tuple(round(x) for x in s20["wall_time_s"]) == (231, 1761)
    assert tuple(round(x, 4) for x in s20["t_shot_s"]) == (0.0118, 0.0896)
    assert tuple(round(x) for x in old["wall_campaign_s"]) == (470, 1978)
    assert tuple(round(x, 1) for x in old["f_star_per_end"]) == (7.1, 14.3)
    assert tuple(round(x) for x in old["t_depth_per_shot"]) == (2382, 7040)
    nlo, nhi = i["wall_time_no_overhead_s"]
    assert round(nlo / 60) == 2 and round(nhi / 60) == 17          # T supply alone at 4 T per AND (was 4 and 29)
    if tex is not None:
        # re-pinned 2026-12-19 with the chapter
        assert "$\\sim 0.016$--$0.098\\,$s per Hadamard-test shot" in tex      # 2026-12-20: was 0.012--0.090
        assert "$\\sim 5$--$32$ min (Hadamard test) or $\\ge 28$ s (MLAE bound, $D=10^{2}$);" in tex   # 4-T AND and cap: was 45 s (4--29 min, 35 s)
        assert "$\\sim 0.18\\,$s per MLAE circuit" in tex                     # 4-T AND and cap: was 0.11 (0.086)
        assert ("Wall times assume AND trees, with $10\\,\\mu$s per layer of uncomputation measurements. "
                "The explicit circuit uses Toffoli ladders instead, which gives $10$--$83$ min.") in tex    # 2026-12-20: was F^*=7 and 5--42 min   # MD1117-20 2026-11-17: was '... $D=10^{2}$) on one machine' (stated once in Ch. 1)
        # restructure 2026-10-22: the timing convention parenthetical left the box row; the sentence after the box carries it
        # the 0.1 ms is sourced in the chapter (r17 verifier); the 1 ms bound is retired (r25)
        # CUT-pinned (H. Lamm 2026-11-11): the wall-time sentence restating the overview schedule was cut (anchor retired)
        assert "which we bound at $1$\\,ms" not in tex and "1$\\,ms per-shot bound" not in tex
        assert ("$2.0\\times 10^{4}$ Hadamard-test shots, or ${\\ge}1.6\\times 10^{2}$ MLAE circuits at "
                "$D=10^{2}$ ($m_{\\max}=11$, $8.3\\times 10^{4}$ T each)") in tex      # 4-T AND and cap: was 4.0e2, 7, 8.6e4
        assert "not estimated here" not in tex and "$4.6\\times 10^{4}$" not in tex
        # pinned 2026-12-28: the Required eps_l row of the 2028 benchmark (in the chapter since 2026-12-23)
        assert ("Required $\\epsilon_l$ & $\\lesssim 1.9\\times 10^{-6}$ at $D=600$; the RFI $10^{-8}$ "
                "reference suffices \\\\") in tex
    _is(i["fq_light_nucleus_over_cap"], 100)              # "a factor ~1e2 over the 1e5 cap"
    # the 2028 benchmark prints the D = 600 end, '<~ 1.9e-6' (it printed no eps_l row before 2026-12-23)
    _rng(r28.epsilon_l, (0.1 / r28.hard_ops[1], 0.1 / r28.hard_ops[0]), 1e-12)
    assert f"{r28.epsilon_l[0]:.1e}" == "1.9e-06" and i["d_priced"] == 600
    assert any("Required epsilon_l <~ 1.9e-6 at D = 600" in n for n in r28.notes)

# ------------------------------------------------- R14 item 1a: the dipole factor

def test_dipole_oscillator_length(a):
    # b from r_ch(4He) = 1.67824 fm, r_p = 0.8409 fm: (A-1)/A (3/2) b^2 = r_ch^2 - r_p^2      app11:124
    o = ch3.he4_oscillator_length(a)
    _is(o["b"] ** 2 * 1.5 * 3 / 4, 1.67824 ** 2 - 0.8409 ** 2)
    assert round(o["b"], 2) == 1.37 and round(o["hbar_omega"]) == 22 and round(o["qb"], 2) == 0.73
    _is(o["q"], 105.6583755 / 197.3269804)


def test_dipole_radial_matrix_elements_match_closed_forms(a):
    d = ch3.he4_dipole(a)
    printed = {(0, 0, 0): 0.874, (0, 0, 1): 0.796, (1, 1, 0): 0.728, (0, 0, 2): 0.722, (0, 1, 0): 0.096}
    for key, (quad, closed) in d["radial_me"].items():
        assert math.isclose(quad, closed, rel_tol=1e-9), (key, quad, closed)
        assert round(quad, 3) == printed[key], key
    # q -> 0: j0 -> 1, orthonormality
    for n1, n2, l, want in ((0, 0, 0, 1), (0, 1, 0, 0), (1, 1, 0, 1), (0, 0, 2, 1)):
        assert abs(ch3.j0_radial_me(n1, n2, l, 1e-6, 1.37) - want) < 1e-9


def test_dipole_operator_structure(a):
    import numpy as np
    o, labels, _ = ch3.he4_dipole_one_body(a)
    assert o.shape == (40, 40) and len(labels) == 40 and len(ch3.HE4_SPATIAL) == 10
    assert np.allclose(o, o.T)
    neutrons = [p for p, lab in enumerate(labels) if lab[3] == "n"]
    assert not o[neutrons, :].any() and not o[:, neutrons].any()      # protons only
    off = [(p, q) for p in range(40) for q in range(p + 1, 40) if abs(o[p, q]) > 1e-12]
    assert len(off) == 2                                              # 0s-1s, spin up and down


def test_jw_decomposition_is_exact_on_a_small_instance():
    # the decomposition used for Gamma and lambda reproduces sum o_pq a_p^dag a_q as a matrix
    import numpy as np
    rng = np.random.default_rng(7)
    n = 4
    o = rng.normal(size=(n, n)); o = o + o.T
    X = np.array([[0, 1], [1, 0]]); Y = np.array([[0, -1j], [1j, 0]]); Z = np.diag([1, -1]); I2 = np.eye(2)
    def kron(ops):
        out = np.array([[1.0]])
        for m in ops:
            out = np.kron(out, m)
        return out
    # a_j = Z^{<j} |0><1|_j (occupied = |1>, Z = -1)
    a_ops = [kron([Z] * j + [np.array([[0, 1], [0, 0]])] + [I2] * (n - j - 1)) for j in range(n)]
    target = sum(o[p, q] * a_ops[p].conj().T @ a_ops[q] for p in range(n) for q in range(n))
    P = {"X": X, "Y": Y, "Z": Z}
    built = np.zeros((2 ** n, 2 ** n), dtype=complex)
    for key, c in ch3.jw_one_body_paulis(o).items():
        ops = [I2] * n
        for qb, l in key:
            ops[qb] = P[l]
        built += c * kron(ops)
    assert np.allclose(built, target)


def test_dipole_lambda_expectation_and_gamma(a, r28):
    d = ch3.he4_dipole(a)
    # JW strings: identity + 20 Z (proton modes) + 4 XX/YY (0s-1s, two spins)
    assert d["gamma"] == 25 and d["gamma_counts"] == dict(identity=1, z=20, xx_yy=4)
    # R15 ruling 1: the identity is added back classically; the LCU has 24 strings
    assert d["gamma_without_identity"] == d["gamma_lcu"] == 24 and d["gamma_lcu"] <= 128
    # lambda (all strings) = Tr(o) + 2 |o_{0s,1s}|; the identity coefficient c_0 = Tr(o)/2 = 7.60
    _is(d["lam"], d["trace_o"] + 2 * abs(d["radial_me"][(0, 1, 0)][0]))
    _is(d["identity_coefficient"], d["trace_o"] / 2)
    assert round(d["identity_coefficient"], 2) == 7.60
    _is(d["lam_lcu"], d["lam"] - d["identity_coefficient"])
    assert round(d["lam"], 1) == 15.4 and round(d["lam_lcu"], 2) == 7.79 and round(d["exp_closed_shell"], 2) == 1.75
    _is(d["exp_closed_shell"], 2 * d["radial_me"][(0, 0, 0)][0])
    # the estimator: the test returns (<O> - c_0)/lambda' with per-shot variance <= 1; relative accuracy eps
    # on <O> needs (lambda'/(eps |<O>|))^2 shots
    _is(d["ratio"], d["lam_lcu"] / d["exp_closed_shell"])
    assert round(d["ratio"], 1) == 4.5 and ch3.round_sig(d["shot_factor"]) == 20
    # the rejected reading lambda'/|<O> - c_0| (the R14 log's 1.77) sets accuracy on <O> - c_0, not on <O>
    assert round(d["shot_factor_over_shifted_mean"], 2) == 1.77
    # any 2-proton state: <O> in [2 e_min, 2 e_max] of the proton block -> factor 18-33
    lo, hi = d["exp_band_any_state"]
    assert (round(lo, 2), round(hi, 2)) == (1.36, 1.84) and lo <= d["exp_closed_shell"] <= hi
    assert tuple(ch3.round_sig(x) for x in d["shot_factor_band"]) == (18, 33)
    # the test's mean -0.75, Bernoulli variance 0.44 (not credited)
    assert round(d["test_mean"], 2) == -0.75 and round(d["bernoulli_variance"], 2) == 0.44
    # the R14 record with the identity kept: 77 (70-130)
    assert ch3.round_sig(d["shot_factor_with_identity"]) == 77
    assert tuple(ch3.round_sig(x) for x in d["shot_factor_band_with_identity"]) == (70, 130)
    # the dipole's own insertion: k = 5, 62 rotations, 23 Toffolis, 1.2e3 T
    c = r28.intermediates["dipole_insertion_counts"]
    assert (c["k"], c["n_rot"], c["n_toffoli"]) == (5, 62, 23) and ch3.round_sig(c["t"]) == 1200



def test_dipole_factor_as_printed(tex):
    if tex is None:
        pytest.skip("chapter .tex not on disk")
    # E30 cap pass: the oscillator-length, c_0, closed-shell 1.75 / 4.5 / 20 and 0.44-variance steps of the
    # derivation are no longer printed; the model pins them (al27/he4 dipole tests above)
    # style pass 2026-10-08: retired, the sentence was cut (rule 1/2); the value stays pinned on the model
    # retired 2026-11-13: sentence cut in the accepted cut pass (CUT3) -- "with $\\lambda=7.79$"
    # retired 2026-11-13: sentence cut in the accepted cut pass (CUT3) -- "is $18$--$33$" (the low end of the factor; the $33$ stays pinned)
    # R11-ch03-02 (2026-12-29): the dipole's definition moved to its first use, was 'it is the identity plus'
    for frag in ("the dipole is the identity plus $\\Gamma=24$ Pauli strings on the $0s$, $0p$, $1s0d$ space",
                 "We count shots at the largest $(\\lambda/|\\langle\\hat{\\mathcal{O}}\\rangle|)^2$ of that range, $33$",
                 # retired 2026-11-13: sentence cut in the accepted cut pass (CUT3) -- "$3.3\\times 10^{3}$ shots per operator"
                 "Campaign & $2.0\\times 10^{4}$ Hadamard-test shots",   # the six-category total, now box only   # re-pinned 2026-12-24 (markup card): the row is 'Campaign', was 'Shots'
                 "after subtracting its identity term, a known constant",   # re-pinned 2026-11-09 (referee cards)
                 # retired 2026-11-13: sentence cut in the accepted cut pass (CUT3) -- "the dipole's own $24$ strings cost $1.2\\times 10^{3}$ T"
                 ):
        assert frag in tex, frag
    assert "=77$" not in tex and "$70$--$130$" not in tex

# ------------------------------------------------- R14 item 1d: depth-capped MLAE

def test_mlae_depth_is_self_consistent(a, r28):
    i = r28.intermediates
    old = i["superseded_2026_12_19"]
    # ruling 2026-12-19: the MLAE circuit has the dipole's 24 strings (R1), keeps the PREPARE, PREPARE^dag pair
    # in every application (R2: 62 rotations per query) and carries the load as built (R3). D = 1e2 and the
    # last D at which one application with the pair fits, 1069 at 4 T per AND (2026-12-20; 667 at 7 T, and 596
    # at Gamma <= 128 and the source's bound). R3 (2026-12-20): m_max is capped at 11. The budget allows 13.
    lo, hi = i["mlae"]
    assert (lo["d_amp"], hi["d_amp"]) == (100.0, 1069) and i["d_break_block_encoding"] == 1069
    assert i["mlae_m_max"] == (11, 1)                         # was (7, 1) at 7 T, and (5, 1)
    assert (lo["m_max_uncapped"], hi["m_max_uncapped"]) == (13, 1) and a.mlae_m_max_cap.value == 11
    assert i["superseded_and4_2026_12_20"]["mlae_m_max"] == (7, 1)
    # the pre-ruling circuits and the new ones obey the same formula, each with its own rotations per query,
    # Toffolis per query, load count and reflection size
    for pair, rot, sel, load_of, refl, tt in (
            (i["mlae"], 62, 23, lambda d: ch3.sos_load_counted(d)["total"], 40 + 10 + 5 + 1, 4),
            (old["mlae"], 254, 127, ch3.sos_load_toffoli, 40 + 10 + 7 + 1, 7)):
        for x in pair:
            m = x["m_max"]
            assert m % 2 == 1 and x["grover_iterates"] == (m - 1) // 2
            # m fits, m + 2 (its own budget) does not, or m is the cap of 11 (R3)
            assert x["t_deepest"] <= 1e5 and (x["t_next_depth"] > 1e5 or m == 11 < x["m_max_uncapped"])
            # rotations synthesized to the deepest circuit's budget: N_rot = m x (rotations per query)
            assert x["n_rot_budget"] == m * rot
            _is(x["eps_rot"], math.sqrt(1e-2 / (m * rot)))
            # T(m) = m (t x (load(D) + angle adds) + T_query) + (m-1)/2 x (N - 2) x t + the phase-gradient
            # state once (one complete load with its angle rotations per application; M3 ruling), t = 4 T per
            # AND since 2026-12-20 (7 in the records)
            ang = ch3.load_angle_cost(a, x["d_amp"])
            ct = c.t_per_rotation(c.eps_rot_for(ang["n_rot"] + m * rot, 1e-2))
            tq = rot * ct + tt * sel
            assert x["reflection_qubits"] == refl and x["reflection_ands"] == refl - 2
            _is(x["t_deepest"], m * (tt * (load_of(x["d_amp"]) + ang["toffoli"]) + tq)
                + (m - 1) // 2 * (refl - 2) * tt + ang["n_rot"] * ct + 1, 1e-4)
    assert lo["iterations"][-1][0] == lo["iterations"][-1][2] == 13         # fixed point at D = 1e2, before the cap
    assert round(lo["t_deepest"]) == 82969 and ch3.round_sig(lo["t_deepest"]) == 8.3e4      # was 86140 at m = 7
    assert (old["mlae"][0]["d_amp"], old["mlae"][1]["d_amp"]) == (100.0, 596) and old["mlae_m_max"] == (5, 1)
    assert ch3.round_sig(old["mlae"][0]["t_deepest"]) == 8.7e4
    assert ch3.round_sig(i["mlae_no_angles"][0]["t_deepest"]) == 8.4e4      # record without the angle term
    # 4-T AND and the cap (2026-12-20): m_max = 11 up to D = 126, 9 to 140, 7 to 187, 5 to 256, 3 to 418, 1 from
    # 419 to 1069. At 7 T (ruling 2026-12-19): 7 up to D = 118, 5 to 152, 3 to 256, 1 from 257 to 667
    assert i["mlae_m_max_first_d"] == {11: 100, 9: 127, 7: 141, 5: 188, 3: 257, 1: 419}
    assert i["mlae_m_max_last_d"] == {11: 126, 9: 140, 7: 187, 5: 256, 3: 418, 1: 1069}
    assert i["superseded_and4_2026_12_20"]["mlae_m_max_last_d"] == {7: 118, 5: 152, 3: 256, 1: 667}
    # before: m_max = 5 up to D = 128, 3 from 129 to 221, 1 from 222 ("3 above D = 128, the plain test above D = 221")
    assert old["mlae_m_max_first_d"] == {5: 100, 3: 129, 1: 222}
    assert old["mlae_m_max_last_d"] == {5: 128, 3: 221, 1: 596}
    assert i["mlae_m_max_last_d_no_angles"] == {5: 128, 3: 228, 1: 603}
    # one application with the pair is the block-encoding shot: m = 1 fits to D = 1069 and not at 1070, while
    # the plain Hadamard-test shot, which has no PREPARE^dag, fits to D = 1075
    _is(hi["t_deepest"], ch3.hadamard_shot_2028(a, 24, 1069, unprepare=True)["t"])
    with pytest.raises(ValueError, match="exceeds the 2028 cap"):
        ch3.mlae_2028(a, 24, 1070, load_angles=True, counted=True)
    assert ch3.hadamard_shot_2028(a, 24, 1070)["t"] < 1e5
    # a boundary where the naive iteration 2-cycles (m = 3 fits at the m = 1 budget, not its own): m_max = 1
    x = ch3.mlae_2028(ch3.at_7t(a), 128, 229)
    assert x["m_max"] == 1 and x["t_next_depth"] > 1e5
    # the pre-ruling sensitivity at the dipole's own Gamma = 24 with the source's load bound: 7 at D = 1e2
    assert tuple(x["m_max"] for x in old["mlae_dipole_gamma"]) == (7, 1)
    # the R14 lookup-only record at D = 1e2: m_max = 13
    assert i["lookup_r14"]["mlae_at_d_lo"]["m_max"] == 13



def test_mlae_circuits_and_wall(a, r28):
    i = r28.intermediates
    assert i["mlae_estimator_constant"] == 1.0
    for n, x in zip(i["mlae_circuits_per_operator"], i["mlae"]):
        _is(n, i["dipole_shot_factor"] * 100 / x["m_max"] ** 2)
    old = i["superseded_2026_12_19"]
    lo, hi = i["mlae_circuits"]
    # 2026-12-20 (4-T AND, cap R3): m_max = 11 at D = 1e2, 3276 / 121 x 6 = 162 circuits. Ruling 2026-12-19:
    # m_max = 7, 401 circuits (was m_max = 5, 786 circuits)
    assert round(lo) == 162 and ch3.round_sig(lo) == 160 and ch3.round_sig(hi) == 20000   # m = 1: one per shot
    assert round(i["superseded_and4_2026_12_20"]["mlae_circuits"][0]) == 401
    assert ch3.round_sig(old["mlae_circuits"][0]) == 790 and ch3.round_sig(old["mlae_circuits"][1]) == 20000
    w = i["mlae_wall_time_s"]
    assert round(w[0]) == 13 and round(old["mlae_wall_time_s"][0]) == 68         # 35 s at 7 T. Before 2026-12-19: 68 s
    assert round(i["mlae_t_circuit_s"][0], 3) == 0.083                   # was 0.086 at 7 T, 0.087 s before 2026-12-19
    assert round(old["mlae_t_circuit_s"][0], 3) == 0.087
    # 4-T AND and the cap (2026-12-20): m = 11, compiled depth 8912, F* = 9.3 (was 14.9 at m = 7 and 7 T, and
    # 10.9 at 7942 before 2026-12-19)
    assert round(i["mlae_f_star"], 1) == 9.3
    # with the erasure measurements the reaction depth is 17511, N_T / D_R = 4.7, so the depth sets the circuit:
    # 0.1752 s, 28 s for the 162 circuits (was 11249, 0.1126 s and 45 s for 401 circuits at 7 T)
    assert round(i["mlae_depth"]["compiled_reaction"]) == 17511 and round(i["mlae_f_star_reaction"], 1) == 4.7
    assert round(i["mlae_t_circuit_corrected_s"], 4) == 0.1752 and round(i["mlae_wall_time_corrected_s"]) == 28
    _is(i["mlae_wall_time_corrected_s"], lo * i["mlae_t_circuit_corrected_s"])
    s4 = i["superseded_and4_2026_12_20"]
    assert round(s4["mlae_t_circuit_corrected_s"], 4) == 0.1126 and round(s4["mlae_wall_time_corrected_s"]) == 45
    assert round(i["mlae_depth"]["compiled"]) == 8912 and round(old["mlae_f_star"], 1) == 10.9
    # the aliasing window stays in one monotone branch of sin^2(m theta), so no shallow circuits
    assert i["mlae_window_in_one_branch"] == (True, True)
    assert round(i["mlae_branch_margin_rad"][0], 3) == 0.392             # m = 11 (2026-12-20). 0.553 at m = 7, 0.035 at m = 5
    assert round(old["mlae_branch_margin_rad"][0], 3) == 0.035           # "0.035 rad from its edge"
    # Suzuki LIS k = 0..K would need 2.5x more circuits at m = 11 (a sensitivity. 2.3x at m = 7, 2.1x at m = 5)
    assert round(i["mlae_lis_constant"][0], 1) == 2.5
    # eps_l at the deepest MLAE circuit (not printed. The 2028 benchmark prints the Hadamard-test value at D = 600)
    assert all(0.99e-6 < e < 1.25e-6 for e in i["mlae_epsilon_l_deepest"])



def test_mlae_as_printed(tex):
    if tex is None:
        pytest.skip("chapter .tex not on disk")
    # E30 cap pass: the Grover-iterate and reflection-register itemization is condensed to its totals
    # style pass 2026-10-08: retired, the sentence was cut (rule 1/2); the value stays pinned on the model
    # retired 2026-11-13: sentence cut in the accepted cut pass (CUT3) -- "$3$ above $D=128$"
    for frag in ("the 2028 target allows $m_{\\max}=13$ at "
                 "$D=10^{2}$ and only the plain test above $D=418$",   # re-pinned 2026-12-20 (4-T AND)
                 "MLAE circuits at $D=10^{2}$ ($m_{\\max}=11$, $8.3\\times 10^{4}$ T each)",   # longest circuit, now box only
                 # retired 2026-11-13: sentence cut in the accepted cut pass (CUT3) -- "$0.035$ rad from the edge"
                 # R3 (2026-12-20): the one-branch bound holds at m = 11 and not at 13, so the cap
                 # re-pinned 2026-12-24 (markup card): was 'The bound on <O> does so at $m=11$ but not $13$, so we limit $m_{\\max}$ to $11$.'
                 "at $m=11$ but not $13$ (cf.~\\cite{arxiv_1904_10246}). We thus limit $m_{\\max}$ to $11$",
                 # re-pinned 2026-12-24 (markup card): the inline count '(lambda/|<O>|)^2 (eps m_max)^{-2} circuits per operator' is now a pointer to Eq. Nshot11
                 "the Cram\\'er--Rao count of Eq.~\\eqref{eq:Nshot11} holds with unit prefactor",
                 "\\cite{arxiv_1904_10246,arxiv_2012_03348}"):
        assert frag in tex, frag
    assert "$m_{\\max}=7$" not in tex and "0.005 rad" not in tex

# ------------------------------------------------- R14 item 2: option A, 0nubb by projection

def test_0nubb_projection_route(a, r33, rcd, tex):
    i = r33.intermediates
    # N_proj = 2 (parent preparation + daughter projection) is what the survey already prices:
    # each pair's T equals 2 x N_Trotter x N_orb^4 x c_T at that doubled rotation count
    assert i["n_proj_pairs"] == 2 and i["n_registers_pairs"] == 1
    nt = i["n_trotter"]
    n = 2 * nt[1] * 53854                                      # jj44 strings per step (was 11^4)
    _is(i["prep_jj44"][1], n * c.t_per_rotation(c.eps_rot_for(n)))
    # the projection readout: 25 (lambda/|M|)^2 runs per element at eps = 0.1
    _is(i["shots_0nubb_per_lambda_over_m_sq"], 25.0)
    if tex is not None:
        assert "QPE-based overlap estimator" not in tex and "algorithmically equivalent alternative" not in tex
        assert "with probability $|M/\\lambda|^2$" in tex
        assert "$(\\lambda/|M|)^2/(4\\epsilon^2)$ runs" in tex   # re-pinned 2026-12-24 (markup card): the evaluated '$25\\,(\\lambda/|M|)^2$ at $\\epsilon=0.1$' was cut, the formula stays (25 is pinned on the model above)
        assert "$N_{\\rm proj}=2$ for the $\\beta\\beta$ pairs and $1$ for $\\mu\\to e$" in tex     # style pass: wording
        assert "N_{\\rm reg}" not in tex and "two registers" not in tex and "held at once" not in tex
        assert "4\\,N_{\\rm orb} \\;+\\; N_{\\rm anc} & \\text{(JW second quantization, one register" in tex


# ------------------------------------------------------------- 2033 register

def test_2033_registers(a, r33):
    i = r33.intermediates
    assert i["system_qubits"] == 24               # "~24 system qubits for 27Al (sd shell)"  app11:134
    # R14 option A: one register per pair (was 80, 88, 128, 216 for two)
    assert i["register_pf"] == 40                 # "~40 for the 48Ca/48Ti pair"             app11:134
    assert i["register_jj44"] == 44               # "~44 for the 76Ge/76Se pair"             app11:134
    assert i["register_jj55"] == 64
    # R15 ruling 3: Mo/Ru = jj44 protons (22) + jj55 neutrons (32) = 54 modes, N_orb 13.5 (was 27, 108)
    assert i["register_mo_ru_modes"] == (22, 32)
    assert i["n_orb_mo_ru"] == 13.5 and i["register_mo_ru"] == 54
    # per-species state counts behind every single-register cell: sd 12, pf 20, jj44 22, jj55 32
    assert {k: len(ch3.shell_states(k)) for k in ch3.SHELLS} == dict(sd=12, pf=20, jj44=22, jj55=32,
                                                                     f7p3=12, f7p3p1=14)    # r25 R7 ladder
    for key, n_orb in (("sd", a.n_orb_sd.value), ("pf", a.n_orb_pf.value), ("jj44", a.n_orb_jj44.value),
                       ("jj55", a.n_orb_jj55.value)):
        assert 2 * len(ch3.shell_states(key)) == 4 * n_orb, key
    # card R4-ch03-N08-F (2026-12-22): the counted workspace replaces the allowance 50-150. Each counted row takes
    # its own count, and n_anc is the band of those counts, the printed "N_anc = 38-60"
    assert i["n_anc"] == a.n_anc.value == i["workspace_counted_band"] == (38, 60)
    assert i["n_anc_al_sd"] == (39, 53) and i["workspace_counted"] == dict(
        al_sd=(39, 53), pf=(41, 58), jj44=(41, 58), mo_ru=(42, 59), jj55=(43, 60), f7p3=(38, 50))
    assert i["lq_sum"] == (63, 77)                # 2033 target "Logical qubits & 63-77" (was 74-174)
    assert r33.lq == (63, 77) and r33.lq[1] <= 250
    assert i["survey_lq_max"] == 102 <= 200       # jj44 high end (was 194 at the allowance)
    assert i["n_anc_allowance_superseded_2026_12_22"] == ch3.N_ANC_ALLOWANCE_BEFORE_N08F["2033"] == (50, 150)
    assert i["lq_allowance_superseded_2026_12_22"] == dict(
        al_sd=(74, 174), pf=(90, 190), jj44=(94, 194), mo_ru=(104, 204), jj55=(114, 214))



def test_2033_heavier_pairs_lq(rcd, tex):
    # "The heavier jj55 pairs (64 system qubits) and the 100Mo/100Ru pair (54 ...) sit at ~100-210 LQ"
    i = rcd.intermediates
    # card R4-ch03-N08-F (2026-12-22): counted registers, were (114, 214) and (104, 204) at the allowance 50-150
    assert i["lq_jj55"] == (107, 124) and i["lq_mo_ru"] == (96, 113)
    assert min(i["lq_mo_ru"][0], i["lq_jj55"][0]) == 96 and max(i["lq_mo_ru"][1], i["lq_jj55"][1]) == 124
    if tex is not None:
        # markup board C3-5, 2026-11-06: the registers moved into the survey table
        assert "$^{100}$Mo/Ru & $jj44$, $jj55$ & 54 & 96--113" in tex      # card R4-ch03-N08-F: was 104--204
        assert "11 + 16 = 27" not in tex and "$108$ system" not in tex

# ------------------------------------------------------------ 2033 hard ops

def test_2033_al_sd_cell(r33):
    i = r33.intermediates
    _rng(i["prep_al_sd"], (9.5e8, 1.9e9), 0.05)                    # table "9.5e8-1.9e9"; RV1118-3d 2026-11-18: 27Al at the USDB gap 2.33 MeV (was 1.1-4.7e9 on the 1-2 MeV band)
    _rng(i["al27_prep_t_generic_band"], (1.1166e9, 4.6527e9), 1e-3)   # the 1-2 MeV band, kept as the record
    _rng(i["fraction_of_envelope_prep"], (0.95, 1.9), 0.05)        # "0.95--1.9" in the table; was 1.1-4.7
    # R15 ruling 4: one controlled query, Gamma = 12900 (selection rules) / 49140 (dense), in the prep circuit
    assert i["gamma_ins_sd"] == (12900, 49140)
    lo, hi = i["insertion_sd_counts"]
    # ruling 2026-12-19 (R2) applied to the 2033 shot (2026-12-21): one state's element, no PREPARE^dag (was 2 x)
    assert (lo["k"], lo["n_rot"], lo["n_toffoli"], lo["unprepare"]) == (14, 16383, 12899, False)
    assert (hi["k"], hi["n_rot"], hi["n_toffoli"], hi["unprepare"]) == (16, 65535, 49139, False)
    _is(lo["n_rot_circuit"], ch3.survey(ch3.Assumptions())["al_sd"]["n_rot"][0] + 16383)
    _is(lo["eps_rot"], math.sqrt(1e-2 / lo["n_rot_circuit"]))
    _rng(i["insertion_sd"], (5.0e5, 2.0e6), 0.02)                  # "5.0e5-2.0e6 T", no PREPARE^dag (2026-12-21, was 9.5e5-3.9e6); "9.5e5-3.9e6 T" at 4 T per AND (2026-12-20, was 9.9e5-4.0e6); RV1118-3d 2026-11-18: 27Al at the USDB gap 2.33 MeV (was 9.9e5-4.1e6)
    _rng(i["t_per_shot"], (9.6e8, 2.0e9), 0.05)                    # box "9.6e8-2.0e9 T"; RV1118-3d 2026-11-18: 27Al at the USDB gap 2.33 MeV (was 1.1e9-4.7e9)
    _rng(i["t_per_shot"], (9.55446e8, 1.951991e9), 1e-3)           # no PREPARE^dag 2026-12-21 (was 9.55948e8-1.954028e9); was 1.11760e9-4.65696e9 (2026-11-13); 1.0537e8-4.4036e8
    _rng(i["fraction_of_envelope_total"], (0.96, 2.0), 0.05)       # "0.96-2.0x the 2033 target"; was 1.1-4.7
    # insertion share of the shot: "preparation + 0.05-0.1% for the insertion query" (2026-12-21: was 0.1-0.2%
    # with PREPARE^dag; 0.09% before)
    share = tuple(t / p - 1 for t, p in zip(i["t_per_shot"], i["prep_al_sd"]))
    assert (ch3.round_sig(100 * share[0], 1), ch3.round_sig(100 * share[1], 1)) == (0.05, 0.1)
    assert 1e9 < r33.hard_ops[1] < 3e9                             # RV1118-3d: near (within 3x), was 4.7x
    assert r33.hard_ops == i["t_per_shot"]
    _is(r33.breakdown_total(), i["t_per_shot"][0])
    _rng(i["eps_l"], (5.1230e-11, 1.04663e-10), 1e-3)                # "5.1e-11-1.0e-10"; no PREPARE^dag 2026-12-21 (was 5.1176e-11, 1.04608e-10); RV1118-3d 2026-11-18: 27Al at the USDB gap 2.33 MeV (was 2.1-8.9e-11)
    assert r33.epsilon_l == i["eps_l"]



def test_2033_valence_pairs(r33):
    i = r33.intermediates
    # re-pinned 2026-11-13 (Pauli-string Trotter step): pf 82940 and jj44 53854 strings per step (pf now above jj44); old values in comments
    _rng(i["prep_pf"], (1.5462e10, 6.4246e10), 1e-3)     # "1.5-6.4e10 (pf)"; was 1.754e9-7.305e9
    _rng(i["prep_jj44"], (9.9185e9, 4.1231e10), 1e-3)    # "9.9e9-4.1e10 (jj44)"; was 2.597e9-1.081e10
    _rng(i["multiple_pf"], (15.5, 64), 0.03)             # "x15-64"; was x1.8-7.3
    _rng(i["multiple_jj44"], (9.9, 41), 0.03)            # "x9.9-41"; was x2.6-11
    _rng(i["near_miss_multiple"], (15.5, 64), 0.03)      # R16: pf alone (now a co-design row); was 1.8-7.3
    assert i["near_miss_multiple"] == i["multiple_pf"]
    assert i["codesign_multiple_jj44"] == i["multiple_jj44"]   # R16: jj44 relabelled co-design
    _rng(i["eps_l_pf_jj44"], (1.56e-12, 1.01e-11), 0.02) # "1.6e-12-1.0e-11 (pf/jj44)"; re-pinned 2026-11-13 (Pauli-string Trotter step), band over both pairs, was 9.2e-12-5.7e-11
    assert i["multiple_pf"][0] > 1                        # "one cell fits across its full band and the rest exceed it"
    # the pair carries "the same factor of two" as the others (same N_rot per register, doubled)
    n = i["n_trotter"][0] * 82940
    _is(i["prep_pf"][0], 2 * n * c.t_per_rotation(c.eps_rot_for(2 * n)))
    # the exact products, each end at its own eps: 6.4246e10 and 4.1231e10, printed 6.4e10 / 4.1e10 (were 7.3e9 / 1.1e10)
    n = 2 * 4000 * math.pi * 53854
    _is(i["prep_jj44"][1], n * c.t_per_rotation(c.eps_rot_for(n)))
    assert ch3.round_sig(i["prep_pf"][1]) == 6.4e10 and ch3.round_sig(i["prep_jj44"][1]) == 4.1e10


def test_2033_jj44_with_insertion_crosses_ten(r33):
    # the sd headline is prep + insertion; the same convention on the jj44 pair (derived insertion, R15)
    i = r33.intermediates
    s = ch3.survey(ch3.Assumptions())["jj44"]
    for end in (0, 1):
        q = s["ins_counts"][end]
        _is(i["prep_plus_insertion_jj44"][end], q["n_rot_circuit"] * q["c_T"] + q["t_toffoli"])
        assert i["prep_plus_insertion_jj44"][end] > i["prep_jj44"][end]
    assert i["multiple_jj44_with_insertion"][1] > 10       # crosses the >~10x co-design line of main-overview:106
    assert i["multiple_jj44"][1] > 10                        # R-TOL: prep alone 10.8x; R16 ruling: co-design



def test_2033_operator_insertion_is_subdominant(r33):
    # R15 ruling 4: one controlled BE query of the 0nubb operator in the jj44 register (derived here)
    i = r33.intermediates
    assert i["terms_ins_jj44"] == (2501, 53361) and 53361 == math.comb(22, 2) ** 2
    assert i["gamma_ins_jj44"] == (16 * 2501, 16 * 53361) == (40016, 853776)
    lo = i["insertion_jj44_counts"][0]
    assert (lo["k"], lo["n_rot"], lo["n_toffoli"]) == (16, 2 * 65535, 40015)
    # 4-T AND (2026-12-20): 4.002e6-4.153e6 and 6.49e7-6.73e7 (were 4.122e6-4.273e6 and 6.746e7-6.986e7 at 7 T;
    # re-pinned 2026-11-13 (Pauli-string Trotter step): tighter eps_rot; was 3.98e6-4.13e6 and 6.52e7-6.76e7)
    _rng(i["insertion_jj44"], (4.002e6, 4.153e6), 1e-3)
    _rng(i["insertion_jj44_dense"], (6.490e7, 6.730e7), 1e-3)
    assert i["insertion_fraction_of_jj44_prep"][1] < 0.05        # "sub-dominant but not zero"
    assert i["insertion_sd"][1] < i["prep_al_sd"][0]
    # re-pinned 2026-11-13 (Pauli-string Trotter step): the shares fall with the larger preparation (old values in comments)
    lo, hi = i["insertion_fraction_of_jj44_prep"]                # "0.01-0.04% of the pair preparation" (was 0.04-0.2%)
    assert (ch3.round_sig(100 * lo, 1), ch3.round_sig(100 * hi, 1)) == (0.01, 0.04)
    lo, hi = i["insertion_fraction_near_miss"]                   # pf alone (R16), not printed (was 0.06-0.2%)
    assert (ch3.round_sig(100 * lo, 1), ch3.round_sig(100 * hi, 1)) == (0.007, 0.03)
    lo, hi = i["insertion_fraction_pf_jj44"]                     # main-overview "all but 0.007-0.04%" (was 0.04-0.2%)
    assert (ch3.round_sig(100 * lo, 1), ch3.round_sig(100 * hi, 1)) == (0.007, 0.04)
    # the other pairs (not printed): pf 62208, jj55 158592, Mo/Ru 78176 strings
    ins = i["insertions"]
    assert (ins["pf"]["gamma"]["gamma"], ins["jj55"]["gamma"]["gamma"], ins["mo_ru"]["gamma"]["gamma"]) == \
        (62208, 158592, 78176)
    assert all(v["share"][0] < 0.01 for v in ins.values())



def test_2033_jj55_codesign_pairs(r33):
    i = r33.intermediates
    # re-pinned 2026-11-13 (Pauli-string Trotter step): 216072 strings per step (old values in comments)
    _rng(i["multiple_jj55"], (41.4, 172), 0.02)              # "x41-170"; was x12-50
    _rng(i["multiple_jj55_large_gap"], (20.3, 41.4), 0.02)   # "x20-41 at Delta = 4 MeV"; was x6-12
    n = 2 * (math.pi * 250 / 0.5) * 216072
    _is(i["multiple_jj55_large_gap"][0], n * c.t_per_rotation(c.eps_rot_for(n)) / 1e9)   # 20.29 exact (was 5.95)
    _rng(i["eps_l_jj55"], (5.82e-13, 2.42e-12), 0.03)        # "5.8e-13-2.4e-12 (jj55)"; was 2.0-8.2e-12


def test_2033_mo_ru_generic_gap(r33):
    # R15 ruling 3: 54 modes; re-pinned 2026-11-13 (Pauli-string Trotter step): 114909 strings per step (was 13.5^4 = 33215 rotations)
    i = r33.intermediates
    _rng(i["multiple_mo_ru"], (21.6, 90), 0.02)               # "x22-90 at the generic gap band"; was x6-25
    _rng(i["codesign_multiple"], (41.4, 172), 0.02)           # jj55 alone: "x41-170"; was x12-50
    _rng(i["multiple_mo_ru_large_gap"], (10.6, 21.6), 0.02)   # "x11-22 for a large gap"; was x3-6
    assert i["multiple_mo_ru"][1] < i["multiple_jj55"][1]                       # cheaper than a jj55 pair
    assert i["multiple_mo_ru_large_gap"][1] < i["near_miss_multiple"][1]        # large gap below the pf band
    assert i["multiple_mo_ru_large_gap"][0] > 10                                # 2026-11-13: co-design at every gap (was a near miss at 4 MeV, and straddled 10x at the generic band)
    _rng(ch3.prep_t(a_default(), 2, 114909, (4.0, 4.0)), (1.0601e10, 2.1617e10), 1e-3)   # was 2.957e9-6.034e9
    # 2026-11-13 ruling (2): the measured 0+ gaps, ENSDF 0.695 (100Mo) and 1.130 MeV (100Ru), each projection at its
    # own gap: x51-100 (the chapter printed x14-29, which the N_orb^4 step reproduced: 14.36-29.28)
    assert i["gaps_mo_ru_measured"] == (0.695, 1.130)
    _rng(i["multiple_mo_ru_measured_gaps"], (51.408, 104.745), 1e-3)
    assert ch3.print_range(i["multiple_mo_ru_measured_gaps"]) == "51--100"
    for e, cp in ((0, math.pi), (1, 2 * math.pi)):
        n = cp * (1e3 / 0.695 + 1e3 / 1.130) / 0.5 * 114909
        _is(i["prep_mo_ru_measured_gaps"][e], n * c.t_per_rotation(c.eps_rot_for(n)))



def a_default():
    return ch3.Assumptions()


def test_2033_mo_ru_small_gap(r33):
    # "x90-180 at a Delta = 0.5 MeV small-gap end"; R11 (A) Stated gap; re-pinned 2026-11-13 (Pauli-string Trotter step), was x25-51
    i = r33.intermediates
    _rng(i["multiple_mo_ru_small_gap"], (89.79, 182.9), 0.01)
    assert i["multiple_mo_ru_small_gap"][0] > 10                  # small gap: co-design
    _rng(i["eps_l_mo_ru"], (1.11e-12, 4.63e-12), 0.03)        # "1.1-4.6e-12 (100Mo/Ru)"; re-pinned 2026-11-13 (Pauli-string Trotter step), was 4.0e-12-1.7e-11



def test_2033_prep_lever(r33):
    i = r33.intermediates
    # "A preparation algorithm that improves ... by a factor of ten ... the top of the jj44 band ...
    #  sits just over it, by about 1%"  app11:163. The x10 shorter circuit gets its own eps (R-TOL).
    n = 2 * 4000 * math.pi / 10 * 53854
    _is(i["jj44_worst_after_lever"], n * c.t_per_rotation(c.eps_rot_for(n)) / 1e9)
    # re-pinned 2026-11-13 (Pauli-string Trotter step): the jj44 top after the lever is 3.86x (was 1.01x, "by about 1%"); the chapter now quotes 27Al and pf
    assert 3.8 < i["jj44_worst_after_lever"] < 3.9
    assert i["jj44_worst_after_lever"] < i["multiple_jj44"][1] / 10   # "slightly more than that factor"
    al = ch3.survey(a_default())["al_sd"]["multiple_after_lever"]       # "0.09-0.18 times the 2033 target"
    _rng(al, (0.088842, 0.18169), 1e-3)                                # RV1118-3d 2026-11-18: 27Al at the USDB gap 2.33 MeV; was 0.10392-0.43431
    _rng(i["pf_after_lever"], (1.4, 6.0), 0.05)                      # "1.4-6 times"; was 0.16-0.68
    # the 100Mo lever (not printed since the cut pass): 0.99-17 (was 0.28-4.8), generic 2.0-8.4 (was 0.56-2.4)
    _rng(i["mo_ru_after_lever"], (0.99115, 17.187), 1e-3)
    _rng(i["mo_ru_after_lever_generic"], (2.0238, 8.4274), 1e-3)


def test_2033_shots_wall_time_campaign(r33):
    i = r33.intermediates
    assert i["shots_per_operator"] == (100, 400)           # "eps^-2 ~ 100-400 shots per operator"  app11:92
    assert i["shots_mu2e_bare"] == 6 * 400 == 2400
    assert i["shots_survey_per_scan"] == 6 * 400 + 15 * 100 == 3900     # record: one pass over the survey
    # times the derived 27Al sd dipole factor, identity subtracted (R15), upper end of the any-state band
    f = i["al27_dipole_shot_factor"]
    assert round(f, 2) == 1.45
    _is(i["shots_mu2e_per_scan"], 2400 * f)
    _rng(i["shots_with_basis_scans"], (4800 * f, 7200 * f), 1e-12)
    # r17: Result.shots spans the 2-3 basis-cutoff scans (R15: one scan to three, kept as a record)
    assert r33.shots == i["shots"] == i["shots_campaign"] and i["shots_pre_r25"] == i["shots_with_basis_scans"]
    _rng(i["shots_one_to_three"], (2400 * f, 7200 * f), 1e-12)
    assert ch3.round_sig(i["shots_r14"]) == 1.4e4                      # R14 record
    assert i["shots_box_reading_pre_r11"] == (2000, 8000)   # the retired "~2-8e3" = (100-400) x 20
    assert i["survey_elements_sum"] == 21                   # 6 + 5x3, quoted as "~20"
    assert 42 <= i["subroutine_calls"][0] <= 50 <= i["subroutine_calls"][1] <= 63   # "~50"
    # 1 us per T-gate on 1.118e9-4.657e9 T -> 1118-4657 s: "~19-78 min" (re-pinned 2026-11-13 (Pauli-string Trotter step); was 1.8-7.3 min)
    assert round(i["t_shot_s"][0] / 60) == 16 and round(i["t_shot_s"][1] / 60) == 33   # RV1118-3d 2026-11-18: 27Al at the USDB gap 2.33 MeV; was 19, 78
    _rng(i["t_shot_s"], (r33.hard_ops[0] / 1e6 + 1e-4, r33.hard_ops[1] / 1e6 + 1e-4), 1e-12)   # r25 + 0.1 ms
    # pre-r25 record: six categories at the dipole factor, 2-3 scans (8.5 d-1.8 mo)
    _rng(i["wall_time_s_pre_r25"], (4800 * f * i["t_shot_s"][0], 7200 * f * i["t_shot_s"][1]), 1e-12)
    _rng(i["wall_time_one_scan_s"], (2400 * f * i["t_shot_s"][0], 7200 * f * i["t_shot_s"][1]), 1e-12)
    # r25: Result.shots / wall_time_s are the campaign (SD element, direct readout, over p, 2-3 scans)
    assert r33.shots == i["shots_campaign"] and r33.wall_time_s == i["wall_campaign_s"]



def test_2033_shots_as_printed(a, r33, tex):
    """r25 (shot audit, R1/R2 and the Ch. 3 rulings of 2026-10-02): the SD element sets the shots."""
    i = r33.intermediates
    d = ch3.al27_dipole_sd(a)
    # SI elements pinned classically: the any-state band is +/-0.61%
    assert round(100 * i["si_pinned_fraction"], 2) == 0.61
    # 2026-10-09 (author ruling, batch 1 item 8): <O_SD> = 0.36681, <S_p> = 0.32620, Var(O_SD) = 0.45116 and
    # p = 0.27359 computed in the USDB sd ground state (applications/ch03_mu2e_0nubb/gaps/al27_sd.py); 2 <S_p> o_0d = 0.3646 is the record
    _rng(i["o_sd"], (0.36681, 0.36681), 1e-12)
    assert round(i["sd_element_from_spin_check"], 4) == 0.3646 and round(2 * 0.32620 * d["o_0d"], 4) == 0.3646
    assert a.sd_element_expectation.prov is c.Provenance.ASSUMED and "COMPUTED" in a.sd_element_expectation.note
    # Hadamard-test factor (lambda'/<O_SD>)^2 = 84 (was 79-101 on the audit band)
    assert tuple(round(x) for x in i["sd_hadamard_factor"]) == (84, 84)
    # direct readout: var / (eps <O_SD>)^2 = 1.34e3, over p = 0.274: 4.9e3 per Hamiltonian (were 2.77-3.56e3, 5.5-7.1e3)
    _rng(i["sd_shots_per_hamiltonian_p1"], tuple(0.45116 / (0.05 * o) ** 2 for o in i["o_sd"]), 1e-12)
    assert tuple(round(x) for x in i["sd_shots_per_hamiltonian_p1"]) == (1341, 1341)
    _rng(i["sd_shots_per_hamiltonian"], _div(i["sd_shots_per_hamiltonian_p1"], 0.27359), 1e-12)
    _rng(i["shots_first_result"], i["sd_shots_per_hamiltonian"], 1e-12)
    _rng(i["shots_campaign"], (2 * i["sd_shots_per_hamiltonian"][0], 3 * i["sd_shots_per_hamiltonian"][1]), 1e-12)
    assert tuple(ch3.round_sig(x) for x in i["shots_campaign"]) == (9.8e3, 1.5e4)
    # record added 2026-12-28: a Hadamard test at the bare lambda' needs (lambda'/<O_SD>)^2 eps^-2 / p shots, the
    # direct readout var / (eps <O_SD>)^2 / p. The ratio lambda'^2 / var is 25.2, and the 2-3 Hamiltonian campaign
    # at that count takes 1.5-4.6 times the five-year window (7.5-23 years)
    for e in (0, 1):
        _is(i["sd_hadamard_over_direct_shots"][e], i["sd_hadamard_factor"][e] / 0.05 ** 2 / i["sd_shots_per_hamiltonian_p1"][e])
        _is(i["sd_hadamard_over_direct_shots"][e], d["lam_lcu"] ** 2 / a.direct_readout_variance.value)
        _is(i["sd_hadamard_shots_per_hamiltonian"][e], i["sd_hadamard_over_direct_shots"][e] * i["sd_shots_per_hamiltonian"][e])
        _is(i["wall_campaign_sd_hadamard_s"][e], i["sd_hadamard_over_direct_shots"][e] * i["wall_campaign_s"][e])
        _is(i["campaign_sd_hadamard_fraction_of_horizon"][e], i["wall_campaign_sd_hadamard_s"][e] / (5 * ch3.YEAR_S))
    assert tuple(round(x, 1) for x in i["sd_hadamard_over_direct_shots"]) == (25.2, 25.2)
    assert tuple(ch3.round_sig(x) for x in i["sd_hadamard_shots_per_hamiltonian"]) == (1.2e5, 1.2e5)
    assert tuple(round(x, 1) for x in i["campaign_sd_hadamard_fraction_of_horizon"]) == (1.5, 4.6)
    assert all(f > 1 for f in i["campaign_sd_hadamard_fraction_of_horizon"])          # past the window at both ends
    if tex is None:
        pytest.skip("chapter .tex not on disk")
    # pinned 2026-12-28 with the record above
    assert "A Hadamard test on them at the bare $\\lambda$ needs about $25$ times the shots, past the five-year window." in tex
    # style pass 2026-10-08: box rows hold quantity and value only (rule 10); numbers unchanged
    # re-pinned 2026-12-23 (markup cards): the Shots row is folded into the First result and Campaign rows;
    # was '$4.9\times 10^{3}$ per $\hat H_k$; $9.8\times 10^{3}$--$1.5\times 10^{4}$ over all $\hat H_k$'
    assert ("First result & one $\\hat H_k$, $5\\%$ on the spin-dependent element: $4.9\\times 10^{3}$ shots \\\\" in tex
            and "Campaign & $2$--$3$ $\\hat H_k$: $9.8\\times 10^{3}$--$1.5\\times 10^{4}$ shots \\\\" in tex)
    # re-pinned 2026-12-23 (markup cards): the T-depth row moved to the prose; was 'T-depth & $8.0...$'
    assert "$\\sim 16$--$33$ min per shot" in tex and "which gives a T-depth of $8.0\\times 10^{7}$--$1.6\\times 10^{8}$" in tex   # RV1118-3d 2026-11-18: 27Al at the USDB gap 2.33 MeV
    assert ch3.printed(a)["t_shot_min_2033:box"] in tex
    # prose pin retired 2026-12-23 (markup card, sentence cut from the chapter): the 'Above the 2033 target' box row with the converged $^{27}$Al multiple; multiple_flagship stays pinned on the model
    # MD1117-7 2026-11-17: was 'Flagship $^{27}$Al & $e_{\max}{=}8$--$10$: $\approx 700$--$1100$ system qubits, $\times ...$ the 2033 target'; the qubits stay in the prose
    # card R4-ch03-N04-F, 2026-12-22: the sentence cites the 27Al calculation that fixes e_max = 10
    # MD1229-10 (b), 2026-12-29: the prose no longer prints the 700-1100 system qubits (lq of the codesign record stays pinned on the model)
    assert "The converged chiral-EFT $^{27}$Al element~\\cite{arxiv_2412_04545} needs at least" in tex
    assert "(all six categories at the dipole's shot factor)" not in tex and "estimand;" not in tex
    assert "per basis scan" not in tex
    assert "2$--$8\\times 10^{3}$ across the survey" not in tex
    assert "fixes the dipole operator to within $\\pm 0.6\\%$" in tex


def test_2033_tiers_depth_and_walls(a, r33, tex):
    """r25 (R1, R9, R10): first result and campaign on one machine; T-depth at G = 12 (factory.json)."""
    i = r33.intermediates
    day, month, yr = 86400, ch3.YEAR_S / 12, ch3.YEAR_S
    assert a.trotter_concurrency.value == 12
    # T-depth = N_rot c_T / G + insertion tail; G = 1 returns the T-count; G = 10: 1.12e8-4.66e8 (re-pinned 2026-11-13 (Pauli-string Trotter step); old in comments)
    _rng(i["t_depth_gate_by_gate"], r33.hard_ops, 1e-9)
    assert tuple(ch3.round_sig(x, 3) for x in i["t_depth_g10"]) == (9.55e7, 1.95e8)     # no PREPARE^dag 2026-12-21 (was 9.57e7, 1.96e8); RV1118-3d 2026-11-18: 27Al at the USDB gap 2.33 MeV; was 1.12e8, 4.66e8
    assert tuple(ch3.round_sig(x) for x in i["t_depth_per_shot"]) == (8.0e7, 1.6e8)     # RV1118-3d 2026-11-18: 27Al at the USDB gap 2.33 MeV; was 9.3e7, 3.9e8
    assert all(12.0 < f < 12.01 for f in i["f_star_per_end"])        # >= 10: the baseline holds (2026-12-21, no P^dag tail: was 11.9-12.0; 11.7-11.9 before)
    # walls: shots x (max(N_T t_g, D_T t_r) + 0.1 ms); here the T supply binds
    for key, shots in (("wall_first_result_s", i["shots_first_result"]), ("wall_campaign_s", i["shots_campaign"])):
        _rng(i[key], (shots[0] * i["t_shot_s"][0], shots[1] * i["t_shot_s"][1]), 1e-12)
    # re-pinned 2026-11-13 (Pauli-string Trotter step): walls x~10 (old values in comments)
    # RV1118-3d 2026-11-18: 27Al at the USDB gap 2.33 MeV: first result 54-110 d (was 63-260), campaign 110-330 d (was 130 d-2.2 yr), 18% of the window (was 43%)
    assert (round(i["wall_first_result_s"][0] / day), round(i["wall_first_result_s"][1] / day, -1)) == (54, 110)
    assert round(i["wall_campaign_s"][0] / day, -1) == 110 and round(i["wall_campaign_s"][1] / day, -1) == 330
    assert round(100 * i["wall_fraction_of_horizon"][1]) == 18 and i["wall_fits_horizon_on_one_machine"]
    # gate by gate (G = 1): campaign floor 3.0-9.1 yr (was 3.5-22 yr)
    assert round(i["floor_wall_gate_by_gate_s"][0] / yr, 1) == 3.0
    assert round(i["floor_wall_gate_by_gate_s"][1] / yr, 1) == 9.1
    # the p sensitivity band (0.1-0.9) is retired now that p is computed; R1's generic 30% on SD: 136 shots, 4.0-17 h
    assert "wall_campaign_p_band_s" not in i and not hasattr(a, "projection_success_band")
    assert tuple(round(x) for x in i["shots_first_result_at_30pct"]) == (136, 136)
    assert round(i["wall_first_result_at_30pct_s"][0] / 3600) == 36      # RV1118-3d 2026-11-18: 27Al at the USDB gap 2.33 MeV; was 42 h
    assert round(i["wall_first_result_at_30pct_s"][1] / 3600) == 74      # RV1118-3d 2026-11-18: 27Al at the USDB gap 2.33 MeV; was 176 h
    # exports (campaign run), via common.depth_exports
    ex = c.depth_exports(r33.hard_ops, i["t_depth_per_shot"], i["shots_campaign"], a.t_gate_s, a.shot_overhead_s)
    for k in ("t_depth_per_shot", "f_star", "floor_wall_s", "factories_for_1yr"):
        assert i[k] == ex[k], k
    assert tuple(round(x, 2) for x in i["factories_for_1yr"]) == (2.97, 9.10)     # 2026-12-21 (no P^dag tail): was 2.97, 9.11; RV1118-3d 2026-11-18: 27Al at the USDB gap 2.33 MeV; was 3.47, 21.70
    if tex is None:
        pytest.skip("chapter .tex not on disk")
    # re-pinned 2026-12-23 (markup cards): both walls are on the Wall time row; were 'one $\hat H_k$, ... element:
    # $\approx 54$--$110$ days \\' (First result row) and '$\approx 110$--$330$ days ($2$--$3$ scans)'
    for frag in ("first result $\\approx 54$--$110$ days, campaign $\\approx 110$--$330$ days \\\\",   # RV1118-3d   # referee M2: SD element only
                 "Campaign & $2$--$3$ $\\hat H_k$: ",   # the campaign is the $2$--$3$ scans
                 "takes at most $18\\%$ of the five-year window on one machine",   # RV1118-3d     # style pass: rule 7 wording
                 "no number of factories brings the campaign below $3.0$--$9.1$ years"):   # RV1118-3d   # re-pinned 2026-11-13
        assert frag in tex, frag
    assert "8.5$ days" not in tex and "$2.9\\%$" not in tex


def test_simplified_0nubb_rows(a, r33, tex):
    """r25 R7 (simplobs.json Ch. 3, reproduced): 48Ca first light in f7/2 p3/2, then f7/2 p3/2 p1/2 by Rabi,
    full pf by Rabi a near miss; 76Ge past 2033."""
    sim = r33.intermediates["simplified_0nubb"]
    day, yr = 86400, ch3.YEAR_S
    b, bp, h, apf = sim["f7p3_projection"], sim["f7p3p1_rabi"], sim["pf_rabi"], sim["pf_projection_0plus"]
    # card R4-ch03-N08-F (2026-12-22): f7p3 is counted, 62-74 (was 74-174). The two Rabi rows have no count and
    # take modes + the band of the counted rows, 38-60 (were 78-178 and 90-190 at the allowance 50-150)
    assert b["lq"] == b["register_count"]["lq"] == (62, 74) and b["register_count"]["workspace"] == (38, 50)
    assert bp["lq"] == (28 + a.n_anc.lo, 28 + a.n_anc.hi) == (66, 88)
    assert h["lq"] == (40 + a.n_anc.lo, 40 + a.n_anc.hi) == (78, 100)
    assert b["gamma"] == 7104 and apf["gamma"] == 62208
    # referee M3 (2026-10-05): each space at its own KB3G 0+ gaps (was ENSDF: 3563.3-7126.7 steps, 1.194-2.436e8 T,
    # 20-40 d; kept as t_at_ensdf_gaps)
    assert b["gaps"] == (6.100132, 3.684720) and apf["gaps"] == (5.174846, 4.264629)
    _rng(b["n_trotter"], (2735.2, 5470.4), 1e-4)
    # re-pinned 2026-11-13 (Pauli-string Trotter step): f7p3 9620, f7p3p1 18230, pf 82940 strings per step (old values in comments)
    _rng(b["t"], (7.1604e8, 1.4618e9), 2e-3)                    # was 9.098e7-1.856e8
    _rng(b["t_at_ensdf_gaps"], (9.403e8, 1.9194e9), 2e-3)       # was 1.194e8-2.436e8
    assert round(b["shots"][0]) == 109766 and round(b["wall_s"][0] / yr, 1) == 2.5 and round(b["wall_s"][1] / yr, 1) == 5.1   # was 116-236 d
    _rng(bp["t"], (3.5412e9, 5.7959e9), 2e-3)                   # was 6.753e8-9.582e8
    assert round(bp["n_qdrift"][0], -4) == 9.79e6                   # was 1.33e6
    # E29 (verifier, R10): the qDRIFT samples run one at a time, D_T = N_trot c_T / 12 + N_q c_T
    for r_ in (b, bp, h):
        for e in (0, 1):
            assert r_["wall_s"][e] >= r_["wall_t_supply_s"][e] * (1 - 1e-12)
            assert r_["f_star_per_end"][e] == pytest.approx(r_["t"][e] / r_["t_depth"][e])
    _rng(bp["t_depth"], (5.507e8, 7.422e8), 1e-2)                                                  # was 3.0e8-3.26e8
    assert (round(bp["f_star_per_end"][0], 1), round(bp["f_star_per_end"][1], 1)) == (6.4, 7.8)   # was 2.3, 2.9
    assert (round(bp["wall_s"][0] / day), round(bp["wall_s"][1] / day)) == (16, 86)              # was 8.7, 38
    assert (round(bp["wall_t_supply_s"][0] / day, 1), round(bp["wall_t_supply_s"][1] / day, 1)) == (10.2, 67.1)   # was 2.0, 11.1
    _rng(h["t"], (1.8436e10, 2.9150e10), 2e-3)                 # was 4.593e9-5.834e9
    _rng(h["t_depth"], (4.194e9, 5.120e9), 1e-2)              # was 2.94e9-3.06e9
    assert (round(h["f_star_per_end"][0], 1), round(h["f_star_per_end"][1], 1)) == (4.4, 5.7)     # was 1.6, 1.9
    assert (round(h["wall_s"][0] / day), round(h["wall_s"][1] / day, -1)) == (121, 590)          # was 85, 350
    assert b["f_star_per_end"][0] > 10 and b["wall_s"] == b["wall_t_supply_s"]   # 12 in flight, F* ~ 12
    _rng(b["eps_l"], (6.84e-11, 1.397e-10), 1e-2)                 # was 5.39e-10-1.10e-9
    _rng(bp["eps_l"], (1.725e-11, 2.824e-11), 2e-2)               # was 1.04e-10-1.48e-10
    _rng(h["eps_l"], (3.43e-12, 5.42e-12), 1e-2)                  # was 1.71e-11-2.18e-11
    assert 10 < h["multiple"][0] and h["multiple"][1] < 30        # 2026-11-13: x18-29, co-design (was a near miss)
    _rng(apf["t"], (6.4609e9, 1.31739e10), 2e-3)                  # was 7.354e8-1.498e9
    _rng(apf["t_at_ensdf_gaps"], (8.6346e9, 1.76049e10), 2e-3)    # was 9.821e8-2.001e9
    assert round(apf["shots_lower_bound"][0]) == 5474656 and apf["shots_lower_bound"][0] == apf["shots_lower_bound"][1]   # KB3G lambda/|M| 1404 (was 1.0-1.44e6 at 600-720)
    assert (round(apf["wall_s"][0] / yr, -2), round(apf["wall_s"][1] / yr, -2)) == (1100, 2300)        # re-pinned 2026-11-13; were 128, 260
    assert all(g < e for g, e in zip(bp["projection_gaps"], (6.100132, 3.684720)))   # p1/2 lowers both gaps
    # record added 2026-12-28, the leakage of the f7/2 p3/2 stage: the daughter ground state holds the share
    # s = 1.3% of ||O|0+_i>||^2 (kb3g/lam_kb3g_f7p3.json, gs_share), the bias on the success probability is
    # l (1 - s) / s, and 30% on |M| is 60% on the probability, so l = 0.6 s / (1 - s) = 8.1e-3, log(1/l) = 4.8
    # and the stage is 3.4-7.0 times the 2033 target with that factor
    i33 = r33.intermediates
    s_gs = i33["f7p3_gs_share"]
    assert s_gs == ch3.GS_SHARE_F7P3_KB3G == _stored(APP3 / "kb3g" / "lam_kb3g_f7p3.json")["gs_share"]
    assert round(100 * s_gs, 1) == 1.3
    _is(i33["f7p3_leakage_for_bias"], 2 * a.eps_simplified.value * s_gs / (1 - s_gs))
    assert f"{i33['f7p3_leakage_for_bias']:.0e}" == "8e-03" and round(i33["f7p3_leakage_for_bias"], 4) == 0.0081
    _is(i33["f7p3_log_inverse_leakage"], math.log(1 / i33["f7p3_leakage_for_bias"]))
    assert round(i33["f7p3_log_inverse_leakage"]) == 5 and round(i33["f7p3_log_inverse_leakage"], 1) == 4.8
    _rng(i33["f7p3_multiple_with_filter_factor"], tuple(m * i33["f7p3_log_inverse_leakage"] for m in b["multiple"]), 1e-12)
    assert tuple(round(x, 1) for x in i33["f7p3_multiple_with_filter_factor"]) == (3.4, 7.0)
    if tex is None:
        pytest.skip("chapter .tex not on disk")
    # pinned 2026-12-28 with the record above
    # MD1229-10 (b), 2026-12-29: the 1.3% and the leakage 8e-3 left the prose (both stay pinned on the model above)
    assert ("Holding this error within the $30\\%$ target takes the factor $\\log(1/\\ell)\\approx5$ of (b), which "
            "leaves this stage several times above the 2033 target.") in tex
    # style pass 2026-10-08: the truncated-space gaps and the generic-band comparison are cut (rule 2); box rows
    # follow the vocabulary of rule 12 (readout -> estimate, resonant drive -> resonant transition); numbers unchanged
    for frag in ("are $5.17$ and $4.26$ MeV, against the measured $4.28$ and $3.00$ MeV~\\cite{ENSDF}",
                 "KB3G is the conservative choice in the truncated spaces", "\\cite{arxiv_nucl-th_0012077}",   # MD1117-7 2026-11-17: was 'so KB3G is the conservative choice'
                 "the same accuracy takes $2.5$--$5.1$ years at $0.72$--$1.5\\times 10^{9}$ T per shot before the filter factor",   # MD1229-10 (b) 2026-12-29: was "On $62$--$74$ LQ at ... T per shot, this takes ... years before the filter factor"   # re-pinned 2026-12-23 (markup cards): the box row moved to the prose, was '$62$--$74$ LQ, $0.72$--$1.5\times 10^{9}$ T, no filter factor: $2.5$--$5.1$ years'. Card R4-ch03-N08-F (2026-12-22): was $74$--$174$ LQ
                 "At the KB3G gaps the full $pf$ pair needs $6.5$--$13$ times the 2033 target per shot",   # MD1117-7 2026-11-17: was the box '($\\times 6.5$--$13$ at the model $0^+$ gaps)'; the prose carries it
                 "with $\\lambda/|M|\\approx 197$, the same accuracy",   # MD1229-10 (b) 2026-12-29: the overlap 0.98 left the prose
                 "$\\lambda/|M|\\approx 1.4\\times 10^{3}$ and thus $30\\%$ on $|M|$ takes at least $1100$--$2300$ years",   # MD1229-10 (b) 2026-12-29: the shot count left the prose
                 # prose pin retired 2026-12-24 (markup card, sentence cut from the chapter): "With per-shot variance $0.45$ in the same ground state" (Var(O_SD) = 0.45116 stays pinned on the model, sd_shots_per_hamiltonian_p1)
                 "We take the daughter projection at the parent's cost, which a smaller daughter gap raises in proportion to $1/\\Delta$"):
        assert frag in tex, frag


def test_single_machine_serial_campaign(a, r28, r33, tex):
    """r23 (author ruling 2026-10-02): one quantum machine everywhere. Every wall is shots x per-shot time."""
    import dataclasses
    # the model carries no machine count, in the inputs or in any era's intermediates
    banned = ("machine", "parallel")
    assert not [f.name for f in dataclasses.fields(a) if any(b in f.name for b in banned)]
    for r in (r28, r33):
        hits = [k for k in r.intermediates if any(b in k for b in ("n_machine", "machines", "parallel"))]
        assert not hits, hits
    # serial wall = shots x per-shot time, band end by band end, both eras
    # r25: per shot max(N_T t_g, D_T t_r) + t_0, so the wall is at least the T-supply wall, equal where F* >= 10
    for r in (r28, r33):
        t = r.intermediates["t_shot_s"]
        assert r.wall_time_s[0] >= r.shots[0] * t[0] * (1 - 1e-12) and r.wall_time_s[1] >= r.shots[1] * t[1] * (1 - 1e-12)
    _rng(r33.wall_time_s, (r33.shots[0] * r33.intermediates["t_shot_s"][0],
                           r33.shots[1] * r33.intermediates["t_shot_s"][1]), 1e-12)
    i28 = r28.intermediates
    _is(i28["mlae_wall_time_s"][0], i28["mlae_circuits"][0] * i28["mlae_t_circuit_s"][0])
    # the 2033 campaign against the 5-year horizon: 0.74-6.0%, fits on one machine, no reduction needed
    i = r33.intermediates
    assert a.campaign_horizon_yr.prov is c.Provenance.STATED and a.campaign_horizon_yr.value == 5
    _is(ch3.YEAR_S, 365.25 * 86400)
    _is(i["campaign_horizon_s"], 5 * 365.25 * 86400)
    _rng(i["wall_fraction_of_horizon"], _div(r33.wall_time_s, i["campaign_horizon_s"]), 1e-12)
    assert tuple(ch3.round_sig(100 * x) for x in i["wall_fraction_of_horizon"]) == (5.9, 18)    # RV1118-3d 2026-11-18: 27Al at the USDB gap 2.33 MeV; was 6.9, 43
    assert tuple(ch3.round_sig(100 * x) for x in i["wall_fraction_of_horizon_pre_r25"]) == (4.2, 13)   # record; was 4.9, 31
    assert i["wall_fits_horizon_on_one_machine"] is True and r33.wall_time_s[1] < i["campaign_horizon_s"]
    with pytest.raises(ValueError, match="campaign_horizon_yr"):
        ch3.Assumptions(campaign_horizon_yr=c.Stated((5, 10), "x"))
    if tex is None:
        pytest.skip("chapter .tex not on disk")
    # restructure 2026-10-22: Requirements summary folded into the 2033 box; the campaign window is report-wide
    low = tex.lower()
    for s in ("shot-parallel", "shot parallel", "embarrassingly", "across machines", "machine-year",
              "machine year", "-fold parallelism", "serialized", "divides across", "machines needed",
              "every shot is independent", "shot throughput"):
        assert s not in low, s
    # the only 'parallel' left is the parallel Hadamard test (one circuit, one machine); cut pass 2026-10-06
    # reworded "closely paralleling Ch. 2" to "as in Ch. 2"
    import re
    assert sorted(re.findall(r"parallel\w*", low)) == ["parallel"]
    assert "The parallel Hadamard test~\\cite{arxiv_2607_12344}" in tex
    # 'machines' (plural) appears nowhere; 'machine' only as one machine / machine time / the RFI machine
    assert not re.search(r"\bmachines\b", low)
    assert "shot-parallel" not in low and "Campaign & $2$--$3$ $\\hat H_k$: " in tex   # re-pinned 2026-12-23 (markup cards): the Shots row is folded into the Campaign row, was 'over all $\hat H_k$ \\'



def test_2033_external_comparison_is_cited_not_derived(a, r33):
    # "~1e9 Toffoli gates in the sd shell" (arXiv:2607.21563) is quoted, not reproduced      app11:144
    assert a.ext_qubitization_sd_toffoli.prov is c.Provenance.CITED
    assert r33.intermediates["ext_qubitization_sd_toffoli"] == 1e9


# --------------------------------------------------------- co-design ladder

def test_codesign_emax3(rcd):
    i = rcd.intermediates
    assert i["register_emax3"] == 80                        # "approximately 80 system qubits"    app11:152
    # re-pinned 2026-11-13: 767264 strings per step at e_max = 3 (was 20^4 = 160000)
    _rng(i["t_emax3"], (7.458e10, 3.094e11), 0.005)         # was 1.49e10-6.19e10
    _rng(i["multiple_emax3"], (74.6, 309), 0.01)            # "x75-310"; was 15-62
    n = 4000 * math.pi * 767264
    _is(i["t_emax3"][1], n * c.t_per_rotation(c.eps_rot_for(n)))     # exact 3.094e11
    assert ch3.round_sig(i["t_emax3"][1]) == 3.1e11


def test_codesign_emax4(rcd):
    # 35 spatial orbitals at e_max = 4: x148.5-615.6 under R-TOL, printed "150-620" (app11:152, 156).
    # (x127-509 at c_T = 27; the older "150-600" was the e_max=3 pair scaled with N_orb = 36.)
    i = rcd.intermediates
    assert i["ho_orbitals"][4] == 35
    _rng(i["multiple_emax4"], (634.68, 2628.06), 0.005)     # re-pinned 2026-11-13 (6183358 strings); was 148.5-615.6
    assert (ch3.round_sig(i["multiple_emax4"][0]), ch3.round_sig(i["multiple_emax4"][1])) == (630, 2600)


def test_codesign_flagship(rcd):
    i = rcd.intermediates
    assert i["system_qubits"] == (660, 1144)                # "~700-1100 system qubits"          app11:135
    _rng(rcd.lq, (700, 1100), 0.10)
    # card R4-ch03-N08-F (2026-12-22): + the band of the counted rows, 38-60. The ladder has no count of its own.
    # Was (710, 1294) at the allowance 50-150
    assert i["lq_with_ancilla"] == (698, 1204)
    assert i["fits_1000_lq_emax8"] and i["fits_1000_lq_emax8_with_ancilla"]   # 660 / 698 fit
    assert not i["fits_1000_lq_emax10"]                     # 1144 does not
    # re-pinned 2026-11-13: e_max = 8 / 10 carry 1944122242 / 14842974100 strings per step (were 165^4 / 286^4)
    _rng(i["t_flagship"], (2.2869e14, 7.5129e15), 1e-3)     # "2.3e14-7.5e15"; was 8.532e13-3.331e15
    n = 4000 * math.pi * 14842974100
    _is(i["t_flagship"][1], n * c.t_per_rotation(c.eps_rot_for(n)))   # exact 7.513e15 at 40.28 T/rot
    assert ch3.round_sig(i["t_flagship"][1]) == 7.5e15
    _rng(i["multiple_flagship"], (2.29e5, 7.51e6), 0.01)    # "x2.3e5-7.5e6"; was 8.5e4-3.3e6
    _rng(i["eps_l_flagship"], (1e-17, 4e-16), 0.25)         # "1e-17-4e-16 (flagship)", one figure; was 3e-17-1e-15
    assert rcd.hard_ops == i["t_flagship"]
    _is(rcd.breakdown_total(), i["t_flagship"][0])


def test_codesign_flagship_fits_1000_lq_as_printed(rcd, tex):
    # R11 (A): "sits at the 1000-LQ envelope (inside it at e_max=8, ~14% over at e_max=10 before ancilla)"
    i = rcd.intermediates
    assert i["fits_1000_lq_emax8"] is True
    assert i["fits_1000_lq_emax10"] is False
    assert round(100 * (i["system_qubits"][1] / 1000 - 1)) == 14          # 1144 / 1000
    if tex is not None:
        assert "fits within approximately 1000 logical qubits" not in tex
        # MD1117-7 2026-11-17: tex check retired, the sentence now says only 'near the 1000-LQ target'; 14% stays pinned above
        assert "Its register is near the 1000-LQ target" in tex


def test_codesign_ge_converged_registers(rcd):
    i = rcd.intermediates
    assert i["ge_converged_orbitals"] == (286, 680)
    # R14 option A: one register, 1144-2720 ("~1100-2700 system qubits in the single register")  app11:141
    assert i["ge_converged_qubits"] == (1144, 2720)
    _rng(i["ge_converged_qubits"], (1100, 2700), 0.05)
    assert i["ge_converged_qubits"][0] > 1000               # "exceeds the 2033 LQ envelope" (JW)
    # first-quantized line of eq:Nq11 with the spin factor: A ceil(log2 2 N_orb) = 836-912 ("~840-910")
    # re-pinned 2026-11-09 (referee cards, REF-ch3-ch4-05)
    assert i["ge_first_quantized_qubits"] == (76 * 11, 76 * 12)
    lo, hi = i["ge_first_quantized_compression"]
    assert 1.3 <= lo <= 1.4 and 2.9 <= hi <= 3.0, (lo, hi)   # re-pinned 2026-11-09 (referee cards)
    assert i["ge_first_quantized_qubits"][1] < 1000         # "fits the envelope in width"


# ------------------------------------------------------------- cross-checks

def test_all_cells_share_one_formula(a, r33, rcd):
    # every cell is eq:Ngate11 with N_reg, N_orb, gap changed; nothing else
    nt = r33.intermediates["n_trotter"]

    def f(n):          # N_rot x c_T(N_rot), R-TOL
        return n * c.t_per_rotation(c.eps_rot_for(n))
    # 2026-11-13: N_orb^4 replaced by the Hamiltonian's Pauli strings per step
    for key, n_reg, space in (("prep_al_sd", 1, "sd"), ("prep_pf", 2, "pf"), ("prep_jj44", 2, "jj44"),
                              ("prep_jj55", 2, "jj55"), ("prep_mo_ru", 2, "mo_ru")):
        nk = r33.intermediates["n_trotter_al_sd"] if key == "prep_al_sd" else nt   # RV1118-3d: 27Al at the USDB gap
        _is(r33.intermediates[key][0], f(n_reg * nk[0] * ch3.hamiltonian_strings(space)))
        _is(r33.intermediates[key][1], f(n_reg * nk[1] * ch3.hamiltonian_strings(space)))
    _is(rcd.intermediates["t_emax3"][0], f(nt[0] * 767264))
    _is(rcd.intermediates["t_flagship"][0], f(nt[0] * 1944122242))


def test_band_ratio_is_four(r33):
    # Delta 1-2 MeV (x2) times c_proj pi-2pi (x2) = 4 in rotations across every prep band; under
    # R-TOL the top end also synthesizes tighter (eps / 2), +1.15 T per rotation
    for key in ("prep_pf", "prep_jj44", "prep_jj55", "prep_mo_ru"):
        lo, hi = r33.intermediates[key]
        assert 4 < hi / lo < 4 * 1.05
    # RV1118-3d: 27Al sits at one computed gap, so its band is the c_proj factor of 2 alone
    lo, hi = r33.intermediates["prep_al_sd"]
    assert 2 < hi / lo < 2 * 1.05


def test_published_is_the_box_as_printed():
    assert ch3.PUBLISHED["2028"].lq == (91, 106)       # card R4-ch03-N08-F (2026-12-22): was (120, 170)
    assert ch3.PUBLISHED["2028"].hard_ops == (6.9e3, 5.1e4)          # 4-T AND 2026-12-20. Ruling 2026-12-19 1.2e4-8.9e4, after the explicit circuit. M3 ruling 1.7e4-1.0e5 (+ angle rotations). G2 1.6e4-9.9e4. R13 5.4e3
    assert "ruling 2026-12-19" in ch3.PUBLISHED["2028"].src and "1.7e4-1.0e5" in ch3.PUBLISHED["2028"].src
    assert ch3.PUBLISHED["2033"].lq == (63, 77)        # card R4-ch03-N08-F (2026-12-22): was (74, 174)
    assert all("R4-ch03-N08-F" in ch3.PUBLISHED[e].src for e in ("2028", "2033"))
    assert ch3.PUBLISHED["2033"].hard_ops == (9.6e8, 2.0e9)                # RV1118-3d (USDB gap); 2026-11-13 1.1e9-4.7e9; was 1.1e8-4.4e8
    assert ch3.PUBLISHED["codesign"].lq == (700, 1100)
    assert ch3.PUBLISHED["codesign"].hard_ops == (2.3e14, 7.5e15)    # 2026-11-13 string step; was 8.5e13-3.3e15 (R-TOL), 6e13-2.3e15


# ---------------------------------------------------- printed strings (R4)

def test_round_once_at_print():
    assert ch3.round_sig(127.29) == 130 and ch3.round_sig(509.15) == 510
    assert ch3.round_sig(0.99351) == 0.99 and ch3.round_sig(6.7858e9) == 6.8e9
    assert ch3.print_range((45.078, 90.157)) == "45--90"
    assert ch3.print_range((5.559, 11.118)) == "5.6--11"
    assert ch3.print_range((5.95, 12.14)) == "6--12"
    assert ch3.print_range((4.508, 72.125)) == "4.5--72"


def test_printed_strings_are_in_the_tex(a, tex):
    """Every string printed(a) returns must appear verbatim in the chapter (exact carry, one rounding)."""
    p = ch3.printed(a)
    expected = {   # re-pinned 2026-11-13 (Pauli-string Trotter step; the 2026-11-12 values are in git)
        "worked_line:90": "$9.5\\times 10^{8}$--$1.9\\times 10^{9}$",
        "prep_al_sd:139": "$9.5\\times 10^{8}$--$1.9\\times 10^{9}$",
        "prep_pf:139": "$1.5$--$6.4\\times 10^{10}$",
        "prep_jj44:139": "$9.9\\times 10^{9}$--$4.1\\times 10^{10}$",
        "fraction_total_sd:147,210": "0.96--2",
        "multiple_pf:147": "15--64",
        "multiple_jj44:147": "9.9--41",
        "near_miss:45,217": "15--64",
        "multiple_jj55:150": "41--170",
        "jj55_large_gap:150": "20--41",
        "t_emax3:152": "$7.5\\times 10^{10}$--$3.1\\times 10^{11}$",
        "multiple_emax3:152,156": "75--310",
        "multiple_emax4:152,156": "630--2600",
        # R15 ruling 3: Mo/Ru on 54 modes
        "mo_ru_generic:46,162,219": "22--90",
        # "mo_ru_large_gap:162": "11--22",   retired 2026-11-15: R2-nuclear-2 drops the 4 MeV gap (value stays pinned on the model)
        # "mo_ru_small_gap:162,219": "90--180",   # retired 2026-11-15 (R2-nuclear-2): no longer printed
        "mo_ru_measured_gaps:41,box": "51--100",          # 2026-11-13: ENSDF 0+ gaps 0.695 / 1.130 MeV
        "al_after_lever:194": "0.09--0.18",               # 2026-11-13: the lever sentence quotes 27Al
        "codesign_multiple:218": "41--170",
        "codesign_jj44:45,152,218,244": "9.9--41",
        "lever_worst:168": "by about 300\\%",
        "pf_after_lever:168": "1.4--6",
        "mo_ru_after_lever:169": "0.99--17",
        "mo_ru_after_lever_generic:169": "2--8.4",
        "n_rot_flagship:152": "$6.1\\times 10^{12}$--$1.9\\times 10^{14}$",
        "t_flagship:152,239": "$2.3\\times 10^{14}$--$7.5\\times 10^{15}$",
        "multiple_flagship:152,215": "$2.3\\times 10^{5}$--$7.5\\times 10^{6}$",
        "eps_l_sd:205,240": "$5.1\\times 10^{-11}$--$1.0\\times 10^{-10}$",
        "eps_l_pf_jj44:240": "$1.6\\times 10^{-12}$--$1.0\\times 10^{-11}$",
        "eps_l_jj55:240": "$5.8\\times 10^{-13}$--$2.4\\times 10^{-12}$",
        "eps_l_mo_ru_row:246": "$1.1$--$4.6\\times 10^{-12}$",
        "eps_l_flagship:240": "$1\\times 10^{-17}$--$4\\times 10^{-16}$",
        # R-TOL (2026-09-29): the rule sentence and the worked line, app11:90; flagship, app11:152
        "eps_rot_sd:90": "$1.2$--$1.7\\times 10^{-5}$",
        "c_T_sd:90": "27.4$--$28.0",
        "eps_rot_survey:90": "$1.4\\times 10^{-6}$--$1.7\\times 10^{-5}$",
        "c_T_survey:90": "27--32",
        "c_T_coherent:90": "46--54",
        "eps_rot_flagship:152": "$7.3\\times 10^{-9}$--$4.0\\times 10^{-8}$",
        "c_T_flagship:152": "37--40",
        # R15 ruling 4: the derived insertions
        "insertion_share_jj44:143": "0.01$--$0.04\\%",
        "insertion_share_near_miss:217": "0.007$--$0.03\\%",
        "insertion_jj44:143": "$4.0$--$4.2\\times 10^{6}$",           # 4-T AND (2026-12-20): was 4.1-4.3e6
        "insertion_jj44_dense:143": "$6.5$--$6.7\\times 10^{7}$",     # was 6.7-7.0e7
        "insertion_sd:143": "$5.0\\times 10^{5}$--$2.0\\times 10^{6}$",   # no PREPARE^dag 2026-12-21; was 9.5e5-3.9e6, 9.9e5-4.0e6
        "t_per_shot_sd:209,243": "$9.6\\times 10^{8}$--$2.0\\times 10^{9}$",
        # r23: the single-machine serial campaign as a share of the 5-year horizon
        "wall_fraction_of_horizon_max:149": "at most $18\\%$",
    }
    r25 = ch3.printed_r25(a)
    assert set(expected) | set(r25) == set(p), set(expected) ^ set(p)
    # style pass 2026-10-08 (rules 1, 2, 5): these strings are intermediates or restate a box row, and their
    # sentences were cut from the prose. Their values stay pinned above (p[k] == v) and in the model; only the
    # check that the chapter prints them is retired.
    retired = {"t_shot_supply_2028:127", "t_layers_2028:127", "f_star_d100_2028:127",
               "t_shot_corrected_d100_2028:127", "f_star_d600_2028:127", "mlae_f_star_2028:127", "walls_2028:127",
               "first_result_2033:151,box", "campaign_2033:151", "first_30pct_2033:151", "pf_0plus_t:156",
               "qdrift_f7p3p1:157", "pf_rabi_t:157",
               "mo_ru_after_lever:169", "mo_ru_after_lever_generic:169", "n_rot_flagship:152",
               "multiple_flagship:152,215", "eps_rot_sd:90", "eps_rot_survey:90", "eps_rot_flagship:152",
               "c_T_flagship:152", "insertion_share_near_miss:217", "insertion_jj44:143", "insertion_jj44_dense:143",
               # markup board 2026-11-06: C3-6 cuts the resonant-transition stage, SYN-2 moves the algebra to Ch. 1
               "c_T_coherent:90",
               # retired 2026-11-13: sentence cut in the accepted cut pass (CUT3) -- "$1.5$--$6.2\\times 10^{10}$ T" at e_max = 3
               "t_emax3:152",
               # retired 2026-11-13: sentence cut in the accepted cut pass (CUT3) -- "we have $c_T=25.6$--$26.8$" for 27Al
               "c_T_sd:90",
               # retired 2026-11-13: the lever sentence now quotes 27Al and 48Ca (al_after_lever, pf_after_lever)
               "lever_worst:168",
               "f7p3p1_t:157,box", "f7p3p1_wall:157,box", "pf_rabi_multiple:157,box", "pf_rabi_wall:157,box", "rabi_factories:163", "eps_l_first_light:254",
               # retired 2026-11-17 (MD1117-7): the above-target block of the 2033 box now points to Table 3.1 and
               # dropped its Required eps_l row (values stay pinned on the model above)
               "eps_l_pf_jj44:240", "eps_l_jj55:240", "eps_l_flagship:240", "eps_l_mo_ru_row:246",
               # prose pin retired 2026-12-24 (markup card, sentence cut from the chapter): 'exact Lanczos gives <O_SD> = 0.37
               # at proton spin 0.33' and 'Var/(eps <O_SD>)^2 = 1.3e3 shots'; the chapter keeps the factor 84 and the 4.9e3
               # shots per Hamiltonian. o_sd and sd_shots_per_hamiltonian_p1 stay pinned on the model (test_2033_shots_as_printed).
               "o_sd:149", "sd_shots_p1:149",
               # retired 2026-12-29 (card MD1229-10, option b): the two shot counts and the eps_l range of the
               # f7/2 p3/2 stage left the prose; the values stay pinned on the model
               "pf_0plus_shots:156", "f7p3_shots:156", "eps_l_f7p3:box", "multiple_emax4:152,156"}
    assert retired <= set(p), retired - set(p)
    if tex is not None:
        for k, v in r25.items():
            if k in retired:
                continue
            assert v in tex, (k, v)
    for k, v in expected.items():
        assert p[k] == v, (k, p[k], v)
    if tex is None:
        pytest.skip("chapter .tex not on disk")
    for k, v in expected.items():
        if k in retired:
            continue
        # plain multiples are set as '$\times 1.7$--$6.8$' or '14--54' in the prose; accept either spelling
        assert v in tex or v.replace("--", "$--$") in tex, f"{k}: {v!r} not in app11_mu2e_0nubb.tex"
    assert "c_T\\approx 27" not in tex     # the R-TOL rule sentence now lives in Ch. 1 (SYN-2, 2026-11-06)
    # CUT-pinned (H. Lamm 2026-11-11): the eps_l = 0.1/N sentence restating the overview fault budget was cut (anchor retired)


def test_instance_rows(a, r28, r33, rcd):
    rows28 = ch3.INSTANCE_ROWS(a, "2028", r28)
    rows33 = ch3.INSTANCE_ROWS(a, "2033", r33)
    rowscd = ch3.INSTANCE_ROWS(a, "codesign", rcd)
    assert len(rows28) == 1 and rows28[0][1] == r28.lq and rows28[0][2] == r28.hard_ops
    # ruling 2026-12-19: the note quotes the model's values (was '1.005x at D = 600')
    note = rows28[0][3]["note"]
    assert "0.514x the 1e5 reference count at D = 600" in note and "largest D under it 1075" in note   # 4-T AND
    assert "24 strings" in note and "1.005" not in note
    assert len(rows33) == 2 and rows33[0][3]["fits"] is False     # sd + pf; 2026-11-13: sd 1.1-4.7x, no longer fits
    assert all(not row[3]["fits"] for row in rows33[1:])
    assert all(row[1][1] <= 250 for row in rows33)          # "<= 250 LQ" for the near-miss cells   app11:238
    assert len(rowscd) == 4 and rowscd[-1][1] == rcd.lq and rowscd[-1][2] == rcd.hard_ops
    assert "jj44" in rowscd[0][0] and rowscd[0][3]["note"].startswith("co-design")     # R16
    assert rowscd[2][3]["note"].startswith("reach target; co-design at every gap band")     # 2026-11-13
    assert all(row[1][1] <= 250 for row in rowscd[:3])
    assert ch3.INSTANCE_ROWS(a, "2040", r33) == []


# ------------------------------------------------- R14 fix round (verifier findings)

def test_al27_dipole_shot_factor(a, r33, tex):
    d = ch3.al27_dipole_sd(a)
    # b from r_ch(27Al) = 3.0610 fm, same c.m.-corrected HO fit as 4He, 0s^2 0p^6 (sd)^5 protons
    S = 2 * 1.5 + 6 * 2.5 + 5 * 3.5
    _is(d["b"] ** 2 * (S / 13 - 1.5 / 27), 3.0610 ** 2 - 0.8409 ** 2)
    assert round(d["b"], 2) == 1.80
    y = d["y"]
    _is(d["o_0d"], (1 - 4 * y / 3 + 4 * y * y / 15) * math.exp(-y), 1e-8)
    _is(d["o_1s"], (1 - 4 * y / 3 + 2 * y * y / 3) * math.exp(-y), 1e-8)
    assert (round(d["o_0d"], 3), round(d["o_1s"], 3)) == (0.559, 0.576)
    assert d["gamma"] == 13 and d["gamma_lcu"] == 12           # identity + 12 single-Z strings
    _is(d["lam"], 10 * d["o_0d"] + 2 * d["o_1s"])
    # R15 ruling 1: the identity (half the trace) is added back classically, lambda' = Tr/2 = 3.37
    _is(d["lam_lcu"], d["lam"] / 2)
    assert round(d["lam"], 2) == 6.74 and round(d["lam_lcu"], 2) == 3.37
    lo, hi = d["exp_band_any_state"]
    assert (round(lo, 2), round(hi, 2)) == (2.79, 2.83)
    assert tuple(round(x, 2) for x in d["shot_factor_band"]) == (1.42, 1.45)
    assert tuple(round(x, 1) for x in d["shot_factor_band_with_identity"]) == (5.7, 5.8)     # R14 record
    assert r33.intermediates["al27_dipole_shot_factor"] == d["shot_factor_band"][1]
    if tex is not None:
        # E30 cap pass: b = 1.80 fm and the 0.559 / 0.576 diagonal elements are pinned on the model above
        # style pass 2026-10-08: the lambda = 3.37, 2.79-2.83 and 1.42-1.45 steps are cut (rule 2); pinned above
        for frag in ("fixes the dipole operator to within $\\pm 0.6\\%$",
                     "\\cite{Angeli_Marinova_2013}",
                     "correspond to $100$--$400$ shots per operator before the prefactors."):   # re-pinned 2026-11-09 (referee cards)
            assert frag in tex, frag



def test_complete_load_counts(a, r28, tex):
    # Fomichev arXiv:2310.18410 initial.tex:350: (2L-2)D + 2^(L+1) + D Toffolis, L = ceil(log2 D); :355 5L - 3
    assert ch3.sos_load_toffoli(100) == 12 * 100 + 256 + 100 == 1556
    assert ch3.sos_load_toffoli(600) == 18 * 600 + 2048 + 600 == 13448
    assert ch3.sos_load_toffoli(1000) == 18 * 1000 + 2048 + 1000
    assert all(ch3.sos_load_toffoli(d) < (2 * math.ceil(math.log2(d)) + 3) * d for d in (100, 600, 1000, 2000))
    assert ch3.sos_load_ancillae(600) == 47 and ch3.sos_load_ancillae(100) == 32
    if tex is not None:
        # E30 cap pass: the per-term itemization of the load is condensed; 1.1e4 at D = 1e2 is in the box row
        # style pass 2026-10-08: the Toffoli formula is cut (rule 1); the counts stay pinned above
        # re-pinned 2026-12-19 (R3): the load is the explicit circuit, counted as built
        for frag in ("The state preparation is our explicit circuit~\\cite{FNAL_Resource_Estimation_repo} of Ref.~\\cite{arxiv_2310_18410}",
                     "needs $D$ near the low end of the counted range",   # referee M3; re-pinned 2026-11-14 (7Li)
                     "\\cite{arxiv_2310_18410}"):
            assert frag in tex, frag
        assert "The box keeps the lookup-only price." not in tex



def test_insertion_share_and_moru_wording(a, tex):
    p = ch3.printed(a)
    assert p["insertion_share_jj44:143"] == "0.01$--$0.04\\%"                  # re-pinned 2026-11-13; was 0.04-0.2%
    assert p["insertion_share_near_miss:217"] == "0.007$--$0.03\\%"              # R16: pf alone; was 0.06-0.2%
    if tex is not None:
        assert "The query is then $0.01$--$0.04\\%$ of the pair preparation" in tex
        # style pass 2026-10-08: retired, the sentence was cut (rule 1/2); the value stays pinned on the model
        assert "0.5$--$2\\%" not in tex
        # retired 2026-11-13: sentence cut in the accepted cut pass (CUT3) -- "$\\Gamma=40016$ Pauli strings (an upper bound)"
        # retired 2026-11-13: sentence cut in the accepted cut pass (CUT3) -- "to $49140$ (dense) Pauli strings besides the identity"
        assert "we bound the Pauli strings of the scalar $0\\nu\\beta\\beta$ operator from above by its selection rules" in tex
        # 2026-11-13 ruling: one rotation per Pauli string per Trotter step (was "a nominal N_orb^4 rotations")
        assert "one rotation per Hamiltonian Pauli string, $N_{\\rm str}=12900$ in $sd$" in tex   # R5-ch03-S01 (2026-12-23): was "per Pauli string of the Hamiltonian"
        assert "from symmetry-restricted to dense Pauli strings" in tex and "nominal $N_{\\rm orb}^4$ rotations" not in tex
        assert "5.4$--$5.6" not in tex and "4.4$--$4.6" not in tex and "scaling by $N_{\\rm orb}^{4}$" not in tex
        assert "same factor of two in Eq." not in tex and "each register spans" not in tex
        assert "register asymmetry" not in tex
        # R15 ruling 3: Mo/Ru classification and register
        assert "thus make it a co-design target, at $51$--$100$ times the 2033 target" in tex     # R16; R2-nuclear-3 2026-11-15 rewording (was "The pair is a co-design target")
        assert "near-miss cross-check" not in tex and "near-miss pairs" not in tex
        # re-pinned 2026-11-13: 48Ca/Ti joins the co-design row; Mo/Ru carries the measured-gap band
        # MD1117-7 2026-11-17: the box's co-design and reach-target rows ('$^{48}$Ca/Ti: $\\times 15$--$64$', '$^{76}$Ge/Se,
        # $^{82}$Se/Kr: $\\times 9.9$--$41$', '$^{100}$Mo/Ru: $\\times 51$--$100$ ...') became one row pointing to Table 3.1;
        # tex checks retired, the multiples stay pinned on the model (printed() above) and in the survey-table test
        # prose pin retired 2026-12-23 (markup card, sentence cut from the chapter): the 'Above the 2033 target' box row
        # R11-ch03-02 (2026-12-29): the gaps and the factor moved from the Objectives to the 100Mo instance, was 'measured $0^+$ gaps of $0.70$ and $1.13$ MeV~\\cite{ENSDF} put it at $51$--$100$ times'
        assert "Its small measured $0^+$ gaps of $0.70$ and $1.13$ MeV~\\cite{ENSDF} thus make it a co-design target" in tex
        assert "co-design target at every plausible spectral gap" not in tex and "$\\times 880$" not in tex



def test_jw_quartic_is_exact_on_a_small_instance():
    # R15 ruling 4: a_p^dag a_q^dag a_r a_s as 16 Pauli strings, checked as an operator identity on 5 modes
    import numpy as np
    n = 5
    I2, X, Y, Z = np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1.0, -1.0])
    lower = np.array([[0, 1], [0, 0]])                         # |1> -> |0>, occupation = |1>

    def kron(ops):
        out = np.array([[1.0]])
        for o in ops:
            out = np.kron(out, o)
        return out

    def a_op(p):                                               # qubit 0 is the leftmost factor
        return kron([Z] * p + [lower] + [I2] * (n - p - 1))

    def pauli(x, z):
        ops = []
        for q in range(n):
            xb, zb = (x >> q) & 1, (z >> q) & 1
            ops.append(X @ Z if xb and zb else X if xb else Z if zb else I2)   # X^x Z^z per qubit
        return kron(ops)
    for p, q, r, s in ((0, 2, 3, 4), (1, 3, 0, 4), (4, 0, 2, 1)):
        target = a_op(p).conj().T @ a_op(q).conj().T @ a_op(r) @ a_op(s)
        terms = ch3.jw_quartic(p, q, r, s)
        built = sum(c * pauli(x, z) for c, x, z in terms)
        assert np.allclose(built, target), (p, q, r, s)
        assert len(terms) == 16 and all(abs(abs(c) - 1 / 16) < 1e-12 for c, _, _ in terms)


def test_insertion_counting_rules():
    # pair quantum numbers: two nucleons in one j-shell couple to even J only
    st = ch3.shell_states("jj44")
    g = [s for s in st if s[0] == 3]                          # 0g9/2, 10 states
    M, par, Js = ch3.pair_quantum_numbers(ch3.SHELLS["jj44"], g[0], g[-1])   # m = -9/2, +9/2: M = 0
    assert M == 0 and par == 0 and Js == frozenset({0, 4, 8, 12, 16})        # 2J = 0, 4, ..., 16
    # the selection-rule count is explicit-JW checked (Gamma = 16 x terms) and well under the dense count
    for sp, sn in (("pf", "pf"), ("jj44", "jj44"), ("jj55", "jj55"), ("jj44", "jj55")):
        d = ch3.gamma_0nubb(sp, sn)
        assert d["checked"] and d["gamma"] == 16 * d["n_terms"] < 16 * d["dense_terms"]
    assert ch3.gamma_0nubb("jj44", "jj44")["n_terms"] == 2501
    # the sd Mu2e operator: identity present and dropped from Gamma
    sd = ch3.gamma_mu2e_two_body("sd")
    assert sd["identity"] and sd["gamma"] == 12900 and sd["modes"] == 24


def test_r17_registers_printed_and_load_count(r33, tex):
    # r17 (accepted small items): the 2033 box and requirements table print the registers, not '<= 250';
    # the complete load is Fomichev's leading Toffoli count, the angle loading not itemized
    s = ch3.survey(ch3.Assumptions())
    # card R4-ch03-N08-F (2026-12-22): counted registers, were (74, 174), (90, 190), (94, 194)
    assert r33.lq == (63, 77) and s["pf"]["lq"] == (81, 98) and s["jj44"]["lq"] == (85, 102)
    assert (s["pf"]["qubits"], s["jj44"]["qubits"]) == (40, 44)
    if tex is None:
        pytest.skip("chapter .tex not on disk")
    assert "\\le 250" not in tex
    assert "Logical qubits & $63$--$77$ \\\\" in tex                      # card R4-ch03-N08-F: was $74$--$174$
    assert "$^{48}$Ca/Ti & $pf$ & 40 & 81--98" in tex and "$^{76}$Ge/Se & $jj44$ & 44 & 85--102" in tex   # moved to the survey table. Card R4-ch03-N08-F: were 90--190, 94--194
    # referee M3 (2026-10-04): the angle rotations are now estimated in the text (load_angle_cost)
    # retired 2026-11-13: sentence cut in the accepted cut pass (CUT3) -- "That source counts the amplitude-angle rotations as $(c-3)\\log D$ Toffolis at $c$ bits"
    assert "with amplitude-angle rotations as phase-gradient additions" in tex   # re-pinned 2026-12-19
    assert "and we do not price them" not in tex


# ------------------------------------------------- referee report 2026-10-04 (M1-M4, G2, G5, editorial)

def test_referee_g2_m3_load_angle_rotations(a, r28, tex):
    # G2: the 2028 cost object is the executed shot (insertion + one complete load), 1.6e4-9.9e4 T.
    # M3: the load's amplitude-angle rotations, derived from LKS 1812.00954 (phase-gradient CAdd, b - 1 Toffolis
    # per level, Gidney 1709.06648) with b = 13 (2 pi L / 2^b <= 1e-2), plus b - 3 synthesized Fourier-state rotations
    i = r28.intermediates
    lo, hi = i["load_angle"][100.0], i["load_angle"][600]
    assert (lo["L"], lo["b"], lo["toffoli"], lo["n_rot"]) == (7, 13, 84, 10)
    assert (hi["L"], hi["b"], hi["toffoli"], hi["n_rot"]) == (10, 13, 120, 10)
    assert 2 * math.pi * 10 / 2 ** 13 <= 1e-2 < 2 * math.pi * 10 / 2 ** 12
    old = i["superseded_2026_12_19"]
    # ruling 2026-12-19 (R6): the 10 Fourier-state rotations are at the shot's c_T = 16.10 (was 17.65), so the
    # angle term is 750-1002 T (was 765-1017, "7.7e2-1.0e3")
    # 4-T AND (2026-12-20): 498-642 T (b - 1 Toffolis per level at 4 T)
    assert tuple(round(x) for x in i["load_angle_t"]) == (498, 642)
    assert tuple(round(x) for x in i["superseded_and4_2026_12_20"]["load_angle_t"]) == (750, 1002)
    assert tuple(ch3.round_sig(x) for x in i["load_angle_t"]) == (500, 640)
    assert tuple(ch3.round_sig(x) for x in old["load_angle_t"]) == (770, 1000)       # "7.7e2-1.0e3"
    assert round(i["fraction_with_load_angles"][1], 3) == 0.514                      # 4-T AND; 0.895 at 7 T, 1.005
    assert round(old["fraction_with_load_angles"][1], 3) == 1.005                    # "1.005x the cap"
    assert i["d_break_with_load_angles"] == 1075                                      # 4-T AND; 671 at 7 T, 596
    assert old["d_break"] == 596                                                      # "the fit then ends at D = 596"
    # verifier (2026-10-04): the phase-gradient state is catalytic, charged once per circuit, not per application
    x = old["mlae"][0]
    assert x["m_max"] == 5 and x["t_deepest"] <= 1e5 < x["t_next_depth"]
    _is(x["t_deepest"], i["mlae_no_angles"][0]["t_deepest"] + 5 * 7 * lo["toffoli"]
        + lo["n_rot"] * c.t_per_rotation(c.eps_rot_for(10 + 5 * 254, 1e-2)) + 1, 1e-4)
    assert ch3.round_sig(x["t_deepest"]) == 8.7e4                                     # "8.7e4 with the angle rotations"
    # m_max with the angle term before the ruling: 5 to D = 128, 3 to D = 221, 1 to the D = 596 fit
    assert old["mlae_m_max_last_d"] == {5: 128, 3: 221, 1: 596}
    assert ch3.round_sig(i["mlae_no_angles"][0]["t_deepest"]) == 8.4e4
    # ruling 2026-12-19: the headline MLAE (24 strings, PREPARE pair, the load as built)
    x = i["mlae_with_load_angles"]
    assert x["m_max"] == 11 and x["t_deepest"] <= 1e5 > x["t_next_depth"] and i["mlae"][0] is x   # capped (R3)
    assert i["mlae_m_max_last_d_with_load_angles"] == {11: 126, 9: 140, 7: 187, 5: 256, 3: 418, 1: 1069}
    assert ch3.round_sig(i["mlae_t_deepest_with_load_angles"]) == 8.3e4
    # M3 ruling (2026-10-04, "do 3"): the angle term is folded into the headline, the walls, depth and register.
    # Before the ruling of 2026-12-19 it took the D = 600 shot over the reference count. Now the shot is under it.
    assert r28.hard_ops == i["hard_ops_with_load_angles"]
    assert i["hard_ops_no_angles"][1] < 1e5 < old["hard_ops"][1] and r28.hard_ops[1] < 1e5
    # maximum subroutine time: 0.098 s per 2028 shot at D = 600 with the erasure measurements (ruling 2026-12-20:
    # was 0.090 s, and 0.10 s before the ruling of 2026-12-19)
    assert round(i["max_subroutine_time_s"][1], 3) == 0.098 and round(old["max_subroutine_time_s"][1], 2) == 0.10
    if tex is None:
        pytest.skip("chapter .tex not on disk")
    # re-pinned 2026-12-19 with the chapter
    # style pass 2026-10-08: retired, the sentence was cut (rule 1/2); the value stays pinned on the model
    for frag in ("with amplitude-angle rotations as phase-gradient additions~\\cite{arxiv_1812_00954}",
                 "; fits to $D=1075$ \\\\", "(schematic $^4$He: $77$--$103$ at fidelity $0.999$)",   # re-pinned 2026-12-24 (markup card): one parenthesis split over the Algorithm and Systematics rows
                 "$+$ $4.98\\times 10^{2}$--$6.4\\times 10^{2}$ (amplitude rotations)",   # 2026-12-21: was 5.0e2
                 "dipole insertion by Hadamard test, $N_{\\rm orb}\\sim 10$]"):
        assert frag in tex, frag
    assert "Size (2028 benchmark)" not in tex          # cut pass 2026-10-06: row restated the box


def test_referee_max_subroutine_time(a, tex):
    # editorial: the requirements row reports the deepest-circuit durations instead of N/A
    i33 = ch3.model(a, "2033").intermediates
    rabi = i33["simplified_0nubb"]["f7p3p1_rabi"]
    per_shot = [w / n for w, n in zip(rabi["wall_s"], rabi["shots"])]
    assert round(max(per_shot) / 60) == 124                                         # re-pinned 2026-11-13 (was 54; 16 before KB3G)
    assert (round(i33["t_shot_s"][0] / 60), round(i33["t_shot_s"][1] / 60)) == (16, 33)   # RV1118-3d 2026-11-18: 27Al at the USDB gap 2.33 MeV; was 19, 78
    if tex is None:
        pytest.skip("chapter .tex not on disk")
    assert "Maximum subroutine time & N/A" not in tex


def test_referee_text_corrections(a, tex):
    if tex is None:
        pytest.skip("chapter .tex not on disk")
    # M4
    assert "zero-background" not in tex
    assert "An established conversion signal would show charged LFV" in tex   # MD1229-V13 (2026-12-29): was "would demonstrate"
    # M1: the half-life formula is the light-exchange mechanism; other mechanisms enter separately
    assert "For $0\\nu\\beta\\beta$ mediated by light-Majorana-neutrino exchange alone," in tex
    assert "at comparable weight" not in tex
    assert "enters separately, with its own coupling, NME and phase-space factor" in tex   # style pass: eta_X one use
    # M2: the priced 2033 readout is the bare SD element; one rate fixes one combination
    assert "for all six operator categories (dipole primary)" not in tex
    assert "Since one conversion rate on one target fixes one combination of the coefficients," in tex
    assert "monopole categories checked classically" in tex   # MD1229-04 (2026-12-29): was 'validated classically'   # R5-ch03-K02 (2026-12-23): was spin-independent categories
    # G5: no 0nubb spread transferred to Mu2e; the 3^4 range is not a realized gain
    assert "degraded by a factor $2$--$3$ by NME uncertainty alone" not in tex
    assert "is equivalent to a factor $3^{4}" not in tex and "more leverage than any feasible" not in tex
    # prose pin retired 2026-12-23 (markup card, sentence cut from the chapter): 'A precise NME fixes where in that range ...'
    # editorial: no glossary clash (qudit error, qudit dimension); terminology
    assert "\\epsilon_q" not in tex and "degree-$d$" not in tex
    assert "first light" not in tex and "rung" not in tex
    # verifier (2026-10-04): M2 box rows, M4 sourcing, SD-element motivation
    assert "on $\\mathrm{CR}(\\mu^-\\to e^-,{}^{27}\\mathrm{Al})$; $5\\%$" not in tex
    # style pass 2026-10-08 (rules 9, 10): box rows carry no scope disclaimers or "not derived" tags; the
    # five-category assumption is stated once in the 2028 prose
    assert "Target observable & spin-dependent proxy $\\sum_p o(q)\\,\\sigma_z$ to $5\\%$, monopole categories checked classically" in tex   # MD1229-04 (2026-12-29): "(statistical);" removed   # re-pinned 2026-11-12 (batch 6): 'element' -> 'proxy sum_p o(q) sigma_z', '(statistical)' added
    # re-pinned 2026-11-14 (RN-P1-01 / 7Li): the five non-dipole responses are null tests on 4He and are
    # measured on 7Li; their string counts are derived (li7_2028, gamma_max 52)
    assert "on $^4$He (dipole) at $\\epsilon\\sim 0.1$--$0.3$ and on $^7$Li (all six) at $\\epsilon=0.3$" in tex
    assert "whose string counts are not derived here" not in tex
    assert "which need at most $52$ strings" in tex
    # prose pin retired 2026-12-23 (markup card, sentence cut from the chapter): 'An expression of interest for the upgrade ...'
    assert "nEXO was not selected" not in tex and "We do not date them here." not in tex
    assert "pre-loaded" not in tex and "---" not in tex
    assert "so it isolates the operators that couple to nuclear spin~\\cite{arxiv_2208_07945}" in tex


def test_referee_m3_he4_data_size(a, r28, tex):
    """Referee M3 (2026-10-05): D for the 4He ground state, computed for a schematic stand-in (Minnesota NN,
    Lawson beta = 2 and 10, exact diagonalization in the 40-mode space; applications/ch03_mu2e_0nubb/gaps/he4D.py). The
    computed D is at or below the priced band D = 1e2-600 and below the fit's end (596); the headline is unchanged."""
    i = r28.intermediates["d_he4_computed"]
    assert i["fid99"] == (15, 17) and i["fid999"] == (77, 103) and i["dipole_1pct"] == 1
    assert i["at_or_below_priced_band"] and i["below_priced_band_low_end"] and i["fits"]
    assert a.he4_d_fid999.hi <= r28.intermediates["d_break"] == 1075                # 4-T AND; 671 at 7 T, 596
    assert tuple(ch3.round_sig(x) for x in r28.hard_ops) == (6.9e3, 5.1e4)          # 4-T AND; 1.2e4-8.9e4, 1.7e4-1.0e5
    if tex is None:
        pytest.skip("chapter .tex not on disk")
    # style pass 2026-10-08: the 0.99 / D = 15-17 and 1% steps are cut (rule 2); 77-103 is in the box
    for frag in ("the Minnesota potential~\\cite{Minnesota_NN_1977} with a center-of-mass Lawson term",   # 2026-12-21: was 'with a Lawson term holding ...'
                 "schematic $^4$He: $77$--$103$ at fidelity $0.999$",   # re-pinned 2026-12-24 (markup card): was 'schematic $^4$He needs ...'
                 "and a chiral one may need more."):   # re-pinned 2026-11-14 (7Li)
        assert frag in tex, frag
    assert "plausibly needs" not in tex and "$D$ for $^4$He not computed" not in tex


def test_referee_m3_al27_usdb_gap(a, r33, tex):
    """Referee M3 (2026-10-05) and RV1118-3d (H. Lamm 2026-11-18, "Take 2.33"): the 27Al cell and the 2033 target use
    the USDB gap (2.33 MeV, the 7/2+, nearest state an M = 5/2 reference reaches; exact Lanczos in sd), the stand-in
    that also sets the reference overlap of the shots. The generic 1-2 MeV band is kept as the record."""
    assert a.gap_al27_usdb_mev.value > a.gap_mev.hi
    lo, hi = r33.intermediates["al27_prep_t_at_usdb_gap"]
    assert (ch3.round_sig(lo), ch3.round_sig(hi)) == (9.5e8, 1.9e9)                  # re-pinned 2026-11-13; was 8.9e7, 1.8e8
    assert r33.intermediates["al27_prep_t_at_usdb_gap"] == r33.intermediates["prep_al_sd"]   # RV1118-3d
    assert tuple(ch3.round_sig(x) for x in r33.hard_ops) == (9.6e8, 2.0e9)          # RV1118-3d; was 1.1e9, 4.7e9
    if tex is None:
        pytest.skip("chapter .tex not on disk")
    assert "in full $pf$ the GXPF1A interaction costs $2\\%$ more" in tex   # MD1117-7 2026-11-17: was 'in full $pf$ GXPF1A costs about $2\\%$ more'
    assert ("For $^{27}$Al we take the gap from USDB~\\cite{Brown_Richter_USDB_2006}" in tex
            and "the $7/2^+$, is $2.33$ MeV above the ground state." in tex)          # RV1118-3d
    assert "That gap would lower the preparation" not in tex and "the band of the table is conservative" not in tex
    assert "($2.33$ MeV for $^{27}$Al)" in tex


def test_survey_table_matches_the_model(a, tex):
    """Table tab:ch03_survey (markup board C3-5): every register and T range against the model."""
    i = ch3.model(a, "2033").intermediates
    if tex is None:
        pytest.skip("chapter .tex not on disk")
    # card R4-ch03-N08-F (2026-12-22): the LQ column is the counted register of each row
    assert i["lq_counted"] == dict(al_sd=(63, 77), pf=(81, 98), jj44=(85, 102), mo_ru=(96, 113), jj55=(107, 124),
                                   f7p3=(62, 74))
    assert i["lq_jj55"] == (107, 124) and i["lq_mo_ru"] == (96, 113)
    # re-pinned 2026-11-13 (Pauli-string Trotter step)
    for lo_hi, printed in ((i["prep_al_sd"], (9.5e8, 1.9e9)), (i["prep_pf"], (1.5e10, 6.4e10)), (i["prep_jj44"], (9.9e9, 4.1e10)),
                           (i["prep_mo_ru"], (2.2e10, 9.0e10)), (i["prep_jj55"], (4.1e10, 1.7e11))):
        assert float(f"{lo_hi[0]:.2g}") == printed[0] and float(f"{lo_hi[1]:.2g}") == printed[1]
    for row in ("$^{27}$Al & $sd$ & 24 & 63--77 & $9.5\\times 10^{8}$--$1.9\\times 10^{9}$ & 0.95--1.9",   # RV1118-3d
                "$^{48}$Ca/Ti & $pf$ & 40 & 81--98 & $1.5$--$6.4\\times 10^{10}$ & 15--64",
                "$^{76}$Ge/Se & $jj44$ & 44 & 85--102 & $9.9\\times 10^{9}$--$4.1\\times 10^{10}$ & 9.9--41",
                "$jj44$, $jj55$ & 54 & 96--113 & $2.2$--$9.0\\times 10^{10}$ & 22--90",
                "$^{136}$Xe/Ba & $jj55$ & 64 & 107--124 & $4.1\\times 10^{10}$--$1.7\\times 10^{11}$ & 41--170"):
        assert row in tex, row


# ------------------------------------------- Pauli-string Trotter step (author ruling 2026-11-13)

def test_hamiltonian_strings_match_explicit_jw_algebra():
    """The structured string count equals the explicit JW algebra of gamma_mu2e_two_body (generic rank-0 one- plus
    two-body, charge conserving) in the valence spaces, where both apply. The Mo/Ru and e_max = 1, 2 checks with
    the oscillator one-body hops ran in the change log (scratch explicit_check.py): 114909, 1800, 57500."""
    for key in ("sd", "f7p3", "f7p3p1", "pf"):
        assert ch3.hamiltonian_strings_count(*ch3.step_space(key))["gamma"] == ch3.gamma_mu2e_two_body(key)["gamma"]


def test_hamiltonian_strings_per_step():
    """One rotation per Pauli string per Trotter step; app11 'Trotter steps ... (12900 Pauli strings in sd)'."""
    expect = dict(sd=12900, f7p3=9620, f7p3p1=18230, pf=82940, jj44=53854, mo_ru=114909, jj55=216072,
                  emax3=767264, emax4=6183358)
    for k, v in expect.items():
        assert ch3.hamiltonian_strings(k) == v, k
    # the stored oscillator counts (pauli/strings_emax*.json) agree with the counter's own output files
    import json, pathlib
    d = pathlib.Path(ch3.__file__).resolve().parents[1] / "applications" / "ch03_mu2e_0nubb" / "pauli"
    for k, v in ch3.HAMILTONIAN_STRINGS_STORED.items():
        f = d / f"strings_{k}.json"
        if f.exists():
            assert json.loads(f.read_text())["gamma"] == v, k
    # the per-step rotations of every survey cell are its string count, not N_orb^4
    s = ch3.survey(ch3.Assumptions())
    nt = ch3.n_trotter(ch3.Assumptions(), (1.0, 2.0))
    nt_al = ch3.n_trotter(ch3.Assumptions(), (2.327866, 2.327866))      # RV1118-3d: 27Al at the USDB gap
    for k, cell in s.items():
        n_k = nt_al if k == "al_sd" else nt
        _is(cell["n_rot"][0], cell["n_proj"] * n_k[0] * ch3.hamiltonian_strings(cell["space"]))


def test_rn_p1_01_li7_second_instance(a, r28, tex):
    """RN-P1-01 follow-up (2026-11-14): in the 0+ 4He state the five non-dipole responses vanish (four by
    selection rules, the spin-orbit one for the central stand-in); 7Li (3/2-) in the same 40-mode register and
    the same stand-in has L = 1, S = 1/2, and all six proton proxies are nonzero. Exact Lanczos:
    applications/ch03_mu2e_0nubb/light/light_nuclei.py."""
    import json, pathlib
    li = r28.intermediates["li7"]
    assert li["d"] == (248, 359) and li["d_fid999"] == (1978, 2801) and li["fits"] and not li["fid999_fits"]
    assert li["gamma_max"] == 52 and li["gamma_covered"]
    assert all(v > 0 for v in li["shot_factor"].values()) and len(li["shot_factor"]) == a.n_op_mu2e.value
    assert max(li["shot_factor"], key=li["shot_factor"].get) == "Phi''_0"
    assert ch3.round_sig(li["largest_factor"]) == 1.7e4
    # ruling of 2026-12-19, extended to 7Li: 52 strings for all six, no PREPARE^dag, the load as built,
    # measured AND erasure, AND-tree depth (was 3.6e4-5.6e4 T and 3.1-4.8 h, printed 3--5 h)
    assert li["gamma_shot"] == 52 and all(s["gamma"] == 52 and s["unprepare"] is False for s in li["shot"])
    assert li["t_shot"] == tuple(ch3.hadamard_shot_2028(a, 52, x)["t"] for x in li["d"])
    # 4-T AND (2026-12-20): 1.8e4-2.9e4 T, fits to D = 1068 (was 3.1e4-5.0e4 and 666 at 7 T). The wall is
    # reaction-limited and does not move
    assert li["t_shot"] == pytest.approx((18479.29, 28947.29), abs=0.01)
    assert li["superseded_and4_2026_12_20"]["t_shot"] == pytest.approx((31430.29, 49749.29), abs=0.01)
    assert tuple(ch3.round_sig(x) for x in li["t_shot"]) == (1.8e4, 2.9e4)
    assert li["d_break"] == 1068 == r28.intermediates["d_break_widest_proxy"]
    assert ch3.round_sig(li["shots"][0]) == 3.1e5 and ch3.round_sig(li["shots"][1]) == 2.8e6
    h = tuple(w / 3600 for w in li["wall_s"][0])                                       # eps = 0.3, D = 248 .. 359
    # ruling 2026-12-20: the erasure measurements at one reaction time per layer, 3.2-5.1 h (was 2.7-4.2 h)
    assert 3.1 <= h[0] < 3.2 and 5.1 <= h[1] < 5.2
    assert li["wall_hours_printed"] == "$3$--$5$ h"
    s20 = li["superseded_2026_12_20"]
    ho20 = tuple(w / 3600 for w in s20["wall_s"][0])
    assert 2.6 <= ho20[0] < 2.8 and 4.2 <= ho20[1] < 4.3 and s20["wall_hours_printed"] == "$3$--$4$ h"
    assert li["t_depth"] == s20["depth"] and all(r > t for r, t in zip(li["depth"], li["t_depth"]))
    # R5 record: the ladder in place of the AND tree, 7.4-12 h with its measurement layers (3.7-5.9 h without).
    # The model's ladder formula is within 0.6% of the explicit circuit's longest path at D = 100 and 600, and
    # its reaction depth within 1.6% of the circuit's.
    hl = tuple(w / 3600 for w in li["ladder"]["wall_s"][0])
    assert (ch3.round_sig(hl[0]), ch3.round_sig(hl[1])) == (7.4, 12)
    hl0 = tuple(w / 3600 for w in s20["ladder_wall_s"][0])
    assert (ch3.round_sig(hl0[0]), ch3.round_sig(hl0[1])) == (3.7, 5.9)
    for x, built, built_r in zip((100, 600), a.circuit_ladder_t_depth.value, a.circuit_ladder_reaction_depth.value):
        dd = ch3.depth_2028_hadamard(a, 24, x, True, counted=True, unprepare=False)
        assert 1 <= dd["ladder"] / built < 1.006
        assert 1 <= dd["ladder_reaction"] / built_r < 1.016
    # the superseded values (Gamma <= 128 bound, the PREPARE pair, the source's load bound)
    old = li["superseded_2026_12_19"]
    assert old["t_shot"] == pytest.approx((35836.34, 56185.34), abs=0.01) and old["d_break"] == 596
    ho = tuple(w / 3600 for w in old["wall_s"][0])
    assert 3 <= ho[0] < 3.5 and 4.5 <= ho[1] <= 5
    assert max(li["d_bias"]) < 0.0135
    # the stored proxies match the driver output
    root = pathlib.Path(ch3.__file__).resolve().parents[1] / "applications" / "ch03_mu2e_0nubb" / "light"
    for beta, k in (("10.0", 0), ("2.0", 1)):
        f = root / f"light_7Li_b{beta}_n99.json"
        if not f.exists():
            pytest.skip("light-nucleus outputs not on disk")
        r = json.load(open(f))
        assert (r["D_infid_0.01"], r["D_infid_0.001"]) == (li["d"][k], li["d_fid999"][k])
        for name, (lam, g, ex) in ch3.LI7_PROXIES.items():
            assert math.isclose(r["ops"][name + "_p"]["lam"], lam) and r["ops"][name + "_p"]["gamma"] == g
            assert math.isclose(r["ops"][name + "_p"]["exp"], ex[k])
        he = json.load(open(root / f"light_4He_b{beta}_n99.json"))
        assert all(v["shot_factor"] is None for n, v in he["ops"].items() if not n.startswith("M0"))
    if tex is None:
        pytest.skip("chapter .tex not on disk")
    for frag in ("On $^4$He four of the other five responses vanish by $0^+$ selection rules",   # R2-nuclear-5 2026-11-15 (was "the other five responses are null tests, four by")
                 "The same register holds $^7$Li ($3/2^-$)",   # R2-nuclear-1 2026-11-15 (was "holds a $^7$Li ground state")
                 "$(\\lambda/|\\langle\\hat{\\mathcal{O}}\\rangle|)^2=1.7\\times 10^{4}$",
                 "Fidelity $0.99$ needs $D=248$--$359$, which holds the six proton proxies to $1.3\\%$",   # R2-nuclear-7 2026-11-15 (proton)
                 "$0.999$ needs $2.0$--$2.8\\times 10^{3}$, above the 2028 target",
                 "six insertions, each at the dipole's $\\epsilon=0.1$ count", "; $3.1\\times 10^{5}$ on $^7$Li \\\\",   # re-pinned 2026-12-24 (markup card): the Shots row split into Shots and Campaign
                 "$D=10^{2}$); " + li["wall_hours_printed"] + " on $^7$Li"):   # 2026-12-19: was '$3$--$5$ h' (MD1117-20 2026-11-17: was 'on one machine; $3$--$5$ h on $^7$Li')
        assert frag in tex, frag


# ------------------------------------------------- ruling 2026-12-19, after the explicit circuit (R1 to R6)

CIRCUIT_DIR = pathlib.Path(ch3.__file__).resolve().parents[1] / "circuits" / "ch03_he4_dipole_hadamard"


def _circuit_counts():
    """counts.json of the explicit circuit. The paper's test tree has no circuits/ directory."""
    import json
    f = CIRCUIT_DIR / "counts.json"
    if not f.exists():
        pytest.skip("circuits/ch03_he4_dipole_hadamard/counts.json not on disk")
    return json.loads(f.read_text())


def test_ruling_1219_r1_insertion_is_the_dipoles_24_strings(a, r28):
    """R1: the 2028 dipole benchmark counts the dipole operator's own 24 strings by the model's generic
    functions. The Gamma <= 128 bound is a named intermediate, not the headline."""
    i = r28.intermediates
    dip = ch3.he4_dipole(a)
    assert i["gamma_lcu"] == dip["gamma_lcu"] == 24 and a.gamma_trunc.value == i["gamma_bound"] == 128
    one = i["insertion_counts"]
    assert one == ch3.insertion_cost(a, 24, 1, budget_rotations=41, unprepare=False)
    assert (one["k"], one["address_qubits"]) == (5, 5) and 2 ** 4 < 24 <= 2 ** 5
    assert one["rot_per_prepare"] == 2 ** 5 - 1 == 31 and one["toffoli_select"] == 24 - 1
    # the generic rotation tree is kept: the circuit's 19 rotations rely on 12 angles that vanish for this
    # operator, and that count is not adopted
    assert one["n_rot_prepare"] == 31 != 19
    # the bound stays for the record, and no headline number uses it
    bound = i["insertion_counts_gamma128_bound"]
    assert (bound["k"], bound["n_rot"], bound["n_toffoli"]) == (7, 254, 127)
    _is(i["t_insertion_gamma128_bound"][0], 5362.8826, 1e-7)
    for p in r28.breakdown:
        assert "128" not in p.note, p
    assert [p.count for p in r28.breakdown if p.name == "pauli_string_select_targets"] == [24]
    # the step of the ruling that R1 alone makes, in the composition of before the ruling
    st = i["ruling_2026_12_19_steps"]                     # a record of the 2026-12-19 ruling, at 7 T
    _rng(st["before"], (17020.3400, 100516.3400), 1e-8)
    _rng(st["r1_dipole_strings"], (12827.1998, 96323.1998), 1e-8)
    assert st["d_break"]["before"] == 596 and st["d_break"]["r1_dipole_strings"] == 627
    # what the bound covered: the one-body proxies of the other five responses have at most 52 strings
    # (LI7_PROXIES, the two spin-dependent ones). The shot with that insertion is a record. The headline, the
    # shot count and the wall time use the dipole's shot.
    assert i["gamma_widest_proxy"] == i["li7"]["gamma_max"] == 52 <= a.gamma_trunc.value
    assert i["gamma_widest_proxy"] == max(max(g for _, g, _ in ch3.LI7_PROXIES.values()),
                                          max(g for _, g in ch3.LI7_SIGMA_LAMBDA.values()))
    wide = i["widest_proxy_shot"]
    assert [(w["k"], w["n_rot"], w["n_toffoli"]) for w in wide] == [(6, 73, 1599), (6, 73, 12719)]
    assert wide[0] == ch3.hadamard_shot_2028(a, 52, 100) and wide[1] == ch3.hadamard_shot_2028(a, 52, 600)
    _rng(i["hard_ops_widest_proxy"], (7607.2937, 52087.2937), 1e-8)         # 4-T AND; 12404.29-90244.29 at 7 T
    _rng(i["fraction_widest_proxy"], (0.076073, 0.520873), 1e-5)
    assert i["d_break_widest_proxy"] == 1068 and i["hard_ops_widest_proxy"][1] < a.rfi_t_2028.value
    assert r28.hard_ops[0] < i["hard_ops_widest_proxy"][0] and r28.hard_ops[1] < i["hard_ops_widest_proxy"][1]


def test_ruling_1219_r2_no_prepare_dagger_in_the_hadamard_shot(a, r28):
    """R2: the plain Hadamard-test shot has PREPARE only. Amplitude estimation keeps the pair."""
    i = r28.intermediates
    with_pair, without = ch3.insertion_cost(a, 24, 1), ch3.insertion_cost(a, 24, 1, unprepare=False)
    assert (with_pair["n_rot_prepare"], without["n_rot_prepare"]) == (62, 31)
    assert with_pair["n_toffoli"] == without["n_toffoli"] == 23
    # the default is the pair, so every other caller (the 2033 insertions, the records) is unchanged
    assert ch3.insertion_cost(a, 128, 1)["n_rot"] == 254 and ch3.insertion_cost(a, 128, 2)["n_rot_prepare"] == 4 * 127
    assert ch3.insertion_cost(a, 128, 2, unprepare=False)["n_rot_prepare"] == 3 * 127      # only the last one drops
    lo, hi = i["shot"]
    assert lo["unprepare"] is False and lo["n_rot"] == hi["n_rot"] == 31 + 10
    # the shot with the pair is the record, and it is what one application of A costs under MLAE
    be = i["block_encoding_shot"]
    assert be[0]["n_rot"] == 62 + 10 and be[0]["n_toffoli"] == lo["n_toffoli"]
    _rng(i["hard_ops_block_encoding"], (7477.8905, 51957.8905), 1e-8)       # 4-T AND; 12190.89-90030.89 at 7 T
    assert i["d_break_block_encoding"] == 1069 < i["d_break"] == 1075
    for x in i["mlae"]:
        assert x["rot_per_query"] == 62 and x["counted_load"] is True and x["gamma"] == 24
    st = i["ruling_2026_12_19_steps"]
    _rng(st["r1_r2_no_prepare_dagger"], (12294.9434, 95790.9434), 1e-8)
    assert st["d_break"]["r1_r2_no_prepare_dagger"] == 631
    assert st["r1_r2_r3_counted_load"] == i["superseded_and4_2026_12_20"]["hard_ops"]
    assert st["d_break"]["r1_r2_r3_counted_load"] == 671


def test_ruling_1219_r3_load_counted_as_built(a):
    """R3: step 1 as unary iteration over the prefixes that hold an index below D, step 2 D - 2, step 5
    (D - 1)(2L - 2). Each term is at most the source's, and equal to the brute-force count."""
    for d, s1, s2, s5 in ((100, 178, 98, 1188), (600, 1168, 598, 10782)):
        cnt = ch3.sos_load_counted(d)
        L = math.ceil(math.log2(d))
        assert (cnt["step1_lookups"], cnt["step2_configuration_lookup"], cnt["step5_index_erasure"]) == (s1, s2, s5)
        assert cnt["total"] == s1 + s2 + s5 and cnt["source_bound"]["total"] == ch3.sos_load_toffoli(d)
        assert cnt["source_bound"] == dict(step1_lookups=2 ** (L + 1), step2_configuration_lookup=d,
                                         step5_index_erasure=(2 * L - 2) * d, total=ch3.sos_load_toffoli(d))
        # step 1 by brute force: the distinct l-bit prefixes of the indices 0 .. D-1
        brute = 0
        for lev in range(L):
            n = len({i >> (L - lev) for i in range(d)})
            assert n == cnt["prefixes_per_level"][lev]
            brute += 2 * max(n - 2, 0)
        assert brute == s1
    assert ch3.sos_load_counted(100)["total"] == 1464 and ch3.sos_load_toffoli(100) == 1556
    assert ch3.sos_load_counted(600)["total"] == 12548 and ch3.sos_load_toffoli(600) == 13448
    # at a power of two every prefix exists and step 1 is 2^(L+1) - 4L: the source's bound less the 2 ANDs
    # that unary iteration without a control saves in each of the 2L lookups
    for L in range(2, 12):
        cnt = ch3.sos_load_counted(2 ** L)
        assert cnt["step1_lookups"] == sum(2 * max(2 ** lev - 2, 0) for lev in range(L)) == 2 ** (L + 1) - 4 * L
    for d in range(3, 3000):
        cnt = ch3.sos_load_counted(d)
        b = cnt["source_bound"]
        assert all(0 <= cnt[k] <= b[k] for k in ("step1_lookups", "step2_configuration_lookup", "step5_index_erasure"))
        assert cnt["total"] >= ch3.sos_load_counted(d - 1)["total"]              # the count never falls with D
    # the docstring of the angle step now puts the subtraction CNOTs on the Fourier register
    doc = ch3.load_angle_cost.__doc__
    assert "onto\n    the Fourier register" in doc and "The CNOTs do not go onto the angle register" in doc
    # the 7Li instance follows the ruling since 2026-12-19. The source's bound is its superseded value.
    li = ch3.li7_2028(a)
    assert li["t_shot"][0] == pytest.approx(18479.29, abs=0.01)                    # 4-T AND; 31430.29 at 7 T
    assert li["superseded_2026_12_19"]["t_shot"][0] == pytest.approx(35836.34, abs=0.01)


def test_ruling_1219_model_equals_the_circuit_counts(a, r28):
    """The model's Hadamard-test shot against the explicit circuit's counts.json, variant without
    PREPARE-dagger, at D = 100 and D = 600, line item by line item. Every Toffoli count is equal. The
    differences that remain are asserted and explained here."""
    cj = _circuit_counts()
    i = r28.intermediates
    for end, d in enumerate((100, 600)):
        shot = i["shot"][end]
        assert shot == ch3.hadamard_shot_2028(a, 24, d) and shot["d"] == d
        for variant, erasure in (("measured", "measured"), ("toffoli", "toffoli")):
            m = shot if erasure == "measured" else i["toffoli_erasure_shot"][end]
            w = cj["without_prepare_dagger"]["circuit"][f"D{d}_{variant}"]
            g = w["groups"]
            # Toffolis: equal in every line item and in total (R3, and R4 for the toffoli variant)
            for name in ("load_step1_lookups", "load_step1_additions", "load_step2_configuration_lookup",
                         "load_steps3_4_6_identifier", "load_step5_index_erasure", "insertion_select",
                         "fourier_state", "hadamard_test_frame"):
                assert m["items"][name]["toffoli"] == g[name]["toffoli"], (d, variant, name)
            assert m["items"]["insertion_prepare"]["toffoli"] == g["insertion_prepare"]["toffoli"] == 0
            assert m["n_toffoli"] == w["n_toffoli"] == {("measured", 100): 1571, ("measured", 600): 12691,
                                                        ("toffoli", 100): 3142, ("toffoli", 600): 25382}[(variant, d)]
            # the Fourier state: equal, 10 rotations and one T
            assert (m["items"]["fourier_state"]["rot"], m["items"]["fourier_state"]["t_fixed"]) == \
                (g["fourier_state"]["rot"], g["fourier_state"]["t"]) == (10, 1)
            assert m["n_t_fixed"] == w["n_t_fixed"] == 1
            # remaining difference 1, PREPARE rotations: the model keeps the generic 2^5 - 1 = 31 angles (R1).
            # The circuit has 19, because 12 of the 31 Gray-code angles vanish for the dipole in its string
            # order. The ruling does not adopt that, so the circuit is under the model here.
            assert (m["items"]["insertion_prepare"]["rot"], g["insertion_prepare"]["rot"]) == (31, 19)
            assert (m["n_rot"], w["n_rot"]) == (41, 29)
            # remaining difference 2, c_T: a consequence of the rotation count, by the same rule on both sides
            _is(m["c_T"], c.t_per_rotation(c.eps_rot_for(41, 1e-2)))
            _is(w["c_t"], c.t_per_rotation(c.eps_rot_for(29, 1e-2)))
            assert (round(m["c_T"], 2), round(w["c_t"], 2)) == (16.10, 15.81)
            # T total: the whole difference is those rotations, 41 x 16.10 - 29 x 15.81 = 201.5 T
            _is(m["t"] - w["t_total"], 41 * m["c_T"] - 29 * w["c_t"], 1e-9)
            assert round(m["t"] - w["t_total"], 1) == 201.5
        w = cj["without_prepare_dagger"]["circuit"][f"D{d}_measured"]
        assert round(w["t_total"] / shot["t"], 4) == (0.9710, 0.9961)[end]         # circuit over model (0.9827, 0.9977 at 7 T)
        _is(w["t_over_model"], w["t_total"] / r28.hard_ops[end])
        # mid-circuit measurements: one per Toffoli on both sides (R4)
        assert shot["n_mid_circuit_measurements"] == w["n_and_erasures"] == shot["n_toffoli"]
        # logical qubits: the circuit allocates 91 and 106, the model's peak since the ruling of 2026-12-20. The
        # unbuilt layout's 85 and 88 are the record. The model's register is this allocation since card
        # R4-ch03-N08-F (2026-12-22). Before it the band 120 to 170 held a stated workspace allowance
        peak = i["system_qubits"] + max(ch3.sos_load_ancillae(d), shot["L"] + shot["angle"]["qubits_step1"])
        assert (w["logical_qubits"], peak) == ((91, 85), (106, 88))[end] and w["logical_qubits"] == r28.lq[end]
        assert w["logical_qubits"] < i["lq_allowance_superseded_2026_12_22"][0]
        assert w["logical_qubits"] == i["peak_lq"][end] and peak == i["peak_lq_layout_superseded"][end]
        # reaction depth (ruling 2026-12-20): the walk with each measured erasure one layer
        assert abs(w["reaction_depth"] - a.circuit_ladder_reaction_depth.value[end]) < 0.01
        assert w["reaction_depth"] == cj["without_prepare_dagger"]["circuit"][f"D{d}_toffoli"]["t_depth"]
        # remaining difference 4, T-depth: the circuit's ladder against the model's AND-tree input (R5)
        assert abs(w["t_depth"] - a.circuit_ladder_t_depth.value[end]) < 0.01
        assert round(w["t_depth"] / i["t_depth_per_shot"][end], 2) == (1.99, 2.57)[end]
    # the exported files carry the full block encoding. They are set beside the model's shot with the pair.
    for end, d in enumerate((100, 600)):
        w = cj["circuit"][f"D{d}_measured"]
        be = i["block_encoding_shot"][end]
        assert be["n_toffoli"] == w["n_toffoli"] and (be["n_rot"], w["n_rot"]) == (72, 48)
        assert round(w["t_total"] / be["t"], 4) == (0.9447, 0.9920)[end]          # (0.9661, 0.9954 at 7 T)
    # largest D under the reference count: the model is two below the circuit's closed form, from the rotations
    ld = cj["largest_d_under_reference_count"]
    # 4-T AND (2026-12-20): 1075 against 1077, and 586 against 588 with Toffoli erasure (671/672, 368/369 at 7 T)
    assert ld["model_d_break"] == i["d_break"] == 1075 and ld["circuit"]["without_prepare_dagger"]["measured"]["d_fit"] == 1077
    assert ld["model_d_break_toffoli_erasure"] == i["d_break_toffoli_erasure"] == 586
    assert ld["circuit"]["without_prepare_dagger"]["toffoli"]["d_fit"] == 588


def test_ruling_1219_r4_measured_and_erasure_is_the_convention(a, r28):
    """R4: one Toffoli and one mid-circuit measurement per AND. The count with a second Toffoli per AND is a
    named intermediate. Since the ruling of 2026-12-20 (R1) the AND costs 4 T (it was 7 T)."""
    i = r28.intermediates
    assert ch3.TOFFOLI_PER_AND == {"measured": 1, "toffoli": 2}
    assert i["and_erasure"] == "measured" and i["toffoli_per_and"] == 1
    assert a.insertion_t_per_toffoli.value == c.T_PER_TOFFOLI["and"] == 4
    assert i["shot_mid_circuit_measurements"] == i["shot_n_toffoli"] == (1571, 12691)
    for end in (0, 1):
        m, t = i["shot"][end], i["toffoli_erasure_shot"][end]
        assert t["n_toffoli"] == 2 * m["n_toffoli"] and t["n_rot"] == m["n_rot"] and t["c_T"] == m["c_T"]
        assert t["n_mid_circuit_measurements"] == 0
        _is(t["t"] - m["t"], 4 * m["n_toffoli"])
        _is(m["t"], 4 * m["n_toffoli"] + m["n_rot"] * m["c_T"] + 1)             # 4 T per AND (2026-12-20)
    _rng(i["hard_ops_toffoli_erasure"], (13229.1332, 102189.1332), 1e-8)     # 22655.13-178335.13 at 7 T
    assert (round(i["fraction_toffoli_erasure"][0], 2), round(i["fraction_toffoli_erasure"][1], 2)) == (0.13, 1.02)
    assert i["d_break_toffoli_erasure"] == 586                                   # 368 at 7 T
    assert i["superseded_and4_2026_12_20"]["d_break_toffoli_erasure"] == 368
    assert any(n.startswith("R4 (2026-12-19), the chapter's AND-erasure convention") for n in r28.notes)


def test_ruling_1219_r5_t_depth_headline_and_built_ladder(a, r28):
    """R5: the headline T-depth keeps the AND-tree input. The built ladder's depth and the shot time the wall
    rule gives it are named intermediates."""
    i = r28.intermediates
    dh = i["t_depth_hadamard"]
    ct = i["shot_c_T"]
    for end, (d, L) in enumerate(((100, 7), (600, 10))):
        cnt = ch3.sos_load_counted(d)
        tree = math.ceil(math.log2(2 * L - 1))
        seq = cnt["step1_lookups"] + cnt["step2_configuration_lookup"] + L * 12
        # compiled: lookups and additions in series, D - 1 flips of AND-tree depth, one rotation layer for the
        # Fourier state, then SELECT. PREPARE runs beside the load. No PREPARE^dag (R2).
        _is(dh[end]["compiled"], seq + (d - 1) * tree + ct + 23)
        _is(dh[end]["ladder"], seq + (d - 1) * (2 * L - 2) + ct + 23)
        assert dh[end]["prepare_pipelined"] == 2 ** 4 * ct < dh[end]["load_tree"]
        assert i["t_depth_per_shot"][end] == dh[end]["compiled"]
    assert tuple(round(x, 1) for x in i["t_depth_per_shot"]) == (795.1, 4920.1)       # was 2382, 7040
    assert tuple(round(dh[e]["ladder"], 1) for e in (0, 1)) == (1587.1, 12707.1)
    # the built ladder: an input held from the circuit's counts.json (compared with it below)
    assert a.circuit_ladder_t_depth.prov is c.Provenance.ASSUMED
    assert a.circuit_ladder_t_depth.value == (1578.81, 12665.81)
    assert "counts.json" in a.circuit_ladder_t_depth.src and "COMPUTED" in a.circuit_ladder_t_depth.note
    b = i["built_ladder"]
    assert b["t_depth"] == i["t_depth_built_ladder"] == a.circuit_ladder_t_depth.value
    # the model's own ladder formula puts every Toffoli of the shot in series. The built circuit is within 1%.
    assert tuple(round(x, 4) for x in b["t_depth_over_model_ladder"]) == (0.9948, 0.9968)
    assert tuple(round(x, 2) for x in b["t_depth_over_compiled"]) == (1.99, 2.57)
    # the wall rule on the built depth: N_T / D_T = 4.4 and 4.1 at 4 T per AND (7.4 and 7.1 at 7 T), below the
    # ten-factory baseline. Since the ruling of 2026-12-20 the wall takes the circuit's reaction depth 3111 and
    # 25321 (N_T / D_R = 2.2 and 2.0): D_R x 10 us + 0.1 ms
    assert tuple(round(x, 1) for x in b["f_star_per_end"]) == (4.4, 4.1)
    assert tuple(round(x, 1) for x in b["f_star_reaction_per_end"]) == (2.2, 2.0)
    assert b["reaction_depth"] == a.circuit_ladder_reaction_depth.value == (3110.81, 25320.81)
    assert a.circuit_ladder_reaction_depth.prov is c.Provenance.ASSUMED and "COMPUTED" in a.circuit_ladder_reaction_depth.note
    assert a.meas_layer_s.value == c.MEAS_LAYER_TIME_S == c.REACTION_TIME_S and a.meas_layer_s.prov is c.Provenance.ASSUMED
    for end in (0, 1):
        _is(b["t_shot_s"][end], max(r28.hard_ops[end] * 1e-6, b["reaction_depth"][end] * 1e-5) + 1e-4)
        _is(b["t_shot_s"][end], b["reaction_depth"][end] * 1e-5 + 1e-4)
        _is(b["wall_campaign_s"][end], i["shots"] * b["t_shot_s"][end])
        _is(b["t_shot_s_no_measurement_layers"][end], b["t_depth"][end] * 1e-5 + 1e-4)
    assert tuple(round(x, 4) for x in b["t_shot_s"]) == (0.0312, 0.2533) == tuple(round(x, 4) for x in i["t_shot_built_ladder_s"])
    assert tuple(round(x) for x in b["wall_campaign_s"]) == (613, 4979) and b["wall_campaign_s"] == i["wall_time_built_ladder_s"]
    assert (round(b["wall_campaign_s"][0] / 60), round(b["wall_campaign_s"][1] / 60)) == (10, 83)   # '$10$--$83$ min'
    assert tuple(round(x) for x in b["wall_campaign_s_no_measurement_layers"]) == (312, 2492)
    assert tuple(round(x, 2) for x in b["t_shot_over_headline"]) == (1.97, 2.58)
    # the headline stays the compiled (AND-tree) depth
    assert r28.wall_time_s[1] < b["wall_campaign_s"][1] and b["f_star_per_end"][0] < i["f_star_per_end"][0] < 10
    assert any("The tree is an input. It is not built." in n for n in r28.notes)
    cj = _circuit_counts()
    for end, d in enumerate((100, 600)):
        w = cj["without_prepare_dagger"]["circuit"][f"D{d}_measured"]
        assert abs(w["t_depth"] - b["t_depth"][end]) < 0.01
        # all but 8 (D = 100) and 41 (D = 600) of the circuit's Toffolis are in series, plus one rotation layer
        assert w["n_toffoli"] - w["t_depth_toffoli_layers_only"] == (8, 41)[end]
        _is(w["t_depth"], w["t_depth_toffoli_layers_only"] + w["c_t"])
        full = cj["circuit"][f"D{d}_measured"]                      # with PREPARE-dagger: 1,823 and 12,910
        assert round(full["t_depth"]) == (1823, 12910)[end]


def test_ruling_1219_r6_downstream_is_recomputed(a, r28):
    """R6: T per shot, c_T, the largest D, the walls, epsilon_l and the MLAE figures all follow from the
    functions. The old headline is kept whole as the intermediate superseded_2026_12_19."""
    i = r28.intermediates
    old = i["superseded_2026_12_19"]
    assert i["shot_n_rot"] == (41, 41) and i["shot_n_toffoli"] == (1571, 12691)
    _is(i["shot_eps_rot"], math.sqrt(1e-2 / 41))
    _is(i["shot_c_T"], 1.15 * math.log2(1 / math.sqrt(1e-2 / 41)) + 9.2)
    for end, d in enumerate((100, 600)):
        s = i["shot"][end]
        _is(r28.hard_ops[end], 4 * s["n_toffoli"] + 41 * i["shot_c_T"] + 1)       # 4 T per AND (2026-12-20)
        _is(r28.hard_ops[end], sum(v["t"] for v in s["items"].values()))
        _is(r28.hard_ops[end], i["t_insertion"][end] + i["load_t_range"][end] + i["load_angle_t"][end])
    _rng(r28.epsilon_l, (0.1 / 51425.1332, 0.1 / 6945.1332), 1e-8)                 # 1.9e-6 to 1.4e-5 (4-T AND)
    _rng(i["superseded_and4_2026_12_20"]["epsilon_l"], (0.1 / 89498.1332, 0.1 / 11658.1332), 1e-8)   # 1.12e-6 to 8.58e-6
    _rng(old["epsilon_l"], (0.1 / 100516.34, 0.1 / 17020.34), 1e-7)                # 9.9e-7 to 5.9e-6
    assert i["d_break"] == ch3.largest_d_under(a, lambda d: ch3.hadamard_shot_2028(a, 24, d)["t"]) == 1075
    assert r28.shots == (i["shots"], i["shots"]) and round(i["shots"]) == 19656    # the shot rule is not ruled
    assert r28.lq == (91, 106)                 # the built register since card R4-ch03-N08-F (2026-12-22), was (120, 170)
    # the breakdown is the D = 100 shot, line item by line item
    bd = {p.name: (p.count, p.t_each) for p in r28.breakdown}
    assert bd["sos_load_step1_lookups"] == (178, 4) and bd["sos_load_step2_lookup"] == (98, 4)
    assert bd["sos_load_step5_erasure"] == (1188, 4) and bd["load_angle_cadd"] == (84, 4)
    assert bd["prepare_rotation_tree"] == (31, i["shot_c_T"]) and bd["select_unary_iteration"] == (23, 4)
    assert bd["load_fourier_state"] == (10, i["shot_c_T"]) and bd["load_fourier_state_t"] == (1, 1.0)
    _is(r28.breakdown_total(), 6945.1332, 1e-8)                                     # 11658.1332 at 7 T
    # the superseded record is the old model at 7 T, unchanged
    before = ch3._model_2028_before_1219(ch3.at_7t(a))
    assert old["hard_ops"] == before.hard_ops and old["wall_time_s"] == before.wall_time_s
    _is(before.breakdown_total(), before.hard_ops[0])
    assert tuple(ch3.round_sig(x) for x in before.hard_ops) == (1.7e4, 1.0e5)
    # the dated note comes first, and the 2033 and co-design eras do not carry it
    assert r28.notes[0].startswith("Ruling 2026-12-19, after the explicit circuit")
    for era in ("2033", "codesign"):
        assert not any("2026-12-19" in n for n in ch3.model(a, era).notes)


# ---------------------------------------------------------------- records of 2026-12-21 (cards R4-ch03-*)
# Each test reads a stored output under applications/ch03_mu2e_0nubb/ and checks it against the model.
# No test here needs the interaction files or a long run.

APP3 = pathlib.Path(__file__).resolve().parents[2] / "applications" / "ch03_mu2e_0nubb"
CIRC3 = pathlib.Path(__file__).resolve().parents[2] / "circuits" / "ch03_he4_dipole_hadamard"


def _stored(path):
    import json
    assert path.exists(), path
    return json.loads(path.read_text())


def test_r4_n01_trotter_step_error_record(a):
    d = _stored(APP3 / "trotter" / "trotter_error_sd.json")
    assert d["card"] == "R4-ch03-N01" and d["dt_model_gev_inv"] == a.dt_gev_inv.value == 0.5     # step not changed
    assert d["dim"] == 64299 and d["strings_per_step"] == 12900 and d["classes"] == 1 + 16 + 1488
    assert d["strings_per_step"] == ch3.hamiltonian_strings_count(*ch3.step_space("sd"))["gamma"]
    assert d["checks"]["class_sum_vs_sm_matvec"] < 1e-10 and d["checks"]["norm_after_one_step"] < 1e-12
    # the exact states are the model's: the USDB gap and <O_SD>
    _is(d["exact"]["gap_mev"][0], a.gap_al27_usdb_mev.value, 1e-5)
    _is(d["exact"]["O_SD"], a.sd_element_expectation.value, 1e-4)
    m = d["at_model_step"]
    assert 3.6e-5 < m["ground_energy_shift_mev"] < 3.7e-5 and 6.9e-6 < m["ground_state_infidelity"] < 7.0e-6
    assert abs(m["gap_shift_relative"]) < 5e-6 and abs(m["O_SD_shift_relative"]) < 2e-6
    assert m["O_SD_shift_over_eps_mu2e"] < 1e-4
    # first order, schedule order: the errors grow as dt^2 from 0.5 to 16 GeV^-1
    runs = {r["dt_gev_inv"]: r for r in d["runs"] if r["formula"] == "first" and r["order"] == "schedule"}
    assert sorted(runs) == [0.5, 1.0, 2.0, 4.0, 8.0, 16.0]
    for dt, r in runs.items():
        scale = (dt / 0.5) ** 2
        _is(r["ground_state_infidelity"], scale * runs[0.5]["ground_state_infidelity"], 0.01)
        _is(r["ground_energy_shift_mev"], scale * runs[0.5]["ground_energy_shift_mev"], 0.01)
        _is(r["O_SD_shift_relative"], scale * runs[0.5]["O_SD_shift_relative"], 0.02)
        assert max(r["residual_mev"]) < 1e-6
    assert abs(runs[16.0]["O_SD_shift_relative"]) < 2e-3 < a.eps_mu2e.value
    # other orders of the classes at the model step give the same size of error
    same_step = [r for r in d["runs"] if r["formula"] == "first" and r["dt_gev_inv"] == 0.5]
    assert len(same_step) == 4 and all(6e-6 < r["ground_state_infidelity"] < 8e-6 for r in same_step)
    t = a.dt_gev_inv
    assert t.prov is c.Provenance.ASSUMED and t.src.endswith("trotter/trotter_error_sd.json")
    assert "R4-ch03-N01, 2026-12-21" in t.note and "not derived" in t.note


def test_r4_n02_gap_band_stands_for_measured_0plus_levels(a):
    d = _stored(APP3 / "gaps" / "ensdf_first_excited_0plus.json")
    assert d["card"] == "R4-ch03-N02" and tuple(d["band_mev"]) == a.gap_mev.value
    mev = {r["nucleus"]: r["first_excited_0plus_kev"] / 1e3 for r in d["levels"]}
    generic = [r["nucleus"] for r in d["levels"] if r["survey_space"] in ("jj44", "jj55")]
    inside = [n for n in generic if a.gap_mev.lo <= mev[n] <= a.gap_mev.hi]
    assert len(generic) == 8 and len(inside) == 7 and set(generic) - set(inside) == {"136Xe"}
    assert min(mev[n] for n in generic) > a.gap_mev.lo and max(mev[n] for n in inside) < a.gap_mev.hi
    assert all(r["in_band_1_2_mev"] == (r["nucleus"] in inside) for r in d["levels"] if r["nucleus"] in generic)
    # no jj44 or jj55 level reaches the 4 MeV case. The pairs outside the band are the model's own ENSDF fields
    assert max(mev[n] for n in generic) < 2.6 < a.gap_large_mev.value
    for nuc, f in (("48Ca", "gap_0plus_ensdf_ca48_mev"), ("48Ti", "gap_0plus_ensdf_ti48_mev"),
                   ("100Mo", "gap_0plus_ensdf_mo100_mev"), ("100Ru", "gap_0plus_ensdf_ru100_mev")):
        _is(mev[nuc], getattr(a, f).value, 1e-3)
        assert not (a.gap_mev.lo <= mev[nuc] <= a.gap_mev.hi) or nuc == "100Ru"
    assert "R4-ch03-N02, 2026-12-21" in a.gap_mev.note and "136Xe" in a.gap_mev.note
    assert "R4-ch03-N02, 2026-12-21" in a.gap_large_mev.note and "No derivation on record" in a.gap_large_mev.note
    assert a.gap_large_mev.src == ch3.APP_GAPS_ENSDF and (APP3.parents[1] / ch3.APP_GAPS_ENSDF).exists()


def test_r4_n04_basis_cutoffs_carry_their_sources(a):
    al, ge = a.emax_converged_al, a.emax_converged_ge
    assert al.value == (8, 10) and ge.value == (10, 14)                                   # values not changed
    assert tuple(ch3.ho_spatial_orbitals(e) for e in al.value) == a.ho_orbitals_quoted.value == (165, 286)
    # 27Al: the upper end has a checked source, the lower end has none and the tag says so
    assert al.prov is c.Provenance.ASSUMED and al.src == "arxiv_2412_04545"
    assert "Lower end 8: no source on record, card R4-ch03-N04, 2026-12-21" in al.note
    # 76Ge: both ends have a checked source
    assert ge.prov is c.Provenance.CITED and "arxiv_2308_15634" in ge.src and "2008.06588" in ge.src
    assert "R4-ch03-N04, 2026-12-21" in ge.note


def test_r4_n05_gxpf1a_against_kb3g_in_full_pf(a):
    d = _stored(APP3 / "gaps" / "gxpf1a_vs_kb3g_pf.json")
    assert d["card"] == "R4-ch03-N05"
    # recompute the two ratios from the stored runs
    gap = {}
    for snt in ("kb3g", "gxpf1a"):
        for nuc in ("48Ca", "48Ti"):
            g = _stored(APP3 / "gaps" / f"gap_{snt}_pf_{nuc}_J0.0.json")
            assert g["dim"] == {"48Ca": 12022, "48Ti": 634744}[nuc] and all(abs(j) < 1e-6 for j in g["J"])
            gap[snt, nuc] = g["E"][1] - g["E"][0]
            _is(gap[snt, nuc], d["gap_0plus_mev"][snt][nuc])
    _is(gap["kb3g", "48Ca"], a.gap_0plus_pf_ca48_mev.value, 1e-6)
    _is(gap["kb3g", "48Ti"], a.gap_0plus_pf_ti48_mev.value, 1e-6)
    inv = {snt: 1 / gap[snt, "48Ca"] + 1 / gap[snt, "48Ti"] for snt in ("kb3g", "gxpf1a")}
    _is(inv["gxpf1a"] / inv["kb3g"], d["inverse_gap_sum_ratio_gxpf1a_over_kb3g"])
    assert 1.015 < inv["gxpf1a"] / inv["kb3g"] < 1.025
    lam = {snt: abs(_stored(APP3 / "kb3g" / f"lam_{snt}_pf.json")["lam_over_M"]) for snt in ("kb3g", "gxpf1a")}
    _is(lam["kb3g"], a.lam_over_m_pf.value, 1e-6)
    _is((lam["gxpf1a"] / lam["kb3g"]) ** 2, d["projection_shots_ratio_gxpf1a_over_kb3g"], 1e-6)
    # the T per shot of the KB3G side is the model's, and the ratio follows the 1/Delta sum
    kb = ch3.simplified_0nubb(a)["pf_projection_0plus"]
    _rng(d["t_per_shot_two_projections"]["kb3g"], kb["t"], 1e-9)
    for r in d["t_per_shot_ratio_gxpf1a_over_kb3g"]:
        _is(r, inv["gxpf1a"] / inv["kb3g"], 2e-3)
    # what the paper prints (app11:148): 2% more per shot, 1.4 times the projection shots
    assert d["printed"]["per_shot_percent_more"] == 2 and d["printed"]["projection_shots_times"] == 1.4
    assert "gxpf1a_vs_kb3g_pf.py" in (APP3 / "gaps" / "reproduce.sh").read_text()
    assert "run_gaps.py gxpf1a pf 48Ti 0 0 3" in (APP3 / "gaps" / "reproduce.sh").read_text()


def test_kb3g_ladder_records_against_their_files(a):
    """Added 2026-12-28: the six lambda/|M| and p_ref literals of the ladder against kb3g/lam_kb3g_*.json."""
    f = {sp: _stored(APP3 / "kb3g" / f"lam_kb3g_{sp}.json") for sp in ("f7p3", "f7p3p1", "pf")}
    _is(a.lam_over_m_f7p3.value, abs(f["f7p3"]["lam_over_M"]), 1e-6)
    _is(a.lam_over_m_f7p3p1.value, abs(f["f7p3p1"]["lam_over_M"]), 1e-6)
    _is(a.lam_over_m_pf.value, abs(f["pf"]["lam_over_M"]), 1e-6)
    _is(a.p_ref_f7p3.value, f["f7p3"]["p_ref"], 1e-5)
    _is(a.p_ref_pf_record.value, f["pf"]["p_ref"], 5e-5)          # the literal 0.90220 is the file's 0.9022 to four figures
    # the f7/2 p3/2 p1/2 overlap: the file holds 0.97087 and the literal 0.97093. The file is the record. The literal
    # is 6e-5 above it and is left so that no exported value moves. Only the middle bar of the survey figure,
    # panel (b), uses it (5.7e5 shots at either value)
    assert round(f["f7p3p1"]["p_ref"], 5) == 0.97087 and a.p_ref_f7p3p1_record.value == 0.97093
    _is(a.p_ref_f7p3p1_record.value, f["f7p3p1"]["p_ref"], 1e-4)
    bar = [(a.lam_over_m_f7p3p1.value / 0.6) ** 2 / p for p in (a.p_ref_f7p3p1_record.value, f["f7p3p1"]["p_ref"])]
    assert all(ch3.round_sig(x) == 5.7e5 for x in bar)
    assert "0.97087" in a.p_ref_f7p3p1_record.note and a.p_ref_f7p3p1_record.src == "kb3g/lam_kb3g_f7p3p1.json"


def test_r4_n07_concurrency_is_rederived_from_a_built_schedule(a, r33):
    d = _stored(APP3 / "trotter" / "commuting_schedule_sd.json")
    assert d["card"] == "R4-ch03-N07"
    cnt = ch3.hamiltonian_strings_count(*ch3.step_space("sd"))
    assert all(d["class_counts"][k] == cnt[k] for k in d["class_counts"]) and cnt["gamma"] == 12900
    assert len(d["class_order"]) == 1 + cnt["hops_bare"] + cnt["supports4"] == 1505
    s = d["schedule"]
    assert s["in_flight"] == a.trotter_concurrency.value == 12                              # value not changed
    assert s["layers_per_step"] == 12900 // 12 == 1075 and s["empty_slots"] == 0 and s["layers_not_full"] == 0
    for g, row in d["by_in_flight"].items():
        assert row["layers_per_step"] * int(g) - 12900 == row["empty_slots"] >= 0
        assert row["layers_per_step"] - row["layers_if_every_layer_full"] <= 1
    # the model's T-depth, recomputed with the layers of the stored schedule
    it = r33.intermediates
    for end, (c_, g_) in enumerate(zip(it["insertion_sd_counts"], it["gamma_ins_sd"])):
        n_rot_prep = c_["n_rot_circuit"] - c_["n_rot"]
        tail = ch3.depth_2033(a, c_, g_, 12) - n_rot_prep * c_["c_T"] / 12
        depth = n_rot_prep / 12900 * s["layers_per_step"] * c_["c_T"] + tail
        _is(depth, it["t_depth_per_shot"][end])
        _is(depth, d["with_this_schedule"]["t_depth_per_shot"][end])
        assert it["t_per_shot"][end] / depth >= 10
    assert d["with_this_schedule"]["f_star_at_least_10"] is True
    assert d["ancillae_for_the_rotations"]["total"] == [12, 24]
    t = a.trotter_concurrency
    assert t.prov is c.Provenance.ASSUMED and t.src.endswith("trotter/commuting_schedule_sd.json")
    assert "R4-ch03-N07, 2026-12-21" in t.note and "factory.json" not in t.note


def test_r4_l01_published_load_improvement_is_a_record_only(a, r28):
    d = _stored(APP3 / "load_recount" / "load_recount_rw.json")
    assert d["card"] == "R4-ch03-L01" and "2601.09388" in d["reference"]
    # Eq. (1) of the reference at the two ends of the 2028 band, 40 system qubits
    for dd, (m, batches, tof) in {100: (32, 4, 255), 600: (16, 38, 1228)}.items():
        b = ch3.rw_isometry_bound(dd, 40)
        assert (b["m"], b["batches"], b["toffoli"]) == (m, batches, tof)
        assert b == {k: (v if k != "bound" else float(v)) for k, v in d["bound_at"][str(dd)].items()}
        L = b["L"]
        _is(b["bound"], batches * (2 * m + (L - math.log2(m)) / 2 - 3) + 1.5 * L - 1 - math.log2(m) / 2)
    rec = ch3.load_recount_rw(a)
    _rng(rec["he4_t_per_shot"], (2821.1332, 10817.1332), 1e-8)
    _rng(rec["he4_t_per_shot"], d["record"]["he4_t_per_shot"], 1e-12)
    assert rec["d_break"] == d["record"]["d_break"] == 6024
    assert rec["li7_fid999_fits"] is True and rec["headline_changed"] is False
    assert list(rec["not_recounted"]) == d["record"]["not_recounted"] and "T-depth" in rec["not_recounted"]
    # nothing exported moves: the headline is the walked count of the built circuit
    _rng(r28.hard_ops, (6945.1332, 51425.1332), 1e-8)
    _rng(r28.hard_ops, d["exported_headline_unchanged"]["hard_ops"], 1e-12)
    _rng(rec["he4_t_per_shot_built"], r28.hard_ops, 1e-12)
    assert r28.intermediates["d_break"] == d["exported_headline_unchanged"]["d_break"] == 1075
    assert not any("2601.09388" in n or "R4-ch03-L01" in n for n in r28.notes)


def test_r4_n08_counted_workspace_beside_the_model_registers(a, r28, r33):
    """The record of card R4-ch03-N08 (2026-12-21). Since card R4-ch03-N08-F, option (b), 2026-12-22, the model
    takes its counts: the test pins the model to the record, row by row, and the allowances as the record."""
    d = _stored(APP3 / "workspace" / "workspace_count.json")
    assert d["card"] == "R4-ch03-N08" and d["applied"].startswith("R4-ch03-N08-F option (b)")
    counts = _stored(CIRC3 / "counts.json")
    e28 = d["era_2028"]
    for tag, dd in (("100", 100), ("600", 600)):
        row = e28["by_d"][tag]
        L, b, k = row["L"], row["b"], row["k"]
        assert L == math.ceil(math.log2(dd)) and k == math.ceil(math.log2(24))
        rule = 40 + L + max(2 * b - 1, 4 * L - 3, k) + b + 1 + k
        assert rule == row["logical_qubits_by_rule"] == row["logical_qubits_built"] == sum(row["built"].values())
        assert row["built"] == row["qasm_declared"] == row["by_rule"] and row["rule_equals_built"] is True
    assert tuple(e28["counted_register"]) == (91, 106) and tuple(e28["counted_workspace"]) == (51, 66)
    assert e28["amplitude_estimation"]["logical_qubits"] == 123 and e28["amplitude_estimation"]["built"] is False
    built = [v for v in _walk_values(counts, "registers") if isinstance(v, dict) and "sys" in v]
    assert sorted(sum(v.values()) for v in built)[0] == 91 and max(sum(v.values()) for v in built) == 106
    # card R4-ch03-N08-F (2026-12-22): the model takes the count. It held (120, 170) with n_anc_2028 = (80, 130),
    # and (74, 174) with n_anc = (50, 150)
    assert r28.lq == tuple(e28["model_register"]) == tuple(e28["counted_register"]) == (91, 106)
    assert a.n_anc_2028.value == tuple(e28["model_allowance"]) == tuple(e28["counted_workspace"]) == (51, 66)
    assert e28["model_equals_count"] is True
    assert tuple(e28["register_before_2026_12_22"]) == (120, 170)
    assert tuple(e28["allowance_before_2026_12_22"]) == ch3.N_ANC_ALLOWANCE_BEFORE_N08F["2028"] == (80, 130)
    assert a.n_anc_2028.prov.value == a.n_anc.prov.value == "assumed"
    for t in (a.n_anc, a.n_anc_2028):
        assert t.note.startswith("COMPUTED") and "R4-ch03-N08-F" in t.note and "workspace_count.json" in t.src
    e33 = d["era_2033"]
    assert r33.lq == tuple(e33["rows"]["al_sd"]["counted_register"]) == (63, 77)
    assert a.n_anc.value == tuple(e33["counted_workspace_band"]) == tuple(e33["model_n_anc"]) == (38, 60)
    surv = ch3.survey(a)
    f7p3 = r33.intermediates["simplified_0nubb"]["f7p3_projection"]
    model_rows = {k: surv[k]["register_count"] for k in ("al_sd", "pf", "jj44", "mo_ru", "jj55")} | {
        "f7p3": f7p3["register_count"]}
    assert r33.intermediates["lq_counted"] == {k: v["lq"] for k, v in model_rows.items()}
    assert all(surv[k]["lq_counted"] for k in ("al_sd", "pf", "jj44", "mo_ru", "jj55"))
    assert not any(c["lq_counted"] for k, c in surv.items() if k.startswith("al_emax"))
    want = {"al_sd": ((63, 77), (74, 174)), "pf": ((81, 98), (90, 190)), "jj44": ((85, 102), (94, 194)),
            "mo_ru": ((96, 113), (104, 204)), "jj55": ((107, 124), (114, 214)), "f7p3": ((62, 74), (74, 174))}
    for key, (counted, before) in want.items():
        row = e33["rows"][key]
        assert tuple(row["counted_register"]) == tuple(row["model_register"]) == counted
        assert row["model_equals_count"] is True and tuple(row["register_before_2026_12_22"]) == before
        assert tuple(row["allowance_before_2026_12_22"]) == ch3.N_ANC_ALLOWANCE_BEFORE_N08F["2033"] == (50, 150)
        # the model's own rule (counted_register_2033) against the record's count, stage by stage
        m = model_rows[key]
        assert m["lq"] == counted and m["workspace"] == tuple(row["counted_workspace"])
        assert m["stage_preparation"] == tuple(row["stage_preparation"])
        assert m["stage_query"] == tuple(row["stage_query"])
        assert m["phase_register"] == tuple(row["phase_register"]) and m["address"] == tuple(row["address"])
        assert m["rotation_ancillae"] == row["rotation_ancillae"] == 2 * a.trotter_concurrency.value
        kk = tuple(math.ceil(math.log2(g)) for g in row["gamma"])
        p = (1, math.ceil(math.log2(row["n_trotter"][1])))
        assert tuple(row["address"]) == tuple(row["select_ands"]) == kk and tuple(row["phase_register"]) == p
        prep = tuple(row["modes"] + pp + 2 * e33["in_flight"] + k_ for pp, k_ in zip(p, kk))
        query = tuple(row["modes"] + 2 * k_ + 1 + (pp if row["pair"] else 0) for pp, k_ in zip(p, kk))
        assert tuple(row["stage_preparation"]) == prep and tuple(row["stage_query"]) == query
        assert counted == tuple(max(x, y) for x, y in zip(prep, query))
        assert counted[1] < before[1] and counted[0] < before[0]
    assert e33["in_flight"] == a.trotter_concurrency.value
    assert tuple(e33["rows"]["al_sd"]["gamma"]) == tuple(r33.intermediates["gamma_ins_sd"])


def _walk_values(obj, key):
    """Every value stored under `key` anywhere in a nested dict or list."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k == key:
                yield v
            yield from _walk_values(v, key)
    elif isinstance(obj, list):
        for v in obj:
            yield from _walk_values(v, key)
