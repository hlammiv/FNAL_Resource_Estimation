"""Reference and checker for the Ch. 8 scalar circuits. Imports nothing from build.py.

It reads OpenQASM 3 text with its own parser, runs it with its own numpy simulator, and compares with a
reference built from the definitions:

    H = sum_x [ Pi_x^2/2 + h^2 s^2 U(phi_x/s) ] + (1/2) sum_links (phi_x - phi_y)^2   (lattice units)
    U(chi) = chi^2/2 - chi^3/2 + alpha chi^4/8
    one step = prod_x exp(-i tau Pi_x^2/2) . exp(-i tau [potential + gradient])       (diagonal part first)
    products of n steps, with K the kinetic and V the diagonal part of a step:
        first order                 (K V)^n
        second order (Strang)       (V^(1/2) K V^(1/2))^n
        the headline circuit        (K V)^(n-1) K V^(1/2), which is the Strang product without its last V^(1/2)
    phi_j = phi_c + dphi (j - (K-1)/2),  Pi = F^dag diag(dpi (k - (K-1)/2)) F,
    F_kj = exp(-2 pi i (k - c)(j - c)/K)/sqrt(K), c = (K-1)/2,  dpi = 2 pi/(K dphi).

The reference uses the lattice energy with (phi_x - phi_y)^2 on every link and a dense K x K matrix for the
kinetic term. It has no Z-strings, no QFT circuit and no Walsh transform of the circuit's coefficients.

Three kinds of check:
  statevector   a complete circuit of a reduced lattice against the reference product, amplitude by amplitude,
                and its field-basis probabilities against the Strang and the first-order product
  blocks        any size, from the QASM text: the gate list is cut into contiguous pieces that exhaust it.
                Each diagonal layer is read as a parity network, and its phase is compared on all basis
                configurations of every site (K) and every link (K^2). The first layer is compared with the
                energy times the factor its product form states, 1/2 for the headline circuit. Each kinetic
                block is run as a dense matrix on its site and ancilla for every measurement record.
  recount       gate counts from the text

Run as a script from the repository root it checks the exported one-step files and the full circuits
assembled from them as manifest.json says (`headline`, `exact` and `explicit`), block by block, with a recount
and the hash of each assembled text:
    python circuits/ch08_scalar_bubble/verify_independent.py
    python circuits/ch08_scalar_bubble/verify_independent.py --statevector FILE.qasm --dims 3,3 --nq 3 --steps 2
--statevector checks a first-order circuit with its last centering layer unless told otherwise. A headline
circuit takes --product second_order --drop-last-centering. --probabilities adds the field-basis comparison.
"""
from __future__ import annotations

import hashlib
import itertools
import json
import math
import os
import re
import sys
import time

import numpy as np

PI = math.pi
TOL = 1e-9
# factor on the diagonal layer of step 1, by product form
FIRST_SCALE = {"first_order": 1.0, "second_order": 0.5}
DIAGONAL_1Q = {"rz": None, "t": PI / 4, "tdg": -PI / 4, "s": PI / 2, "sdg": -PI / 2, "z": PI}


# --------------------------------------------------------------------------------------------------
# QASM text
# --------------------------------------------------------------------------------------------------

_RE_QUBITS = re.compile(r"q\[(\d+)\]")
_RE_DECL = re.compile(r"^(qubit|bit)\[(\d+)\]\s+([qc]);$")
_RE_MEAS = re.compile(r"^c\[(\d+)\]\s*=\s*measure\s+q\[(\d+)\];$")
_RE_IF = re.compile(r"^if\s*\(c\[(\d+)\]\)\s*\{\s*(.*?)\s*\}$")
_HEADER = ("OPENQASM", "include", "qubit[", "bit[")


def parse_qasm(text: str):
    """(n_qubits, n_clbits, ops) with ops[i] = (name, qubits, param, cond)."""
    n_qubits = n_clbits = 0
    ops = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("//"):
            continue
        if line.startswith(_HEADER):
            m = _RE_DECL.match(line)
            if m and m.group(1) == "qubit":
                n_qubits = int(m.group(2))
            elif m:
                n_clbits = int(m.group(2))
            continue
        if line.startswith("c["):
            m = _RE_MEAS.match(line)
            if not m:
                raise ValueError(f"cannot read line: {raw!r}")
            ops.append(("measure", (int(m.group(2)),), int(m.group(1)), None))
            continue
        cond = None
        if line.startswith("if"):
            m = _RE_IF.match(line)
            if not m:
                raise ValueError(f"cannot read line: {raw!r}")
            cond, line = int(m.group(1)), m.group(2)
        if not line.endswith(";") or " " not in line:
            raise ValueError(f"cannot read line: {raw!r}")
        head, rest = line[:-1].split(" ", 1)
        par = None
        if "(" in head:
            if not head.endswith(")"):
                raise ValueError(f"cannot read line: {raw!r}")
            head, par = head[:-1].split("(", 1)
            par = float(par)
        qs = tuple(int(x) for x in _RE_QUBITS.findall(rest))
        if not head.isalpha() or not qs:
            raise ValueError(f"cannot read line: {raw!r}")
        ops.append((head, qs, par, cond))
    return n_qubits, n_clbits, ops


