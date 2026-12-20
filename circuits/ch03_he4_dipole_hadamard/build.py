#!/usr/bin/env python3
"""Gate-level circuit for the 2028 benchmark of Chapter 3: the 4He dipole Hadamard test.

One shot is
    1. the phase-gradient (Fourier) state on b qubits,
    2. the sparse load of D configurations, |0> -> sum_i alpha_i |nu_i>, on the 40 Jordan-Wigner modes,
    3. a Hadamard test on one controlled query of the LCU block encoding of O - c_0,
       O = sum_i (1 + tau3_i)/2 j0(q r_i) at q = m_mu, c_0 = Tr(o)/2,
and the test qubit then has <Z> = (<Psi|O|Psi> - c_0) / lambda'.

Published constructions, block by block:
  load, steps 1-6            Fomichev et al., arXiv:2310.18410, "Quantum algorithm for encoding SOS states".
  load step 1                state preparation on the enumeration register with a lookup of b-bit angles and
                             additions into a phase-gradient state: Low, Kliuchnikov and Schaeffer,
                             arXiv:1812.00954, "Approach using phase gradients". Cadd = Add on |0>, Add^dagger
                             on |1> of the rotated qubit. Add^dagger is the same adder between two layers of
                             CNOTs from the rotated qubit onto the Fourier register, since ~(~y + x) = y - x.
  lookups, SELECT            unary iteration, Babbush et al., arXiv:1805.03662, Sec. III.A.
  adder, AND uncomputation   Gidney, arXiv:1709.06648 (ripple carry with temporary ANDs, n - 1 ANDs for an
                             n-bit addition mod 2^n. The AND is erased by an X-basis measurement and a
                             classically controlled CZ).
  load steps 3-6             the linear map of Lemma III.1 of arXiv:2310.18410 is found here by a greedy
                             quotient search (`identifier_map`), not by the paper's inductive algorithm. It has
                             the paper's shape, 2 ceil(log2 D) - 1 output bits, all identifiers distinct.
  PREPARE                    rotation tree, each level a uniformly controlled R_y written as 2^l R_y and 2^l
                             CNOT in Gray-code order (Mottonen et al., quant-ph/0407010).
  Hadamard test              H on the test qubit, SELECT controlled on it, PREPARE and its inverse
                             uncontrolled, H, measurement. The inverse acts on the address register after
                             the last gate that couples it to the test qubit, so it does not change the
                             statistics of the readout. `unprepare=False` builds the shot without it.

Gate set: x z s sdg h cx cz cy (Clifford), t tdg, ccx, rz with an angle that is not a multiple of pi/4,
the final measurement, and in the `measured` variant the erasure of an AND,
    h t;  m = measure t;  if (m) { cz a, b; x t; }
which is written as the single op ("mand", a, b, t). The `toffoli` variant erases every AND with a second
ccx and contains no mid-circuit measurement.

Qubit registers: sys (modes), enum (ceil(log2 D)), pool (workspace), fou (b), test (1), addr (ceil(log2 Gamma)).
Bit orders: enum[0] and addr[0] are the most significant index bits. fou[j] and the angle register carry
weight 2^j.

Run as a script to write the OpenQASM 3 exports: the four shots, and the two at D = 600 without
PREPARE^dagger (`_noprepdag`).
"""
from __future__ import annotations

import itertools
import json
import math
import sys
from collections import OrderedDict
from contextlib import contextmanager
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
CI_FILE = HERE / "he4_ci_b10_top600.json"

CLIFFORD_GATES = {"x", "z", "s", "sdg", "h", "cx", "cz", "cy"}
T_GATES = {"t", "tdg"}
TOFFOLI_GATES = {"ccx"}
ROT_GATES = {"rz"}
MEASURED_GATES = {"mand", "measure"}
PI = math.pi
VARIANTS = ("measured", "toffoli")
D_LO, D_HI = 100, 600                       # the two ends of the model's range (asserted in count.py)


# --------------------------------------------------------------------------------------------------
# Circuit container
# --------------------------------------------------------------------------------------------------

