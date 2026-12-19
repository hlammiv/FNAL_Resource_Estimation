"""Checks of the Ch. 8 scalar circuits against references that do not use the circuit code.

References (verify_independent.py, which imports nothing from build.py):
  * the lattice energy sum_x h^2 s^2 U(phi_x/s) + (1/2) sum_links (phi_x - phi_y)^2 on every configuration,
  * exp(-i tau Pi^2/2) on a site as a dense K x K matrix from the centered discrete Fourier transform,
  * the Trotter product of the two on a random state,
  * a QASM parser and a numpy simulator with measurement and classical control.
Third parties: the closed forms of arXiv:2210.07985 Eqs. trphi2 and trphi4, qiskit's OpenQASM 3 loader,
qiskit.quantum_info.Operator and the qiskit-aer statevector simulator.

Tolerance: TOL = 1e-9 on every amplitude after removing one global phase. Observed errors are below 1e-13.

Sizes: blocks as dense matrices on 2 to 5 qubits, complete circuits as statevectors on 5 to 18 qubits, and
the three benchmark circuits (174, 128 and 286 qubits, all steps) block by block from their QASM text, both
as the generator writes them and as manifest.json assembles them from the committed one-step files.

Run:  python -m pytest circuits/ch08_scalar_bubble/test_circuit.py -q -p no:cacheprovider
"""
import functools
import itertools
import json
import math
import os
import sys

import numpy as np
import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(0, REPO)
import build as B  # noqa: E402
import verify_independent as VI  # noqa: E402

TOL = 1e-9
PI = math.pi


def ref_of(inst: B.Instance) -> VI.Reference:
    return VI.Reference(inst.dims, inst.n_q, inst.a_mphi, inst.dt_mphi, inst.alpha, inst.lam_over_mphi)


def small(dims, n_q, steps, nw=1, **kw) -> B.Instance:
    return B.Instance("test", tuple(dims), n_q, steps, n_workspace=nw, **kw)


@functools.lru_cache(maxsize=None)
def benchmark(name: str, cphase: str, boundary: str) -> B.Circuit:
    return B.build_circuit(B.BENCHMARKS[name], cphase, boundary)


@functools.lru_cache(maxsize=None)
def benchmark_ops(name: str, cphase: str, boundary: str):
    return VI.parse_qasm(B.to_qasm(benchmark(name, cphase, boundary)))


def with_ops(c: B.Circuit, ops) -> B.Circuit:
    out = B.Circuit(c.n_qubits, c.n_clbits)
    out.ops = list(ops)
    out.labels = [("mutated", 0, 0)] * len(out.ops)
    return out


def dense(ops, n: int, n_in: int, forced=None) -> np.ndarray:
    """Matrix of a gate list on `n` qubits restricted to inputs with the top n - n_in qubits in |0>."""
    M = np.zeros((2 ** n, 2 ** n_in), dtype=complex)
    for j in range(2 ** n_in):
        psi = np.zeros(2 ** n, dtype=complex)
        psi[j] = 1.0
        VI.run(ops, psi, n, forced=forced)
        M[:, j] = psi
    return M


# ---------------------------------------------------------------------------------------------------
# Instance, digitization, coefficients
# ---------------------------------------------------------------------------------------------------

def test_benchmark_instances_are_the_model_instances():
    from estimates import ch08_baryogenesis as M
    a = M.Assumptions()
    b = B.BENCHMARKS
    assert (b["bubble_6x6_nphi16"].V, b["bubble_6x6_nphi16"].K, b["bubble_6x6_nphi16"].n_steps) == (
        int(a.v_2028.lo), int(a.n_phi.lo), int(a.n_trot_2028.lo)) == (36, 16, 20)
    assert (b["family_8x8_nphi4"].V, b["family_8x8_nphi4"].K, b["family_8x8_nphi4"].n_steps) == (
        int(a.v_family.lo), int(a.n_phi_small.lo), int(a.n_trot_family.lo)) == (64, 4, 12)
    assert (b["family_8x8_nphi16"].V, b["family_8x8_nphi16"].K, b["family_8x8_nphi16"].n_steps) == (
        int(a.v_family.lo), int(a.n_phi.lo), int(a.n_trot_family.lo)) == (64, 16, 12)
    for inst in b.values():
        assert inst.a_mphi == float(a.a_mphi.lo) and inst.dt_mphi == float(a.dt.lo)
        assert len(inst.dims) == int(a.lattice_dims.lo)
    assert B.N_ANC_MODEL == int(a.n_anc_2028.lo)


@pytest.mark.parametrize("inst", list(B.BENCHMARKS.values()) + [small((3, 2), 3, 1), small((5,), 4, 1)],
                         ids=lambda i: f"{i.name}-{i.dims}-{i.n_q}")
def test_digitization_equals_the_independent_reference(inst):
    d, r = B.digitization(inst), ref_of(inst)
    for x, y in ((d.dphi, r.dphi), (d.dpi, r.dpi), (d.s, r.s), (d.phi_true, r.phi_true), (d.n_sigma, r.n_sigma),
                 (d.sigma_phi, r.sigma_phi), (d.sigma_pi, r.sigma_pi), (d.tau, r.tau)):
        assert abs(x - y) < 1e-12 * max(1.0, abs(y))
    assert np.allclose(d.grid, r.phi, atol=1e-13)


def test_grid_rule_and_potential():
    inst = B.BENCHMARKS["bubble_6x6_nphi16"]
    d = B.digitization(inst)
    assert abs(inst.K * d.dphi * inst.K * d.dpi - 2 * PI * inst.K) < 1e-12
    assert abs(inst.K * d.dphi - (d.phi_true + 2 * d.n_sigma * d.sigma_phi)) < 1e-12
    assert abs(inst.K * d.dpi - 2 * d.n_sigma * d.sigma_pi) < 1e-10
    # phi_true is a minimum of the potential and lies below the false vacuum at 0
    f = lambda p: d.h ** 2 * d.s ** 2 * B.potential_u(p / d.s, inst.alpha)
    e = 1e-5
    assert abs((f(d.phi_true + e) - f(d.phi_true - e)) / (2 * e)) < 1e-8
    assert f(d.phi_true + e) + f(d.phi_true - e) - 2 * f(d.phi_true) > 0
    assert f(d.phi_true) < 0 == f(0.0)
    # the chapter's V_eff = m^2 phi^2/2 - g phi^3 + lambda phi^4/4 in lattice units, g^2 = lambda m^2 / 2 alpha
    lam, alpha, h = inst.lam_over_mphi, inst.alpha, inst.a_mphi
    g = math.sqrt(lam / (2 * alpha))
    for p in (-1.3, 0.4, 2.2, 5.1):
        phys = p / math.sqrt(h)                       # field in units of sqrt(m_phi), a H = sum a^3 V + ...
        v = 0.5 * phys ** 2 - g * phys ** 3 + 0.25 * lam * phys ** 4
        assert abs(f(p) - h ** 3 * v) < 1e-12 * max(1.0, abs(f(p)))
    # first order with omega_max dt about 0.6 (chapter text)
    assert abs(math.sqrt(h * h + 8.0) * d.tau - 0.574) < 1e-3