def body_lines(text: str) -> list[str]:
    """The gate lines of a QASM file, without the header."""
    return [l for l in text.splitlines() if l.strip() and not l.strip().startswith(_HEADER)]


def recount(ops) -> dict:
    """Counts from the parsed text. An rz at a multiple of pi/4 is an error (it should be Clifford or T)."""
    out = dict(gates=len(ops), toffoli=0, rot=0, t=0, cx=0, measure=0, conditioned=0, other_clifford=0)
    for name, qs, par, cond in ops:
        if cond is not None:
            out["conditioned"] += 1
            if name not in ("cz", "x"):
                raise ValueError("a non-Clifford gate under a classical condition")
        if name == "ccx":
            out["toffoli"] += 1
        elif name == "rz":
            k = par / (PI / 4)
            if abs(k - round(k)) < 1e-11:
                raise ValueError("rz at a multiple of pi/4")
            out["rot"] += 1
        elif name in ("t", "tdg"):
            out["t"] += 1
        elif name == "cx":
            out["cx"] += 1
        elif name == "measure":
            out["measure"] += 1
        elif name in ("h", "x", "z", "s", "sdg", "cz"):
            out["other_clifford"] += 1
        else:
            raise ValueError(f"gate {name!r} outside the gate set")
    return out


# --------------------------------------------------------------------------------------------------
# Simulator. The state is a C-contiguous array of 2^n amplitudes, flat index = sum_q bit_q 2^q (any shape
# with that many entries). R_z(theta) is applied as diag(1, e^{i theta}), so results are defined up to one
# global phase.
# --------------------------------------------------------------------------------------------------

def _view(psi: np.ndarray, n: int, qs):
    """A reshaped view of the state in which every qubit of `qs` has its own axis of length 2, and the
    function that turns {qubit: bit} into an index of that view."""
    order = sorted(qs, reverse=True)
    shape, prev = [], n
    for q in order:
        shape += [1 << (prev - 1 - q), 2]
        prev = q
    shape.append(1 << prev)
    v = psi.reshape(shape)
    axis = {q: 2 * i + 1 for i, q in enumerate(order)}

    def at(fixed: dict):
        idx = [slice(None)] * len(shape)
        for q, bit in fixed.items():
            idx[axis[q]] = bit
        return tuple(idx)
    return v, at


def apply_gate(psi: np.ndarray, n: int, name: str, qs, par=None) -> None:
    v, at = _view(psi, n, qs)
    if name in DIAGONAL_1Q:
        lam = par if name == "rz" else DIAGONAL_1Q[name]
        v[at({qs[0]: 1})] *= np.exp(1j * lam)
    elif name == "x":
        a = v[at({qs[0]: 0})].copy()
        v[at({qs[0]: 0})] = v[at({qs[0]: 1})]
        v[at({qs[0]: 1})] = a
    elif name == "h":
        a = v[at({qs[0]: 0})].copy()
        b = v[at({qs[0]: 1})]
        v[at({qs[0]: 0})] = a + b
        b *= -1.0
        b += a
        v[at({qs[0]: 0})] *= math.sqrt(0.5)
        b *= math.sqrt(0.5)
    elif name == "cx":
        c, t = qs
        a = v[at({c: 1, t: 0})].copy()
        v[at({c: 1, t: 0})] = v[at({c: 1, t: 1})]
        v[at({c: 1, t: 1})] = a
    elif name == "cz":
        v[at({qs[0]: 1, qs[1]: 1})] *= -1.0
    elif name == "ccx":
        c1, c2, t = qs
        a = v[at({c1: 1, c2: 1, t: 0})].copy()
        v[at({c1: 1, c2: 1, t: 0})] = v[at({c1: 1, c2: 1, t: 1})]
        v[at({c1: 1, c2: 1, t: 1})] = a
    else:
        raise ValueError(name)


