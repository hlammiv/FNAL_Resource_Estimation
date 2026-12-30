"""Ch. 4 (hybrid LQCD): every named number the prose states, checked against the model.

Tolerances are stated per assertion. Since ruling R4 (2026-09-28) the chapter carries exact
values and rounds the printed result once. Since ruling R7 (2026-09-28) the 2028 demonstrator is
the FREE-FERMION block encoding of arXiv:2407.13080 at V = 4^4: the tests below build the
matrix with plain Python lists, independently of the model, and pin the column register, the
sparsity, the spectrum and log det W, lambda_min(W/s), the 18 / 34 register and the per-shot range.
Since ruling 'SHIFT + 1%' (2026-09-28) the QET target is the paper's shifted one and the tolerance
is the one that guarantees 1% on log det W: d = 84, 2.0e4-4.1e4 T per shot (at the fixed 1e-4), 1.4e6 shots.
Since ruling R-TOL (2026-09-29) the synthesis error is 1e-2 per shot and each end of the band sets
eps_rot = sqrt(1e-2/N_rot) from its own rotations. R-TOL does not count Clifford+T-exact rotations; at
s = 2(m0^2+2K^2) the O_A angle theta_0 = 0, so both ends hold 336 rotations: 1.8e4-3.4e4 T per shot.
Since ruling SYN-BUDGET (2026-09-29) EPS_SYN = 1e-2 stays the report-wide default, but the 2028 circuit
sets eps_syn = 0.1 x the polynomial tolerance 1.784e-3 = 1.784e-4 per shot: eps_rot = 7.3e-4, 21.2 T per
rotation, 1.9e4-3.5e4 T per shot; synthesis adds 0.1% of log det W to the 2% combined worst case.
The old strict xfail test_2028_neighbor_register_matches_box ('box 4 vs equation 6') is
superseded by R7 and removed: 4 is the free circuit's column register, 6 the gauged one's.
Since round R11 (2026-09-30, apply_log/r11_ch04.md) d_inv is the LP minimum kappa ln(1/eps_rel) at
eps_rel = e^-5 = 0.674% of the peak of 1/x: 500 at kappa = 1e2, 5e3 at kappa = 1e3 (was 1e4), so the
co-design instance is ~1e12 T (was 2e12); the per-shot reduction deliverable is ~10x (was 'cut d_inv by
1e2x') and 48^3x96 needs ~2e2x against 6-20x of levers. Every rung prices Hadamard-test sampling.
Since R11b (2026-09-30, apply_log/r11b_ch04.md) the Ch. 4 lever (ii), '~2-3x lower QSP degree', is
dropped (d = 84 is at the LP floor): the gauged 4^4 gets 6-20x against 27.5x and fits at no lever setting.
Since ruling E27 (H. Lamm, 2026-10-02, apply_log/r23_ch04.md) the report assumes ONE quantum machine: every
wall time is serial, shots x (T x 1 us + 0.1 ms). The 1000-LQ campaign is 27.0 yr = 5.4x the 5-year horizon
(18 configurations fit); the 1e4-LQ campaign is 6.3e3x the horizon after the 10.3x per-shot reduction. No
machine count, 'device count' or shot-parallel language may appear in the chapter or the model.
Since rulings R1, R3, R7, R9, R10 (H. Lamm, 2026-10-02, apply_log/r25_ch04.md): the Tr M^-1 rungs block-encode M at
D V log2 V (83 LQ, 2.1e8 T at 2033; 90 LQ, 2.6e11 T at 1e4 LQ); the 2033 readout is the block-encoding success
probability, with a first result (1 configuration, 30%) and a campaign (3 configurations, 20%); the Banks-Casher
mode number is the 2033 demonstration row; every wall is depth-bound where F* < 10 (2028: 74 ms per shot, 6.5 h).
Since the ruling on card R9-ch04-07 (H. Lamm, 2026-12-28, option a) the counted 2033 link load is three parallel
unary-iteration subtrees with their measured erasures counted as measurement layers: 186 LQ (84 + 102), F* = 12,
D_M = D_T, 356 s per shot, first result 47-166 d, campaign 0.86-3.1 yr. The post-2033 walls count the erasures of
their unary-iteration end.
"""

import cmath
import importlib.util
import itertools
import json
import math
import sys
from dataclasses import replace
from pathlib import Path

import pytest

from estimates import common as c
from estimates import ch04_hybrid_lqcd as m

A = m.Assumptions()
R28 = m.model(A, "2028")
R33 = m.model(A, "2033")
RCD = m.model(A, "codesign")
I28, I33, ICD = R28.intermediates, R33.intermediates, RCD.intermediates

M0, K, D = 0.4, 1.0, 4


def near(x, y, tol):
    return math.isclose(x, y, rel_tol=tol)


# --- the free staggered matrix, built here with plain lists (arXiv:2407.13080 Eq. 16) ----------

def staggered_M(L, m0=M0, K=K, antiperiodic_t=False):
    """Sparse rows {column: value} of M_mn = (K/2) sum_mu eta_mu(m) (delta_{n,m+mu} - delta_{n,m-mu})
    + m0 delta_{nm}, eta_mu(m) = (-1)^(m_1 + ... + m_{mu-1}). Returns (sites, rows)."""
    sites = list(itertools.product(range(L), repeat=D))
    index = {s: i for i, s in enumerate(sites)}
    rows = []
    for s in sites:
        row = {index[s]: m0}
        for mu in range(D):
            eta = -1 if sum(s[:mu]) % 2 else 1
            for hop in (+1, -1):
                t = list(s)
                t[mu] += hop
                wraps = t[mu] < 0 or t[mu] >= L
                bc = -1.0 if (wraps and antiperiodic_t and mu == D - 1) else 1.0
                t[mu] %= L
                j = index[tuple(t)]
                row[j] = row.get(j, 0.0) + hop * 0.5 * K * eta * bc
        rows.append({j: v for j, v in row.items() if abs(v) > 1e-15})
    return sites, rows


def mdag_m(rows):
    """W = M^T M for real M, as sparse rows: W[a][c] = sum_b M[b][a] M[b][c]."""
    w = [dict() for _ in rows]
    for row in rows:
        for a, va in row.items():
            for cc, vc in row.items():
                w[a][cc] = w[a].get(cc, 0.0) + va * vc
    return [{j: v for j, v in r.items() if abs(v) > 1e-12} for r in w]


SITES4, M4 = staggered_M(4)
W4 = mdag_m(M4)


def test_2028_column_register_and_sparsity():
    # arXiv:2407.13080 Sec. II.2: 'only nine nonzero entries in each row/column' = 2D+1; the column
    # register l is 4 qubits (l = 0-7 hops, 8 <= l < 16 diagonal). app12:92,111,119.
    assert I28["nnz_per_column"] == 9 == 2 * D + 1 == I28["nnz_formula_2D_plus_1"]
    assert I28["column_qubits"] == 4 == math.ceil(math.log2(9)) == I28["column_qubits_formula"]
    assert 2 ** I28["column_qubits"] >= I28["nnz_per_column"]
    # the paper's 'six qubits' is the U(1)-gauged matrix, 33 nonzeros (Sec. II.3); Eq. Nq prints that one
    assert I28["column_qubits_gauged"] == 6 == math.ceil(math.log2(2 * D * D + 1))
    assert I33["neighbor_qubits_M_dag_M"] == 6 and I33["neighbor_qubits"] == 4   # R3: the 1000-LQ box encodes M


def test_2028_W_is_eq24_with_nearest_neighbours_cancelled():
    # Eq. (24): W = (m0^2 + 2K^2) delta - (K^2/4) sum_mu (delta_{a+2mu} + delta_{a-2mu}). Built from M here,
    # compared entry by entry with the model's Eq. (24) rows. On L = 4 the +2mu and -2mu sites coincide,
    # so each row holds 5 distinct sites (diagonal 2.16, four entries of -2 x K^2/4 = -0.5), not 9.
    index = {s: i for i, s in enumerate(SITES4)}
    assert len(W4) == 256 == I28["V"]
    for s, row in zip(SITES4, W4):
        eq24 = {index[t]: v for t, v in m.free_W_row(s, 4, M0, K).items()}
        assert row.keys() == eq24.keys()
        assert all(near(row[j], eq24[j], 1e-12) for j in row)
        assert len(row) == 5 == I28["nnz_distinct_sites_this_L"]
        assert near(row[index[s]], 2.16, 1e-12) and near(row[index[s]], I28["W_diagonal"], 1e-12)
        assert sorted(v for j, v in row.items() if j != index[s]) == pytest.approx([-0.5] * 4)
    assert I28["W_hop"] == -0.25
    # on a lattice where the two-hop sites are distinct the row has the paper's nine entries
    assert len(m.free_W_row((0,) * D, 8, M0, K)) == 9


def test_2028_W_spectrum_and_logdet():
    # app12:26,111,115: eigenvalues 0.16, 1.16, 2.16, 3.16, 4.16 with multiplicities 16, 64, 96, 64, 16;
    # log det W = 150.5528 (the validation target, printed 150.55). Plane waves are a complete
    # orthonormal set, so checking W v = lambda v on all 256 of them fixes the whole spectrum.
    spec = {}
    for n in itertools.product(range(4), repeat=D):
        v = [cmath.exp(2j * math.pi * sum(a * b for a, b in zip(n, s)) / 4) for s in SITES4]
        lam = M0 ** 2 + K ** 2 * sum(math.sin(2 * math.pi * a / 4) ** 2 for a in n)
        for i, row in enumerate(W4):
            wv = sum(val * v[j] for j, val in row.items())
            assert abs(wv - lam * v[i]) < 1e-12
        key = round(lam, 9)
        spec[key] = spec.get(key, 0) + 1
    assert spec == {0.16: 16, 1.16: 64, 2.16: 96, 3.16: 64, 4.16: 16}
    assert {round(k, 9): n for k, n in I28["W_spectrum"].items()} == spec
    logdet = sum(n * math.log(lam) for lam, n in spec.items())
    assert near(logdet, 150.5528, 1e-6)
    assert near(I28["logdet_W"], logdet, 1e-12)
    assert near(I28["lambda_min_W"], 0.16, 1e-12) and near(I28["lambda_max_W"], 4.16, 1e-12)
    assert near(I28["kappa_W"], 26, 1e-12)                          # app12:26 'kappa = 26'
    # the paper's bound (App. B, Eq. B11): m0^2 <= lambda <= m0^2 + 16 K^2
    assert M0 ** 2 <= I28["lambda_min_W"] + 1e-12 and I28["lambda_max_W"] <= M0 ** 2 + 16 * K ** 2


def test_2028_spectrum_dense_crosscheck():
    np = pytest.importorskip("numpy")
    w = np.zeros((256, 256))
    for i, row in enumerate(W4):
        for j, v in row.items():
            w[i, j] = v
    ev = np.linalg.eigvalsh(w)
    vals, counts = np.unique(np.round(ev, 9), return_counts=True)
    assert dict(zip(vals.tolist(), counts.tolist())) == {0.16: 16, 1.16: 64, 2.16: 96, 3.16: 64, 4.16: 16}
    assert near(np.linalg.slogdet(w)[1], I28["logdet_W"], 1e-10)


def test_2x2x2x2_is_degenerate():
    # app12:26: 'The smaller V=2^4 periodic lattice is degenerate': +mu and -mu neighbors coincide, the
    # hopping cancels, M = m0 x identity and W = 0.16 x identity. Antiperiodic in t: W = 1.16 x identity.
    _, m2 = staggered_M(2)
    assert all(row == {i: M0} for i, row in enumerate(m2))
    w2 = mdag_m(m2)
    assert all(list(row) == [i] and near(row[i], 0.16, 1e-12) for i, row in enumerate(w2))
    _, m2a = staggered_M(2, antiperiodic_t=True)
    assert any(len(row) > 1 for row in m2a)
    w2a = mdag_m(m2a)
    assert all(list(row) == [i] and near(row[i], 1.16, 1e-12) for i, row in enumerate(w2a))
    # the model says the same, and prices the paper's O_c as the identity there
    r = m.model(replace(A, L_2028=c.Assumed(2, "x")), "2028")
    assert r.intermediates["degenerate_M_is_m0_identity"]
    assert r.intermediates["W_spectrum"] == {0.16: 16}
    assert r.intermediates["oc_toffolis_per_query"] == (0, 0)
    assert not I28["degenerate_M_is_m0_identity"]


def test_2028_subnormalization_and_lambda_min_seen_by_the_qet():
    # arXiv:2407.13080 Eqs. 25-26: cos(theta_0/2) = 2(m0^2+2K^2)/s, cos(theta_1/2) = -4K^2/s, so
    # s >= 2(m0^2+2K^2) = 4.32 and s >= 4. app12:26,112: s = 4.32, lambda_min/s = 0.037.
    s = I28["be_subnormalization_s"]
    assert near(s, 2 * (M0 ** 2 + 2 * K ** 2), 1e-12) and near(s, 4.32, 1e-12)
    assert s >= 4 * K ** 2
    assert abs(2 * (M0 ** 2 + 2 * K ** 2) / s) <= 1 and abs(-4 * K ** 2 / s) <= 1      # the arccos exist
    assert near(I28["lambda_min_over_s"], 0.16 / 4.32, 1e-12)
    assert near(I28["lambda_min_over_s"], 0.037, 0.002)              # printed 0.037
    assert I28["lambda_max_over_s"] <= 1
    # log det W = sum log(lambda/s) + V log s; the V log s term is added back classically (app12:115)
    assert near(I28["V_log_s"], 256 * math.log(4.32), 1e-12)
    assert near(I28["sum_log_lambda_over_s"] + I28["V_log_s"], I28["logdet_W"], 1e-12)
    assert near(I28["log_s_over_lambda_min"], math.log(27), 1e-12)   # 3.30


def test_2028_register_19_and_35():
    # app12:119: '18: 8 site + 4 column index + 1 block-encoding flag + 1 QET signal + 3 multi-control
    # workspace + 1 Hadamard-test ancilla'; app12:120: QME upgrade path 34; app12:92: overhead 6, '18 LQ'
    parts = [I28[k] for k in ("site_qubits", "column_qubits", "be_flag_qubits", "qet_signal_qubits",
                              "mcx_workspace_qubits", "hadamard_qubits", "rus_qubits")]
    assert parts == [8, 4, 1, 1, 3, 1, 1]     # CIRC1118-3: + 1 repeat-until-success ancilla (rotations one at a time)
    assert sum(parts) == 19 == I28["lq_hadamard_route"]
    assert R28.lq == (19, 19)
    assert I28["overhead_V_independent"] == 7
    # QME (the paper's trace step, Sec. III): a copy of the site register, m = 8 QPE, one sign qubit a,
    # in place of the Hadamard-test ancilla
    assert I28["qme_purification_qubits"] == 8 and I28["n_qpe"] == 8 and I28["qme_sign_qubits"] == 1
    assert I28["lq_qme_route"] == 19 - 1 + 8 + 8 + 1 == 35
    # the workspace is what the 5-control projector ladder needs
    assert I28["projector_controls"] == 5
    assert I28["projector_workspace_needed"] == 3 == I28["mcx_workspace_qubits"]
    assert R28.lq[0] < 150                                           # 'below the 150-LQ 2028 floor'


# R-TOL (H. Lamm, 2026-09-29): each end of the band is its own circuit and takes eps_rot = sqrt(1e-2/N_rot)
# and O_A holds 2 synthesized rotations at both ends: R_y(theta_0 = 0) is the identity (see test below)
N_LO, N_HI = 84 * 2 + 84 * 2, 84 * 2 + 84 * 2                          # 336, 336 (CIRC1118-5: d phases)
TOL28 = 0.01 * 150.5528171451149 / (256 * math.log(27))                  # 1.784e-3, polynomial tolerance
EPS_SYN28 = 0.1 * TOL28                                                  # 1.784e-4 (SYN-BUDGET)
E_LO, E_HI = c.eps_rot_for(N_LO, EPS_SYN28), c.eps_rot_for(N_HI, EPS_SYN28)   # 7.287e-4 both
T_LO, T_HI = c.t_per_rotation(E_LO), c.t_per_rotation(E_HI)             # 21.186 both (full RUS fit)