def test_stand_in_couplings_give_the_action_the_model_implies():
    """The exported angles depend on two stand-ins, alpha and lambda / m_phi. They are not free: the
    uniform-path action of the study at that alpha, times alpha m_phi / (2 lambda), must be the action the
    model's assumed decrement implies, within 1%. count.py asserts the same when it writes counts.json."""
    from estimates import ch08_baryogenesis as M
    implied = M.model(M.Assumptions(), "2028").intermediates["bounce_action_implied_2028"]
    with open(os.path.join(REPO, "applications", "ch08_baryogenesis", "bubble", "bubble_results.json")) as fh:
        rec = [r for r in json.load(fh)["vacuum_2028"] if abs(r["alpha"] - B.ALPHA_STAND_IN) < 1e-12]
    assert len(rec) == 1
    action = rec[0]["L3"]["uniform"] * B.ALPHA_STAND_IN / (2.0 * B.LAMBDA_STAND_IN)
    assert abs(action / implied - 1.0) < 0.01
    assert abs(action - 8.06) < 0.005 and abs(implied - 8.05) < 0.005
    # the values the README states, in the generator, in every benchmark instance and in the exports
    assert (B.ALPHA_STAND_IN, B.LAMBDA_STAND_IN) == (0.5, 0.194)
    assert all((i.alpha, i.lam_over_mphi) == (0.5, 0.194) for i in B.BENCHMARKS.values())
    with open(os.path.join(HERE, "manifest.json")) as fh:
        man = json.load(fh)
    assert (man["stand_ins"]["alpha"], man["stand_ins"]["lam_over_mphi"]) == (0.5, 0.194)
    assert all((e["parameters"]["alpha"], e["parameters"]["lam_over_mphi"]) == (0.5, 0.194) for e in man["files"])
    with open(os.path.join(HERE, "counts.json")) as fh:
        saved = json.load(fh)["stand_ins"]
    assert (saved["alpha"], saved["lam_over_mphi"]) == (0.5, 0.194)
    assert abs(saved["uniform_path_action"] - action) < 1e-12


@pytest.mark.parametrize("n", [2, 3, 4, 5])
def test_walsh_coefficients_equal_the_closed_forms_of_2210_07985(n):
    """Eqs. trphi2 and trphi4 of arXiv:2210.07985 (qubit 0 most significant there, least significant here)."""
    N, D = 2 ** n, 0.37
    x = D * (np.arange(N) - (N - 1) / 2)
    c2, c4 = B.walsh(x ** 2), B.walsh(x ** 4)
    for S in range(1, N):
        qs = [n - 1 - b for b in range(n) if (S >> b) & 1]
        if len(qs) == 2:
            p, q = qs
            assert abs(c2[S] - 2.0 ** (2 * n - 3 - p - q) * D ** 2) < 1e-12
            eta = N ** 4 / 16 / 2 ** (p + q) * (1 - 1 / N ** 2 - 1 / 2 ** (2 * p + 1) - 1 / 2 ** (2 * q + 1)) * D ** 4
            assert abs(c4[S] - eta) < 1e-11 * max(1.0, abs(eta))
        elif len(qs) == 4:
            assert abs(c4[S] - 3 * N ** 4 / 32 / 2 ** sum(qs) * D ** 4) < 1e-11
            assert abs(c2[S]) < 1e-12
        else:
            assert abs(c2[S]) < 1e-12 and abs(c4[S]) < 1e-11


@pytest.mark.parametrize("n_q, expected", [(2, 3), (3, 7), (4, 15), (5, 30)])
def test_onsite_strings_are_all_strings_of_weight_one_to_four(n_q, expected):
    st = B.onsite_strings(small((3, 3), n_q, 1))
    assert len(st) == expected == sum(math.comb(n_q, w) for w in range(1, min(4, n_q) + 1))
    assert all(not B.is_quarter_multiple(v) for v in st.values())


def test_links_of_the_lattice():
    ref = ref_of(small((6, 6), 2, 1))
    mine = {(x, y): w for x, y, w, _ in B.links((6, 6))}
    assert mine == {k: float(v) for k, v in ref.links().items()} and len(mine) == 72
    assert {(x, y): w for x, y, w, _ in B.links((2, 3))} == {k: float(v) for k, v in
                                                            ref_of(small((2, 3), 2, 1)).links().items()}
    # pairs of one colour share no site
    for dims in ((6, 6), (8, 8), (3, 3), (5, 2)):
        by = {}
        for x, y, w, col in B.links(dims):
            assert x not in by.setdefault(col, set()) and y not in by[col]
            by[col].update((x, y))
    assert max(c for *_, c in B.links((6, 6))) == 3


# ---------------------------------------------------------------------------------------------------
# Blocks
# ---------------------------------------------------------------------------------------------------

@pytest.mark.parametrize("mode", B.CPHASE_MODES)
@pytest.mark.parametrize("k", [1, 2, 3, 4])
@pytest.mark.parametrize("sign", [1, -1])
def test_controlled_phase_gadget(mode, k, sign):
    lam = sign * PI / 2 ** k
    c = B.Circuit(3, 1)
    B.controlled_phase(c, lam, 0, 1, 2, 0, mode)
    g = B.count_gates(c)
    n_meas = g["measure"]
    target = np.diag([1, 1, 1, np.exp(1j * lam)])
    for record in itertools.product((0, 1), repeat=n_meas):
        M = dense(c.ops, 3, 2, forced=list(record))
        assert np.abs(M[4:]).max() < TOL                      # ancilla back in |0>
        assert VI.aligned_error(M[:4], target) < TOL
    if k == 1:
        assert (g["toffoli"], g["rot"], g["t"]) == (0, 0, 3)
    elif mode == "measure":
        assert (g["toffoli"], g["rot"], g["t"], g["measure"]) == (1, int(k >= 3), int(k == 2), 1)
    elif mode == "toffoli":
        assert (g["toffoli"], g["rot"], g["t"]) == (2, int(k >= 3), int(k == 2))
    else:
        assert (g["toffoli"], g["rot"], g["t"]) == (0, 3, 0)


