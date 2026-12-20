"""Second-pass check of the Ch. 8 scalar circuits. Written for the review. It imports nothing from build.py,
count.py or verify_independent.py.

Extended on 2026-12-19 for the headline circuit of the ruling of that day: with K the kinetic and V the
diagonal part of a step, the headline is (K V)^(n-1) K V^(1/2) without the last centering layer. It assumes a
field-basis readout. The first-order product (K V)^n is `first_order` below, the headline form `second_order`.

What it does, all from the OpenQASM text:

  recount      qubits, ccx, rz, t, tdg, cx and the rest with its own parser. T total by the report convention
               (estimates/common.py: 7 T per Toffoli, t_per_rotation(eps_rot_for(N_rot, 1e-2))). T-depth with
               its own scheduler. Compared with counts.json and with the model's line items.
  blocks       a circuit of any size is cut by structure into diagonal layers and one kinetic block per site.
               Diagonal layer, two ways: (A) as a parity network, every site on its K values and every link on
               its K^2 pairs, (B) the whole register at once on random configurations by pushing bit strings
               through the gates. Kinetic block: every measurement record as a Kraus operator on site + ancilla.
  statevector  a complete circuit of a reduced lattice against the product of the reference, and its field-basis
               probabilities against the second-order (Strang) product written out with two half layers per step.
  physics      what the reference itself is worth: oscillator spectrum on the field grid, and the Trotter error
               of 20 steps on a 2x2 lattice for the first-order product, the Strang product and the product of
               the headline circuit (information, not a pass/fail check). --trotter runs it on another lattice.
  selftest     faults written into the 6^2 step file in memory, and into the assembled headline circuit, must be
               found.

The reference is built from the chapter's potential and the study code, not from the circuit:

  potential and vacua     applications/ch08_baryogenesis/bubble/critical_bubble.py (U, stationary), imported
  site widths, grid rule  the same file (site_widths at zero temperature, n_sigma_supported), imported
  lattice units           phi_lat = sqrt(a) phi, so V_lat = (a m)^2 s^2 U(phi_lat / s), s^2 = a m alpha / (2 lambda / m)
  gradient                (1/2) sum over links (phi_x - phi_y)^2, links from coordinates, site (x0, x1) = x0 L1 + x1
  kinetic                 Pi^2 as a real symmetric K x K matrix, (Pi^2)_jj' = (dpi^2 / K) sum_k (k - c)^2
                          cos(2 pi (k - c)(j - j') / K), c = (K - 1)/2, dpi = 2 pi / (K dphi), exponentiated by eigh
  one step                prod_x exp(-i tau Pi_x^2 / 2) . exp(-i tau [potential + gradient]), tau = dt / a
  products                first_order (K V)^n. second_order (K V)^(n-1) K V^(1/2), which has the field-basis
                          probabilities of the Strang product (V^(1/2) K V^(1/2))^n

Run from the repository root:

    python circuits/ch08_scalar_bubble/independent_check.py                  # everything on the exported files
    python circuits/ch08_scalar_bubble/independent_check.py --variants DIR   # also full circuits found in DIR
    python circuits/ch08_scalar_bubble/independent_check.py --statevector F.qasm --dims 3,3 --nq 3 --steps 2
    python circuits/ch08_scalar_bubble/independent_check.py --trotter 3,2 --nq 4 --steps 20 --json OUT

--statevector takes --product second_order (default first_order), --no-last-centering, --threads N and --fuse
(see run_statevector) and --json OUT. The main run takes --attach OUT ... to store such records, --trotter-records
OUT ... to store records of --trotter, --mutations FILE to store the summary of the mutation runs, and
--reduced DIR to compare the statevector runner with and without its devices.

DIR holds full circuits written by the generator, one file per variant, named
<instance>__<cphase>__<product>__<boundary>.qasm (for example
bubble_6x6_nphi16__measure__second_order__readout_dropped.qasm, the headline), and with __ws<N> appended for a
circuit with N workspace qubits. They are not in the repository. A scratch driver wrote them with
build.to_qasm(build.build_circuit(build.BENCHMARKS[name], cphase, boundary, product=product)). The results of
the last run are in independent_check.json.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import itertools
import json
import math
import os
import re
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
TWO_PI = 2.0 * math.pi
TOL = 1e-9
FIRST_SCALE = {"first_order": 1.0, "second_order": 0.5}      # factor on the diagonal layer of step 1
PHASE_OF = {"t": math.pi / 4, "tdg": -math.pi / 4, "s": math.pi / 2, "sdg": -math.pi / 2, "z": math.pi}
ARITY = {"h": 1, "x": 1, "z": 1, "s": 1, "sdg": 1, "t": 1, "tdg": 1, "rz": 1, "cx": 2, "cz": 2, "ccx": 3}


# ======================================================================================================
# 1. QASM text
# ======================================================================================================

_GATE = re.compile(r"^([a-z]+)(?:\(([^()]*)\))?\s+(q\[\d+\](?:\s*,\s*q\[\d+\])*)\s*;$")
_MEAS = re.compile(r"^c\[(\d+)\]\s*=\s*measure\s+q\[(\d+)\]\s*;$")
_COND = re.compile(r"^if\s*\(\s*c\[(\d+)\]\s*\)\s*\{\s*(.*?)\s*\}$")
_QDECL = re.compile(r"^qubit\[(\d+)\]\s+q\s*;$")
_CDECL = re.compile(r"^bit\[(\d+)\]\s+c\s*;$")
_IDX = re.compile(r"\[(\d+)\]")


def read_qasm(text: str):
    """(n_qubits, n_clbits, gates). A gate is (name, qubits, angle or classical bit, condition bit or None).
    Every line must be one of the forms the files use. Anything else is an error."""
    lines = [l.strip() for l in text.split("\n")]
    if lines[0] != "OPENQASM 3.0;" or lines[1] != 'include "stdgates.inc";':
        raise ValueError("header")
    nq, nc, gates = None, 0, []
    for no, s in enumerate(lines[2:], 3):
        if not s:
            continue
        m = _QDECL.match(s)
        if m:
            if nq is not None or gates:
                raise ValueError(f"line {no}: second qubit declaration")
            nq = int(m.group(1))
            continue
        m = _CDECL.match(s)
        if m:
            if gates:
                raise ValueError(f"line {no}: declaration after a gate")
            nc = int(m.group(1))
            continue
        if nq is None:
            raise ValueError(f"line {no}: gate before the qubit declaration")
        m = _MEAS.match(s)
        if m:
            cb, q = int(m.group(1)), int(m.group(2))
            if cb >= nc or q >= nq:
                raise ValueError(f"line {no}: index out of range")
            gates.append(("measure", (q,), cb, None))
            continue
        cond = None
        m = _COND.match(s)
        if m:
            cond, s = int(m.group(1)), m.group(2)
            if cond >= nc:
                raise ValueError(f"line {no}: classical bit out of range")
        m = _GATE.match(s)
        if not m:
            raise ValueError(f"line {no}: cannot read {s!r}")
        name, par, args = m.group(1), m.group(2), m.group(3)
        qs = tuple(int(i) for i in _IDX.findall(args))
        if name not in ARITY or len(qs) != ARITY[name] or len(set(qs)) != len(qs) or max(qs) >= nq:
            raise ValueError(f"line {no}: bad gate {s!r}")
        if (name == "rz") != (par is not None):
            raise ValueError(f"line {no}: bad parameter {s!r}")
        gates.append((name, qs, float(par) if par is not None else None, cond))
    return nq, nc, gates


def tally(nq: int, gates) -> dict:
    """Counts from the parsed text."""
    out = dict(gates=len(gates), qubits_declared=nq, ccx=0, rz=0, t=0, tdg=0, cx=0, cz=0, h=0, x=0, z=0, s=0,
               sdg=0, measure=0, conditioned=0)
    touched = set()
    min_abs, min_gap = math.inf, math.inf
    for name, qs, par, cond in gates:
        out[name] += 1
        touched.update(qs)
        if cond is not None:
            out["conditioned"] += 1
            if name not in ("cz", "x"):
                raise ValueError("a gate other than cz or x under a classical condition")
        if name == "rz":
            k = par / (math.pi / 4)
            min_gap = min(min_gap, abs(k - round(k)) * math.pi / 4)
            min_abs = min(min_abs, abs(par))
    out["qubits_touched"] = len(touched)
    out["t_gates"] = out["t"] + out["tdg"]
    out["clifford"] = out["cx"] + out["cz"] + out["h"] + out["x"] + out["z"] + out["s"] + out["sdg"]
    out["rz_smallest_angle"] = None if out["rz"] == 0 else min_abs
    out["rz_smallest_distance_to_a_multiple_of_pi_over_4"] = None if out["rz"] == 0 else min_gap
    return out


def crude_count(text: str) -> dict:
    """A second count that does not use the parser: line prefixes only."""
    out = dict(ccx=0, rz=0, t=0, tdg=0, cx=0, measure=0, conditioned=0)
    for l in text.split("\n"):
        l = l.strip()
        if l.startswith("if"):
            out["conditioned"] += 1
        elif l.startswith("ccx "):
            out["ccx"] += 1
        elif l.startswith("rz("):
            out["rz"] += 1
        elif l.startswith("tdg "):
            out["tdg"] += 1
        elif l.startswith("t "):
            out["t"] += 1
        elif l.startswith("cx "):
            out["cx"] += 1
        elif "measure" in l:
            out["measure"] += 1
    return out


def report_t(n_ccx: int, n_rz: int, n_t: int, eps_syn: float = 1e-2) -> dict:
    """T total by the report convention, from estimates/common.py, with the closed form next to it."""
    if REPO not in sys.path:
        sys.path.insert(0, REPO)
    from estimates.common import EPS_SYN, eps_rot_for, t_per_rotation, toffoli_t
    assert EPS_SYN == eps_syn
    eps = eps_rot_for(n_rz, eps_syn) if n_rz else float("nan")
    c_rot = t_per_rotation(eps) if n_rz else 0.0
    own = 1.15 * math.log2(math.sqrt(n_rz / eps_syn)) + 9.2 if n_rz else 0.0
    assert abs(own - c_rot) < 1e-9
    return dict(eps_rot=eps, c_rot=c_rot, t_total=toffoli_t(n_ccx, "and") + n_t + n_rz * c_rot,
                t_per_toffoli=toffoli_t(1, "and"))


def asap_depth(nq: int, nc: int, gates, w_rot: float) -> float:
    """Longest path with Toffoli 1, T 1, rotation w_rot, everything else 0. A conditioned gate waits for its bit."""
    free = [0.0] * nq
    cfree = [0.0] * max(nc, 1)
    for name, qs, par, cond in gates:
        t0 = max(free[q] for q in qs)
        if cond is not None:
            t0 = max(t0, cfree[cond])
        t1 = t0 + (1.0 if name in ("ccx", "t", "tdg") else w_rot if name == "rz" else 0.0)
        for q in qs:
            free[q] = t1
        if name == "measure":
            cfree[par] = t1
    return max(free)


def rotation_layers(nq: int, nc: int, gates, cap=None) -> int:
    """Layers of rz gates, all other gates free. With cap: at most cap rz per layer, gates taken in file order."""
    free = [0] * nq
    cfree = [0] * max(nc, 1)
    load: dict = {}
    for name, qs, par, cond in gates:
        v = max(free[q] for q in qs)
        if cond is not None:
            v = max(v, cfree[cond])
        if name == "rz":
            v += 1
            if cap is not None:
                while load.get(v, 0) >= cap:
                    v += 1
                load[v] = load.get(v, 0) + 1
        for q in qs:
            free[q] = v
        if name == "measure":
            cfree[par] = v
    return max(free)


# ======================================================================================================
# 2. Reference
# ======================================================================================================

def _study():
    path = os.path.join(REPO, "applications", "ch08_baryogenesis", "bubble", "critical_bubble.py")
    spec = importlib.util.spec_from_file_location("ch08_study_critical_bubble", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class Lattice:
    """The digitized lattice Hamiltonian of one instance, from the physical inputs."""

    def __init__(self, dims, n_q: int, a_mphi: float = 0.5, dt_mphi: float = 0.1, alpha: float = 0.5,
                 lam_over_mphi: float = 0.194):
        st = _study()
        self.dims = tuple(int(d) for d in dims)
        self.V = int(np.prod(self.dims))
        self.n_q, self.K = n_q, 1 << n_q
        self.n_data = self.V * n_q
        self.h, self.alpha = a_mphi, alpha
        self.tau = dt_mphi / a_mphi
        self.scale = math.sqrt(a_mphi * alpha / (2.0 * lam_over_mphi))
        chi_true = st.stationary(alpha)[1]
        assert abs(st.dU(chi_true, alpha)) < 1e-12 and st.d2U(chi_true, alpha) > 0 and st.U(chi_true, alpha) < 0
        self.phi_true = self.scale * chi_true
        # free-field site widths in the false vacuum, zero temperature
        w2 = np.full(self.dims, a_mphi ** 2)
        for ax, L in enumerate(self.dims):
            shape = [1] * len(self.dims)
            shape[ax] = L
            w2 = w2 + (2.0 - 2.0 * np.cos(TWO_PI * np.arange(L) / L)).reshape(shape)
        w = np.sqrt(w2)
        self.sigma_phi = math.sqrt(float((0.5 / w).mean()))
        self.sigma_pi = math.sqrt(float((0.5 * w).mean()))
        self.omega_max = float(w.max())
        if len(self.dims) == 2:
            sp, spi, wmax = st.site_widths(self.dims[0], self.dims[1], a_mphi, 0.0, "p")
            assert abs(sp - self.sigma_phi) < 1e-12 and abs(spi - self.sigma_pi) < 1e-12
        # grid rule of the study, then two Newton steps to take the root to machine precision
        n = st.n_sigma_supported(self.K, self.phi_true, self.sigma_phi, self.sigma_pi)
        for _ in range(3):
            f = (self.phi_true + 2 * n * self.sigma_phi) * (2 * n * self.sigma_pi) - TWO_PI * self.K
            df = 2 * self.sigma_phi * 2 * n * self.sigma_pi + (self.phi_true + 2 * n * self.sigma_phi) * 2 * self.sigma_pi
            n -= f / df
        self.n_sigma = n
        self.dphi = (self.phi_true + 2 * n * self.sigma_phi) / self.K
        self.dpi = TWO_PI / (self.K * self.dphi)
        self.c = (self.K - 1) / 2.0
        self.phi = self.phi_true / 2.0 + self.dphi * (np.arange(self.K) - self.c)
        self.v_site = a_mphi ** 2 * self.scale ** 2 * st.U(self.phi / self.scale, alpha)
        # nearest neighbours from coordinates
        self.links: dict = {}
        for coord in itertools.product(*[range(L) for L in self.dims]):
            x = self.site(coord)
            for ax, L in enumerate(self.dims):
                nb = list(coord)
                nb[ax] = (nb[ax] + 1) % L
                y = self.site(nb)
                if x != y:
                    key = (min(x, y), max(x, y))
                    self.links[key] = self.links.get(key, 0) + 1
        self.center_angle = [math.pi * (self.K - 1) * 2 ** q / self.K for q in range(n_q)]

    def site(self, coord) -> int:
        x = 0
        for cc, L in zip(coord, self.dims):
            x = x * L + cc
        return x

    def energy(self, cfg: np.ndarray) -> np.ndarray:
        """Potential plus gradient energy of configurations cfg[i, x] = grid index of site x."""
        e = self.v_site[cfg].sum(axis=1)
        for (x, y), mult in self.links.items():
            e = e + 0.5 * mult * (self.phi[cfg[:, x]] - self.phi[cfg[:, y]]) ** 2
        return e

    def pi_squared(self) -> np.ndarray:
        k = np.arange(self.K) - self.c
        d = np.arange(self.K)[:, None] - np.arange(self.K)[None, :]
        return (self.dpi ** 2 / self.K) * np.einsum("k,kab->ab", k ** 2, np.cos(TWO_PI * k[:, None, None] * d / self.K))

    def kinetic(self, tau=None) -> np.ndarray:
        """exp(-i tau Pi^2 / 2) on one site, in the field basis."""
        e, v = np.linalg.eigh(self.pi_squared())
        return (v * np.exp(-0.5j * (self.tau if tau is None else tau) * e)) @ v.T

    def centering(self) -> np.ndarray:
        """Diagonal of D on one site: exp(i sum_q lam_q bit_q) = exp(2 pi i c j / K)."""
        return np.exp(TWO_PI * 1j * self.c * np.arange(self.K) / self.K)

    def summary(self) -> dict:
        return dict(dims=list(self.dims), n_q=self.n_q, tau=self.tau, field_scale=self.scale, phi_true=self.phi_true,
                    sigma_phi=self.sigma_phi, sigma_pi=self.sigma_pi, n_sigma=self.n_sigma, dphi=self.dphi,
                    dpi=self.dpi, phi_c=self.phi_true / 2.0, omega_max_dt=self.omega_max * self.tau,
                    links=len(self.links))


# ======================================================================================================
# 3. Blocks
# ======================================================================================================

DIAG = set(PHASE_OF) | {"rz", "cx"}


def cut(gates, lat: Lattice):
    """Cut the gate list by structure: [diagonal layer, V kinetic blocks] repeated, then an optional last
    diagonal piece. A diagonal layer runs to the first H. A kinetic block runs from an H on a data qubit to the
    2 n_q-th H on data qubits. Returns (layers, tail): layers[i] = (diag, [(site, ancilla, block), ...])."""
    nd, nq_site = lat.n_data, lat.n_q
    layers, i, n = [], 0, len(gates)
    while i < n:
        j = i
        while j < n and gates[j][0] != "h":
            j += 1
        diag = gates[i:j]
        for name, qs, par, cond in diag:
            if name not in DIAG or cond is not None or max(qs) >= nd:
                raise ValueError("a diagonal layer holds a gate that is not cx or a phase on the field register")
        if j == n:
            return layers, diag
        i = j
        blocks, seen = [], set()
        for _ in range(lat.V):
            if i >= n or gates[i][0] != "h" or gates[i][1][0] >= nd:
                raise ValueError(f"gate {i}: a kinetic block must start with H on a field qubit")
            site = gates[i][1][0] // nq_site
            if site in seen:
                raise ValueError(f"site {site} has two kinetic blocks in one layer")
            seen.add(site)
            k, n_h, anc = i, 0, set()
            while True:
                if k >= n:
                    raise ValueError("the gate list ends inside a kinetic block")
                name, qs, par, cond = gates[k]
                for q in qs:
                    if q >= nd:
                        anc.add(q)
                    elif q // nq_site != site:
                        raise ValueError(f"gate {k}: kinetic block of site {site} touches another site")
                if name == "h" and qs[0] < nd:
                    n_h += 1
                    if n_h == 2 * nq_site:
                        break
                k += 1
            if len(anc) > 1:
                raise ValueError(f"kinetic block of site {site} uses {len(anc)} workspace qubits")
            blocks.append((site, (anc.pop() if anc else None), gates[i:k + 1]))
            i = k + 1
        layers.append((diag, blocks))
    return layers, []


def parity_terms(diag, nd: int):
    """Read a diagonal layer as a parity network: [(mask, angle)] with the phase exp(i angle parity(mask.x))."""
    mask = [1 << q for q in range(nd)]
    terms = []
    for name, qs, par, cond in diag:
        if name == "cx":
            mask[qs[1]] ^= mask[qs[0]]
        else:
            terms.append((mask[qs[0]], par if name == "rz" else PHASE_OF[name]))
    if mask != [1 << q for q in range(nd)]:
        raise ValueError("the CX gates of a diagonal layer do not return every qubit to itself")
    return terms


def _const_phase_error(delta: np.ndarray) -> float:
    """Largest deviation of exp(i delta) from one common phase."""
    z = np.exp(1j * delta.ravel())
    return float(np.abs(z - z[0]).max())


def check_diag_exhaustive(diag, lat: Lattice, with_centering: bool, scale: float = 1.0) -> dict:
    """(A) every site on its K values, every link on its K^2 pairs. The reference energy is split into its
    one-site parts (potential plus the one-site means of the link energies) and the pure two-site parts.
    `scale` multiplies the energy of the reference (1/2 for a half layer), not the centering phases."""
    K, nq = lat.K, lat.n_q
    j = np.arange(K)
    par = np.array([[bin(m & jj).count("1") & 1 for jj in range(K)] for m in range(K)], dtype=float)   # par[m, j]
    site_tab = np.zeros((lat.V, K))
    link_tab: dict = {}
    n_site_terms = n_link_terms = 0
    for mask, ang in parity_terms(diag, lat.n_data):
        loc = {}
        q = 0
        mm = mask
        while mm:
            if mm & 1:
                loc[q // nq] = loc.get(q // nq, 0) | (1 << (q % nq))
            mm >>= 1
            q += 1
        sites = sorted(loc)
        if len(sites) == 1:
            site_tab[sites[0]] += ang * par[loc[sites[0]]]
            n_site_terms += 1
        elif len(sites) == 2:
            x, y = sites
            tab = link_tab.setdefault((x, y), np.zeros((K, K)))
            tab += ang * np.abs(par[loc[x]][:, None] - par[loc[y]][None, :])     # parity of the sum of two parities
            n_link_terms += 1
        else:
            raise ValueError("a phase on more than two sites")
    if set(link_tab) != set(lat.links):
        raise ValueError(f"links in the circuit differ from the lattice: {sorted(set(link_tab) ^ set(lat.links))[:6]}")
    # reference
    err_site = err_link = 0.0
    mean_other = np.zeros((lat.V, K))
    for (x, y), mult in lat.links.items():
        g = -scale * lat.tau * 0.5 * mult * (lat.phi[:, None] - lat.phi[None, :]) ** 2
        row, col, tot = g.mean(axis=1), g.mean(axis=0), g.mean()
        mean_other[x] += row
        mean_other[y] += col
        pure = g - row[:, None] - col[None, :] + tot
        err_link = max(err_link, _const_phase_error(link_tab[(x, y)] - pure))
    cen = sum(lat.center_angle[q] * ((j >> q) & 1) for q in range(nq)) if with_centering else 0.0
    for x in range(lat.V):
        ref = -scale * lat.tau * lat.v_site + mean_other[x] + cen
        err_site = max(err_site, _const_phase_error(site_tab[x] - ref))
    return dict(max_error_site=err_site, max_error_link=err_link, site_terms=n_site_terms, link_terms=n_link_terms,
                links=len(link_tab))


def check_diag_sampled(diag, lat: Lattice, with_centering: bool, n_cfg: int = 2048, seed: int = 1,
                       scale: float = 1.0) -> float:
    """(B) the whole field register at once: random configurations of all sites are pushed through the gates as
    bit strings and the collected phase is compared with -tau times the lattice energy."""
    rng = np.random.default_rng(seed)
    cfg = rng.integers(0, lat.K, size=(n_cfg, lat.V))
    cfg[0] = 0
    cfg[1] = lat.K - 1
    for i in range(2, min(n_cfg, 2 + lat.V)):          # single-site excursions from a random background
        cfg[i] = cfg[2]
        cfg[i, i - 2] = (cfg[2, i - 2] + 1 + rng.integers(0, lat.K - 1)) % lat.K
    bits = np.zeros((n_cfg, lat.n_data), dtype=bool)
    for x in range(lat.V):
        for q in range(lat.n_q):
            bits[:, x * lat.n_q + q] = (cfg[:, x] >> q) & 1
    start = bits.copy()
    phase = np.zeros(n_cfg)
    for name, qs, par, cond in diag:
        if name == "cx":
            bits[:, qs[1]] ^= bits[:, qs[0]]
        else:
            phase += (par if name == "rz" else PHASE_OF[name]) * bits[:, qs[0]]
    if not np.array_equal(bits, start):
        raise ValueError("a diagonal layer changes a basis state")
    ref = -scale * lat.tau * lat.energy(cfg)
    if with_centering:
        for q in range(lat.n_q):
            ref = ref + lat.center_angle[q] * ((cfg >> q) & 1).sum(axis=1)
    return _const_phase_error(phase - ref)


def _apply_dense(m: np.ndarray, n: int, name: str, qs, par) -> None:
    """Apply a gate to the rows of m (2^n rows, row index = sum bit_q 2^q), in place."""
    idx = np.arange(m.shape[0])
    if name in PHASE_OF or name == "rz":
        m[(idx >> qs[0]) & 1 == 1] *= np.exp(1j * (par if name == "rz" else PHASE_OF[name]))
    elif name == "h":
        lo = idx[(idx >> qs[0]) & 1 == 0]
        hi = lo | (1 << qs[0])
        a, b = m[lo].copy(), m[hi].copy()
        m[lo], m[hi] = (a + b) / math.sqrt(2), (a - b) / math.sqrt(2)
    elif name == "x":
        lo = idx[(idx >> qs[0]) & 1 == 0]
        hi = lo | (1 << qs[0])
        m[np.concatenate([lo, hi])] = m[np.concatenate([hi, lo])]
    elif name == "cz":
        m[((idx >> qs[0]) & 1 == 1) & ((idx >> qs[1]) & 1 == 1)] *= -1.0
    elif name in ("cx", "ccx"):
        ctrl = np.ones(len(idx), dtype=bool)
        for cq in qs[:-1]:
            ctrl &= (idx >> cq) & 1 == 1
        lo = idx[ctrl & ((idx >> qs[-1]) & 1 == 0)]
        hi = lo | (1 << qs[-1])
        m[np.concatenate([lo, hi])] = m[np.concatenate([hi, lo])]
    else:
        raise ValueError(name)


def kraus_operators(block, n_q: int, site: int, anc):
    """Every measurement record of a kinetic block as an operator on the site with the ancilla starting in zero.
    Local qubits: 0..n_q-1 the site, n_q the ancilla. Returns [(record, matrix of 2^(n_q+1) x 2^n_q)]. The
    matrices are not normalized: their squared norms are the record probabilities."""
    n = n_q + (anc is not None)
    loc = {site * n_q + q: q for q in range(n_q)}
    if anc is not None:
        loc[anc] = n_q
    start = np.zeros((1 << n, 1 << n_q), dtype=complex)
    start[np.arange(1 << n_q), np.arange(1 << n_q)] = 1.0
    branches = [((), {}, start)]
    idx = np.arange(1 << n)
    for name, qs, par, cond in block:
        lq = tuple(loc[q] for q in qs)
        if name == "measure":
            new = []
            for rec, bits, m in branches:
                for b in (0, 1):
                    mb = m.copy()
                    mb[(idx >> lq[0]) & 1 != b] = 0.0
                    nb = dict(bits)
                    nb[par] = b
                    new.append((rec + (b,), nb, mb))
            branches = new
            continue
        for rec, bits, m in branches:
            if cond is not None:
                if cond not in bits:
                    raise ValueError("a gate is conditioned on a bit that its block did not measure")
                if not bits[cond]:
                    continue
            _apply_dense(m, n, name, lq, par)
    return [(rec, m) for rec, bits, m in branches]


def check_kinetic(block, lat: Lattice, site: int, anc, target: np.ndarray) -> dict:
    """Every Kraus operator must be the target unitary times a number of modulus 2^(-m/2), with the ancilla
    left in zero."""
    K = lat.K
    ops = kraus_operators(block, lat.n_q, site, anc)
    err = leak = dprob = 0.0
    n_meas = len(ops[0][0])
    for rec, m in ops:
        m = m * 2.0 ** (n_meas / 2.0)
        if m.shape[0] > K:
            leak = max(leak, float(np.abs(m[K:]).max()))
        top = m[:K]
        ph = np.vdot(target.ravel(), top.ravel())
        dprob = max(dprob, abs(float(np.vdot(top.ravel(), top.ravel()).real) / K - 1.0))
        if abs(ph) < 1e-9:
            err = float("inf")
            continue
        err = max(err, float(np.abs(top * np.conj(ph / abs(ph)) - target).max()))
    return dict(error=err, leak=leak, prob=dprob, records=len(ops), measurements=n_meas)


def _relabel(block, n_q: int, site: int, anc):
    """The block with site-relative qubits and classical bits, used to run equal blocks once."""
    cb: dict = {}
    out = []
    for name, qs, par, cond in block:
        lq = tuple(("a" if q == anc else q - site * n_q) for q in qs)
        if name == "measure":
            cb[par] = len(cb)
            out.append((name, lq, cb[par], None))
        else:
            out.append((name, lq, par, None if cond is None else cb.get(cond, ("unmeasured", cond))))
    return tuple(out)


def check_blocks(gates, lat: Lattice, n_steps: int, last_centering: bool, first_centering: bool = True,
                 sample: int = 2048, first_scale: float = 1.0) -> dict:
    """The whole gate list as D^dag (prod_x B_x . V)^(n-1) (prod_x B_x . V^first_scale) D: first diagonal layer
    = V^first_scale D, the others = V, every kinetic block B = D exp(-i tau Pi^2/2) D^dag, last piece D^dag. D
    commutes with V, so with first_scale = 1 this is the first-order Trotter product and with first_scale = 1/2
    the product of the headline circuit. A bare step file has neither centering layer (first_centering =
    last_centering = False)."""
    layers, tail = cut(gates, lat)
    if len(layers) != n_steps:
        raise ValueError(f"{len(layers)} layers, expected {n_steps}")
    target = (lat.centering()[:, None] * lat.kinetic()) * np.conj(lat.centering())[None, :]
    out = dict(pieces=0, gates=0, diagonal_layers=len(layers), kinetic_blocks=0, distinct_diagonal_layers=0,
               distinct_kinetic_blocks=0, max_error_site=0.0, max_error_link=0.0, max_error_sampled_register=0.0,
               max_error_kinetic=0.0, max_ancilla_leak=0.0, max_record_prob_dev=0.0, max_error_last_centering=0.0,
               measurement_records_per_block=0, ancillas_used=set(), sites_per_layer_ok=True)
    seen_diag: dict = {}
    seen_kin: dict = {}
    for s, (diag, blocks) in enumerate(layers):
        cen = first_centering and s == 0
        scale = first_scale if s == 0 else 1.0
        key = (cen, scale, tuple(diag))
        if key not in seen_diag:
            a = check_diag_exhaustive(diag, lat, with_centering=cen, scale=scale)
            b = check_diag_sampled(diag, lat, with_centering=cen, n_cfg=sample, seed=7 + s, scale=scale)
            seen_diag[key] = (a, b)
        a, b = seen_diag[key]
        out["max_error_site"] = max(out["max_error_site"], a["max_error_site"])
        out["max_error_link"] = max(out["max_error_link"], a["max_error_link"])
        out["max_error_sampled_register"] = max(out["max_error_sampled_register"], b)
        out["pieces"] += 1
        out["gates"] += len(diag)
        if sorted(b_[0] for b_ in blocks) != list(range(lat.V)):
            out["sites_per_layer_ok"] = False
        for site, anc, block in blocks:
            if anc is not None:
                out["ancillas_used"].add(anc)
            k = _relabel(block, lat.n_q, site, anc)
            if k not in seen_kin:
                seen_kin[k] = check_kinetic(block, lat, site, anc, target)
            r = seen_kin[k]
            out["max_error_kinetic"] = max(out["max_error_kinetic"], r["error"])
            out["max_ancilla_leak"] = max(out["max_ancilla_leak"], r["leak"])
            out["max_record_prob_dev"] = max(out["max_record_prob_dev"], r["prob"])
            out["measurement_records_per_block"] = max(out["measurement_records_per_block"], r["records"])
            out["pieces"] += 1
            out["kinetic_blocks"] += 1
            out["gates"] += len(block)
    out["distinct_diagonal_layers"] = len(seen_diag)
    out["distinct_kinetic_blocks"] = len(seen_kin)
    if last_centering:
        if not tail or any(g[0] == "cx" for g in tail):
            raise ValueError("the last centering layer is missing or holds a CX")
        tab = np.zeros((lat.V, lat.K))
        j = np.arange(lat.K)
        for name, qs, par, cond in tail:
            x, q = divmod(qs[0], lat.n_q)
            tab[x] += (par if name == "rz" else PHASE_OF[name]) * ((j >> q) & 1)
        ref = -sum(lat.center_angle[q] * ((j >> q) & 1) for q in range(lat.n_q))
        out["max_error_last_centering"] = max(_const_phase_error(tab[x] - ref) for x in range(lat.V))
        out["pieces"] += 1
        out["gates"] += len(tail)
    elif tail:
        raise ValueError("gates after the last kinetic layer")
    if out["gates"] != len(gates):
        raise ValueError("the pieces do not exhaust the gate list")
    out["ancillas_used"] = len(out["ancillas_used"])
    out["max_error"] = max(out[k] for k in ("max_error_site", "max_error_link", "max_error_sampled_register",
                                            "max_error_kinetic", "max_ancilla_leak", "max_record_prob_dev",
                                            "max_error_last_centering"))
    return out


def line_items(gates, lat: Lattice) -> dict:
    """Rotations and exact T by term, read from the structure: phases on one site (on-site), on two sites (link),
    rz on field qubits inside a kinetic block (pi^2), rz on the ancilla (QFT), T and Toffoli inside a kinetic
    block (QFT exact T), rz and T after the last kinetic layer (last centering)."""
    layers, tail = cut(gates, lat)
    out = dict(onsite_rot=0, link_rot=0, pi2_rot=0, qft_rot=0, qft_exact_t=0, qft_toffoli=0, qft_t_gates=0,
               last_centering_rot=0, last_centering_t=0, diagonal_layer_t_gates=0)
    for diag, blocks in layers:
        for mask, ang in parity_terms(diag, lat.n_data):
            k = ang / (math.pi / 4)
            if abs(k - round(k)) < 1e-11:
                out["diagonal_layer_t_gates"] += int(round(k)) % 2
                continue
            sites = {q // lat.n_q for q in range(lat.n_data) if (mask >> q) & 1}
            out["onsite_rot" if len(sites) == 1 else "link_rot"] += 1
        for site, anc, block in blocks:
            for name, qs, par, cond in block:
                if name == "rz":
                    out["qft_rot" if qs[0] == anc else "pi2_rot"] += 1
                elif name == "ccx":
                    out["qft_toffoli"] += 1
                elif name in ("t", "tdg"):
                    out["qft_t_gates"] += 1
    out["qft_exact_t"] = 4 * out["qft_toffoli"] + out["qft_t_gates"]       # 4 T per AND (ruling 2026-12-20)
    for name, qs, par, cond in tail:
        if name == "rz":
            out["last_centering_rot"] += 1
        elif name in ("t", "tdg"):
            out["last_centering_t"] += 1
    return out


# ======================================================================================================
# 4. Statevector
# ======================================================================================================

def _apply_block(v: np.ndarray, n: int, name: str, qs, par) -> None:
    """One gate on a block of 2^n amplitudes (index = sum bit_q 2^q), in place. "zz" is the fused pattern
    cx(a, t), phase(t), cx(a, t): the phase on the states with bit_a xor bit_t = 1."""
    t = v.reshape((2,) * n)

    def sl(fixed: dict):
        s = [slice(None)] * n
        for q, b in fixed.items():
            s[n - 1 - q] = b
        return tuple(s)

    if name in PHASE_OF or name == "rz":
        t[sl({qs[0]: 1})] *= np.exp(1j * (par if name == "rz" else PHASE_OF[name]))
    elif name == "zz":
        e = np.exp(1j * par)
        t[sl({qs[0]: 1, qs[1]: 0})] *= e
        t[sl({qs[0]: 0, qs[1]: 1})] *= e
    elif name == "cz":
        t[sl({qs[0]: 1, qs[1]: 1})] *= -1.0
    elif name == "h":
        a, b = t[sl({qs[0]: 0})], t[sl({qs[0]: 1})]
        c = a.copy()
        a += b
        a *= math.sqrt(0.5)
        c -= b
        c *= math.sqrt(0.5)
        b[...] = c
    elif name == "x":
        a, b = t[sl({qs[0]: 0})], t[sl({qs[0]: 1})]
        c = a.copy()
        a[...] = b
        b[...] = c
    elif name in ("cx", "ccx"):
        fixed = {cq: 1 for cq in qs[:-1]}
        a, b = t[sl({**fixed, qs[-1]: 0})], t[sl({**fixed, qs[-1]: 1})]
        c = a.copy()
        a[...] = b
        b[...] = c
    else:
        raise ValueError(name)


def run_statevector(gates, psi: np.ndarray, n: int, rng, n_data=None, threads: int = 1, fuse: bool = False) -> dict:
    """Run the gate list on psi (2^n amplitudes, index = sum bit_q 2^q) in place. Measurement outcomes are drawn
    from rng with their probabilities and the state is renormalized.

    Three devices save time and change no amplitude:
      - while every amplitude with a workspace bit set is exactly zero (tested with any() after each gate that
        touches a workspace qubit), a gate on field qubits is applied to the field-register part only;
      - with threads = 2^k, a gate that leaves the top k qubits of the active part alone is applied to the 2^k
        contiguous blocks in parallel;
      - with fuse, the pattern cx(a, t), phase(t), cx(a, t) is applied as one phase on bit_a xor bit_t = 1.
        Any other sequence is run gate by gate. test: fused and unfused runs agree (selfcheck_simulator)."""
    nd = n if n_data is None else n_data
    kbits = int(round(math.log2(threads)))
    if 1 << kbits != threads:
        raise ValueError("threads must be a power of two")
    pool = None
    if threads > 1:
        from concurrent.futures import ThreadPoolExecutor
        pool = ThreadPoolExecutor(threads)
    full = psi.reshape((2,) * n)

    def fsl(q, b):
        s = [slice(None)] * n
        s[n - 1 - q] = b
        return tuple(s)

    hi_zero = n > nd and not psi[1 << nd:].any()
    bits: dict = {}
    record, worst_prob, fused, on_field_part = [], 0.0, 0, 0
    i, ng = 0, len(gates)
    while i < ng:
        name, qs, par, cond = gates[i]
        if name == "measure":
            q = qs[0]
            one, zero = full[fsl(q, 1)], full[fsl(q, 0)]
            w1, w0 = float(np.vdot(one, one).real), float(np.vdot(zero, zero).real)
            p1 = w1 / (w0 + w1)
            worst_prob = max(worst_prob, abs(p1 - 0.5))
            b = int(rng.random() < p1)
            if b:
                zero[...] = 0.0
                one *= 1.0 / math.sqrt(w1)
            else:
                one[...] = 0.0
                zero *= 1.0 / math.sqrt(w0)
            bits[par] = b
            record.append(b)
            hi_zero = n > nd and not psi[1 << nd:].any()
            i += 1
            continue
        if cond is not None and not bits[cond]:
            i += 1
            continue
        op, width = (name, qs, par), 1
        if (fuse and name == "cx" and cond is None and i + 2 < ng and gates[i + 2] == gates[i]
                and gates[i + 1][3] is None and gates[i + 1][1] == (qs[1],)
                and (gates[i + 1][0] == "rz" or gates[i + 1][0] in PHASE_OF)):
            g = gates[i + 1]
            op, width = ("zz", qs, g[2] if g[0] == "rz" else PHASE_OF[g[0]]), 3
            fused += 1
        top = max(qs)
        if hi_zero and top < nd:
            view, m = psi[: 1 << nd], nd
            on_field_part += width
        else:
            view, m = psi, n
        if pool is not None and top < m - kbits:
            size = 1 << (m - kbits)
            list(pool.map(lambda c: _apply_block(view[c * size:(c + 1) * size], m - kbits, *op), range(1 << kbits)))
        else:
            _apply_block(view, m, *op)
        if n > nd and top >= nd:
            hi_zero = not psi[1 << nd:].any()
        i += width
    if pool is not None:
        pool.shutdown()
    return dict(record=record, max_outcome_prob_minus_half=worst_prob, fused_patterns=fused,
                gates_run_on_field_part_only=on_field_part)


def selfcheck_simulator(text: str, n_data: int, seed: int = 3) -> float:
    """The same circuit and the same random state with and without the three devices of run_statevector.
    Returns the largest amplitude difference (the measurement records must be equal)."""
    nq, nc, gates = read_qasm(text)
    rng = np.random.default_rng(seed)
    psi0 = np.zeros(1 << nq, dtype=complex)
    psi0[: 1 << n_data] = rng.standard_normal(1 << n_data) + 1j * rng.standard_normal(1 << n_data)
    psi0 /= np.linalg.norm(psi0)
    a, b = psi0.copy(), psi0.copy()
    ra = run_statevector(gates, a, nq, np.random.default_rng(seed + 1))                  # plain: n_data = n
    rb = run_statevector(gates, b, nq, np.random.default_rng(seed + 1), n_data=n_data, threads=4, fuse=True)
    if ra["record"] != rb["record"]:
        return float("inf")
    return float(np.abs(a - b).max())


def _reference_pieces(lat: Lattice):
    """-tau x energy on all configurations (axis a holds site V - 1 - a) and the kinetic matrix of one site."""
    V, K = lat.V, lat.K
    e = np.zeros((K,) * V)
    for x in range(V):
        shape = [1] * V
        shape[V - 1 - x] = K
        e += lat.v_site.reshape(shape)
    for (x, y), mult in lat.links.items():
        sx, sy = [1] * V, [1] * V
        sx[V - 1 - x] = K
        sy[V - 1 - y] = K
        e += 0.5 * mult * (lat.phi.reshape(sx) - lat.phi.reshape(sy)) ** 2
    e *= -lat.tau
    return e, lat.kinetic()


def reference_trotter(psi: np.ndarray, lat: Lattice, n_steps: int, first_scale: float = 1.0) -> np.ndarray:
    """(K V)^(n-1) K V^first_scale on psi (index = sum_x j_x K^x), by the lattice energy and the kinetic matrix.
    first_scale = 1: n first-order steps. first_scale = 1/2: the product of the headline circuit."""
    V, K = lat.V, lat.K
    t = psi.reshape((K,) * V)                       # axis a holds site V - 1 - a
    e, uk = _reference_pieces(lat)
    ph = np.exp(1j * e)
    ph_first = ph if first_scale == 1.0 else np.exp(1j * first_scale * e)
    del e
    for step in range(n_steps):
        t = t * (ph if step else ph_first)
        for a in range(V):
            t = np.moveaxis(np.tensordot(uk, t, axes=(1, a)), 0, a)
    return np.ascontiguousarray(t).reshape(-1)


def reference_strang(psi: np.ndarray, lat: Lattice, n_steps: int) -> np.ndarray:
    """The second-order product (V^(1/2) K V^(1/2))^n on psi, every step with its two half layers."""
    V, K = lat.V, lat.K
    t = psi.reshape((K,) * V)
    e, uk = _reference_pieces(lat)
    half = np.exp(0.5j * e)
    del e
    for _ in range(n_steps):
        t = t * half
        for a in range(V):
            t = np.moveaxis(np.tensordot(uk, t, axes=(1, a)), 0, a)
        t = t * half
    return np.ascontiguousarray(t).reshape(-1)


def check_statevector(text: str, lat: Lattice, n_steps: int, seed: int, last_centering: bool = True,
                      threads: int = 1, fuse: bool = False, first_scale: float = 1.0) -> dict:
    nq, nc, gates = read_qasm(text)
    nd = lat.n_data
    if nq < nd:
        raise ValueError("fewer qubits than the field register")
    rng = np.random.default_rng(seed)
    psi0 = rng.standard_normal(1 << nd) + 1j * rng.standard_normal(1 << nd)
    psi0 /= np.linalg.norm(psi0)
    t0 = time.time()
    ref = reference_trotter(psi0.copy(), lat, n_steps, first_scale)
    if not last_centering:                           # the circuit stops before D^dag: it is D times the reference
        dd = np.ones(1)
        for x in range(lat.V):
            dd = np.kron(lat.centering(), dd)
        ref = ref * dd
    # field-basis probabilities of the two products the circuit is not built from
    p_strang = np.abs(reference_strang(psi0.copy(), lat, n_steps)) ** 2
    p_first = np.abs(reference_trotter(psi0.copy(), lat, n_steps)) ** 2
    psi = np.zeros(1 << nq, dtype=complex)
    psi[: 1 << nd] = psi0
    del psi0
    info = run_statevector(gates, psi, nq, np.random.default_rng(seed + 1000), n_data=nd, threads=threads, fuse=fuse)
    out = psi[: 1 << nd]
    leak = float(np.linalg.norm(psi[1 << nd:])) if nq > nd else 0.0
    ph = np.vdot(ref, out)
    err = float(np.abs(out * np.conj(ph / abs(ph)) - ref).max()) if abs(ph) > 1e-9 else float("inf")
    p = np.abs(out) ** 2
    return dict(dims=list(lat.dims), n_q=lat.n_q, steps=n_steps, qubits=nq, gates=len(gates), seed=seed,
                first_scale=first_scale, last_centering=bool(last_centering),
                measurements=len(info["record"]), ones_in_record=int(sum(info["record"])),
                qasm_sha256=hashlib.sha256(text.encode()).hexdigest(), max_error=err,
                largest_amplitude=float(np.abs(ref).max()), relative_error=err / float(np.abs(ref).max()),
                overlap_modulus=float(abs(ph)), norm_outside_ancilla_zero=leak,
                largest_probability=float(p_strang.max()),
                max_probability_error_vs_strang=float(np.abs(p - p_strang).max()),
                max_probability_difference_from_first_order=float(np.abs(p - p_first).max()),
                total_variation_from_strang=float(0.5 * np.abs(p - p_strang).sum()),
                total_variation_from_first_order=float(0.5 * np.abs(p - p_first).sum()),
                max_outcome_prob_minus_half=info["max_outcome_prob_minus_half"], threads=threads,
                fused_patterns=info["fused_patterns"],
                gates_run_on_field_part_only=info["gates_run_on_field_part_only"],
                seconds=round(time.time() - t0, 1))


# ======================================================================================================
# 5. Physics of the reference
# ======================================================================================================

def oscillator_check(lat: Lattice) -> dict:
    """Pi^2/2 + w^2 x^2/2 on the field grid against w (n + 1/2), with w the frequency of the site width,
    w = 1 / (2 sigma_phi^2). A wrong dpi or a wrong Fourier convention would miss by order one."""
    w = 1.0 / (2.0 * lat.sigma_phi ** 2)
    x = lat.dphi * (np.arange(lat.K) - lat.c)
    hmat = 0.5 * lat.pi_squared() + np.diag(0.5 * w * w * x * x)
    ev = np.linalg.eigvalsh(hmat)
    exact = w * (np.arange(lat.K) + 0.5)
    comm = 0.0
    if lat.K >= 8:                                   # <0| i [Pi^2, x^2] ... use the virial form: <Pi^2> = w^2 <x^2>
        e0, v0 = np.linalg.eigh(hmat)
        g = v0[:, 0]
        comm = float(g @ lat.pi_squared() @ g / (w * w * (g * x * x) @ g) - 1.0)
    return dict(omega=w, sigma_phi_over_dphi=lat.sigma_phi / lat.dphi, lowest_levels=[float(e) for e in ev[:4]],
                exact_levels=[float(e) for e in exact[:4]],
                relative_error_of_first_gap=float((ev[1] - ev[0]) / w - 1.0),
                relative_error_of_ground_energy=float(ev[0] / (0.5 * w) - 1.0),
                virial_ratio_minus_one=comm)


def trotter_error_small(n_q: int = 4, n_steps: int = 20, sub: int = 64, dims=(2, 2)) -> dict:
    """Information only, on a toy lattice. n_steps steps of the benchmark's step length (tau = dt / a = 0.2) on
    a small periodic lattice, against the same evolution by second-order steps `sub` times shorter. Three
    products at the benchmark's step: first order (K V)^n, the Strang product (V^(1/2) K V^(1/2))^n, and the
    product of the headline circuit (K V)^(n-1) K V^(1/2). The last differs from the Strang product by one
    diagonal layer, so its state is a different state and its field-basis probabilities are the same. Initial
    state: at every site a Gaussian at the false vacuum with the free-field width of that lattice. On 2x2 each
    pair of sites is joined twice (coordination 4)."""
    lat = Lattice(tuple(dims), n_q)
    V, K = lat.V, lat.K
    cfg = np.stack(np.meshgrid(*[np.arange(K)] * V, indexing="ij"), -1).reshape(-1, V)     # cfg[:, a] = site a
    e = lat.energy(cfg).reshape((K,) * V)
    del cfg
    g = np.exp(-lat.phi ** 2 / (4 * lat.sigma_phi ** 2))
    g /= np.linalg.norm(g)
    psi0 = g
    for _ in range(V - 1):
        psi0 = np.multiply.outer(psi0, g)
    psi0 = psi0.astype(complex)

    def kin(t, u):
        for a in range(V):
            t = np.moveaxis(np.tensordot(u, t, axes=(1, a)), 0, a)
        return t

    def first_order(t, tau, n):
        ph, u = np.exp(-1j * tau * e), lat.kinetic(tau)
        for _ in range(n):
            t = kin(t * ph, u)
        return t

    def strang(t, tau, n):
        ph, u = np.exp(-0.5j * tau * e), lat.kinetic(tau)
        for _ in range(n):
            t = kin(t * ph, u) * ph
        return t

    def headline(t, tau, n):
        """(K V)^(n-1) K V^(1/2) from the start of the shot."""
        t = kin(t * np.exp(-0.5j * tau * e), lat.kinetic(tau))
        return first_order(t, tau, n - 1)

    half = n_steps // 2
    exact_h = strang(psi0, lat.tau / sub, half * sub)
    exact = strang(exact_h, lat.tau / sub, (n_steps - half) * sub)
    exact2 = strang(psi0, lat.tau / (2 * sub), n_steps * 2 * sub)
    first_h = first_order(psi0, lat.tau, half)
    first = first_order(first_h, lat.tau, n_steps - half)
    second_h = strang(psi0, lat.tau, half)
    second = strang(second_h, lat.tau, n_steps - half)
    head_h = headline(psi0, lat.tau, half)
    head = first_order(head_h, lat.tau, n_steps - half)      # the early-time circuit is a prefix of the late one
    barrier = lat.scale * _study().stationary(lat.alpha)[0]
    below = (lat.phi < barrier)
    w = below.astype(float)
    proj = w
    for _ in range(V - 1):
        proj = np.multiply.outer(proj, w)

    def p_fv(t):
        return float((np.abs(t) ** 2 * proj).sum())

    def tv(t, u):
        return float(0.5 * np.abs(np.abs(t) ** 2 - np.abs(u) ** 2).sum())

    def log_ratio(th, tf):
        return math.log(p_fv(th) / p_fv(tf))

    exact_ratio = log_ratio(exact_h, exact)
    return dict(lattice="x".join(str(d) for d in lat.dims) + " periodic, a toy size", sites=V, n_phi=K,
                steps=n_steps, tau=lat.tau, omega_max_dt=lat.omega_max * lat.tau, substeps_of_the_reference=sub,
                reference_self_infidelity=float(1 - abs(np.vdot(exact, exact2)) ** 2),
                infidelity_first_order=float(1 - abs(np.vdot(exact, first)) ** 2),
                infidelity_second_order_same_step=float(1 - abs(np.vdot(exact, second)) ** 2),
                field_distribution_total_variation_from_exact=dict(
                    first_order=tv(first, exact), second_order=tv(second, exact), headline_circuit_form=tv(head, exact)),
                headline_form_minus_second_order_max_probability=float(
                    np.abs(np.abs(head) ** 2 - np.abs(second) ** 2).max()),
                p_all_sites_below_barrier=dict(initial=p_fv(psi0), exact=p_fv(exact), first_order=p_fv(first),
                                               second_order=p_fv(second), headline_circuit_form=p_fv(head)),
                p_all_sites_below_barrier_at_half_time=dict(exact=p_fv(exact_h), first_order=p_fv(first_h),
                                                            second_order=p_fv(second_h),
                                                            headline_circuit_form=p_fv(head_h)),
                log_ratio_half_time_to_full_time=dict(exact=exact_ratio, first_order=log_ratio(first_h, first),
                                                      second_order=log_ratio(second_h, second),
                                                      headline_circuit_form=log_ratio(head_h, head)),
                log_ratio_relative_error=dict(first_order=log_ratio(first_h, first) / exact_ratio - 1.0,
                                              second_order=log_ratio(second_h, second) / exact_ratio - 1.0,
                                              headline_circuit_form=log_ratio(head_h, head) / exact_ratio - 1.0),
                note="A toy lattice, not the benchmark. The projector (every site below the barrier top) and the "
                     "Gaussian product state are choices of this check. The chapter's ramp and false-vacuum "
                     "projector are not built. The numbers size the Trotter error of the step, they are not the "
                     "benchmark observable. headline_circuit_form is the reference product (K V)^(n-1) K V^(1/2), "
                     "not a run of the circuit.",
                initial_norm_on_grid=float(np.vdot(psi0, psi0).real))


# ======================================================================================================
# 6. Driver
# ======================================================================================================

STATEVECTOR_NOTE = (
    "Complete circuits of reduced lattices, written by the generator in a scratch directory (file name: "
    "dims, qubits per site, steps, workspace qubits, cphase, product, boundary) and run by --statevector on a "
    "random state of the field register. max_error is the largest amplitude difference after one global "
    "phase, against (K V)^(n-1) K V^first_scale of the reference. max_probability_error_vs_strang compares "
    "the field-basis probabilities with the Strang product. Runs up to 24 qubits on a laptop. The runs of 25 "
    "to 28 qubits on a 32-core workstation, one process each. The circuits have the hashes recorded in "
    "statevector_checks.json. Records without first_scale are first-order circuits from the review.")

HEADLINE_SELFTEST_FILES = ("bubble_6x6_nphi16_step.qasm", "family_8x8_nphi4_step.qasm", "family_8x8_nphi8_step.qasm")
ASSEMBLY_VARIANT = {"headline": "{mode}_second_order_readout_dropped", "exact": "{mode}_exact",
                    "explicit": "{mode}_explicit"}      # name under full_circuits -> variant of counts.json


def variant_key(mode: str, product: str, boundary: str) -> str:
    """Name of a variant in counts.json. The first-order circuits keep the names they had before 2026-12-19."""
    return f"{mode}_{boundary}" if product == "first_order" else f"{mode}_{product}_{boundary}"

INSTANCES = {     # from the chapter model: V, N_phi, steps. Checked against the model in model_values().
    "bubble_6x6_nphi16": dict(dims=(6, 6), n_q=4, steps=20, row=r"scalar bubble $6^2$"),
    "family_8x8_nphi4": dict(dims=(8, 8), n_q=2, steps=12, row="superseded_family_8x8_nphi4"),   # record since 2026-12-19
    "family_8x8_nphi16": dict(dims=(8, 8), n_q=4, steps=12, row=r"family $8^2$, $N_\phi{=}16$"),
    "family_8x8_nphi8": dict(dims=(8, 8), n_q=3, steps=12, row=r"family $8^2$, $N_\phi{=}8$"),
}


def model_values() -> dict:
    if REPO not in sys.path:
        sys.path.insert(0, REPO)
    from estimates import ch08_baryogenesis as M
    a = M.Assumptions()
    r = M.model(a, "2028")
    it = r.intermediates
    rows = {label: (lq, t) for label, lq, t, _ in M.INSTANCE_ROWS(a, "2028", r)}
    rows["superseded_family_8x8_nphi4"] = ((it["superseded_family_8x8_nphi4_lq"],) * 2,
                                           (it["superseded_family_8x8_nphi4_t_raw"],) * 2)
    spec = {"bubble_6x6_nphi16": (int(a.v_2028.lo), int(a.n_phi.lo), int(a.n_trot_2028.lo)),
            "family_8x8_nphi4": (int(a.v_family.lo), int(a.n_phi_small.lo), int(a.n_trot_family.lo)),
            "family_8x8_nphi16": (int(a.v_family.lo), int(a.n_phi.lo), int(a.n_trot_family.lo)),
            "family_8x8_nphi8": (int(a.v_family.lo), int(a.n_phi_family.lo), int(a.n_trot_family.lo))}
    out = dict(n_anc=int(a.n_anc_2028.lo), dt_mphi=float(a.dt.lo),
               a_mphi=float(a.a_mphi.lo), t_depth_scaled=list(it["t_depth_scaled"]),
               slope_t_early=it["slope_t_early"], slope_early_steps=int(it["slope_early_steps"]),
               shots_per_time=it["slope_shots_per_time"], t_gate_s=float(a.t_gate_s.lo),
               shot_overhead_s=float(a.shot_overhead_s.lo),
               bounce_action_implied_2028=it["bounce_action_implied_2028"], instances={})
    for name, (v, n_phi, steps) in spec.items():
        me = INSTANCES[name]
        assert (v, n_phi, steps) == (int(np.prod(me["dims"])), 1 << me["n_q"], me["steps"])
        p = M.price_instance(a, v, steps, n_phi, 0, 2)
        lq, t = rows[me["row"]]
        ss = v * steps
        out["instances"][name] = dict(
            lq=int(lq[0]), t_row=float(t[0]), t_total=p["t_raw"], n_rot=p["n_rot_shot"], c_rot=p["t_rot"],
            c_t_site_step=p["c_t"], eps_rot=p["eps_rot"],
            onsite_rot=p["rot_by_term"]["scalar_onsite_polynomial"] * ss,
            link_rot=p["rot_by_term"]["scalar_gradient_links"] * ss,
            pi2_rot=p["rot_by_term"]["scalar_kinetic_pi2_zz"] * ss,
            qft_rot=p["rot_by_term"]["scalar_qft_controlled_phase"] * ss,
            qft_exact_t=p["t_exact_scalar"] * ss)
    return out


def _lattice_of(par: dict) -> Lattice:
    return Lattice(par["dims"], par["n_q"], par["a_mphi"], par["dt_mphi"], par["alpha"], par["lam_over_mphi"])


def _full_record(nq, nc, gates, with_depth=True) -> dict:
    t = tally(nq, gates)
    r = report_t(t["ccx"], t["rz"], t["t_gates"])
    rec = dict(tally=t, **r)
    if with_depth:
        rec["t_depth"] = asap_depth(nq, nc, gates, r["c_rot"])
        rec["rotation_layers"] = rotation_layers(nq, nc, gates)
        rec["rotation_layers_capped"] = {str(k): rotation_layers(nq, nc, gates, k) for k in (10, 29, 30)}
    return rec


def _compare(label: str, mine, theirs, mism: list, rel: float = 0.0) -> None:
    ok = (mine == theirs) if rel == 0.0 else (abs(mine - theirs) <= rel * max(abs(theirs), 1e-300))
    if not ok:
        mism.append(f"{label}: recount {mine} vs counts.json {theirs}")


def selftest(text: str, lat: Lattice, n_steps: int = 1) -> dict:
    """Single faults written into a parsed step file. Each must raise or exceed the tolerance."""
    nq, nc, gates = read_qasm(text)
    layers, tail = cut(gates, lat)
    n_diag = len(layers[0][0])
    rz_diag = [i for i in range(n_diag) if gates[i][0] == "rz"]
    rz_kin = [i for i in range(n_diag, len(gates)) if gates[i][0] == "rz"]
    cz = [i for i, g in enumerate(gates) if g[0] == "cz" and g[3] is not None]
    xr = [i for i, g in enumerate(gates) if g[0] == "x" and g[3] is not None]
    tg = [i for i in range(n_diag, len(gates)) if gates[i][0] in ("t", "tdg")]
    cxk = [i for i in range(n_diag, len(gates)) if gates[i][0] == "cx"]

    def bump(i, d):
        g = list(gates)
        g[i] = (g[i][0], g[i][1], g[i][2] + d, g[i][3])
        return g

    def drop(i):
        return gates[:i] + gates[i + 1:]

    def swap_name(i, new):
        g = list(gates)
        g[i] = (new, g[i][1], g[i][2], g[i][3])
        return g

    faults = {
        "on-site or link angle + 1e-6 (first rz of the layer)": bump(rz_diag[0], 1e-6),
        "a link angle + 1e-6 (last rz of the layer)": bump(rz_diag[-1], 1e-6),
        "a diagonal angle with the opposite sign": bump(rz_diag[len(rz_diag) // 2], -2 * gates[rz_diag[len(rz_diag) // 2]][2]),
        "a kinetic angle + 1e-6": bump(rz_kin[len(rz_kin) // 2], 1e-6),
        "one CX of a kinetic block dropped": drop(cxk[len(cxk) // 3]),
        "one CX of the diagonal layer dropped": drop(next(i for i in range(n_diag) if gates[i][0] == "cx")),
        "t in place of tdg (or the reverse) in a kinetic block":
            swap_name(tg[len(tg) // 2], "tdg" if gates[tg[len(tg) // 2]][0] == "t" else "t"),
    }
    if cz:
        faults["one conditioned CZ dropped"] = drop(cz[len(cz) // 2])
        faults["one conditioned X dropped"] = drop(xr[len(xr) // 2])
        i = cz[len(cz) // 2]
        g = list(gates)
        g[i] = (g[i][0], g[i][1], g[i][2], (g[i][3] + 1) % nc)
        faults["one conditioned CZ reads another bit"] = g
    # a link moved to a site that is not a neighbour: relabel one two-site string
    out = {}
    for label, g in faults.items():
        try:
            r = check_blocks(g, lat, n_steps, last_centering=False, first_centering=False, sample=256)
            out[label] = dict(found=bool(r["max_error"] > TOL), max_error=r["max_error"])
        except ValueError as exc:
            out[label] = dict(found=True, raised=str(exc)[:80])
    return out


def selftest_headline(text: str, lat: Lattice, n_steps: int) -> dict:
    """Single faults of the headline form written into the assembled headline circuit. Each must raise or exceed
    the tolerance when the circuit is checked as (K V)^(n-1) K V^(1/2) without a last centering layer."""
    nq, nc, gates = read_qasm(text)
    layers, tail = cut(gates, lat)
    if tail:
        raise ValueError("the headline circuit has gates after the last kinetic layer")
    n_diag = len(layers[0][0])
    per_step = n_diag + sum(len(b[2]) for b in layers[0][1])
    if len(gates) != n_steps * per_step:
        raise ValueError("the headline circuit is not whole steps")
    rz1 = [i for i in range(n_diag) if gates[i][0] == "rz"]
    site0 = [i for i in rz1 if all(q < lat.n_q for q in _support(gates, i, n_diag))]
    rz2 = [per_step + i for i in rz1]
    kin1 = [i for i in range(n_diag, per_step) if gates[i][0] == "rz" and gates[i][1][0] < lat.n_data]

    def scaled(idx, f):
        g = list(gates)
        for i in idx:
            g[i] = (g[i][0], g[i][1], g[i][2] * f, g[i][3])
        return g

    # weight-1 on-site angles of step 1 carry the centering phase: lam is known to the reference
    def recentered(sign_only: bool):
        """Step 1 without the first centering layer, and the last centering layer appended: the layer dropped at
        the wrong end."""
        g = list(gates)
        for i in rz1:
            sup = _support(gates, i, n_diag)
            if len(sup) == 1:
                q = next(iter(sup))
                g[i] = (g[i][0], g[i][1], g[i][2] - lat.center_angle[q % lat.n_q], g[i][3])
        extra = [("rz", (x * lat.n_q + q,), -lat.center_angle[q], None) for x in range(lat.V) for q in range(lat.n_q)]
        return g + ([] if sign_only else extra)

    faults = {
        "the angles of site 0 in step 1 not halved (twice the half angle on its strings without centering)":
            scaled([i for i in site0 if len(_support(gates, i, n_diag)) > 1], 2.0),
        "one link angle of step 1 not halved": scaled([rz1[-1]], 2.0),
        "the diagonal layer of step 2 halved as well": scaled(rz2, 0.5),
        "the kinetic angles of step 1 halved": scaled(kin1, 0.5),
        "first centering layer left out": recentered(True),
    }
    out = {}
    for label, g in faults.items():
        try:
            r = check_blocks(g, lat, n_steps, last_centering=False, first_scale=0.5, sample=256)
            out[label] = dict(found=bool(r["max_error"] > TOL), max_error=r["max_error"])
        except ValueError as exc:
            out[label] = dict(found=True, raised=str(exc)[:80])
    try:
        check_blocks(recentered(False), lat, n_steps, last_centering=False, first_scale=0.5, sample=256)
        out["centering dropped at the wrong end (first left out, last kept)"] = dict(found=False)
    except ValueError as exc:
        out["centering dropped at the wrong end (first left out, last kept)"] = dict(found=True, raised=str(exc)[:80])
    # the correct circuit read with the wrong expectation
    for label, kw in (("the headline read as a first-order circuit", dict(last_centering=False, first_scale=1.0)),
                      ("the headline read as a circuit with a last centering layer",
                       dict(last_centering=True, first_scale=0.5))):
        try:
            r = check_blocks(gates, lat, n_steps, sample=256, **kw)
            out[label] = dict(found=bool(r["max_error"] > TOL), max_error=r["max_error"])
        except ValueError as exc:
            out[label] = dict(found=True, raised=str(exc)[:80])
    return out


def _support(gates, i: int, n_diag: int) -> set:
    """Qubits of the Z-string whose phase gate is gate i of a diagonal layer that starts at gate 0."""
    mask = {}
    for name, qs, par, cond in gates[:i]:
        if name == "cx":
            mask[qs[1]] = mask.get(qs[1], {qs[1]}) ^ mask.get(qs[0], {qs[0]})
    q = gates[i][1][0]
    return set(mask.get(q, {q}))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--variants", help="directory with full circuits <instance>__<cphase>__<boundary>.qasm")
    ap.add_argument("--statevector", help="a QASM file of a reduced lattice")
    ap.add_argument("--dims")
    ap.add_argument("--nq", type=int)
    ap.add_argument("--steps", type=int, default=2)
    ap.add_argument("--seed", type=int, default=5)
    ap.add_argument("--no-last-centering", action="store_true")
    ap.add_argument("--product", default="first_order", choices=sorted(FIRST_SCALE),
                    help="product form of the circuit given to --statevector")
    ap.add_argument("--trotter", help="dims of a toy lattice: the Trotter comparison of trotter_error_small")
    ap.add_argument("--sub", type=int, default=64, help="substeps of the reference of --trotter")
    ap.add_argument("--trotter-records", nargs="*", default=[], help="JSON records of --trotter runs to store")
    ap.add_argument("--threads", type=int, default=1)
    ap.add_argument("--fuse", action="store_true", help="apply cx, phase, cx as one parity phase")
    ap.add_argument("--json", help="write the result of --statevector here")
    ap.add_argument("--no-write", action="store_true", help="do not rewrite independent_check.json")
    ap.add_argument("--attach", nargs="*", default=[], help="JSON records of --statevector runs to store")
    ap.add_argument("--mutations", help="JSON summary of the mutation runs to store")
    ap.add_argument("--reduced", help="directory of reduced circuits with index.json: the statevector runner with "
                                      "and without its time-saving devices, on every circuit of 20 qubits or fewer")
    args = ap.parse_args(argv)

    if args.trotter:
        t0 = time.time()
        r = trotter_error_small(args.nq, args.steps, args.sub, tuple(int(x) for x in args.trotter.split(",")))
        r["seconds"] = round(time.time() - t0, 1)
        print(json.dumps(r, indent=1))
        if args.json:
            with open(args.json, "w") as fh:
                json.dump(r, fh, indent=1)
                fh.write("\n")
        return 0

    if args.statevector:
        lat = Lattice([int(x) for x in args.dims.split(",")], args.nq)
        with open(args.statevector) as fh:
            r = check_statevector(fh.read(), lat, args.steps, args.seed, not args.no_last_centering,
                                  threads=args.threads, fuse=args.fuse, first_scale=FIRST_SCALE[args.product])
        r["file"] = os.path.basename(args.statevector)
        r["product"] = args.product
        print(json.dumps(r, indent=1))
        if args.json:
            with open(args.json, "w") as fh:
                json.dump(r, fh, indent=1)
        return 0 if (r["max_error"] < TOL and r["norm_outside_ancilla_zero"] < TOL) else 1

    t_start = time.time()
    with open(os.path.join(HERE, "counts.json")) as fh:
        counts = json.load(fh)
    with open(os.path.join(HERE, "manifest.json")) as fh:
        manifest = json.load(fh)
    model = model_values()
    out = dict(what="Check of circuits/ch08_scalar_bubble by independent_check.py, the checker of the review, "
                    "extended and run again after the ruling of 2026-12-19 on the headline circuit. Tolerance 1e-9.",
               model=model, files={}, variants={}, mismatches_with_counts_json=[], physics={}, selftest={})
    mism = out["mismatches_with_counts_json"]
    ok = True

    # ---- exported step files and the assemblies of manifest.json ----
    for e in manifest["files"]:
        name, mode = e["instance"], e["cphase"]
        inst = INSTANCES[name]
        with open(os.path.join(HERE, e["unit_file"])) as fh:
            text = fh.read()
        lat = _lattice_of(e["parameters"])
        assert tuple(e["parameters"]["dims"]) == inst["dims"] and e["parameters"]["n_q"] == inst["n_q"]
        assert (e["parameters"]["a_mphi"], e["parameters"]["dt_mphi"]) == (model["a_mphi"], model["dt_mphi"])
        nq, nc, gates = read_qasm(text)
        t = tally(nq, gates)
        crude = crude_count(text)
        assert all(crude[k] == t[k] for k in crude), "parser and prefix count disagree"
        rec = dict(instance=name, cphase=mode, sha256=hashlib.sha256(text.encode()).hexdigest(),
                   sha256_equals_manifest=hashlib.sha256(text.encode()).hexdigest() == e["unit_sha256"],
                   bytes=len(text.encode()), tally=t, reference=lat.summary())
        d = e["derived"]
        rec["reference_minus_manifest_derived"] = {
            k: float(getattr(lat, a) - d[k]) for k, a in (("dphi", "dphi"), ("dpi", "dpi"), ("n_sigma", "n_sigma"),
                                                          ("phi_true", "phi_true"), ("sigma_phi", "sigma_phi"),
                                                          ("sigma_pi", "sigma_pi"), ("field_scale", "scale"),
                                                          ("tau", "tau"))}
        cj = counts["instances"][name]["one_step_unit"][mode]
        for k_mine, k_theirs in (("gates", "n_gates"), ("ccx", "n_toffoli"), ("rz", "n_rot"), ("t_gates", "n_t_fixed"),
                                 ("measure", "n_measure"), ("qubits_declared", "qubits")):
            _compare(f"{e['unit_file']} {k_theirs}", t[k_mine], cj[k_theirs], mism)
        _compare(f"{e['unit_file']} manifest unit_gates", t["gates"], e["unit_gates"], mism)
        _compare(f"{e['unit_file']} manifest qubits", nq, e["qubits"], mism)
        rec["line_items_per_site"] = {k: v / lat.V for k, v in line_items(gates, lat).items()}
        rec["blocks_one_step"] = check_blocks(gates, lat, 1, last_centering=False, first_centering=False)
        # assemblies of the manifest: declarations, prologue, step 1 = the step with the listed lines exchanged,
        # repetitions - 1 further copies of the step, epilogue
        body = [l for l in text.split("\n")[2:] if l.strip() and not _QDECL.match(l.strip()) and not _CDECL.match(l.strip())]
        head = text.split("\n")[: len(text.split("\n")) - len(body) - 1]
        assert e["repetitions"] == inst["steps"]
        ok &= rec["blocks_one_step"]["max_error"] < TOL and rec["blocks_one_step"]["sites_per_layer_ok"]
        print(f"{e['unit_file']}: {nq} qubits, {t['gates']} gates, ccx {t['ccx']}, rz {t['rz']}, t+tdg {t['t_gates']}, "
              f"cx {t['cx']}; one step max error {rec['blocks_one_step']['max_error']:.2e}")
        rec["assembled"] = {}
        for which, asm in e["full_circuits"].items():
            first = list(body)
            changed_kinds = set()
            for index, old, new in asm["first_step_replace"]:
                assert first[index] == old, "a line the manifest replaces is not in the step file"
                changed_kinds.add((old.split("(")[0], new.split("(")[0], old.split(")")[1] == new.split(")")[1]))
                first[index] = new
            assert changed_kinds <= {("rz", "rz", True)}, "step 1 differs from the step in more than rz angles"

            def assembled(reps):
                return "\n".join(head + asm["prologue"] + first + body * (reps - 1) + asm["epilogue"]) + "\n"

            full_text = assembled(e["repetitions"])
            fq, fc, fg = read_qasm(full_text)
            frec = _full_record(fq, fc, fg)
            frec["sha256"] = hashlib.sha256(full_text.encode()).hexdigest()
            frec["sha256_equals_manifest"] = frec["sha256"] == asm["sha256"]
            frec["product"], frec["boundary"] = asm["product"], asm["boundary"]
            frec["first_step_lines_replaced"] = len(asm["first_step_replace"])
            frec["prologue_lines"], frec["epilogue_lines"] = len(asm["prologue"]), len(asm["epilogue"])
            frec["blocks"] = check_blocks(fg, lat, e["repetitions"], last_centering=(asm["boundary"] != "readout_dropped"),
                                          first_scale=FIRST_SCALE[asm["product"]])
            frec["line_items"] = line_items(fg, lat)
            ok &= frec["blocks"]["max_error"] < TOL and frec["blocks"]["sites_per_layer_ok"] and frec["sha256_equals_manifest"]
            for k_mine, k_theirs in (("gates", "gates"), ("ccx", "n_toffoli"), ("rz", "n_rot"), ("t_gates", "n_t_fixed")):
                _compare(f"{e['unit_file']} manifest {which} {k_theirs}", frec["tally"][k_mine], asm[k_theirs], mism)
            vkey = ASSEMBLY_VARIANT[which].format(mode=mode)
            if vkey in counts["instances"][name]["variants"]:
                _compare_variant(f"{name} {vkey} (assembled {which})", frec, counts["instances"][name]["variants"][vkey], mism)
            elif which != "explicit":
                mism.append(f"{name}: counts.json has no variant {vkey}")
            if "early_time" in asm:
                et = asm["early_time"]
                etext = assembled(et["repetitions"])
                eq, ec, eg = read_qasm(etext)
                erec = _full_record(eq, ec, eg, with_depth=False)
                erec["sha256"] = hashlib.sha256(etext.encode()).hexdigest()
                erec["sha256_equals_manifest"] = erec["sha256"] == et["sha256"]
                erec["blocks"] = check_blocks(eg, lat, et["repetitions"], last_centering=(asm["boundary"] != "readout_dropped"),
                                              first_scale=FIRST_SCALE[asm["product"]])
                ok &= erec["blocks"]["max_error"] < TOL and erec["blocks"]["sites_per_layer_ok"] and erec["sha256_equals_manifest"]
                for k_mine, k_theirs in (("gates", "gates"), ("ccx", "n_toffoli"), ("rz", "n_rot"), ("t_gates", "n_t_fixed")):
                    _compare(f"{e['unit_file']} manifest {which} early_time {k_theirs}", erec["tally"][k_mine], et[k_theirs], mism)
                cj_early = counts["instances"][name].get("early_time_circuit", {}).get(vkey)
                if cj_early:
                    _compare(f"{name} early-time {vkey} t_total", erec["t_total"], cj_early["t_total"], mism, 1e-12)
                frec["early_time"] = erec
            rec["assembled"][which] = frec
            print(f"   {which} x{e['repetitions']}: {frec['tally']['gates']} gates, {frec['blocks']['pieces']} pieces, "
                  f"max error {frec['blocks']['max_error']:.2e}, T {frec['t_total']:.0f}, T-depth {frec['t_depth']:.0f}, "
                  f"{frec['first_step_lines_replaced']} lines of step 1 replaced, hash as in the manifest: "
                  f"{frec['sha256_equals_manifest']}")
            if which == "headline" and e["unit_file"] in HEADLINE_SELFTEST_FILES:
                st = selftest_headline(full_text, lat, e["repetitions"])
                out["selftest"][f"{e['unit_file']} headline assembly"] = st
                ok &= all(v["found"] for v in st.values())
                print(f"   selftest of the headline assembly: {sum(v['found'] for v in st.values())} of {len(st)} faults found")
        out["files"][e["unit_file"]] = rec

    # ---- full circuits written by the generator (not in the repository) ----
    if args.variants:
        for fn in sorted(os.listdir(args.variants)):
            if not fn.endswith(".qasm") or "__" not in fn:
                continue
            parts = fn[:-5].split("__")
            ws = None
            if parts[-1].startswith("ws"):                         # workspace sweep: ...__ws10.qasm
                ws, parts = parts[-1][2:], parts[:-1]
            if len(parts) == 3:                                    # a name from before 2026-12-19: first order
                parts = parts[:2] + ["first_order"] + parts[2:]
            name, mode, product, boundary = parts
            steps = INSTANCES[name]["steps"]
            with open(os.path.join(args.variants, fn)) as fh:
                text = fh.read()
            fq, fc, fg = read_qasm(text)
            par = [e for e in manifest["files"] if e["instance"] == name][0]["parameters"]
            lat = _lattice_of(par)
            frec = _full_record(fq, fc, fg)
            frec["sha256"] = hashlib.sha256(text.encode()).hexdigest()
            frec["line_items"] = line_items(fg, lat) if mode != "no_ancilla" else None
            frec["product"], frec["boundary"] = product, boundary
            frec["blocks"] = check_blocks(fg, lat, steps, last_centering=(boundary != "readout_dropped"),
                                          first_scale=FIRST_SCALE[product])
            ok &= frec["blocks"]["max_error"] < TOL and frec["blocks"]["sites_per_layer_ok"]
            vkey = variant_key(mode, product, boundary)
            m = model["instances"][name]
            frec["t_total_over_model"] = frec["t_total"] / m["t_total"]
            if ws is not None:
                cw = counts["instances"][name]["workspace_sweep"][ws]
                _compare(f"{fn} logical_qubits", frec["tally"]["qubits_touched"], cw["logical_qubits"], mism)
                _compare(f"{fn} t_total", frec["t_total"], cw["t_total"], mism, 1e-12)
                _compare(f"{fn} t_depth", frec["t_depth"], cw["t_depth"], mism, 1e-9)
                _compare(f"{fn} rotation_layers", frec["rotation_layers"], cw["rotation_layers"], mism)
                for k, v in frec["rotation_layers_capped"].items():
                    _compare(f"{fn} rotation_layers cap {k}", v, cw["rotation_layers_width_capped"][k], mism)
                frec["in_counts_json"] = True
            elif vkey in counts["instances"][name]["variants"]:
                _compare_variant(f"{name} {vkey}", frec, counts["instances"][name]["variants"][vkey], mism)
                frec["in_counts_json"] = True
            else:
                frec["in_counts_json"] = False
            if frec["line_items"] is not None:
                frec["line_items_over_model"] = {k: (frec["line_items"][k] / m[k] if m[k] else None) for k in
                                                 ("onsite_rot", "link_rot", "pi2_rot", "qft_rot", "qft_exact_t")}
            out["variants"][fn[:-5]] = frec
            print(f"{fn}: {fq} qubits ({frec['tally']['qubits_touched']} touched), ccx {frec['tally']['ccx']}, rz "
                  f"{frec['tally']['rz']}, t+tdg {frec['tally']['t_gates']}, T {frec['t_total']:.0f} "
                  f"({frec['t_total_over_model']:.4f} of the model), T-depth {frec['t_depth']:.0f}, "
                  f"{frec['blocks']['pieces']} pieces, max error {frec['blocks']['max_error']:.2e}")

    if not out["variants"]:                      # no --variants: keep the records of the last run that had them
        path = os.path.join(HERE, "independent_check.json")
        if os.path.exists(path):
            with open(path) as fh:
                out["variants"] = json.load(fh).get("variants", {})

    # ---- the early-time circuit of the slope measurement ----
    # The headline has no gates outside its steps, so its early-time circuit has n_early times the counts of the
    # step file. The assembled early-time circuit of the manifest was recounted and checked above.
    u = out["files"]["bubble_6x6_nphi16_step.qasm"]["tally"]
    head_rec = out["files"]["bubble_6x6_nphi16_step.qasm"]["assembled"]["headline"]
    old_rec = out["files"]["bubble_6x6_nphi16_step.qasm"]["assembled"]["exact"]
    n_early = model["slope_early_steps"]
    early = {}
    lc = old_rec["line_items"]
    for label, extra_rot, extra_t in (("headline", 0, 0),
                                      ("first_order_exact", lc["last_centering_rot"], lc["last_centering_t"])):
        r = report_t(u["ccx"] * n_early, u["rz"] * n_early + extra_rot, u["t_gates"] * n_early + extra_t)
        early[label] = dict(t_total=r["t_total"], over_model=r["t_total"] / model["slope_t_early"])
    out["early_time_circuit"] = dict(steps=n_early, model_t=model["slope_t_early"], **early)
    if "early_time" in head_rec:
        _compare("early-time headline: step counts against the assembled circuit", early["headline"]["t_total"],
                 head_rec["early_time"]["t_total"], mism, 1e-12)
    f = lambda t_late, t_early: model["shots_per_time"] * ((t_late + t_early) * model["t_gate_s"]
                                                           + 2 * model["shot_overhead_s"])
    out["early_time_circuit"]["campaign_seconds"] = dict(
        circuit=f(head_rec["t_total"], early["headline"]["t_total"]),
        first_order_exact_circuit=f(old_rec["t_total"], early["first_order_exact"]["t_total"]),
        model=f(model["instances"]["bubble_6x6_nphi16"]["t_total"], model["slope_t_early"]))
    print("early-time circuit:", out["early_time_circuit"])

    # ---- the headline against the model, line item by line item ----
    out["headline_against_model"] = {}
    for e in manifest["files"]:
        if e["cphase"] != "measure":
            continue
        name = e["instance"]
        frec, m = out["files"][e["unit_file"]]["assembled"]["headline"], model["instances"][name]
        li = frec["line_items"]
        rows = {k: dict(circuit=li[k], model=m[k]) for k in ("onsite_rot", "link_rot", "pi2_rot", "qft_rot", "qft_exact_t")}
        rows["n_rot"] = dict(circuit=frec["tally"]["rz"], model=m["n_rot"])
        rows["last_centering_rot"] = dict(circuit=li["last_centering_rot"], model=0)
        rows["last_centering_t"] = dict(circuit=li["last_centering_t"], model=0)
        rows["t_total"] = dict(circuit=frec["t_total"], model=m["t_total"])
        rows["logical_qubits"] = dict(circuit=frec["tally"]["qubits_touched"], model=m["lq"])
        differ = [k for k, v in rows.items() if abs(v["circuit"] - v["model"]) > 1e-9 * max(1.0, abs(v["model"]))]
        out["headline_against_model"][name] = dict(rows=rows, differing=differ)
        print(f"headline against the model, {name}: differing line items {differ if differ else 'none'}")

    # ---- physics of the reference ----
    for name, inst in INSTANCES.items():
        out["physics"][f"oscillator_{name}"] = oscillator_check(Lattice(inst["dims"], inst["n_q"]))
    out["physics"]["trotter_error_2x2_nphi16"] = trotter_error_small()
    for fn in args.trotter_records:
        with open(fn) as fh:
            r = json.load(fh)
        out["physics"]["trotter_error_" + r["lattice"].split(" ")[0] + f"_nphi{r['n_phi']}"] = r
    print("oscillator first gap, relative error:",
          {k: f"{v['relative_error_of_first_gap']:.2e}" for k, v in out["physics"].items() if k.startswith("osc")})
    for key, te in out["physics"].items():
        if key.startswith("trotter_error_"):
            print(f"{te['lattice']}, N_phi = {te['n_phi']}, {te['steps']} steps: infidelity first order "
                  f"{te['infidelity_first_order']:.3e}, second order {te['infidelity_second_order_same_step']:.3e}; "
                  f"P(all sites below the barrier) {te['p_all_sites_below_barrier']}; log ratio half to full time "
                  f"{te['log_ratio_half_time_to_full_time']}")

    # ---- self-test: faults must be found ----
    for fn in ("bubble_6x6_nphi16_step.qasm", "family_8x8_nphi4_step.qasm", "family_8x8_nphi8_step.qasm"):
        e = [x for x in manifest["files"] if x["unit_file"] == fn][0]
        with open(os.path.join(HERE, fn)) as fh:
            st = selftest(fh.read(), _lattice_of(e["parameters"]))
        out["selftest"][fn] = st
        ok &= all(v["found"] for v in st.values())
        print(f"selftest {fn}: {sum(v['found'] for v in st.values())} of {len(st)} faults found")

    # ---- the statevector runner with and without its devices ----
    if args.reduced:
        with open(os.path.join(args.reduced, "index.json")) as fh:
            index = json.load(fh)
        out["simulator_selfcheck"] = {}
        for e in index:
            if e["qubits"] > 20:
                continue
            with open(os.path.join(args.reduced, e["file"])) as fh:
                diff = selfcheck_simulator(fh.read(), int(np.prod(e["dims"])) * e["n_q"])
            out["simulator_selfcheck"][e["file"]] = dict(qubits=e["qubits"], gates=e["gates"], sha256=e["sha256"],
                                                         max_amplitude_difference=diff)
            ok &= diff < 1e-13
        print("statevector runner, plain against threads + fused + field part:",
              {k: v["max_amplitude_difference"] for k, v in out["simulator_selfcheck"].items()})

    out["all_within_tolerance"] = bool(ok)
    out["recount_matches_counts_json"] = not mism
    out["seconds"] = round(time.time() - t_start, 1)
    print("mismatches with counts.json:", mism if mism else "none")
    print("all blocks within tolerance and all faults found:", ok)
    if not args.no_write:
        prev = {}
        path = os.path.join(HERE, "independent_check.json")
        if os.path.exists(path):
            with open(path) as fh:
                prev = json.load(fh)
        runs = []
        for fn in args.attach:
            with open(fn) as fh:
                runs.append(json.load(fh))
        if runs:
            out["statevector_runs"] = runs
            out["statevector_note"] = STATEVECTOR_NOTE
        if args.mutations:
            with open(args.mutations) as fh:
                out["mutations"] = json.load(fh)
        for keep in ("statevector_runs", "statevector_note", "mutations", "variants", "simulator_selfcheck"):
            if keep in prev and not out.get(keep):
                out[keep] = prev[keep]
        for key, te in prev.get("physics", {}).items():          # records of --trotter from an earlier run
            if key.startswith("trotter_error_") and key not in out["physics"]:
                out["physics"][key] = te
        with open(path, "w") as fh:
            json.dump(out, fh, indent=1, default=float)
            fh.write("\n")
    return 0 if (ok and not mism) else 1


def _compare_variant(label: str, frec: dict, cj: dict, mism: list) -> None:
    t = frec["tally"]
    for k_mine, k_theirs in (("gates", "n_gates"), ("ccx", "n_toffoli"), ("rz", "n_rot"), ("t_gates", "n_t_fixed"),
                             ("cx", "n_cx"), ("clifford", "n_clifford"), ("measure", "n_measure"),
                             ("conditioned", "n_conditioned"), ("qubits_declared", "qubits_declared"),
                             ("qubits_touched", "logical_qubits")):
        _compare(f"{label} {k_theirs}", t[k_mine], cj[k_theirs], mism)
    _compare(f"{label} t_total", frec["t_total"], cj["t_total"], mism, 1e-12)
    _compare(f"{label} c_rot", frec["c_rot"], cj["c_rot"], mism, 1e-12)
    _compare(f"{label} eps_rot", frec["eps_rot"], cj["eps_rot"], mism, 1e-12)
    if "t_depth" in frec and "t_depth" in cj:
        _compare(f"{label} t_depth", frec["t_depth"], cj["t_depth"], mism, 1e-9)
        _compare(f"{label} rotation_layers", frec["rotation_layers"], cj["rotation_layers"], mism)
        for k, v in frec["rotation_layers_capped"].items():
            _compare(f"{label} rotation_layers cap {k}", v, cj["rotation_layers_width_capped"][k], mism)


if __name__ == "__main__":
    sys.exit(main())