def test_2028_oa_theta0_is_identity():
    # arXiv:2407.13080 Eqs. 25-26 at the chapter's s = 2(m0^2+2K^2) = 4.32 (app12:111):
    # cos(theta_0/2) = 2(m0^2 + D K^2/2)/s = 1 -> theta_0 = 0; cos(theta_1/2) = -2^4 (K^2/4)/s = -4/4.32
    s_ = 2 * (0.4 ** 2 + 2 * 1.0 ** 2)
    assert near(s_, 4.32, 1e-12) and near(I28["be_subnormalization_s"], s_, 1e-12)
    th0 = 2 * math.acos(min(1.0, 2 * (0.16 + 2.0) / s_))
    th1 = 2 * math.acos(-16 * 0.25 / s_)
    assert th0 == 0.0 and I28["oa_theta0"] == 0.0
    assert near(I28["oa_theta1"], th1, 1e-12) and near(th1, 5.5086, 1e-4)
    # theta_1/2 and +-theta_1/2 are not multiples of pi/4: synthesized
    assert abs(th1 / 2 / (math.pi / 4) - round(th1 / 2 / (math.pi / 4))) > 0.1
    assert I28["oa_rotations_generic_angles"] == (2, 4)
    assert I28["oa_rotations_per_query"] == (2, 2)
    assert m.oa_synthesized_rotations(0.0, th1) == (2, 2)
    assert m.oa_synthesized_rotations(1.0, th1) == (2, 4)                # generic angles recover (2, 4)
    assert m.oa_synthesized_rotations(0.0, 0.0) == (0, 0)


def test_2028_rtol_tolerance_per_circuit():
    # app12:125,136 (SYN-BUDGET): 'total synthesis error 1.8e-4 per shot, set below the polynomial tolerance';
    # 'eps_rot = 7.3e-4 and 21.2 T per rotation'. The report-wide default is unchanged.
    assert c.EPS_SYN == 1e-2 and I28["eps_syn_report_default"] == 1e-2
    assert A.synth_to_poly_2028.lo == 0.1 and A.synth_to_poly_2028.prov is c.Provenance.STATED
    assert not hasattr(A, "eps_syn_2028")
    assert near(I28["eps_syn"], EPS_SYN28, 1e-12) and near(I28["eps_syn"], 0.1 * I28["poly_tolerance"], 1e-12)
    assert near(I28["eps_syn"], 1.784e-4, 3e-4) and near(I28["eps_syn"], 1.8e-4, 0.01)
    assert I28["rotations_per_shot"] == (N_LO, N_HI) == (336, 336)
    assert all(near(x, y, 1e-12) for x, y in zip(I28["eps_rot"], (E_LO, E_HI)))
    assert near(E_LO, 7.287e-4, 1e-3) and E_HI == E_LO
    assert near(E_LO, 7.3e-4, 0.005)
    assert all(near(x, y, 1e-12) for x, y in zip(I28["t_per_rotation"], (T_LO, T_HI)))
    assert near(T_LO, 21.186, 1e-4) and T_HI == T_LO
    assert round(T_LO, 1) == 21.2
    assert near(T_LO, 1.15 * math.log2(1 / E_LO) + 9.2, 1e-12)          # the chapter keeps the full RUS fit
    # no fixed tolerance is left in the 2028 model
    assert not hasattr(A, "rot_eps_2028")


def test_2028_per_query_t():
    # app12:124-126: '84 BE queries at 126--322 T: shifts O_c in 12--40 Toffolis, entries O_A in 2
    # synthesized rotations'; '7 T per Toffoli; 21.2 T per rotation'
    assert I28["oc_toffolis_per_query"] == (4 * c.mcx_toffoli_count(3), 8 * c.mcx_toffoli_count(4)) == (12, 40)
    # ruling R1 (2026-12-20): a C^nX ladder is n - 1 ANDs at 4 T (the last into a spare), all erased by measurement
    assert I28["oc_ands_per_query"] == (4 * 2, 8 * 3) == (8, 24)
    assert I28["oc_t_per_query"] == (32, 96)
    assert I28["oa_rotations_per_query"] == (2, 2)
    assert I28["t_per_toffoli"] == 4
    lo, hi = I28["t_per_query"]
    assert near(lo, 32 + 2 * T_LO, 1e-12) and round(lo) == 74
    assert near(hi, 96 + 2 * T_HI, 1e-12) and round(hi) == 138
    # CIRC1118-5: a degree-84 QSVT applies 84 controlled projector phases (was 85), 4 ANDs (measured uncompute,
    # R1) + 2 rotations each
    assert I28["projector_phases"] == 84 and I28["projector_ands_each"] == 4
    plo, phi = I28["t_per_projector_phase"]
    assert near(plo, 16 + 2 * T_LO, 1e-12) and near(phi, 16 + 2 * T_HI, 1e-12)
    assert round(plo) == round(phi) == 58


def test_2028_per_shot_range():
    # app12 box: '1.1--1.7e4 T', '6.1--9.0x margin' against the 1e5 cap (R1 2026-12-20; was 1.9--3.5e4, 2.8--5.3x)
    lo = 84 * (32 + 2 * T_LO) + 84 * (16 + 2 * T_LO)                 # 11150.4
    hi = 84 * (96 + 2 * T_HI) + 84 * (16 + 2 * T_HI)                 # 16526.4
    assert I28["be_queries"] == 84 == I28["d"]
    assert near(R28.hard_ops[0], lo, 1e-12) and near(R28.hard_ops[1], hi, 1e-12)
    assert near(R28.hard_ops[0], 11150.4, 1e-5) and near(R28.hard_ops[1], 16526.4, 1e-5)
    assert round(R28.hard_ops[0], -3) == 1.1e4 and round(R28.hard_ops[1], -3) == 1.7e4
    assert I28["t_per_shot"] == R28.hard_ops
    assert round(I28["margin_vs_cap"][0], 1) == 6.1 and round(I28["margin_vs_cap"][1], 1) == 9.0
    assert R28.hard_ops[1] < A.t_cap_2028.lo
    # the breakdown is the literal end (the circuit as the paper draws it) and sums to it
    assert near(R28.breakdown_total(), R28.hard_ops[1], 1e-12)
    assert [p.name for p in R28.breakdown] == ["O_c_controlled_shift_toffolis", "O_A_entry_rotations",
                                               "projector_phase_toffolis", "projector_phase_rotations"]
    assert [p.count for p in R28.breakdown] == [84 * 24, 84 * 2, 84 * 4, 84 * 2]   # ANDs (R1 2026-12-20)
    assert [p.status for p in R28.breakdown] == [c.CircuitStatus.COMPILED, c.CircuitStatus.COMPILED,
                                                 c.CircuitStatus.SCALING, c.CircuitStatus.SCALING]
    assert all("ASSUMED" in p.note or "does not draw" in p.note or "Not drawn" in p.note for p in R28.breakdown)


def test_2028_rotations_and_synthesis_error():
    # app12:137 (SYN-BUDGET): 'the total synthesis error is 0.1x the tolerance, 1.8e-4 per shot ... On
    # log det W this is 0.15 against the polynomial bound of 1.5, or 0.1%, and the combined worst case stays
    # at ~2%.' app12:118-119: 'synthesis error: <= 1.8e-4 on the normalized trace, 0.1x the polynomial
    # tolerance (0.15 absolute, 0.1% of log det W)'; 'combined worst case ~2% (1%+1%+0.1%)'.
    # Report convention (T4; common.eps_per_rotation, "incoherent"): N eps^2.
    assert I28["rotations_per_shot"] == (84 * 2 + 84 * 2,) * 2 == (336, 336)
    lo, hi = I28["synthesis_error_randomized"]
    assert near(lo, EPS_SYN28, 1e-12) and near(hi, EPS_SYN28, 1e-12)
    assert near(c.eps_per_rotation(hi, 336, "incoherent"), E_HI, 1e-12)
    assert near(I28["synthesis_error_over_poly_tolerance"], 0.1, 1e-12)
    assert lo < I28["poly_tolerance"]                                # set below the polynomial tolerance
    # same units as the polynomial bound: x V log(s/lambda_min) on log det W
    assert near(I28["synthesis_abs_error"], 256 * math.log(27) * EPS_SYN28, 1e-12)
    assert near(I28["synthesis_abs_error"], 0.1 * I28["poly_abs_error_bound"], 1e-12)
    assert round(I28["synthesis_abs_error"], 2) == 0.15 and round(I28["poly_abs_error_bound"], 1) == 1.5
    assert near(I28["synthesis_rel_error"], 1e-3, 1e-12)             # 0.1% of log det W
    assert near(I28["combined_worst_case_with_synthesis_rel_error"], 0.021, 1e-12)
    assert round(100 * I28["combined_worst_case_with_synthesis_rel_error"]) == 2      # printed '~2%'
    # coherent errors would add to N eps = 0.25: randomized synthesis is still the model
    assert near(I28["synthesis_error_if_coherent"][1], 336 * E_HI, 1e-12)
    assert I28["synthesis_error_if_coherent"][0] > I28["poly_tolerance"]
    assert "synthesis_error_quadrature" not in I28                   # one convention only


def test_2028_shifted_target_and_add_backs():
    # arXiv:2407.13080 Sec. IV (txt:697-703): 'A shift of 1/2 works well. This known shift can always be
    # subtracted at the end'. app12:113: QET of log|x|/log(s/lambda_min) + 1/2; app12:115: 'classically,
    # the 1/2 shift is subtracted and the V log s term is added back'.
    assert A.poly_shift_2028.lo == 0.5 and A.poly_shift_2028.prov is c.Provenance.CITED
    assert I28["poly_shift"] == 0.5
    # the shifted target stays inside [-1/2, 1/2] on [lambda_min/s, 1], so |p| <= 1 has room on both sides
    lam, ln = I28["lambda_min_over_s"], I28["log_s_over_lambda_min"]
    assert near(math.log(lam) / ln + 0.5, -0.5, 1e-12) and math.log(1.0) / ln + 0.5 == 0.5
    # what the device estimates is the mean of the shifted target over the spectrum, 0.2345
    mean = sum(n * (math.log(k / 4.32) / ln + 0.5) for k, n in I28["W_spectrum"].items()) / 256
    assert near(I28["normalized_trace_shifted"], mean, 1e-9) and abs(mean) <= 0.5
    # and log det W is recovered with BOTH classical terms
    assert near(I28["shift_term_subtracted"], 256 * ln * 0.5, 1e-12)             # 421.87
    rebuilt = 256 * ln * mean - I28["shift_term_subtracted"] + I28["V_log_s"]
    assert near(rebuilt, 150.5528, 1e-6) and near(rebuilt, I28["logdet_W"], 1e-9)


def test_2028_accuracy_statement():
    # app12:116-118, two kinds of claim. Polynomial: 'guaranteed <= 1% of log det W by the uniform
    # tolerance 1.78e-3 ... (V log(s/lambda_min) x 1.78e-3 = 1.5 absolute)'. Sampling (R16): '1% rms
    # (eps = 1.78e-3 on the normalized trace)'. 'combined ~2%'.
    assert I28["target_rel_error"] == 0.01
    assert near(I28["poly_tolerance"], 0.01 * 150.5528 / (256 * math.log(27)), 1e-6)
    assert near(I28["poly_tolerance"], 1.784e-3, 3e-4) and near(I28["poly_tolerance"], 1.78e-3, 0.003)
    assert near(I28["poly_abs_error_bound"], 256 * math.log(27) * I28["poly_tolerance"], 1e-12)
    assert near(I28["poly_abs_error_bound"], 1.5055, 1e-4) and near(I28["poly_abs_error_bound"], 1.5, 0.004)
    assert near(I28["poly_rel_error_bound"], 0.01, 1e-12)
    assert near(I28["sampling_eps"], I28["poly_tolerance"], 1e-12)
    assert near(I28["sampling_rel_error"], 0.01, 1e-12) and I28["sampling_is_rms"] and I28["shot_variance"] == 1.0
    assert near(I28["combined_worst_case_rel_error"], 0.02, 1e-12)
    # d = 84 is minimal for that tolerance: the LP optimum at 84 is inside it, at 82 outside
    assert I28["d"] == 84
    assert I28["lp_error_at_d"] <= I28["poly_tolerance"] < I28["lp_error_at_d_minus_2"]
    assert I28["d_is_for_this_instance"]
    # app12:100,136: what the shift saves. 'Without the shift the same tolerance needs d=314' and
    # '0.72--1.3e5 T per shot' (SYN-BUDGET: its own circuit, 1256 rotations at both ends (84 phases rule, CIRC1118-5), same eps_syn);
    # 'at a tolerance of 1e-2 the degrees are 48 with the shift and 112 without'
    assert I28["d_unshifted"] == 314
    assert I28["rotations_per_shot_unshifted"] == (314 * 2 + 314 * 2,) * 2 == (1256, 1256)
    assert all(near(x, c.eps_rot_for(1256, EPS_SYN28), 1e-12) for x in I28["eps_rot_unshifted"])
    lo, hi = I28["t_per_shot_unshifted"]
    tl = th = c.t_per_rotation(c.eps_rot_for(1256, EPS_SYN28))
    assert near(lo, 314 * (32 + 2 * tl) + 314 * (16 + 2 * tl), 1e-12)
    assert near(hi, 314 * (96 + 2 * th) + 314 * (16 + 2 * th), 1e-12)
    assert near(lo, 4.31e4, 0.002) and near(hi, 6.32e4, 0.002)          # 4.306e4, 6.315e4
    # since R1 (2026-12-20) the unshifted circuit fits as well; the shift saves 3.8x
    assert A.t_cap_2028.lo > hi > R28.hard_ops[1]
    assert round(hi / R28.hard_ops[1], 1) == 3.8
    assert I28["d_shifted_at_tolerance_1e-2"] == 48 and I28["d_unshifted_at_tolerance_1e-2"] == 112
    # LP degrees carried for the record
    assert I28["d_lp_at_lambda_min_0.16"] == 36 and I28["d_lp_at_tolerance_1e-3"] == 510
    assert I28["d_paper_fig12"] == (64, 70)


def test_2028_lp_degree_is_minimal():
    # d = 84 is 'LP-minimal degree, this work'. The LP needs numpy and scipy, which the package may
    # not import, so it lives in apply_log/ and is loaded by path; skipped where scipy is absent.
    pytest.importorskip("numpy")
    pytest.importorskip("scipy")
    path = Path(m.__file__).resolve().parent / "apply_log" / "ch04_roundB_lp_degree.py"
    spec = importlib.util.spec_from_file_location("ch04_roundB_lp_degree", path)
    lp = importlib.util.module_from_spec(spec)
    keep, sys.dont_write_bytecode = sys.dont_write_bytecode, True     # no __pycache__ in apply_log/
    try:
        spec.loader.exec_module(lp)
    finally:
        sys.dont_write_bytecode = keep
    lam, tol, shift = I28["lambda_min_over_s"], I28["poly_tolerance"], I28["poly_shift"]
    e84, e82 = lp.min_err(lam, 84, shift=shift)[0], lp.min_err(lam, 82, shift=shift)[0]
    assert e84 <= tol < e82
    assert near(e84, A.d_log_err.lo, 1e-3) and near(e82, A.d_log_err_below.lo, 1e-3)    # 1.6993e-3, 1.8660e-3
    # without the shift the round-B degree: err(112) <= 1e-2 < err(110)
    assert lp.min_err(lam, 112)[0] <= 1e-2 < lp.min_err(lam, 110)[0]
    assert lp.min_err(lam, 112)[0] > tol                             # and 112 unshifted is far from the 1%