@pytest.mark.parametrize("mode", B.CPHASE_MODES)
@pytest.mark.parametrize("n_q", [1, 2, 3, 4])
def test_swapless_qft_is_the_fourier_matrix(mode, n_q):
    """W = QFT R with QFT_kj = exp(2 pi i jk/K)/sqrt(K) and R the bit reversal, for every measurement record."""
    K = 2 ** n_q
    rev = [int(format(j, f"0{n_q}b")[::-1], 2) for j in range(K)]
    qft = np.exp(2j * PI * np.outer(np.arange(K), np.arange(K)) / K) / math.sqrt(K)
    target = qft[:, rev]
    for inverse in (False, True):
        c = B.Circuit(n_q + 1, 1)
        B.qft_swapless(c, list(range(n_q)), inverse, n_q, 0, mode)
        n_meas = B.count_gates(c)["measure"]
        for record in itertools.product((0, 1), repeat=n_meas):
            M = dense(c.ops, n_q + 1, n_q, forced=list(record))
            assert np.abs(M[K:]).max() < TOL
            assert VI.aligned_error(M[:K], target.conj().T if inverse else target) < TOL


@pytest.mark.parametrize("mode", B.CPHASE_MODES)
def test_controlled_phase_order_is_a_convention_and_is_pinned(mode, monkeypatch):
    """diag(1, 1, 1, e^{i lam}) is symmetric in its two qubits. The QFT with the two qubits of every controlled
    phase exchanged is thus the same operator with the same counts and a different gate list. No check against
    the reference can tell the two apart, so the order the generator writes is pinned here: the first qubit of
    a controlled phase is the more significant one, pi / 2^(c - q) from c > q onto q."""
    n_q = 4

    def qft(inverse):
        c = B.Circuit(n_q + 1, 1)
        B.qft_swapless(c, list(range(n_q)), inverse, n_q, 0, mode)
        return c

    plain = {inv: qft(inv) for inv in (False, True)}
    orig = B.controlled_phase
    monkeypatch.setattr(B, "controlled_phase", lambda c, lam, a, b, *rest: orig(c, lam, b, a, *rest))
    swapped = {inv: qft(inv) for inv in (False, True)}
    monkeypatch.undo()
    for inv in (False, True):
        assert plain[inv].ops != swapped[inv].ops
        assert B.count_gates(plain[inv]) == B.count_gates(swapped[inv])
        n_meas = B.count_gates(plain[inv])["measure"]
        for record in itertools.product((0, 1), repeat=n_meas):
            m0 = dense(plain[inv].ops, n_q + 1, n_q, forced=list(record))
            m1 = dense(swapped[inv].ops, n_q + 1, n_q, forced=list(record))
            assert np.abs(m0 - m1).max() < TOL
        # the pinned order, in the gate list and thus in the exported text
        two_qubit = [op for op in plain[inv].ops if op[0] in ("cx", "cz", "ccx")]
        assert len(two_qubit) >= 6
        assert all(op[1][0] > op[1][1] for op in two_qubit)
        assert all(op[1][0] < op[1][1] for op in swapped[inv].ops if op[0] in ("cx", "cz", "ccx"))


@pytest.mark.parametrize("mode", B.CPHASE_MODES)
@pytest.mark.parametrize("n_q", [2, 3, 4])
def test_kinetic_block_is_exp_pi_squared(mode, n_q):
    inst = small((3, 3), n_q, 1)
    d, ref = B.digitization(inst), ref_of(inst)
    c = B.Circuit(inst.n_data + 1, 1)
    B.kinetic_block(c, B.site_register(inst, 2), d.tau, d.dpi, inst.n_data, 0, mode)
    VI._KINETIC_CACHE.clear()
    r = VI.check_kinetic_block(c.ops, 2, ref)
    assert r["max_error"] < TOL and r["ancilla_leak"] < TOL and r["max_outcome_prob_minus_half"] < TOL
    if mode == "measure" and n_q == 4:
        assert r["measurement_records"] == 64
    g = B.count_gates(c)
    assert g["rot"] - math.comb(n_q, 2) == {"measure": 2 * max(0, sum(n_q - k for k in range(3, n_q))),
                                             "toffoli": 2 * max(0, sum(n_q - k for k in range(3, n_q))),
                                             "no_ancilla": 6 * sum(n_q - k for k in range(2, n_q))}[mode]


def test_kinetic_block_without_centering_is_not_the_target():
    """The centering frame matters: the bare block differs from exp(-i tau Pi^2/2)."""
    inst = small((3,), 4, 1)
    d, ref = B.digitization(inst), ref_of(inst)
    c = B.Circuit(5, 1)
    B.kinetic_block(c, [0, 1, 2, 3], d.tau, d.dpi, 4, 0, "toffoli")
    M = dense(c.ops, 5, 4)[:16]
    assert VI.aligned_error(M, ref.kinetic_unitary()) > 1e-2
    cen = ref.centering()
    assert VI.aligned_error(np.conj(cen)[:, None] * M * cen[None, :], ref.kinetic_unitary()) < TOL
    assert np.allclose(np.angle(cen * np.exp(-1j * sum(
        lam * ((np.arange(16) >> q) & 1) for q, lam in enumerate(B.centering_angles(4))))), 0, atol=1e-12)


@pytest.mark.parametrize("dims, n_q", [((2,), 4), ((3,), 3), ((2, 2), 2), ((3, 3), 2), ((4, 3), 4), ((6, 6), 4)])
def test_diagonal_layer_on_every_site_and_link(dims, n_q):
    inst = small(dims, n_q, 1)
    ref = ref_of(inst)
    c = B.build_step_unit(inst, "no_ancilla")
    ops = [op for op, lab in zip(c.ops, c.labels) if lab[0] in ("onsite", "link")]
    r = VI.check_diagonal_layer(ops, ref, with_centering=False)
    assert r["max_error_site"] < TOL and r["max_error_link"] < TOL
    assert r["links"] == len(ref.links()) and r["sites"] == inst.V


