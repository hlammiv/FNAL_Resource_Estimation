"""Checks of the Ch. 8 scalar circuits against references that do not use the circuit code.

References (verify_independent.py, which imports nothing from build.py):
  * the lattice energy sum_x h^2 s^2 U(phi_x/s) + (1/2) sum_links (phi_x - phi_y)^2 on every configuration,
  * exp(-i tau Pi^2/2) on a site as a dense K x K matrix from the centered discrete Fourier transform,
  * the products of the two on a random state: first order (K V)^n, second order (V^(1/2) K V^(1/2))^n with
    both half layers written out, and the product of the headline circuit (K V)^(n-1) K V^(1/2),
  * a QASM parser and a numpy simulator with measurement and classical control.
Third parties: the closed forms of arXiv:2210.07985 Eqs. trphi2 and trphi4, qiskit's OpenQASM 3 loader,
qiskit.quantum_info.Operator and the qiskit-aer statevector simulator.

Tolerance: TOL = 1e-9 on every amplitude after removing one global phase. Observed errors are below 1e-13.

Sizes: blocks as dense matrices on 2 to 5 qubits, complete circuits as statevectors on 5 to 18 qubits, and
the three benchmark circuits (174, 128 and 286 qubits, all steps) block by block from their QASM text, both
as the generator writes them and as manifest.json assembles them from the committed one-step files.

The headline circuit (build.HEADLINE, ruling of 2026-12-19) assumes a field-basis readout: half angles in the
diagonal layer of step 1 and no last centering layer. "first_order" with boundary "exact" is the headline of
before that ruling. Both are tested.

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
SECOND, FIRST = "second_order", "first_order"


def ref_of(inst: B.Instance) -> VI.Reference:
    return VI.Reference(inst.dims, inst.n_q, inst.a_mphi, inst.dt_mphi, inst.alpha, inst.lam_over_mphi)


def small(dims, n_q, steps, nw=1, **kw) -> B.Instance:
    return B.Instance("test", tuple(dims), n_q, steps, n_workspace=nw, **kw)


@functools.lru_cache(maxsize=None)
def benchmark(name: str, cphase: str = "measure", boundary: str = "readout_dropped", product: str = SECOND) -> B.Circuit:
    """A full benchmark circuit. The defaults are the headline."""
    return B.build_circuit(B.BENCHMARKS[name], cphase, boundary, product=product)


@functools.lru_cache(maxsize=None)
def benchmark_ops(name: str, cphase: str = "measure", boundary: str = "readout_dropped", product: str = SECOND):
    return VI.parse_qasm(B.to_qasm(benchmark(name, cphase, boundary, product)))


def sv_check(c: B.Circuit, inst: B.Instance, steps: int, boundary: str, product: str, seed: int = 5, **kw) -> dict:
    """Statevector check of a circuit against the reference product its `product` and `boundary` name."""
    return VI.check_statevector(B.to_qasm(c), ref_of(inst), steps, seed=seed,
                                drop_last_centering=(boundary == "readout_dropped"),
                                first_scale=VI.FIRST_SCALE[product], **kw)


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
    # the family row since the ruling of 2026-12-19. family_8x8_nphi4 is kept as the superseded record
    assert (b["family_8x8_nphi8"].V, b["family_8x8_nphi8"].K, b["family_8x8_nphi8"].n_steps) == (
        int(a.v_family.lo), int(a.n_phi_family.lo), int(a.n_trot_family.lo)) == (64, 8, 12)
    for inst in b.values():
        assert inst.a_mphi == float(a.a_mphi.lo) and inst.dt_mphi == float(a.dt.lo)
        assert len(inst.dims) == int(a.lattice_dims.lo)
    assert B.N_ANC_MODEL == int(a.n_anc_2028.lo)
    assert B.EARLY_STEPS == {"bubble_6x6_nphi16": M.model(a, "2028").intermediates["slope_early_steps"]}


def test_headline_is_the_second_order_field_basis_form():
    """Ruling of 2026-12-19. The headline is build_circuit with its defaults: measured uncompute, half angles
    in the diagonal layer of step 1, no last centering layer. The files that name a headline name this one."""
    import inspect
    import count as C
    assert B.HEADLINE == dict(cphase="measure", boundary="readout_dropped", product="second_order")
    sig = inspect.signature(B.build_circuit)
    assert {k: sig.parameters[k].default for k in B.HEADLINE} == B.HEADLINE
    assert B.ASSEMBLIES["headline"] == dict(product="second_order", boundary="readout_dropped")
    assert B.ASSEMBLIES["exact"] == dict(product="first_order", boundary="exact")
    assert {k: C.VARIANTS[C.HEADLINE][k] for k in B.HEADLINE} == B.HEADLINE
    assert VI.FIRST_SCALE == {"first_order": B.first_step_scale("first_order"),
                              "second_order": B.first_step_scale("second_order")} == {"first_order": 1.0,
                                                                                      "second_order": 0.5}
    inst = small((3,), 3, 2)
    assert B.build_circuit(inst).ops == B.build_circuit(inst, "measure", "readout_dropped", None, "second_order").ops
    with pytest.raises(ValueError):
        B.build_circuit(inst, product="third_order")
    with open(os.path.join(HERE, "manifest.json")) as fh:
        man = json.load(fh)
    assert {k: man["headline"][k] for k in B.HEADLINE} == B.HEADLINE and "field basis" in man["headline"]["assumption"]
    for e in man["files"]:
        h = e["full_circuits"]["headline"]
        assert (h["product"], h["boundary"], h["first_step_scale"]) == ("second_order", "readout_dropped", 0.5)
        assert h["prologue"] == [] and h["epilogue"] == []
        x = e["full_circuits"]["exact"]
        assert (x["product"], x["boundary"], x["first_step_scale"]) == ("first_order", "exact", 1.0)
    with open(os.path.join(HERE, "counts.json")) as fh:
        saved = json.load(fh)
    assert saved["headline"]["variant"] == C.HEADLINE == "measure_second_order_readout_dropped"
    assert "field basis" in saved["headline"]["assumption"]


@pytest.mark.parametrize("n_q", [2, 3, 4])
def test_first_step_angles(n_q):
    """Step 1 of the second-order form: every angle of the diagonal layer is half the angle of the other steps.
    The first centering layer is then added in full to the weight-1 on-site angles. The kinetic layer of step 1
    and all later steps are the repeated unit."""
    inst = small((3, 2), n_q, 3, 2)
    strings = B.onsite_strings(inst)
    lam = B.centering_angles(n_q)
    half = B.first_step_strings(inst, strings, SECOND, "readout_dropped")
    full = B.first_step_strings(inst, strings, FIRST, "readout_dropped")
    bare = B.first_step_strings(inst, strings, SECOND, "explicit")
    for S, angle in strings.items():
        cen = lam[S.bit_length() - 1] if bin(S).count("1") == 1 else 0.0
        assert abs(half[S] - (0.5 * angle + cen)) < 1e-15
        assert abs(full[S] - (angle + cen)) < 1e-15
        assert abs(bare[S] - 0.5 * angle) < 1e-15
        if cen:
            assert abs(half[S] - 0.5 * (angle + cen)) > 1e-3        # the centering phase is not halved
    unit = B.build_step_unit(inst, "measure")
    n = len(unit)
    for boundary in ("readout_dropped", "exact"):
        c = B.build_circuit(inst, "measure", boundary, product=SECOND)
        f = B.build_circuit(inst, "measure", boundary, product=FIRST)
        assert len(c) == len(f) and (len(c) == 3 * n) == (boundary == "readout_dropped")
        assert c.ops[n:3 * n] == unit.ops * 2 == f.ops[n:3 * n] and c.ops[3 * n:] == f.ops[3 * n:]
        changed = 0
        for u, g, lab in zip(unit.ops, c.ops[:n], c.labels[:n]):
            if lab[0] in ("onsite", "link") and u[0] == "rz":
                changed += 1
                assert g[0] == "rz" and g[1] == u[1]
                if lab[0] == "link":
                    assert g[2] == 0.5 * u[2]
            else:
                assert g == u                                        # CNOTs and the whole kinetic layer
        assert changed == inst.V * len(strings) + len(B.links(inst.dims)) * n_q * n_q
    assert B.count_gates(B.build_circuit(inst)) == B.count_gates(B.build_circuit(inst, product=FIRST))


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
@pytest.mark.parametrize("product", B.PRODUCTS)
def test_complete_circuit_statevector(dims, n_q, steps, nw, mode, boundary, product):
    """Every amplitude of the whole circuit against the reference operator: (K V)^n for first order and
    (K V)^(n-1) K V^(1/2) for the second-order form, with and without the last centering layer."""
    inst = small(dims, n_q, steps, nw)
    c = B.build_circuit(inst, mode, boundary, product=product)
    r = sv_check(c, inst, steps, boundary, product)
    assert r["max_error"] < TOL and r["norm_outside_ancilla_zero"] < TOL
    assert r["max_outcome_prob_minus_half"] < TOL
    assert r["max_error"] < 1e-6 * r["largest_amplitude"]
    # the same circuit is not the other product
    other = FIRST if product == SECOND else SECOND
    assert sv_check(c, inst, steps, boundary, other)["max_error"] > 1e-3 * r["largest_amplitude"]


@pytest.mark.parametrize("dims, n_q, steps, nw, mode", [((3, 3), 2, 2, 0, "measure"), ((2, 2), 4, 2, 2, "measure"),
                                                        ((3, 2), 3, 2, 0, "no_ancilla")])
@pytest.mark.parametrize("boundary, product", [("readout_dropped", SECOND), ("exact", FIRST)])
def test_complete_circuit_statevector_18_qubits(dims, n_q, steps, nw, mode, boundary, product):
    """The headline form and the first-order circuit of before 2026-12-19."""
    inst = small(dims, n_q, steps, nw)
    c = B.build_circuit(inst, mode, boundary, product=product)
    assert c.n_qubits == 18
    r = sv_check(c, inst, steps, boundary, product, seed=6)
    assert r["max_error"] < TOL and r["norm_outside_ancilla_zero"] < TOL


HEADLINE_CASES = [((3,), 4, 4, 1), ((2,), 4, 3, 2), ((2, 2), 3, 3, 4), ((3,), 2, 5, 0), ((3, 2), 2, 3, 0),
                  ((2, 2), 4, 2, 2)]


@pytest.mark.parametrize("dims, n_q, steps, nw", HEADLINE_CASES)
@pytest.mark.parametrize("mode", ["measure", "toffoli"])
def test_headline_circuit_has_second_order_field_probabilities(dims, n_q, steps, nw, mode):
    """The headline circuit, run as a statevector, against a true second-order product: the reference applies
    (V^(1/2) K V^(1/2))^n with both half layers of every step. The field-basis probabilities agree to rounding.
    They differ from those of the first-order product, and the first-order circuit does not have them."""
    inst = small(dims, n_q, steps, nw)
    r = sv_check(B.build_circuit(inst, mode), inst, steps, "readout_dropped", SECOND, seed=9, probabilities=True)
    assert r["max_error"] < TOL
    assert r["max_probability_error_vs_strang"] < 1e-13
    assert r["max_probability_error_vs_strang"] < 1e-9 * r["largest_probability"]
    assert r["max_probability_difference_from_first_order"] > 1e-2 * r["largest_probability"]
    assert r["total_variation_from_first_order"] > 1e-2 > 1e-10 > r["total_variation_from_strang"]
    # with the last centering layer kept the probabilities are the same: that layer is diagonal
    r = sv_check(B.build_circuit(inst, mode, "exact"), inst, steps, "exact", SECOND, seed=9, probabilities=True)
    assert r["max_error"] < TOL and r["max_probability_error_vs_strang"] < 1e-13
    # the first-order circuits, with and without the last centering layer
    for boundary in ("exact", "readout_dropped"):
        r = sv_check(B.build_circuit(inst, mode, boundary, product=FIRST), inst, steps, boundary, FIRST, seed=9,
                     probabilities=True)
        assert r["max_error"] < TOL and r["max_probability_difference_from_first_order"] < 1e-13
        assert r["max_probability_error_vs_strang"] > 1e-2 * r["largest_probability"]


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
    phase in the field basis. The circuit of this form is the headline since 2026-12-19, and
    test_headline_circuit_has_second_order_field_probabilities checks the circuit."""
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
    # the two entry points of the reference used by the circuit checks
    assert np.abs(ref.strang(psi0, n) - second).max() < 1e-13
    assert np.abs(ref.trotter(psi0, n, 0.5) - half_first).max() < 1e-13
    assert np.abs(ref.trotter(psi0, n, 1.0) - first).max() == 0.0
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
                     "family_8x8_nphi16_step_toffoli.qasm", "family_8x8_nphi8_step.qasm",
                     "family_8x8_nphi8_step_toffoli.qasm"}


