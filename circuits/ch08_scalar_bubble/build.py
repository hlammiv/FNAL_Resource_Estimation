"""Explicit logical circuits for the Ch. 8 2028 benchmarks: real-time evolution of one real scalar with a
biased double well on a periodic 2+1D lattice by a Trotter product formula.

Chapter: applications/app05_baryogenesis.tex in the paper. Model: estimates/ch08_baryogenesis.py
(scalar_counts, qft_cost, price_instance, _model_2028). Four instances, one generator:

    bubble_6x6_nphi16    6^2, N_phi = 16 (4 qubits per site), 20 steps   the 2028 benchmark
    family_8x8_nphi4     8^2, N_phi = 4  (2 qubits per site), 12 steps   superseded family row (2026-12-19), a record
    family_8x8_nphi16    8^2, N_phi = 16 (4 qubits per site), 12 steps   family row of the model
    family_8x8_nphi8     8^2, N_phi = 8  (3 qubits per site), 12 steps   family row of the model since 2026-12-19

Hamiltonian, lattice units (a = 1, hat quantities, h = a m_phi, energies in 1/a):

    H = sum_x [ Pi_x^2 / 2 + h^2 s^2 U(phi_x / s) ] + (1/2) sum_links (phi_x - phi_y)^2,
    U(chi) = chi^2/2 - chi^3/2 + alpha chi^4/8.

This is the chapter's V_eff = m^2 phi^2/2 - g phi^3 + lambda phi^4/4 with alpha = lambda m^2 / (2 g^2) and
s = sqrt(h alpha m_phi / (2 lambda)), the scaled form of applications/ch08_baryogenesis/bubble/critical_bubble.py.
The false vacuum is at phi = 0.

One step of length tau = dt / a is  U_K(tau) U_V(tau)  (U_V acts first):

    U_V = exp(-i tau [sum_x f(phi_x) - sum_links w x_x x_y]),  f = h^2 s^2 U + (z/2) x^2,  x = phi - phi_c,
    U_K = prod_x exp(-i tau Pi_x^2 / 2).

The headline circuit (ruling of 2026-12-19) assumes that the readout is in the field basis. Under that one
assumption it is

    (U_K U_V)^(n-1) U_K U_V^(1/2)        without the last centering layer of the Fourier transform.

U_V^(1/2) is the diagonal layer of step 1 with every angle halved. The product equals the second-order
(Strang) product (U_V^(1/2) U_K U_V^(1/2))^n up to one last U_V^(1/2), and the last centering layer is a
diagonal layer too. Neither changes a field-basis probability. The gate counts are those of n first-order
steps. `product` and `boundary` of build_circuit select the other forms: "first_order" is (U_K U_V)^n, and
boundary "exact" keeps the last centering layer, so that product "first_order" with boundary "exact" is the
exact first-order product, the headline until that ruling.

Digitization (arXiv:2210.07985 Eqs. phiqub, fftqft, piqub): site register of n_q qubits, qubit q carries bit q
of j (little-endian), phi_j = phi_c + dphi (j - (K-1)/2), K = 2^n_q, so x = -(dphi/2) sum_q 2^q Z_q. The
conjugate grid has spacing dpi = 2 pi / (K dphi) and Pi = F^dag diag(dpi (k - (K-1)/2)) F with the centered
discrete Fourier transform F = (phase) D Q^dag D, D = prod_q P_q(pi (K-1) 2^q / K), Q the standard QFT.

Blocks of one step, in the order they act:

    onsite    every Z-string of weight 1..4 on a site, one R_z each (arXiv:2407.13819 Eq. rzTrotter;
              arXiv:2210.07985 Eqs. trdispl, trphi2, trphi4): the Walsh expansion of tau f(phi_j)
    link      n_q^2 ZZ rotations per link (arXiv:2210.07985 Eq. trphijphik)
    qft_inv   swap-free inverse QFT on every site
    pi2       C(n_q, 2) ZZ rotations with bit-reversed weights (arXiv:2210.07985 Eq. trpi2)
    qft       swap-free QFT on every site

The centering layers D cancel between steps because everything between two kinetic blocks is diagonal. The
first D is merged into the weight-1 on-site rotations of step 1 (it is not halved with the layer). The last
D^dag is the block `centering_out`, which the headline omits.

Controlled phases of the QFT, by distance k between the two qubits (angle pi / 2^k), as in the model's
qft_cost:
    k = 1   controlled-S = T, T, CX, Tdg, CX
    k = 2   Toffoli into an ancilla, T on the ancilla, uncompute
    k >= 3  Toffoli into an ancilla, R_z(pi / 2^k) on the ancilla, uncompute
The uncompute is chosen by `cphase`:
    "measure"     H, measure, classically controlled CZ and X (arXiv:1709.06648 Fig. 3). The model's accounting.
    "toffoli"     a second Toffoli. Unitary gate list.
    "no_ancilla"  no ancilla: P(lam/2), P(lam/2), CX, P(-lam/2), CX, three R_z for k >= 2.

Gate set: h, x, z, s, sdg, cx, cz (Clifford), t, tdg, ccx, rz with an angle that is not a multiple of pi/4,
and for cphase="measure" a measurement and gates conditioned on one classical bit. Rotations by multiples of
pi/4 are written as Clifford or T gates. All circuits equal their targets up to a global phase.

Run as a script:
    python circuits/ch08_scalar_bubble/build.py            # one-step QASM files and manifest.json
    python circuits/ch08_scalar_bubble/build.py --full     # also the full circuits (not committed)

manifest.json gives, for each one-step file, what turns it into a full circuit without this generator: the
lines of step 1 that differ from the step file, the repetition count and the lines after the last step, with
the hash of the result. The assembly `headline` is the headline circuit, the file --full writes. The generator
refuses to write a manifest whose assemblies do not give the text of its own full circuits.
"""
from __future__ import annotations