@pytest.mark.parametrize("dims, n_q", [((2,), 4), ((3,), 3), ((2, 2), 2), ((3, 2), 2)])
def test_diagonal_layer_on_all_configurations(dims, n_q):
    """The whole layer on every basis configuration of the lattice against the lattice energy."""
    inst = small(dims, n_q, 1)
    ref = ref_of(inst)
    c = B.build_step_unit(inst, "no_ancilla")
    ops = [op for op, lab in zip(c.ops, c.labels) if lab[0] in ("onsite", "link")]
    n = inst.n_data
    psi = np.full(2 ** n, 1.0, dtype=complex)
    VI.run(ops, psi, n)
    got = np.transpose(psi.reshape((inst.K,) * inst.V), axes=list(range(inst.V - 1, -1, -1)))
    assert VI.aligned_error(got, np.exp(-1j * ref.tau * ref.diagonal_energy())) < TOL


# ---------------------------------------------------------------------------------------------------
# Complete circuits on reduced lattices
# ---------------------------------------------------------------------------------------------------

SMALL_CASES = [((1,), 4, 2, 1), ((3,), 4, 3, 1), ((2,), 4, 2, 2), ((3,), 3, 2, 3), ((2, 2), 3, 2, 4),
               ((3,), 2, 3, 0), ((3, 2), 2, 2, 0)]


@pytest.mark.parametrize("dims, n_q, steps, nw", SMALL_CASES)
@pytest.mark.parametrize("mode", B.CPHASE_MODES)
@pytest.mark.parametrize("boundary", B.BOUNDARIES)
def test_complete_circuit_statevector(dims, n_q, steps, nw, mode, boundary):
    inst = small(dims, n_q, steps, nw)
    c = B.build_circuit(inst, mode, boundary)
    r = VI.check_statevector(B.to_qasm(c), ref_of(inst), steps, seed=5,
                             drop_last_centering=(boundary == "readout_dropped"))
    assert r["max_error"] < TOL and r["norm_outside_ancilla_zero"] < TOL
    assert r["max_outcome_prob_minus_half"] < TOL
    assert r["max_error"] < 1e-6 * r["largest_amplitude"]


@pytest.mark.parametrize("dims, n_q, steps, nw, mode", [((3, 3), 2, 2, 0, "measure"), ((2, 2), 4, 2, 2, "measure"),
                                                        ((3, 2), 3, 2, 0, "no_ancilla")])
def test_complete_circuit_statevector_18_qubits(dims, n_q, steps, nw, mode):
    inst = small(dims, n_q, steps, nw)
    c = B.build_circuit(inst, mode, "exact")
    assert c.n_qubits == 18
    r = VI.check_statevector(B.to_qasm(c), ref_of(inst), steps, seed=6)
    assert r["max_error"] < TOL and r["norm_outside_ancilla_zero"] < TOL


def test_final_state_does_not_depend_on_the_measurement_record():
    inst = small((3,), 4, 2, 2)
    text = B.to_qasm(B.build_circuit(inst, "measure", "exact"))
    n, _, ops = VI.parse_qasm(text)
    rng0 = np.random.default_rng(1)
    psi0 = np.zeros(2 ** n, dtype=complex)
    psi0[:2 ** inst.n_data] = rng0.normal(size=2 ** inst.n_data) + 1j * rng0.normal(size=2 ** inst.n_data)
    psi0 /= np.linalg.norm(psi0)
    outs, records = [], set()
    for seed in (1, 2, 3):
        psi = psi0.copy()
        info = VI.run(ops, psi, n, rng=np.random.default_rng(seed))
        records.add(tuple(info["outcomes"]))
        outs.append(psi)
    assert len(records) == 3
    assert np.abs(outs[0] - outs[1]).max() < TOL and np.abs(outs[0] - outs[2]).max() < TOL


def test_half_first_diagonal_layer_gives_second_order_field_probabilities():
    """An identity of the reference, not a check of a circuit. With K the kinetic and V the diagonal layer,
    (K V)^(n-1) K V^(1/2) and the second-order product (V^(1/2) K V^(1/2))^n differ by one last V^(1/2), a
    phase in the field basis. The benchmark circuit with half angles in the diagonal layer of step 1 would thus
    give second-order field probabilities at the same gate count. That variant is not built."""
    ref = ref_of(small((2, 2), 3, 1))
    K, V, n = ref.K, ref.V, 6
    rng = np.random.default_rng(4)
    psi0 = rng.normal(size=(K,) * V) + 1j * rng.normal(size=(K,) * V)
    psi0 /= np.linalg.norm(psi0)
    half = np.exp(-0.5j * ref.tau * ref.diagonal_energy())
    uk = ref.kinetic_unitary()

    def kin(t):
        for x in range(V):
            t = np.moveaxis(np.tensordot(uk, t, axes=([1], [x])), 0, x)
        return t

    second = psi0
    for _ in range(n):
        second = kin(second * half) * half
    half_first = ref.trotter(kin(psi0 * half), n - 1)
    first = ref.trotter(psi0, n)
    assert np.abs(second - half * half_first).max() < 1e-12
    assert np.abs(np.abs(second) ** 2 - np.abs(half_first) ** 2).max() < 1e-13
    # the first-order product of the benchmark is a different distribution
    assert np.abs(np.abs(second) ** 2 - np.abs(first) ** 2).max() > 1e-2 * (np.abs(second) ** 2).max()


def test_workspace_size_changes_depth_only():
    inst1, inst3 = small((3,), 4, 2, 1), small((3,), 4, 2, 3)
    c1, c3 = B.build_circuit(inst1, "measure", "exact"), B.build_circuit(inst3, "measure", "exact")
    g1, g3 = B.count_gates(c1), B.count_gates(c3)
    assert g1 == g3 and (c1.n_qubits, c3.n_qubits) == (13, 15) and B.used_qubits(c3) == 15
    assert B.weighted_depth(c3, 1, 1, 20) < B.weighted_depth(c1, 1, 1, 20)


# ---------------------------------------------------------------------------------------------------
# The benchmark circuits at full size
# ---------------------------------------------------------------------------------------------------

def test_exported_files_equal_a_fresh_export():
    with open(os.path.join(HERE, "manifest.json")) as fh:
        man = json.load(fh)
    names = set()
    for e in man["files"]:
        inst = B.BENCHMARKS[e["instance"]]
        with open(os.path.join(HERE, e["unit_file"])) as fh:
            assert fh.read() == B.to_qasm(B.build_step_unit(inst, e["cphase"]))
        fresh = B.manifest_entry(inst, e["cphase"])
        assert fresh == e
        assert os.path.getsize(os.path.join(HERE, e["unit_file"])) < 5e6
        names.add(e["unit_file"])
    assert names == {"bubble_6x6_nphi16_step.qasm", "bubble_6x6_nphi16_step_toffoli.qasm",
                     "family_8x8_nphi4_step.qasm", "family_8x8_nphi16_step.qasm",
                     "family_8x8_nphi16_step_toffoli.qasm"}