# (Toffoli, rotations, T gates, T total) of the measured circuits; T total at 4 T per AND (ruling 2026-12-20)
HEADLINE_COUNTS = {"bubble_6x6_nphi16": (4320, 39600, 15840, 896492), "family_8x8_nphi4": (0, 9216, 4608, 194392),
                   "family_8x8_nphi16": (4608, 42240, 16896, 958519),
                   "family_8x8_nphi8": (1536, 21504, 10752, 474841)}
# first order with the last centering layer, the headline until the ruling of 2026-12-19
FIRST_ORDER_EXACT_COUNTS = {"bubble_6x6_nphi16": (4320, 39672, 15876, 898157),
                            "family_8x8_nphi4": (0, 9216, 4672, 194456),
                            "family_8x8_nphi16": (4608, 42368, 16960, 961487),
                            "family_8x8_nphi8": (1536, 21568, 10816, 476321)}
ASSEMBLY_COUNTS = {"headline": HEADLINE_COUNTS, "exact": FIRST_ORDER_EXACT_COUNTS}
ASSEMBLY_VARIANT = {"headline": "{}_second_order_readout_dropped", "exact": "{}_exact", "explicit": "{}_explicit"}


def _diagonal_rotations_per_step(inst: B.Instance) -> int:
    return inst.V * len(B.onsite_strings(inst)) + len(B.links(inst.dims)) * inst.n_q ** 2


