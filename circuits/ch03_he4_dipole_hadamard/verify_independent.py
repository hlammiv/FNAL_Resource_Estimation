#!/usr/bin/env python3
"""Second checker for the Ch. 3 circuit. It imports nothing from build.py and nothing from estimates/.

It reads the exported OpenQASM text with its own parser and runs the whole file, all registers, as a sparse
statevector (a list of basis states and amplitudes, two 64-bit words per basis state). The mid-circuit
measurements of the `measured` variant are sampled, and every one is checked to have probability 1/2.

The only device that keeps the run small is this: when a block does not touch the phase-gradient register
`fou`, the state is checked to be a product (everything else) x (fou), the fou factor is set aside, and it
is put back unchanged before the next block that touches fou. The residual of every such factorization is
recorded. Nothing else is assumed about the circuit.

References, all computed here from the definitions:
  - the phase-gradient state,
  - the amplitudes of the rotation tree with angles rounded to b bits,
  - the loaded state sum_i a_i |nu_i> with every other qubit in |0>,
  - the dipole matrix o from closed-form oscillator integrals of j0(q r), its identity coefficient c_0 and
    one-norm lambda', and <O> in the loaded state by the Slater-Condon rules (fermionic signs counted on the
    occupation lists, no Pauli algebra),
  - the test-qubit expectation <Z> = (<O> - c_0) / lambda'.
It also checks PREPARE as a dense unitary on the address register, SELECT for every address value and both
values of the test qubit by tracking the Pauli operator it applies to the 40 modes, and recounts the gates.

Usage:  python verify_independent.py [--d 100 600] [--variant measured toffoli] [--seeds 2] [--write]
        --write stores the results in verification.json
"""
from __future__ import annotations

import argparse
import json
import math
import re
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
CI_FILE = HERE / "he4_ci_b10_top600.json"
TOL = 1e-9
DROP = 1e-14
SQ2 = math.sqrt(0.5)

# physical constants of the operator (the values the chapter model cites)
R_CH_HE4, R_P, HBARC, M_MU = 1.67824, 0.8409, 197.3269804, 105.6583755
SPATIAL = [(0, 0, 0)] + [(0, 1, m) for m in (-1, 0, 1)] + [(1, 0, 0)] + [(0, 2, m) for m in range(-2, 3)]


# --------------------------------------------------------------------------------------------------
# Parser
# --------------------------------------------------------------------------------------------------

_QUBIT = re.compile(r"(\w+)\[(\d+)\]")
_GATE = re.compile(r"^(\w+)(?:\(([^)]*)\))?\s+(.*);$")


def parse_qasm(text: str) -> dict:
    """Returns dict(regs={name: (offset, size)}, n=..., blocks=[(label, [statement, ...])]).
    Statements: ('g', name, (qubits), angle|None), ('m', bit, qubit), ('if', bit, [gate statements])."""
    regs, n = {}, 0
    blocks = [("header", [])]

    def qubit(tok):
        mm = _QUBIT.fullmatch(tok.strip())
        off, size = regs[mm.group(1)]
        i = int(mm.group(2))
        assert 0 <= i < size
        return off + i

    def gate(stmt):
        mm = _GATE.match(stmt)
        assert mm, stmt
        name, par, args = mm.group(1), mm.group(2), mm.group(3)
        return ("g", name, tuple(qubit(t) for t in args.split(",")), None if par is None else float(par))

    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("OPENQASM") or line.startswith("include") or line.startswith("bit "):
            continue
        if line.startswith("// block "):
            blocks.append((line[len("// block "):].strip(), []))
            continue
        if line.startswith("//"):
            continue
        mm = re.match(r"^qubit\[(\d+)\]\s+(\w+);$", line)
        if mm:
            regs[mm.group(2)] = (n, int(mm.group(1)))
            n += int(mm.group(1))
            continue
        mm = re.match(r"^(\w+)\s*=\s*measure\s+(\S+);$", line)
        if mm:
            blocks[-1][1].append(("m", mm.group(1), qubit(mm.group(2))))
            continue
        mm = re.match(r"^if\s*\((\w+)\)\s*\{(.*)\}$", line)
        if mm:
            body = [gate(s.strip() + ";") for s in mm.group(2).split(";") if s.strip()]
            blocks[-1][1].append(("if", mm.group(1), body))
            continue
        blocks[-1][1].append(gate(line))
    return dict(regs=regs, n=n, blocks=[b for b in blocks if b[1] or b[0] != "header"])