HEADLINE_COUNTS = {"bubble_6x6_nphi16": (4320, 39672, 15876, 911117), "family_8x8_nphi4": (0, 9216, 4672, 194456),
                   "family_8x8_nphi16": (4608, 42368, 16960, 975311)}


def test_committed_files_assemble_to_the_headline_circuit():
    """The one-step files and manifest.json, without the generator, give the headline circuit: the text is the
    text build.py --full writes, and its recount gives the counts and the T total of the README's first table."""
    import hashlib
    import count as C
    with open(os.path.join(HERE, "manifest.json")) as fh:
        man = json.load(fh)
    with open(os.path.join(HERE, "counts.json")) as fh:
        saved = json.load(fh)
    assert len(man["files"]) == 5
    for e in man["files"]:
        inst = B.BENCHMARKS[e["instance"]]
        with open(os.path.join(HERE, e["unit_file"])) as fh:
            unit_text = fh.read()
        text = VI.assemble_from_manifest(e, unit_text, "exact")
        assert text == B.to_qasm(benchmark(e["instance"], e["cphase"], "exact"))
        m = e["full_circuits"]["exact"]
        assert hashlib.sha256(text.encode()).hexdigest() == m["sha256"] and len(text.encode()) == m["bytes"] < 5e6
        assert len(m["first_step_replace"]) == inst.V * inst.n_q
        rc = VI.recount(VI.parse_qasm(text)[2])
        assert (rc["gates"], rc["toffoli"], rc["rot"], rc["t"]) == (m["gates"], m["n_toffoli"], m["n_rot"],
                                                                    m["n_t_fixed"])
        s = saved["instances"][e["instance"]]["variants"][f"{e['cphase']}_exact"]
        assert (rc["gates"], rc["toffoli"], rc["rot"], rc["t"]) == (s["n_gates"], s["n_toffoli"], s["n_rot"],
                                                                    s["n_t_fixed"])
        t_total = C.report_t(rc["toffoli"], rc["rot"], rc["t"],
                             C.t_per_rotation(C.eps_rot_for(rc["rot"], C.EPS_SYN)))
        assert abs(t_total - s["t_total"]) < 1e-6
        if e["cphase"] == "measure":
            tof, rot, t, total = HEADLINE_COUNTS[e["instance"]]
            assert (rc["toffoli"], rc["rot"], rc["t"]) == (tof, rot, t) and abs(t_total - total) < 1
    # a manifest that does not fit the step file is refused
    e = json.loads(json.dumps(man["files"][0]))
    e["full_circuits"]["exact"]["first_step_replace"][3][0] += 1
    with open(os.path.join(HERE, e["unit_file"])) as fh:
        with pytest.raises(ValueError):
            VI.assemble_from_manifest(e, fh.read(), "exact")


def test_manifest_explicit_assembly_is_the_explicit_circuit():
    import hashlib
    with open(os.path.join(HERE, "manifest.json")) as fh:
        man = json.load(fh)
    for e in man["files"]:
        if e["instance"] == "family_8x8_nphi16":
            continue                                   # same generator path as the other two; saves time
        with open(os.path.join(HERE, e["unit_file"])) as fh:
            text = VI.assemble_from_manifest(e, fh.read(), "explicit")
        assert text == B.to_qasm(B.build_circuit(B.BENCHMARKS[e["instance"]], e["cphase"], "explicit"))
        assert hashlib.sha256(text.encode()).hexdigest() == e["full_circuits"]["explicit"]["sha256"]


def test_exported_files_block_by_block():
    """Every one-step file and the two full circuits assembled from it as manifest.json says, the headline
    `exact` one and the `explicit` one, cut into pieces that exhaust the gate list."""
    res = VI.check_exports(HERE, verbose=False)
    assert len(res) == 5 and VI.exports_consistent(res)
    for name, r in res.items():
        inst = B.BENCHMARKS[name.split("_step")[0]]
        assert r["qubits"] == inst.n_data + (30 if inst.n_q >= 3 else 0)
        assert r["derived_matches_manifest"] and r["unit_sha256_matches_manifest"]
        assert r["unit"]["pieces"] == inst.V + 1 and r["unit"]["kinetic_blocks"] == inst.V
        for which in ("exact", "explicit"):
            full = r[f"assembled_{which}"]
            assert r[f"assembled_{which}_matches_manifest"]
            assert full["pieces"] == inst.n_steps * (inst.V + 1) + 1
            assert full["kinetic_blocks"] == inst.n_steps * inst.V
            for part in (r["unit"], full):
                for key in ("max_error_site", "max_error_link", "max_error_kinetic", "max_ancilla_leak",
                            "max_outcome_prob_minus_half", "max_error_last_centering"):
                    assert part[key] < TOL, (name, which, key, part[key])
        tof, rot, t, _ = HEADLINE_COUNTS[name.split("_step")[0]]
        c = r["assembled_exact_counts"]
        assert (c["rot"], c["t"]) == (rot, t) and c["toffoli"] == tof * (2 if name.endswith("_toffoli.qasm") else 1)


@pytest.mark.parametrize("name, mode, boundary", [
    ("bubble_6x6_nphi16", "measure", "exact"), ("bubble_6x6_nphi16", "measure", "readout_dropped"),
    ("bubble_6x6_nphi16", "toffoli", "exact"), ("family_8x8_nphi4", "measure", "exact"),
    ("family_8x8_nphi16", "measure", "exact")])
def test_full_benchmark_circuit_block_by_block(name, mode, boundary):
    """The headline circuits (first centering layer merged into step 1), all steps, from their QASM text."""
    inst = B.BENCHMARKS[name]
    n, n_cl, ops = benchmark_ops(name, mode, boundary)
    assert n == inst.n_data + inst.workspace(mode)
    r = VI.check_circuit_blocks(ops, ref_of(inst), inst.n_steps, first_has_centering=True,
                                last_centering=(boundary != "readout_dropped"))
    assert r["pieces"] == inst.n_steps * (inst.V + 1) + (boundary != "readout_dropped")
    assert r["gates"] == len(ops) == len(benchmark(name, mode, boundary))
    for key in ("max_error_site", "max_error_link", "max_error_kinetic", "max_ancilla_leak",
                "max_outcome_prob_minus_half", "max_error_last_centering"):
        assert r[key] < TOL, (key, r[key])