def test_d_inv_lp_law_odd():
    # R11: d_inv = kappa ln(1/eps_rel) is the LP-minimal odd degree for 1/x on [1/kappa, 1] with |p| <= 1
    # on [-1, 1]; apply_log/ch04_r11_lp_odd.py. Pinned at kappa = 30, where the LP is fast: the degree
    # that reaches eps_rel = e^-5 is 151 (= 30 x 5, odd), and 149 does not. The same law gives 500 (501
    # odd) at kappa = 1e2, reproduced in apply_log/r11_ch04.md.
    pytest.importorskip("numpy")
    pytest.importorskip("scipy")
    path = Path(m.__file__).resolve().parent / "apply_log" / "ch04_r11_lp_odd.py"
    spec = importlib.util.spec_from_file_location("ch04_r11_lp_odd", path)
    lp = importlib.util.module_from_spec(spec)
    keep, sys.dont_write_bytecode = sys.dont_write_bytecode, True     # no __pycache__ in apply_log/
    try:
        spec.loader.exec_module(lp)
    finally:
        sys.dont_write_bytecode = keep
    tol = 0.5 * A.d_inv_eps_rel.lo                                   # peak of f = 1/(2 kappa x) is 1/2
    e151, e149, e121 = lp.min_err(30, 151), lp.min_err(30, 149), lp.min_err(30, 121)
    assert e151 <= tol < e149
    for d, e in ((151, e151), (149, e149), (121, e121)):
        assert near(e, 0.5 * math.exp(-d / 30), 0.01)                # err(d) = 0.5 e^(-d/kappa)


def test_2028_shots_wall_time_and_eps_l():
    # app12:128-131: 'eps_l <~ 2.8e-6 ... set by the 3.5e4-T end', '19--36 ms (1 us/T-gate plus 0.1 ms per
    # shot)' (E27; was '19--35 ms' at 1 us/T alone), '~3.1e5' shots
    # (R16 rms: Var/eps^2, Var = 1, eps = 1.78e-3; was ln(1/delta)/eps^2 = 1.4e6), '6.0e9--1.1e10 T-gates;
    # 1.7--3.1 h on one machine' (was 2.7--5.1e10, 8--14 h)
    eps = 0.01 * 150.5528171451149 / (256 * math.log(27))
    assert near(I28["shots"], 1.0 / eps ** 2, 1e-9)                  # 3.1408e5
    assert near(I28["shots"], 3.1e5, 0.014)
    assert R28.shots == (I28["shots"],) * 2
    assert near(I28["shots_qme_alternative"], 1.0 / eps, 1e-9)       # 560 on the QME route
    assert near(I28["shots_99pct_interval_factor"], 6.635, 1e-3)     # prose '6.6x more shots'
    assert I28["shot_overhead_s"] == 1e-4                            # report rule: ~0.1 ms per shot
    for w, t in zip(I28["wall_per_shot_s"], R28.hard_ops):
        assert near(w, t * 1e-6 + 1e-4, 1e-12)                       # T x 1 us + t0, one machine
    assert round(1e3 * I28["wall_per_shot_s"][0]) == 11 and round(1e3 * I28["wall_per_shot_s"][1]) == 17   # R1
    lo, hi = I28["wall_total_h"]
    assert near(lo, 0.98152, 1e-3) and near(hi, 1.45054, 1e-3)       # R1 2026-12-20; was 1.6557, 3.0921
    for w, ws in zip(I28["wall_total_s"], I28["wall_per_shot_s"]):
        assert near(w, I28["shots"] * ws, 1e-12)                     # serial: shots x per-shot time
    assert R28.wall_time_s == I28["wall_total_corrected_s"]          # R10: the box quotes the depth-bound wall
    assert round(I28["t_total"][0], -8) == 3.5e9 and round(I28["t_total"][1], -8) == 5.2e9   # R1 2026-12-20
    assert near(R28.epsilon_l[0], 0.1 / R28.hard_ops[1], 1e-12)      # the literal, 1.7e4-T end binds
    assert round(R28.epsilon_l[0], 7) == 6.1e-6                      # 6.05e-6 printed '<~ 6.1e-6' (R1)
    assert R28.epsilon_l[0] > A.eps_l_2028.lo                        # looser than the RFI's 1e-8


def test_2028_gauged_instance_does_not_fit():
    # app12:28,94,136: gauged V=4^4 at D^2 V log2 V = 3.3e4 units per query, d = 84, one T per unit:
    # '~2.8e6 T per shot, a factor ~28x over the cap'; the 1e7 fault budget alone would admit it
    assert I28["gauged_units_D2Vlog2V"] == 16 * 256 * 8 == 32768
    assert near(I28["gauged_units_D2Vlog2V"], 3.3e4, 0.01)
    assert I28["gauged_t_per_shot"] == 84 * 32768 == 2752512
    assert near(I28["gauged_t_per_shot"], 2.8e6, 0.02)               # 2.75e6 printed '~2.8e6'
    assert near(I28["gauged_factor_over_cap"], 27.5, 0.001) and round(I28["gauged_factor_over_cap"]) == 28
    assert I28["gauged_saving_needed"] == I28["gauged_factor_over_cap"]
    assert I28["gauged_fits_fault_budget"]
    # R11b (ch04-lever-ii dropped): 'No single lever closes the gap. (i) and (iii) together give 6--20x,
    # short of the ~28x gap ... 1.4e5 T per shot, 1.4x over the cap ... at any setting of the levers.'
    assert not hasattr(A, "qsp_degree_saving")
    assert I28["saving_levers"] == (6, 20)
    assert not I28["lcu_alone_closes_gap"]
    assert not I28["levers_close_gap_at_upper_end"] and not I28["levers_close_gap_at_lower_end"]
    assert I28["saving_levers"][1] < I28["gauged_saving_needed"]      # 20 < 27.5
    assert near(I28["gauged_after_levers"][0], 84 * 32768 / 20, 1e-12)            # 137625.6
    assert near(I28["gauged_after_levers"][0], 1.4e5, 0.02)          # printed '1.4e5'
    assert near(I28["gauged_after_levers"][1], 84 * 32768 / 6, 1e-12)             # 4.59e5
    assert near(I28["gauged_over_cap_at_lever_top"], 1.376, 0.001)
    assert round(I28["gauged_over_cap_at_lever_top"], 1) == 1.4      # printed '1.4x over'
    # the free circuit is two orders cheaper per query than the gauged one
    assert I28["gauged_units_D2Vlog2V"] / I28["t_per_query"][1] > 80


def test_2028_model_moves_under_perturbation():
    # Verifier trap: nothing is pinned. L = 8 adds 4 site qubits and turns each controlled shift into a
    # controlled incrementer; the merge of +2mu with -2mu is no longer available, so lo = hi for O_c.
    r = m.model(replace(A, L_2028=c.Assumed(8, "x")), "2028")
    assert r.lq == (23, 23) and r.intermediates["lq_qme_route"] == 43   # + 1 RUS ancilla (CIRC1118-3)
    per_shift = c.mcx_toffoli_count(4) + c.mcx_toffoli_count(5)
    assert r.intermediates["oc_toffolis_per_query"] == (8 * per_shift, 8 * per_shift)
    assert r.hard_ops[1] > R28.hard_ops[1]
    assert r.intermediates["nnz_distinct_sites_this_L"] == 9
    # lambda_min/s does not depend on L, but the tolerance that guarantees 1% follows log det W / V,
    # which does (0.588 at L = 4): the carried LP degree is flagged as not sized for this instance
    assert near(r.intermediates["lambda_min_over_s"], I28["lambda_min_over_s"], 1e-12)
    assert not near(r.intermediates["poly_tolerance"], I28["poly_tolerance"], 1e-3)
    assert not r.intermediates["d_is_for_this_instance"]
    # moving the mass moves lambda_min/s, and the carried LP degree is flagged as stale
    r = m.model(replace(A, m0_2028=c.Stated(0.2, "x")), "2028")
    assert not r.intermediates["d_is_for_this_instance"]
    # R-TOL: a lower degree is a smaller circuit, so its own tolerance loosens (N_rot = 36 x 2 + 36 x 2 = 144)
    r = m.model(replace(A, d_log_2028=c.Assumed(36, "x")), "2028")
    t = c.t_per_rotation(c.eps_rot_for(36 * 2 + 36 * 2, EPS_SYN28))
    assert r.intermediates["rotations_per_shot"][1] == 144
    assert near(r.hard_ops[1], 36 * (96 + 2 * t) + 36 * (16 + 2 * t), 1e-12)
    assert t < T_HI
    # and a looser budget fraction loosens every tolerance (4x the budget doubles eps_rot)
    r = m.model(replace(A, synth_to_poly_2028=c.Stated(0.4, "x")), "2028")
    assert near(r.intermediates["eps_rot"][1], 2 * E_HI, 1e-12) and r.hard_ops[1] < R28.hard_ops[1]
    # the budget follows the polynomial tolerance: L = 8 moves tol, so eps_syn moves with it
    r = m.model(replace(A, L_2028=c.Assumed(8, "x")), "2028")
    assert near(r.intermediates["eps_syn"], 0.1 * r.intermediates["poly_tolerance"], 1e-12)


def test_2028_depth_and_factories():
    # R9, R10 (factory.json, scheduled): 'the T-depth is 84 x 42.4 + 85 x 45.4 = 7.4e3 ... at most 2.6--4.8
    # factories ... 74 ms rather than 19--36 ms, and the demo takes 6.5 h'
    tr = I28["t_per_rotation"][0]
    assert near(I28["t_depth_per_query"], 2 * tr, 1e-12) and round(I28["t_depth_per_query"], 1) == 42.4
    assert near(I28["t_depth_per_phase"], 3 + 2 * tr, 1e-12) and round(I28["t_depth_per_phase"], 1) == 45.4
    d = 84 * 2 * tr + 84 * (3 + 2 * tr)
    assert I28["t_depth_per_shot"] == (d, d) and near(d, 7.37e3, 0.001)
    f = I28["f_star"]
    assert round(f[0], 1) == 1.5 and round(f[1], 1) == 2.2 and I28["baseline_ok"] == (False, False)
    # ruling 2026-12-20 (R4): the wall takes the circuit's reaction depth, one layer per measured AND erasure
    dr = I28["reaction_depth_per_shot"]
    assert dr == A.circuit_reaction_depth_2028.value and round(dr[0]) == 7455 and round(dr[1]) == 8095
    assert dr[0] > A.circuit_t_depth_2028.lo and I28["meas_layers_projector_model"] == 84 * 3
    w = I28["wall_per_shot_corrected_s"]
    assert all(near(x, y * 1e-5 + 1e-4, 1e-12) for x, y in zip(w, dr))
    assert round(1e3 * w[0]) == 75 and round(1e3 * w[1]) == 81
    h = I28["wall_total_corrected_h"]
    assert round(h[0], 1) == 6.5 and round(h[1], 1) == 7.1
    assert I28["wall_campaign_s"] == I28["wall_total_corrected_s"] == R28.wall_time_s
    assert I28["wall_first_result_s"] is None
    assert max(I28["factories_for_1yr"]) < 1                        # one factory suffices for a year
    # E29 verifier: on one factory a shot is N_T x 10 us, 0.11-0.17 s, and the demo 9.7-14 h (R1, 2026-12-20)
    one = [t * 1e-5 * I28["shots"] / 3600 for t in R28.hard_ops]
    assert round(one[0], 1) == 9.7 and round(one[1]) == 14
    # two to three factories reach the depth-bound wall: N_T / D_R = 1.5-2.0
    assert [math.ceil(t / y) for t, y in zip(R28.hard_ops, dr)] == [2, 3]
    tex = (Path(__file__).resolve().parents[3] / "applications" / "app12_hybrid_lqcd.tex").read_text()
    # style pass 2026-10-08: the T-depth arithmetic and the box's 'single-config demo' wording went (prose anchors retired)
    # retired 2026-11-13: sentence cut in the accepted cut pass (CUT3) -- "A shot can thus feed at most $2.6$--$4.8$ factories"
    # retired 2026-11-18: 'A shot thus cannot feed the ten factories ...' cut by RV1118-4c (depth-bound pointer instead)
    for s_ in ("a shot is depth-limited at $75$--$81\\,$ms",
               "$6.5$--$7.1$ h with two to three factories and $9.7$--$14$ h with one"):   # re-pinned 2026-11-12 (batch 6): sentence reworded, numbers unchanged
        assert s_ in tex, s_


# --- Eq. Nq_hybrid (app12:88) and the gauged register boxes -----------------------------

class _NoPaper(str):
    """Stand-in for the chapter text when the paper tree is absent: any use skips the test."""

    def _skip(self, *a, **k):
        pytest.skip("paper source not present; chapter-text check skipped")

    __contains__ = lower = split = count = find = index = _skip


_TEX_PATH = Path(__file__).resolve().parents[3] / "applications" / "app12_hybrid_lqcd.tex"
TEX = _TEX_PATH.read_text() if _TEX_PATH.is_file() else _NoPaper()
YR = 365.25 * 86400


def test_2033_register_addends():
    # R3 (2026-10-02): the box block-encodes M, 2D+1 = 9 entries, a 4-qubit column index:
    # '83 (13 site + 4 column index + 4 color + 12 QPE + 50 ancilla)'; incoherent route ~71
    assert I33["site_qubits"] == 13
    assert I33["neighbor_qubits"] == 4 == math.ceil(math.log2(2 * D + 1))
    assert I33["neighbor_qubits_box"] == 4
    assert I33["neighbor_qubits_M_dag_M"] == 6                     # the M^dag M index the box printed before R3
    assert I33["color_qubits"] == 4                                # ceil(log2 9)
    assert I33["overhead_V_independent"] == 63                     # 12 QPE + 50 ancilla + 1 RUS (CIRC1118-3; was 62)
    assert I33["lq_eq"] == 84                                      # Eq. Nq: 13 + 4 + 4 + 12 + 50 + 1
    # Card R9-ch04-07 (2026-12-28): the three parallel subtrees of the link load are in the register, 3 x 34 = 102
    assert I33["link_subtrees"] == A.link_subtrees_2033.lo == 3 and A.subtree_lq.lo == 34
    assert I33["lq_link_subtrees"] == 3 * 34 == 102 == I33["extra_lq_for_baseline"]
    assert I33["lq_box_sum"] == I33["lq_total"] == I33["lq_eq"] + I33["lq_link_subtrees"] == 186
    assert R33.lq == (186, 186)                                    # was (84, 84)
    assert I33["lq_incoherent_route"] == 186 - 12 == 174           # was 72, kept as lq_incoherent_route_eq
    assert I33["lq_incoherent_route_eq"] == 72
    assert I33["lq_with_W_column_index"] == 86
    # style pass 2026-10-08: the 83-LQ breakdown sentence went (prose anchor retired; the addends are pinned above)
    assert "Without QME the 2033 algorithm needs $\\sim 174$ LQ instead of 186." in TEX   # R9-ch04-07: was 'needs $\sim 72$ LQ instead of 84'
    assert "Logical qubits & 186 \\\\" in TEX and "this chapter's register is 186 LQ where" in TEX
    assert "which add 102 LQ" in TEX


def test_register_scales_as_log_V():
    # app12 overview: '83 LQ at 8^3x16 ... 86 LQ at 16^4 and 98 LQ at 128^4: 12 qubits per 4096x'
    # app12:92: 'at V=4^4 the site index needs 8 qubits, and at V=128^4 it needs 28'
    assert I33["lq_16x4"] == 87
    assert I33["lq_128x4"] == 99
    assert I33["qubits_per_4096x_volume"] == 12
    assert I28["site_qubits"] == 8
    assert I33["site_qubits_128x4"] == 28
    # R9-ch04-07 (2026-12-28): the three are Eq. Nq registers (register_M), without the subtrees of the link load,
    # and the sentence says so (was 'costs 84 LQ on the coarse')
    assert I33["lq_eq"] == 84 == m.register_M(8 ** 3 * 16, 4, 3, 12, 50)
    assert I33["lq_16x4"] == m.register_M(16 ** 4, 4, 3, 12, 50) and I33["lq_128x4"] == m.register_M(128 ** 4, 4, 3, 12, 50)
    # R11-ch04-01 (2026-12-29): the sentence moved to the register paragraph, was 'costs 84 LQ before the link-load workspace on the coarse'
    assert ("costs 84 LQ on the coarse $V{=}8^3{\\times}16$ ensemble, before the workspace that loads the link variables," in TEX
            and "costs 87 LQ at $V{=}16^4$ and 99 LQ" in TEX)