def run(ops, psi: np.ndarray, n: int, rng=None, forced=None) -> dict:
    """Run a gate list on the state `psi` in place. A measurement projects on an outcome drawn from `rng`
    or taken in order from `forced`, and renormalizes. Returns the outcomes and their probabilities."""
    bits: dict = {}
    probs, outcomes = [], []
    k = 0
    for name, qs, par, cond in ops:
        if name == "measure":
            v, at = _view(psi, n, qs)
            one, zero = v[at({qs[0]: 1})], v[at({qs[0]: 0})]
            w1 = float(np.vdot(one, one).real)
            w0 = float(np.vdot(zero, zero).real)
            if not (math.isfinite(w0 + w1) and w0 + w1 > 0.0):
                raise ValueError("the state has no norm at a measurement")
            p1 = w1 / (w0 + w1)
            b = forced[k] if forced is not None else int(rng.random() < p1)
            k += 1
            if (w1 if b else w0) <= 1e-300:
                raise ValueError("a forced measurement outcome has probability zero")
            if b:
                zero[...] = 0.0
                one *= 1.0 / math.sqrt(w1)
            else:
                one[...] = 0.0
                zero *= 1.0 / math.sqrt(w0)
            bits[par] = b
            probs.append(p1 if b else 1.0 - p1)
            outcomes.append(b)
            continue
        if cond is not None and not bits.get(cond, 0):
            continue
        apply_gate(psi, n, name, qs, par)
    return dict(outcomes=outcomes, probs=probs)


def aligned_error(out: np.ndarray, ref: np.ndarray) -> float:
    """max |out - ref| after removing one global phase."""
    ph = np.vdot(ref.ravel(), out.ravel())
    if not np.isfinite(ph) or abs(ph) < 1e-9:
        return float("inf")
    err = float(np.abs(out * np.conj(ph / abs(ph)) - ref).max())
    return err if math.isfinite(err) else float("inf")


# --------------------------------------------------------------------------------------------------
# Reference, from the definitions
# --------------------------------------------------------------------------------------------------

class Reference:
    """Lattice, potential and field grid of one instance, computed here from the physical inputs."""

    def __init__(self, dims, n_q: int, a_mphi: float, dt_mphi: float, alpha: float, lam_over_mphi: float):
        self.dims = tuple(dims)
        self.n_q = n_q
        self.K = 2 ** n_q
        self.V = int(np.prod(self.dims))
        self.n_data = self.V * n_q
        self.h = a_mphi
        self.tau = dt_mphi / a_mphi
        self.alpha = alpha
        self.s = math.sqrt(a_mphi * alpha / (2.0 * lam_over_mphi))
        # second minimum of U: 1 - 3 chi/2 + alpha chi^2/2 = 0, larger root
        self.phi_true = self.s * (3.0 + math.sqrt(9.0 - 8.0 * alpha)) / (2.0 * alpha)
        # free-field site widths in the false vacuum
        ks = [2.0 * PI * np.arange(L) / L for L in self.dims]
        w2 = self.h ** 2 + sum(4.0 * np.sin(k / 2.0) ** 2 for k in np.meshgrid(*ks, indexing="ij"))
        w = np.sqrt(w2)
        self.sigma_phi = math.sqrt(float(np.mean(0.5 / w)))
        self.sigma_pi = math.sqrt(float(np.mean(0.5 * w)))
        # sampling rule: (excursion + 2 n sigma_phi)(2 n sigma_pi) = 2 pi K, by bisection
        lo, hi = 0.0, 100.0
        for _ in range(200):
            mid = 0.5 * (lo + hi)
            if (self.phi_true + 2 * mid * self.sigma_phi) * (2 * mid * self.sigma_pi) < 2 * PI * self.K:
                lo = mid
            else:
                hi = mid
        self.n_sigma = 0.5 * (lo + hi)
        self.dphi = (self.phi_true + 2 * self.n_sigma * self.sigma_phi) / self.K
        self.dpi = 2.0 * PI / (self.K * self.dphi)
        self.c = (self.K - 1) / 2.0
        self.phi = self.phi_true / 2.0 + self.dphi * (np.arange(self.K) - self.c)

    # ---- lattice ----
    def links(self) -> dict:
        """{(x, y): multiplicity}, x < y, from coordinates: every site, every axis, the +1 neighbour."""
        out: dict = {}
        for coord in itertools.product(*[range(L) for L in self.dims]):
            x = self.site(coord)
            for ax, L in enumerate(self.dims):
                nb = list(coord)
                nb[ax] = (nb[ax] + 1) % L
                y = self.site(nb)
                if y == x:
                    continue
                key = (min(x, y), max(x, y))
                out[key] = out.get(key, 0) + 1
        return out

    def site(self, coord) -> int:
        x = 0
        for c, L in zip(coord, self.dims):
            x = x * L + c
        return x

    # ---- energies ----
    def site_potential(self, phi):
        chi = phi / self.s
        return self.h ** 2 * self.s ** 2 * (0.5 * chi ** 2 - 0.5 * chi ** 3 + self.alpha / 8.0 * chi ** 4)

    def link_energy(self, mult: float) -> np.ndarray:
        """K x K table (mult/2)(phi_j - phi_j')^2."""
        return 0.5 * mult * (self.phi[:, None] - self.phi[None, :]) ** 2

    def diagonal_energy(self) -> np.ndarray:
        """Potential plus gradient energy on all K^V configurations, shape (K,)*V with site x on axis x."""
        V = self.V
        e = np.zeros((self.K,) * V)
        for x in range(V):
            shape = [1] * V
            shape[x] = self.K
            e = e + self.site_potential(self.phi).reshape(shape)
        for (x, y), mult in self.links().items():
            sx, sy = [1] * V, [1] * V
            sx[x] = self.K
            sy[y] = self.K
            e = e + 0.5 * mult * (self.phi.reshape(sx) - self.phi.reshape(sy)) ** 2
        return e

    # ---- kinetic ----
    def centered_dft(self) -> np.ndarray:
        j = np.arange(self.K) - self.c
        return np.exp(-2j * PI * np.outer(j, j) / self.K) / math.sqrt(self.K)

    def kinetic_unitary(self) -> np.ndarray:
        """exp(-i tau Pi^2/2) on one site, K x K, in the field basis."""
        F = self.centered_dft()
        p = self.dpi * (np.arange(self.K) - self.c)
        return F.conj().T @ np.diag(np.exp(-0.5j * self.tau * p ** 2)) @ F

    def centering(self) -> np.ndarray:
        """Diagonal of D = diag(exp(2 pi i c j / K))."""
        return np.exp(2j * PI * self.c * np.arange(self.K) / self.K)

    # ---- products on a state ----
    def kinetic_layer(self, psi: np.ndarray) -> np.ndarray:
        uk = self.kinetic_unitary()
        for x in range(self.V):
            psi = np.moveaxis(np.tensordot(uk, psi, axes=([1], [x])), 0, x)
        return psi

    def trotter(self, psi_sites: np.ndarray, n_steps: int, first_scale: float = 1.0) -> np.ndarray:
        """(K V)^(n-1) K V^first_scale on psi_sites, which has shape (K,)*V with site x on axis x.
        first_scale = 1 is the first-order product, 1/2 the product of the headline circuit."""
        energy = self.diagonal_energy()
        phase = np.exp(-1j * self.tau * energy)
        psi = psi_sites.astype(complex)
        for step in range(n_steps):
            psi = psi * (phase if (step or first_scale == 1.0) else np.exp(-1j * first_scale * self.tau * energy))
            psi = self.kinetic_layer(psi)
        return psi

    def strang(self, psi_sites: np.ndarray, n_steps: int) -> np.ndarray:
        """The second-order product (V^(1/2) K V^(1/2))^n, every step written out with its two half layers."""
        half = np.exp(-0.5j * self.tau * self.diagonal_energy())
        psi = psi_sites.astype(complex)
        for _ in range(n_steps):
            psi = self.kinetic_layer(psi * half) * half
        return psi