# ---------------------------------------------------------------------------------------------------
# Counts
# ---------------------------------------------------------------------------------------------------

@pytest.mark.parametrize("n_q, rot, t_exact", [(4, 55, 64), (2, 12, 6)])
def test_counts_per_site_step_are_the_model_counts(n_q, rot, t_exact):
    from estimates import ch08_baryogenesis as M
    from estimates.common import toffoli_t
    sc = M.scalar_counts(n_q, 2, toffoli_t(1, "textbook"))
    assert sum(sc["rot"].values()) == rot and sum(sc["t_exact"].values()) == t_exact
    inst = small((4, 4), n_q, 1, 4)
    u = B.build_step_unit(inst, "measure")
    by = B.count_by_block(u)
    V = inst.V
    assert by["onsite"]["rot"] == sc["rot"]["onsite_polynomial"] * V
    assert by["link"]["rot"] == sc["rot"]["gradient_links"] * V
    assert by["pi2"]["rot"] == sc["rot"]["kinetic_pi2_zz"] * V
    assert by["qft"]["rot"] + by["qft_inv"]["rot"] == sc["rot"]["qft_controlled_phase"] * V
    exact = sum(7 * by[b]["toffoli"] + by[b]["t"] for b in ("qft", "qft_inv"))
    assert exact == sc["t_exact"]["qft_exact"] * V
    assert all(by[b]["toffoli"] == by[b]["t"] == 0 for b in ("onsite", "link", "pi2"))


@pytest.mark.parametrize("name, mode, boundary, tof, rot, t", [
    ("bubble_6x6_nphi16", "measure", "exact", 4320, 39672, 15876),
    ("bubble_6x6_nphi16", "measure", "readout_dropped", 4320, 39600, 15840),
    ("bubble_6x6_nphi16", "toffoli", "exact", 8640, 39672, 15876),
    ("family_8x8_nphi4", "measure", "exact", 0, 9216, 4672),
    ("family_8x8_nphi16", "measure", "exact", 4608, 42368, 16960)])
def test_walked_counts_and_recount_of_the_text(name, mode, boundary, tof, rot, t):
    c = benchmark(name, mode, boundary)
    g = B.count_gates(c)
    assert (g["toffoli"], g["rot"], g["t"]) == (tof, rot, t)
    rc = VI.recount(benchmark_ops(name, mode, boundary)[2])
    assert (rc["toffoli"], rc["rot"], rc["t"], rc["cx"], rc["measure"], rc["conditioned"], rc["gates"]) == (
        g["toffoli"], g["rot"], g["t"], g["cx"], g["measure"], g["conditioned"], len(c))
    by = B.count_by_block(c)
    assert sum(b[k] for b in by.values() for k in ("toffoli", "rot", "t", "clifford", "measure")) == len(c)
    inst = B.BENCHMARKS[name]
    assert by["onsite"]["calls"] == by["pi2"]["calls"] == inst.V * inst.n_steps
    assert by["link"]["calls"] == 2 * inst.V * inst.n_steps
    assert B.used_qubits(c) == c.n_qubits == {"bubble_6x6_nphi16": 174, "family_8x8_nphi4": 128,
                                              "family_8x8_nphi16": 286}[name]


def test_t_totals_against_the_model_and_counts_json():
    import count as C
    model = C.model_values()
    with open(os.path.join(HERE, "counts.json")) as fh:
        saved = json.load(fh)
    expect = {"bubble_6x6_nphi16": (909451.66, 174), "family_8x8_nphi4": (194392.39, 158),
              "family_8x8_nphi16": (972343.21, 286)}
    for name, inst in B.BENCHMARKS.items():
        m = model["instances"][name]
        assert abs(m["t_total"] - expect[name][0]) < 0.01 and m["lq"] == expect[name][1]
        assert abs(m["t_total"] - m["t_total_row"]) < 1e-6
        for vname, (mode, boundary) in (("measure_exact", ("measure", "exact")),
                                        ("measure_readout_dropped", ("measure", "readout_dropped"))):
            w = C.walk(benchmark(name, mode, boundary), inst, with_depth=False)
            s = saved["instances"][name]["variants"][vname]
            for key in ("n_toffoli", "n_rot", "n_t_fixed", "logical_qubits", "n_gates"):
                assert w[key] == s[key]
            assert abs(w["t_total"] - s["t_total"]) < 1e-6
            if boundary == "readout_dropped":
                # the model's accounting: equal to the model by construction of the same counts
                assert abs(w["t_total"] / m["t_total"] - 1.0) < 1e-12
                assert abs(w["c_rot"] - m["c_rot"]) < 1e-12
            else:
                assert 1.0 < w["t_total"] / m["t_total"] < 1.004
    s = saved["instances"]["bubble_6x6_nphi16"]["variants"]
    assert abs(s["measure_exact"]["t_total"] - 911117) < 1
    assert abs(s["toffoli_exact"]["t_total_over_model"] - 1.035) < 1e-3
    assert abs(s["no_ancilla_exact"]["t_total_over_model"] - 1.254) < 1e-3
    assert s["no_ancilla_exact"]["logical_qubits"] == 144
    assert saved["instances"]["family_8x8_nphi4"]["variants"]["measure_exact"]["logical_qubits"] == 128


def test_depth_walkers():
    c = B.Circuit(3, 1)
    c.add("rz", (0,), 0.3)
    c.add("rz", (1,), 0.3)
    assert B.rotation_layers(c) == 1 and B.rotation_layers(c, cap=1) == 2
    c.add("cx", (0, 1))
    c.add("rz", (1,), 0.2)
    c.add("t", (2,))
    c.add("ccx", (0, 1, 2))
    assert B.rotation_layers(c) == 2
    assert B.weighted_depth(c, w_toffoli=1, w_t=1, w_rot=10) == 21
    # a conditioned gate waits for the measured qubit
    c2 = B.Circuit(3, 1)
    c2.add("rz", (2,), 0.3)
    c2.add("measure", (2,), 0)
    c2.add("cz", (0, 1), None, 0)
    c2.add("t", (0,))
    assert B.weighted_depth(c2, 1, 1, 10) == 11
    # and in rotation_layers: the rotation after the conditioned gate is in the layer after the measured one
    c3 = B.Circuit(3, 1)
    c3.add("rz", (2,), 0.3)
    c3.add("measure", (2,), 0)
    c3.add("cz", (0, 1), None, 0)
    c3.add("rz", (0,), 0.2)
    c3.add("rz", (1,), 0.2)
    assert B.rotation_layers(c3) == 2 and B.rotation_layers(c3, cap=1) == 3
    c3.ops[2] = ("cz", (0, 1), None, None)                 # the same gate without the condition does not wait
    assert B.rotation_layers(c3) == 1 and B.rotation_layers(c3, cap=1) == 3
    # the benchmark has such gates, and the walkers read them: 4,320 conditioned CZ in the 6^2 circuit
    g = B.count_gates(benchmark("bubble_6x6_nphi16", "measure", "exact"))
    assert g["measure"] == 4320 and g["conditioned"] == 8640
    with pytest.raises(ValueError):
        B.classify(("rz", (0,), PI / 4, None))
    with pytest.raises(ValueError):
        B.classify(("cp", (0, 1), 0.1, None))