@pytest.mark.parametrize("which", ["headline", "exact"])
def test_committed_files_assemble_to_the_full_circuits(which):
    """The one-step files and manifest.json, without the generator, give the full circuits. `headline` is the
    text build.py --full writes, and its recount gives the counts and the T total of the README's first table.
    `exact` is the first-order circuit with the last centering layer, with the counts it had as the headline
    of before 2026-12-19."""
    import hashlib
    import count as C
    with open(os.path.join(HERE, "manifest.json")) as fh:
        man = json.load(fh)
    with open(os.path.join(HERE, "counts.json")) as fh:
        saved = json.load(fh)
    assert len(man["files"]) == 7
    spec = B.ASSEMBLIES[which]
    for e in man["files"]:
        inst = B.BENCHMARKS[e["instance"]]
        with open(os.path.join(HERE, e["unit_file"])) as fh:
            unit_text = fh.read()
        text = VI.assemble_from_manifest(e, unit_text, which)
        assert text == B.to_qasm(benchmark(e["instance"], e["cphase"], spec["boundary"], spec["product"]))
        assert text == B.assemble(unit_text, e["repetitions"], e["full_circuits"][which])
        m = e["full_circuits"][which]
        assert hashlib.sha256(text.encode()).hexdigest() == m["sha256"] and len(text.encode()) == m["bytes"] < 5e6
        if which == "headline":
            # every rotation of the diagonal layer of step 1 is replaced, and nothing follows the last step
            assert len(m["first_step_replace"]) == _diagonal_rotations_per_step(inst) == {
                "bubble_6x6_nphi16": 1692, "family_8x8_nphi4": 704, "family_8x8_nphi16": 3008,
                "family_8x8_nphi8": 1600}[inst.name]
            assert m["epilogue"] == [] and m["prologue"] == []
            assert len(text.splitlines()) == 3 + bool(e["classical_bits"]) + e["repetitions"] * e["unit_gates"]
        else:
            assert len(m["first_step_replace"]) == inst.V * inst.n_q
            assert m["epilogue"] == e["epilogue"] and m["prologue"] == []
        assert all(old.startswith("rz(") and new.startswith("rz(") and old.split(")")[1] == new.split(")")[1]
                   for _, old, new in m["first_step_replace"])
        rc = VI.recount(VI.parse_qasm(text)[2])
        assert (rc["gates"], rc["toffoli"], rc["rot"], rc["t"]) == (m["gates"], m["n_toffoli"], m["n_rot"],
                                                                    m["n_t_fixed"])
        s = saved["instances"][e["instance"]]["variants"][ASSEMBLY_VARIANT[which].format(e["cphase"])]
        assert (rc["gates"], rc["toffoli"], rc["rot"], rc["t"]) == (s["n_gates"], s["n_toffoli"], s["n_rot"],
                                                                    s["n_t_fixed"])
        assert (s["product"], s["boundary"]) == (spec["product"], spec["boundary"])
        t_total = C.report_t(rc["toffoli"], rc["rot"], rc["t"],
                             C.t_per_rotation(C.eps_rot_for(rc["rot"], C.EPS_SYN)))
        assert abs(t_total - s["t_total"]) < 1e-6
        tof, rot, t, total = ASSEMBLY_COUNTS[which][e["instance"]]
        assert (rc["rot"], rc["t"]) == (rot, t) and rc["toffoli"] == tof * (2 if e["cphase"] == "toffoli" else 1)
        if e["cphase"] == "measure":
            assert abs(t_total - total) < 1
    # a manifest that does not fit the step file is refused, by the checker and by the generator
    e = json.loads(json.dumps(man["files"][0]))
    e["full_circuits"][which]["first_step_replace"][3][0] += 1
    with open(os.path.join(HERE, e["unit_file"])) as fh:
        unit_text = fh.read()
    with pytest.raises(ValueError):
        VI.assemble_from_manifest(e, unit_text, which)
    with pytest.raises(ValueError):
        B.assemble(unit_text, e["repetitions"], e["full_circuits"][which])


def test_early_time_circuit_is_the_headline_assembly_with_ten_steps():
    """The early-time circuit of the slope measurement is the first 10 steps of the headline circuit: the same
    step 1, nine copies of the step, nothing after."""
    import hashlib
    with open(os.path.join(HERE, "manifest.json")) as fh:
        man = json.load(fh)
    with open(os.path.join(HERE, "counts.json")) as fh:
        saved = json.load(fh)["instances"]["bubble_6x6_nphi16"]["early_time_circuit"]
    seen = 0
    for e in man["files"]:
        early = e["full_circuits"]["headline"].get("early_time")
        if e["instance"] != "bubble_6x6_nphi16":
            assert early is None
            continue
        seen += 1
        inst = B.BENCHMARKS[e["instance"]]
        with open(os.path.join(HERE, e["unit_file"])) as fh:
            text = VI.assemble_from_manifest(e, fh.read(), "headline", early["repetitions"])
        c = B.build_circuit(inst, e["cphase"], n_steps=10)
        assert early["repetitions"] == 10 and text == B.to_qasm(c)
        assert hashlib.sha256(text.encode()).hexdigest() == early["sha256"]
        full = benchmark(e["instance"], e["cphase"])
        assert c.ops == full.ops[:len(c)] and 2 * len(c) == len(full)
        g = B.count_gates(c)
        s = saved[ASSEMBLY_VARIANT["headline"].format(e["cphase"])]
        assert (g["toffoli"], g["rot"], g["t"]) == (early["n_toffoli"], early["n_rot"], early["n_t_fixed"]) == (
            s["n_toffoli"], s["n_rot"], s["n_t_fixed"])
        r = VI.check_circuit_blocks(VI.parse_qasm(text)[2], ref_of(inst), 10, True, False, first_scale=0.5)
        assert r["pieces"] == 10 * (inst.V + 1) and max(r[k] for k in r if k.startswith("max_")) < TOL
    assert seen == 2
    assert abs(saved["measure_second_order_readout_dropped"]["t_total"] - saved["model_t_total"]) < 1e-6
    assert abs(saved["measure_exact"]["t_total"] - 438485) < 1
    assert abs(saved["campaign_seconds"]["circuit"] - saved["campaign_seconds"]["model"]) < 1e-6


