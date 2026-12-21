"""Measured erasure of AND ancillas, shared by the circuits of Chs. 2, 4 and 5.

The unitary files of these three circuits erase each AND ancilla with a second ccx, and the Ch. 4 and
Ch. 5 files also hold ccx gates whose target is a data qubit. The chapter models count neither as a
Toffoli (ruling of 2026-12-20): an AND into a fresh ancilla costs 4 T [arXiv:1709.06648] and its
erasure by a measurement costs none, and a ccx onto a data qubit is an AND into an idle ancilla, a CNOT
onto the data qubit and a measured erasure. `measured_text` rewrites the unitary OpenQASM 3 text of a
circuit into that form, with the construction and the conventions of the Ch. 8 file
(circuits/ch08_scalar_bubble/build.py, controlled_phase):

    erasure of an AND on (a, b) held by t       in place, ccx a, b, d with d a data qubit
        h t;                                         ccx a, b, s;          s an idle ancilla
        c[k] = measure t;                            cx s, d;
        if (c[k]) { cz a, b; }                       h s;
        if (c[k]) { x t; }                           c[k'] = measure s;
                                                     if (c[k']) { cz a, b; }
                                                     if (c[k']) { x s; }

H then a measurement of t leaves (-1)^(m a b) on the controls, which the CZ removes, and the X returns t
to |0>. Both outcomes have probability 1/2 and give the state of the unitary erasure exactly, with no
global phase. Every other line of the unitary text is copied unchanged. The register c has one bit per
ancilla qubit. Its declaration goes after the last `bit` declaration of the header, or after the
include line if there is none.

The rewrite reads the roles of the ccx gates from the circuit object, as the count.py of each directory
does: a ccx onto an ancilla that holds no AND computes one, a ccx onto an ancilla that holds one erases
it, and a ccx onto any other qubit is in place. The idle ancilla of an in-place AND is picked so that the
new order it brings in delays the circuit as little as possible. The rewrite keeps an as-soon-as-possible
schedule of the text it has written (one layer per t, tdg, ccx and measurement, `w_rot` per rz, Clifford
gates none). Among the idle ancillas that are free by the time the two controls are, it takes the one free
latest, and if there is none, the one free first. Ties go to the lower qubit index. The rewrite stops if
a gate other than an AND touches an ancilla that holds none, or if an AND is left at the end, because the
construction above is then not exact.
"""
from __future__ import annotations

import re

ERASURE_REGISTER = "c"
_HEADER = ("OPENQASM", "include", "qubit", "bit")
_GATE_NAME = re.compile(r"^(?:[A-Za-z_]\w*(?:\[\d+\])?\s*=\s*)?([a-z]+)")


def operand_names(qc) -> list[str]:
    """The OpenQASM operand of every qubit of a qiskit circuit, as qiskit.qasm3.dumps writes it."""
    names = []
    for q in qc.qubits:
        reg, index = qc.find_bit(q).registers[0]
        names.append(f"{reg.name}[{index}]")
    return names


def split_header(text: str) -> tuple[list[str], list[str]]:
    lines = text.split("\n")
    if lines[-1] != "":
        raise ValueError("the circuit text does not end with a newline")
    lines = lines[:-1]
    n_head = next(i for i, line in enumerate(lines) if not line.startswith(_HEADER))
    return lines[:n_head], lines[n_head:]