# --------------------------------------------------------------------------------------------------
# Statevector check of a complete circuit on a reduced lattice
# --------------------------------------------------------------------------------------------------

def check_statevector(text: str, ref: Reference, n_steps: int, seed: int = 0, drop_last_centering: bool = False,
                      first_scale: float = 1.0, probabilities: bool = False):
    """Run the QASM text on a random state of the field register with the ancillas in |0> and compare with
    the reference product (K V)^(n-1) K V^first_scale. With drop_last_centering the reference gets D on every
    site at the end, which is what a circuit without its last centering layer implements. With `probabilities`
    the field-basis probabilities of the circuit are also compared with those of the Strang product and of the
    first-order product, both computed by the reference."""
    n, n_cl, ops = parse_qasm(text)
    rng = np.random.default_rng(seed)
    V, K, nd = ref.V, ref.K, ref.n_data
    n_anc = n - nd
    psi0 = rng.normal(size=(K,) * V) + 1j * rng.normal(size=(K,) * V)
    psi0 /= np.linalg.norm(psi0)
    # the reference first, so that its temporaries are gone before the circuit state is allocated
    target = ref.trotter(psi0, n_steps, first_scale)
    if drop_last_centering:
        d = ref.centering()
        for x in range(V):
            shape = [1] * V
            shape[x] = K
            target = target * d.reshape(shape)
    p_strang = np.abs(ref.strang(psi0, n_steps)) ** 2 if probabilities else None
    p_first = np.abs(ref.trotter(psi0, n_steps)) ** 2 if probabilities else None
    # flat index = sum_q bit_q 2^q: the ancillas are the high bits and the system index is sum_x j_x K^x,
    # which is the C-order layout of the sites in reversed order
    full = np.zeros(2 ** n, dtype=complex)
    full[:2 ** nd] = np.transpose(psi0, axes=list(range(V - 1, -1, -1))).reshape(-1)
    del psi0
    info = run(ops, full, n, rng=rng)
    out = np.transpose(full[:2 ** nd].reshape((K,) * V), axes=list(range(V - 1, -1, -1)))
    leak = 1.0 - float(np.vdot(out, out).real)
    probs = info["probs"]
    res = dict(qubits=n, ancillas=n_anc, gates=len(ops), steps=n_steps, measurements=len(probs),
               first_scale=first_scale, last_centering_dropped=bool(drop_last_centering),
               max_error=aligned_error(out, target), norm_outside_ancilla_zero=abs(leak),
               max_outcome_prob_minus_half=(max(abs(p - 0.5) for p in probs) if probs else 0.0),
               largest_amplitude=float(np.abs(target).max()))
    if probabilities:
        p = np.abs(out) ** 2
        res.update(largest_probability=float(p_strang.max()),
                   max_probability_error_vs_strang=float(np.abs(p - p_strang).max()),
                   max_probability_difference_from_first_order=float(np.abs(p - p_first).max()),
                   total_variation_from_strang=float(0.5 * np.abs(p - p_strang).sum()),
                   total_variation_from_first_order=float(0.5 * np.abs(p - p_first).sum()))
    return res