def test_generator_refuses_a_manifest_that_does_not_assemble(monkeypatch):
    """manifest_entry raises when an assembly would not give the text of the generator's own full circuit."""
    inst = small((3, 2), 3, 3, 2)
    entry = B.manifest_entry(inst, "measure")
    unit_text = B.to_qasm(B.build_step_unit(inst, "measure"))
    for which, spec in B.ASSEMBLIES.items():
        assert B.assemble(unit_text, 3, entry["full_circuits"][which]) == B.to_qasm(
            B.build_circuit(inst, "measure", spec["boundary"], product=spec["product"]))
    # a full circuit whose second step is not the unit
    orig = B._emit_step
    monkeypatch.setattr(B, "_emit_step", lambda c, i, d, st, cp, step, scale=1.0: orig(
        c, i, d, st, cp, step, 0.5 if step == 1 else scale))
    with pytest.raises(ValueError):
        B.manifest_entry(inst, "measure")
    monkeypatch.undo()
    # a record that names other lines than the full circuit has
    orig_rep = B.first_step_replacements
    monkeypatch.setattr(B, "first_step_replacements", lambda *a: [[i, old, old] for i, old, new in orig_rep(*a)])
    with pytest.raises(ValueError):
        B.manifest_entry(inst, "measure")
    monkeypatch.undo()
    # a step 1 that differs from the unit in a gate, not in an angle
    orig_strings = B.first_step_strings
    monkeypatch.setattr(B, "first_step_strings", lambda i, st, p, b: {
        S: (PI / 4 if S == 1 else a) for S, a in orig_strings(i, st, p, b).items()})
    with pytest.raises(ValueError):
        B.manifest_entry(inst, "measure")
    monkeypatch.undo()
    assert B.manifest_entry(inst, "measure") == entry


def test_manifest_explicit_assembly_is_the_explicit_circuit():
    import hashlib
    with open(os.path.join(HERE, "manifest.json")) as fh:
        man = json.load(fh)
    for e in man["files"]:
        if e["instance"] == "family_8x8_nphi16":
            continue                                   # same generator path as the other two; saves time
        with open(os.path.join(HERE, e["unit_file"])) as fh:
            text = VI.assemble_from_manifest(e, fh.read(), "explicit")
        assert text == B.to_qasm(B.build_circuit(B.BENCHMARKS[e["instance"]], e["cphase"], "explicit", product=FIRST))
        assert hashlib.sha256(text.encode()).hexdigest() == e["full_circuits"]["explicit"]["sha256"]
        assert e["full_circuits"]["explicit"]["prologue"] == e["prologue"]
        assert e["full_circuits"]["explicit"]["epilogue"] == e["epilogue"]


def test_exported_files_block_by_block():
    """Every one-step file and the full circuits assembled from it as manifest.json says, the `headline`, the
    `exact` and the `explicit` one, cut into pieces that exhaust the gate list. The first diagonal layer of the
    headline is checked against half the lattice energy."""
    res = VI.check_exports(HERE, verbose=False)
    assert len(res) == 7 and VI.exports_consistent(res)
    for name, r in res.items():
        inst = B.BENCHMARKS[name.split("_step")[0]]
        assert r["qubits"] == inst.n_data + (30 if inst.n_q >= 3 else 0)
        assert r["derived_matches_manifest"] and r["unit_sha256_matches_manifest"]
        assert r["unit"]["pieces"] == inst.V + 1 and r["unit"]["kinetic_blocks"] == inst.V
        assert r["assemblies"] == ["headline", "exact", "explicit"]
        for which in r["assemblies"]:
            full = r[f"assembled_{which}"]
            assert r[f"assembled_{which}_matches_manifest"]
            assert full["pieces"] == inst.n_steps * (inst.V + 1) + (which != "headline")
            assert full["kinetic_blocks"] == inst.n_steps * inst.V
            for part in (r["unit"], full):
                for key in ("max_error_site", "max_error_link", "max_error_kinetic", "max_ancilla_leak",
                            "max_outcome_prob_minus_half", "max_error_last_centering"):
                    assert part[key] < TOL, (name, which, key, part[key])
        for which, table in ASSEMBLY_COUNTS.items():
            tof, rot, t, _ = table[name.split("_step")[0]]
            c = r[f"assembled_{which}_counts"]
            assert (c["rot"], c["t"]) == (rot, t)
            assert c["toffoli"] == tof * (2 if name.endswith("_toffoli.qasm") else 1)
        if inst.name == "bubble_6x6_nphi16":
            assert r["assembled_headline_early_time_matches_manifest"]
            assert r["assembled_headline_early_time"]["pieces"] == 10 * (inst.V + 1)


@pytest.mark.parametrize("name, mode, boundary, product", [
    ("bubble_6x6_nphi16", "measure", "readout_dropped", SECOND), ("bubble_6x6_nphi16", "toffoli", "readout_dropped", SECOND),
    ("bubble_6x6_nphi16", "measure", "exact", SECOND), ("bubble_6x6_nphi16", "no_ancilla", "readout_dropped", SECOND),
    ("family_8x8_nphi4", "measure", "readout_dropped", SECOND), ("family_8x8_nphi16", "measure", "readout_dropped", SECOND),
    ("family_8x8_nphi16", "toffoli", "readout_dropped", SECOND),
    ("family_8x8_nphi8", "measure", "readout_dropped", SECOND), ("family_8x8_nphi8", "toffoli", "readout_dropped", SECOND),
    ("bubble_6x6_nphi16", "measure", "exact", FIRST), ("bubble_6x6_nphi16", "measure", "readout_dropped", FIRST),
    ("bubble_6x6_nphi16", "toffoli", "exact", FIRST), ("family_8x8_nphi4", "measure", "exact", FIRST),
    ("family_8x8_nphi16", "measure", "exact", FIRST), ("family_8x8_nphi8", "measure", "exact", FIRST)])
def test_full_benchmark_circuit_block_by_block(name, mode, boundary, product):
    """The full circuits as the generator writes them, all steps, from their QASM text: the headline of the
    three instances and its variants, and the first-order circuits of before 2026-12-19."""
    inst = B.BENCHMARKS[name]
    n, n_cl, ops = benchmark_ops(name, mode, boundary, product)
    assert n == inst.n_data + inst.workspace(mode)
    last = boundary != "readout_dropped"
    scale = VI.FIRST_SCALE[product]
    r = VI.check_circuit_blocks(ops, ref_of(inst), inst.n_steps, first_has_centering=True, last_centering=last,
                                first_scale=scale)
    assert r["pieces"] == inst.n_steps * (inst.V + 1) + last
    assert r["gates"] == len(ops) == len(benchmark(name, mode, boundary, product))
    for key in ("max_error_site", "max_error_link", "max_error_kinetic", "max_ancilla_leak",
                "max_outcome_prob_minus_half", "max_error_last_centering"):
        assert r[key] < TOL, (key, r[key])
    # read as the other product, the first diagonal layer is off
    r = VI.check_circuit_blocks(ops, ref_of(inst), inst.n_steps, first_has_centering=True, last_centering=last,
                                first_scale=1.5 - scale)
    assert r["max_error_site"] > 1e-3 and r["max_error_link"] > 1e-3 and r["max_error_kinetic"] < TOL