class Circuit:
    """A flat gate list on named registers. ops[i] = (name, q0, q1, ..., [angle]); labels[i] = block label."""

    def __init__(self):
        self.regs: "OrderedDict[str, tuple[int, int]]" = OrderedDict()
        self.n_qubits = 0
        self.ops: list[tuple] = []
        self.labels: list[str] = []
        self._label = "none"

    def reg(self, name: str, size: int) -> list[int]:
        self.regs[name] = (self.n_qubits, size)
        self.n_qubits += size
        return list(range(self.n_qubits - size, self.n_qubits))

    @contextmanager
    def block(self, label: str):
        old, self._label = self._label, label
        try:
            yield
        finally:
            self._label = old

    def add(self, name: str, *args) -> None:
        self.ops.append((name,) + args)
        self.labels.append(self._label)

    def qubit_name(self, q: int) -> str:
        for name, (off, size) in self.regs.items():
            if off <= q < off + size:
                return f"{name}[{q - off}]"
        raise ValueError(q)


def is_quarter_multiple(theta: float, tol: float = 1e-11) -> bool:
    k = theta / (PI / 4)
    return abs(k - round(k)) < tol


def rz_any(c: Circuit, q: int, theta: float) -> None:
    """exp(-i theta Z / 2) up to a global phase. Multiples of pi/4 are written as Clifford or T gates."""
    if is_quarter_multiple(theta):
        k = int(round(theta / (PI / 4))) % 8
        for gate in {0: (), 1: ("t",), 2: ("s",), 3: ("s", "t"), 4: ("z",), 5: ("z", "t"), 6: ("sdg",),
                     7: ("tdg",)}[k]:
            c.add(gate, q)
    else:
        c.add("rz", q, float(theta))


def ry_any(c: Circuit, q: int, theta: float) -> None:
    """R_y(theta) = S H R_z(theta) H S^dagger (circuit order sdg, h, rz, h, s)."""
    c.add("sdg", q)
    c.add("h", q)
    rz_any(c, q, theta)
    c.add("h", q)
    c.add("s", q)


_INVERSE = {"x": "x", "z": "z", "h": "h", "cx": "cx", "cz": "cz", "cy": "cy", "ccx": "ccx",
            "s": "sdg", "sdg": "s", "t": "tdg", "tdg": "t"}


def inverse_ops(ops: list[tuple]) -> list[tuple]:
    out = []
    for op in reversed(ops):
        if op[0] == "rz":
            out.append(("rz", op[1], -op[2]))
        else:
            out.append((_INVERSE[op[0]],) + op[1:])
    return out


# --------------------------------------------------------------------------------------------------
# AND, unary iteration, adder
# --------------------------------------------------------------------------------------------------

def and_compute(c: Circuit, a: int, b: int, t: int) -> None:
    c.add("ccx", a, b, t)


def and_erase(c: Circuit, a: int, b: int, t: int, variant: str) -> None:
    """Return t = a AND b to |0>."""
    if variant == "measured":
        c.add("mand", a, b, t)
    elif variant == "toffoli":
        c.add("ccx", a, b, t)
    else:
        raise ValueError(variant)


def unary_iterate(c: Circuit, bits: list[int], n_items: int, ctrl, ancillas: list[int], data_fn,
                  variant: str) -> None:
    """Unary iteration over the items 0 .. n_items - 1 addressed by `bits` (most significant first).

    data_fn(i, flag) is called once per item with a qubit `flag` that is 1 exactly when the address is i
    (and `ctrl` is 1). flag is None when the item is unconditional (one item, no control).
    Address values >= n_items must not occur: their subtrees are cut, so a level whose upper half is empty
    costs nothing. ANDs: n_items - 1 with a control, n_items - 2 without (for n_items >= 2).
    """
    k = len(bits)
    assert 1 <= n_items <= 2 ** k
    free = list(ancillas)

    def walk(flag, j: int, base: int) -> None:
        if j == k:
            data_fn(base, flag)
            return
        half = 2 ** (k - j - 1)
        bit = bits[j]
        if base + half >= n_items:                    # the upper half holds no item
            walk(flag, j + 1, base)
            return
        if flag is None:                              # first branching without a control: the bit is the flag
            c.add("x", bit)
            walk(bit, j + 1, base)
            c.add("x", bit)
            walk(bit, j + 1, base + half)
            return
        anc = free.pop()
        c.add("x", bit)
        and_compute(c, flag, bit, anc)                # anc = flag AND NOT bit
        c.add("x", bit)
        walk(anc, j + 1, base)
        c.add("cx", flag, anc)                        # anc = flag AND bit
        walk(anc, j + 1, base + half)
        and_erase(c, flag, bit, anc, variant)
        free.append(anc)

    walk(ctrl, 0, 0)


