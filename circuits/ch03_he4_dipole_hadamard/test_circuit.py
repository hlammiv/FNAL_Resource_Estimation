"""pytest checks for the Ch. 3 circuit (4He dipole Hadamard test, sparse load + LCU insertion).

References are built here with numpy from the definitions and do not use the gate constructions:
  - integer arithmetic for the adder, the definition of the phase-gradient state,
  - cos/sin of the b-bit angle for the rotation that uses it,
  - the amplitudes of a rotation tree with rounded angles, written out directly,
  - the one-body operator as a matrix on Fock space from occupation lists and fermionic signs,
  - the block of the LCU, the loaded state and the test-qubit expectation that follow from those.
Circuits are run by the simulators in this file (dense statevector, classical bits) and, for the full-size
files and the mid-size random instances, by verify_independent.py from the OpenQASM text.

Tests added after the second review (each survived a single-fault mutation of the generator or of count.py
before it existed): the D = 600 file run whole, the load of both benchmark instances on every index value
as a reversible classical map, the T totals, c_T and T-depths against literal values, a hand-checked
T-depth, and the reviewer's own recount of the exported text.

Run from the repository root:
    python -m pytest circuits/ch03_he4_dipole_hadamard/test_circuit.py -q -p no:cacheprovider
"""
from __future__ import annotations

import itertools
import json
import math
import sys
from pathlib import Path

import numpy as np
import pytest

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
for p in (str(REPO), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)

from estimates import common           # noqa: E402
import build as B                      # noqa: E402
import verify_independent as V         # noqa: E402

TOL = 1e-9
SQ2 = math.sqrt(0.5)


# --------------------------------------------------------------------------------------------------
# Simulators for op lists
# --------------------------------------------------------------------------------------------------

def dense_run(ops, n: int, state: np.ndarray | None = None, rng=None, forced=None) -> tuple[np.ndarray, dict]:
    """Dense statevector, qubit q is bit q of the index. Returns (state, info). The final 'measure' is not
    applied: info['p_one'] holds its probability of 1."""
    rng = rng or np.random.default_rng(0)
    psi = np.zeros(2 ** n, dtype=complex)
    if state is None:
        psi[0] = 1
    else:
        psi[:] = state
    psi = psi.reshape((2,) * n)                         # axis n - 1 - q is qubit q
    info = dict(mid=0, max_dev_p_half=0.0, p_one=None)

    def sel(*pairs):
        idx = [slice(None)] * n
        for q, v in pairs:
            idx[n - 1 - q] = v
        return tuple(idx)

    def swap(q, *ctrl):
        i0, i1 = sel((q, 0), *ctrl), sel((q, 1), *ctrl)
        tmp = psi[i0].copy()
        psi[i0] = psi[i1]
        psi[i1] = tmp

    def h(q):
        i0, i1 = sel((q, 0)), sel((q, 1))
        a0 = psi[i0].copy()
        psi[i0] = (a0 + psi[i1]) * SQ2
        psi[i1] = (a0 - psi[i1]) * SQ2

    for op in ops:
        g = op[0]
        if g == "x":
            swap(op[1])
        elif g == "cx":
            swap(op[2], (op[1], 1))
        elif g == "ccx":
            swap(op[3], (op[1], 1), (op[2], 1))
        elif g == "cy":
            swap(op[2], (op[1], 1))
            psi[sel((op[1], 1), (op[2], 1))] *= 1j         # new |1> came from |0>:  Y|0> = i|1>
            psi[sel((op[1], 1), (op[2], 0))] *= -1j        # Y|1> = -i|0>
        elif g == "z":
            psi[sel((op[1], 1))] *= -1
        elif g == "cz":
            psi[sel((op[1], 1), (op[2], 1))] *= -1
        elif g in ("s", "sdg", "t", "tdg"):
            psi[sel((op[1], 1))] *= {"s": 1j, "sdg": -1j, "t": np.exp(0.25j * np.pi),
                                     "tdg": np.exp(-0.25j * np.pi)}[g]
        elif g == "rz":
            psi[sel((op[1], 1))] *= np.exp(0.5j * op[2])
            psi[sel((op[1], 0))] *= np.exp(-0.5j * op[2])
        elif g == "h":
            h(op[1])
        elif g == "mand":
            a, b, t = op[1:]
            h(t)
            p1 = float(np.sum(np.abs(psi[sel((t, 1))]) ** 2))
            info["mid"] += 1
            info["max_dev_p_half"] = max(info["max_dev_p_half"], abs(p1 - 0.5))
            m = int(rng.integers(2)) if forced is None else forced
            psi[sel((t, 1 - m))] = 0
            psi /= math.sqrt(p1 if m else 1 - p1)
            if m:
                psi[sel((a, 1), (b, 1))] *= -1
                swap(t)
        elif g == "measure":
            info["p_one"] = float(np.sum(np.abs(psi[sel((op[1], 1))]) ** 2))
        else:
            raise ValueError(g)
    return psi.reshape(-1), info


def classical_run(ops, bits: np.ndarray) -> np.ndarray:
    """Reversible bit simulation, bits[:, q] for many inputs at once. An AND erasure requires the ancilla to
    hold the AND of its two inputs."""
    bits = bits.copy()
    for op in ops:
        g = op[0]
        if g == "x":
            bits[:, op[1]] ^= 1
        elif g == "cx":
            bits[:, op[2]] ^= bits[:, op[1]]
        elif g == "ccx":
            bits[:, op[3]] ^= bits[:, op[1]] & bits[:, op[2]]
        elif g == "mand":
            assert np.array_equal(bits[:, op[3]], bits[:, op[1]] & bits[:, op[2]]), "AND erasure on a wrong value"
            bits[:, op[3]] = 0
        elif g in ("z", "cz"):
            pass
        else:
            raise ValueError(g)
    return bits


def classical_run_signed(ops, bits: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """classical_run for basis states, with the sign each row picks up: Z and CZ give -1 when their qubits
    are 1. An AND erasure on a basis state is a reset of the ancilla with no sign, for either measurement
    outcome (the sign of the outcome and the classically controlled CZ cancel), and the ancilla must hold
    the AND. Only for blocks without H and without rotations."""
    bits = bits.copy()
    neg = np.zeros(len(bits), dtype=np.int64)
    for op in ops:
        g = op[0]
        if g == "x":
            bits[:, op[1]] ^= 1
        elif g == "cx":
            bits[:, op[2]] ^= bits[:, op[1]]
        elif g == "ccx":
            bits[:, op[3]] ^= bits[:, op[1]] & bits[:, op[2]]
        elif g == "mand":
            assert np.array_equal(bits[:, op[3]], bits[:, op[1]] & bits[:, op[2]]), "AND erasure on a wrong value"
            bits[:, op[3]] = 0
        elif g == "z":
            neg ^= bits[:, op[1]]
        elif g == "cz":
            neg ^= bits[:, op[1]] & bits[:, op[2]]
        else:
            raise ValueError(g)
    return bits, 1 - 2 * neg


def json_diff(a, b, path: str = "", rel: float = 1e-9, abs_tol: float = 1e-12) -> list:
    """Differences between two JSON trees. Structure, strings, booleans and integers must be equal. Floats
    are compared to a relative 1e-9 or an absolute 1e-12, since a value such as 1 - (a number near 1) is
    not reproduced to the last digit by another numpy."""
    if isinstance(a, dict) and isinstance(b, dict):
        out = [f"{path}/{k}: key on one side only" for k in sorted(set(a) ^ set(b))]
        for k in a:
            if k in b:
                out += json_diff(a[k], b[k], f"{path}/{k}", rel, abs_tol)
        return out
    if isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            return [f"{path}: lengths {len(a)} and {len(b)}"]
        return [x for i, (u, v) in enumerate(zip(a, b)) for x in json_diff(u, v, f"{path}[{i}]", rel, abs_tol)]
    num = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool)       # noqa: E731
    if num(a) and num(b) and (isinstance(a, float) or isinstance(b, float)):
        return [] if math.isclose(a, b, rel_tol=rel, abs_tol=abs_tol) else [f"{path}: {a!r} and {b!r}"]
    return [] if (type(a) is type(b) and a == b) else [f"{path}: {a!r} and {b!r}"]


def phase_align(got: np.ndarray, ref: np.ndarray) -> float:
    k = int(np.argmax(np.abs(ref)))
    ph = got[k] / ref[k]
    return float(np.abs(got / (ph / abs(ph)) - ref).max())


# --------------------------------------------------------------------------------------------------
# References
# --------------------------------------------------------------------------------------------------

def fock_one_body(o: np.ndarray) -> np.ndarray:
    """sum_pq o_pq a+_p a_q on the 2^n occupation states (bit p = mode p), |occ> = a+_p1 a+_p2 ... |0>,
    p1 < p2 < ..., from occupation lists and fermionic signs."""
    n = len(o)
    O = np.zeros((2 ** n, 2 ** n))
    for s in range(2 ** n):
        for q in range(n):
            if not (s >> q) & 1:
                continue
            sign_q = (-1) ** bin(s & ((1 << q) - 1)).count("1")
            s1 = s ^ (1 << q)
            for p in range(n):
                if (s1 >> p) & 1 or o[p, q] == 0:
                    continue
                sign_p = (-1) ** bin(s1 & ((1 << p) - 1)).count("1")
                O[s1 | (1 << p), s] += sign_q * sign_p * o[p, q]
    return O