# ---------------------------------------------------------------------------------------------------
# Counts
# ---------------------------------------------------------------------------------------------------

@pytest.mark.parametrize("n_q, rot, t_exact", [(4, 55, 46), (2, 12, 6)])
def test_counts_per_site_step_are_the_model_counts(n_q, rot, t_exact):
    from estimates import ch08_baryogenesis as M
    from estimates.common import toffoli_t
    sc = M.scalar_counts(n_q, 2, toffoli_t(1, "and"))
    assert sum(sc["rot"].values()) == rot and sum(sc["t_exact"].values()) == t_exact
    inst = small((4, 4), n_q, 1, 4)
    u = B.build_step_unit(inst, "measure")
    by = B.count_by_block(u)
    V = inst.V
    assert by["onsite"]["rot"] == sc["rot"]["onsite_polynomial"] * V
    assert by["link"]["rot"] == sc["rot"]["gradient_links"] * V
    assert by["pi2"]["rot"] == sc["rot"]["kinetic_pi2_zz"] * V
    assert by["qft"]["rot"] + by["qft_inv"]["rot"] == sc["rot"]["qft_controlled_phase"] * V
    exact = sum(4 * by[b]["toffoli"] + by[b]["t"] for b in ("qft", "qft_inv"))
    assert exact == sc["t_exact"]["qft_exact"] * V
    assert all(by[b]["toffoli"] == by[b]["t"] == 0 for b in ("onsite", "link", "pi2"))


@pytest.mark.parametrize("name, mode, boundary, product, tof, rot, t", [
    ("bubble_6x6_nphi16", "measure", "readout_dropped", SECOND, 4320, 39600, 15840),
    ("bubble_6x6_nphi16", "toffoli", "readout_dropped", SECOND, 8640, 39600, 15840),
    ("bubble_6x6_nphi16", "measure", "exact", SECOND, 4320, 39672, 15876),
    ("family_8x8_nphi4", "measure", "readout_dropped", SECOND, 0, 9216, 4608),
    ("family_8x8_nphi16", "measure", "readout_dropped", SECOND, 4608, 42240, 16896),
    ("family_8x8_nphi16", "toffoli", "readout_dropped", SECOND, 9216, 42240, 16896),
    ("family_8x8_nphi8", "measure", "readout_dropped", SECOND, 1536, 21504, 10752),
    ("family_8x8_nphi8", "toffoli", "readout_dropped", SECOND, 3072, 21504, 10752),
    ("bubble_6x6_nphi16", "measure", "exact", FIRST, 4320, 39672, 15876),
    ("bubble_6x6_nphi16", "measure", "readout_dropped", FIRST, 4320, 39600, 15840),
    ("bubble_6x6_nphi16", "toffoli", "exact", FIRST, 8640, 39672, 15876),
    ("family_8x8_nphi4", "measure", "exact", FIRST, 0, 9216, 4672),
    ("family_8x8_nphi16", "measure", "exact", FIRST, 4608, 42368, 16960),
    ("family_8x8_nphi8", "measure", "exact", FIRST, 1536, 21568, 10816)])
def test_walked_counts_and_recount_of_the_text(name, mode, boundary, product, tof, rot, t):
    c = benchmark(name, mode, boundary, product)
    g = B.count_gates(c)
    assert (g["toffoli"], g["rot"], g["t"]) == (tof, rot, t)
    # the half angles of step 1 change no gate kind: gate for gate the counts of the first-order circuit
    assert g == B.count_gates(benchmark(name, mode, boundary, FIRST))
    assert B.count_by_block(c) == B.count_by_block(benchmark(name, mode, boundary, FIRST))
    rc = VI.recount(benchmark_ops(name, mode, boundary, product)[2])
    assert (rc["toffoli"], rc["rot"], rc["t"], rc["cx"], rc["measure"], rc["conditioned"], rc["gates"]) == (
        g["toffoli"], g["rot"], g["t"], g["cx"], g["measure"], g["conditioned"], len(c))
    by = B.count_by_block(c)
    assert sum(b[k] for b in by.values() for k in ("toffoli", "rot", "t", "clifford", "measure")) == len(c)
    inst = B.BENCHMARKS[name]
    assert by["onsite"]["calls"] == by["pi2"]["calls"] == inst.V * inst.n_steps
    assert by["link"]["calls"] == 2 * inst.V * inst.n_steps
    assert B.used_qubits(c) == c.n_qubits == {"bubble_6x6_nphi16": 174, "family_8x8_nphi4": 128,
                                              "family_8x8_nphi16": 286, "family_8x8_nphi8": 222}[name]