import hashlib
import json
import math
import os
from dataclasses import dataclass, replace

import numpy as np

PI = math.pi
CLIFFORD_GATES = {"h", "x", "z", "s", "sdg", "cx", "cz"}
T_GATES = {"t", "tdg"}
TOFFOLI_GATES = {"ccx"}
ROT_GATES = {"rz"}
CPHASE_MODES = ("measure", "toffoli", "no_ancilla")
BOUNDARIES = ("exact", "readout_dropped", "explicit")
PRODUCTS = ("second_order", "first_order")
# The headline circuit (ruling of 2026-12-19): measured uncompute, half angles in the diagonal layer of step 1,
# no last centering layer. It assumes a field-basis readout.
HEADLINE = dict(cphase="measure", boundary="readout_dropped", product="second_order")

# Stand-ins. The chapter fixes neither the couplings nor the field grid of the 2028 benchmark, and the gate
# counts do not depend on them. alpha = 0.5 is the potential shape the chapter states for its 2033 nucleation
# point. lambda / m_phi = 0.194 is the value at which the uniform-path action of the study on the 3/m_phi
# lattice (bubble_results.json, vacuum_2028, alpha = 0.5, L3 uniform = 6.2556 in units alpha m / 2 lambda)
# equals the action the model's decrement implies (bounce_action_implied_2028 = 8.05).
ALPHA_STAND_IN = 0.5
LAMBDA_STAND_IN = 0.194
N_ANC_MODEL = 30          # Assumptions.n_anc_2028, checked against the model in count.py


# --------------------------------------------------------------------------------------------------
# Instance and classical coefficients
# --------------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class Instance:
    name: str
    dims: tuple
    n_q: int
    n_steps: int
    a_mphi: float = 0.5                  # h = a m_phi
    dt_mphi: float = 0.1                 # dt in 1/m_phi
    alpha: float = ALPHA_STAND_IN
    lam_over_mphi: float = LAMBDA_STAND_IN
    n_workspace: int | None = None       # None: N_ANC_MODEL if the QFT uses an ancilla, else 0

    @property
    def V(self) -> int:
        return int(np.prod(self.dims))

    @property
    def K(self) -> int:
        return 2 ** self.n_q

    @property
    def n_data(self) -> int:
        return self.V * self.n_q

    @property
    def tau(self) -> float:
        return self.dt_mphi / self.a_mphi

    def workspace(self, cphase: str) -> int:
        """Ancillas allocated. The QFT needs one per site in flight when it has a pair at distance >= 2."""
        needs = cphase != "no_ancilla" and self.n_q >= 3
        if not needs:
            return 0
        return N_ANC_MODEL if self.n_workspace is None else self.n_workspace


BENCHMARKS = {
    "bubble_6x6_nphi16": Instance("bubble_6x6_nphi16", (6, 6), 4, 20),
    "family_8x8_nphi4": Instance("family_8x8_nphi4", (8, 8), 2, 12),
    "family_8x8_nphi16": Instance("family_8x8_nphi16", (8, 8), 4, 12),
    # the family row since the ruling of 2026-12-19. It replaces family_8x8_nphi4, whose four field values are 3.0
    # site widths apart (first oscillator gap 61% low). Here the spacing is 1.8 site widths and the gap 8.6% low.
    "family_8x8_nphi8": Instance("family_8x8_nphi8", (8, 8), 3, 12),
}


def potential_u(chi, alpha: float):
    """U(chi) = chi^2/2 - chi^3/2 + alpha chi^4/8, the scaled potential of the study."""
    return 0.5 * chi ** 2 - 0.5 * chi ** 3 + alpha / 8.0 * chi ** 4


def site_widths(dims, h: float) -> tuple[float, float]:
    """Free-field site rms of phi and Pi in the false vacuum at zero temperature, lattice units:
    <phi^2> = mean_k 1/(2 w_k), <Pi^2> = mean_k w_k / 2, w_k^2 = h^2 + sum_d 4 sin^2(k_d / 2)."""
    w2 = np.full(dims, h * h)
    for ax, L in enumerate(dims):
        shape = [1] * len(dims)
        shape[ax] = L
        w2 = w2 + (4.0 * np.sin(PI * np.arange(L) / L) ** 2).reshape(shape)
    w = np.sqrt(w2)
    return float(np.sqrt((1.0 / (2.0 * w)).mean())), float(np.sqrt((w / 2.0).mean()))


def links(dims) -> list[tuple[int, int, float, int]]:
    """Nearest-neighbour pairs of the periodic lattice as (x, y, weight, colour), x < y, site index = C-order
    ravel. A side of length 2 gives one pair with weight 2 (its two wraps coincide), a side of length 1 none.
    Pairs are ordered by a greedy edge colouring so that pairs of one colour share no site."""
    V = int(np.prod(dims))
    idx = np.arange(V).reshape(dims)
    coords = np.stack(np.unravel_index(np.arange(V), dims), 1)
    weight: dict = {}
    order = []
    for ax, L in enumerate(dims):
        if L == 1:
            continue
        nb = np.roll(idx, -1, axis=ax).ravel()
        for cls in (0, 1, 2):
            for x in range(V):
                c = coords[x][ax]
                mine = 2 if (L % 2 == 1 and c == L - 1) else c % 2
                if mine != cls:
                    continue
                key = (min(x, int(nb[x])), max(x, int(nb[x])))
                if key not in weight:
                    order.append(key)
                weight[key] = weight.get(key, 0.0) + 1.0
    used = [set() for _ in range(V)]
    out = []
    for x, y in order:
        col = 0
        while col in used[x] or col in used[y]:
            col += 1
        used[x].add(col)
        used[y].add(col)
        out.append((x, y, weight[(x, y)], col))
    out.sort(key=lambda t: t[3])
    return out