# --- 1000-LQ box (rulings R1, R3, R7, R10; H. Lamm 2026-10-02) ------------------------------

def test_2033_per_shot_t():
    # R3: M at D V log2 V per query: 500 x 4 x 8192 x 13 = 2.13e8, printed '2.1e8' (1.4%); the M^dag M price
    # 500 x 16 x 8192 x 13 = 8.52e8 is 4x (= D) above it
    assert near(I33["scaling_units_DVlogV"], 4 * 8192 * 13, 1e-12)
    assert near(I33["scaling_units_D2VlogV"], 16 * 8192 * 13, 1e-12)
    assert near(R33.hard_ops[0], 501 * 4 * 8192 * 13, 1e-12)              # 2.13418e8   # R13-ch04-02 (2026-12-29): degree 501, was 2.12992e8
    assert near(R33.hard_ops[0], 2.1e8, 0.017)                             # printed '2.1e8'
    assert near(I33["t_per_shot_before_R3"], 8.537e8, 1e-3)
    assert I33["reprice_factor"] == 4
    assert R33.breakdown_total() == R33.hard_ops[0]
    assert I33["fits_budget"] and R33.hard_ops[0] <= A.t_cap_2033.lo
    assert near(R33.epsilon_l[0], 0.1 / R33.hard_ops[0], 1e-12)           # 4.695e-10, printed '<~ 4.7e-10'
    assert near(R33.epsilon_l[0], 4.7e-10, 0.004)
    # Repository check 2026-12-28: the second rate of the row, 'else 3e-13', had a text pin and no computed record.
    # If a shot with a fault counts as a success, such shots must be rarer than the campaign tolerance (20%) times
    # the true successes: N_T eps_l <= 0.2 P at the smallest P, so eps_l = 0.2 x 2.749e-4 / 2.13e8 = 2.58e-13
    # (derivation of the referee round of 2026-12-21). It is below the 1e-12 of the post-2033 stage.
    e_f = I33["eps_l_required_if_faults_count"]
    assert near(e_f, 0.2 * I33["P_success"][0] / R33.hard_ops[0], 1e-12) and near(e_f, 2.58e-13, 2e-3)
    assert float(f"{e_f:.0e}") == 3e-13                                    # printed 'else 3e-13'
    assert e_f < A.eps_l_codesign.lo == 1e-12                              # 'beyond the post-2033 stage'
    # 0.1 expected faults per shot against P: shots with a fault are 102-364 times as frequent as true successes
    g_f = I33["faults_over_true_successes"]
    assert near(g_f[0], 0.1 / I33["P_success"][1], 1e-12) and near(g_f[1], 0.1 / I33["P_success"][0], 1e-12)
    assert round(g_f[0]) == 102 and round(g_f[1]) == 364 and min(g_f) > 1e2   # 'more than 10^2 times'
    # style pass 2026-10-08: box row is now the number only; '(derived here)' anchor retired
    assert "$\\lesssim 4.7\\times 10^{-10}$ ($3.7\\times 10^{-10}$ for the Banks--Casher demonstration) if shots with a fault do not count as successes, else $3\\times 10^{-13}$ \\\\" in TEX   # re-pinned 2026-12-24 (markup card): was 'if faulty shots fail'   # re-pinned 2026-12-23 (markup card): was 'the Banks--Casher row'   # MD1117-9 2026-11-17: was '...row; 0.1 expected faults per shot)'
    assert ("At $0.1$ expected faults per shot such shots are more than $10^2$ times as frequent as true successes."
            in TEX and "Otherwise it is beyond the post-2033 stage." in TEX)   # pinned 2026-12-28 (repository check)
    # E29 verifier: the box eps_l covers the Banks-Casher row at d = 640 (INSTANCE_ROWS value)
    assert round(0.1 / I33["bc_t_per_shot"][1], 11) == 3.7e-10
    assert "On a coarser $a\\approx 0.15\\,$fm ensemble of the same $8^3{\\times}16$ size, the continuum" in TEX and "A five-configuration mean to $30\\%$ takes" in TEX   # MD1223-90-ch04-2 (2026-12-24): the demonstration left the result rows for the prose   # R5-ch04-K01 (2026-12-23): was "five configurations at"   # MD1117-13 2026-11-17: was 'at $a\\!\\approx\\!0.15\\,$fm, five ...'
    # E29 item 7: one round of amplitude amplification (k=1) = 3 QET applications per shot
    aa = 3 * R33.hard_ops[0]
    assert aa <= A.t_cap_2033.lo and round(aa, -7) == 6.4e8 and round(0.1 / aa, 11) == 1.6e-10
    assert "triples the shot to $6.4\\times 10^{8}$ T" in TEX and "$\\epsilon_l\\approx 1.6\\times 10^{-10}$" in TEX
    # E29 verifier: am ~ 0.04 is near the strange mass, so m_pi ~ 600 MeV, not 300-400 MeV. Since the cut pass
    # (2026-10-06) the ensemble parameters are stated once, in the 1000-LQ box; objective 2 points at the box.
    assert "300--400" not in TEX and TEX.count("$m_\\pi\\!\\approx\\!600\\,$MeV ($am\\!\\approx\\!0.04$, near the strange mass)") == 1
    # style pass 2026-10-08: the objective-2 arithmetic went (prose anchor retired)
    assert near(I33["scaling_units_DVlogV"], 4.3e5, 0.01)


def test_2033_d_inv_is_the_lp_minimum():
    # app12 (R11): 'd_inv = 500 ... (linear program, this work)'; Eq. Ngate: d_inv ~= kappa ln(1/eps_poly).
    assert I33["d_inv"] == 501   # R13-ch04-02 (2026-12-29): the odd degree, was 500
    assert near(I33["d_inv_eps_rel"], math.exp(-5), 1e-12)
    assert near(I33["d_inv_eps_rel"], 0.0067, 0.01)                        # printed '0.67%'
    assert near(I33["d_inv_lp_law"], 100 * 5, 1e-12)
    assert near(I33["d_inv"], I33["d_inv_lp_law"], 2.1e-3)
    # the CKS-class kappa log(kappa/eps), kept for comparison: 400 (log10) or 921 (ln)
    assert near(I33["d_inv_formula_log10"], 400, 1e-9)
    assert near(I33["d_inv_formula_ln"], 921, 0.01)
    assert I33["d_inv_formula_log10"] < I33["d_inv"] < I33["d_inv_formula_ln"]
    assert near(I33["d_inv_implied_prefactor_ln"], 500 / 921, 0.01)
    assert near(I33["t_per_shot_d_inv_formula_ln"], 921 * 4 * 8192 * 13, 0.01)   # 3.9e8 at D V log2 V


def test_free_condensate_matches_a_direct_solve():
    # c = (1/V_F) Re Tr M^-1 for free staggered fermions, antiperiodic in time. Checked here on 4^3 x 4 by a
    # direct CG solve of M x = e_0 on the matrix built above (the diagonal of M^-1 is the same at every site).
    m0 = 0.04
    sites, rows = staggered_M(4, m0=m0, antiperiodic_t=True)
    n = len(sites)
    mt = [dict() for _ in range(n)]
    for i, r in enumerate(rows):
        for j, v in r.items():
            mt[j][i] = v
    def mv(rs, x):
        return [sum(v * x[j] for j, v in r.items()) for r in rs]
    def wv(x):
        return mv(mt, mv(rows, x))
    b = mv(mt, [1.0] + [0.0] * (n - 1))                  # W y = M^T e_0 -> y = M^-1 e_0
    x, r = [0.0] * n, b[:]
    p, rr = r[:], sum(v * v for v in r)
    for _ in range(400):
        ap = wv(p)
        al = rr / sum(u * v for u, v in zip(p, ap))
        x = [u + al * v for u, v in zip(x, p)]
        r = [u - al * v for u, v in zip(r, ap)]
        rn = sum(v * v for v in r)
        if rn < 1e-26:
            break
        p, rr = [u + rn / rr * v for u, v in zip(r, p)], rn
    assert near(x[0], m.free_condensate(4, 4, m0), 1e-8)
    # the box lattice: 0.0275 at am = 0.04 (shot audit, recomputed)
    assert near(I33["condensate_free"], 0.0275, 0.002)
    assert near(I33["kappa_from_am"], 101, 1e-12)                          # '(4+am)/am ~ 1e2'


def test_2033_p_readout_two_tiers():
    # R1, R3: P = f^2 am c, f = 1/2, am = 0.04, c = 0.0275-0.098 -> P = 2.7-9.8e-4; shots (1-P)/(P r^2)
    # Card R4-ch04-N10-F2 (accepted 2026-12-22, option b): the top of c is the quenched 0.09786 (was 0.08), so
    # every fast end below is repinned: P 8.0e-4 -> 9.8e-4, shots 1.4e4 -> 1.1e4 and 0.94e5 -> 0.77e5,
    # T 3.0e12 -> 2.4e12 and 2.0e13 -> 1.6e13, the Hadamard ratio 310 -> 260. The slow ends stay.
    P = I33["P_success"]
    c_top = _stored(m.REC_COND)["ensembles"][0]["c_mean"]
    assert A.condensate_interacting_2033.lo == c_top and near(c_top, 0.098, 2e-3)
    assert near(P[0], 0.25 * 0.04 * I33["condensate_free"], 1e-12) and near(P[1], 0.25 * 0.04 * c_top, 1e-12)
    assert near(P[0], 2.7e-4, 0.02) and near(P[1], 9.8e-4, 2e-3)
    s1, s2 = I33["shots_first"], I33["shots_campaign"]
    assert near(s1[0], (1 - P[1]) / (P[1] * 0.09), 1e-12) and near(s1[1], (1 - P[0]) / (P[0] * 0.09), 1e-12)
    assert near(s1[0], 1.134e4, 1e-3) and round(s1[0], -3) == 1.1e4 and near(s1[1], 4.0e4, 0.011)   # '1.1--4.0e4 shots'
    assert near(s2[0], 3 * (1 - P[1]) / (P[1] * 0.04), 1e-12)
    assert near(s2[0], 7.657e4, 1e-3) and round(s2[0], -3) == 0.77e5 and near(s2[1], 2.7e5, 0.011)   # '0.77--2.7e5 shots'
    assert R33.shots == s2
    t1, t2 = I33["t_total_first"], I33["t_total_campaign"]
    assert near(t1[0], 2.421e12, 1e-3) and round(t1[0], -11) == 2.4e12 and near(t1[1], 8.63e12, 0.001)
    assert near(t2[0], 1.634e13, 1e-3) and round(t2[0], -12) == 1.6e13 and near(t2[1], 5.82e13, 0.002)
    # the Hadamard test of the same trace: mean am c / 2 = 5.5e-4 - 2.0e-3, 2.9e6 - 3.7e7 shots at 30%, 260-910x
    mu = I33["mu_hadamard"]
    assert near(mu[0], 5.5e-4, 0.001) and near(mu[1], 0.5 * 0.04 * c_top, 1e-12) and near(mu[1], 1.957e-3, 1e-3)
    h = I33["shots_hadamard_first"]
    assert near(h[0], 2.9e6, 0.01) and near(h[1], 3.7e7, 0.01)
    g = I33["p_readout_gain"]
    assert round(g[0], -1) == 260 and round(g[1], -1) == 910
    # the retired plan: eps = 1e-2 was 5-18x the Hadamard mean (6-18x at c = 0.08)
    e = I33["retired_eps_over_mu"]
    assert round(e[0]) == 5 and round(e[1]) == 18
    for s in ("$P=2.7$--$9.8\\times 10^{-4}$", "$1.1$--$4.0\\times 10^{4}$ shots", "$260$--$910\\times$ more",
              "between the free-field $0.0275$ and the $0.098$ we compute on quenched $\\beta=5.85$ links",   # R4-ch04-N10-F2
              # retired 2026-11-13: sentence cut in the accepted cut pass (CUT3) -- "would need $4.3\\times 10^{6}$--$3.7\\times 10^{7}$ shots"
              "A Hadamard test of the same trace would need $260$--$910\\times$ more shots for $30\\%$ on one configuration.",
              "$0.77$--$2.7\\times 10^{5}$ shots, $1.6$--$5.8\\times 10^{13}$ T \\\\",   # MD1223-90-ch04-2 (2026-12-24): the walls moved to the Wall time row, was "... T;" here and in the next pin
                # re-pinned 2026-11-12 (batch 6): 'T-gates' -> 'T gates' here and in the next two pins
              "$2.4$--$8.6\\times 10^{12}$ T \\\\", "$am\\!\\approx\\!0.04$"):   # MD1117-9 2026-11-17: was '... T gates' in both rows
        assert s in TEX, s


def test_2033_depth_factories_and_walls():
    # R9, R10 and the ruling on card R9-ch04-07 (2026-12-28, option a): the counted link load is three parallel
    # unary-iteration subtrees. D_T = N_T / F* with F* = 524408 / 43706 = 11.9985 from the record, D_M = D_T (one
    # layer per measured AND erasure), and a shot is max(N_T x 1 us, (D_T + D_M) x 10 us) + 0.1 ms = 356 s.
    # Until then: a single tree at F* = 4 with no measurement layer, 533 s (RV1118-4d, 2026-11-19).
    t = R33.hard_ops[0]
    f = A.subtree_load_t_2033.lo / A.subtree_load_t_depth_2033.lo
    assert near(f, 11.9985, 1e-5) and round(f) == 12                   # 'at $F^*=12$'
    assert I33["t_depth_per_shot"] == (t / f, t / f)
    assert I33["f_star"] == pytest.approx((f, f), rel=1e-12) and I33["subtree_f_star"] == f
    d_m, d_r = I33["meas_layers_per_shot"], I33["reaction_depth_per_shot"]
    assert d_m == pytest.approx(I33["t_depth_per_shot"], rel=1e-12)    # D_M = D_T: 'double the depth'
    assert d_r == pytest.approx((2 * t / f, 2 * t / f), rel=1e-12) and I33["reaction_over_t_depth"] == 2
    assert near(I33["t_per_reaction_layer"], f / 2, 1e-12) and I33["t_per_reaction_layer"] < c.FACTORY_BASELINE
    # F* = 12 would feed ten factories. With the measurement layers N_T / D_R = 6 does not: still depth-bound.
    assert I33["baseline_ok"] == (False, False)
    w = I33["wall_per_shot_s"]
    assert near(w[0], 2 * t * 1e-5 / f + 1e-4, 1e-12) and w[1] == w[0]
    assert w[0] == m.reaction_shot_s(t, d_r[0] - d_m[0], d_m[0], 1e-6, 1e-4)
    assert round(w[0]) == 356                                          # '355 s per shot' (was 530)
    assert near(I33["wall_per_shot_baseline_s"], 213.4, 0.001)
    assert near(I33["wall_per_shot_without_meas_layers_s"], 213.4, 0.001)   # the same load with D_M left out
    s1, s2 = I33["shots_first"], I33["shots_campaign"]
    assert I33["wall_first_result_s"] == (s1[0] * w[0], s1[1] * w[1])
    assert I33["wall_campaign_s"] == (s2[0] * w[0], s2[1] * w[1]) == R33.wall_time_s
    # R9-ch04-07: 70-249 d -> 47-166 d, 1.3-4.6 yr -> 0.86-3.1 yr, 0.26-0.92 -> 0.17-0.61 of the window
    assert round(I33["wall_first_result_days"][0]) == 47 and round(I33["wall_first_result_days"][1]) == 166
    assert round(I33["wall_campaign_yr"][0], 2) == 0.86 and round(I33["wall_campaign_yr"][1], 1) == 3.1
    assert round(I33["horizon_ratio_campaign"][0], 2) == 0.17 and round(I33["horizon_ratio_campaign"][1], 2) == 0.61
    assert I33["fits_horizon_one_machine"] == (True, True)
    # the two comparison loads of Fig. ch04_load_options, each with its erasures counted
    assert near(I33["wall_per_shot_unary_iteration_s"], 2 * t * 1e-5 / 4 + 1e-4, 1e-12)        # single tree, 1065 s
    assert near(I33["wall_per_shot_multiplexed_rotation_s"], t * 1e-5 + 1e-4, 1e-12)           # 2130 s
    u = I33["wall_campaign_unary_iteration_yr"]
    assert round(u[0], 1) == 2.6 and round(u[1], 1) == 9.2 and u[0] < 5 < u[1]   # was 1.3-4.6 yr without D_M
    r_ = I33["wall_campaign_multiplexed_rotation_yr"]
    assert round(r_[0], 1) == 5.2 and round(r_[1]) == 18 and r_[0] > 5
    assert I33["wall_campaign_yr"][1] < 5                                      # 'only this one stays within'
    b = I33["wall_campaign_baseline_yr"]
    assert round(b[0], 2) == 0.52 and round(b[1], 1) == 1.8                    # the ten-factory baseline, a record
    assert I33["subtrees_for_baseline"] == 3 == I33["link_subtrees"]
    assert 90 <= I33["extra_lq_for_baseline"] <= 110
    # the factory count comes from common.depth_exports, and the floor is shots x D_R x t_r (CONTRACT rule 12)
    dx = c.depth_exports(t, I33["t_depth_per_shot"], s2, 1e-6, 1e-4)
    for k in ("f_star", "factories_for_1yr"):
        assert I33[k] == dx[k]
    assert I33["floor_wall_s"] == c.depth_exports(t, d_r, s2, 1e-6, 1e-4)["floor_wall_s"]
    assert near(I33["floor_wall_s"][1], I33["wall_campaign_s"][1] - s2[1] * 1e-4, 1e-9)
    # the model follows its inputs. Without the measurement layers F* = 12 feeds ten factories: the baseline wall.
    r = m.model(replace(A, subtree_load_reaction_depth_2033=c.Assumed(A.subtree_load_t_depth_2033.lo, "x")), "2033")
    assert near(r.intermediates["wall_campaign_s"][1], r.intermediates["wall_serial_baseline_campaign_s"][1], 1e-12)
    assert r.intermediates["baseline_ok"] == (True, True)
    # a single tree's F* is read only by the comparison load
    r = m.model(replace(A, parallelism_2033=c.Cited((10, 10), "x")), "2033")
    assert r.wall_time_s == R33.wall_time_s and r.intermediates["wall_campaign_unary_iteration_yr"][1] < u[1]
    # the chapter text, last, so that every model check above runs in the layout without the paper
    for s in ("\\textbf{Wall time} & $356\\,$s per shot; first result $47$--$166\\,$d, campaign $0.86$--$3.1$ yr \\\\",   # R9-ch04-07 (2026-12-28): was $530\,$s, $70$--$249\,$d, $1.3$--$4.6$ yr   # MD1223-90-ch04-2 (2026-12-24): one Wall time row, was three pins on three rows
              "We count three parallel unary-iteration subtrees~\\cite{Babbush_PRX_2018,arxiv_1905_09749} at $F^*=12$, which add 102 LQ.",
              "Their measurement layers double the depth, so a shot takes $356\\,$s.",   # R9-ch04-07: was 'at $F^*=4$, for which a shot takes $530\,$s'
              "only this one stays within the five-year window"):
        assert s in TEX, s