def statement_qubits(st) -> tuple:
    if st[0] == "g":
        return st[2]
    if st[0] == "m":
        return (st[2],)
    return tuple(q for g in st[2] for q in g[2])


def recount(parsed: dict) -> dict:
    out = dict(ccx=0, rz=0, t=0, and_erasure=0, measure=0, clifford=0, statements=0)
    for _, sts in parsed["blocks"]:
        for st in sts:
            out["statements"] += 1
            if st[0] == "m":
                out["measure"] += 1
            elif st[0] == "if":
                out["and_erasure"] += 1
            elif st[1] == "ccx":
                out["ccx"] += 1
            elif st[1] == "rz":
                k = st[3] / (math.pi / 4)
                assert abs(k - round(k)) > 1e-9, "rz by a multiple of pi/4 in the export"
                out["rz"] += 1
            elif st[1] in ("t", "tdg"):
                out["t"] += 1
            elif st[1] in ("x", "z", "s", "sdg", "h", "cx", "cz", "cy"):
                out["clifford"] += 1
            else:
                raise ValueError(st[1])
    out["measure"] -= out["and_erasure"]            # one measurement belongs to each AND erasure
    return out


# --------------------------------------------------------------------------------------------------
# Sparse statevector on up to 128 qubits
# --------------------------------------------------------------------------------------------------