@dataclass(frozen=True)
class Digitization:
    """Classical coefficients of one step. No circuit code."""
    h: float
    tau: float
    s: float              # field scale: phi = s chi
    phi_true: float       # true-vacuum field value
    sigma_phi: float
    sigma_pi: float
    n_sigma: float
    dphi: float
    dpi: float
    phi_c: float
    coordination: float   # z = sum of link weights at a site
    grid: tuple           # phi_j


def digitization(inst: Instance) -> Digitization:
    """Field grid by the sampling rule of the study (critical_bubble.n_sigma_supported): the phi range K dphi
    holds the excursion from the false to the true vacuum plus n sigma on both sides, the Pi range K dpi holds
    n sigma on both sides, and (K dphi)(K dpi) = 2 pi K fixes n. The grid is centered between the two vacua."""
    h = inst.a_mphi
    s = math.sqrt(h * inst.alpha / (2.0 * inst.lam_over_mphi))
    disc = 2.25 - 2.0 * inst.alpha
    if disc <= 0:
        raise ValueError("alpha >= 9/8: no second minimum")
    phi_true = s * (1.5 + math.sqrt(disc)) / inst.alpha
    s_phi, s_pi = site_widths(inst.dims, h)
    # (E + 2 n s_phi)(2 n s_pi) = 2 pi K
    a, b, c = 4.0 * s_phi * s_pi, 2.0 * phi_true * s_pi, -2.0 * PI * inst.K
    n = (-b + math.sqrt(b * b - 4 * a * c)) / (2 * a)
    dphi = (phi_true + 2.0 * n * s_phi) / inst.K
    phi_c = phi_true / 2.0
    grid = tuple(phi_c + dphi * (j - (inst.K - 1) / 2.0) for j in range(inst.K))
    z = sum(w for x, y, w, _ in links(inst.dims) if 0 in (x, y)) if inst.V > 1 else 0.0
    return Digitization(h=h, tau=inst.tau, s=s, phi_true=phi_true, sigma_phi=s_phi, sigma_pi=s_pi, n_sigma=n,
                        dphi=dphi, dpi=2.0 * PI / (inst.K * dphi), phi_c=phi_c, coordination=z, grid=grid)


def walsh(values) -> np.ndarray:
    """c with values[j] = sum_S c[S] (-1)^popcount(j & S), by the fast Walsh-Hadamard transform."""
    c = np.array(values, dtype=float)
    n = len(c)
    step = 1
    while step < n:
        for i in range(0, n, 2 * step):
            a, b = c[i:i + step].copy(), c[i + step:i + 2 * step].copy()
            c[i:i + step], c[i + step:i + 2 * step] = a + b, a - b
        step *= 2
    return c / n


def onsite_strings(inst: Instance, d: Digitization | None = None, tol: float = 1e-13) -> dict:
    """{bit mask S: angle} of the on-site layer: exp(-i tau f(phi_j)) = prod_S exp(-i angle_S Z_S / 2) up to a
    global phase, f = h^2 s^2 U(phi/s) + (z/2)(phi - phi_c)^2. A quartic in x = linear in Z has no string of
    weight above 4, which is asserted."""
    d = d or digitization(inst)
    phi = np.array(d.grid)
    f = d.h ** 2 * d.s ** 2 * potential_u(phi / d.s, inst.alpha) + 0.5 * d.coordination * (phi - d.phi_c) ** 2
    c = walsh(d.tau * f)
    scale = np.abs(c[1:]).max() if len(c) > 1 else 1.0
    out = {}
    for S in range(1, inst.K):
        if abs(c[S]) > tol * max(scale, 1.0):
            if bin(S).count("1") > 4:
                raise ValueError("a string of weight above 4 in a quartic potential")
            out[S] = float(2.0 * c[S])
    return out


def centering_angles(n_q: int) -> list[float]:
    """D = prod_q P_q(lam_q), lam_q = pi (K-1) 2^q / K, reduced to (-pi, pi]."""
    K = 2 ** n_q
    out = []
    for q in range(n_q):
        lam = math.fmod(PI * (K - 1) * 2 ** q / K, 2 * PI)
        if lam > PI:
            lam -= 2 * PI
        out.append(lam)
    return out


# --------------------------------------------------------------------------------------------------
# Gate list
# --------------------------------------------------------------------------------------------------

def is_quarter_multiple(theta: float, tol: float = 1e-11) -> bool:
    k = theta / (PI / 4)
    return abs(k - round(k)) < tol


_EXACT = {0: (), 1: ("t",), 2: ("s",), 3: ("s", "t"), 4: ("z",), 5: ("z", "t"), 6: ("sdg",), 7: ("tdg",)}