def measured_text(qc, unitary_text: str, ancillas, register: str = ERASURE_REGISTER,
                  w_rot: float = 20.0) -> tuple[str, dict]:
    """(measured text, record) for a qiskit circuit and the text qiskit.qasm3.dumps wrote for it.

    `ancillas` are the flat indices of the qubits that hold ANDs. `w_rot` is the weight of an rz in the
    schedule that picks the idle ancilla of an in-place AND (about the T gates of one synthesized rotation).
    The record counts what was rewritten.
    """
    ancillas = sorted(set(int(a) for a in ancillas))
    bit_of = {a: k for k, a in enumerate(ancillas)}
    name = operand_names(qc)
    head, body = split_header(unitary_text)
    if len(body) != len(qc.data):
        raise ValueError(f"{len(body)} lines after the header, the circuit has {len(qc.data)} instructions")
    if any(line.startswith(f"bit[") and line.endswith(f" {register};") for line in head):
        raise ValueError(f"the circuit already declares a register {register}")
    last_bit = max((i for i, line in enumerate(head) if line.startswith("bit")), default=None)
    at = (last_bit if last_bit is not None else next(i for i, l in enumerate(head) if l.startswith("include"))) + 1
    head = head[:at] + [f"bit[{len(ancillas)}] {register};"] + head[at:]

    def erase(a: int, b: int, t: int) -> list[str]:
        k = bit_of[t]
        return [f"h {name[t]};", f"{register}[{k}] = measure {name[t]};",
                f"if ({register}[{k}]) {{ cz {name[a]}, {name[b]}; }}", f"if ({register}[{k}]) {{ x {name[t]}; }}"]

    free = [0.0] * qc.num_qubits      # the schedule of the text written so far
    bit_time: dict[int, float] = {}

    def put(qs, w: float, cond: int | None = None) -> float:
        start = max(free[q] for q in qs)
        if cond is not None:
            start = max(start, bit_time[cond])
        for q in qs:
            free[q] = start + w
        return start + w

    def put_erase(a: int, b: int, t: int) -> None:
        bit_time[t] = put([t], 1.0)
        put([a, b], 0.0, t)
        put([t], 0.0, t)

    weight = {"t": 1.0, "tdg": 1.0, "ccx": 1.0, "rz": float(w_rot)}
    live: set[int] = set()
    out: list[str] = []
    rec = {"and": 0, "erase": 0, "in_place": 0, "spares": {}}
    for i, (ci, line) in enumerate(zip(qc.data, body)):
        op = ci.operation.name
        m = _GATE_NAME.match(line)
        if not m or m.group(1) != op:
            raise ValueError(f"line {i} of the body {line!r} is not instruction {op!r}")
        qs = [qc.find_bit(q).index for q in ci.qubits]
        if op == "ccx":
            if line != f"ccx {name[qs[0]]}, {name[qs[1]]}, {name[qs[2]]};":
                raise ValueError(f"line {i}: {line!r} is not the ccx of the circuit")
            a, b, t = qs
            if t in bit_of and t in live:
                live.discard(t)
                out += erase(a, b, t)
                put_erase(a, b, t)
                rec["erase"] += 1
            elif t in bit_of:
                live.add(t)
                out.append(line)
                put(qs, 1.0)
                rec["and"] += 1
            else:
                idle = [s for s in ancillas if s not in live and s not in qs]
                if not idle:
                    raise ValueError(f"line {i}: no idle ancilla for the in-place ccx {line!r}")
                ready = max(free[a], free[b])
                fits = [s for s in idle if free[s] <= ready]
                s = (min(fits, key=lambda q: (-free[q], q)) if fits else min(idle, key=lambda q: (free[q], q)))
                out += [f"ccx {name[a]}, {name[b]}, {name[s]};", f"cx {name[s]}, {name[t]};"] + erase(a, b, s)
                put([a, b, s], 1.0)
                put([s, t], 0.0)
                put_erase(a, b, s)
                rec["in_place"] += 1
                rec["spares"][name[s]] = rec["spares"].get(name[s], 0) + 1
        else:
            for q in qs:
                if q in bit_of and q not in live:
                    raise ValueError(f"line {i}: {line!r} acts on the ancilla {name[q]}, which holds no AND")
            out.append(line)
            if op != "measure":
                put(qs, weight.get(op, 0.0))
    if live:
        raise ValueError(f"ANDs left on {sorted(name[q] for q in live)}")
    rec["measurements"] = rec["erase"] + rec["in_place"]
    rec["toffoli"] = rec["and"] + rec["in_place"]
    rec["bits"] = len(ancillas)
    return "\n".join(head + out) + "\n", rec


# --------------------------------------------------------------------------------------------------
# Walk of a measured file
# --------------------------------------------------------------------------------------------------