# --------------------------------------------------------------------------------------------------
# Block-by-block check at any size
# --------------------------------------------------------------------------------------------------

def _diagonal_prefix(ops, start: int) -> int:
    i = start
    while i < len(ops) and (ops[i][0] in DIAGONAL_1Q or ops[i][0] == "cx") and ops[i][3] is None:
        i += 1
    return i


def read_parity_network(ops, n_qubits: int) -> dict:
    """A list of cx and single-qubit diagonal gates as {frozenset of qubits: lam}: the layer is
    prod_S exp(i lam_S [parity of S is odd]) up to a global phase. Raises if the CX gates do not return every
    qubit to itself."""
    par = {}                         # qubit -> frozenset (only qubits that were touched)
    acc: dict = {}
    for name, qs, p, cond in ops:
        if name == "cx":
            a = par.get(qs[0], frozenset((qs[0],)))
            b = par.get(qs[1], frozenset((qs[1],)))
            par[qs[1]] = a ^ b
        else:
            lam = p if name == "rz" else DIAGONAL_1Q[name]
            S = par.get(qs[0], frozenset((qs[0],)))
            acc[S] = acc.get(S, 0.0) + lam
    for q, S in par.items():
        if S != frozenset((q,)):
            raise ValueError(f"qubit {q} is left holding a parity of {sorted(S)}")
    return acc


def _phase_table(strings: dict, qubits: list) -> np.ndarray:
    """exp(i sum_S lam_S [parity of S odd]) on all configurations of `qubits` (little-endian index)."""
    n = len(qubits)
    pos = {q: i for i, q in enumerate(qubits)}
    idx = np.arange(2 ** n)
    tot = np.zeros(2 ** n)
    for S, lam in strings.items():
        odd = np.zeros(2 ** n, dtype=np.int64)
        for q in S:
            odd ^= (idx >> pos[q]) & 1
        tot += lam * odd
    return np.exp(1j * tot)