class Circuit:
    """A flat gate list. ops[i] = (name, qubits, param, cond): param is the angle of an rz or the classical
    bit of a measure, cond is None or the classical bit that must be 1. labels[i] = (block, step, key)."""

    def __init__(self, n_qubits: int, n_clbits: int = 0):
        self.n_qubits = n_qubits
        self.n_clbits = n_clbits
        self.ops: list = []
        self.labels: list = []
        self._label = ("unlabelled", 0, 0)

    def begin(self, block: str, step: int, key) -> None:
        self._label = (block, step, key)

    def add(self, name: str, qubits, param=None, cond=None) -> None:
        self.ops.append((name, tuple(int(q) for q in qubits), param, cond))
        self.labels.append(self._label)

    def phase(self, lam: float, q: int) -> None:
        """diag(1, e^{i lam}) up to a global phase. Multiples of pi/4 become Clifford or T gates."""
        if is_quarter_multiple(lam):
            for name in _EXACT[int(round(lam / (PI / 4))) % 8]:
                self.add(name, (q,))
        else:
            self.add("rz", (q,), float(lam))

    def z_string(self, qubits, angle: float) -> None:
        """exp(-i angle Z...Z / 2): CX ladder onto the last qubit, R_z, ladder back."""
        qubits = list(qubits)
        for a in qubits[:-1]:
            self.add("cx", (a, qubits[-1]))
        self.phase(angle, qubits[-1])
        for a in reversed(qubits[:-1]):
            self.add("cx", (a, qubits[-1]))

    def extend(self, other: "Circuit") -> None:
        self.ops.extend(other.ops)
        self.labels.extend(other.labels)

    def __len__(self) -> int:
        return len(self.ops)

    def kinds(self) -> list:
        """classify() of every entry, computed once per length of the list."""
        if getattr(self, "_kinds_len", -1) != len(self.ops):
            self._kinds = [classify(op) for op in self.ops]
            self._kinds_len = len(self.ops)
        return self._kinds


# --------------------------------------------------------------------------------------------------
# Blocks
# --------------------------------------------------------------------------------------------------

def _pair_rounds(n: int):
    """All pairs q < q' of n qubits, ordered by a greedy edge colouring (disjoint pairs adjacent)."""
    used = [set() for _ in range(n)]
    out = []
    for a in range(n):
        for b in range(a + 1, n):
            col = 0
            while col in used[a] or col in used[b]:
                col += 1
            used[a].add(col)
            used[b].add(col)
            out.append((col, a, b))
    out.sort()
    return [(a, b) for _, a, b in out]


def onsite_block(c: Circuit, reg, strings: dict) -> None:
    """The on-site polynomial on one site: one Z-string rotation per entry of `strings`, by weight."""
    for S in sorted(strings, key=lambda m: (bin(m).count("1"), m)):
        c.z_string([reg[q] for q in range(len(reg)) if (S >> q) & 1], strings[S])


def link_block(c: Circuit, reg_x, reg_y, kappa: float, dphi: float) -> None:
    """exp(-i kappa x_x x_y), x = -(dphi/2) sum_q 2^q Z_q: n_q^2 ZZ rotations with angle
    kappa dphi^2 2^(q+q') / 2, in n_q rounds of n_q disjoint pairs."""
    n = len(reg_x)
    for r in range(n):
        for q in range(n):
            qp = (q + r) % n
            c.z_string((reg_x[q], reg_y[qp]), kappa * dphi * dphi * 2.0 ** (q + qp) / 2.0)


def pi2_block(c: Circuit, reg, tau: float, dpi: float) -> None:
    """exp(-i tau p^2 / 2) between the swap-free QFTs, p = -(dpi/2) sum_q 2^(n-1-q) Z_q (bit-reversed):
    C(n_q, 2) ZZ rotations with angle tau dpi^2 2^(w_a + w_b) / 2."""
    n = len(reg)
    for a, b in _pair_rounds(n):
        c.z_string((reg[a], reg[b]), tau * dpi * dpi * 2.0 ** ((n - 1 - a) + (n - 1 - b)) / 2.0)


def controlled_phase(c: Circuit, lam: float, a: int, b: int, anc, cbit, mode: str) -> None:
    """diag(1, 1, 1, e^{i lam}) on (a, b). See the module docstring for the three modes."""
    if abs(abs(lam) - PI / 2) < 1e-12 or mode == "no_ancilla":
        c.phase(lam / 2, a)
        c.phase(lam / 2, b)
        c.add("cx", (a, b))
        c.phase(-lam / 2, b)
        c.add("cx", (a, b))
        return
    if anc is None:
        raise ValueError("this controlled phase needs an ancilla")
    c.add("ccx", (a, b, anc))
    c.phase(lam, anc)
    if mode == "toffoli":
        c.add("ccx", (a, b, anc))
    elif mode == "measure":
        c.add("h", (anc,))
        c.add("measure", (anc,), cbit)
        c.add("cz", (a, b), None, cbit)
        c.add("x", (anc,), None, cbit)
    else:
        raise ValueError(mode)


def qft_swapless(c: Circuit, reg, inverse: bool, anc=None, cbit=None, mode: str = "measure") -> None:
    """W with QFT = W R, R the bit reversal, QFT_kj = exp(2 pi i jk / K) / sqrt(K), little-endian.
    W: for q = 0..n-1: H(q), then the controlled phase pi / 2^(c-q) from every c > q. The inverse runs it
    backwards with negated angles."""
    n = len(reg)
    seq = []
    for q in range(n):
        seq.append(("h", q))
        for cc in range(q + 1, n):
            seq.append(("cp", PI / 2 ** (cc - q), cc, q))
    if inverse:
        seq = [(o[0], -o[1], o[2], o[3]) if o[0] == "cp" else o for o in reversed(seq)]
    for o in seq:
        if o[0] == "h":
            c.add("h", (reg[o[1]],))
        else:
            controlled_phase(c, o[1], reg[o[2]], reg[o[3]], anc, cbit, mode)