def add_into(c: Circuit, a: list[int], b: list[int], carries: list[int], variant: str) -> None:
    """b <- a + b mod 2^n, a unchanged, n = len(a) = len(b), bits least significant first. n - 1 ANDs."""
    n = len(a)
    assert len(b) == n and len(carries) >= n - 1
    if n == 1:
        c.add("cx", a[0], b[0])
        return
    cr = [None] + list(carries[:n - 1])               # cr[k] = carry into bit k
    and_compute(c, a[0], b[0], cr[1])
    for k in range(1, n - 1):
        c.add("cx", cr[k], a[k])
        c.add("cx", cr[k], b[k])
        and_compute(c, a[k], b[k], cr[k + 1])
        c.add("cx", cr[k], cr[k + 1])                 # cr[k+1] = majority(a_k, b_k, c_k)
    c.add("cx", cr[n - 1], b[n - 1])
    c.add("cx", a[n - 1], b[n - 1])
    for k in range(n - 2, 0, -1):
        c.add("cx", cr[k], cr[k + 1])
        and_erase(c, a[k], b[k], cr[k + 1], variant)
        c.add("cx", cr[k], a[k])
        c.add("cx", a[k], b[k])
    and_erase(c, a[0], b[0], cr[1], variant)
    c.add("cx", a[0], b[0])


# --------------------------------------------------------------------------------------------------
# Phase-gradient state and the rotation that uses it
# --------------------------------------------------------------------------------------------------

def fourier_state(c: Circuit, fou: list[int]) -> None:
    """|F> = 2^(-b/2) sum_k exp(-2 pi i k / 2^b) |k>: b Hadamards and b phases, b - 3 of them synthesized."""
    b = len(fou)
    for j, q in enumerate(fou):
        c.add("h", q)
        rz_any(c, q, -2 * PI * 2 ** j / 2 ** b)


def angle_integer(alpha: float, b: int) -> int:
    """Nearest b-bit integer x to alpha 2^b / (2 pi), for the amplitude angle alpha in [0, pi/2]."""
    assert -1e-12 <= alpha <= PI / 2 + 1e-12
    return int(round(alpha * 2 ** b / (2 * PI)))


def rotate_with_gradient(c: Circuit, target: int, ang: list[int], fou: list[int], carries: list[int],
                         variant: str) -> None:
    """|0> -> cos(alpha)|0> + sin(alpha)|1> on `target`, alpha = 2 pi x / 2^b, x the integer held in `ang`."""
    c.add("h", target)
    for q in fou:
        c.add("cx", target, q)
    add_into(c, ang, fou, carries, variant)
    for q in fou:
        c.add("cx", target, q)
    c.add("h", target)
    c.add("sdg", target)


# --------------------------------------------------------------------------------------------------
# The sparse load
# --------------------------------------------------------------------------------------------------

def enum_width(d: int) -> int:
    return max(1, math.ceil(math.log2(d)))


def config_mask(config) -> int:
    m = 0
    for p in config:
        m |= 1 << int(p)
    return m