def check_diagonal_layer(ops, ref: Reference, with_centering: bool, scale: float = 1.0) -> dict:
    """The whole diagonal layer of one step against `scale` times the lattice energy, site by site and link by
    link. The centering phases, where expected, are not scaled.
    Reference split: a link table B(phi_x, phi_y) = (w/2)(phi_x - phi_y)^2 has a part that depends on both
    sites, B - <B>_x - <B>_y + <B>, and site parts <B>_y(phi_x), which join the site potential. The circuit's
    strings are grouped by the sites they touch and each group is compared on every configuration."""
    nq, K = ref.n_q, ref.K
    strings = read_parity_network(ops, ref.n_data)
    by_support: dict = {}
    for S, lam in strings.items():
        sites = tuple(sorted({q // nq for q in S}))
        if max(S) >= ref.n_data:
            raise ValueError("the diagonal layer touches an ancilla")
        by_support.setdefault(sites, {})[S] = lam
    links = ref.links()
    tau = scale * ref.tau
    site_ref = [tau * ref.site_potential(ref.phi) for _ in range(ref.V)]
    for (x, y), mult in links.items():
        B = tau * ref.link_energy(mult)
        site_ref[x] = site_ref[x] + B.mean(axis=1)
        site_ref[y] = site_ref[y] + B.mean(axis=0)
    err_site = err_link = 0.0
    seen_links = set()
    for sites, group in by_support.items():
        if len(sites) == 1:
            continue
        if len(sites) != 2 or sites not in links:
            raise ValueError(f"strings on sites {sites}, which is not a link of the lattice")
        x, y = sites
        seen_links.add(sites)
        qubits = [x * nq + q for q in range(nq)] + [y * nq + q for q in range(nq)]
        got = _phase_table(group, qubits).reshape(K, K).T          # [j_x, j_y]
        B = tau * ref.link_energy(links[sites])
        two = B - B.mean(axis=1, keepdims=True) - B.mean(axis=0, keepdims=True) + B.mean()
        err_link = max(err_link, aligned_error(got, np.exp(-1j * two)))
    if seen_links != set(links):
        raise ValueError("the links of the circuit are not the links of the lattice")
    cen = ref.centering() if with_centering else np.ones(K)
    for x in range(ref.V):
        qubits = [x * nq + q for q in range(nq)]
        got = _phase_table(by_support.get((x,), {}), qubits)
        err_site = max(err_site, aligned_error(got, np.exp(-1j * site_ref[x]) * cen))
    return dict(sites=ref.V, links=len(links), strings=len(strings), max_error_site=err_site,
                max_error_link=err_link)


_KINETIC_CACHE: dict = {}


def check_kinetic_block(ops, site: int, ref: Reference) -> dict:
    """One kinetic block as a dense matrix on its site and its ancilla, for every measurement record.
    Expected: D^dag M D = exp(-i tau Pi^2/2) with the ancilla back in |0> and every outcome at probability 1/2.
    Identical gate sequences on relabelled qubits are checked once."""
    nq, K = ref.n_q, ref.K
    data = [site * nq + q for q in range(nq)]
    anc = sorted({q for op in ops for q in op[1] if q >= ref.n_data})
    if any(q < ref.n_data and q not in data for op in ops for q in op[1]):
        raise ValueError(f"the kinetic block of site {site} touches another site")
    if len(anc) > 1:
        raise ValueError("a kinetic block uses more than one ancilla")
    local = {q: i for i, q in enumerate(data + anc)}
    sig = tuple((name, tuple(local[q] for q in qs), repr(p) if name == "rz" else (0 if p is None else 1),
                 cond is not None) for name, qs, p, cond in ops)
    key = (sig, ref.n_q, ref.tau, ref.dpi)
    if key in _KINETIC_CACHE:
        return dict(_KINETIC_CACHE[key], cached=True)
    n = nq + len(anc)
    lops = [(name, tuple(local[q] for q in qs), p, cond) for name, qs, p, cond in ops]
    n_meas = sum(1 for op in lops if op[0] == "measure")
    d = ref.centering()
    target = ref.kinetic_unitary()
    worst = leak = prob_dev = 0.0
    for record in itertools.product((0, 1), repeat=n_meas):
        M = np.zeros((K, K), dtype=complex)
        for j in range(K):
            psi = np.zeros(2 ** n, dtype=complex)       # flat index = sum_q bit_q 2^q, ancilla on top
            psi[j] = 1.0
            info = run(lops, psi, n, forced=list(record))
            M[:, j] = psi[:K]
            leak = max(leak, float(np.abs(psi[K:]).max()) if len(anc) else 0.0)
            if info["probs"]:
                prob_dev = max(prob_dev, max(abs(p - 0.5) for p in info["probs"]))
        worst = max(worst, aligned_error(np.conj(d)[:, None] * M * d[None, :], target))
    res = dict(max_error=worst, ancilla_leak=leak, max_outcome_prob_minus_half=prob_dev,
               measurement_records=2 ** n_meas, cached=False)
    _KINETIC_CACHE[key] = res
    return res


def check_circuit_blocks(ops, ref: Reference, n_steps: int, first_has_centering: bool, last_centering: bool,
                         first_scale: float = 1.0):
    """Cut a gate list into n_steps x (diagonal layer, V kinetic blocks) and an optional last centering layer,
    and check every piece. The cut uses the structure only: a diagonal layer is the run of cx and
    single-qubit diagonal gates, and a kinetic block ends at its 2 n_q-th Hadamard on field qubits. The
    diagonal layer of step 1 is compared with first_scale times the energy, every other one with the energy.
    Raises if the pieces do not exhaust the list or a site is missing."""
    nq = ref.n_q
    i = 0
    out = dict(steps=n_steps, pieces=0, kinetic_blocks=0, distinct_kinetic_blocks=0, max_error_site=0.0,
               max_error_link=0.0, max_error_kinetic=0.0, max_ancilla_leak=0.0, max_outcome_prob_minus_half=0.0,
               max_error_last_centering=0.0)
    for s in range(n_steps):
        j = _diagonal_prefix(ops, i)
        r = check_diagonal_layer(ops[i:j], ref, with_centering=(first_has_centering and s == 0),
                                 scale=(first_scale if s == 0 else 1.0))
        out["pieces"] += 1
        out["max_error_site"] = max(out["max_error_site"], r["max_error_site"])
        out["max_error_link"] = max(out["max_error_link"], r["max_error_link"])
        i = j
        seen = set()
        for _ in range(ref.V):
            start, n_h, site = i, 0, None
            while n_h < 2 * nq:
                if i >= len(ops):
                    raise ValueError("the gate list ends inside a kinetic block")
                name, qs, p, cond = ops[i]
                for q in qs:
                    if q < ref.n_data:
                        if site is None:
                            site = q // nq
                        elif q // nq != site:
                            raise ValueError("a kinetic block touches two sites")
                if name == "h" and qs[0] < ref.n_data:
                    n_h += 1
                i += 1
            if site in seen:
                raise ValueError(f"site {site} has two kinetic blocks in step {s}")
            seen.add(site)
            r = check_kinetic_block(ops[start:i], site, ref)
            out["pieces"] += 1
            out["kinetic_blocks"] += 1
            out["distinct_kinetic_blocks"] += not r["cached"]
            out["max_error_kinetic"] = max(out["max_error_kinetic"], r["max_error"])
            out["max_ancilla_leak"] = max(out["max_ancilla_leak"], r["ancilla_leak"])
            out["max_outcome_prob_minus_half"] = max(out["max_outcome_prob_minus_half"],
                                                     r["max_outcome_prob_minus_half"])
        if seen != set(range(ref.V)):
            raise ValueError("a site has no kinetic block")
    tail = ops[i:]
    if last_centering:
        strings = read_parity_network(tail, ref.n_data)
        d = np.conj(ref.centering())
        for x in range(ref.V):
            qubits = [x * nq + q for q in range(nq)]
            group = {S: lam for S, lam in strings.items() if S <= set(qubits)}
            out["max_error_last_centering"] = max(out["max_error_last_centering"],
                                                  aligned_error(_phase_table(group, qubits), d))
        if any(len(S) != 1 or min(S) >= ref.n_data for S in strings):
            raise ValueError("the last centering layer is not single-qubit phases on field qubits")
        out["pieces"] += 1
    elif tail:
        raise ValueError(f"{len(tail)} gates are left after the last step")
    out["gates"] = len(ops)
    return out


# --------------------------------------------------------------------------------------------------
# Script: the exported files
# --------------------------------------------------------------------------------------------------

def reference_from_parameters(p: dict) -> Reference:
    return Reference(p["dims"], p["n_q"], p["a_mphi"], p["dt_mphi"], p["alpha"], p["lam_over_mphi"])


def assemble_from_manifest(entry: dict, unit_text: str, which: str = "headline", repetitions: int | None = None) -> str:
    """A full circuit as manifest.json describes it under full_circuits[which]: the declarations of the step
    file, the prologue, the gate lines of the step file with the lines of first_step_replace exchanged,
    (repetitions - 1) further copies of the gate lines, the epilogue."""
    if which not in entry["full_circuits"]:
        raise ValueError(which)
    rec = entry["full_circuits"][which]
    reps = entry["repetitions"] if repetitions is None else repetitions
    head = [l for l in unit_text.splitlines() if l.strip().startswith(_HEADER)]
    body = body_lines(unit_text)
    first = list(body)
    for index, old, new in rec["first_step_replace"]:
        if first[index] != old:
            raise ValueError(f"gate line {index} of the unit is not the line the manifest replaces")
        first[index] = new
    return "\n".join(head + rec["prologue"] + first + body * (reps - 1) + rec["epilogue"]) + "\n"


def assembly_expectation(rec: dict) -> dict:
    """What an assembly of the manifest states about itself, as arguments of check_circuit_blocks: the factor
    on the first diagonal layer from its product form, and whether a last centering layer is present. The
    first centering layer is part of every assembly."""
    return dict(first_has_centering=True, last_centering=(rec["boundary"] != "readout_dropped"),
                first_scale=FIRST_SCALE[rec["product"]])


def check_exports(here: str, verbose: bool = True) -> dict:
    with open(os.path.join(here, "manifest.json")) as fh:
        man = json.load(fh)
    out = {}
    for e in man["files"]:
        t0 = time.time()
        with open(os.path.join(here, e["unit_file"])) as fh:
            unit_text = fh.read()
        ref = reference_from_parameters(e["parameters"])
        n, n_cl, ops = parse_qasm(unit_text)
        unit = check_circuit_blocks(ops, ref, 1, first_has_centering=False, last_centering=False)
        rec = dict(qubits=n, unit=unit, unit_counts=recount(ops), dphi=ref.dphi, dpi=ref.dpi, n_sigma=ref.n_sigma,
                   unit_sha256_matches_manifest=hashlib.sha256(unit_text.encode()).hexdigest() == e["unit_sha256"],
                   derived_matches_manifest=bool(abs(ref.dphi - e["derived"]["dphi"]) < 1e-12
                                                 and abs(ref.dpi - e["derived"]["dpi"]) < 1e-12),
                   assemblies=list(e["full_circuits"]))
        texts = {}
        for which, m in e["full_circuits"].items():
            texts[which] = assemble_from_manifest(e, unit_text, which)
            _, _, fops = parse_qasm(texts[which])
            rec[f"assembled_{which}"] = check_circuit_blocks(fops, ref, e["repetitions"], **assembly_expectation(m))
            c = recount(fops)
            rec[f"assembled_{which}_counts"] = c
            rec[f"assembled_{which}_matches_manifest"] = bool(
                hashlib.sha256(texts[which].encode()).hexdigest() == m["sha256"]
                and (c["gates"], c["toffoli"], c["rot"], c["t"]) == (m["gates"], m["n_toffoli"], m["n_rot"],
                                                                    m["n_t_fixed"]))
            early = m.get("early_time")
            if early:
                etext = assemble_from_manifest(e, unit_text, which, early["repetitions"])
                _, _, eops = parse_qasm(etext)
                rec[f"assembled_{which}_early_time"] = check_circuit_blocks(eops, ref, early["repetitions"],
                                                                            **assembly_expectation(m))
                c = recount(eops)
                rec[f"assembled_{which}_early_time_counts"] = c
                rec[f"assembled_{which}_early_time_matches_manifest"] = bool(
                    hashlib.sha256(etext.encode()).hexdigest() == early["sha256"]
                    and (c["gates"], c["toffoli"], c["rot"], c["t"]) == (early["gates"], early["n_toffoli"],
                                                                        early["n_rot"], early["n_t_fixed"]))
                on_disk = os.path.join(here, early["file_on_demand"])
                if os.path.exists(on_disk):
                    with open(on_disk) as fh:
                        rec["early_file_on_disk_is_the_headline_assembly"] = fh.read() == etext
        on_disk = os.path.join(here, e["full_file_on_demand"])
        if os.path.exists(on_disk):
            with open(on_disk) as fh:
                rec["full_file_on_disk_is_the_headline_assembly"] = fh.read() == texts["headline"]
        rec["seconds"] = round(time.time() - t0, 1)
        out[e["unit_file"]] = rec
        if verbose:
            u = rec["unit"]
            print(f"{e['unit_file']}: {n} qubits, {u['gates']} gates, {u['pieces']} pieces; errors site "
                  f"{u['max_error_site']:.1e} link {u['max_error_link']:.1e} kinetic {u['max_error_kinetic']:.1e}")
            for which in e["full_circuits"]:
                for tag, reps in (("", e["repetitions"]),) + (
                        (("_early_time", e["full_circuits"][which]["early_time"]["repetitions"]),)
                        if f"assembled_{which}_early_time" in rec else ()):
                    f = rec[f"assembled_{which}{tag}"]
                    print(f"   {which} ({reps} steps, assembled): {f['gates']} gates, {f['pieces']} pieces; "
                          f"errors site {f['max_error_site']:.1e} link {f['max_error_link']:.1e} kinetic "
                          f"{f['max_error_kinetic']:.1e} last centering {f['max_error_last_centering']:.1e}; "
                          f"hash and counts as in the manifest: {rec[f'assembled_{which}{tag}_matches_manifest']}; "
                          f"counts {rec[f'assembled_{which}{tag}_counts']}")
    return out


def exports_consistent(res: dict) -> bool:
    """Every hash and count of check_exports equals the manifest, and a full file on disk is the assembly."""
    return all(v for r in res.values() for k, v in r.items() if k.endswith("_matches_manifest")
               or k.endswith("_on_disk_is_the_headline_assembly"))


def _worst(d) -> float:
    w = 0.0
    for k, v in d.items():
        if isinstance(v, dict):
            w = max(w, _worst(v))
        elif k.startswith("max_") and isinstance(v, float):
            w = max(w, v)
    return w


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    if "--statevector" in sys.argv:
        a = sys.argv
        path = a[a.index("--statevector") + 1]
        dims = tuple(int(x) for x in a[a.index("--dims") + 1].split(","))
        nq = int(a[a.index("--nq") + 1])
        steps = int(a[a.index("--steps") + 1])
        get = lambda flag, default: float(a[a.index(flag) + 1]) if flag in a else default
        ref = Reference(dims, nq, get("--a", 0.5), get("--dt", 0.1), get("--alpha", 0.5), get("--lam", 0.194))
        product = a[a.index("--product") + 1] if "--product" in a else "first_order"
        t0 = time.time()
        with open(path) as fh:
            res = check_statevector(fh.read(), ref, steps, seed=int(get("--seed", 0)),
                                    drop_last_centering="--drop-last-centering" in a,
                                    first_scale=FIRST_SCALE[product], probabilities="--probabilities" in a)
        res["product"] = product
        res.update(dims=list(dims), n_q=nq, seconds=round(time.time() - t0, 1), file=os.path.basename(path))
        print(json.dumps(res, indent=1))
        if "--json" in a:
            with open(a[a.index("--json") + 1], "w") as fh:
                json.dump(res, fh, indent=1)
                fh.write("\n")
        sys.exit(0 if res["max_error"] < TOL else 1)
    res = check_exports(here)
    worst = _worst(res)
    print(f"largest error over all pieces: {worst:.2e}")
    print(f"hashes and counts of the files and assemblies as in manifest.json: {exports_consistent(res)}")
    sys.exit(0 if worst < TOL and exports_consistent(res) else 1)