def test_t_totals_against_the_model_and_counts_json():
    import count as C
    model = C.model_values()
    with open(os.path.join(HERE, "counts.json")) as fh:
        saved = json.load(fh)
    expect = {"bubble_6x6_nphi16": (896491.66, 174), "family_8x8_nphi4": (194392.39, 158),   # 4 T per AND (2026-12-20)
              "family_8x8_nphi16": (958519.21, 286), "family_8x8_nphi8": (474840.88, 222)}
    for name, inst in B.BENCHMARKS.items():
        m = model["instances"][name]
        assert abs(m["t_total"] - expect[name][0]) < 0.01 and m["lq"] == expect[name][1]
        assert abs(m["t_total"] - m["t_total_row"]) < 1e-6
        for vname in (C.HEADLINE, "measure_exact", "measure_readout_dropped", "measure_second_order_exact"):
            v = C.VARIANTS[vname]
            w = C.walk(benchmark(name, v["cphase"], v["boundary"], v["product"]), inst, with_depth=False)
            s = saved["instances"][name]["variants"][vname]
            assert (s["cphase"], s["boundary"], s["product"]) == (v["cphase"], v["boundary"], v["product"])
            for key in ("n_toffoli", "n_rot", "n_t_fixed", "logical_qubits", "n_gates"):
                assert w[key] == s[key]
            assert abs(w["t_total"] - s["t_total"]) < 1e-6
            if v["boundary"] == "readout_dropped":
                # no last centering layer: equal to the model by construction of the same counts
                assert abs(w["t_total"] / m["t_total"] - 1.0) < 1e-12
                assert abs(w["c_rot"] - m["c_rot"]) < 1e-12
            else:
                assert 1.0 < w["t_total"] / m["t_total"] < 1.004
        # the headline equals the model on every line item, but for the qubits of the superseded N_phi = 4 row
        head = saved["instances"][name]["variants"][C.HEADLINE]
        assert head["line_items_differing_from_model"] == (["logical qubits"] if name == "family_8x8_nphi4" else [])
        fresh = C.line_items(C.walk(benchmark(name), inst, with_depth=False), m)
        for row, old in zip(fresh, head["line_items"]):
            assert row["item"] == old["item"] and row["model"] == old["model"]
            assert abs(row["circuit"] - old["circuit"]) <= 1e-12 * max(1.0, abs(old["circuit"]))
            if row["model"] is not None and row["item"] != "logical qubits":
                assert abs(row["circuit"] - row["model"]) <= 1e-12 * max(1.0, abs(row["model"])), row
        old_head = saved["instances"][name]["variants"]["measure_exact"]
        # the last centering layer is rotations at N_phi = 16, T gates at N_phi = 4 and both at N_phi = 8
        assert any(item.startswith("last centering layer") for item in old_head["line_items_differing_from_model"])
    s = saved["instances"]["bubble_6x6_nphi16"]["variants"]
    assert abs(s[C.HEADLINE]["t_total"] - 896492) < 1 and abs(s["measure_exact"]["t_total"] - 898157) < 1
    assert abs(s["measure_second_order_exact"]["t_total"] - 898157) < 1
    assert abs(s["toffoli_second_order_readout_dropped"]["t_total"] - 913772) < 1
    assert abs(s["toffoli_second_order_readout_dropped"]["t_total_over_model"] - 1.019) < 1e-3
    assert abs(s["toffoli_exact"]["t_total_over_model"] - 1.021) < 1e-3
    assert abs(s["no_ancilla_exact"]["t_total_over_model"] - 1.272) < 1e-3
    assert abs(s["no_ancilla_second_order_readout_dropped"]["t_total_over_model"] - 1.270) < 1e-3
    assert s["no_ancilla_exact"]["logical_qubits"] == 144
    assert saved["instances"]["family_8x8_nphi4"]["variants"][C.HEADLINE]["logical_qubits"] == 128
    # the family row at N_phi = 8 equals the model on every line item, qubits included (222 = 192 + 30, by allocation)
    s8 = saved["instances"]["family_8x8_nphi8"]["variants"]
    assert s8[C.HEADLINE]["logical_qubits"] == 222 and s8[C.HEADLINE]["data_qubits"] == 192
    assert abs(s8[C.HEADLINE]["t_total"] - 474840.88) < 0.01 and abs(s8["measure_exact"]["t_total"] - 476320.98) < 0.01
    assert s8["no_ancilla_second_order_readout_dropped"]["logical_qubits"] == 192


def test_workspace_and_t_depth_of_the_headline():
    """Ruling of 2026-12-19, item R3. The 30 workspace qubits are the AND ancillas of the Fourier transform.
    The 6^2 circuit needs 145 qubits at the minimum and has 180 with one ancilla per site, and the T total does
    not depend on the choice. The T-depths of counts.json are those of the circuit the generator writes."""
    import count as C
    with open(os.path.join(HERE, "counts.json")) as fh:
        saved = json.load(fh)["instances"]["bubble_6x6_nphi16"]
    inst = B.BENCHMARKS["bubble_6x6_nphi16"]
    sweep = saved["workspace_sweep"]
    assert [sweep[k]["logical_qubits"] for k in ("1", "10", "30", "36")] == [145, 154, 174, 180]
    assert len({round(sweep[k]["t_total"], 6) for k in sweep}) == 1
    for nw, lq in ((1, 145), (36, 180)):
        c = B.build_circuit(B.replace(inst, n_workspace=nw))
        assert B.used_qubits(c) == c.n_qubits == lq
        anc = {q for op in c.ops for q in op[1] if q >= inst.n_data}
        assert len(anc) == nw
        # a workspace qubit is touched by Toffolis, the phase on the AND, its measurement and its reset only
        assert {op[0] for op in c.ops if any(q >= inst.n_data for q in op[1])} <= {"ccx", "t", "tdg", "rz", "h",
                                                                                   "measure", "x"}
        assert abs(B.weighted_depth(c, 1.0, 1.0, saved["variants"][C.HEADLINE]["c_rot"]) - sweep[str(nw)]["t_depth"]) < 1e-6
    head = saved["variants"][C.HEADLINE]
    c = benchmark("bubble_6x6_nphi16")
    assert abs(B.weighted_depth(c, 1.0, 1.0, head["c_rot"]) - head["t_depth"]) < 1e-6
    assert round(head["t_depth"]) == 16736
    for cap, layers in ((29, 1369), (30, 1322)):
        assert B.rotation_layers(c, cap) == head["rotation_layers_width_capped"][str(cap)] == layers
    assert round(head["t_depth_width_capped_estimate"]["29"], -2) == 29800
    assert round(head["t_depth_width_capped_estimate"]["30"], -2) == 28800
    lo, hi = saved["variants"][C.HEADLINE]["t_depth_over_model"]
    # input 28,779 to 30,929 since 2026-12-22 (card R4-ch08-N02-F). Was 29,700 to 38,500, ratios 0.563 and 0.435
    assert 0.54 < hi < lo < 0.59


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

def _sv_error(c: B.Circuit, inst: B.Instance, steps: int, boundary: str = "exact", product: str = FIRST) -> float:
    return sv_check(c, inst, steps, boundary, product, seed=8)["max_error"]


@pytest.mark.parametrize("boundary, product", [("exact", FIRST), ("readout_dropped", SECOND)])
def test_wrong_circuits_miss_the_reference(monkeypatch, boundary, product):
    """Single faults in the first-order circuit of before 2026-12-19 and in the headline form."""
    inst = small((3,), 4, 2, 1)
    build = lambda: B.build_circuit(inst, "measure", boundary, product=product)
    err = lambda c: _sv_error(c, inst, 2, boundary, product)
    good = build()
    amp = sv_check(good, inst, 2, boundary, product, seed=8)
    assert amp["max_error"] < TOL
    floor = 1e-3 * amp["largest_amplitude"]

    def first(pred):
        return next(i for i, (op, lab) in enumerate(zip(good.ops, good.labels)) if pred(op, lab))

    ops = list(good.ops)
    # a link left out
    cut = [op for op, lab in zip(good.ops, good.labels) if not (lab[0] == "link" and lab[1] == 1 and lab[2] == (0, 1))]
    assert err(with_ops(good, cut)) > floor
    # one Z-string of the on-site polynomial left out (its rz only)
    i = first(lambda op, lab: lab == ("onsite", 1, 2) and op[0] == "rz")
    assert err(with_ops(good, ops[:i] + ops[i + 1:])) > floor
    # the classically controlled CZ left out
    assert err(with_ops(good, [op for op in ops if not (op[0] == "cz" and op[3] is not None)])) > floor
    # a T in place of a Tdg in one QFT
    i = first(lambda op, lab: lab[0] == "qft" and op[0] == "tdg")
    assert err(with_ops(good, ops[:i] + [("t",) + ops[i][1:]] + ops[i + 1:])) > floor
    # one kinetic angle 5 percent off
    i = first(lambda op, lab: lab == ("pi2", 1, 1) and op[0] == "rz")
    assert err(with_ops(good, ops[:i] + [("rz", ops[i][1], ops[i][2] * 1.05, None)] + ops[i + 1:])) > floor
    # no centering layers at all
    bare = B.Circuit(good.n_qubits, good.n_clbits)
    for _ in range(2):
        bare.extend(B.build_step_unit(inst, "measure"))
    assert err(bare) > floor
    # QFT and inverse QFT exchanged
    orig = B.qft_swapless
    monkeypatch.setattr(B, "qft_swapless", lambda c, reg, inverse, *a, **k: orig(c, reg, not inverse, *a, **k))
    assert err(build()) > floor
    monkeypatch.setattr(B, "qft_swapless", orig)
    # the cubic term with the opposite sign
    monkeypatch.setattr(B, "potential_u", lambda chi, alpha: 0.5 * chi ** 2 + 0.5 * chi ** 3 + alpha / 8.0 * chi ** 4)
    assert err(build()) > floor
    monkeypatch.undo()
    assert err(build()) < TOL