# ---------------------------------------------------------------------------------------------------
# Tests that fail for a wrong circuit
# ---------------------------------------------------------------------------------------------------

def _sv_error(c: B.Circuit, inst: B.Instance, steps: int) -> float:
    return VI.check_statevector(B.to_qasm(c), ref_of(inst), steps, seed=8)["max_error"]


def test_wrong_circuits_miss_the_reference(monkeypatch):
    inst = small((3,), 4, 2, 1)
    good = B.build_circuit(inst, "measure", "exact")
    amp = VI.check_statevector(B.to_qasm(good), ref_of(inst), 2, seed=8)
    assert amp["max_error"] < TOL
    floor = 1e-3 * amp["largest_amplitude"]

    def first(pred):
        return next(i for i, (op, lab) in enumerate(zip(good.ops, good.labels)) if pred(op, lab))

    ops = list(good.ops)
    # a link left out
    cut = [op for op, lab in zip(good.ops, good.labels) if not (lab[0] == "link" and lab[1] == 1 and lab[2] == (0, 1))]
    assert _sv_error(with_ops(good, cut), inst, 2) > floor
    # one Z-string of the on-site polynomial left out (its rz only)
    i = first(lambda op, lab: lab == ("onsite", 1, 2) and op[0] == "rz")
    assert _sv_error(with_ops(good, ops[:i] + ops[i + 1:]), inst, 2) > floor
    # the classically controlled CZ left out
    assert _sv_error(with_ops(good, [op for op in ops if not (op[0] == "cz" and op[3] is not None)]), inst, 2) > floor
    # a T in place of a Tdg in one QFT
    i = first(lambda op, lab: lab[0] == "qft" and op[0] == "tdg")
    assert _sv_error(with_ops(good, ops[:i] + [("t",) + ops[i][1:]] + ops[i + 1:]), inst, 2) > floor
    # one kinetic angle 5 percent off
    i = first(lambda op, lab: lab == ("pi2", 1, 1) and op[0] == "rz")
    assert _sv_error(with_ops(good, ops[:i] + [("rz", ops[i][1], ops[i][2] * 1.05, None)] + ops[i + 1:]), inst, 2) > floor
    # no centering layers at all
    bare = B.Circuit(good.n_qubits, good.n_clbits)
    for _ in range(2):
        bare.extend(B.build_step_unit(inst, "measure"))
    assert _sv_error(bare, inst, 2) > floor
    # QFT and inverse QFT exchanged
    orig = B.qft_swapless
    monkeypatch.setattr(B, "qft_swapless", lambda c, reg, inverse, *a, **k: orig(c, reg, not inverse, *a, **k))
    assert _sv_error(B.build_circuit(inst, "measure", "exact"), inst, 2) > floor
    monkeypatch.setattr(B, "qft_swapless", orig)
    # the cubic term with the opposite sign
    monkeypatch.setattr(B, "potential_u", lambda chi, alpha: 0.5 * chi ** 2 + 0.5 * chi ** 3 + alpha / 8.0 * chi ** 4)
    assert _sv_error(B.build_circuit(inst, "measure", "exact"), inst, 2) > floor
    monkeypatch.undo()
    assert _sv_error(B.build_circuit(inst, "measure", "exact"), inst, 2) < TOL


def test_block_check_catches_single_faults_at_full_size():
    """Faults deep inside the 174-qubit, 20-step circuit: one angle on one site of step 13, one link moved,
    one missing correction, one ancilla left dirty."""
    name = "bubble_6x6_nphi16"
    inst = B.BENCHMARKS[name]
    c = benchmark(name, "measure", "exact")
    ref = ref_of(inst)

    def check(ops):
        return VI.check_circuit_blocks(ops, ref, inst.n_steps, True, True)

    def first(pred):
        return next(i for i, (op, lab) in enumerate(zip(c.ops, c.labels)) if pred(op, lab))

    ops = list(c.ops)
    # one on-site angle on site 29 of step 13
    i = first(lambda op, lab: lab == ("onsite", 13, 29) and op[0] == "rz")
    r = check(ops[:i] + [("rz", ops[i][1], ops[i][2] + 1e-3, None)] + ops[i + 1:])
    assert r["max_error_site"] > 1e-5 and r["max_error_kinetic"] < TOL
    # one link angle in step 17
    i = first(lambda op, lab: lab[0] == "link" and lab[1] == 17 and op[0] == "rz")
    r = check(ops[:i] + [("rz", ops[i][1], -ops[i][2], None)] + ops[i + 1:])
    assert r["max_error_link"] > 1e-5
    # one kinetic angle on site 35 of the last step
    i = first(lambda op, lab: lab == ("pi2", 19, 35) and op[0] == "rz")
    r = check(ops[:i] + [("rz", ops[i][1], ops[i][2] * 1.01, None)] + ops[i + 1:])
    assert r["max_error_kinetic"] > 1e-5 and r["max_error_site"] < TOL
    # one classically controlled CZ left out in step 7
    i = first(lambda op, lab: lab[0] == "qft" and lab[1] == 7 and op[0] == "cz" and op[3] is not None)
    r = check(ops[:i] + ops[i + 1:])
    assert r["max_error_kinetic"] > 1e-3
    # the ancilla not reset after one measurement in step 3. The next Toffoli then loads the complement of
    # the AND, the phase gets the wrong sign, and the later reset cleans the ancilla: a kinetic error, no leak
    i = first(lambda op, lab: lab[0] == "qft_inv" and lab[1] == 3 and op[0] == "x" and op[3] is not None)
    r = check(ops[:i] + ops[i + 1:])
    assert r["max_error_kinetic"] > 1e-3
    # the last reset of a block left out: the ancilla is handed on in |1>
    i = max(k for k, (op, lab) in enumerate(zip(c.ops, c.labels))
            if lab == ("qft", 3, 8) and op[0] == "x" and op[3] is not None)
    r = check(ops[:i] + ops[i + 1:])
    assert r["max_ancilla_leak"] > 1e-3
    # a link retargeted to a site that is not a neighbour
    i = first(lambda op, lab: lab == ("link", 5, (0, 1)))
    j = next(k for k in range(i, len(ops)) if c.labels[k] != ("link", 5, (0, 1)))
    moved = [(op[0], tuple(q + 13 * inst.n_q if inst.n_q <= q < 2 * inst.n_q else q for q in op[1]), op[2], op[3])
             for op in ops[i:j]]
    with pytest.raises(ValueError):
        check(ops[:i] + moved + ops[j:])
    # a kinetic block left out
    i = first(lambda op, lab: lab == ("qft_inv", 11, 4))
    j = next(k for k in range(i, len(ops)) if c.labels[k][2] != 4 or c.labels[k][1] != 11)
    with pytest.raises(ValueError):
        check(ops[:i] + ops[j:])
    # the last centering layer left out while it is expected
    with pytest.raises(ValueError):
        VI.check_circuit_blocks(benchmark_ops(name, "measure", "readout_dropped")[2] + [("h", (0,), None, None)],
                                ref, inst.n_steps, True, False)
    r = VI.check_circuit_blocks(benchmark_ops(name, "measure", "readout_dropped")[2], ref, inst.n_steps, True, True)
    assert r["max_error_last_centering"] > 1e-3