class Sparse:
    def __init__(self, n: int):
        assert n <= 128
        self.n = n
        self.k = np.zeros((1, 2), dtype=np.uint64)
        self.a = np.ones(1, dtype=complex)
        self.dropped = 0.0

    @staticmethod
    def _bit(q):
        return q >> 6, np.uint64(1) << np.uint64(q & 63)

    def get(self, q) -> np.ndarray:
        w, m = self._bit(q)
        return (self.k[:, w] & m) != 0

    def _flip(self, q, sel=None):
        w, m = self._bit(q)
        if sel is None:
            self.k[:, w] ^= m
        else:
            self.k[:, w] ^= np.where(sel, m, np.uint64(0))

    def _merge(self):
        order = np.lexsort((self.k[:, 0], self.k[:, 1]))
        k, a = self.k[order], self.a[order]
        new = np.ones(len(k), dtype=bool)
        new[1:] = (k[1:] != k[:-1]).any(axis=1)
        idx = np.flatnonzero(new)
        a = np.add.reduceat(a, idx)
        k = k[idx]
        keep = np.abs(a) > DROP
        self.dropped += float(np.sum(np.abs(a[~keep]) ** 2))
        self.k, self.a = np.ascontiguousarray(k[keep]), a[keep]

    def gate(self, name: str, qs: tuple, angle=None):
        if name == "x":
            self._flip(qs[0])
        elif name == "cx":
            self._flip(qs[1], self.get(qs[0]))
        elif name == "ccx":
            self._flip(qs[2], self.get(qs[0]) & self.get(qs[1]))
        elif name == "z":
            self.a = np.where(self.get(qs[0]), -self.a, self.a)
        elif name == "cz":
            self.a = np.where(self.get(qs[0]) & self.get(qs[1]), -self.a, self.a)
        elif name == "cy":
            c, t = self.get(qs[0]), self.get(qs[1])
            self.a = np.where(c, np.where(t, -1j, 1j) * self.a, self.a)
            self._flip(qs[1], c)
        elif name in ("s", "sdg", "t", "tdg"):
            ph = {"s": 1j, "sdg": -1j, "t": np.exp(0.25j * math.pi), "tdg": np.exp(-0.25j * math.pi)}[name]
            self.a = np.where(self.get(qs[0]), ph * self.a, self.a)
        elif name == "rz":
            self.a = np.where(self.get(qs[0]), np.exp(0.5j * angle), np.exp(-0.5j * angle)) * self.a
        elif name == "h":
            q = qs[0]
            w, m = self._bit(q)
            v = self.get(q)
            k0 = self.k.copy()
            k0[:, w] &= ~m
            k1 = k0.copy()
            k1[:, w] |= m
            a0 = self.a * SQ2
            self.k = np.concatenate([k0, k1])
            self.a = np.concatenate([a0, np.where(v, -a0, a0)])
            self._merge()
        else:
            raise ValueError(name)

    def prob_one(self, q) -> float:
        v = self.get(q)
        return float(np.sum(np.abs(self.a[v]) ** 2) / np.sum(np.abs(self.a) ** 2))

    def measure(self, q, outcome: int) -> None:
        keep = self.get(q) == bool(outcome)
        self.k, self.a = np.ascontiguousarray(self.k[keep]), self.a[keep]
        self.a = self.a / math.sqrt(float(np.sum(np.abs(self.a) ** 2)))

    def norm2(self) -> float:
        return float(np.sum(np.abs(self.a) ** 2))

    # --- product-state bookkeeping for one register -------------------------------------------
    def register_value(self, qubits) -> np.ndarray:
        f = np.zeros(len(self.a), dtype=np.int64)
        for j, q in enumerate(qubits):
            f |= self.get(q).astype(np.int64) << j
        return f

    def detach(self, qubits) -> tuple[np.ndarray, float]:
        """Factor the state as (rest) x v on `qubits`. Returns (v, residual norm) and keeps the rest."""
        f = self.register_value(qubits)
        rest = self.k.copy()
        for q in qubits:
            w, m = self._bit(q)
            rest[:, w] &= ~m
        order = np.lexsort((rest[:, 0], rest[:, 1]))
        rest, f, a = rest[order], f[order], self.a[order]
        new = np.ones(len(rest), dtype=bool)
        new[1:] = (rest[1:] != rest[:-1]).any(axis=1)
        row = np.cumsum(new) - 1
        n_rows = int(row[-1]) + 1
        M = np.zeros((n_rows, 2 ** len(qubits)), dtype=complex)
        M[row, f] = a
        norms = np.sum(np.abs(M) ** 2, axis=1)
        v = M[int(np.argmax(norms))].copy()
        v /= np.linalg.norm(v)
        coef = M @ v.conj()
        resid = float(np.linalg.norm(M - np.outer(coef, v)))
        self.k = np.ascontiguousarray(rest[new])
        self.a = coef
        return v, resid

    def attach(self, qubits, v: np.ndarray) -> None:
        nz = np.flatnonzero(np.abs(v) > 0)
        n0 = len(self.a)
        k = np.repeat(self.k, len(nz), axis=0)
        fv = np.tile(nz, n0)
        for j, q in enumerate(qubits):
            w, m = self._bit(q)
            k[:, w] |= np.where((fv >> j) & 1 == 1, m, np.uint64(0))
        self.k = k
        self.a = np.repeat(self.a, len(nz)) * np.tile(v[nz], n0)

    def as_dict(self) -> dict:
        lo, hi = self.k[:, 0].tolist(), self.k[:, 1].tolist()
        return {lo[i] | (hi[i] << 64): self.a[i] for i in range(len(self.a))}


# --------------------------------------------------------------------------------------------------
# References from the definitions
# --------------------------------------------------------------------------------------------------