def _headline_faults(c: B.Circuit, inst: B.Instance, site: int = 1) -> dict:
    """Gate lists with one fault of the second-order form each, made from the headline circuit `c`.
    Step numbers in the labels count from 0."""
    first_order = B.build_circuit(inst, "measure", "readout_dropped", inst.n_steps, FIRST)
    exact = B.build_circuit(inst, "measure", "exact", inst.n_steps, SECOND)
    explicit = B.build_circuit(inst, "measure", "explicit", inst.n_steps, SECOND)
    assert len(first_order) == len(c)
    lam = B.centering_angles(inst.n_q)

    def scaled(pred, f):
        return [(op[0], op[1], op[2] * f, op[3]) if (op[0] == "rz" and pred(lab)) else op
                for op, lab in zip(c.ops, c.labels)]

    def recentred(shift):
        """The weight-1 on-site angles of step 1 with `shift(q)` added."""
        out, k = [], {}
        for op, lab in zip(c.ops, c.labels):
            if lab[:2] == ("onsite", 0) and op[0] == "rz":
                k[lab[2]] = k.get(lab[2], 0) + 1
                if k[lab[2]] <= inst.n_q:                     # the weight-1 strings come first, qubit 0 upwards
                    assert op[1] == (B.site_register(inst, lab[2])[k[lab[2]] - 1],)
                    op = (op[0], op[1], op[2] + shift(k[lab[2]] - 1), op[3])
            out.append(op)
        return out

    n_tail = len(exact) - len(c)
    return {
        # the on-site rotations of one site in step 1 at the full angle: that site's block of the first-order circuit
        "wrong half angle on one site": [f if lab == ("onsite", 0, site) else op
                                         for op, f, lab in zip(c.ops, first_order.ops, c.labels)],
        "one link of step 1 at the full angle": [f if lab == ("link", 0, (0, 1)) else op
                                                 for op, f, lab in zip(c.ops, first_order.ops, c.labels)],
        "half applied to step 2 as well": scaled(lambda lab: lab[0] in ("onsite", "link") and lab[1] == 1, 0.5),
        "half applied to the kinetic layer of step 1": scaled(lambda lab: lab[0] == "pi2" and lab[1] == 0, 0.5),
        "half applied to the kinetic layer of one site": scaled(lambda lab: lab == ("pi2", 0, site), 0.5),
        "the first centering layer halved with the diagonal layer": recentred(lambda q: -0.5 * lam[q]),
        "centering dropped at the wrong end": [op for op, lab in zip(explicit.ops, explicit.labels)
                                               if lab[0] != "centering_in"],
        "both centering layers dropped": recentred(lambda q: -lam[q]),
        "the last centering layer kept": list(exact.ops),
        "the last centering layer in place of the first": recentred(lambda q: -lam[q]) + list(exact.ops[-n_tail:]),
    }


def test_wrong_headline_circuits_miss_the_reference(monkeypatch):
    """Single faults of the code paths of the second-order form, at 13 qubits. Each misses the reference
    amplitudes. Each fault that is not a diagonal layer at the end also misses the second-order field
    probabilities."""
    inst = small((3,), 4, 3, 1)
    good = B.build_circuit(inst)
    ref = sv_check(good, inst, 3, "readout_dropped", SECOND, seed=8, probabilities=True)
    assert ref["max_error"] < TOL and ref["max_probability_error_vs_strang"] < 1e-13
    floor, pfloor = 1e-3 * ref["largest_amplitude"], 1e-3 * ref["largest_probability"]
    faults = _headline_faults(good, inst)
    assert len(faults) == 10
    for label, ops in faults.items():
        assert ops != good.ops, label
        r = sv_check(with_ops(good, ops), inst, 3, "readout_dropped", SECOND, seed=8, probabilities=True)
        assert r["max_error"] > floor, label
        if label == "the last centering layer kept":
            assert r["max_probability_error_vs_strang"] < 1e-13          # a diagonal layer at the end
        else:
            assert r["max_probability_error_vs_strang"] > pfloor, label
    # the same faults written into the generator
    err = lambda: _sv_error(B.build_circuit(inst), inst, 3, "readout_dropped", SECOND)
    orig_emit, orig_strings, orig_scale = B._emit_step, B.first_step_strings, B.first_step_scale
    # half applied to step 2 as well
    monkeypatch.setattr(B, "_emit_step", lambda c, i, d, st, cp, step, scale=1.0: orig_emit(
        c, i, d, ({S: 0.5 * a for S, a in st.items()} if step == 1 else st), cp, step, 0.5 if step == 1 else scale))
    assert err() > floor
    monkeypatch.undo()
    # the link angles of step 1 not halved
    monkeypatch.setattr(B, "_emit_step", lambda c, i, d, st, cp, step, scale=1.0: orig_emit(c, i, d, st, cp, step, 1.0))
    assert err() > floor
    monkeypatch.undo()
    # the on-site angles of step 1 not halved
    monkeypatch.setattr(B, "first_step_strings", lambda i, st, p, b: orig_strings(i, st, FIRST, b))
    assert err() > floor
    monkeypatch.undo()
    # the centering phases halved with the layer
    def halved_with_centering(i, st, p, b):
        full = orig_strings(i, st, FIRST, b)
        return {S: 0.5 * a for S, a in full.items()}
    monkeypatch.setattr(B, "first_step_strings", halved_with_centering)
    assert err() > floor
    monkeypatch.undo()
    # a factor other than one half
    monkeypatch.setattr(B, "first_step_scale", lambda p: 0.25 if p == SECOND else 1.0)
    assert err() > floor
    monkeypatch.undo()
    # the kinetic step halved in step 1
    orig_kin = B.kinetic_block
    monkeypatch.setattr(B, "kinetic_block", lambda c, reg, tau, dpi, anc=None, cbit=None, mode="measure", step=0,
                        key=0: orig_kin(c, reg, 0.5 * tau if step == 0 else tau, dpi, anc, cbit, mode, step, key))
    assert err() > floor
    monkeypatch.undo()
    assert err() < TOL