def test_2033_banks_casher_demonstration():
    # R7 (simplobs.json C2): nu(Lambda)/V_F at a = 0.15 fm, Lambda = 0.15 (d = 430) and 0.10 (d = 640), 5 cfg, 30%
    bc = I33["bc"]
    assert [b["d"] for b in bc] == [430, 640]
    assert near(bc[0]["nu"], 27, 0.01) and near(bc[1]["nu"], 18, 0.01)       # '18--27 modes'
    assert round(bc[0]["lambda_mev"]) == 197
    t = I33["bc_t_per_shot"]
    assert t == (430 * 4 * 8192 * 13, 640 * 4 * 8192 * 13)
    assert near(t[0], 1.8e8, 0.02) and near(t[1], 2.7e8, 0.01)
    n = I33["bc_shots"]
    assert near(n[0], 1.1e4, 0.002) and near(n[1], 1.7e4, 0.015)              # simplobs: 1.1e4, 1.7e4
    # R9-ch04-07 (2026-12-28): the row runs on the same link load, three subtrees with their erasures: 58-136 d -> 39-91 d
    assert round(I33["bc_wall_days"][0]) == 39 and round(I33["bc_wall_days"][1]) == 91
    for t_, n_, w_ in zip(t, n, I33["bc_wall_s"]):
        assert near(w_, n_ * (t_ * 1e-5 / I33["t_per_reaction_layer"] + 1e-4), 1e-12)
    # 2026-10-09 ('put some bands'): the 2x on P in the 1.2 fm box, printed as a band on shots and walls
    assert I33["bc_p_uncertainty"] == 2.0
    assert near(I33["bc_shots_band"][0], n[0] / 2, 1e-12) and near(I33["bc_shots_band"][1], 2 * n[1], 1e-12)
    assert round(I33["bc_wall_band_days"][0]) == 19 and round(I33["bc_wall_band_days"][1]) == 181   # R9-ch04-07: was 29, 272
    rows = m.INSTANCE_ROWS(A, "2033", R33)
    assert rows[1][2] == t and "Banks-Casher" in rows[1][0]
    assert ("takes $1.1$--$1.7\\times 10^{4}$ shots at $1.8$--$2.7\\times 10^{8}$ T each, or $39$--$91\\,$d "   # MD1223-90-ch04-2 (2026-12-24): prose, was the row '$1.8$--$2.7e8$ T per shot, $1.1$--$1.7e4$ shots; $58$--$136$ d ($29$--$272$ d within the $2x$ on $P$)'
            "($19$--$181\\,$d within that band)") in TEX   # R9-ch04-07 (2026-12-28): was $58$--$136\,$d ($29$--$272\,$d ...)
    assert "four tastes give 18--27 modes below $\\Lambda$" in TEX and "$\\sin(\\pi/16)=0.195$" in TEX
    assert abs(math.sin(math.pi / 16) - 0.195) < 5e-4


def test_e27_no_multiple_machines_in_tex_or_model():
    # Ruling E27 (H. Lamm, 2026-10-02): "we don't want to anywhere assume we have multiple machines."
    import re
    low = TEX.lower()
    for banned in ("device count", "duty cycle", "shot-parallel", "machine-year", "machine-week", "machines needed",
                   "across machines", "fold parallelism", "embarrassingly parallel", "factorizes exactly",
                   "serialized device time", "parallel machines"):
        assert banned not in low, banned
    # 'machines' survives only as the successive hardware generations ('10^3- and 10^4-LQ machines')
    assert all(low[max(0, i.start() - 3):i.start()] == "lq " for i in re.finditer(r"\bmachines\b", low))
    assert low.count("machines") <= 1
    assert "The campaign runs serially on one machine and is depth-limited" in TEX   # re-pinned 2026-11-12 (batch 6): reworded, F* definition appended
    assert "\\textbf{Wall time} & $75$--$81\\,$ms per shot; $6.5$--$7.1$ h for one configuration \\\\" in TEX                  # boxes carry final numbers only (E29)  # MD1117-20 2026-11-17: was '$6.5$ h on one machine for ...'
    # style pass 2026-10-08: 'horizon' sentence went (prose anchor retired)
    s = m.Assumptions()
    for name in ("n_machines", "parallel_machines", "machines_for_horizon", "n_devices"):
        assert not hasattr(s, name)
    for r in (R28, R33, RCD):
        assert not any("machines" in k or ("parallel" in k and "parallelism" not in k) for k in r.intermediates)
    assert s.shot_overhead_s.lo == 1e-4 and s.campaign_horizon_yr.lo == 5
    with pytest.raises(ValueError):
        replace(A, shot_overhead_s=c.Assumed(-1e-4, "x"))
    with pytest.raises(ValueError):
        replace(A, campaign_horizon_yr=c.Stated(0, "x"))


def test_2033_qme_alternative():
    # app12 route (c): one QET (2.1e8 T) is a fifth of the envelope; QME would put ~1e2 in one circuit (~2e10 T)
    assert near(I33["t_per_shot_qme_coherent"], 100 * R33.hard_ops[0], 1e-12)
    assert near(I33["t_per_shot_qme_coherent"], 2e10, 0.07)
    assert I33["t_per_shot_qme_coherent"] > 10 * A.t_cap_2033.lo
    # style pass 2026-10-08: 'envelope' wording went (prose anchor retired)
    assert near(R33.hard_ops[0] / 1e9, 0.2, 0.07)


def test_2033_uncertainty_budget():
    assert "one configuration, $30\\%$ on $P$" in TEX and "three configurations at $20\\%$ each" in TEX
    assert I33["rel_first"] == 0.30 and I33["rel_campaign"] == 0.20
    assert I33["n_cfg_first"] == 1 and I33["n_cfg_campaign"] == 3


def test_2033_VF_from_chapter_formula():
    # app12:48: V_F = n_s N_c N_f V with n_s=1 (staggered); the box prints 'V_F ~= 2.5e4 per flavor'.
    assert I33["V_F"] == 1 * 3 * 3 * 8192
    assert I33["V_F_single_flavor"] == 1 * 3 * 8192
    assert I33["V_F_box"] == 2.5e4
    assert near(I33["V_F_single_flavor"], I33["V_F_box"], 0.02)      # 24576 printed '~= 2.5e4'
    assert not near(I33["V_F"], I33["V_F_box"], 0.10)


# --- depth budgets and the 1e4-LQ rung -----------------------------------------------

def test_depth_budget_rule():
    assert near(I28["depth_budget_pf_over_eps_l"], 1e7, 1e-9)
    assert near(I33["depth_budget_pf_over_eps_l"], 1e9, 1e-9)
    assert near(ICD["depth_budget_pf_over_eps_l"], 1e11, 1e-9)


def test_codesign_24x48_instance():
    # R3 + R7: post-2033 rung, M at D V log2 V: '2.6e11 T ... on a 90-LQ algorithmic register (20 site + 4 column
    # index + 4 color + 12 QPE + ~50 ancilla), 2.6x that budget'; 'cut the per-shot T by at least 2.6x (the
    # unit-prefactor count, 2.57e11, against the 1e11 budget)'; 'LCU compression alone covers' it.
    assert 24 ** 3 * 48 == 663552 and math.ceil(math.log2(663552)) == 20
    assert [ICD[k] for k in ("site_qubits", "column_qubits", "color_qubits", "n_qpe", "n_anc")] == [20, 4, 4, 12, 50]
    assert RCD.lq == (91, 91) and ICD["lq_with_W_column_index"] == 93
    assert near(ICD["scaling_units_DVlogV"], 4 * 663552 * math.log2(663552), 1e-12)
    assert near(RCD.hard_ops[0], 5000 * 4 * 663552 * math.log2(663552), 1e-12)     # 2.5666e11
    assert near(RCD.hard_ops[0], 2.6e11, 0.014) and round(RCD.hard_ops[0] / 1e9) == 257
    assert near(ICD["t_per_shot_before_R3"], 1.0266e12, 1e-4)
    assert not ICD["fits_budget"]
    assert round(ICD["factor_over_budget"], 1) == 2.6
    assert ICD["per_shot_reduction"] == 2.6 and ICD["fits_budget_after_reduction"]
    assert ICD["factor_over_budget"] <= 2.6
    assert near(ICD["t_per_shot_after_reduction"], 9.9e10, 0.003)
    assert ICD["lever_range"] == (6, 20)
    assert ICD["fits_budget_at_lever_top"] and ICD["fits_budget_at_lever_bottom"]
    assert ICD["lcu_alone_closes"] and not ICD["even_odd_alone_closes"]
    assert ICD["d_inv"] == 5e3 and near(ICD["d_inv_lp_law"], 1e3 * 5, 1e-12)
    assert near(ICD["d_inv_ratio_vs_2033"], 10, 2.1e-3)
    assert near(ICD["d_inv_formula_ln"], 1.15e4, 0.01)
    assert near(ICD["d_inv_ratio_vs_2033_formula_ln"], 12.5, 1e-9)
    assert RCD.breakdown_total() == RCD.hard_ops[0]
    # style pass 2026-10-08: the 'column index' register and 'unit-prefactor count' sentences went (anchors retired)
    # CUT-pinned (H. Lamm 2026-11-11): the post-2033 restatement was cut ('past 2033' anchor retired)
    for s in ("costs $2.6\\times 10^{11}$ T",):
        assert s in TEX, s


def test_codesign_production_48x96_after_reduction():
    # '48^3x96 (5.0e12 T) needs ~50x, beyond the <~20x the levers below reach'; deliverables: 'approximately
    # 50-fold reduction'
    assert ICD["site_qubits_production"] == 24 and ICD["lq_production"] == 95
    assert near(ICD["t_per_shot_production"], 5000 * 4 * 48 ** 3 * 96 * math.log2(48 ** 3 * 96), 1e-12)
    assert near(ICD["t_per_shot_production"], 5.0e12, 0.01)
    assert not ICD["production_fits_after_reduction"]
    assert round(ICD["production_reduction_needed"]) == 50
    assert ICD["production_beyond_levers"]
    assert ICD["n_cfg_production"] == 1e3
    assert near(ICD["subroutine_calls_1e4_rung"], 1 / 1e-4 * 1e3, 1e-12)
    assert ICD["subroutine_calls_1e4_rung_box"] == 1e7
    pass  # markup board 2026-11-06: sentence cut


def test_codesign_one_machine_campaign_horizon():
    # 'a shot holds 9.9e10 T at a T-depth of 2.5--9.9e10 ... 2.9--11 days ... 7.8e4--3.1e5 years ... 1.6--6.3e4x
    # the 5-year horizon. Five years hold 160--640 shots.'
    # R9-ch04-07 (2026-12-28): the unary-iteration end (F* = 4) holds its measured erasures, D_R = 2 D_T. The
    # multiplexed-rotation end (F* = 1) has none. 5.7--11 days, 1.6e5--3.1e5 years, 3.1--6.3e4x, 160--320 shots.
    t = ICD["t_per_shot_after_reduction"]
    assert ICD["f_star"] == (1, 4)
    d = ICD["t_depth_after_reduction"]
    assert near(d[0], 2.5e10, 0.02) and near(d[1], 9.9e10, 0.003)
    w = ICD["wall_per_shot_after_reduction_s"]
    assert ICD["meas_layers_after_reduction"] == (d[0] * (A.tree_reaction_over_t_depth.lo - 1), 0.0)
    assert ICD["reaction_depth_after_reduction"] == pytest.approx((2 * d[0], d[1]), rel=1e-12)
    assert near(w[0], 2 * t * 1e-5 / 4 + 1e-4, 1e-12) and near(w[1], t * 1e-5 + 1e-4, 1e-12)
    days = ICD["wall_per_shot_after_reduction_days"]
    assert round(days[0], 1) == 5.7 and round(days[1]) == 11                  # 'takes days'
    y = ICD["wall_serial_after_reduction_yr"]
    assert near(y[0], 1.56e5, 0.003) and near(y[1], 3.1e5, 0.01)
    h = ICD["horizon_ratio_serial"]
    assert near(h[0], 3.1e4, 0.01) and near(h[1], 6.3e4, 0.01)
    n = ICD["shots_in_horizon"]
    assert round(n[0], -1) == 160 and round(n[1], -1) == 320
    assert ICD["lq_eq"] == 91 and RCD.lq == (91, 91)                          # a single tree: no subtree qubits here
    assert not ICD["fits_horizon_one_machine"]
    assert ICD["qme_call_saving"] == 100
    assert RCD.wall_time_s is None and RCD.shots is None                      # conditional rung: not tabulated
    # the chapter text, last, so that every model check above runs in the layout without the paper
    assert "are $3.1$--$6.3\\times 10^{4}\\times$ the five-year window" in TEX   # R9-ch04-07: was $1.6$--$6.3$
    