def kinetic_block(c: Circuit, reg, tau: float, dpi: float, anc=None, cbit=None, mode: str = "measure",
                  step: int = 0, key=0) -> None:
    """W Phi^R W^dag on one site. With the centering layers, D^dag (this block) D = exp(-i tau Pi^2 / 2)."""
    c.begin("qft_inv", step, key)
    qft_swapless(c, reg, True, anc, cbit, mode)
    c.begin("pi2", step, key)
    pi2_block(c, reg, tau, dpi)
    c.begin("qft", step, key)
    qft_swapless(c, reg, False, anc, cbit, mode)


def centering_block(c: Circuit, reg, inverse: bool) -> None:
    for q, lam in enumerate(centering_angles(len(reg))):
        c.phase(-lam if inverse else lam, reg[q])


# --------------------------------------------------------------------------------------------------
# Circuits
# --------------------------------------------------------------------------------------------------

def site_register(inst: Instance, x: int) -> list[int]:
    return [x * inst.n_q + q for q in range(inst.n_q)]


def _new_circuit(inst: Instance, cphase: str) -> Circuit:
    nw = inst.workspace(cphase)
    return Circuit(inst.n_data + nw, nw if cphase == "measure" else 0)


def _emit_step(c: Circuit, inst: Instance, d: Digitization, strings: dict, cphase: str, step: int,
               diagonal_scale: float = 1.0) -> None:
    """One step: the diagonal layer (on-site strings as given, link angles times `diagonal_scale`), then the
    kinetic layer. `diagonal_scale` is 1/2 in step 1 of the second-order form and 1 elsewhere. The kinetic
    layer is never scaled."""
    nw = inst.workspace(cphase)
    regs = [site_register(inst, x) for x in range(inst.V)]
    for x, reg in enumerate(regs):
        c.begin("onsite", step, x)
        onsite_block(c, reg, strings)
    for x, y, w, _ in links(inst.dims):
        c.begin("link", step, (x, y))
        link_block(c, regs[x], regs[y], -d.tau * w * diagonal_scale, d.dphi)
    for x, reg in enumerate(regs):
        anc = inst.n_data + x % nw if nw else None
        kinetic_block(c, reg, d.tau, d.dpi, anc, (x % nw) if nw else None, cphase, step, x)


def build_step_unit(inst: Instance, cphase: str = "measure") -> Circuit:
    """The repeated unit: the diagonal layer and the kinetic layer without centering. With D the centering
    layer on every site, the full evolution is  D^dag (unit)^n_steps D."""
    if cphase not in CPHASE_MODES:
        raise ValueError(cphase)
    d = digitization(inst)
    c = _new_circuit(inst, cphase)
    _emit_step(c, inst, d, onsite_strings(inst, d), cphase, 0)
    return c


def first_step_scale(product: str) -> float:
    """Factor on every angle of the diagonal layer of step 1: 1/2 for the second-order form, 1 for first order."""
    if product not in PRODUCTS:
        raise ValueError(product)
    return 0.5 if product == "second_order" else 1.0


def first_step_strings(inst: Instance, strings: dict, product: str, boundary: str) -> dict:
    """On-site strings of step 1. The potential angles are scaled by first_step_scale. Unless the boundary is
    "explicit", the first centering layer D is then added to the weight-1 angles: P(lam) = e^{i lam/2} R_z(lam).
    D belongs to the Fourier transform and is not halved."""
    scale = first_step_scale(product)
    first = {S: scale * angle for S, angle in strings.items()}
    if boundary != "explicit":
        for q, lam in enumerate(centering_angles(inst.n_q)):
            first[1 << q] = first.get(1 << q, 0.0) + lam
    return first


def build_circuit(inst: Instance, cphase: str = HEADLINE["cphase"], boundary: str = HEADLINE["boundary"],
                  n_steps: int | None = None, product: str = HEADLINE["product"]) -> Circuit:
    """n_steps steps. The defaults are the headline circuit.

    product  = "second_order"     (K V)^(n-1) K V^(1/2): the diagonal layer of step 1 has half angles. Equal to
                                  the second-order product (V^(1/2) K V^(1/2))^n up to one last V^(1/2), which
                                  a field-basis readout does not see. Same gate counts as first order.
               "first_order"      (K V)^n.
    boundary = "readout_dropped"  first centering layer merged into the weight-1 on-site rotations of step 1,
                                  no last centering layer: a diagonal phase that a field-basis readout does not
                                  see. The model's accounting.
               "exact"            as above with the last centering layer kept: the exact product.
               "explicit"         both centering layers as their own gates around the steps.
    """
    if cphase not in CPHASE_MODES or boundary not in BOUNDARIES or product not in PRODUCTS:
        raise ValueError((cphase, boundary, product))
    n_steps = inst.n_steps if n_steps is None else n_steps
    d = digitization(inst)
    strings = onsite_strings(inst, d)
    c = _new_circuit(inst, cphase)
    regs = [site_register(inst, x) for x in range(inst.V)]
    first = first_step_strings(inst, strings, product, boundary)
    scale = first_step_scale(product)
    if boundary == "explicit":
        for x, reg in enumerate(regs):
            c.begin("centering_in", 0, x)
            centering_block(c, reg, False)
    for s in range(n_steps):
        _emit_step(c, inst, d, first if s == 0 else strings, cphase, s, scale if s == 0 else 1.0)
    if boundary != "readout_dropped":
        for x, reg in enumerate(regs):
            c.begin("centering_out", n_steps - 1, x)
            centering_block(c, reg, True)
    return c


# --------------------------------------------------------------------------------------------------
# Walking a gate list
# --------------------------------------------------------------------------------------------------