def dipole_matrix() -> np.ndarray:
    """o_pq of O = sum_i (1 + tau3_i)/2 j0(q r_i) on the 40 modes p = 4 orbital + 2 isospin + spin, from the
    closed forms of the oscillator integrals with y = (q b / 2)^2 and b fit to the 4He charge radius."""
    b2 = (R_CH_HE4 ** 2 - R_P ** 2) / (1.5 * 3 / 4)
    y = (M_MU / HBARC) ** 2 * b2 / 4
    e = math.exp(-y)
    diag = {(0, 0): e, (0, 1): (1 - 2 * y / 3) * e, (0, 2): (1 - 4 * y / 3 + 4 * y * y / 15) * e,
            (1, 0): (1 - 4 * y / 3 + 2 * y * y / 3) * e}
    o = np.zeros((40, 40))
    for i, (n, l, m) in enumerate(SPATIAL):
        for s in (0, 1):
            o[4 * i + s, 4 * i + s] = diag[(n, l)]
    for s in (0, 1):                                   # 0s - 1s
        o[0 + s, 16 + s] = o[16 + s, 0 + s] = math.sqrt(2 / 3) * y * e
    return o


def lcu_reference(o: np.ndarray) -> dict:
    """c_0, lambda' and the expected signed strings in the order: Z by mode, then XX and YY per pair."""
    n = len(o)
    c0 = float(np.trace(o)) / 2
    strings = []
    for p in range(n):
        if o[p, p] != 0:
            strings.append((-o[p, p] / 2, {p: "Z"}))
    for p in range(n):
        for q in range(p + 1, n):
            if o[p, q] != 0:
                for pauli in "XY":
                    s = {k: "Z" for k in range(p + 1, q)}
                    s[p] = s[q] = pauli
                    strings.append((o[p, q] / 2, s))
    lam = float(sum(abs(c) for c, _ in strings))
    return dict(c0=c0, lam=lam, strings=strings)


def slater_condon_expectation(o: np.ndarray, configs, amps) -> float:
    """<Psi|sum_pq o_pq a+_p a_q|Psi> for Psi = sum_i amps[i] |configs[i]>, |occ> = a+_p1 ... a+_p4 |0> with
    p1 < ... < p4."""
    index = {tuple(sorted(c)): i for i, c in enumerate(configs)}
    tot = 0.0
    n = len(o)
    for cfg, i in index.items():
        tot += amps[i] ** 2 * sum(o[p, p] for p in cfg)
        for r in cfg:
            for p in range(n):
                if p == r or o[p, r] == 0 or p in cfg:
                    continue
                new = tuple(sorted([x for x in cfg if x != r] + [p]))
                j = index.get(new)
                if j is None:
                    continue
                lo, hi = min(p, r), max(p, r)
                sign = (-1) ** sum(1 for x in cfg if lo < x < hi)
                tot += amps[j] * amps[i] * sign * o[p, r]
    return float(tot)