def walk(ops, n_qubits: int, w_rot: float, w_measure: float = 0.0, w_t: float = 1.0, and_mode: str = "layer",
         ordering: str = "as_written") -> float:
    """Longest path through a parsed circuit (qac.logical.parse) counting T, AND, rotation and measurement time.

    A t or tdg takes `w_t`, an rz `w_rot`, a ccx (every ccx of a measured file is an AND into a fresh ancilla)
    one layer with and_mode "layer" or Gidney's gadget with "gadget" (one T layer on the target, then one on
    all three), a mid-circuit measurement `w_measure`, a Clifford gate 0. A gate starts when its qubits are
    free and, if conditioned, when the bit it reads is written. A measurement whose bit no condition reads
    (the final readout) takes no time. w_measure = 0 gives the T-depth, 1 the reaction depth of the ruling
    of 2026-12-20 (one reaction time per layer of measurements with feed-forward, independent measurements
    in one layer counted once).

    ordering "as_written": a gate waits for every earlier gate on its qubits. "commuting" (the Ch. 4
    convention): a gate waits only for earlier gates it does not commute with, where two gates commute when
    on every shared qubit both are diagonal (controls, rz, s, t, z, both qubits of a cz) or both X-type
    (targets of cx and ccx, x). h and measure are neither.
    """
    read = {op.condition for op in ops if op.condition is not None}
    if ordering == "as_written":
        free = [0.0] * n_qubits
        bit = {}
        for op in ops:
            qs = op.qubits
            if op.name == "measure":
                end = free[qs[0]] + (w_measure if op.bit in read else 0.0)
                free[qs[0]] = end
                bit[op.bit] = end
                continue
            start = max(free[q] for q in qs)
            if op.condition is not None:
                start = max(start, bit[op.condition])
            if op.name == "ccx" and and_mode == "gadget":
                start = max(free[qs[0]], free[qs[1]], free[qs[2]] + w_t) + w_t
                for q in qs:
                    free[q] = start
                continue
            w = {"t": w_t, "tdg": w_t, "rz": w_rot, "ccx": w_t}.get(op.name, 0.0)
            for q in qs:
                free[q] = start + w
        return max(free + list(bit.values()) + [0.0])
    if ordering != "commuting":
        raise ValueError(ordering)
    fin = {r: [0.0] * n_qubits for r in "zxo"}
    bit = {}
    best = 0.0
    for op in ops:
        roles = _commuting_roles(op.name, len(op.qubits))
        start = 0.0
        for q, r in zip(op.qubits, roles):
            for w in {"z": "xo", "x": "zo", "o": "zxo"}[r]:
                start = max(start, fin[w][q])
        if op.condition is not None:
            start = max(start, bit[op.condition])
        if op.name == "measure":
            w = w_measure if op.bit in read else 0.0
        elif op.name == "ccx" and and_mode == "gadget":
            raise ValueError("the commuting walk takes an AND as one layer")
        else:
            w = {"t": w_t, "tdg": w_t, "rz": w_rot, "ccx": w_t}.get(op.name, 0.0)
        end = start + w
        for q, r in zip(op.qubits, roles):
            fin[r][q] = max(fin[r][q], end)
        if op.name == "measure":
            bit[op.bit] = end
        best = max(best, end)
    return best


def _commuting_roles(name: str, n: int) -> list[str]:
    if name in ("rz", "s", "sdg", "t", "tdg", "z"):
        return ["z"]
    if name == "x":
        return ["x"]
    if name == "cx":
        return ["z", "x"]
    if name == "cz":
        return ["z", "z"]
    if name == "ccx":
        return ["z", "z", "x"]
    return ["o"] * n


def counts(ops) -> dict:
    """Gate counts of a parsed measured file: ccx, t, rz, measurements, measurements with feed-forward,
    conditioned gates, and the qubits that some gate touches."""
    read = {op.condition for op in ops if op.condition is not None}
    names = [op.name for op in ops]
    touched = {q for op in ops for q in op.qubits}
    return {
        "n_toffoli": names.count("ccx"),
        "n_t_fixed": names.count("t") + names.count("tdg"),
        "n_rot": names.count("rz"),
        "n_measure": names.count("measure"),
        "n_measure_feed_forward": sum(op.name == "measure" and op.bit in read for op in ops),
        "n_conditioned": sum(op.condition is not None for op in ops),
        "qubits_touched": len(touched),
    }