def classify(op) -> str:
    """'clifford', 't', 'toffoli', 'rot' or 'measure' for one entry; anything else is an error."""
    name, _, param, _ = op
    if name in CLIFFORD_GATES:
        return "clifford"
    if name in T_GATES:
        return "t"
    if name in TOFFOLI_GATES:
        return "toffoli"
    if name in ROT_GATES:
        if is_quarter_multiple(float(param)):
            raise ValueError("an rz by a multiple of pi/4 must be emitted as Clifford/T")
        return "rot"
    if name == "measure":
        return "measure"
    raise ValueError(f"gate {name!r} is outside the logical gate set")


def count_gates(c: Circuit, start: int = 0, stop: int | None = None) -> dict:
    out = {"toffoli": 0, "rot": 0, "t": 0, "clifford": 0, "measure": 0, "conditioned": 0, "cx": 0}
    for op, kind in zip(c.ops[start:stop], c.kinds()[start:stop]):
        out[kind] += 1
        out["cx"] += op[0] == "cx"
        if op[3] is not None:
            if kind != "clifford":
                raise ValueError("only Clifford gates may be classically conditioned")
            out["conditioned"] += 1
    return out


def count_by_block(c: Circuit) -> dict:
    """Counts per block name, summed over steps and sites: {block: {"calls", "toffoli", "rot", ...}}."""
    out: dict = {}
    seen = set()
    for kind, lab in zip(c.kinds(), c.labels):
        d = out.setdefault(lab[0], {"calls": 0, "toffoli": 0, "rot": 0, "t": 0, "clifford": 0, "measure": 0})
        if lab not in seen:
            seen.add(lab)
            d["calls"] += 1
        d[kind] += 1
    return out


def weighted_depth(c: Circuit, w_toffoli: float = 1.0, w_t: float = 1.0, w_rot: float = 1.0,
                   w_measure: float = 0.0) -> float:
    """Non-Clifford depth by as-soon-as-possible scheduling on the circuit's own qubits. A gate starts when
    all its qubits are free and lasts its weight (Clifford 0, a mid-circuit measurement `w_measure`). A
    conditioned gate also waits for the qubit whose measurement it reads. No limit on rotations in flight.
    w_measure = 0 gives the T-depth, 1 the reaction depth of the ruling of 2026-12-20 (one reaction time per
    layer of measurements with feed-forward, independent measurements in one layer counted once)."""
    w = {"clifford": 0.0, "measure": w_measure, "t": w_t, "toffoli": w_toffoli, "rot": w_rot}
    free = [0.0] * c.n_qubits
    cl_free = [0.0] * max(c.n_clbits, 1)
    for op, kind in zip(c.ops, c.kinds()):
        start = max(free[q] for q in op[1])
        if op[3] is not None:
            start = max(start, cl_free[op[3]])
        end = start + w[kind]
        for q in op[1]:
            free[q] = end
        if kind == "measure":
            cl_free[op[2]] = end
    return max(free)


def rotation_layers(c: Circuit, cap: int | None = None) -> int:
    """Layers of arbitrary rotations, every other gate weight 0. With `cap`, at most that many rotations per
    layer: a greedy list schedule in circuit order, a valid schedule and not an optimum."""
    free = [0] * c.n_qubits
    cl_free = [0] * max(c.n_clbits, 1)
    load: dict = {}
    for op, kind in zip(c.ops, c.kinds()):
        v = max(free[q] for q in op[1])
        if op[3] is not None:
            v = max(v, cl_free[op[3]])
        if kind == "rot":
            v += 1
            if cap is not None:
                while load.get(v, 0) >= cap:
                    v += 1
                load[v] = load.get(v, 0) + 1
        for q in op[1]:
            free[q] = v
        if kind == "measure":
            cl_free[op[2]] = v
    return max(free)


def used_qubits(c: Circuit) -> int:
    seen = set()
    for op in c.ops:
        seen.update(op[1])
    return len(seen)


# --------------------------------------------------------------------------------------------------
# OpenQASM 3
# --------------------------------------------------------------------------------------------------

def qasm_line(op) -> str:
    name, qs, param, cond = op
    args = ", ".join(f"q[{q}]" for q in qs)
    if name == "measure":
        return f"c[{param}] = measure q[{qs[0]}];"
    body = f"rz({param!r}) {args};" if name == "rz" else f"{name} {args};"
    return f"if (c[{cond}]) {{ {body} }}" if cond is not None else body


def qasm_header(c: Circuit) -> list[str]:
    head = ["OPENQASM 3.0;", 'include "stdgates.inc";', f"qubit[{c.n_qubits}] q;"]
    if c.n_clbits:
        head.append(f"bit[{c.n_clbits}] c;")
    return head


def to_qasm(c: Circuit) -> str:
    return "\n".join(qasm_header(c) + [qasm_line(op) for op in c.ops]) + "\n"


def step_file(inst: Instance, cphase: str) -> str:
    return f"{inst.name}_step{'' if cphase == 'measure' else '_' + cphase}.qasm"


def full_file(inst: Instance, cphase: str) -> str:
    return f"{inst.name}_{inst.n_steps}steps{'' if cphase == 'measure' else '_' + cphase}.qasm"


def exported_modes(inst: Instance) -> tuple:
    """The step files written for an instance. At n_q = 2 the QFT has one controlled-S and no ancilla, so
    the three modes give the same gate list and one file is written."""
    return ("measure", "toffoli") if inst.n_q >= 3 else ("measure",)