def test_synthesis_budget_1000lq_and_1e4lq():
    for I in (I33, ICD):
        assert I["synth_to_poly"] == 0.1
        assert near(I["poly_tolerance_normalized"], 0.5 * math.exp(-5), 1e-12)        # 3.369e-3
        assert near(I["eps_syn_2033"], 3.369e-4, 1e-3)
        assert near(I["eps_syn_2033_frac_of_peak"], 6.7e-4, 0.01)                      # 0.067%
        assert near(I["synth_over_poly_at_report_default"], 2.97, 0.01)                # '3x'
        assert near(I["synth_extra_t_per_rotation"], 2.81, 0.01)                       # '2.8 T'


def test_r9_exports_2028_and_2033():
    # CONTRACT rule 12: the seven exports, with f_star the cross-paired ratio
    for era, I in (("2028", I28), ("2033", I33)):
        for k in c.DEPTH_EXPORTS:
            assert k in I, (era, k)
        t, d = c._band(I["t_per_shot"]), c._band(I["t_depth_per_shot"])
        assert c._band(I["f_star"]) == pytest.approx((t[0] / d[1], t[1] / d[0]), rel=1e-12)
    assert I28["wall_first_result_s"] is None
    assert I33["wall_first_result_s"][0] < I33["wall_campaign_s"][0]


# --- bookkeeping ---------------------------------------------------------------------

def test_published_is_the_box_as_printed():
    assert m.PUBLISHED["2028"].lq == (19, 19) and m.PUBLISHED["2028"].hard_ops == (1.1e4, 1.7e4)   # R1 2026-12-20
    assert c.close(R28.lq, m.PUBLISHED["2028"].lq, m.PUBLISHED["2028"].rel_tol)
    assert c.close(R28.hard_ops, m.PUBLISHED["2028"].hard_ops, m.PUBLISHED["2028"].rel_tol)
    assert m.PUBLISHED["2033"].lq == (186, 186) and m.PUBLISHED["2033"].hard_ops == (2.1e8, 2.1e8)   # R3; R9-ch04-07 (2026-12-28): 84 + 102
    assert c.close(R33.lq, m.PUBLISHED["2033"].lq, m.PUBLISHED["2033"].rel_tol)
    assert c.close(R33.hard_ops, m.PUBLISHED["2033"].hard_ops, m.PUBLISHED["2033"].rel_tol)
    assert m.PUBLISHED["codesign"].lq == (91, 91) and m.PUBLISHED["codesign"].hard_ops == (2.6e11, 2.6e11)
    assert c.close(RCD.hard_ops, m.PUBLISHED["codesign"].hard_ops, m.PUBLISHED["codesign"].rel_tol)


def test_instance_rows_carry_model_numbers():
    for era, r in (("2028", R28), ("2033", R33), ("codesign", RCD)):
        rows = m.INSTANCE_ROWS(A, era, r)
        assert len(rows) == (2 if era == "2033" else 1)
        lbl, lq, t, extra = rows[0]
        assert lq == r.lq and t == r.hard_ops and "eps_l" in extra
    lbl, _, _, extra = m.INSTANCE_ROWS(A, "2028", R28)[0]
    assert "V=4^4" in lbl and extra["volume"] == "4^4" and extra["lq_qme_route"] == 35
    assert extra["degree"] == 84 and near(extra["shots"], 3.1408e5, 1e-4)
    assert "success-probability" in m.INSTANCE_ROWS(A, "2033", R33)[0][0]
    assert "d_inv~5e3" in m.INSTANCE_ROWS(A, "codesign", RCD)[0][0]


def test_no_bare_literals_in_codesign_bookkeeping():
    r = m.model(replace(A, n_cfg_production=c.Stated(2e3, "x")), "codesign")
    assert near(r.intermediates["subroutine_calls_1e4_rung"], 2 * ICD["subroutine_calls_1e4_rung"], 1e-12)
    r = m.model(replace(A, n_anc_2033=c.Stated(60, "x")), "2033")
    assert r.lq == (196, 196) and r.intermediates["lq_box_sum"] == 196 and r.intermediates["lq_eq"] == 94   # + 1 RUS (CIRC1118-3); + 102 (R9-ch04-07)
    r = m.model(replace(A, n_cfg_campaign_2033=c.Stated(1, "x")), "2033")
    assert near(r.intermediates["wall_campaign_s"][1], R33.wall_time_s[1] / 3, 1e-12)


def test_assumptions_reject_nonsense():
    with pytest.raises(ValueError):
        replace(A, L_2028=c.Assumed(0, "x"))
    with pytest.raises(ValueError):
        replace(A, L_2028=c.Assumed(6, "x"))          # coordinate registers are binary
    with pytest.raises(ValueError):
        replace(A, d_log_2028=c.Assumed(111, "x"))    # the normalized log is even
    with pytest.raises(ValueError):
        replace(A, column_qubits_2028=c.Cited(3, "x"))   # 8 slots cannot index 9 entries
    with pytest.raises(ValueError):
        replace(A, target_rel_2028=c.Assumed(2.0, "x"))
    with pytest.raises(ValueError):
        replace(A, d_log_err=c.Assumed(2e-3, "x"))    # err(d) above err(d-2)
    with pytest.raises(ValueError):
        replace(A, log_base=c.Stated(3, "x"))
    with pytest.raises(ValueError):
        replace(A, lcu_saving=c.Stated((10, 3), "x"))
    with pytest.raises(ValueError):
        replace(A, toffoli_convention=c.Cited("whatever", "x"))
    with pytest.raises(ValueError):
        replace(A, parallelism_2033=c.Cited((0.5, 4), "x"))
    with pytest.raises(ValueError):
        replace(A, link_subtrees_2033=c.Stated(4, "x"))             # the subtree_load_* counts are for three
    with pytest.raises(ValueError):
        replace(A, subtree_load_reaction_depth_2033=c.Assumed(40000, "x"))   # below the T-depth
    with pytest.raises(ValueError):
        replace(A, tree_reaction_over_t_depth=c.Assumed(0.5, "x"))
    with pytest.raises(ValueError):
        replace(A, L_s_2033=c.Stated(6, "x"))         # 6^3 x 16 is not V_2033
    with pytest.raises(ValueError):
        replace(A, rel_first_2033=c.Stated(1.5, "x"))
    with pytest.raises(ValueError):
        m.model(A, "2040")


def test_r16_rms_shot_convention_in_tex():
    # R16: no confidence-1-delta language survives in the chapter; Eq. Nshot is sigma^2/eps^2.
    assert "\\delta" not in TEX and "confidence" not in TEX
    assert "\\sigma^{2}/\\epsilon_{\\rm stat}^{2}\\cdot N_\\mathrm{cfg}" in TEX   # NOT-4 2026-11-17: was '\\sigma^{2}/\\varepsilon^{2}\\cdot N_\\mathrm{cfg}'
    assert "$\\sim 3.1\\!\\times\\!10^5$" in TEX and "even $10^7$ shots, too few to resolve the trace" in TEX   # re-pinned 2026-11-12 (batch 6): was '$\gtrsim 10^7$ shots' 
    for old in ("4.6\\times 10^{4}", "4.6\\times 10^7", "4\\times 10^{15}", "1.4\\!\\times\\!10^6",
                "\\sim 9\\times 10^{14}", "85 LQ", "92-LQ", "sub-percent precision on the normalized trace"):
        assert old not in TEX, old
    s = m.Assumptions()
    assert not hasattr(s, "delta_2028") and not hasattr(s, "delta_2033")


def test_alpha_be_is_a_fiducial_subnormalization():
    # author (2026-10-02): "say we take fiducial"; Eq. B11 of arxiv_2407_13080 is the spectral bound
    # style pass 2026-10-08: alpha_BE renamed s (one symbol); the alpha_BE sentence anchor is retired
    # verifier fix 2026-10-08: s is the paper's minimum 2(m0^2+2K^2), not the spectral bound
    assert "The free-circuit block encoding of that work needs subnormalization $s\\ge 2(m_0^2+2K^2)$, and we use that minimum" in TEX
    assert near(I28["be_subnormalization_s"], 2 * (0.16 + 2), 1e-12)


def test_referee_h1_h4_scope_and_drafting_history():
    # Referee H1 (2026-10-04): log det(M^dag M) = 2 log|det M| has no phase; the primitive does not lift the
    # finite-density volume cap, and the utility box no longer counts finite-density studies.
    assert "$\\log\\det(M^\\dagger M)=2\\log|\\det M|$ carries no phase" in TEX
    # style pass 2026-10-08: 'priced ... cap' sentence reworded (anchor retired)
    assert "lifting the $V{\\sim}16^3$ classical volume cap" not in TEX and "reweighting at $\\mu_B" not in TEX
    # H3: the device is not inside the HMC force or accept/reject step
    assert "stays classical and unchanged" not in TEX
    assert "The device does not enter the HMC force or accept/reject step" in TEX
    assert "It gives no HMC forces or accept/reject decisions" in TEX
    # H4: the post-2033 stage is defined by eps_l, not width
    assert "$10^4$-LQ" not in TEX and "10000 LQ" not in TEX
    assert "We define the post-2033 stage by its error rate, $\\epsilon_l{\\sim}10^{-12}$" in TEX
    # editorial: no drafting history, no 'rung', the G6 heading
    low = TEX.lower()
    for word in ("retired", "earlier plan", "rung", "lever (ii), a tighter"):
        assert word not in low, word
    assert "\\subsection*{Classical baseline and prospective quantum advantage}" in TEX


def test_referee_h2_svt_readout_identity_and_hvp_estimate():
    # Referee H2: Re Tr M^-1 = am Tr (M^dag M)^-1 needs M = am + A with A anti-Hermitian (staggered, mu_B = 0);
    # the odd SVT of M^dag / alpha with p(y) = p0 y0 / y is p0 am M^-1, and its flag probability averages to
    # p0^2 am (1/V_F) Re Tr M^-1. Checked on random U(1) links at V = 4^4 (D = 4) and am = 0.04.
    import itertools
    import numpy as np
    rng = np.random.default_rng(7)
    L, Dd, am, p0 = 4, 4, 0.04, 0.5
    sites = list(itertools.product(range(L), repeat=Dd))
    idx = {x: i for i, x in enumerate(sites)}
    V = len(sites)
    A_ = np.zeros((V, V), complex)
    for x in sites:
        for mu in range(Dd):
            eta = (-1) ** sum(x[:mu])
            y = list(x); y[mu] = (y[mu] + 1) % L; y = tuple(y)
            u = np.exp(1j * rng.uniform(0, 2 * np.pi))
            A_[idx[x], idx[y]] += 0.5 * eta * u
            A_[idx[y], idx[x]] -= 0.5 * eta * np.conj(u)
    M = am * np.eye(V) + A_
    Minv = np.linalg.inv(M)
    c = np.trace(Minv).real / V
    assert near(c, am * np.trace(np.linalg.inv(M.conj().T @ M)).real / V, 1e-10)
    alpha = 4 + am
    U_, S_, Vh = np.linalg.svd(M.conj().T / alpha)
    assert S_.min() >= am / alpha - 1e-12
    svt = U_ @ np.diag(p0 * (am / alpha) / S_) @ Vh
    assert np.allclose(svt, p0 * am * Minv)
    P = np.mean(np.sum(np.abs(svt) ** 2, axis=0))
    assert near(P, p0 ** 2 * am * c, 1e-10)
    assert "This relation needs $M=am+A$ with the hopping term $A$ anti-Hermitian" in TEX and "nothing is postselected" in TEX   # re-pinned 2026-12-24 (markup card): was 'Normality alone does not give this identity'
    # HVP: noise-matched loops need V_F var / (p0 am)^2 per configuration, ~8e12 at 48^3x96, kappa = 1e3
    assert near(ICD["am_production"], 4 / 999, 1e-12) and ICD["v_f_production"] == 3 * 48 ** 3 * 96
    assert near(ICD["hvp_noise_matched_shots_per_cfg"], 7.95e12, 0.001)
    assert ICD["hvp_noise_matched_over_box"] > 1e8
    pass  # markup board 2026-11-06: sentence cut
    pass  # markup board 2026-11-06: sentence cut
    # 2026-10-09 ('put some bands'): the site-variance band 1/2-2 about the order-one central value
    assert ICD["hvp_site_variance_band"] == (0.5, 2.0)
    b = ICD["hvp_noise_matched_shots_per_cfg_all_dirs_24c48_band"]
    assert near(b[0], 0.745e12, 0.002) and near(b[1], 2.98e12, 0.002)
    b = ICD["hvp_noise_matched_shots_per_cfg_all_dirs_band"]
    assert near(b[0], 1.192e13, 0.002) and near(b[1], 4.77e13, 0.002)
    # verifier (2026-10-04): N = V_F / (var (p0 am)^2) scales inversely with the site variance
    assert ICD["v_f_codesign"] == 3 * 24 ** 3 * 48
    assert near(ICD["hvp_noise_matched_shots_per_cfg_24c48"], 4.967e11, 0.001)
    assert 4e7 < ICD["hvp_noise_matched_over_box_24c48"] < 6e7
    pass  # markup board 2026-11-06: sentence cut
    assert ICD["hvp_current_directions"] == 3
    half = m.model(replace(A, hvp_site_variance=m.Assumed(0.5, "x")), "codesign").intermediates
    assert near(half["hvp_noise_matched_shots_per_cfg"], 2 * ICD["hvp_noise_matched_shots_per_cfg"], 1e-12)
    assert near(half["hvp_noise_matched_shots_per_cfg_24c48"], 2 * ICD["hvp_noise_matched_shots_per_cfg_24c48"], 1e-12)
    # style pass 2026-10-08: the overview sentence went (anchor retired); 'no $0.3\\%$ target' is still pinned below


def test_referee_h2_hvp_mapping_and_error_budget():
    # Referee H2 (2026-10-05): loops L_k(t) = Tr(Gamma_{k,t} M^-1) are purely imaginary (staggered eps symmetry);
    # Hadamard-shot variance on L_k(t) >= 3 V_s / p0^2 x a slice-diluted classical noise vector; QME vs classical
    # count; WP25 (arXiv:2505.21476) disconnected errors bound the trace-only cut at 1.3-1.4x.
    import itertools
    import math as _m
    import numpy as np
    rng = np.random.default_rng(7)
    L, Dd, am, p0 = 4, 4, 0.04, 0.5
    sites = list(itertools.product(range(L), repeat=Dd))
    idx = {x: i for i, x in enumerate(sites)}
    V = len(sites)
    A_ = np.zeros((V, V), complex)
    G = np.zeros((V, V), complex)
    for x in sites:
        for mu in range(Dd):
            eta = (-1) ** sum(x[:mu])
            y = list(x); y[mu] = (y[mu] + 1) % L; y = tuple(y)
            u = np.exp(1j * rng.uniform(0, 2 * np.pi))
            A_[idx[x], idx[y]] += 0.5 * eta * u
            A_[idx[y], idx[x]] -= 0.5 * eta * np.conj(u)
            if mu == 1:
                G[idx[x], idx[y]] += 0.5 * eta * u
                G[idx[y], idx[x]] += 0.5 * eta * np.conj(u)
    assert np.linalg.norm(G, 2) <= 1 + 1e-12
    B = G @ np.linalg.inv(am * np.eye(V) + A_)
    for t in range(L):
        sl = [idx[x] for x in sites if x[3] == t]
        tr = np.trace(B[np.ix_(sl, sl)])
        assert abs(tr.real) < 1e-10 and abs(tr.imag) > 0.1
        hutch = sum(abs(B[i, j]) ** 2 for i in sl for j in sl if i != j)
        assert hutch <= len(sl) / am ** 2
        assert (len(sl) / (p0 * am)) ** 2 / hutch >= len(sl) / p0 ** 2
    assert near(ICD["hvp_noise_matched_shots_per_cfg_all_dirs_24c48"], 1.490e12, 0.001)
    assert near(ICD["hvp_noise_matched_shots_per_cfg_all_dirs"], 2.384e13, 0.001)
    assert near(ICD["hvp_insertion_share_of_shot"], 5e-5, 1e-12)
    assert ICD["hvp_shot_vs_noise_vector_variance_ratio_lb_24c48"] == 4 * 3 * 24 ** 3
    assert near(ICD["hvp_qme_calls_per_cfg_24c48"], 1.465e7, 0.001)
    assert near(ICD["hvp_classical_vectors_per_cfg_ub_24c48"], 8.982e6, 0.001)
    assert 1 < ICD["hvp_qme_calls_per_cfg_24c48"] / ICD["hvp_classical_vectors_per_cfg_ub_24c48"] < 2   # at var = 1
    assert 0.9e16 < ICD["hvp_qme_coherent_t_per_circuit_24c48"] < 1.1e16
    assert 0.9e5 < ICD["hvp_qme_coherent_over_budget_24c48"] < 1.1e5   # "$10^{5}\\times$ the $10^{11}$-T budget"
    lo, hi = ICD["hvp_noise_matched_wall_per_cfg_yr_24c48"]
    assert 2.3e10 < lo < 2.4e10 and 4.6e10 < hi < 4.7e10      # R9-ch04-07 (2026-12-28): the low end holds the erasures, was 1.1-1.2e10
    # WP25 tab:amu_fbf (1e-10): BMW-20 -15.4(1.2)(1.4), Mainz/CLS-24 -16.1(1.2)(1.2); total LO HVP 713.2(6.1)
    for disc, st, sy in ((-15.4, 1.2, 1.4), (-16.1, 1.2, 1.2)):
        assert 1.3 <= _m.hypot(st, sy) / sy <= 1.42
        assert 24.5 <= sy / (0.003 * abs(disc)) <= 30.5    # 24.8 (Mainz), 30.3 (BMW): "25--30"
        assert 0.003 * 713.2 > _m.hypot(st, sy)
    for s_ in (
               "by at most $1.3$--$1.4{\\times}$",
               "cuts the disconnected-HVP part of it by at most $1.3$--$1.4{\\times}$, the limit of a perfect trace",   # re-pinned 2026-11-09 (referee cards)
               "purely imaginary"):
        assert s_ in TEX, s_
    assert "uncosted HVP estimator" not in TEX and "not yet costed" not in TEX