def rounded_tree(abs_amps, L: int, b: int) -> np.ndarray:
    w = np.zeros(2 ** L)
    w[:len(abs_amps)] = np.asarray(abs_amps) ** 2
    amp = np.ones(1)
    for l in range(L):
        span = 2 ** (L - l)
        nxt = np.zeros(2 ** (l + 1))
        for p in range(2 ** l):
            left, right = w[p * span: p * span + span // 2].sum(), w[p * span + span // 2: (p + 1) * span].sum()
            ang = math.atan2(math.sqrt(right), math.sqrt(left)) if left + right > 0 else 0.0
            a = 2 * math.pi * np.rint(ang * 2 ** b / (2 * math.pi)) / 2 ** b
            nxt[2 * p], nxt[2 * p + 1] = amp[p] * math.cos(a), amp[p] * math.sin(a)
        amp = nxt
    return amp


def gradient_state(b: int) -> np.ndarray:
    return np.exp(-2j * np.pi * np.arange(2 ** b) / 2 ** b) / math.sqrt(2 ** b)


def random_instance(seed: int, n_modes: int, n_part: int, d: int, b: int, n_offdiag: int = 2) -> B.Instance:
    rng = np.random.default_rng(seed)
    all_cfg = list(itertools.combinations(range(n_modes), n_part))
    pick = rng.choice(len(all_cfg), size=d, replace=False)
    configs = [all_cfg[i] for i in pick]
    amps = rng.normal(size=d)
    amps /= np.linalg.norm(amps)
    o = np.diag(rng.uniform(0.2, 1.0, size=n_modes) * rng.choice([-1, 1], size=n_modes))
    pairs = list(itertools.combinations(range(n_modes), 2))
    for i in rng.choice(len(pairs), size=min(n_offdiag, len(pairs)), replace=False):
        p, q = pairs[i]
        o[p, q] = o[q, p] = rng.normal()
    return B.Instance(name=f"random{seed}", n_modes=n_modes, configs=configs, amps=amps, o=o, b=b)


def reference_for(inst: B.Instance) -> dict:
    """Loaded state on the modes (dense, bit p = mode p) and the test expectation, from the definitions."""
    tree = rounded_tree(np.abs(inst.amps), inst.L, inst.b)
    signed = tree[:inst.D] * np.sign(inst.amps)
    psi = np.zeros(2 ** inst.n_modes)
    for cfg, a in zip(inst.configs, signed):
        psi[sum(1 << p for p in cfg)] = a
    O = fock_one_body(inst.o)
    c0 = np.trace(inst.o) / 2
    lam = np.abs(np.diag(inst.o)).sum() / 2 + np.abs(np.triu(inst.o, 1)).sum()
    return dict(psi=psi, signed=signed, exp_o=float(psi @ O @ psi), c0=float(c0), lam=float(lam),
                z=float((psi @ O @ psi - c0) / lam))


# --------------------------------------------------------------------------------------------------
# Fixtures
# --------------------------------------------------------------------------------------------------

@pytest.fixture(scope="module")
def bench():
    return {(d, v): B.benchmark_circuit(d, v) for d in (B.D_LO, B.D_HI) for v in B.VARIANTS}


@pytest.fixture(scope="module")
def model():
    from estimates import ch03_mu2e_0nubb as m
    a = m.Assumptions()
    return dict(m=m, a=a, r=m.model(a, "2028"), dip=m.he4_dipole(a))


# --------------------------------------------------------------------------------------------------
# Primitives
# --------------------------------------------------------------------------------------------------

@pytest.mark.parametrize("variant", B.VARIANTS)
@pytest.mark.parametrize("n", [1, 2, 3, 4, 5])
def test_adder_all_inputs(n, variant):
    c = B.Circuit()
    a, b, car = c.reg("a", n), c.reg("b", n), c.reg("c", max(n - 1, 0))
    B.add_into(c, a, b, car, variant)
    vals = np.array(list(itertools.product(range(2 ** n), repeat=2)))
    bits = np.zeros((len(vals), c.n_qubits), dtype=np.int64)
    for j in range(n):
        bits[:, a[j]] = (vals[:, 0] >> j) & 1
        bits[:, b[j]] = (vals[:, 1] >> j) & 1
    out = classical_run(c.ops, bits)
    got_a = sum(out[:, a[j]] << j for j in range(n))
    got_b = sum(out[:, b[j]] << j for j in range(n))
    assert np.array_equal(got_a, vals[:, 0])
    assert np.array_equal(got_b, (vals[:, 0] + vals[:, 1]) % 2 ** n)
    assert not out[:, car].any()
    assert B.count_gates(c)["toffoli"] == (n - 1) * (2 if variant == "toffoli" else 1)


@pytest.mark.parametrize("variant", B.VARIANTS)
def test_adder_13_bits(variant):
    n = 13
    c = B.Circuit()
    a, b, car = c.reg("a", n), c.reg("b", n), c.reg("c", n - 1)
    B.add_into(c, a, b, car, variant)
    rng = np.random.default_rng(3)
    vals = np.concatenate([rng.integers(0, 2 ** n, size=(40000, 2)),
                           np.array([[0, 0], [2 ** n - 1, 1], [1, 2 ** n - 1], [2 ** n - 1, 2 ** n - 1],
                                     [0x1555, 0x0AAB], [2 ** 12, 2 ** 12]])])
    bits = np.zeros((len(vals), c.n_qubits), dtype=np.int64)
    for j in range(n):
        bits[:, a[j]] = (vals[:, 0] >> j) & 1
        bits[:, b[j]] = (vals[:, 1] >> j) & 1
    out = classical_run(c.ops, bits)
    assert np.array_equal(sum(out[:, b[j]] << j for j in range(n)), (vals[:, 0] + vals[:, 1]) % 2 ** n)
    assert np.array_equal(sum(out[:, a[j]] << j for j in range(n)), vals[:, 0])
    assert not out[:, car].any()
    assert B.count_gates(c)["toffoli"] == (n - 1) * (2 if variant == "toffoli" else 1)


@pytest.mark.parametrize("forced", [None, 0, 1])
def test_adder_measured_erasure_keeps_phases(forced):
    """The measured AND erasure on a superposition: the adder is the permutation, with no outcome-dependent sign."""
    n = 3
    c = B.Circuit()
    a, b, car = c.reg("a", n), c.reg("b", n), c.reg("c", n - 1)
    B.add_into(c, a, b, car, "measured")
    rng = np.random.default_rng(5)
    psi = np.zeros(2 ** c.n_qubits, dtype=complex)
    psi[:2 ** (2 * n)] = rng.normal(size=2 ** (2 * n)) + 1j * rng.normal(size=2 ** (2 * n))
    psi /= np.linalg.norm(psi)
    out, info = dense_run(c.ops, c.n_qubits, psi, rng=rng, forced=forced)
    ref = np.zeros_like(psi)
    for x in range(2 ** n):
        for y in range(2 ** n):
            ref[x | (((x + y) % 2 ** n) << n)] = psi[x | (y << n)]
    assert np.abs(out - ref).max() < TOL
    assert info["mid"] == n - 1 and info["max_dev_p_half"] < TOL


def test_fourier_state_13_qubits():
    c = B.Circuit()
    fou = c.reg("fou", 13)
    B.fourier_state(c, fou)
    psi, _ = dense_run(c.ops, 13)
    assert phase_align(psi, gradient_state(13)) < TOL
    cnt = B.count_gates(c)
    assert (cnt["rot"], cnt["t"], cnt["toffoli"]) == (10, 1, 0)


@pytest.mark.parametrize("variant", B.VARIANTS)
def test_rotation_with_gradient_all_angles(variant):
    """b = 5: every integer angle x in [0, 2^(b-2)] gives cos(2 pi x / 2^b)|0> + sin(2 pi x / 2^b)|1>, the angle
    register, the Fourier state and the carries come back."""
    b = 5
    rng = np.random.default_rng(7)
    for x in range(2 ** (b - 2) + 1):
        c = B.Circuit()
        tgt, ang, fou, car = c.reg("t", 1), c.reg("ang", b), c.reg("fou", b), c.reg("car", b - 1)
        B.fourier_state(c, fou)
        for j in range(b):
            if (x >> j) & 1:
                c.add("x", ang[j])
        B.rotate_with_gradient(c, tgt[0], ang, fou, car, variant)
        psi, info = dense_run(c.ops, c.n_qubits, rng=rng)
        alpha = 2 * np.pi * x / 2 ** b
        ref = np.zeros(2 ** c.n_qubits, dtype=complex)
        F = gradient_state(b)
        for z, az in ((0, math.cos(alpha)), (1, math.sin(alpha))):
            for k in range(2 ** b):
                ref[z | (x << 1) | (k << (1 + b))] = az * F[k]
        assert phase_align(psi, ref) < TOL, x
        assert info["max_dev_p_half"] < TOL


def test_rotation_has_no_branch_dependent_phase():
    """Two angles in superposition (a control qubit selects x): the relative phase of the two branches is 1."""
    b = 4
    c = B.Circuit()
    sel, tgt, ang, fou, car = c.reg("sel", 1), c.reg("t", 1), c.reg("ang", b), c.reg("fou", b), c.reg("car", b - 1)
    B.fourier_state(c, fou)
    c.add("h", sel[0])
    x0, x1 = 1, 3

    def write():
        for j in range(b):
            if (x0 >> j) & 1:
                c.add("x", ang[j])
            if ((x0 ^ x1) >> j) & 1:
                c.add("cx", sel[0], ang[j])
    write()
    B.rotate_with_gradient(c, tgt[0], ang, fou, car, "toffoli")
    write()
    psi, _ = dense_run(c.ops, c.n_qubits)
    F = gradient_state(b)
    ref = np.zeros(2 ** c.n_qubits, dtype=complex)
    for s, x in ((0, x0), (1, x1)):
        al = 2 * np.pi * x / 2 ** b
        for z, az in ((0, math.cos(al)), (1, math.sin(al))):
            for k in range(2 ** b):
                ref[s | (z << 1) | (k << (2 + b))] = SQ2 * az * F[k]
    assert phase_align(psi, ref) < TOL


@pytest.mark.parametrize("variant", B.VARIANTS)
@pytest.mark.parametrize("controlled", [False, True])
def test_unary_iteration(controlled, variant):
    for n_items in range(1, 12):
        k = max(1, math.ceil(math.log2(n_items)))
        c = B.Circuit()
        addr, ctrl, anc, out = c.reg("addr", k), c.reg("ctrl", 1), c.reg("anc", k), c.reg("out", n_items)

        def data(i, flag):
            if flag is None:
                c.add("x", out[i])
            else:
                c.add("cx", flag, out[i])
        B.unary_iterate(c, addr, n_items, ctrl[0] if controlled else None, anc, data, variant)
        cases = [(j, cv) for j in range(n_items) for cv in ((0, 1) if controlled else (0,))]
        bits = np.zeros((len(cases), c.n_qubits), dtype=np.int64)
        for r, (j, cv) in enumerate(cases):
            for t in range(k):
                bits[r, addr[t]] = (j >> (k - 1 - t)) & 1
            bits[r, ctrl[0]] = cv
        res = classical_run(c.ops, bits)
        for r, (j, cv) in enumerate(cases):
            fire = cv == 1 or not controlled
            expect = np.zeros(n_items, dtype=np.int64)
            expect[j] = int(fire)
            assert np.array_equal(res[r, out], expect), (n_items, j, cv)
        assert np.array_equal(res[:, addr], bits[:, addr]) and not res[:, anc].any()
        ands = (n_items - 1) if controlled else max(n_items - 2, 0)
        assert B.count_gates(c)["toffoli"] == ands * (2 if variant == "toffoli" else 1), n_items


@pytest.mark.parametrize("l", [0, 1, 2, 3, 4])
def test_multiplexed_ry(l):
    rng = np.random.default_rng(11 + l)
    thetas = rng.uniform(-np.pi, np.pi, size=2 ** l)
    c = B.Circuit()
    ctrl, tgt = c.reg("c", l), c.reg("t", 1)
    B.multiplexed_ry(c, tgt[0], ctrl, thetas)
    n = l + 1
    for col in range(2 ** n):
        e = np.zeros(2 ** n, dtype=complex)
        e[col] = 1
        psi, _ = dense_run(c.ops, n, e)
        p = sum(((col >> ctrl[t]) & 1) << (l - 1 - t) for t in range(l))       # ctrl[0] most significant
        z = (col >> tgt[0]) & 1
        th = thetas[p]
        ref = np.zeros(2 ** n, dtype=complex)
        base = col & ~(1 << tgt[0])
        if z == 0:
            ref[base], ref[base | (1 << tgt[0])] = math.cos(th / 2), math.sin(th / 2)
        else:
            ref[base], ref[base | (1 << tgt[0])] = -math.sin(th / 2), math.cos(th / 2)
        assert np.abs(psi - ref).max() < TOL
    assert sum(1 for op in c.ops if op[0] == "rz") == 2 ** l


# --------------------------------------------------------------------------------------------------
# The LCU
# --------------------------------------------------------------------------------------------------

def test_lcu_terms_equal_model_strings(model):
    c0, terms = B.lcu_terms(B.benchmark_instance(B.D_LO).o)
    paulis = model["dip"]["paulis"]
    mine = {tuple(sorted(s)): cf for cf, s in terms}
    theirs = {tuple(sorted(k)): v for k, v in paulis.items() if k != ()}
    assert set(mine) == set(theirs) and len(terms) == 24 == model["dip"]["gamma_lcu"]
    assert max(abs(mine[k] - theirs[k]) for k in mine) < 1e-14
    assert abs(c0 - model["dip"]["identity_coefficient"]) < 1e-14
    assert abs(sum(abs(cf) for cf, _ in terms) - model["dip"]["lam_lcu"]) < 1e-12


def test_dipole_matrix_closed_form_equals_model_quadrature(model):
    o_model = B.benchmark_instance(B.D_LO).o
    assert np.abs(V.dipole_matrix() - o_model).max() < 1e-10


def test_prepare_benchmark_dense():
    c0, terms = B.lcu_terms(B.benchmark_instance(B.D_LO).o)
    lam = sum(abs(cf) for cf, _ in terms)
    c = B.Circuit()
    addr = c.reg("addr", 5)
    B.prepare(c, addr, [abs(cf) for cf, _ in terms])
    psi, _ = dense_run(c.ops, 5)
    ref = np.zeros(32)
    for j, (cf, _) in enumerate(terms):
        ref[sum(((j >> (4 - t)) & 1) << addr[t] for t in range(5))] = math.sqrt(abs(cf) / lam)
    assert phase_align(psi, ref.astype(complex)) < TOL
    back, _ = dense_run(B.inverse_ops(c.ops), 5, psi)
    assert abs(abs(back[0]) - 1) < TOL


@pytest.mark.parametrize("variant", B.VARIANTS)
@pytest.mark.parametrize("seed", [0, 1, 2])
def test_block_encoding_small(seed, variant):
    """PREPARE^dagger SELECT PREPARE on 4 modes: the block with address and workspace in |0> and the control
    on is (O - c_0)/lambda', with O from occupation lists. With the control off it is the identity."""
    rng = np.random.default_rng(100 + seed)
    n = 4
    o = np.diag(rng.uniform(0.2, 1.0, size=n) * rng.choice([-1, 1], size=n))
    for (p, q) in [(0, 2), (1, 3), (0, 3)][:seed + 1]:
        o[p, q] = o[q, p] = rng.normal()
    c0, terms = B.lcu_terms(o)
    lam = sum(abs(cf) for cf, _ in terms)
    k = math.ceil(math.log2(len(terms)))
    c = B.Circuit()
    sys_q, addr, anc, test = c.reg("sys", n), c.reg("addr", k), c.reg("anc", k), c.reg("test", 1)
    B.prepare(c, addr, [abs(cf) for cf, _ in terms])
    prep = list(c.ops)
    B.select(c, terms, addr, test[0], sys_q, anc, variant)
    for op in B.inverse_ops(prep):
        c.add(*op)
    O = fock_one_body(o)
    for tval in (0, 1):
        block = np.zeros((2 ** n, 2 ** n), dtype=complex)
        for s in range(2 ** n):
            e = np.zeros(2 ** c.n_qubits, dtype=complex)
            e[s | (tval << test[0])] = 1
            psi, info = dense_run(c.ops, c.n_qubits, e, rng=rng)
            block[:, s] = psi[np.arange(2 ** n) | (tval << test[0])]
            assert info["max_dev_p_half"] < TOL
        ref = (O - c0 * np.eye(2 ** n)) / lam if tval else np.eye(2 ** n)
        assert np.abs(block - ref).max() < TOL
    cnt = B.count_gates(c)
    assert cnt["toffoli"] == (len(terms) - 1) * (2 if variant == "toffoli" else 1)


def test_select_benchmark_every_address(bench):
    """Full-size SELECT, 40 modes: for each of the 24 address values, the Paulis applied under the control
    equal the model's string with its sign. Classical walk of the op list."""
    for variant in B.VARIANTS:
        built = bench[(B.D_LO, variant)]
        c = built.circuit
        ops = [op for op, lab in zip(c.ops, c.labels) if lab == "insertion.select"]
        addr, test, sys_q = built.registers["addr"], built.registers["test"][0], set(built.registers["sys"])
        for j, (cf, string) in enumerate(built.terms):
            cl = {q: 0 for q in range(c.n_qubits)}
            for t in range(len(addr)):
                cl[addr[t]] = (j >> (len(addr) - 1 - t)) & 1
            cl[test] = 1
            applied, sign = {}, 1
            for op in ops:
                g = op[0]
                if g == "x":
                    cl[op[1]] ^= 1
                elif g == "ccx":
                    cl[op[3]] ^= cl[op[1]] & cl[op[2]]
                elif g == "mand":
                    assert cl[op[3]] == cl[op[1]] & cl[op[2]]
                    cl[op[3]] = 0
                elif g == "z":
                    sign *= -1 if cl[op[1]] else 1
                elif g in ("cx", "cy", "cz"):
                    if op[2] in sys_q:
                        if cl[op[1]]:
                            assert op[2] not in applied
                            applied[op[2]] = {"cx": "X", "cy": "Y", "cz": "Z"}[g]
                    else:
                        assert g == "cx"
                        cl[op[2]] ^= cl[op[1]]
                else:
                    raise ValueError(g)
            sysl = built.registers["sys"]
            assert applied == {sysl[q]: pl for q, pl in string}, j
            assert sign == (1 if cf > 0 else -1)
            assert all(cl[q] == 0 for q in built.registers["pool"])


# --------------------------------------------------------------------------------------------------
# The load, and the whole shot, at reduced size (dense statevector)
# --------------------------------------------------------------------------------------------------

def test_identifier_map_benchmark(bench):
    for d in (B.D_LO, B.D_HI):
        built = bench[(d, "measured")]
        inst = built.instance
        rows = built.load["identifier_rows"]
        L = inst.L
        assert len(rows) == 2 * L - 1
        ids = set()
        for cfg in inst.configs:
            m = sum(1 << p for p in cfg)
            ids.add(tuple(bin(r & m).count("1") & 1 for r in rows))
        assert len(ids) == d


@pytest.mark.parametrize("seed", range(6))
def test_identifier_map_random(seed):
    rng = np.random.default_rng(40 + seed)
    n_modes, d = 14, int(rng.integers(5, 60))
    masks = set()
    while len(masks) < d:
        masks.add(int(rng.integers(1, 2 ** n_modes)))
    masks = sorted(masks)
    L = B.enum_width(d)
    rows = B.identifier_map(masks, n_modes, 2 * L - 1)
    assert len(rows) <= 2 * L - 1
    ids = {tuple(bin(r & m).count("1") & 1 for r in rows) for m in masks}
    assert len(ids) == d


SMALL = [dict(seed=1, n_modes=4, n_part=2, d=4, b=3), dict(seed=2, n_modes=4, n_part=2, d=5, b=3),
         dict(seed=3, n_modes=4, n_part=2, d=6, b=3), dict(seed=4, n_modes=5, n_part=2, d=3, b=4),
         dict(seed=5, n_modes=4, n_part=2, d=4, b=4)]


@pytest.mark.parametrize("variant", B.VARIANTS)
@pytest.mark.parametrize("case", SMALL, ids=lambda c: f"D{c['d']}_b{c['b']}_n{c['n_modes']}")
def test_load_small_dense(case, variant):
    """The load alone: every register as one statevector. Modes hold sum_i a_i |nu_i> with the rounded tree
    amplitudes and the signs, the Fourier register holds |F>, everything else is |0>."""
    inst = random_instance(**case)
    built = B.build_shot(inst, variant, with_insertion=False)
    c = built.circuit
    assert c.n_qubits <= 21
    psi, info = dense_run(c.ops, c.n_qubits, rng=np.random.default_rng(case["seed"]))
    ref_d = reference_for(inst)
    F = gradient_state(inst.b)
    ref = np.zeros(2 ** c.n_qubits, dtype=complex)
    sys_q, fou = built.registers["sys"], built.registers["fou"]
    assert sys_q == list(range(inst.n_modes))
    fidx = np.array([sum(((k >> j) & 1) << fou[j] for j in range(inst.b)) for k in range(2 ** inst.b)])
    for s in np.flatnonzero(ref_d["psi"]):
        ref[s | fidx] = ref_d["psi"][s] * F
    assert phase_align(psi, ref) < TOL
    assert info["max_dev_p_half"] < TOL


@pytest.mark.parametrize("variant", B.VARIANTS)
@pytest.mark.parametrize("case", [SMALL[0], SMALL[1], SMALL[2], SMALL[4]],
                         ids=lambda c: f"D{c['d']}_b{c['b']}_n{c['n_modes']}")
def test_full_shot_small_dense(case, variant):
    """The whole shot as one statevector, 18 to 21 qubits: <Z> of the test qubit equals (<O> - c_0)/lambda'."""
    inst = random_instance(**case)
    built = B.build_shot(inst, variant)
    c = built.circuit
    assert c.n_qubits <= 21
    psi, info = dense_run(c.ops, c.n_qubits, rng=np.random.default_rng(case["seed"] + 50))
    ref = reference_for(inst)
    assert abs(built.c0 - ref["c0"]) < 1e-12 and abs(built.lam - ref["lam"]) < 1e-12
    assert abs((1 - 2 * info["p_one"]) - ref["z"]) < TOL
    assert info["max_dev_p_half"] < TOL


@pytest.mark.parametrize("variant", B.VARIANTS)
@pytest.mark.parametrize("case", [dict(seed=21, n_modes=10, n_part=3, d=37, b=8, n_offdiag=5),
                                  dict(seed=22, n_modes=12, n_part=4, d=64, b=9, n_offdiag=4),
                                  dict(seed=23, n_modes=9, n_part=2, d=23, b=7, n_offdiag=6),
                                  dict(seed=24, n_modes=16, n_part=4, d=20, b=7, n_offdiag=5)],
                         ids=["D37", "D64", "D23", "D20_16modes"])
def test_full_shot_midsize_from_qasm(case, variant):
    """Random instances with 44 to 54 qubits, run from the exported text by the second checker. The last one
    has more modes than identifier bits, so the identifier map is a true compression."""
    inst = random_instance(**case)
    built = B.build_shot(inst, variant)
    res = V.run_text(B.to_qasm(built.circuit), inst.configs, inst.amps, inst.o, seed=case["seed"])
    assert res["passed"], res
    if inst.n_modes <= 12:                             # dense Fock-space reference of this file as well
        assert abs(res["checks"]["z_test_circuit"] - reference_for(inst)["z"]) < TOL
    else:
        assert built.load["n_id"] == 2 * inst.L - 1 < inst.n_modes


MUTATIONS = ["drop_first_ccx", "drop_last_ccx", "negate_rz_prepare", "negate_rz_fourier", "retarget_cx",
             "drop_sign_z", "swap_s_sdg", "drop_x", "drop_identifier_cx", "pauli_swap", "drop_adder_cx"]


@pytest.mark.parametrize("mutation", MUTATIONS)
def test_single_faults_are_caught(mutation):
    """One altered gate in a 32-qubit random instance fails the whole-circuit check (run from the text)."""
    inst = random_instance(seed=31, n_modes=6, n_part=2, d=11, b=6, n_offdiag=4)
    built = B.build_shot(inst, "toffoli")
    c = built.circuit
    ops, labels = list(c.ops), list(c.labels)

    def where(pred):
        return [i for i, (op, lab) in enumerate(zip(ops, labels)) if pred(op, lab)]

    def drop(i):
        del ops[i], labels[i]
    if mutation == "drop_first_ccx":
        drop(where(lambda op, lab: op[0] == "ccx" and lab.startswith("load.s5"))[0])
    elif mutation == "drop_last_ccx":
        drop(where(lambda op, lab: op[0] == "ccx" and lab == "insertion.select")[-1])
    elif mutation == "negate_rz_prepare":
        i = where(lambda op, lab: op[0] == "rz" and lab == "insertion.prepare")[-1]
        ops[i] = ("rz", ops[i][1], -ops[i][2])
    elif mutation == "negate_rz_fourier":
        i = where(lambda op, lab: op[0] == "rz" and lab == "fourier_state")[-1]
        ops[i] = ("rz", ops[i][1], -ops[i][2])
    elif mutation == "retarget_cx":
        i = where(lambda op, lab: op[0] == "cx" and lab == "load.s2.lookup")[1]
        ops[i] = ("cx", ops[i][1], (ops[i][2] + 1) % inst.n_modes)
    elif mutation == "drop_sign_z":
        drop(where(lambda op, lab: op[0] == "z" and lab == "load.s2.lookup")[0])
    elif mutation == "swap_s_sdg":
        i = where(lambda op, lab: op[0] == "sdg" and lab.endswith(".rotate"))[-1]
        ops[i] = ("s", ops[i][1])
    elif mutation == "drop_x":
        drop(where(lambda op, lab: op[0] == "x" and lab.startswith("load.s1") and lab.endswith("lookup"))[-1])
    elif mutation == "drop_identifier_cx":
        drop(where(lambda op, lab: op[0] == "cx" and lab == "load.s34.identifier")[0])
    elif mutation == "pauli_swap":
        i = where(lambda op, lab: op[0] == "cy" and lab == "insertion.select")[0]
        ops[i] = ("cx",) + ops[i][1:]
    elif mutation == "drop_adder_cx":
        drop(where(lambda op, lab: op[0] == "cx" and lab == "load.s1.level2.rotate")[30])
    good = V.run_text(B.to_qasm(c), inst.configs, inst.amps, inst.o)
    assert good["passed"]
    c.ops, c.labels = ops, labels
    try:
        ok = V.run_text(B.to_qasm(c), inst.configs, inst.amps, inst.o)["passed"]
    except (AssertionError, KeyError):
        ok = False
    assert not ok, mutation


def test_missing_feed_forward_is_caught_only_on_outcome_one():
    """Measured variant, one AND erasure with its classically controlled CZ removed from the text. With every
    outcome forced to 1 the whole-circuit check fails. With every outcome 0 the fault is invisible, which is
    why the record holds a run with all outcomes 0 and a run with all outcomes 1."""
    inst = random_instance(seed=31, n_modes=6, n_part=2, d=11, b=6, n_offdiag=4)
    text = B.to_qasm(B.build_shot(inst, "measured").circuit)
    lines = text.splitlines()
    i0 = lines.index("// block load.s5.erase")
    k = next(i for i in range(i0, len(lines)) if lines[i].startswith("if (m)"))
    lines[k] = "if (m) { " + lines[k].split(";")[1].strip() + "; }"
    assert lines[k].startswith("if (m) { x ")
    bad = "\n".join(lines) + "\n"

    def passes(txt, forced):
        try:
            return V.run_text(txt, inst.configs, inst.amps, inst.o, forced=forced)["passed"]
        except (AssertionError, KeyError):
            return False
    assert passes(text, 0) and passes(text, 1)
    assert passes(bad, 0)
    assert not passes(bad, 1)


# --------------------------------------------------------------------------------------------------
# The benchmark circuits: structure, counts, files, full-size runs
# --------------------------------------------------------------------------------------------------

def test_gate_set_and_registers(bench, model):
    for (d, variant), built in bench.items():
        c = built.circuit
        cnt = B.count_gates(c)                       # raises on any gate outside the set
        assert cnt["measure"] == 1
        assert (cnt["and_erasure"] == 0) == (variant == "toffoli")
        L = math.ceil(math.log2(d))
        assert built.instance.b == 13 == model["r"].intermediates["load_angle"][float(d) if d == 100 else d]["b"]
        sizes = {k: v[1] for k, v in c.regs.items()}
        assert sizes == dict(sys=40, enum=L, pool=max(25, 4 * L - 3), fou=13, test=1, addr=5)
        assert B.used_qubits(c) == c.n_qubits == 40 + L + max(25, 4 * L - 3) + 13 + 1 + 5


def test_instances_are_the_model_range(model):
    a = model["a"]
    assert (B.D_LO, B.D_HI) == (int(a.d_plausible.lo), int(a.d_amplitudes.value))
    assert model["r"].intermediates["d_range"] == (100.0, 600)


def test_counts_closed_form(bench):
    """Walked Toffoli counts equal the sums over the trimmed trees. Rotations: 10 in the Fourier state plus
    the rotation-tree angles that are not multiples of pi/4."""
    for (d, variant), built in bench.items():
        L, b = built.instance.L, built.instance.b
        mult = 2 if variant == "toffoli" else 1
        n_pref = [math.ceil(d / 2 ** (L - l)) for l in range(L)]
        s1_lookup = sum(2 * max(n - 2, 0) for n in n_pref)
        blocks = B.count_by_block(built.circuit)
        tof = lambda prefix, suffix="": sum(v["toffoli"] for k, v in blocks.items()
                                            if k.startswith(prefix) and k.endswith(suffix))
        assert tof("load.s1", "lookup") == s1_lookup * mult
        assert tof("load.s1", "rotate") == L * (b - 1) * mult
        assert tof("load.s2") == (d - 2) * mult
        assert tof("load.s5") == (d - 1) * (2 * L - 2) * mult
        assert tof("insertion.select") == 23 * mult
        assert tof("load.s34") == tof("load.s6") == tof("insertion.prepare") == tof("fourier") == 0
        cnt = B.count_gates(built.circuit)
        assert cnt["toffoli"] == (s1_lookup + L * (b - 1) + d - 2 + (d - 1) * (2 * L - 2) + 23) * mult
        assert cnt["and_erasure"] == (cnt["toffoli"] if variant == "measured" else 0)
        assert cnt["t"] == 1
        assert blocks["insertion.prepare"]["rot"] == blocks["insertion.unprepare"]["rot"]
        assert cnt["rot"] == 10 + 2 * blocks["insertion.prepare"]["rot"]


@pytest.mark.parametrize("variant", B.VARIANTS)
def test_toffoli_closed_form_equals_walk(bench, variant):
    """The closed form used to scan D equals the walked count, at both benchmark sizes and at 12 other D."""
    for d in (B.D_LO, B.D_HI):
        built = bench[(d, variant)]
        assert B.toffoli_closed_form(d, 13, 24, variant=variant)["total"] == B.count_gates(built.circuit)["toffoli"]
    for d in (2, 3, 4, 5, 7, 8, 9, 16, 17, 31, 33, 47):
        inst = random_instance(seed=d, n_modes=12, n_part=3, d=d, b=6, n_offdiag=3)
        built = B.build_shot(inst, variant)
        cf = B.toffoli_closed_form(d, 6, len(built.terms), n_modes=12, variant=variant)
        assert cf["total"] == B.count_gates(built.circuit)["toffoli"], d


def test_counts_json_is_current():
    """counts.json equals a fresh count: integers and strings exactly, floats to 1e-9 relative (json_diff).
    An exact comparison of the floats fails on a second machine in the ninth digit of
    load_infidelity_from_angle_rounding, which is 1 minus a number near 1."""
    import count as C
    stored = json.loads((HERE / "counts.json").read_text())
    fresh = json.loads(json.dumps(C.compute()))
    assert json_diff(stored, fresh) == []


def test_json_diff_sees_count_changes():
    """The tolerant comparison still fails for a changed integer, a float moved by 1e-6, a missing key and
    an integer stored where a float was, and it passes for a float moved in the last digits."""
    a = dict(n=1571, t=11777.115395857687, inf=3.991778155798542e-07, name="x", sub=[1, 2.5, dict(k=True)])
    assert json_diff(a, json.loads(json.dumps(a))) == []
    assert json_diff(a, dict(a, inf=3.991778149137204e-07, t=11777.115395857689)) == []
    assert len(json_diff(a, dict(a, n=1572))) == 1
    assert len(json_diff(a, dict(a, t=11777.115395857687 * (1 + 1e-6)))) == 1
    assert len(json_diff(a, dict(a, inf=4.0e-07))) == 1
    assert len(json_diff(a, dict(a, sub=[1, 2.5, dict(k=False)]))) == 1
    assert len(json_diff(a, dict(a, sub=[1, 2.5]))) == 1
    assert len(json_diff(a, {k: v for k, v in a.items() if k != "name"})) == 1
    assert len(json_diff(a, dict(a, name="y"))) == 1
    assert len(json_diff(dict(n=1), dict(n=True))) == 1


def test_qasm_files_are_current(bench):
    for (d, variant), built in bench.items():
        assert (HERE / B.qasm_name(d, variant)).read_text() == B.to_qasm(built.circuit)


def test_qasm_recount_equals_walk(bench):
    for (d, variant), built in bench.items():
        rc = V.recount(V.parse_qasm((HERE / B.qasm_name(d, variant)).read_text()))
        cnt = B.count_gates(built.circuit)
        assert (rc["ccx"], rc["rz"], rc["t"], rc["and_erasure"], rc["measure"], rc["clifford"]) == \
            (cnt["toffoli"], cnt["rot"], cnt["t"], cnt["and_erasure"], cnt["measure"],
             cnt["clifford"] + cnt["and_erasure"])        # the H of each AND erasure is a statement


@pytest.mark.parametrize("variant", B.VARIANTS)
def test_qasm_loads_in_qiskit(variant):
    from qiskit import qasm3
    inst = random_instance(seed=2, n_modes=4, n_part=2, d=5, b=4)
    built = B.build_shot(inst, variant)
    qc = qasm3.loads(B.to_qasm(built.circuit))
    assert qc.num_qubits == built.circuit.n_qubits
    names = [ins.operation.name for ins in qc.data]
    cnt = B.count_gates(built.circuit)
    assert names.count("ccx") == cnt["toffoli"] and names.count("rz") == cnt["rot"]
    assert names.count("if_else") == cnt["and_erasure"]
    assert names.count("measure") == cnt["and_erasure"] + 1


def test_benchmark_d100_whole_file_toffoli():
    """The 91-qubit file, every register, from the text. No measurement before the readout."""
    out = V.check_file(100, "toffoli", verbose=False)
    r = out["runs"][0]
    assert out["passed"] and r["qubits"] == 91 and r["worst_deviation"] < TOL
    assert out["select"]["cases"] == 48


def test_benchmark_d100_whole_file_measured():
    """The 91-qubit file with its 1,571 mid-circuit measurements sampled."""
    out = V.check_file(100, "measured", seeds=1, verbose=False, forced_runs=False)
    r = out["runs"][0]
    assert out["passed"] and r["mid_measurements"] == out["recount"]["and_erasure"] == 1571
    assert r["max_dev_p_half"] < TOL


@pytest.mark.parametrize("fault", ["drop_erase_ccx", "angle_bit", "wrong_config_bit"])
def test_benchmark_d100_text_faults_are_caught(fault):
    """One changed line in the 91-qubit Toffoli-variant text fails the whole-file check."""
    lines = (HERE / B.qasm_name(100, "toffoli")).read_text().splitlines()
    start = {lab: i for i, lab in ((i, ln[9:]) for i, ln in enumerate(lines) if ln.startswith("// block "))}
    if fault == "drop_erase_ccx":
        i0 = start["load.s5.erase"]
        k = [i for i in range(i0, start["load.s6.unidentifier"]) if lines[i].startswith("ccx")][700]
        del lines[k]
    elif fault == "angle_bit":
        i0 = start["load.s1.level5.lookup"]
        k = [i for i in range(i0, start["load.s1.level5.rotate"]) if lines[i].startswith("cx") and "pool[3]" in lines[i]][0]
        lines[k] = lines[k].replace("pool[3]", "pool[2]")
    elif fault == "wrong_config_bit":
        i0 = start["load.s2.lookup"]
        k = [i for i in range(i0, start["load.s34.identifier"]) if lines[i].startswith("cx") and "sys[" in lines[i]][150]
        q = int(lines[k].split("sys[")[1].split("]")[0])
        lines[k] = lines[k].replace(f"sys[{q}]", f"sys[{(q + 4) % 40}]")
    inst = V.load_instance(100)
    try:
        res = V.run_text("\n".join(lines) + "\n", inst["configs"], inst["amps"], V.dipole_matrix())
        ok = res["passed"]
    except (AssertionError, KeyError):
        ok = False
    assert not ok


# --------------------------------------------------------------------------------------------------
# Added after the second review
# --------------------------------------------------------------------------------------------------

def test_benchmark_d600_whole_file_toffoli():
    """The 106-qubit file, every register, from the text, with the checkpoints after steps 1, 2 and 6. About
    40 s and 1.2 GB. Before this test no generator output above D = 100 was simulated inside pytest."""
    out = V.check_file(600, "toffoli", verbose=False)
    r = out["runs"][0]
    assert out["passed"] and r["qubits"] == 106 and r["worst_deviation"] < TOL
    assert out["recount"]["ccx"] == 25382 and out["select"]["cases"] == 48


LOAD_2_TO_6 = ("load.s2.lookup", "load.s34.identifier", "load.s5.erase", "load.s6.unidentifier")


def block_ops(c: B.Circuit, labels) -> list:
    idx = [i for i, lab in enumerate(c.labels) if lab in labels]
    assert idx == list(range(idx[0], idx[-1] + 1)), "the blocks are contiguous"
    return [c.ops[i] for i in idx]


def steps_2_to_6_wrong_rows(ops, built: B.Built, d: int) -> np.ndarray:
    """Steps 2 to 6 on every index value i < D as a basis state |0>_sys |i>_enum |0>_pool. Reference from
    the data file: the modes hold nu_i, every other qubit is 0, and the sign is the sign of alpha_i.
    Returns the indices whose output or sign differs."""
    ref = V.load_instance(d)                              # read from the JSON file, not through build.py
    c = built.circuit
    enum, sys_q = built.registers["enum"], built.registers["sys"]
    L = len(enum)
    idx = np.arange(d)
    bits = np.zeros((d, c.n_qubits), dtype=np.int64)
    for t in range(L):
        bits[:, enum[t]] = (idx >> (L - 1 - t)) & 1       # enum[0] is the most significant bit
    try:
        out, sign = classical_run_signed(ops, bits)
    except AssertionError:                                # an AND erased on a wrong value
        return idx
    expect = np.zeros_like(bits)
    for i, cfg in enumerate(ref["configs"]):
        expect[i, [sys_q[p] for p in cfg]] = 1
    bad = (out != expect).any(axis=1) | (sign != np.where(ref["amps"] < 0, -1, 1))
    return np.flatnonzero(bad)


@pytest.mark.parametrize("variant", B.VARIANTS)
@pytest.mark.parametrize("d", [B.D_LO, B.D_HI])
def test_load_steps_2_to_6_every_index_full_size(bench, d, variant):
    """Full size, both instances: |i> -> sign(alpha_i) |nu_i> with index, identifier and workspace back in
    |0>, for every i < D. Since these blocks hold no H and no rotation, each index value stays a basis
    state, and the map on the superposition of step 1 follows by linearity."""
    built = bench[(d, variant)]
    ops = block_ops(built.circuit, LOAD_2_TO_6)
    assert {op[0] for op in ops} <= {"x", "cx", "ccx", "z", "mand"}
    assert len(steps_2_to_6_wrong_rows(ops, built, d)) == 0


@pytest.mark.parametrize("fault", ["drop_sign_z_large_index", "erase_skips_index_bit_7", "erase_drops_one_flip"])
def test_d600_load_faults_are_caught(bench, fault):
    """Single faults that exist only at D = 600 (index above 100, index bits beyond the seventh)."""
    built = bench[(B.D_HI, "toffoli")]
    c = built.circuit
    ops = block_ops(c, LOAD_2_TO_6)
    enum = built.registers["enum"]
    if fault == "drop_sign_z_large_index":               # the sign of one configuration with a large index
        k = [i for i, op in enumerate(ops) if op[0] == "z"][-1]
        ops = ops[:k] + ops[k + 1:]
        n_bad = 1
    elif fault == "erase_skips_index_bit_7":             # step 5 flips only the first 7 index bits
        ops = [op for op in ops if not (op[0] == "cx" and op[2] in enum[7:] and op[1] not in enum)]
        n_bad = None
    else:                                                # one index keeps one bit
        k = [i for i, op in enumerate(ops) if op[0] == "cx" and op[2] == enum[8]][-1]
        ops = ops[:k] + ops[k + 1:]
        n_bad = 1
    bad = steps_2_to_6_wrong_rows(ops, built, B.D_HI)
    assert len(bad) >= 1 and (n_bad is None or len(bad) == n_bad)
    assert bad.max() >= 128                              # the fault touches no index a D = 100 circuit has


def reference_angle_integers(abs_amps, L: int, b: int) -> list:
    """x[l][p] for every prefix p of level l, from the definition: the nearest integer to alpha 2^b / (2 pi),
    alpha = atan2(sqrt(weight of the upper half), sqrt(weight of the lower half))."""
    w = np.zeros(2 ** L)
    w[:len(abs_amps)] = np.asarray(abs_amps, dtype=float) ** 2
    out = []
    for l in range(L):
        span = 2 ** (L - l)
        row = []
        for p in range(2 ** l):
            lo, hi = w[p * span: p * span + span // 2].sum(), w[p * span + span // 2: (p + 1) * span].sum()
            alpha = math.atan2(math.sqrt(hi), math.sqrt(lo)) if lo + hi > 0 else 0.0
            row.append(int(np.rint(alpha * 2 ** b / (2 * math.pi))))
        out.append(row)
    return out


def step1_lookup_wrong(built: B.Built, d: int, level: int, ops_lookup=None, ops_unlookup=None) -> np.ndarray:
    """The angle lookup of one level on every prefix that holds an index below D: the angle register must
    hold the reference integer with index bits and carries unchanged, and the second lookup must clear it.
    Returns the prefixes that fail."""
    ref = V.load_instance(d)
    c = built.circuit
    enum, pool = built.registers["enum"], built.registers["pool"]
    L, b = len(enum), len(built.registers["fou"])
    xs = reference_angle_integers(np.abs(ref["amps"]), L, b)[level]
    n_pref = math.ceil(d / 2 ** (L - level))
    assert not any(xs[n_pref:])                           # prefixes with no index below D have no weight
    pref = np.arange(n_pref)
    bits = np.zeros((n_pref, c.n_qubits), dtype=np.int64)
    for t in range(level):
        bits[:, enum[t]] = (pref >> (level - 1 - t)) & 1
    look = block_ops(c, (f"load.s1.level{level}.lookup",)) if ops_lookup is None else ops_lookup
    unlook = block_ops(c, (f"load.s1.level{level}.unlookup",)) if ops_unlookup is None else ops_unlookup
    expect = bits.copy()
    for j in range(b):
        expect[:, pool[j]] = (np.array(xs[:n_pref]) >> j) & 1          # angle register, weight 2^j
    try:
        mid, s1 = classical_run_signed(look, bits)
        end, s2 = classical_run_signed(unlook, expect)
    except AssertionError:
        return pref
    bad = (mid != expect).any(axis=1) | (end != bits).any(axis=1) | (s1 != 1) | (s2 != 1)
    return np.flatnonzero(bad)


@pytest.mark.parametrize("variant", B.VARIANTS)
@pytest.mark.parametrize("d", [B.D_LO, B.D_HI])
def test_step1_angle_lookups_full_size(bench, d, variant):
    """Every angle the two benchmark instances look up (100 and 600 prefixes over 7 and 10 levels) against
    the rounded angle from the definition. The rotation that consumes the angle is the same gate list at
    every level and is tested on all grid angles at b = 5 and through the 13-bit adder."""
    built = bench[(d, variant)]
    for level in range(built.instance.L):
        assert len(step1_lookup_wrong(built, d, level)) == 0, level
    rot = [[op for op, lab in zip(built.circuit.ops, built.circuit.labels) if lab == f"load.s1.level{l}.rotate"]
           for l in range(built.instance.L)]
    strip = lambda ops, tgt: [tuple("T" if q == tgt else q for q in op) for op in ops]      # noqa: E731
    enum = built.registers["enum"]
    assert all(strip(rot[l], enum[l]) == strip(rot[0], enum[0]) for l in range(built.instance.L))


def test_d600_angle_bit_fault_is_caught(bench):
    """One wrong angle bit at level 9, which exists only at D = 600."""
    built = bench[(B.D_HI, "toffoli")]
    c = built.circuit
    pool = built.registers["pool"]
    look = block_ops(c, ("load.s1.level9.lookup",))
    k = [i for i, op in enumerate(look) if op[0] == "cx" and op[2] == pool[0]][5]
    bad = step1_lookup_wrong(built, B.D_HI, 9, ops_lookup=look[:k] + look[k + 1:])
    assert len(bad) == 1


# (D, variant): qubits, Toffolis, rz, fixed T, T total, T-depth. Literal values, also quoted in the README.
# T totals at 4 T per AND since the ruling of 2026-12-20 (11777.1, 89617.1, 22774.1, 178454.1 at 7 T).
PINNED = {(100, "measured"): (91, 1571, 48, 1, 7064.1, 1822.7),
          (600, "measured"): (106, 12691, 48, 1, 51544.1, 12909.7),
          (100, "toffoli"): (91, 3142, 48, 1, 13348.1, 3354.7),
          (600, "toffoli"): (106, 25382, 48, 1, 102308.1, 25564.7)}
C_T_48 = 16.2316                       # 1.15 log2(1 / sqrt(1e-2 / 48)) + 9.2
# without PREPARE-dagger: rz, c_T, T total, T-depth
PINNED_NO_UNPREPARE = {(100, "measured"): (29, 15.8136, 6743.6, 1578.8),
                       (600, "measured"): (29, 15.8136, 51223.6, 12665.8),
                       (100, "toffoli"): (29, 15.8136, 13027.6, 3110.8),
                       (600, "toffoli"): (29, 15.8136, 101987.6, 25320.8)}


def test_t_totals_c_t_and_depths_are_pinned(bench):
    """T totals, c_T and T-depth against literal values, by three routes: the common.py functions applied
    to the walked gate counts, the rule written out here, and count.py's own functions and stored file.
    A change of the T per AND (4 since the ruling of 2026-12-20), of N_rot in c_T, or of the depth walker
    fails here."""
    import count as C
    stored = json.loads((HERE / "counts.json").read_text())
    assert common.EPS_SYN == 1e-2 and common.T_PER_TOFFOLI["and"] == 4 and stored["conventions"]["t_per_toffoli"] == 4
    for (d, variant), (nq, tof, rot, tfix, t_total, depth) in PINNED.items():
        c = bench[(d, variant)].circuit
        cnt = B.count_gates(c)
        assert (c.n_qubits, cnt["toffoli"], cnt["rot"], cnt["t"]) == (nq, tof, rot, tfix)
        c_t = common.t_per_rotation(common.eps_rot_for(rot, common.EPS_SYN))
        assert abs(c_t - C_T_48) < 1e-4
        assert abs(c_t - (1.15 * math.log2(1 / math.sqrt(1e-2 / rot)) + 9.2)) < 1e-12
        total = common.toffoli_t(tof, "and") + rot * c_t + tfix
        assert abs(total - (4 * tof + rot * c_t + tfix)) < 1e-9 and abs(total - t_total) < 0.05
        tt = C.t_total(cnt["rot"], cnt["t"], cnt["toffoli"])
        assert abs(tt["t_total"] - total) < 1e-9 and abs(tt["c_t"] - c_t) < 1e-12
        w = C.walk(bench[(d, variant)])
        s = stored["circuit"][f"D{d}_{variant}"]
        for rec in (w, s):
            assert (rec["logical_qubits"], rec["n_toffoli"], rec["n_rot"], rec["n_t_fixed"]) == (nq, tof, rot, tfix)
            assert abs(rec["t_total"] - t_total) < 0.05 and abs(rec["c_t"] - C_T_48) < 1e-4
            assert abs(rec["t_depth"] - depth) < 0.05
            assert abs(sum(g["t_total"] for g in rec["groups"].values()) - rec["t_total"]) < 1e-6
        assert abs(B.weighted_depth(c, 1.0, 1.0, c_t) - depth) < 0.05


def test_weighted_depth_hand_example():
    """A circuit whose longest path is worked out by hand (times in the comments, rotation weight 5)."""
    c = B.Circuit()
    q = c.reg("q", 8)
    c.add("ccx", q[0], q[1], q[2])       # q0 q1 q2 at 1
    c.add("ccx", q[3], q[4], q[5])       # q3 q4 q5 at 1, in parallel with the first
    c.add("ccx", q[2], q[5], q[6])       # q2 q5 q6 at 2
    c.add("rz", q[7], 0.3)               # q7 at 5
    c.add("cx", q[7], q[6])              # no time, but q6 waits for q7: both at 5
    c.add("t", q[6])                     # q6 at 6
    c.add("mand", q[0], q[1], q[2])      # no time: q0 q1 q2 at max(1, 1, 2) = 2
    c.add("t", q[0])                     # q0 at 3
    assert B.weighted_depth(c, 1.0, 1.0, 5.0) == 6.0
    assert B.weighted_depth(c, 1.0, 0.0, 0.0) == 2.0       # Toffoli layers only
    assert B.weighted_depth(c, 0.0, 1.0, 0.0) == 1.0       # T layers only
    assert B.weighted_depth(c, 0.0, 0.0, 5.0) == 5.0
    serial = B.Circuit()
    s = serial.reg("s", 3)
    for _ in range(4):
        serial.add("ccx", s[0], s[1], s[2])
        serial.add("t", s[2])
    assert B.weighted_depth(serial, 1.0, 1.0, 1.0) == 8.0   # one chain: the depth is the gate count


def test_reviewer_recount_equals_counts_json():
    """The reviewer's parser and walkers (independent_check.py, no code shared with build.py or count.py)
    applied to the four files on disk: qubits, gate counts, T totals, c_T, T-depth and the per-block
    groups against counts.json."""
    import independent_check as R
    rec = R.check_counts()
    assert rec["recount_matches"], rec["mismatches"]
    assert sum(v["items_compared"] for v in rec["files"].values()) == 164
    for (d, variant), (nq, tof, rot, tfix, t_total, depth) in PINNED.items():
        f = rec["files"][f"D{d}_{variant}"]
        assert (f["qubits_declared"], f["ccx"], f["rz"], f["t_tdg"]) == (nq, tof, rot, tfix)
        assert abs(f["t_total"] - t_total) < 0.05 and abs(f["t_depth"] - depth) < 0.05


def test_rotations_near_a_multiple_of_quarter_pi(bench):
    """14 of the 48 rz are within eps_rot of a Clifford or T gate (half the angle distance to the nearest
    multiple of pi/4): the 6 smallest of the Fourier state and 8 in the PREPARE pair. They are counted as
    arbitrary rotations. Read from the exported text."""
    import count as C
    for (d, variant), built in bench.items():
        parsed = V.parse_qasm((HERE / B.qasm_name(d, variant)).read_text())
        eps = common.eps_rot_for(48, common.EPS_SYN)
        near = {}
        for lab, sts in parsed["blocks"]:
            for st in sts:
                if st[0] == "g" and st[1] == "rz":
                    k = st[3] / (math.pi / 4)
                    if abs(k - round(k)) * (math.pi / 4) / 2 < eps:
                        near[lab] = near.get(lab, 0) + 1
        assert near == {"fourier_state": 6, "insertion.prepare": 4, "insertion.unprepare": 4}
        assert C.near_quarter_multiples(built.circuit, eps) == 14


@pytest.mark.parametrize("variant", B.VARIANTS)
def test_rotations_near_a_multiple_of_quarter_pi_without_prepare_dagger(variant):
    """The executed Hadamard-test shot has 29 rz and a looser eps_rot = sqrt(eps_syn / 29) = 0.0186. 12 of the 29
    are within it of a Clifford or T gate: the 6 smallest of the Fourier state and 6 in PREPARE. This is the 12 of
    the paper's 'counting 12 near-Clifford+T rotations as arbitrary'. Read from the exported text and from
    counts.json."""
    import count as C
    parsed = V.parse_qasm((HERE / B.qasm_name(B.D_HI, variant, unprepare=False)).read_text())
    eps = common.eps_rot_for(29, common.EPS_SYN)
    near, n_rz = {}, 0
    for lab, sts in parsed["blocks"]:
        for st in sts:
            if st[0] == "g" and st[1] == "rz":
                n_rz += 1
                k = st[3] / (math.pi / 4)
                if abs(k - round(k)) * (math.pi / 4) / 2 < eps:
                    near[lab] = near.get(lab, 0) + 1
    assert n_rz == 29 and near == {"fourier_state": 6, "insertion.prepare": 6}
    rec = json.loads((HERE / "counts.json").read_text())["without_prepare_dagger"]["circuit"]
    assert all(w["n_rot_within_eps_rot_of_quarter_pi"] == 12 for w in rec.values())
    for d in (B.D_LO, B.D_HI):
        c = B.benchmark_circuit(d, variant, unprepare=False).circuit
        assert C.near_quarter_multiples(c, eps) == 12


@pytest.mark.parametrize("variant", B.VARIANTS)
@pytest.mark.parametrize("case", [SMALL[0], SMALL[2]], ids=lambda c: f"D{c['d']}_b{c['b']}_n{c['n_modes']}")
def test_shot_without_unprepare_small_dense(case, variant):
    """PREPARE-dagger acts on the address register after the controlled SELECT. The shot built without it
    is the same gate list minus that block and gives the same <Z>."""
    inst = random_instance(**case)
    full, cut = B.build_shot(inst, variant), B.build_shot(inst, variant, unprepare=False)
    kept = [(op, lab) for op, lab in zip(full.circuit.ops, full.circuit.labels) if lab != "insertion.unprepare"]
    assert kept == list(zip(cut.circuit.ops, cut.circuit.labels)) and len(kept) < len(full.circuit.ops)
    assert cut.circuit.n_qubits == full.circuit.n_qubits
    psi, info = dense_run(cut.circuit.ops, cut.circuit.n_qubits, rng=np.random.default_rng(case["seed"] + 70))
    assert abs((1 - 2 * info["p_one"]) - reference_for(inst)["z"]) < TOL
    addr = cut.registers["addr"]
    idx = np.arange(len(psi))
    p_addr0 = float(np.sum(np.abs(psi[sum((idx >> q) & 1 for q in addr) == 0]) ** 2))
    assert p_addr0 < 1 - 1e-3                              # the address register is not returned to |0>


def test_benchmark_without_unprepare_counts(bench):
    """Counts of the four benchmark shots without PREPARE-dagger, against literal values, and their text:
    the exported file with the block `insertion.unprepare` removed."""
    import independent_check as R
    stored = json.loads((HERE / "counts.json").read_text())["without_prepare_dagger"]
    for (d, variant), (rot, c_t_ref, t_ref, depth_ref) in PINNED_NO_UNPREPARE.items():
        cut = B.benchmark_circuit(d, variant, unprepare=False).circuit
        cnt = B.count_gates(cut)
        full = B.count_gates(bench[(d, variant)].circuit)
        assert cnt["rot"] == rot == full["rot"] - 19 and cnt["toffoli"] == full["toffoli"] and cnt["t"] == 1
        c_t = common.t_per_rotation(common.eps_rot_for(rot, common.EPS_SYN))
        total = common.toffoli_t(cnt["toffoli"], "and") + rot * c_t + cnt["t"]
        assert abs(c_t - c_t_ref) < 1e-4 and abs(total - t_ref) < 0.05
        assert abs(B.weighted_depth(cut, 1.0, 1.0, c_t) - depth_ref) < 0.05
        s = stored["circuit"][f"D{d}_{variant}"]
        assert s["n_rot"] == rot and abs(s["t_total"] - t_ref) < 0.05 and abs(s["t_depth"] - depth_ref) < 0.05
        assert abs(s["t_saved"] - 320.5) < 0.05
        text = (HERE / B.qasm_name(d, variant)).read_text()
        cut_text = B.without_block(text, "insertion.unprepare")
        assert B.to_qasm(cut) == cut_text != text
        prog = R.parse(cut_text)                           # the reviewer's parser and walkers on that text
        rc = R.recount(prog)
        assert (rc["rz"], rc["ccx"], rc["t"], rc["qubits_declared"]) == (rot, cnt["toffoli"], 1, cut.n_qubits)
        assert abs(R.t_total(rc["rz"], rc["t"], rc["ccx"])["t_total"] - t_ref) < 0.05
        assert abs(R.t_depth(prog, c_t) - depth_ref) < 0.05
    # the same block in the model. Since the ruling of 2026-12-19 the model's Hadamard-test shot has no
    # PREPARE-dagger: the block is the 31 rotations between its shot with the PREPARE pair and its headline.
    m = stored["model_prepare_dagger"]
    for d in ("100", "600"):
        assert m[d]["rot"] == 31 and abs(m[d]["t_saved"] - 532.76) < 0.05
        assert abs(m[d]["c_t_with"] - 16.5679) < 1e-4 and abs(m[d]["c_t_without"] - 16.1008) < 1e-4
    assert abs(m["100"]["t_saved_fraction"] - 0.0712) < 5e-4 and abs(m["600"]["t_saved_fraction"] - 0.0103) < 5e-4   # 0.0437, 0.0059 at 7 T
    # before the ruling the model counted the block at its Gamma = 128 bound
    m = stored["model_prepare_dagger_before_ruling"]["gamma128"]
    assert m["rot"] == 127 and abs(m["t"] - 2236.9) < 0.05
    assert stored["model_prepare_dagger_before_ruling"]["gamma24"]["rot"] == 31


# Model values and circuit-over-model ratios after the ruling of 2026-12-19, literal, also quoted in the
# README. (D, variant): model T total, circuit / model, for the shot without PREPARE-dagger beside the model's
# Hadamard-test shot and for the exported files beside the model's shot with the PREPARE pair. The toffoli
# variant is set beside the model's record with every AND erased by a second Toffoli.
# At 4 T per AND since the ruling of 2026-12-20. At 7 T the model was 11658.1 / 89498.1 (Hadamard test) and
# 12190.9 / 90030.9 (with the pair), and the ratios 0.9827 / 0.9977 and 0.9661 / 0.9954.
PINNED_MODEL_HADAMARD = {(100, "measured"): (6945.1, 0.9710), (600, "measured"): (51425.1, 0.9961),
                         (100, "toffoli"): (13229.1, 0.9848), (600, "toffoli"): (102189.1, 0.9980)}
PINNED_MODEL_BLOCK_ENCODING = {(100, "measured"): (7477.9, 0.9447), (600, "measured"): (51957.9, 0.9920),
                               (100, "toffoli"): (13761.9, 0.9699), (600, "toffoli"): (102721.9, 0.9960)}


def test_model_values_and_ratios_after_the_ruling(model):
    """counts.json against the model as it stands since the ruling of 2026-12-19, and against literal values.
    Every Toffoli line item of the circuit equals the model's. The rotation tree and c_T are what remains."""
    stored = json.loads((HERE / "counts.json").read_text())
    m, a, r = model["m"], model["a"], model["r"]
    im = r.intermediates
    sm = stored["model"]
    assert sm["hard_ops"] == pytest.approx(list(r.hard_ops), rel=1e-12)
    assert sm["hard_ops"] == pytest.approx([6945.1332, 51425.1332], abs=1e-3)
    assert sm["hard_ops_block_encoding"] == pytest.approx([7477.8905, 51957.8905], abs=1e-3)
    assert sm["hard_ops_toffoli_erasure"] == pytest.approx([13229.1332, 102189.1332], abs=1e-3)
    assert (sm["d_break"], sm["d_break_block_encoding"], sm["d_break_toffoli_erasure"]) == (1075, 1069, 586)
    assert sm["gamma_dipole"] == 24 and sm["gamma_bound_record"] == 128 and sm["lq"] == [120, 170]
    rat = stored["ratios_circuit_over_model"]
    for name, pinned, section, n_rot in (
            ("hadamard_shot", PINNED_MODEL_HADAMARD, stored["without_prepare_dagger"]["circuit"], (29, 41)),
            ("block_encoding_shot", PINNED_MODEL_BLOCK_ENCODING, stored["circuit"], (48, 72))):
        prep = "insertion_prepare" if name == "hadamard_shot" else "insertion_prepare_pair"
        for (d, variant), (t_model, ratio) in pinned.items():
            key = f"D{d}_{variant}"
            ms = sm["by_d"][str(d)][name + ("" if variant == "measured" else "_toffoli_erasure")]
            fresh = m.hadamard_shot_2028(a, 24, d, erasure=variant, unprepare=name == "block_encoding_shot")
            assert abs(ms["t_total"] - fresh["t"]) < 1e-6 and abs(ms["t_total"] - t_model) < 0.05
            w, x = section[key], rat[name][key]
            assert abs(x["t_total"] - ratio) < 5e-5 and abs(w["t_total"] / ms["t_total"] - x["t_total"]) < 1e-12
            # Toffolis: the circuit equals the model in total and in every line item
            assert w["n_toffoli"] == ms["n_toffoli"] == fresh["n_toffoli"] and x["n_toffoli"] == 1.0
            for item, it in ms["items"].items():
                assert w["groups"][item]["toffoli"] == it["toffoli"], (key, item)
                assert x["items"][item]["toffoli"] in (None, 1.0)
            # rotations: the Fourier state is equal. The tree is 19 per PREPARE in the circuit and the
            # generic 31 in the model, which the ruling keeps. c_T follows the rotation count.
            assert (w["n_rot"], ms["n_rot"]) == n_rot
            assert w["groups"]["fourier_state"]["rot"] == ms["items"]["fourier_state"]["rot"] == 10
            per_tree = 1 if name == "hadamard_shot" else 2
            assert (w["groups"][prep]["rot"], ms["items"][prep]["rot"]) == (19 * per_tree, 31 * per_tree)
            assert abs(x["items"][prep]["rot"] - 19 / 31) < 1e-12
            assert abs(ms["c_t"] - common.t_per_rotation(common.eps_rot_for(n_rot[1], common.EPS_SYN))) < 1e-12
            # the whole difference in T is the rotations
            assert abs((ms["t_total"] - w["t_total"]) - (n_rot[1] * ms["c_t"] - n_rot[0] * w["c_t"])) < 1e-6
    # T-depth: the circuit's ladder against the model's AND-tree input, its ladder formula and its serial sum
    for d, comp, lad, over_comp, over_lad in ((100, 795.1, 1587.1, 1.986, 0.9948), (600, 4920.1, 12707.1, 2.574, 0.9968)):
        ms = sm["by_d"][str(d)]["hadamard_shot"]
        x = rat["hadamard_shot"][f"D{d}_measured"]
        assert abs(ms["t_depth"]["compiled"] - comp) < 0.05 and abs(ms["t_depth"]["ladder"] - lad) < 0.05
        assert abs(x["t_depth_over_compiled"] - over_comp) < 5e-4 and abs(x["t_depth_over_ladder"] - over_lad) < 5e-5
    assert sm["circuit_ladder_t_depth"] == [1578.81, 12665.81] == list(a.circuit_ladder_t_depth.value)
    for i, d in enumerate((100, 600)):
        assert abs(stored["without_prepare_dagger"]["circuit"][f"D{d}_measured"]["t_depth"]
                   - sm["circuit_ladder_t_depth"][i]) < 0.01
    # ruling 2026-12-20: the walls charge one reaction time per layer of erasure measurements. The built ladder's
    # reaction depth is the walk with each measured erasure one layer (0.0159 and 0.1268 s before), and the
    # headline takes the AND tree's reaction depth (0.0118 and 0.0896 s before)
    assert sm["built_ladder_t_shot_s"] == pytest.approx([0.0312081, 0.2533081], abs=1e-7)
    assert sm["t_shot_s"] == pytest.approx([0.0158410, 0.0983410], abs=1e-7)
    for i, d in enumerate((100, 600)):
        w = stored["without_prepare_dagger"]["circuit"][f"D{d}_measured"]
        assert abs(w["reaction_depth"] - a.circuit_ladder_reaction_depth.value[i]) < 0.01
        assert w["reaction_depth"] == stored["without_prepare_dagger"]["circuit"][f"D{d}_toffoli"]["t_depth"]
        assert w["measurement_layers_alone"] == (1569, 12675)[i]
    # largest D under the reference count
    ld = stored["largest_d_under_reference_count"]
    assert (ld["model_d_break"], ld["model_d_break_before_ruling"]) == (1075, 596) == (im["d_break"], 596)
    fits = {k: {v: x["d_fit"] for v, x in sec.items()} for k, sec in ld["circuit"].items()}
    assert fits == dict(without_prepare_dagger=dict(measured=1077, toffoli=588),          # 672, 369 at 7 T
                        exported_files=dict(measured=1073, toffoli=586))                  # 670, 368 at 7 T
    # the record of before the ruling: the exported files at 7 T over the old model
    before = stored["before_ruling_2026_12_19"]
    assert before["hard_ops"] == pytest.approx([17020.3400, 100516.3400], abs=1e-3) and before["d_break"] == 596
    old = {k: (round(v["gamma128"], 3), round(v["gamma24"], 3))
           for k, v in before["ratios_exported_files_over_model"].items()}
    assert old == dict(D100_measured=(0.692, 0.918), D600_measured=(0.892, 0.930),
                       D100_toffoli=(1.338, 1.775), D600_toffoli=(1.775, 1.853))
    assert before["by_d"]["100"]["gamma128"]["items"]["load_step1_lookups"]["toffoli"] == 256
    assert before["by_d"]["600"]["gamma128"]["items"]["insertion_prepare_pair"]["rot"] == 254


def test_exported_files_without_unprepare():
    """The two D = 600 files without PREPARE-dagger equal the generator's text, and their counts equal
    counts.json, section without_prepare_dagger."""
    stored = json.loads((HERE / "counts.json").read_text())["without_prepare_dagger"]["circuit"]
    assert B.EXPORTS_NO_UNPREPARE == ((600, "measured"), (600, "toffoli"))
    for d, variant in B.EXPORTS_NO_UNPREPARE:
        cut = B.benchmark_circuit(d, variant, unprepare=False).circuit
        text = (HERE / B.qasm_name(d, variant, unprepare=False)).read_text()
        assert text == B.to_qasm(cut)
        rc = V.recount(V.parse_qasm(text))
        s = stored[f"D{d}_{variant}"]
        assert (rc["ccx"], rc["rz"], rc["t"], rc["and_erasure"]) == \
            (s["n_toffoli"], s["n_rot"], s["n_t_fixed"], s["n_and_erasures"])
        assert B.used_qubits(cut) == s["logical_qubits"]


def test_benchmark_d100_whole_file_without_unprepare():
    """The 91-qubit text with the block removed, run whole: all checkpoints pass and <Z> is that of the
    full file."""
    text = (HERE / B.qasm_name(100, "toffoli")).read_text()
    cut = B.without_block(text, "insertion.unprepare")
    assert V.recount(V.parse_qasm(cut))["rz"] == 29
    inst = V.load_instance(100)
    res = V.run_text(cut, inst["configs"], inst["amps"], V.dipole_matrix())
    assert res["passed"] and res["qubits"] == 91
    full = V.run_text(text, inst["configs"], inst["amps"], V.dipole_matrix())
    assert abs(res["checks"]["z_test_circuit"] - full["checks"]["z_test_circuit"]) < 1e-12