def _full_record(c: Circuit, text: str) -> dict:
    g = count_gates(c)
    return dict(gates=len(c), n_toffoli=g["toffoli"], n_rot=g["rot"], n_t_fixed=g["t"],
                bytes=len(text.encode()), sha256=hashlib.sha256(text.encode()).hexdigest())


# Assemblies of a full circuit from the one-step file, by name under `full_circuits` of manifest.json.
ASSEMBLIES = {
    "headline": dict(product=HEADLINE["product"], boundary=HEADLINE["boundary"]),
    "exact": dict(product="first_order", boundary="exact"),
    "explicit": dict(product="first_order", boundary="explicit"),
}
ASSEMBLY_NOTES = {
    "headline": "the headline circuit (counts.json variant {cphase}_second_order_readout_dropped). It assumes a "
                "field-basis readout: half angles in the diagonal layer of step 1, first centering layer merged "
                "into the weight-1 on-site rotations of step 1, no last centering layer",
    "exact": "first-order product with the last centering layer kept (counts.json variant {cphase}_exact), the "
             "headline until the ruling of 2026-12-19: first centering layer merged into the weight-1 on-site "
             "rotations of step 1",
    "explicit": "first-order product with both centering layers as their own gates (counts.json variant "
                "{cphase}_explicit)",
}
# Step count of the early-time circuit of the slope measurement (model: slope_early_steps, checked in count.py).
EARLY_STEPS = {"bubble_6x6_nphi16": 10}


def early_file(inst: Instance, cphase: str) -> str:
    return full_file(replace(inst, n_steps=EARLY_STEPS[inst.name]), cphase)


def assemble(unit_text: str, repetitions: int, record: dict) -> str:
    """The full text of one assembly: the declarations of the step file, the prologue, the gate lines of the
    step file with the lines of first_step_replace exchanged, repetitions - 1 copies of the gate lines, the
    epilogue. Raises if a line to replace is not the line the record names."""
    lines = unit_text.split("\n")
    if lines[-1] != "":
        raise ValueError("the step file does not end with a newline")
    lines = lines[:-1]
    n_head = next(i for i, line in enumerate(lines) if not line.startswith(("OPENQASM", "include", "qubit[", "bit[")))
    head, body = lines[:n_head], lines[n_head:]
    first = list(body)
    for index, old, new_line in record["first_step_replace"]:
        if first[index] != old:
            raise ValueError(f"gate line {index} of the step file is not the line the manifest replaces")
        first[index] = new_line
    return "\n".join(head + record["prologue"] + first + body * (repetitions - 1) + record["epilogue"]) + "\n"


def first_step_replacements(unit: Circuit, full: Circuit, n_steps: int, prologue: Circuit, epilogue: Circuit) -> list:
    """[index, unit line, step-1 line] for every gate line of the unit that differs in step 1 of `full`, index
    counted from 0 over the gate lines. Raises unless `full` is the prologue, the unit with these lines
    exchanged, n_steps - 1 copies of the unit and the epilogue, and unless step 1 differs from the unit in the
    angles of rz gates only."""
    n, p = len(unit), len(prologue)
    if len(full) != p + n_steps * n + len(epilogue):
        raise ValueError("the full circuit is not a prologue, whole steps and an epilogue")
    if full.ops[:p] != prologue.ops or full.ops[p + n_steps * n:] != epilogue.ops:
        raise ValueError("the prologue or the epilogue of the full circuit is not the expected centering layer")
    if full.ops[p + n:p + n_steps * n] != unit.ops * (n_steps - 1):
        raise ValueError("the steps after the first are not copies of the unit")
    out = []
    for i, (u, f) in enumerate(zip(unit.ops, full.ops[p:p + n])):
        if u != f:
            if not (u[0] == f[0] == "rz" and u[1] == f[1] and u[3] is None and f[3] is None):
                raise ValueError("step 1 differs from the unit by more than the angle of an rz")
            out.append([i, qasm_line(u), qasm_line(f)])
    return out


def assembly_record(inst: Instance, cphase: str, name: str, unit: Circuit, unit_text: str) -> dict:
    """One entry of `full_circuits`: what the circuit is, how it is assembled from the step file, its counts,
    size and hash. Raises unless the assembly gives the text of the generator's own full circuit."""
    spec = ASSEMBLIES[name]
    full = build_circuit(inst, cphase, spec["boundary"], product=spec["product"])
    pro, epi = Circuit(unit.n_qubits), Circuit(unit.n_qubits)
    for x in range(inst.V):
        if spec["boundary"] == "explicit":
            centering_block(pro, site_register(inst, x), False)
        if spec["boundary"] != "readout_dropped":
            centering_block(epi, site_register(inst, x), True)
    rec = dict(
        what=ASSEMBLY_NOTES[name].format(cphase=cphase), product=spec["product"], boundary=spec["boundary"],
        first_step_scale=first_step_scale(spec["product"]),
        assembly="declarations of unit_file, prologue, the gate lines of unit_file with the lines of "
                 "first_step_replace exchanged, `repetitions` - 1 copies of the gate lines of unit_file, epilogue",
        first_step_replace_format="[index, line in unit_file, line in step 1], index from 0 over the gate lines "
                                  "of unit_file (the lines after the declarations)",
        prologue=[qasm_line(op) for op in pro.ops], epilogue=[qasm_line(op) for op in epi.ops],
        first_step_replace=first_step_replacements(unit, full, inst.n_steps, pro, epi))
    text = to_qasm(full)
    if assemble(unit_text, inst.n_steps, rec) != text:
        raise ValueError(f"the assembly {name!r} of the manifest does not give the full circuit")
    rec.update(_full_record(full, text))
    if name == "headline" and inst.name in EARLY_STEPS:
        n_early = EARLY_STEPS[inst.name]
        early = build_circuit(inst, cphase, spec["boundary"], n_early, spec["product"])
        early_text = to_qasm(early)
        if assemble(unit_text, n_early, rec) != early_text:
            raise ValueError("the early-time circuit is not the same assembly with fewer repetitions")
        rec["early_time"] = dict(what="the early-time circuit of the slope measurement: the same assembly with "
                                      "this repetition count", repetitions=n_early,
                                 file_on_demand=early_file(inst, cphase), **_full_record(early, early_text))
    return rec