# --- referee round 2026-12-21 (cards R4-ch04-N01 to N10): the records and their stored outputs -------------------

REPO = Path(m.__file__).resolve().parents[1]
REC_DIR = REPO / "applications" / "ch04_hybrid_lqcd"


def _stored(rel):
    path = REPO / rel
    assert path.is_file(), f"stored output missing: {rel}"
    return json.loads(path.read_text())


def _load_script(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    mod = importlib.util.module_from_spec(spec)
    keep, sys.dont_write_bytecode = sys.dont_write_bytecode, True     # no __pycache__ beside the scripts
    try:
        spec.loader.exec_module(mod)
    finally:
        sys.dont_write_bytecode = keep
    return mod


def test_r4_no_tag_points_at_a_lost_audit_file():
    # factory.json, simplobs.json and the shot audit are gone. No source string may name the first two, and a tag
    # that says a value has no derivation says so with its card and date.
    import dataclasses
    for f in dataclasses.fields(A):
        src = getattr(A, f.name).src
        assert "factory.json" not in src and "simplobs" not in src, f.name
    for name, card in (("lcu_saving", "R4-ch04-N01"), ("bc_d_lambda_lo", "R4-ch04-N04"),
                       ("eps_poly_trace", "R4-ch04-N06")):
        note = getattr(A, name).note
        assert "no derivation on record" in note.lower() and card in note and "2026-12-21" in note, name
    # R4-ch04-N10-F2 (accepted 2026-12-22): the condensate has a record now. Its tag names the record, the card
    # and the 0.08 it replaced.
    cond = A.condensate_interacting_2033
    assert cond.src == m.REC_COND and cond.prov is c.Provenance.ASSUMED
    assert "R4-ch04-N10-F2" in cond.note and "2026-12-22" in cond.note and "It was 0.08" in cond.note
    assert A.lcu_saving.prov is c.Provenance.STATED and A.scaling_prefactor.prov is c.Provenance.UNCITED
    assert A.lcu_saving.value == (3, 10) and A.scaling_prefactor.lo == 1.0     # values kept
    assert cond.lo == A.condensate_quenched_2033.lo == 0.09785663087123708 and A.subtree_lq.lo == 34
    assert A.and_tree_depth_2028.lo == math.ceil(math.log2(5)) == 3


def test_r4_n02_n03_n09_link_load_depth_record():
    # N02: F* = N_T / D_T = 4 for the unary-iteration load. N03: three subtrees, about 100 idle LQ, F* about 12.
    # N09: the two ends of the co-design F*. The stored output of link_load/unary_iteration_depth.py against
    # the model, and a recount at small sizes.
    d = _stored(m.REC_LOAD)
    assert A.parallelism_2033.src == A.subtree_lq.src == A.parallelism_codesign.src == m.REC_LOAD
    sm = d["summary"]
    assert sm["f_star_single_tree"] == sm["f_star_single_tree_commuting"] == A.parallelism_2033.hi == 4
    assert sm["f_star_multiplexed_rotation"] == A.parallelism_codesign.lo == 1
    assert A.parallelism_codesign.hi == sm["f_star_single_tree"]
    big = d["single_tree"][-1]
    assert big["n"] == I33["site_qubits"] + I33["neighbor_qubits"] == 17       # 13 site + 4 column address bits
    assert big["n_t"] == 4 * 2 ** 17 - 4 and big["t_depth"]["as_written"] == 2 ** 17 - 1
    assert sm["f_star_three_subtrees"] == I33["subtree_f_star"]                 # 11.9985, read from the record since R9-ch04-07 (was 12)
    assert I33["subtrees_for_baseline"] == 3
    assert sm["lq_per_subtree_uncontrolled"] == 33 and sm["lq_per_subtree_with_a_control_copy"] == 35
    assert 33 <= A.subtree_lq.lo <= 35 and 3 * 33 <= I33["extra_lq_for_baseline"] <= 3 * 35   # 'about 100 idle LQ'
    u = _load_script(REC_DIR / "link_load" / "unary_iteration_depth.py")
    assert u.check_small() == d["basis_states_checked"]
    for n in (3, 6, 9):
        cnt = u.count(u.unary_iteration(n))
        row = next(r for r in d["single_tree"] if r["n"] == n)
        assert cnt["n_and"] == 2 ** n - 1 and cnt["n_t"] == 4 * 2 ** n - 4 == row["n_t"]
        assert cnt["t_depth"]["as_written"] == cnt["t_depth"]["commuting"] == 2 ** n - 1 == row["t_depth"]["as_written"]
    three = u.count(u.parallel_load(9, 3, True))
    assert near(three["f_star"]["as_written"], 12.0, 0.03) and three["ancilla_qubits"] == 3 * 8
    assert u.count(u.multiplexed_rotation(6), t_rot=30.0)["f_star"]["commuting"] == 1.0


def test_r9_ch04_07_reaction_depth_record_and_model():
    # Card R9-ch04-07 (2026-12-28). The record gives each measured AND erasure one layer in the same scheduler.
    # (1) A single tree: the reaction depth is twice the T-depth, at every size and in both orderings.
    # (2) Three subtrees at 17 address bits: 87,412 against 43,706. (3) The multiplexed rotation: no erasure.
    # (4) The model's depths are these records. (5) Every key the record held before is still there.
    d = _stored(m.REC_LOAD)
    assert [r["n"] for r in d["single_tree"]] == list(range(2, 13)) + [17]
    for row in d["single_tree"]:
        L = 2 ** row["n"]
        assert row["n_erase"] == row["n_and"] == L - 1
        for o in ("as_written", "commuting"):
            assert row["t_depth"][o] == L - 1 and row["reaction_depth"][o] == 2 * row["t_depth"][o] == 2 * L - 2
            assert row["meas_layers"][o] == row["t_depth"][o]
            assert row["f_star"][o] == 4.0 and row["t_per_reaction_layer"][o] == 2.0
    assert [r["reaction_depth"]["as_written"] for r in d["single_tree"] if r["n"] in (4, 8, 12, 17)] == [
        30, 510, 8190, 262142]
    sm = d["summary"]
    assert sm["erase_layers_per_erasure"] == 1
    assert sm["reaction_over_t_depth_single_tree"] == 2.0 == A.tree_reaction_over_t_depth.lo
    assert sm["reaction_depth_single_tree"] == sm["reaction_depth_single_tree_commuting"] == 2 * sm["t_depth_single_tree"]
    three = next(r for r in d["parallel_subtrees"] if r["k"] == 3 and r["own_address_copy"])
    assert (three["n_t"], three["t_depth"], three["reaction_depth"]) == (524408, 43706, 87412)
    assert three["reaction_depth_other_ordering"] == 87412 and three["meas_layers"] == 43706
    assert (sm["t_count_three_subtrees"], sm["t_depth_three_subtrees"], sm["reaction_depth_three_subtrees"]) == (
        524408, 43706, 87412)
    assert near(sm["t_per_reaction_layer_three_subtrees"], 524408 / 87412, 1e-12)
    for row in d["parallel_subtrees"]:                                # every k, both orderings: twice the T-depth
        assert row["reaction_depth"] == 2 * row["t_depth"]
        assert row["reaction_depth_other_ordering"] == 2 * row["t_depth_other_ordering"]
    for row in d["multiplexed_rotation"]:
        assert row["reaction_depth"] == row["t_depth"] and row["t_per_reaction_layer"] == row["f_star"]
    assert sm["reaction_over_t_depth_multiplexed_rotation"] == 1.0 == A.rotation_reaction_over_t_depth.lo
    # (4) the model reads the record: its tagged fields are the stored values and name the file
    for name, key in (("subtree_load_t_2033", "t_count_three_subtrees"),
                      ("subtree_load_t_depth_2033", "t_depth_three_subtrees"),
                      ("subtree_load_reaction_depth_2033", "reaction_depth_three_subtrees"),
                      ("tree_reaction_over_t_depth", "reaction_over_t_depth_single_tree"),
                      ("rotation_reaction_over_t_depth", "reaction_over_t_depth_multiplexed_rotation")):
        f = getattr(A, name)
        assert f.lo == sm[key] and f.src == m.REC_LOAD and key in f.note, name
    t = R33.hard_ops[0]
    assert near(I33["t_depth_per_shot"][0], t * sm["t_depth_three_subtrees"] / sm["t_count_three_subtrees"], 1e-12)
    assert near(I33["reaction_depth_per_shot"][0],
                t * sm["reaction_depth_three_subtrees"] / sm["t_count_three_subtrees"], 1e-12)
    assert near(I33["wall_per_shot_s"][0], I33["reaction_depth_per_shot"][0] * c.REACTION_TIME_S + 1e-4, 1e-12)
    assert near(I33["f_star"][0], sm["f_star_three_subtrees"], 1e-12) and I33["link_subtrees"] == three["k"] == 3
    assert near(I33["t_per_reaction_layer"], sm["t_per_reaction_layer_three_subtrees"], 1e-12)
    # a different record moves the wall: the model follows the field, not a constant
    r = m.model(replace(A, subtree_load_reaction_depth_2033=c.Assumed(65559, "x")), "2033")     # 1.5 x D_T
    assert near(r.intermediates["wall_per_shot_s"][0] - 1e-4, 0.75 * (I33["wall_per_shot_s"][0] - 1e-4), 1e-9)
    # (5) the keys of 2026-12-21 are unchanged
    assert sm["f_star_single_tree"] == 4.0 and sm["model_parallelism_2033"] == 4 and sm["model_subtree_lq"] == 34
    assert sm["lq_three_subtrees"] == 99 and sm["model_extra_lq_for_baseline"] == 102
    # a recount at small sizes with the script itself
    u = _load_script(REC_DIR / "link_load" / "unary_iteration_depth.py")
    for n in (3, 6, 9):
        cnt = u.count(u.unary_iteration(n))
        assert cnt["reaction_depth"] == {"as_written": 2 * (2 ** n - 1), "commuting": 2 * (2 ** n - 1)}
        assert cnt["reaction_depth"]["as_written"] == 2 * cnt["t_depth"]["as_written"]
        assert u.schedule(u.unary_iteration(n), {"and": 1.0, "and2": 1.0}) == cnt["t_depth"]   # erasures at weight 0
    small = u.count(u.parallel_load(9, 3, True))
    assert small["reaction_depth"]["as_written"] == 2 * small["t_depth"]["as_written"]
    rot = u.count(u.multiplexed_rotation(6), t_rot=30.0)
    assert rot["n_erase"] == 0 and rot["reaction_depth"] == rot["t_depth"]


def test_r4_n04_step_filter_record():
    # The filter degrees 430 and 640 have no derivation on record. The stored table says what they reach.
    d = _stored(m.REC_FILTER)
    assert A.bc_d_lambda_lo.src == A.bc_d_lambda_hi.src == m.REC_FILTER
    assert d["model_degrees"] == {"0.15": A.bc_d_lambda_hi.lo, "0.1": A.bc_d_lambda_lo.lo}
    assert near(d["alpha_M"], 4.0 + A.am_2033.lo, 1e-12)
    rows = {(r["Lambda"], r["w"]): r["uniform_error"] for r in d["error_at_model_degree"]}
    for lam in (A.bc_lambda_hi.lo, A.bc_lambda_lo.lo):
        assert near(rows[(lam, 0.2)], 1.0e-2, 0.05)                  # +-20% of Lambda: 1.01e-2 and 1.04e-2
        assert 4.0e-3 < rows[(lam, 0.25)] < 4.5e-3                   # +-25%: 4.2e-3 and 4.4e-3
        errs = [rows[(lam, w)] for w in (0.1, 0.15, 0.2, 0.25, 0.3, 0.4, 0.5)]
        assert errs == sorted(errs, reverse=True)                    # a wider transition is easier
    for w in (0.1, 0.2, 0.3, 0.5):                                   # the two degrees are one design: d Lambda ~ 64
        assert near(rows[(0.15, w)], rows[(0.1, w)], 0.04)
    assert near(A.bc_d_lambda_hi.lo * A.bc_lambda_hi.lo, A.bc_d_lambda_lo.lo * A.bc_lambda_lo.lo, 0.01)
    pytest.importorskip("numpy")
    pytest.importorskip("scipy")
    lp = _load_script(REC_DIR / "step_filter" / "step_filter_lp.py")
    q = d["quick_check"]
    assert near(lp.min_err(q["Lambda"], q["w"], q["d"]), q["uniform_error"], 1e-4)


def test_r4_n04_n05_condensate_source_and_pion_mass():
    # N04: Sigma^(1/3) = 272(5) MeV (FLAG 2021 Eq. 112). N05: m_pi = M_eta_s sqrt(am / am_s) on the HISQ
    # physical-point ensemble at a = 0.12 fm gives the printed 600 MeV.
    assert abs(A.bc_sigma_third_gev.lo - 0.272) <= 0.005 and A.bc_sigma_third_gev.prov is c.Provenance.CITED
    hbarc = 197.3
    m_etas = 0.41478 * hbarc / 0.1212
    assert near(I33["m_eta_s_lattice_mev"], m_etas, 1e-12) and near(m_etas, 675.2, 1e-3)
    assert near(I33["m_pi_2033_mev"], m_etas * math.sqrt(0.04 / 0.0507), 1e-12)
    assert near(I33["m_pi_2033_mev"], 600.0, 1e-3)                              # app12: 'm_pi ~ 600 MeV'
    assert I33["a_2033_fm"] == 0.12 and near(I33["box_2033_fm"], 0.96, 1e-12) and near(I33["bc_box_fm"], 1.2, 1e-12)
    assert near(I33["m_pi_L_bc_as_printed"], 3.65, 2e-3)                        # app12: 'm_pi L ~ 3.6' at 1.2 fm
    assert near(I33["m_pi_L_2033"], 2.92, 2e-3)                                 # the 2033 row's own 0.96 fm box
    # the same am on the a = 0.15 fm ensemble is a lighter pion: 529 MeV, m_pi L = 3.2. 600 MeV needs am = 0.052
    assert near(I33["bc_m_pi_mev_at_am"], 528.6, 1e-3) and near(I33["bc_m_pi_L_at_am"], 3.215, 1e-3)
    assert near(I33["bc_am_for_m_pi_2033"], 0.0515, 2e-3)
    r = m.model(replace(A, hisq_am_s_012=c.Cited(0.0507 * 4, "x")), "2033")
    assert near(r.intermediates["m_pi_2033_mev"], I33["m_pi_2033_mev"] / 2, 1e-12) and r.hard_ops == R33.hard_ops


def test_r4_n06_polynomial_bias_bound():
    # |dP / P| <= 2 eps / sqrt(am c) + eps^2 / (am c): 23-45% at e^-5, 3-6% at e^-7. d = 700 and 1.4x at e^-7.
    # R4-ch04-N10-F2 (2026-12-22): the lower ends are at c = 0.098 (were 0.252 and 0.0325 at c = 0.08).
    am, f = A.am_2033.lo, A.peak_norm_2033.lo
    for key, eps in (("poly_bias_bound_on_P", math.exp(-5)), ("poly_bias_bound_on_P_trace_tolerance", math.exp(-7))):
        for got, cc in zip(I33[key], (A.condensate_interacting_2033.lo, I33["condensate_free"])):
            assert near(got, 2 * eps / math.sqrt(am * cc) + eps ** 2 / (am * cc), 1e-12)
    assert near(I33["poly_bias_bound_on_P"][0], 0.227, 3e-3) and near(I33["poly_bias_bound_on_P"][1], 0.448, 3e-3)
    lo, hi = I33["poly_bias_bound_on_P_trace_tolerance"]
    assert near(lo, 0.0294, 3e-3) and near(hi, 0.0558, 3e-3)
    assert near(I33["d_inv_trace"], 700, 1e-12) and near(I33["t_per_shot_trace_over_target"], 1.4, 2.1e-3)
    # the bound holds on the free 8^3x16 spectrum for the worst constant-sign error f eps of the polynomial
    ls, lt = int(A.L_s_2033.lo), int(A.L_t_2033.lo)
    sp = [math.sin(2 * math.pi * n / ls) ** 2 for n in range(ls)]
    st = [math.sin(math.pi * (2 * n + 1) / lt) ** 2 for n in range(lt)]
    sig = [math.sqrt(am * am + x + y + z + w) for x in sp for y in sp for z in sp for w in st]
    p_exact = sum((f * am / s) ** 2 for s in sig) / len(sig)
    assert near(p_exact, I33["P_success"][0], 1e-9)                             # P = f^2 am c at the free c
    for eps, key in ((math.exp(-5), "poly_bias_bound_on_P"), (math.exp(-7), "poly_bias_bound_on_P_trace_tolerance")):
        p_shift = sum((f * am / s + f * eps) ** 2 for s in sig) / len(sig)
        assert 0 < p_shift / p_exact - 1 <= I33[key][1] * (1 + 1e-12)


def test_r4_n07_n08_n09_records():
    # N08: QME calls at the current target are the square root of the shots, not the 100 of the retired eps = 1e-2.
    q1, q2 = I33["qme_calls_per_cfg_first"], I33["qme_calls_per_cfg_campaign"]
    for q, shots in ((q1, I33["shots_per_cfg_first"]), (q2, I33["shots_per_cfg_campaign"])):
        assert near(q[0] ** 2, shots[0], 1e-12) and near(q[1] ** 2, shots[1], 1e-12)
    assert near(q1[0], 106.5, 1e-3) and near(q1[1], 201.0, 1e-3)               # R4-ch04-N10-F2: were 117.8 and
    assert near(q2[0], 159.8, 1e-3) and near(q2[1], 301.5, 1e-3)               # 176.7 at c = 0.08
    retired = I33["t_per_shot_qme_coherent"] / R33.hard_ops[0]
    assert near(retired, 100, 1e-12) and q1[0] > retired                       # no longer 100
    t1, t2 = I33["t_per_circuit_qme_first"], I33["t_per_circuit_qme_campaign"]
    assert near(t1[0], 2.27e10, 3e-3) and near(t1[1], 4.28e10, 3e-3)           # app12 prints '~2e10'
    assert near(t2[0], 3.40e10, 3e-3) and near(t2[1], 6.42e10, 3e-3)           # R4-ch04-N10-F2: were 2.51e10, 3.76e10
    # N07: kappa = (4 + am) / am at the HISQ physical-point light masses
    k = ICD["kappa_physical_light"]
    assert near(k[0], 4.00184 / 0.00184, 1e-12) and near(k[1], 4.0012 / 0.0012, 1e-12)
    assert near(k[0], 2175, 1e-3) and near(k[1], 3334, 1e-3)                    # app12: 'kappa ~ 2-3e3'
    ko = ICD["kappa_physical_over_codesign"]
    assert near(ko[0], 2.2, 0.02) and near(ko[1], 3.3, 0.02)                    # app12: 'raise it 2-3x'
    # N09: one 24^3x48 configuration at 20% on P at the free-field c is the chapter's 1e7 shots
    assert near(ICD["condensate_free_codesign"], m.free_condensate(24, 48, ICD["am_production"]), 1e-12)
    assert near(ICD["condensate_free_codesign"], 0.0025118, 1e-4)
    assert near(ICD["P_success_free_codesign"], 0.25 * ICD["am_production"] * ICD["condensate_free_codesign"], 1e-12)
    assert near(ICD["shots_per_cfg_20pct_free_c"], 9.94e6, 1e-3)
    assert near(ICD["cfgs_in_box_calls_at_20pct_free_c"], 1.0, 0.01)
    assert ICD["subroutine_calls_1e4_rung"] == ICD["subroutine_calls_1e4_rung_box"] == 1e7   # exports unchanged


def test_r4_n10_block_encoding_prefactor_record():
    # The unit prefactor stays Uncited. The stored count of block_encoding/gauged_be_prefactor.py sits beside it.
    d = _stored(m.REC_BE)
    lat, cd = d["lattices"]["8^3x16"], d["lattices"]["24^3x48"]
    assert near(lat["units_D_V_log2V"], I33["scaling_units_DVlogV"], 1e-12)
    assert near(cd["units_D_V_log2V"], ICD["scaling_units_DVlogV"], 1e-12)
    lcu = [r for r in lat["rows"] if r["construction"] == "LCU"]
    sa = next(r for r in lat["rows"] if r["construction"] == "SA")
    assert (lcu[0]["prefactor"], lcu[-1]["prefactor"]) == A.prefactor_lcu_2033.value
    assert A.prefactor_lcu_2033.lo < A.scaling_prefactor.lo < A.prefactor_lcu_2033.hi   # 0.31 < 1 < 2.5
    assert all(near(r["subnormalization"], 4.0 + A.am_2033.lo, 1e-12) for r in lcu)     # alpha_M = am + 4K
    assert sa["prefactor"] == A.prefactor_sparse_access_2033.lo
    assert sa["subnormalization"] == A.subnorm_sparse_access_2033.lo == 32
    assert near(sa["per_shot_t_over_model"], I33["t_per_shot_sparse_access_over_model"], 1e-12)
    assert near(I33["t_per_shot_sparse_access_over_model"], 44.0, 1e-3)
    lcu_cd = [r for r in cd["rows"] if r["construction"] == "LCU"]
    assert (lcu_cd[0]["prefactor"], lcu_cd[-1]["prefactor"]) == A.prefactor_lcu_codesign.value
    lo, hi = I33["t_per_shot_at_lcu_prefactor"]
    assert near(lo, 6.68e7, 3e-3) and near(hi, 5.31e8, 3e-3) and lo < R33.hard_ops[0] < hi
    assert d["check_lcu"]["combination_minus_M"] < 1e-12 and d["check_lcu"]["hop_unitarity_defect"] < 1e-12
    assert d["check_sparse_access"]["block_minus_M_over_subnormalization"] < 1e-12
    # the records move nothing that is exported
    r = m.model(replace(A, prefactor_sparse_access_2033=c.Assumed(1.0, "x")), "2033")
    assert r.hard_ops == R33.hard_ops and r.wall_time_s == R33.wall_time_s
    np = pytest.importorskip("numpy")
    be = _load_script(REC_DIR / "block_encoding" / "gauged_be_prefactor.py")
    again = be.count(int(A.V_2033.lo))
    assert [r["t_per_query"] for r in again["rows"]] == [r["t_per_query"] for r in lat["rows"]]
    chk = be.check_lcu(np.random.default_rng(5))
    assert chk["combination_minus_M"] < 1e-12 and near(chk["subnormalization"], 4.04, 1e-12)


def test_r4_n10_n04_quenched_condensate_record():
    # The stored quenched runs: c on 8^3x16 at beta = 5.85 (the 2033 row's spacing) and the mode numbers at
    # beta = 5.75 (the Banks-Casher row's). Until card R4-ch04-N10-F2 (accepted 2026-12-22, option b) c = 0.08 sat
    # beside the first. Now condensate_interacting_2033 holds that stored c_mean and the exported shots read it.
    d, bc = _stored(m.REC_COND), _stored(m.REC_COND_BC)
    for run in (d, bc):
        assert run["lattice"] == [int(A.L_s_2033.lo)] * 3 + [int(A.L_t_2033.lo)] and run["am"] == A.am_2033.lo
        assert near(run["free_c"], I33["condensate_free"], 1e-10)
        assert len(run["ensembles"]) == 1 and len(run["ensembles"][0]["configurations"]) == 3
        for cfg in run["ensembles"][0]["configurations"]:
            assert cfg["low_mode_residual"] < 1e-8 and cfg["c_noise_error"] < 0.005 * cfg["c"]
            assert cfg["sigma_max"] < 4.0 + A.am_2033.lo                       # inside the norm bound of the model
    e, eb = d["ensembles"][0], bc["ensembles"][0]
    assert e["beta"] == 5.85 and abs(e["a_fm_r0"] - A.a_2033_fm.lo) < 0.005     # 0.123 fm against 0.12
    assert eb["beta"] == 5.75 and abs(eb["a_fm_r0"] - A.bc_a_fm.lo) < 0.005     # 0.152 fm against 0.15
    cs = [cfg["c"] for cfg in e["configurations"]]
    assert near(sum(cs) / 3, e["c_mean"], 1e-12) and e["c_mean"] == A.condensate_quenched_2033.lo
    assert A.condensate_quenched_2033.src == m.REC_COND and A.bc_modes_quenched.src == m.REC_COND_BC
    assert near(e["c_mean"], 0.0979, 2e-3) and near(e["c_error_of_mean"], 0.0037, 0.02)
    assert A.condensate_interacting_2033.lo == e["c_mean"] and A.condensate_interacting_2033.src == m.REC_COND
    assert I33["condensate_quenched_over_model"] == 1.0                         # was 1.22 against the 0.08
    assert near(e["c_mean"] / 0.08, 1.223, 1e-3)
    assert near(I33["condensate_quenched_over_free"], 3.56, 5e-3)
    assert e["sigma_max_largest"] == A.sigma_max_quenched_2033.lo and near(I33["kappa_at_sigma_max_quenched"], 56.0, 2e-3)
    assert (eb["modes_below_mean"]["0.1"], eb["modes_below_mean"]["0.15"]) == A.bc_modes_quenched.value
    over = I33["bc_modes_quenched_over_model"]
    assert near(over[0], 8.4, 0.01) and near(over[1], 6.1, 0.01)                # 229 against 27, 109 against 18
    # the shots at the computed c are the exported fast ends since R4-ch04-N10-F2
    assert near(I33["shots_first_at_quenched_c"], 1.134e4, 1e-3) and near(I33["wall_first_result_days_at_quenched_c"], 46.7, 2e-3)   # R9-ch04-07: was 69.9
    assert near(I33["shots_campaign_at_quenched_c"], 7.657e4, 1e-3) and near(I33["wall_campaign_yr_at_quenched_c"], 0.861, 3e-3)   # R9-ch04-07: was 1.29
    assert I33["shots_first_at_quenched_c"] == I33["shots_first"][0] and I33["shots_campaign_at_quenched_c"] == R33.shots[0]
    assert near(I33["wall_first_result_days_at_quenched_c"], I33["wall_first_result_days"][0], 1e-12)
    assert near(I33["wall_campaign_yr_at_quenched_c"], I33["wall_campaign_yr"][0], 1e-12)
    # the record field alone moves no exported number. The model field moves the fast ends only.
    r = m.model(replace(A, condensate_quenched_2033=c.Assumed(0.03, "x")), "2033")
    assert r.hard_ops == R33.hard_ops and r.shots == R33.shots and r.wall_time_s == R33.wall_time_s
    assert r.intermediates["shots_first_at_quenched_c"] > 3 * I33["shots_first_at_quenched_c"]
    r = m.model(replace(A, condensate_interacting_2033=c.Assumed(0.08, "x")), "2033")   # the value before the card
    assert r.hard_ops == R33.hard_ops and r.epsilon_l == R33.epsilon_l and r.shots[1] == R33.shots[1]
    assert r.wall_time_s[1] == R33.wall_time_s[1] and near(r.shots[0], 9.3675e4, 1e-4)
    # R9-ch04-07 (2026-12-28): at the 356 s shot the walls of c = 0.08 are 1.054 yr and 57.0 d (were 1.581 yr and 85.5 d at 533 s)
    assert near(r.intermediates["wall_campaign_yr"][0], 1.056, 1e-3) and near(r.intermediates["wall_first_result_days"][0], 57.1, 1e-3)
    assert r.intermediates["wall_per_shot_s"] == I33["wall_per_shot_s"] and r.intermediates["bc"] == I33["bc"]
    # the script: free field on 4^3x8 through the sparse block, and the scale formula
    np = pytest.importorskip("numpy")
    pytest.importorskip("scipy")
    q = _load_script(REC_DIR / "condensate" / "quenched_condensate.py")
    dims = (4, 4, 4, 8)
    sv = np.linalg.svd(q.hopping_block(q.cold(dims)), compute_uv=False)
    assert near(q.spectrum_summary(sv, 0.04, (0.1,))["c"], m.free_condensate(4, 8, 0.04), 1e-9)
    assert near(q.free_c(q.DIMS, A.am_2033.lo), I33["condensate_free"], 1e-12)
    assert near(q.a_fm(5.85), e["a_fm_r0"], 1e-12) and near(q.a_fm(5.75), eb["a_fm_r0"], 1e-12)



def test_poly_error_on_P():
    """R12-ch04-01 (2026-12-29): the chapter's 0.1%, recomputed from the stored coefficients of poly_error.json."""
    import json
    import sys
    from pathlib import Path
    p = Path(__file__).resolve().parents[2] / "applications/ch04_hybrid_lqcd/poly_error"
    if not p.exists():
        import pytest
        pytest.skip("study folder not in this tree")
    sys.path.insert(0, str(p))
    import numpy as np
    import poly_error as pe
    d = json.loads((p / "poly_error.json").read_text())
    s = pe.summary(np.array(d["coefficients"]), d["uniform_error"])
    assert abs(s["error_free"] - d["error_free"]) < 1e-9 and round(100 * s["error_free"], 1) == 0.1
    assert all(abs(v) < s["error_free"] for v in s["error_low_modes"].values())
    assert abs(s["eps_rel"] - 0.0070) < 5e-5 and 0.23 < s["worst_case_free"] < 0.45


def test_poly_error_on_gauge_configurations():
    """R13-ch04-01 (2026-12-29): the chapter's 0.5-0.7% on three quenched beta = 5.85 configurations (stored runs)."""
    import json
    from pathlib import Path
    p = Path(__file__).resolve().parents[2] / "applications/ch04_hybrid_lqcd/poly_error"
    runs = [json.loads(f.read_text()) for f in sorted(p.glob("poly_error_gauge_*.json"))]
    if not runs:
        import pytest
        pytest.skip("study folder not in this tree")
    assert len(runs) == 3 and {r["beta"] for r in runs} == {5.85}
    e = [100 * r["error_on_P"] for r in runs]
    assert (round(min(e), 1), round(max(e), 1)) == (0.5, 0.7) and all(r["noise_error"] < 4e-4 for r in runs)
    # the same runs reproduce the stored condensate (0.098) and the free-spectrum error within the noise
    assert all(near(r["condensate"], A.condensate_quenched_2033.lo, 0.06) for r in runs)
    assert all(abs(r["free_check"][0] - 0.00144) < 3 * r["free_check"][1] for r in runs)