def test_block_check_catches_single_faults_at_full_size():
    """Faults deep inside the 174-qubit, 20-step headline circuit: one angle on one site of step 13, one link
    moved, one missing correction, one ancilla left dirty."""
    name = "bubble_6x6_nphi16"
    inst = B.BENCHMARKS[name]
    c = benchmark(name)
    ref = ref_of(inst)

    def check(ops):
        return VI.check_circuit_blocks(ops, ref, inst.n_steps, True, False, first_scale=0.5)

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
    # a gate after the last step
    with pytest.raises(ValueError):
        check(ops + [("h", (0,), None, None)])
    # a last centering layer is expected and the headline has none
    r = VI.check_circuit_blocks(ops, ref, inst.n_steps, True, True, first_scale=0.5)
    assert r["max_error_last_centering"] > 1e-3


def test_block_check_catches_the_faults_of_the_second_order_form_at_full_size():
    """The faults of test_wrong_headline_circuits_miss_the_reference inside the 174-qubit headline circuit."""
    name = "bubble_6x6_nphi16"
    inst = B.BENCHMARKS[name]
    c = benchmark(name)
    ref = ref_of(inst)
    faults = _headline_faults(c, inst, site=29)
    found = {}
    for label, ops in faults.items():
        try:
            r = VI.check_circuit_blocks(ops, ref, inst.n_steps, True, False, first_scale=0.5)
            found[label] = {k: r[k] for k in ("max_error_site", "max_error_link", "max_error_kinetic")}
        except ValueError as exc:
            found[label] = str(exc)
    assert found["wrong half angle on one site"]["max_error_site"] > 1e-3
    assert found["wrong half angle on one site"]["max_error_link"] < TOL
    assert found["one link of step 1 at the full angle"]["max_error_link"] > 1e-3
    assert found["half applied to step 2 as well"]["max_error_site"] > 1e-3
    assert found["half applied to step 2 as well"]["max_error_link"] > 1e-3
    for label in ("half applied to the kinetic layer of step 1", "half applied to the kinetic layer of one site"):
        assert found[label]["max_error_kinetic"] > 1e-3 and found[label]["max_error_site"] < TOL
    assert found["the first centering layer halved with the diagonal layer"]["max_error_site"] > 1e-3
    assert found["both centering layers dropped"]["max_error_site"] > 1e-3
    for label in ("centering dropped at the wrong end", "the last centering layer kept",
                  "the last centering layer in place of the first"):
        assert isinstance(found[label], str) and "left after the last step" in found[label]
    # read with a last centering layer expected, the circuit without its first one still fails on step 1
    r = VI.check_circuit_blocks(faults["centering dropped at the wrong end"], ref, inst.n_steps, True, True,
                                first_scale=0.5)
    assert r["max_error_site"] > 1e-3 and r["max_error_last_centering"] < TOL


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
    c = B.build_circuit(inst)
    qc = qasm3.loads(B.to_qasm(c))
    g = B.count_gates(c)
    ops = qc.count_ops()
    assert (qc.num_qubits, qc.num_clbits) == (14, 2)
    assert ops["ccx"] == g["toffoli"] and ops["measure"] == g["measure"] and ops["if_else"] == g["conditioned"]
    assert ops["rz"] == g["rot"] and ops["t"] + ops["tdg"] == g["t"] and len(qc.data) == len(c)


@pytest.mark.parametrize("boundary, product", [("readout_dropped", SECOND), ("exact", FIRST)])
def test_qiskit_operator_agrees_on_the_unitary_variant(boundary, product):
    """qiskit builds the matrix of the toffoli variant on a two-site ring (8 + 1 qubits): the unitary headline
    and the first-order circuit."""
    qasm3 = pytest.importorskip("qiskit.qasm3")
    from qiskit.quantum_info import Operator
    inst = small((2,), 4, 2, 1)
    ref = ref_of(inst)
    qc = qasm3.loads(B.to_qasm(B.build_circuit(inst, "toffoli", boundary, product=product)))
    U = Operator(qc).data
    K = inst.K
    assert np.abs(U[K * K:, :K * K]).max() < TOL
    uk = ref.kinetic_unitary()
    # flat system index j_0 + K j_1: site 1 is the left factor of the Kronecker product
    energy = ref.diagonal_energy().T.reshape(-1)
    kin = np.kron(uk, uk)
    step = kin @ np.diag(np.exp(-1j * ref.tau * energy))
    if product == FIRST:
        target = step @ step
    else:
        cen = np.kron(ref.centering(), ref.centering())           # no last centering layer: D is left on
        target = np.diag(cen) @ step @ kin @ np.diag(np.exp(-0.5j * ref.tau * energy))
    assert VI.aligned_error(U[:K * K, :K * K], target) < TOL


@pytest.mark.parametrize("boundary, product", [("readout_dropped", SECOND), ("exact", FIRST)])
def test_aer_agrees_on_the_measured_variant(boundary, product):
    """qiskit-aer runs the circuit with mid-circuit measurement and classical control (three-site ring): the
    headline and the first-order circuit."""
    qasm3 = pytest.importorskip("qiskit.qasm3")
    aer = pytest.importorskip("qiskit_aer")
    from qiskit import QuantumCircuit
    inst = small((3,), 3, 2, 1)
    ref = ref_of(inst)
    body = qasm3.loads(B.to_qasm(B.build_circuit(inst, "measure", boundary, product=product)))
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
    target = ref.trotter(np.transpose(psi0.reshape((K,) * V), rev), 2, VI.FIRST_SCALE[product])
    if boundary == "readout_dropped":
        for x in range(V):
            target = target * ref.centering().reshape([K if a == x else 1 for a in range(V)])
    assert VI.aligned_error(np.transpose(sv[:2 ** nd].reshape((K,) * V), rev), target) < TOL
    p_strang = np.abs(ref.strang(np.transpose(psi0.reshape((K,) * V), rev), 2)) ** 2
    p = np.abs(np.transpose(sv[:2 ** nd].reshape((K,) * V), rev)) ** 2
    assert (np.abs(p - p_strang).max() < 1e-12) == (product == SECOND)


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
        # the recorded run is of the circuit this generator writes today. Records without a product are the
        # first-order circuits of before 2026-12-19
        inst = small(r["dims"], r["n_q"], r["steps"], r["n_workspace"])
        product = r.get("product", FIRST)
        c = B.build_circuit(inst, r["cphase"], r["boundary"], product=product)
        if product == SECOND:
            assert r["max_probability_error_vs_strang"] < 1e-12
            assert r["max_probability_difference_from_first_order"] > 1e-2 * r["largest_probability"]
        import hashlib
        assert hashlib.sha256(B.to_qasm(c).encode()).hexdigest() == r["qasm_sha256"]
        assert c.n_qubits == r["qubits"] and len(c) == r["gates"]