def rounded_tree(abs_amps, L: int, b: int) -> np.ndarray:
    """Amplitudes on the 2^L index states produced by the rotation tree with b-bit angles."""
    w = np.zeros(2 ** L)
    w[:len(abs_amps)] = np.asarray(abs_amps) ** 2
    amp = np.ones(1)
    for l in range(L):
        span = 2 ** (L - l)
        nxt = np.zeros(2 ** (l + 1))
        for p in range(2 ** l):
            left = w[p * span: p * span + span // 2].sum()
            right = w[p * span + span // 2: (p + 1) * span].sum()
            ang = math.atan2(math.sqrt(right), math.sqrt(left)) if left + right > 0 else 0.0
            x = int(np.rint(ang * 2 ** b / (2 * math.pi)))
            a = 2 * math.pi * x / 2 ** b
            nxt[2 * p], nxt[2 * p + 1] = amp[p] * math.cos(a), amp[p] * math.sin(a)
        amp = nxt
    return amp


def gradient_state(b: int) -> np.ndarray:
    k = np.arange(2 ** b)
    return np.exp(-2j * math.pi * k / 2 ** b) / math.sqrt(2 ** b)


def load_instance(d: int) -> dict:
    data = json.loads(CI_FILE.read_text())
    rows = data["configurations"][:d]
    configs = [tuple(r[0]) for r in rows]
    amps = np.array([r[1] for r in rows])
    amps = amps / np.linalg.norm(amps)
    return dict(configs=configs, amps=amps, exact_full_ci=data["dipole_exact"])


# --------------------------------------------------------------------------------------------------
# Whole-file run
# --------------------------------------------------------------------------------------------------

def remove_global_phase(got: dict, ref: dict) -> complex:
    key = max(ref, key=lambda k: abs(ref[k]))
    return got[key] / ref[key] if key in got else 1.0


def compare_states(got: dict, ref: dict) -> dict:
    """Max amplitude deviation after removing one global phase, and the norm on basis states outside ref."""
    ph = remove_global_phase(got, ref)
    ph = ph / abs(ph)
    dev = max(abs(got.get(k, 0.0) / ph - v) for k, v in ref.items())
    outside = math.sqrt(sum(abs(v) ** 2 for k, v in got.items() if k not in ref))
    return dict(max_dev=float(dev), norm_outside=float(outside))


def run_file(path: Path, d: int, seed: int = 0, forced: int | None = None, verbose: bool = True) -> dict:
    """Run one exported benchmark file against the 4He references."""
    inst = load_instance(d)
    res = run_text(path.read_text(), inst["configs"], inst["amps"], dipole_matrix(), seed=seed, forced=forced,
                   name=path.name, verbose=verbose)
    res["dipole_full_ci"] = inst["exact_full_ci"]
    return res


def run_text(text: str, configs, amps, o: np.ndarray, seed: int = 0, forced: int | None = None,
             name: str = "circuit", verbose: bool = False) -> dict:
    """Run an OpenQASM text of this circuit family for the instance (configs, amps, o)."""
    t0 = time.time()
    parsed = parse_qasm(text)
    regs = parsed["regs"]
    reg = {name_: list(range(off, off + size)) for name_, (off, size) in regs.items()}
    L, b = len(reg["enum"]), len(reg["fou"])
    fou = reg["fou"]
    fou_set = set(fou)
    d = len(configs)
    amps = np.asarray(amps, dtype=float)
    assert L == max(1, math.ceil(math.log2(d)))

    # references
    tree = rounded_tree(np.abs(amps), L, b)
    assert np.all(tree[d:] == 0)
    signed = tree[:d] * np.sign(amps)
    lcu = lcu_reference(o)
    exp_o = slater_condon_expectation(o, configs, signed)
    z_ref = (exp_o - lcu["c0"]) / lcu["lam"]

    def enum_key(i):
        return sum(1 << reg["enum"][t] for t in range(L) if (i >> (L - 1 - t)) & 1)

    def sys_key(cfg):
        return sum(1 << reg["sys"][p] for p in cfg)

    rng = np.random.default_rng(seed)
    st = Sparse(parsed["n"])
    bits = {}
    attached, v_fou = True, None
    res = dict(file=name, d=d, qubits=parsed["n"], seed=seed, forced=forced, factorization_residuals=[],
               max_entries=1, mid_measurements=0, max_dev_p_half=0.0, checks={})
    z_sim = None
    labels = [lab for lab, _ in parsed["blocks"]]
    last_s1 = f"load.s1.level{L - 1}.unlookup"
    for lab, sts in parsed["blocks"]:
        touches = any(q in fou_set for s in sts for q in statement_qubits(s))
        if touches and not attached:
            st.attach(fou, v_fou)
            attached = True
        if not touches and attached:
            v_fou, resid = st.detach(fou)
            res["factorization_residuals"].append(resid)
            assert resid < TOL, (lab, resid)
            attached = False
        for s in sts:
            if s[0] == "g":
                st.gate(s[1], s[2], s[3])
            elif s[0] == "m":
                p1 = st.prob_one(s[2])
                if s[1] == "r":                        # the readout of the test qubit: take the expectation
                    z_sim = 1 - 2 * p1
                    continue
                res["mid_measurements"] += 1
                res["max_dev_p_half"] = max(res["max_dev_p_half"], abs(p1 - 0.5))
                out = int(rng.integers(2)) if forced is None else forced
                st.measure(s[2], out)
                bits[s[1]] = out
            else:
                if bits[s[1]]:
                    for g in s[2]:
                        st.gate(g[1], g[2], g[3])
            if len(st.a) > res["max_entries"]:
                res["max_entries"] = len(st.a)
        # checkpoints
        if lab == "fourier_state":
            got = st.register_value(fou)
            vec = np.zeros(2 ** b, dtype=complex)
            vec[got] = st.a
            ref = gradient_state(b)
            ph = vec[0] / ref[0]
            res["checks"]["gradient_state_max_dev"] = float(np.abs(vec / ph - ref).max())
        elif lab == last_s1:
            ref = {enum_key(i): tree[i] for i in range(d)}
            res["checks"]["after_step1"] = compare_states(st.as_dict(), ref)
        elif lab == "load.s2.lookup":
            ref = {enum_key(i) | sys_key(configs[i]): signed[i] for i in range(d)}
            res["checks"]["after_step2"] = compare_states(st.as_dict(), ref)
        elif lab == "load.s6.unidentifier":
            ref = {sys_key(configs[i]): signed[i] for i in range(d)}
            res["checks"]["loaded_state"] = compare_states(st.as_dict(), ref)
            ph = v_fou[0] / gradient_state(b)[0]
            res["checks"]["gradient_state_after_load_max_dev"] = float(np.abs(v_fou / ph - gradient_state(b)).max())
    assert "load.s6.unidentifier" in labels and last_s1 in labels
    res["checks"]["z_test_circuit"] = z_sim
    res["checks"]["z_test_reference"] = z_ref
    res["checks"]["z_test_dev"] = None if z_sim is None else abs(z_sim - z_ref)
    res["norm_dropped"] = st.dropped
    res["dipole_from_circuit"] = None if z_sim is None else lcu["c0"] + lcu["lam"] * z_sim
    res["dipole_loaded_state_reference"] = exp_o
    res["dipole_target_state"] = slater_condon_expectation(o, configs, amps)
    res["load_fidelity_to_target"] = float(np.dot(signed, amps) ** 2)
    res["c0"], res["lambda_lcu"], res["n_strings"] = lcu["c0"], lcu["lam"], len(lcu["strings"])
    res["seconds"] = round(time.time() - t0, 1)
    worst = max([res["checks"]["gradient_state_max_dev"], res["checks"]["after_step1"]["max_dev"],
                 res["checks"]["after_step1"]["norm_outside"], res["checks"]["after_step2"]["max_dev"],
                 res["checks"]["after_step2"]["norm_outside"], res["checks"]["loaded_state"]["max_dev"],
                 res["checks"]["loaded_state"]["norm_outside"],
                 res["checks"]["gradient_state_after_load_max_dev"], res["max_dev_p_half"]]
                + ([res["checks"]["z_test_dev"]] if z_sim is not None else []))
    res["worst_deviation"] = float(worst)
    res["passed"] = bool(worst < TOL)
    if verbose:
        print(f"  {name} seed {seed} forced {forced}: {parsed['n']} qubits, max {res['max_entries']} basis "
              f"states, {res['mid_measurements']} mid-circuit measurements, worst deviation {worst:.2e}, "
              f"<Z> {z_sim} ref {z_ref:.12f}, {res['seconds']} s")
    return res


# --------------------------------------------------------------------------------------------------
# Block checks from the text: PREPARE as a dense unitary, SELECT by Pauli tracking
# --------------------------------------------------------------------------------------------------

def dense_unitary(sts, qubits) -> np.ndarray:
    """Unitary of a block of one-qubit gates and cx on `qubits` (bit j of the index is qubits[j])."""
    pos = {q: j for j, q in enumerate(qubits)}
    n = len(qubits)
    U = np.eye(2 ** n, dtype=complex)
    idx = np.arange(2 ** n)
    for s in sts:
        assert s[0] == "g"
        name, qs, ang = s[1], [pos[q] for q in s[2]], s[3]
        bit = (idx >> qs[0]) & 1
        if name == "cx":
            perm = idx ^ (bit << qs[1])
            U = U[perm]
        elif name == "h":
            partner = idx ^ (1 << qs[0])
            U = (np.where(bit[:, None] == 1, -U, U) + U[partner]) * SQ2
        else:
            ph = {"s": (1, 1j), "sdg": (1, -1j), "z": (1, -1), "t": (1, np.exp(0.25j * math.pi)),
                  "tdg": (1, np.exp(-0.25j * math.pi)),
                  "rz": (np.exp(-0.5j * (ang or 0)), np.exp(0.5j * (ang or 0)))}[name]
            U = np.where(bit[:, None] == 1, ph[1], ph[0]) * U
    return U


def check_prepare(parsed: dict, lcu: dict) -> dict:
    blocks = dict(parsed["blocks"])
    off, k = parsed["regs"]["addr"]
    addr = list(range(off, off + k))
    order = addr[::-1]                                 # addr[0] is the most significant bit
    U = dense_unitary(blocks["insertion.prepare"], order)
    Ud = dense_unitary(blocks["insertion.unprepare"], order)
    ref = np.zeros(2 ** k)
    ref[:len(lcu["strings"])] = [math.sqrt(abs(c) / lcu["lam"]) for c, _ in lcu["strings"]]
    col = U[:, 0]
    ph = col[int(np.argmax(ref))] / ref.max()
    return dict(first_column_max_dev=float(np.abs(col / ph - ref).max()),
                inverse_max_dev=float(np.abs(Ud @ U - np.eye(2 ** k)).max()))


def check_select(parsed: dict, lcu: dict, seed: int = 0) -> dict:
    """For every address value j and both test values: the operator applied to the modes is sign_j P_j when
    the test qubit is 1 and the identity when it is 0, and address, test and workspace are unchanged."""
    blocks = dict(parsed["blocks"])
    sts = blocks["insertion.select"]
    regs = parsed["regs"]
    sys_off, n_sys = regs["sys"]
    off, k = regs["addr"]
    addr = list(range(off, off + k))
    test = regs["test"][0]
    rng = np.random.default_rng(seed)
    n_items = len(lcu["strings"])
    n_checked = 0

    def is_sys(q):
        return sys_off <= q < sys_off + n_sys

    for j in range(n_items):
        for tval in (0, 1):
            cl = {}                                    # classical bits of the non-system qubits (default 0)
            for t in range(k):
                cl[addr[t]] = (j >> (k - 1 - t)) & 1
            cl[test] = tval
            start = dict(cl)
            xm = zm = 0
            phase = 0                                  # operator = i^phase X^xm Z^zm, applied so far
            pending = {}

            def mul(px, pz, pph):
                nonlocal xm, zm, phase
                phase = (phase + pph + 2 * bin(pz & xm).count("1")) % 4
                xm ^= px
                zm ^= pz

            def apply(g):
                nonlocal phase
                name, qs = g[1], g[2]
                if name == "x":
                    cl[qs[0]] = cl.get(qs[0], 0) ^ 1
                elif name == "z":
                    assert not is_sys(qs[0])
                    phase = (phase + 2 * cl.get(qs[0], 0)) % 4
                elif name == "ccx":
                    cl[qs[2]] = cl.get(qs[2], 0) ^ (cl.get(qs[0], 0) & cl.get(qs[1], 0))
                elif name in ("cx", "cy", "cz"):
                    c, t = qs
                    if is_sys(t):
                        if cl.get(c, 0):
                            bit = 1 << (t - sys_off)
                            mul(bit if name in ("cx", "cy") else 0, bit if name in ("cy", "cz") else 0,
                                1 if name == "cy" else 0)
                    elif name == "cx":
                        cl[t] = cl.get(t, 0) ^ cl.get(c, 0)
                    elif name == "cz":
                        phase = (phase + 2 * (cl.get(c, 0) & cl.get(t, 0))) % 4
                    else:
                        raise ValueError(g)
                elif name == "h":
                    pending[qs[0]] = cl.get(qs[0], 0)  # must be measured next
                else:
                    raise ValueError(g)

            bits = {}
            for s in sts:
                if s[0] == "g":
                    assert not pending, "an H on the workspace must be followed by its measurement"
                    apply(s)
                elif s[0] == "m":
                    v = pending.pop(s[2])
                    out = int(rng.integers(2))
                    phase = (phase + 2 * (v & out)) % 4
                    cl[s[2]] = out
                    bits[s[1]] = out
                else:
                    if bits[s[1]]:
                        for g in s[2]:
                            apply(g)
            coeff, string = lcu["strings"][j]
            ex = ez = eph = 0
            if tval:
                for q, pauli in string.items():
                    ex |= (1 << q) if pauli in "XY" else 0
                    ez |= (1 << q) if pauli in "YZ" else 0
                    eph += 1 if pauli == "Y" else 0
                eph = (eph + (2 if coeff < 0 else 0)) % 4
            assert (xm, zm, phase) == (ex, ez, eph), (j, tval)
            assert all(cl.get(q, 0) == start.get(q, 0) for q in set(cl) | set(start)), (j, tval)
            n_checked += 1
    return dict(address_values=n_items, cases=n_checked, exact=True)


# --------------------------------------------------------------------------------------------------

def check_file(d: int, variant: str, seeds: int = 2, verbose: bool = True, forced_runs: bool = True) -> dict:
    path = HERE / f"he4_dipole_D{d}_{variant}.qasm"
    parsed = parse_qasm(path.read_text())
    lcu = lcu_reference(dipole_matrix())
    out = dict(file=path.name, recount=recount(parsed), prepare=check_prepare(parsed, lcu),
               select=check_select(parsed, lcu), runs=[])
    assert out["prepare"]["first_column_max_dev"] < TOL and out["prepare"]["inverse_max_dev"] < TOL
    if verbose:
        print(f"{path.name}: recount {out['recount']}")
        print(f"  PREPARE first column dev {out['prepare']['first_column_max_dev']:.1e}, inverse dev "
              f"{out['prepare']['inverse_max_dev']:.1e}. SELECT exact on {out['select']['cases']} cases")
    if variant == "measured":
        plans = [dict(seed=s) for s in range(seeds)]
        if forced_runs:                                # every measurement outcome 0, then every outcome 1
            plans += [dict(seed=0, forced=0), dict(seed=0, forced=1)]
    else:
        plans = [dict(seed=0)]
    for plan in plans:
        r = run_file(path, d, verbose=verbose, **plan)
        assert r["passed"], r
        out["runs"].append(r)
    out["passed"] = all(r["passed"] for r in out["runs"])
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--d", type=int, nargs="*", default=[100, 600])
    ap.add_argument("--variant", nargs="*", default=["measured", "toffoli"])
    ap.add_argument("--seeds", type=int, default=2)
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    results = []
    for d in args.d:
        for variant in args.variant:
            results.append(check_file(d, variant, seeds=args.seeds))
    if args.write:
        (HERE / "verification.json").write_text(json.dumps(results, indent=1) + "\n")
        print("wrote verification.json")
    print("all passed" if all(r["passed"] for r in results) else "FAILED")


if __name__ == "__main__":
    main()