def manifest_entry(inst: Instance, cphase: str) -> dict:
    """What is needed to assemble a full circuit from the one-step file without this generator. Three
    assemblies under `full_circuits`, each with its own prologue, first_step_replace and epilogue:
      headline  half angles in the diagonal layer of step 1, no last centering layer (field-basis readout)
      exact     the first-order product with the last centering layer kept, the headline until 2026-12-19
      explicit  the first-order product with both centering layers as their own gates
    Each carries the gate counts, the size and the hash of the assembled text."""
    unit = build_step_unit(inst, cphase)
    text = to_qasm(unit)
    pro, epi = Circuit(unit.n_qubits), Circuit(unit.n_qubits)
    for x in range(inst.V):
        centering_block(pro, site_register(inst, x), False)
        centering_block(epi, site_register(inst, x), True)
    d = digitization(inst)
    return dict(
        instance=inst.name, cphase=cphase, unit_file=step_file(inst, cphase), repetitions=inst.n_steps,
        qubits=unit.n_qubits, classical_bits=unit.n_clbits, unit_gates=len(unit), unit_bytes=len(text.encode()),
        unit_sha256=hashlib.sha256(text.encode()).hexdigest(),
        full_file_on_demand=full_file(inst, cphase),
        assembly="see full_circuits. `headline` is the headline circuit and the content of full_file_on_demand",
        centering_note="prologue and epilogue here are the first and the last centering layer as their own "
                       "gates. Each assembly under full_circuits lists the lines it uses",
        prologue=[qasm_line(op) for op in pro.ops], epilogue=[qasm_line(op) for op in epi.ops],
        full_circuits={name: assembly_record(inst, cphase, name, unit, text) for name in ASSEMBLIES},
        parameters=dict(dims=list(inst.dims), n_q=inst.n_q, n_steps=inst.n_steps, a_mphi=inst.a_mphi,
                        dt_mphi=inst.dt_mphi, alpha=inst.alpha, lam_over_mphi=inst.lam_over_mphi,
                        n_workspace=inst.workspace(cphase)),
        derived=dict(tau=d.tau, field_scale=d.s, phi_true=d.phi_true, sigma_phi=d.sigma_phi,
                     sigma_pi=d.sigma_pi, n_sigma=d.n_sigma, dphi=d.dphi, dpi=d.dpi, phi_c=d.phi_c,
                     coordination=d.coordination),
    )


def write_exports(here: str, full: bool = False) -> dict:
    man = {"note": "One Trotter step per instance. Each entry of `files` gives under full_circuits how a full "
                   "circuit is assembled from the step file, with its gate counts and hash. `headline` is the "
                   "headline circuit, the one build.py --full writes.",
           "headline": dict(HEADLINE, assumption="The readout is in the field basis. Under that assumption the "
                            "circuit has half angles in the diagonal layer of step 1, which gives second-order "
                            "field probabilities, and no last centering layer (ruling of 2026-12-19)."),
           "stand_ins": dict(alpha=ALPHA_STAND_IN, lam_over_mphi=LAMBDA_STAND_IN,
                             note="couplings and field grid are not fixed by the chapter"),
           "files": []}
    texts = {}
    for inst in BENCHMARKS.values():
        for mode in exported_modes(inst):
            man["files"].append(manifest_entry(inst, mode))       # raises before any file is written
            texts[step_file(inst, mode)] = to_qasm(build_step_unit(inst, mode))
            if full:
                texts[full_file(inst, mode)] = to_qasm(build_circuit(inst, mode))
                if inst.name in EARLY_STEPS:
                    texts[early_file(inst, mode)] = to_qasm(build_circuit(inst, mode, n_steps=EARLY_STEPS[inst.name]))
    for name, text in texts.items():
        with open(os.path.join(here, name), "w") as fh:
            fh.write(text)
    with open(os.path.join(here, "manifest.json"), "w") as fh:
        json.dump(man, fh, indent=1)
        fh.write("\n")
    return man


if __name__ == "__main__":
    import sys
    here = os.path.dirname(os.path.abspath(__file__))
    m = write_exports(here, full="--full" in sys.argv)
    for e in m["files"]:
        print(f"{e['unit_file']}: {e['qubits']} qubits, {e['unit_gates']} gates per step, "
              f"{e['unit_bytes'] / 1e6:.2f} MB, x {e['repetitions']} steps")
        for which, f in e["full_circuits"].items():
            print(f"  assembled {which}: {f['gates']} gates, Toffoli {f['n_toffoli']}, rotations {f['n_rot']}, "
                  f"T gates {f['n_t_fixed']}, {f['bytes'] / 1e6:.2f} MB, {len(f['first_step_replace'])} lines of "
                  f"step 1 replaced, prologue {len(f['prologue'])}, epilogue {len(f['epilogue'])} lines, "
                  f"sha256 {f['sha256']}")
        if "--full" in sys.argv:
            size = os.path.getsize(os.path.join(here, e["full_file_on_demand"]))
            print(f"  {e['full_file_on_demand']}: {size / 1e6:.2f} MB")