# ---------------------------------------------------------------------------------------------------
# Third parties
# ---------------------------------------------------------------------------------------------------

def test_qasm_loads_in_qiskit():
    qasm3 = pytest.importorskip("qiskit.qasm3")
    with open(os.path.join(HERE, "family_8x8_nphi4_step.qasm")) as fh:
        qc = qasm3.loads(fh.read())
    u = B.build_step_unit(B.BENCHMARKS["family_8x8_nphi4"], "measure")
    g = B.count_gates(u)
    ops = qc.count_ops()
    assert qc.num_qubits == 128 and len(qc.data) == len(u)
    assert ops["rz"] == g["rot"] and ops["cx"] == g["cx"] and ops["t"] + ops["tdg"] == g["t"]
    # a circuit with measurement and classical control, at a reduced size
    inst = small((3,), 4, 1, 2)
    c = B.build_circuit(inst, "measure", "exact")
    qc = qasm3.loads(B.to_qasm(c))
    g = B.count_gates(c)
    ops = qc.count_ops()
    assert (qc.num_qubits, qc.num_clbits) == (14, 2)
    assert ops["ccx"] == g["toffoli"] and ops["measure"] == g["measure"] and ops["if_else"] == g["conditioned"]
    assert ops["rz"] == g["rot"] and ops["t"] + ops["tdg"] == g["t"] and len(qc.data) == len(c)


def test_qiskit_operator_agrees_on_the_unitary_variant():
    """qiskit builds the matrix of the toffoli variant on a two-site ring (8 + 1 qubits)."""
    qasm3 = pytest.importorskip("qiskit.qasm3")
    from qiskit.quantum_info import Operator
    inst = small((2,), 4, 2, 1)
    ref = ref_of(inst)
    qc = qasm3.loads(B.to_qasm(B.build_circuit(inst, "toffoli", "exact")))
    U = Operator(qc).data
    K = inst.K
    assert np.abs(U[K * K:, :K * K]).max() < TOL
    uk = ref.kinetic_unitary()
    # flat system index j_0 + K j_1: site 1 is the left factor of the Kronecker product
    step = np.kron(uk, uk) @ np.diag(np.exp(-1j * ref.tau * ref.diagonal_energy().T.reshape(-1)))
    assert VI.aligned_error(U[:K * K, :K * K], step @ step) < TOL


def test_aer_agrees_on_the_measured_variant():
    """qiskit-aer runs the circuit with mid-circuit measurement and classical control (three-site ring)."""
    qasm3 = pytest.importorskip("qiskit.qasm3")
    aer = pytest.importorskip("qiskit_aer")
    from qiskit import QuantumCircuit
    inst = small((3,), 3, 2, 1)
    ref = ref_of(inst)
    body = qasm3.loads(B.to_qasm(B.build_circuit(inst, "measure", "exact")))
    qc = QuantumCircuit(*body.qregs, *body.cregs)
    angles = [0.3 + 0.37 * q for q in range(inst.n_data)]
    for q in range(inst.n_data):
        qc.h(q)
        qc.p(angles[q], q)
    qc.compose(body, inplace=True)
    qc.save_statevector()
    sv = np.asarray(aer.AerSimulator(method="statevector").run(qc, shots=1, seed_simulator=3).result()
                    .get_statevector(qc))
    nd, K, V = inst.n_data, inst.K, inst.V
    assert np.abs(sv[2 ** nd:]).max() < TOL
    idx = np.arange(2 ** nd)
    psi0 = np.exp(1j * sum(angles[q] * ((idx >> q) & 1) for q in range(nd))) / math.sqrt(2 ** nd)
    rev = list(range(V - 1, -1, -1))
    target = ref.trotter(np.transpose(psi0.reshape((K,) * V), rev), 2)
    assert VI.aligned_error(np.transpose(sv[:2 ** nd].reshape((K,) * V), rev), target) < TOL


def test_offload_statevector_records():
    """Statevector checks too large for this suite, run once on a 32-core workstation and recorded."""
    path = os.path.join(HERE, "statevector_checks.json")
    if not os.path.exists(path):
        pytest.skip("statevector_checks.json is not present")
    with open(path) as fh:
        rec = json.load(fh)
    assert rec["runs"]
    for r in rec["runs"]:
        assert r["max_error"] < TOL and r["norm_outside_ancilla_zero"] < TOL
        assert r["max_outcome_prob_minus_half"] < TOL
        # the recorded run is of the circuit this generator writes today
        inst = small(r["dims"], r["n_q"], r["steps"], r["n_workspace"])
        c = B.build_circuit(inst, r["cphase"], "exact")
        import hashlib
        assert hashlib.sha256(B.to_qasm(c).encode()).hexdigest() == r["qasm_sha256"]
        assert c.n_qubits == r["qubits"] and len(c) == r["gates"]