def tree_angle_integers(amps, L: int, b: int) -> list[list[int]]:
    """x[l][p] for level l and prefix p (the l most significant index bits): the integer angle of the
    rotation that splits the weight of prefix p between its two children. Only prefixes that contain an
    index < D are listed. A prefix whose upper child is empty gets x = 0, an exact identity."""
    w = np.zeros(2 ** L)
    w[:len(amps)] = np.asarray(amps, dtype=float) ** 2
    out = []
    for l in range(L):
        span = 2 ** (L - l)
        n_pref = math.ceil(len(amps) / span)
        row = []
        for p in range(n_pref):
            left = w[p * span: p * span + span // 2].sum()
            right = w[p * span + span // 2: (p + 1) * span].sum()
            alpha = math.atan2(math.sqrt(right), math.sqrt(left)) if left + right > 0 else 0.0
            row.append(angle_integer(alpha, b))
        out.append(row)
    return out


def identifier_map(masks: list[int], n_modes: int, n_out: int) -> list[int]:
    """Rows u_k (bit masks over the modes) of a linear map over F_2 with at most n_out rows whose images
    b_i = (u_k . nu_i)_k are distinct for all configurations (Lemma III.1 of arXiv:2310.18410).

    Greedy quotient search: start from the identity on the modes, and while there are more than n_out
    coordinates divide out one vector w that is not a difference of two images. Vectors of low weight are
    tried first, so most steps drop one mode. For n_out = 2 ceil(log2 D) - 1 the counting argument of the
    lemma guarantees that such a w exists at every step.
    """
    assert len(set(masks)) == len(masks)
    rows = [1 << p for p in range(n_modes)]

    def images():
        return [sum(((bin(r & m).count("1") & 1) << k) for k, r in enumerate(rows)) for m in masks]

    while len(rows) > n_out:
        x = images()
        diffs = {xi ^ xj for xi, xj in itertools.combinations(x, 2)}
        m = len(rows)
        w = None
        for weight in range(1, m + 1):
            for support in itertools.combinations(range(m - 1, -1, -1), weight):
                cand = sum(1 << s for s in support)
                if cand not in diffs:
                    w = cand
                    break
            if w is not None:
                break
        assert w is not None, "no admissible vector (cannot happen for n_out >= 2 log2 D - 1)"
        p = w.bit_length() - 1                         # pivot coordinate
        for k in range(m):
            if k != p and (w >> k) & 1:
                rows[k] ^= rows[p]
        del rows[p]
    x = images()
    assert len(set(x)) == len(x)
    return rows


def identifiers(rows: list[int], masks: list[int]) -> list[int]:
    return [sum(((bin(r & m).count("1") & 1) << k) for k, r in enumerate(rows)) for m in masks]


@dataclass
class Instance:
    name: str
    n_modes: int
    configs: list                 # D tuples of occupied modes, in index order
    amps: np.ndarray              # D real amplitudes, normalized
    o: np.ndarray                 # real symmetric one-body matrix on the modes
    b: int                        # angle bits
    meta: dict = field(default_factory=dict)

    @property
    def D(self) -> int:
        return len(self.configs)

    @property
    def L(self) -> int:
        return enum_width(self.D)


def pool_size(L: int, b: int, n_id: int, k_addr: int) -> int:
    """Workspace: step 1 holds the angle register and the adder carries (2b - 1, the lookup ANDs sit on the
    idle carries). Steps 2-6 hold the identifier and the AND ladder (n_id + n_id - 1). SELECT needs k_addr."""
    return max(2 * b - 1, b + max(L - 1, 0), 2 * n_id - 1, n_id + L, k_addr)


def load_state(c: Circuit, inst: Instance, sys_q, enum, pool, fou, variant: str) -> dict:
    """Steps 1-6 of the sparse load. Returns the classical data it used."""
    D, L, b = inst.D, inst.L, inst.b
    masks = [config_mask(cf) for cf in inst.configs]
    ang, carries = pool[:b], pool[b:]
    xs = tree_angle_integers(inst.amps, L, b)

    # step 1: sum_i |alpha_i| |i> on the enumeration register
    for l in range(L):
        def write(p, flag, l=l):
            for j in range(b):
                if (xs[l][p] >> j) & 1:
                    if flag is None:
                        c.add("x", ang[j])
                    else:
                        c.add("cx", flag, ang[j])
        with c.block(f"load.s1.level{l}.lookup"):
            unary_iterate(c, enum[:l], len(xs[l]), None, carries, write, variant) if l else write(0, None)
        with c.block(f"load.s1.level{l}.rotate"):
            rotate_with_gradient(c, enum[l], ang, fou, carries, variant)
        with c.block(f"load.s1.level{l}.unlookup"):
            unary_iterate(c, enum[:l], len(xs[l]), None, carries, write, variant) if l else write(0, None)

    # step 2: |i> -> |nu_i>|i>, with the sign of alpha_i
    n_id_max = 2 * L - 1
    rows = identifier_map(masks, inst.n_modes, n_id_max)
    n_id = len(rows)
    idr, work = pool[:n_id], pool[n_id:]

    def write_config(i, flag):
        for p in inst.configs[i]:
            if flag is None:
                c.add("x", sys_q[p])
            else:
                c.add("cx", flag, sys_q[p])
        if inst.amps[i] < 0 and flag is not None:
            c.add("z", flag)
    with c.block("load.s2.lookup"):
        unary_iterate(c, enum, D, None, work, write_config, variant)

    # steps 3-4: identifier b_i = U nu_i
    def identifier_cnots():
        for k, r in enumerate(rows):
            for p in range(inst.n_modes):
                if (r >> p) & 1:
                    c.add("cx", sys_q[p], idr[k])
    with c.block("load.s34.identifier"):
        identifier_cnots()

    # step 5: |i> -> |0> on the enumeration register, conditioned on b_i
    ids = identifiers(rows, masks)
    with c.block("load.s5.erase"):
        for i in range(1, D):                          # index 0 needs no flip
            zeros = [idr[k] for k in range(n_id) if not (ids[i] >> k) & 1]
            for q in zeros:
                c.add("x", q)
            if n_id == 1:
                flag = idr[0]
            else:
                and_compute(c, idr[0], idr[1], work[0])
                for m in range(1, n_id - 1):
                    and_compute(c, work[m - 1], idr[m + 1], work[m])
                flag = work[n_id - 2]
            for t in range(L):
                if (i >> (L - 1 - t)) & 1:
                    c.add("cx", flag, enum[t])
            if n_id > 1:
                for m in range(n_id - 2, 0, -1):
                    and_erase(c, work[m - 1], idr[m + 1], work[m], variant)
                and_erase(c, idr[0], idr[1], work[0], variant)
            for q in zeros:
                c.add("x", q)

    # step 6: erase the identifier
    with c.block("load.s6.unidentifier"):
        identifier_cnots()
    return dict(angle_integers=xs, identifier_rows=rows, identifiers=ids, n_id=n_id)


# --------------------------------------------------------------------------------------------------
# The LCU of the one-body operator
# --------------------------------------------------------------------------------------------------

def lcu_terms(o: np.ndarray, tol: float = 1e-12) -> tuple[float, list[tuple[float, tuple]]]:
    """Jordan-Wigner strings of sum_pq o_pq a+_p a_q, o real symmetric. Returns (c_0, terms): c_0 is the
    identity coefficient Tr(o)/2 and terms is the ordered list (coefficient, ((qubit, 'X'|'Y'|'Z'), ...)):
    the Z strings by mode, then for each pair p < q the X Z..Z X and the Y Z..Z Y string."""
    n = len(o)
    c0 = 0.0
    terms = []
    for p in range(n):
        if abs(o[p][p]) > tol:
            c0 += float(o[p][p]) / 2
            terms.append((-float(o[p][p]) / 2, ((p, "Z"),)))
    for p in range(n):
        for q in range(p + 1, n):
            if abs(o[p][q]) > tol:
                zs = tuple((k, "Z") for k in range(p + 1, q))
                terms.append((float(o[p][q]) / 2, ((p, "X"),) + zs + ((q, "X"),)))
                terms.append((float(o[p][q]) / 2, ((p, "Y"),) + zs + ((q, "Y"),)))
    return c0, terms


def multiplexed_ry(c: Circuit, target: int, controls: list[int], thetas) -> None:
    """Uniformly controlled R_y: R_y(thetas[p]) on `target` when the controls (most significant first) hold p.
    2^l rotations and 2^l CNOTs for l controls, Gray-code order."""
    l = len(controls)
    if l == 0:
        ry_any(c, target, float(thetas[0]))
        return
    n = 2 ** l
    th = np.asarray(thetas, dtype=float)
    for i in range(n):
        g = i ^ (i >> 1)
        phi = sum(th[p] * (-1) ** bin(p & g).count("1") for p in range(n)) / n
        ry_any(c, target, float(phi))
        flip = ((i + 1) & -(i + 1)).bit_length() - 1 if i < n - 1 else l - 1     # bit that changes in g
        c.add("cx", controls[l - 1 - flip], target)   # bit m of p is controls[l - 1 - m]


def prepare(c: Circuit, addr: list[int], weights) -> None:
    """|0> -> sum_j sqrt(weights[j] / sum) |j> on `addr` (most significant bit first), a rotation tree."""
    k = len(addr)
    w = np.zeros(2 ** k)
    w[:len(weights)] = np.asarray(weights, dtype=float)
    for l in range(k):
        span = 2 ** (k - l)
        thetas = []
        for p in range(2 ** l):
            left = w[p * span: p * span + span // 2].sum()
            right = w[p * span + span // 2: (p + 1) * span].sum()
            thetas.append(2 * math.atan2(math.sqrt(right), math.sqrt(left)) if left + right > 0 else 0.0)
        multiplexed_ry(c, addr[l], addr[:l], thetas)


def select(c: Circuit, terms, addr: list[int], ctrl: int, sys_q: list[int], ancillas: list[int],
           variant: str) -> None:
    """Controlled SELECT: sign_j P_j on the system when `ctrl` is 1 and the address is j."""
    gate = {"X": "cx", "Y": "cy", "Z": "cz"}

    def apply(j, flag):
        coeff, string = terms[j]
        for q, pauli in string:
            c.add(gate[pauli], flag, sys_q[q])
        if coeff < 0:
            c.add("z", flag)
    unary_iterate(c, addr, len(terms), ctrl, ancillas, apply, variant)


# --------------------------------------------------------------------------------------------------
# The complete shot
# --------------------------------------------------------------------------------------------------

@dataclass
class Built:
    circuit: Circuit
    instance: Instance
    variant: str
    c0: float
    lam: float
    terms: list
    load: dict
    registers: dict


def build_shot(inst: Instance, variant: str = "measured", with_insertion: bool = True,
               unprepare: bool = True) -> Built:
    """One shot. `unprepare=False` leaves out PREPARE^dagger (the block `insertion.unprepare`): the address
    register is then left in SELECT PREPARE |0> and <Z> of the test qubit is unchanged. The exported files
    have the block, as the model stated it when they were built. Since the ruling of 2026-12-19 the model's
    Hadamard-test shot does not count it, and count.py sets the shot without it beside the model."""
    assert variant in VARIANTS
    c0, terms = lcu_terms(inst.o)
    lam = float(sum(abs(cf) for cf, _ in terms))
    k_addr = max(1, math.ceil(math.log2(len(terms)))) if terms else 0
    L, b = inst.L, inst.b
    n_id = min(2 * L - 1, inst.n_modes)
    c = Circuit()
    sys_q = c.reg("sys", inst.n_modes)
    enum = c.reg("enum", L)
    pool = c.reg("pool", pool_size(L, b, n_id, k_addr if with_insertion else 0))
    fou = c.reg("fou", b)
    test = c.reg("test", 1) if with_insertion else []
    addr = c.reg("addr", k_addr) if with_insertion else []
    with c.block("fourier_state"):
        fourier_state(c, fou)
    load = load_state(c, inst, sys_q, enum, pool, fou, variant)
    if with_insertion:
        with c.block("test.h_in"):
            c.add("h", test[0])
        mark = len(c.ops)
        with c.block("insertion.prepare"):
            prepare(c, addr, [abs(cf) for cf, _ in terms])
        prep_ops = c.ops[mark:]
        with c.block("insertion.select"):
            select(c, terms, addr, test[0], sys_q, pool, variant)
        if unprepare:
            with c.block("insertion.unprepare"):
                for op in inverse_ops(prep_ops):
                    c.add(*op)
        with c.block("test.readout"):
            c.add("h", test[0])
            c.add("measure", test[0])
    regs = dict(sys=sys_q, enum=enum, pool=pool, fou=fou, test=test, addr=addr)
    return Built(c, inst, variant, c0, lam, terms, load, regs)


# --------------------------------------------------------------------------------------------------
# The benchmark instances
# --------------------------------------------------------------------------------------------------

def model_inputs() -> dict:
    """The one-body matrix of the dipole operator and the angle-register width, from the chapter model."""
    if str(REPO) not in sys.path:
        sys.path.insert(0, str(REPO))
    from estimates import ch03_mu2e_0nubb as model
    a = model.Assumptions()
    o, labels, osc = model.he4_dipole_one_body(a)
    return dict(o=np.asarray(o, dtype=float), load_angle_error=a.load_angle_error.value, osc=osc)


_MODEL_INPUTS = None


def angle_bits(L: int, load_angle_error: float) -> int:
    """Smallest b with 2 pi L / 2^b <= load_angle_error (arXiv:1812.00954, the model's rule)."""
    return math.ceil(math.log2(2 * PI * L / load_angle_error))


def benchmark_instance(d: int) -> Instance:
    """The 4He instance with the D = d largest configurations of the stand-in ground state, renormalized."""
    global _MODEL_INPUTS
    if _MODEL_INPUTS is None:
        _MODEL_INPUTS = model_inputs()
    data = json.loads(CI_FILE.read_text())
    rows = data["configurations"]
    assert 2 <= d <= len(rows)
    configs = [tuple(r[0]) for r in rows[:d]]
    amps = np.array([r[1] for r in rows[:d]], dtype=float)
    weight = float(np.sum(amps ** 2))
    amps = amps / math.sqrt(weight)
    L = enum_width(d)
    return Instance(name=f"he4_dipole_D{d}", n_modes=data["modes"], configs=configs, amps=amps,
                    o=_MODEL_INPUTS["o"], b=angle_bits(L, _MODEL_INPUTS["load_angle_error"]),
                    meta=dict(weight_kept=weight, source=data["source"]))


def benchmark_circuit(d: int, variant: str = "measured", unprepare: bool = True) -> Built:
    return build_shot(benchmark_instance(d), variant, unprepare=unprepare)


def toffoli_closed_form(d: int, b: int, n_strings: int, n_modes: int = 40, variant: str = "measured") -> dict:
    """Toffoli count of the shot as a function of D, block by block. It is the sum the generator produces
    (the tests compare it with the walked count). Used to scan D without building every circuit."""
    L = enum_width(d)
    n_id = min(2 * L - 1, n_modes)
    out = dict(
        load_step1_lookups=sum(2 * max(math.ceil(d / 2 ** (L - l)) - 2, 0) for l in range(L)),
        load_step1_additions=L * (b - 1),
        load_step2_configuration_lookup=max(d - 2, 0),
        load_step5_index_erasure=(d - 1) * (n_id - 1),
        insertion_select=n_strings - 1)
    mult = 2 if variant == "toffoli" else 1
    out = {k: v * mult for k, v in out.items()}
    out["total"] = sum(out.values())
    return out


# --------------------------------------------------------------------------------------------------
# Walkers
# --------------------------------------------------------------------------------------------------

def classify(op: tuple) -> str:
    name = op[0]
    if name in CLIFFORD_GATES:
        return "clifford"
    if name in T_GATES:
        return "t"
    if name in TOFFOLI_GATES:
        return "toffoli"
    if name in ROT_GATES:
        if is_quarter_multiple(op[2]):
            raise ValueError("rz by a multiple of pi/4 must be written as a Clifford or T gate")
        return "rot"
    if name == "mand":
        return "and_erasure"
    if name == "measure":
        return "measure"
    raise ValueError(f"gate {name!r} is outside the gate set of this circuit")


def count_gates(c: Circuit, start: int = 0, stop: int | None = None) -> dict:
    out = {"toffoli": 0, "rot": 0, "t": 0, "clifford": 0, "and_erasure": 0, "measure": 0}
    for op in c.ops[start:stop]:
        out[classify(op)] += 1
    return out


def count_by_block(c: Circuit) -> "OrderedDict[str, dict]":
    out: "OrderedDict[str, dict]" = OrderedDict()
    for op, lab in zip(c.ops, c.labels):
        d = out.setdefault(lab, {"toffoli": 0, "rot": 0, "t": 0, "clifford": 0, "and_erasure": 0,
                                 "measure": 0, "gates": 0})
        d[classify(op)] += 1
        d["gates"] += 1
    return out


def op_qubits(op: tuple) -> tuple:
    return op[1:-1] if op[0] == "rz" else op[1:]


def used_qubits(c: Circuit) -> int:
    return len({q for op in c.ops for q in op_qubits(op)})


def weighted_depth(c: Circuit, w_toffoli: float = 1.0, w_t: float = 1.0, w_rot: float = 1.0,
                   w_measure: float = 0.0) -> float:
    """Longest path with Toffoli, T and rotation weights. Clifford gates and the final measurement take no time
    but keep the order on their qubits. An AND erasure (mid-circuit measurement with Clifford feed-forward) takes
    `w_measure`: 0 gives the T-depth, 1 the reaction depth of the ruling of 2026-12-20 (one reaction time per
    layer of measurements, independent measurements in one layer counted once)."""
    ready = [0.0] * c.n_qubits
    weight = {"toffoli": w_toffoli, "t": w_t, "rot": w_rot, "and_erasure": w_measure}
    for op in c.ops:
        qs = op_qubits(op)
        t = max(ready[q] for q in qs) + weight.get(classify(op), 0.0)
        for q in qs:
            ready[q] = t
    return max(ready)


# --------------------------------------------------------------------------------------------------
# OpenQASM 3
# --------------------------------------------------------------------------------------------------

def to_qasm(c: Circuit) -> str:
    """OpenQASM 3 text. A comment line '// block <label>' is written where the block label changes."""
    name = c.qubit_name
    lines = ["OPENQASM 3.0;", 'include "stdgates.inc";', "bit m;", "bit r;"]
    for reg, (_, size) in c.regs.items():
        lines.append(f"qubit[{size}] {reg};")
    last = None
    for op, lab in zip(c.ops, c.labels):
        if lab != last:
            lines.append(f"// block {lab}")
            last = lab
        g = op[0]
        if g == "rz":
            lines.append(f"rz({op[2]!r}) {name(op[1])};")
        elif g == "mand":
            a, b, t = (name(q) for q in op[1:])
            lines.append(f"h {t};")
            lines.append(f"m = measure {t};")
            lines.append(f"if (m) {{ cz {a}, {b}; x {t}; }}")
        elif g == "measure":
            lines.append(f"r = measure {name(op[1])};")
        else:
            lines.append(f"{g} {', '.join(name(q) for q in op[1:])};")
    return "\n".join(lines) + "\n"


def qasm_name(d: int, variant: str, unprepare: bool = True) -> str:
    return f"he4_dipole_D{d}_{variant}{'' if unprepare else '_noprepdag'}.qasm"


def without_block(text: str, label: str) -> str:
    """The OpenQASM text with one block removed (from its '// block <label>' line to the next block line)."""
    out, skip = [], False
    for line in text.splitlines():
        if line.startswith("// block "):
            skip = line[len("// block "):].strip() == label
        if not skip:
            out.append(line)
    return "\n".join(out) + "\n"


EXPORTS = ((D_LO, "measured"), (D_HI, "measured"), (D_LO, "toffoli"), (D_HI, "toffoli"))
# The shot without PREPARE^dagger, the model's Hadamard-test shot since the ruling of 2026-12-19, at D = 600.
EXPORTS_NO_UNPREPARE = ((D_HI, "measured"), (D_HI, "toffoli"))


def main() -> None:
    for d, variant, unprepare in ([(d, v, True) for d, v in EXPORTS] +
                                  [(d, v, False) for d, v in EXPORTS_NO_UNPREPARE]):
        built = benchmark_circuit(d, variant, unprepare=unprepare)
        text = to_qasm(built.circuit)
        path = HERE / qasm_name(d, variant, unprepare)
        path.write_text(text)
        cnt = count_gates(built.circuit)
        print(f"{path.name}: {built.circuit.n_qubits} qubits, {len(built.circuit.ops)} ops, "
              f"{cnt['toffoli']} ccx, {cnt['rot']} rz, {cnt['t']} t, {len(text) / 1e6:.2f} MB")


if __name__ == "__main__":
    main()
