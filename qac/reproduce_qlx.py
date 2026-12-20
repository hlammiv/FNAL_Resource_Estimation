"""QLX reproduction of one explicit circuit: logical profile and surface-code scenarios.

Copied unchanged into every claims/<slug>/reproductions/<id>/ as reproduce.py. It reads only
the files beside it and runs inside the CUDA-Q Logical (QLX) alpha container image, whose id
is recorded in results.json. On a machine without docker the wrapper qac/bin/qlx-python of the
source repository runs the files of that image outside the container, and the image name in
results.json then says so. Outside the standard library it needs only `qlx`:

    circuit.qasm     the circuit, byte for byte the file named in instance.json
    instance.json    claim and reproduction ids, the circuit's sha256, walk steps, eps_syn
    scenarios.json   the physical scenarios (see qac/qlx_scenarios.py in the source repository)

What it does
    1. Replays the circuit gate by gate as a `@qlx.logical` kernel on the circuit's own qubits.
       A Toffoli is H, CCZ, H. A swap relabels two wires. A controlled Y is S-dagger, CX, S.
    2. Tier 0 (qlx.logical.logical_profile_k) gives the logical counts with every rotation
       kept as a rotation. These go into the `logical` block.
    3. QLX does not synthesize rotations below Tier 0, so for the physical tiers every rotation
       becomes a ladder of T gates. The ladder length is the source's repeat-until-success
       fit, 1.15 log2(1/eps_rot) + 9.2 with eps_rot = sqrt(eps_syn / N_rot), rounded up.
    4. Tier 3 (qlx.estimate.schedule) on a surface-code device gives physical qubits, wall
       time and the logical failure probability. The compute distance is the smallest listed
       one that meets the scenario's failure budget (see `physical`).

The device follows the reference device that ships with QLX (Gidney and Ekera 2019): surface
code patches with the library's transversal Clifford gadgets, catalysed CCZ factories
(Gidney and Fowler 2019) and 15-to-1 T factories, each with QLX's stock production spec.
Choices made here and recorded in results.json: two tiles per logical qubit in the compute
region, eight tiles per CCZ factory, one output tile plus the spec's scratch blocks per T
factory, S and S-dagger as one round, and a fixed number of factories split between CCZ and T
in proportion to the factory time each kind of state needs.

A scenario may replace the catalysed CCZ factories by tricycle-code blocks (Menon et al.,
arXiv:2508.10714), built here from the code's published polynomials. One block yields a batch
of CCZ states by a transversal circuit and is post-selected on a clean syndrome record. The
scheduler does not use a factory's acceptance probability, so for a tricycle block the
rounds of one attempt are divided by the acceptance and rounded up. A scenario may also name
the scaling law of the logical error (`scaling`), for example a raised threshold for
erasure-converted errors. Without it the scheduler's surface-code default applies.

QLX's scheduler places every production task in the one factory region that the gate's gadget
names, with at most `pipeline_depth` attempts under way at a time. The n factories of a kind
are thus declared as one group: a single region with n times the tiles and n times the
pipeline depth of the stock factory.

QLX's scheduler stops expanding a program at 100,000 tasks and then returns a lower bound.
That warning is an error here. A circuit above the limit is cut into consecutive pieces
that are scheduled one after the other, and wall time and failure probability are summed.
Identical pieces are scheduled once. The sum is an upper bound on the schedule of the whole.
When instance.json states that the circuit is an assembly of steps (`assembly`), the circuit is
first cut at the step boundaries, so that a step is scheduled once however many times it occurs.

Measurement with feed-forward. A circuit may erase an ancilla by a mid-circuit measurement
and apply Clifford gates on the outcome, `m = measure t; if (m) { cz a, b; x t; }`. The
kernel holds this as written. A measurement whose outcome is read, or whose qubit is used
again, is QLX's non-destructive `mpp` in the Z basis. Consecutive gates under the same
outcome are one `m.if_` block whose other branch is empty. What QLX does with it:
    Tier 0 counts the measurement and does not look inside the block. No T gate, rotation
    or CCZ is conditioned, so the counts of the `logical` block do not depend on that.
    Tier 3 schedules the gates of the block on every outcome. A conditioned gate is thus
    charged its rounds and its error as if the outcome were always one. The schedule adds no
    wait for the outcome and no reaction time.
A cut never falls between a measurement and a gate that reads its outcome. The numbers of
measurements with feed-forward, conditioned gates and blocks are recorded in `tool_counts`.

The correction of lost qubits. QLX 0.1.0 hands a logical qubit to a gadget as two values, its
patch and its syndrome record. A gadget of the surface-code library takes patches only. The
scheduler pairs the values of a call with the arguments of the gadget one by one, in order,
and the values the gadget returns with the results of the call in the same way. For a gadget
on one qubit the first value is the patch, and that is right. For a gadget on two or three
qubits the second argument gets the syndrome record of the first qubit. The scheduler then no
longer knows where the later qubits of the gadget are: the target of a CX, the second qubit of
a CZ, the second and third qubit of a CCZ. For a gate on a qubit it has lost in this way it
emits no task, be the gate a Clifford gate, the injection of a T state or a measurement. The
production of the state is still scheduled. Rounds and the idling term come from the tasks,
and QLX counts the idling of the compute region up to the last task there. The gate term of
the failure budget is the error of one gate times a count of gates that QLX makes in compiled
code before it schedules. That count loses the same qubits and leaves out the same Clifford
gates and measurements. The factory and transfer terms count states and do not depend on
where a qubit is.

The script corrects both while it runs and changes no file of QLX.
    Tasks (`scheduler_calls`). Before the scheduler walks a gadget call, the values of the call
    are paired with the arguments of the gadget by type: every argument gets the next value of
    its own type, and the values passed over must be syndrome records. The results are paired
    with what the gadget returns by the same rule. QLX's own code then walks the gadget with
    the values so paired. The corrected schedule must hold exactly the tasks that the gates of
    the piece require on this device (`required_tasks`, counted from the circuit file), or the
    run stops.
    Gate term (`gate_term`). The compiled count cannot be corrected from here. The script
    checks that QLX's gate term is its count times the error of one gate at the code distance,
    and that the count holds no more of any gate than the circuit has. It then takes the same
    error times the gates the circuit has (`required_gates`).
Every piece is lowered once and scheduled twice, as shipped and corrected. The figures of
results.json are the corrected ones. `tool_counts` of every scenario holds the tasks and gates
required, and under the names `as_shipped_...` what QLX as shipped holds and what this script
then selects. The `synthesis` field and the tool version in `tooling` say that the correction
ran.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import platform
import re
import warnings
from contextlib import contextmanager
from datetime import datetime, timezone
from importlib import metadata
from pathlib import Path

HERE = Path(__file__).resolve().parent
T_PER_AND = 4                        # the source's fold: a Toffoli is an AND gate into a fresh ancilla
                                     # at 4 T (ruling of 2026-12-20). A tool sees no erasure by measurement
                                     # in a Toffoli of the file, so every Toffoli is folded at 4 T
RUS_SLOPE, RUS_OFFSET = 1.15, 9.2    # the source's repeat-until-success fit, T per rotation
SCHEDULER_LIMIT = 100_000            # tasks at which qlx.estimate.schedule truncates
ONE_QUBIT = ("x", "y", "z", "h", "s", "sdg", "t", "tdg")
PINNED = ("numpy", "stim", "PyMatching")     # the pip packages of the image that QLX builds on

CONDITIONED = ("x", "y", "z", "h", "s", "sdg", "cx", "cy", "cz")   # Clifford gates an `if` may hold
MODES = ("as_shipped", "corrected")          # QLX as it is, and with the lost qubits corrected (see above)
CORRECTION = "lost qubits corrected at run time by reproduce.py"    # goes into the tool version of results.json

_DECL = re.compile(r"^(qubit|bit)(?:\[(\d+)\])?\s+([A-Za-z_]\w*)$")
_GATE = re.compile(r"^([a-z]+)\s*(?:\(([^)]*)\))?\s+(.+)$")
_MEASURE = re.compile(r"^(?:([A-Za-z_]\w*(?:\[\d+\])?)\s*=\s*)?measure\s+(.+)$")
_OPERAND = re.compile(r"^([A-Za-z_]\w*)(?:\[(\d+)\])?$")
# One `if (bit) { gates }` block, or one statement up to its semicolon.
_CHUNK = re.compile(r"\s*(?:if\s*\(([^(){};]*)\)\s*\{([^{}]*)\}|([^;{}]*);)")
_ARITY = {**{g: 1 for g in ONE_QUBIT}, "rz": 1, "cx": 2, "cy": 2, "cz": 2, "swap": 2, "ccx": 3}


# ------------------------------------------------------------------ the circuit file

def _statements(text: str):
    """(condition, statement) pairs in file order. The condition is None outside an `if`."""
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    text = "\n".join(line.split("//", 1)[0] for line in text.splitlines())
    pos = 0
    while True:
        chunk = _CHUNK.match(text, pos)
        if not chunk:
            break
        pos = chunk.end()
        condition, block, plain = chunk.groups()
        if condition is None:
            if plain.strip():
                yield None, plain.strip()
            continue
        inner = block.split(";")
        if inner[-1].strip() or not any(part.strip() for part in inner):
            raise ValueError(f"cannot read the block of `if ({condition.strip()})`: {block.strip()!r}")
        for part in inner[:-1]:
            if part.strip():
                yield condition.strip(), part.strip()
    rest = text[pos:].strip()
    if rest:
        raise ValueError(f"cannot read statement {rest.splitlines()[0][:80]!r}")


def parse(text: str) -> tuple[int, list[tuple[str, tuple[int, ...], int | None]]]:
    """(declared qubits, [(gate, flat qubit indices, classical bit)]) of an OpenQASM 3 file in
    the circuits' gate set. The bit is None for a plain gate, the bit a measurement writes
    (None when it writes none), or the bit a gate inside `if (bit) { }` reads. Anything else
    raises: an `else`, a nested `if`, a condition that is not one declared bit, a condition on
    a bit that no earlier measurement has written, a conditioned gate that is not a Clifford
    gate, a conditioned swap or measurement."""
    registers: dict[str, tuple[int, int]] = {}
    bits: dict[str, tuple[int, int]] = {}
    n_qubits = n_bits = 0
    written: set[int] = set()
    ops: list[tuple[str, tuple[int, ...], int | None]] = []

    def flat(operand: str, table: dict | None = None, kind: str = "qubit") -> int:
        table = registers if table is None else table
        m = _OPERAND.match(operand.strip())
        if not m or m.group(1) not in table:
            raise ValueError(f"unknown {kind} operand {operand!r}")
        offset, size = table[m.group(1)]
        if m.group(2) is None and size != 1:
            raise ValueError(f"whole-register operand {operand!r} is not supported")
        index = int(m.group(2) or 0)
        if index >= size:
            raise ValueError(f"index out of range in {operand!r}")
        return offset + index

    for condition, stmt in _statements(text):
        if condition is None and (stmt.startswith("OPENQASM") or stmt.startswith("include")):
            continue
        decl = _DECL.match(stmt)
        if decl and condition is None:
            kind, size, name = decl.group(1), int(decl.group(2) or 1), decl.group(3)
            if name in registers or name in bits:
                raise ValueError(f"{name!r} is declared twice")
            if kind == "qubit":
                registers[name] = (n_qubits, size)
                n_qubits += size
            else:
                bits[name] = (n_bits, size)
                n_bits += size
            continue
        meas = _MEASURE.match(stmt)
        if meas:
            if condition is not None:
                raise ValueError(f"a measurement inside `if ({condition})` is not supported")
            bit = flat(meas.group(1), bits, "bit") if meas.group(1) is not None else None
            if bit is not None:
                written.add(bit)
            ops.append(("measure", (flat(meas.group(2)),), bit))
            continue
        gate = _GATE.match(stmt)
        if not gate or gate.group(1) not in _ARITY:
            raise ValueError(f"cannot read statement {stmt!r}")
        name = gate.group(1)
        qubits = tuple(flat(o) for o in gate.group(3).split(","))
        if len(qubits) != _ARITY[name] or len(set(qubits)) != len(qubits):
            raise ValueError(f"bad operands in {stmt!r}")
        if (name == "rz") != (gate.group(2) is not None):
            raise ValueError(f"unexpected parameter in {stmt!r}")
        control = None
        if condition is not None:
            if name not in CONDITIONED:
                raise ValueError(f"gate {name!r} inside `if ({condition})` is not supported")
            control = flat(condition, bits, "bit")
            if control not in written:
                raise ValueError(f"`if ({condition})` reads a bit that no measurement has written")
        ops.append((name, qubits, control))
    if n_qubits == 0:
        raise ValueError("no qubit declaration found")
    return n_qubits, ops


def rotation_depth(n_qubits: int, ops: list) -> int:
    """Layers that hold a rotation, with the layering rule of the QDK's logical counter. QLX
    reports a T depth and no rotation depth, so this one figure is counted here.

    A classically controlled gate is walked on every outcome and waits for the outcome: a
    measurement gives its bit the layer of the measured qubit, and a conditioned gate brings
    its qubits to the latest layer among them and that bit."""
    layer = [0] * n_qubits
    bit_layer: dict[int, int] = {}
    with_rotation: set[int] = set()
    for name, qubits, bit in ops:
        if name == "measure":
            if bit is not None:
                bit_layer[bit] = layer[qubits[0]]
        elif bit is not None:
            top = max(bit_layer[bit], *(layer[q] for q in qubits))
            for q in qubits:
                layer[q] = top
        elif name in ("t", "tdg"):
            layer[qubits[0]] += 1
        elif name == "rz":
            with_rotation.add(layer[qubits[0]])
            layer[qubits[0]] += 1
        elif name == "ccx":
            top = max(layer[q] for q in qubits) + 1
            for q in qubits:
                layer[q] = top
        elif name in ("cx", "cy", "cz", "swap"):
            top = max(layer[q] for q in qubits)
            for q in qubits:
                layer[q] = top
    return len(with_rotation)


def t_per_rotation(n_rot: int, eps_syn: float) -> float:
    """The source's expected T gates per rotation (estimates/common.py)."""
    return RUS_SLOPE * math.log2(1.0 / math.sqrt(eps_syn / n_rot)) + RUS_OFFSET if n_rot else 0.0


def count(ops: list, name: str) -> int:
    return sum(1 for op in ops if op[0] == name)


def conditioned(op: tuple) -> bool:
    """True for a gate inside an `if`."""
    return op[0] != "measure" and op[2] is not None


def readers(ops: list) -> dict[int, int]:
    """{index of a measurement: index of the last gate that reads its outcome}, for the
    measurements with feed-forward. A condition on a bit that nothing before it in `ops` has
    written raises, so a piece of a circuit that is cut inside a feed-forward cannot be read."""
    last_write: dict[int, int] = {}
    read: dict[int, int] = {}
    for index, op in enumerate(ops):
        if op[0] == "measure":
            if op[2] is not None:
                last_write[op[2]] = index
        elif op[2] is not None:
            if op[2] not in last_write:
                raise ValueError("a conditioned gate reads a bit that no measurement before it has written")
            read[last_write[op[2]]] = index
    return read


def blocks(ops: list) -> int:
    """Runs of consecutive gates under one outcome. Each is one `m.if_` of the kernel."""
    return sum(1 for k, op in enumerate(ops) if conditioned(op)
               and (k == 0 or not conditioned(ops[k - 1]) or ops[k - 1][2] != op[2]))


def classical_control(ops: list) -> dict[str, int]:
    """The feed-forward of a circuit as it goes into `tool_counts`. Empty without any."""
    gates = sum(1 for op in ops if conditioned(op))
    if not gates:
        return {}
    return {"feed_forward_measurement_count": len(readers(ops)), "conditioned_gate_count": gates,
            "conditional_block_count": blocks(ops)}


def kept_measurements(ops: list) -> set[int]:
    """Indices of the measurements that leave their qubit in the circuit: the outcome is read,
    or a later gate acts on the qubit. The kernel holds these as `mpp` and the others as `mz`."""
    read = readers(ops)
    last_use: dict[int, int] = {}
    for index, (_, qubits, _) in enumerate(ops):
        for qubit in qubits:
            last_use[qubit] = index
    return {index for index, op in enumerate(ops) if op[0] == "measure" and (index in read or last_use[op[1][0]] > index)}


# ------------------------------------------------------------------ kernel and device

def make_kernel(n_qubits: int, ops: list, ladder: int | None):
    """The circuit as a `@qlx.logical` kernel. `ladder` None keeps each rotation as one
    rotation (Tier 0). An integer replaces it by that many T gates (Tiers 1 to 3).

    A measurement is the destructive `mz` when nothing follows it on its qubit and nothing
    reads its outcome, as for a final readout. Otherwise it is the non-destructive `mpp` in
    the Z basis. Consecutive gates under one outcome are one `m.if_` with an empty other branch."""
    import qlx
    import qlx.logical

    kept = kept_measurements(ops)

    def gate(m, q, name: str, a: tuple) -> None:
        """One gate on the wires `q`, a list or a dict from qubit index to wire."""
        if name in ONE_QUBIT:
            q[a[0]] = getattr(m, name)(q[a[0]])
        elif name == "cx":
            q[a[0]], q[a[1]] = m.cx(q[a[0]], q[a[1]])
        elif name == "cz":
            q[a[0]], q[a[1]] = m.cz(q[a[0]], q[a[1]])
        elif name == "cy":
            q[a[1]] = m.sdg(q[a[1]])
            q[a[0]], q[a[1]] = m.cx(q[a[0]], q[a[1]])
            q[a[1]] = m.s(q[a[1]])
        elif name == "swap":
            q[a[0]], q[a[1]] = q[a[1]], q[a[0]]
        elif name == "ccx":
            q[a[2]] = m.h(q[a[2]])
            q[a[0]], q[a[1]], q[a[2]] = m.ccz(q[a[0]], q[a[1]], q[a[2]])
            q[a[2]] = m.h(q[a[2]])
        elif name == "rz":
            if ladder is None:
                q[a[0]] = m.rz(q[a[0]], 0.3)     # any angle that is not a multiple of pi/4
            else:
                for _ in range(ladder):
                    q[a[0]] = m.t(q[a[0]])
        else:
            raise ValueError(name)

    @qlx.logical
    def circuit(m):
        q = list(m.alloc(n_qubits, region=m.compute))
        outcome: dict[int, object] = {}
        bit = None
        index = 0
        while index < len(ops):
            name, a, c = ops[index]
            if name == "measure":
                if index in kept:
                    bit = m.mpp([q[a[0]]], "Z")
                else:
                    bit = m.mz(q[a[0]])
                if c is not None:
                    outcome[c] = bit
                index += 1
            elif c is not None:
                stop = index
                while stop < len(ops) and conditioned(ops[stop]) and ops[stop][2] == c:
                    stop += 1
                block = ops[index:stop]
                wires = list(dict.fromkeys(qubit for _, qubits, _ in block for qubit in qubits))

                def then(*taken, block=block, wires=wires):
                    inner = dict(zip(wires, taken))
                    for inner_name, inner_a, _ in block:
                        if inner_name not in CONDITIONED:
                            raise ValueError(inner_name)
                        gate(m, inner, inner_name, inner_a)
                    return tuple(inner[w] for w in wires)

                out = m.if_(outcome[c], then, lambda *taken: taken, operands=tuple(q[w] for w in wires))
                for w, wire in zip(wires, out):
                    q[w] = wire
                index = stop
            else:
                gate(m, q, name, a)
                index += 1
        return bit

    return circuit


def _gf2_inverse(matrix):
    """Inverse of a square matrix over GF(2), by Gauss-Jordan elimination."""
    import numpy as np
    k = matrix.shape[0]
    work = np.concatenate([matrix % 2, np.eye(k, dtype=np.int8)], axis=1)
    for col in range(k):
        pivot = next((row for row in range(col, k) if work[row, col]), None)
        if pivot is None:
            raise ValueError("singular matrix over GF(2)")
        work[[col, pivot]] = work[[pivot, col]]
        for row in range(k):
            if row != col and work[row, col]:
                work[row] ^= work[col]
    return work[:, k:] % 2


def _gf2_nullspace(matrix):
    """A basis of the vectors v with matrix v = 0 over GF(2)."""
    import numpy as np
    work = matrix.copy() % 2
    rows, cols = work.shape
    pivots, rank = [], 0
    for col in range(cols):
        pivot = next((row for row in range(rank, rows) if work[row, col]), None)
        if pivot is None:
            continue
        work[[rank, pivot]] = work[[pivot, rank]]
        for row in range(rows):
            if row != rank and work[row, col]:
                work[row] ^= work[rank]
        pivots.append(col)
        rank += 1
        if rank == rows:
            break
    basis = []
    for free in (c for c in range(cols) if c not in set(pivots)):
        vector = np.zeros(cols, dtype=np.int8)
        vector[free] = 1
        for row, col in enumerate(pivots):
            if work[row, free]:
                vector[col] = 1
        basis.append(vector)
    return basis


def _gf2_logicals(stabilizers, other_checks):
    """Vectors that commute with `other_checks` and are independent modulo `stabilizers`."""
    import numpy as np
    span: list[tuple[int, object]] = []

    def add(vector):
        vector = vector.copy() % 2
        for pivot, row in span:
            if vector[pivot]:
                vector ^= row
        support = np.nonzero(vector)[0]
        if len(support) == 0:
            return None
        span.append((int(support[0]), vector))
        return vector

    for row in stabilizers:
        add(row)
    return [v for v in (add(c) for c in _gf2_nullspace(other_checks)) if v is not None]


def tricycle_matrices(tri: dict):
    """(H_X, H_Z, L_X, L_Z) of a tricycle code as 0/1 matrices, from its polynomials.

    Menon et al., arXiv:2508.10714, Eq. 1: on the group Z_l x Z_m x Z_n with three polynomials
    a, b, c (lists of exponent triples), H_X = [A^T B^T C^T] and H_Z = [[C, 0, A], [0, C, B],
    [B, A, 0]]. The logical operators are paired, L_X L_Z^T = 1. The block length and the
    number of logical qubits must equal the published N and K, or the build stops.
    """
    import numpy as np

    orders = tri["group_orders"]
    size = orders[0] * orders[1] * orders[2]

    def shift(order: int, power: int):
        return np.roll(np.eye(order, dtype=np.int8), power % order, axis=1)

    def binary(monomials):
        total = np.zeros((size, size), dtype=np.int8)
        for i, j, k in monomials:
            total = (total + np.kron(np.kron(shift(orders[0], i), shift(orders[1], j)), shift(orders[2], k))) % 2
        return total

    a, b, c = (binary(tri["polynomials"][key]) for key in ("a", "b", "c"))
    zero = np.zeros((size, size), dtype=np.int8)
    hx = np.concatenate([a.T, b.T, c.T], axis=1)
    hz = np.block([[c, zero, a], [zero, c, b], [b, a, zero]])
    if ((hz @ hx.T) % 2).any():
        raise SystemExit(f"tricycle {tri['name']}: the X and Z checks do not commute")
    lx = np.array(_gf2_logicals(list(hx), hz), dtype=np.int8)
    lz = np.array(_gf2_logicals(list(hz), hx), dtype=np.int8)
    if hx.shape[1] != tri["n"] or len(lx) != tri["k"] or len(lz) != tri["k"]:
        raise SystemExit(f"tricycle {tri['name']}: built [[{hx.shape[1]},{len(lx)}]], expected [[{tri['n']},{tri['k']}]]")
    lz = (_gf2_inverse(((lx @ lz.T) % 2).T) @ lz) % 2
    return hx, hz, lx, lz


_TRICYCLES: dict[str, object] = {}


def tricycle_code(tri: dict):
    """The tricycle code of a scenario as an `@fq.code` with its real checks and logical operators."""
    import numpy as np
    import qlx.fabric as fq

    if tri["name"] not in _TRICYCLES:
        hx, hz, lx, lz = tricycle_matrices(tri)

        def supports(matrix):
            return tuple(tuple(int(q) for q in np.nonzero(row)[0]) for row in matrix)

        cls = type(f"Tricycle_{tri['name'].replace('-', '_')}", (), {
            "distance": min(tri["distance_x"], tri["distance_z"]),
            "block": fq.CSSBlock(data=tri["n"], sx=hx.shape[0], sz=hz.shape[0], lx=supports(lx), lz=supports(lz)),
            "hx": list(supports(hx)), "hz": list(supports(hz)),
        })
        _TRICYCLES[tri["name"]] = fq.code(cls)
    return _TRICYCLES[tri["name"]]


def tricycle_rounds(tri: dict) -> int:
    """Rounds one block needs per accepted batch of CCZ states: the error-correction window plus
    the depth of the transversal CCZ circuit, divided by the acceptance and rounded up."""
    return math.ceil((tri["window_rounds"] + tri["ccz_circuit_depth"]) / tri["acceptance"])


def tricycle_state_error(tri: dict) -> float:
    """Error of one CCZ state: the published logical error per round and logical qubit, times
    the rounds of one attempt and the three logical qubits of a state."""
    return tri["error_per_round_per_logical"] * (tri["window_rounds"] + tri["ccz_circuit_depth"]) * 3


def ccz_production(spec: dict, n_ccz: int, tag: str):
    """(code, production spec of the group, tiles per factory) for the scenario's CCZ factories."""
    import dataclasses
    import qlx.fabric as fq
    from qlx.fabric.codes import Surface
    from qlx.fabric.protocols.ccz_gidney_fowler import ccz_gidney_fowler_factory

    ccz = spec["ccz_factory"]
    if ccz.get("kind", "gidney_fowler") == "gidney_fowler":
        stock = ccz_gidney_fowler_factory(d1=ccz["d1"], d2=ccz["d2"], pipeline_depth=ccz["pipeline_depth"])
        bank = dataclasses.replace(stock, name=f"{stock.name}-bank{n_ccz}-{tag}",
                                   pipeline_depth=max(1, n_ccz) * stock.pipeline_depth)
        return Surface[ccz["d2"]], bank, ccz["tiles"]
    if ccz["kind"] == "tricycle":
        if spec["p_phys"] != ccz["valid_at_p_phys"]:
            raise SystemExit(f"{spec['id']}: the tricycle error is published at p = {ccz['valid_at_p_phys']} only")
        code = tricycle_code(ccz)
        error = tricycle_state_error(ccz)
        bank = fq.ProductionSpec(
            name=f"tricycle-{ccz['name']}-bank{n_ccz}-{tag}", produces=fq.ResourceType.CCZ,
            on_code=code, port_code=code, scratch_blocks=0, cycles_per_attempt=tricycle_rounds(ccz),
            output_error=lambda p, _e=error: _e, acceptance_probability=lambda p: 1.0,
            pipeline_depth=max(1, n_ccz) * ccz["states_per_block"])
        return code, bank, 1
    raise ValueError(f"unknown CCZ factory {ccz['kind']!r}")


def scaling_of(spec: dict):
    """The logical-error scaling law of a scenario, or None for the scheduler's default."""
    from qlx.estimate import Scaling
    law = spec.get("scaling")
    if law is None:
        return None
    if law["kind"] == "threshold":         # A (p / p_threshold)^ceil(d/2), the form of Scaling.surface()
        return Scaling(A=law["A"], B=1.0 / law["p_threshold"], p_threshold=law["p_threshold"])
    raise ValueError(f"unknown scaling law {law['kind']!r}")


_BUILDS = 0


def build_device(n_qubits: int, distance: int, spec: dict, n_ccz: int, n_t: int):
    """A surface-code `@fq.device` for `n_qubits` logical qubits. See the module docstring."""
    import dataclasses
    import qlx.fabric as fq
    from qlx.fabric.codes import Surface
    from qlx.fabric.protocols.distill_15to1 import DISTILL_15TO1_T

    global _BUILDS
    _BUILDS += 1
    tag = f"b{_BUILDS}_d{distance}"          # gadget symbols are global, so every build gets its own
    tf = spec["t_factory"]
    Compute = Surface[distance].default_gadgets()         # extract, h, x, z, cx
    CczCode, ccz_spec, ccz_tiles = ccz_production(spec, n_ccz, tag)
    TCode = Surface[tf["distance"]]
    t_spec = dataclasses.replace(DISTILL_15TO1_T, name=f"{DISTILL_15TO1_T.name}-bank{n_t}-{tag}",
                                 on_code=TCode, port_code=TCode,
                                 pipeline_depth=max(1, n_t) * DISTILL_15TO1_T.pipeline_depth)
    t_tiles = 1 + t_spec.scratch_blocks

    def named(fn, name):
        fn.__name__ = fn.__qualname__ = f"{name}_{tag}"
        return fn

    def transport(name, src):
        return fq.TransportSpec(name=f"{name}-handoff-{tag}", kind=fq.InterconnectKind.JOINT_MEAS,
                                src_code=src, dst_code=Compute, cycles=2,
                                error_per_transfer=lambda p: 2.0 * p)

    ccz_inject_spec = fq.InjectionSpec(name=f"ccz-inject-{tag}", consumes=fq.ResourceType.CCZ, on_code=Compute,
                                       cycles=4, clifford_correction_classes=("I", "CZ"))
    t_inject_spec = fq.InjectionSpec(name=f"t-inject-{tag}", consumes=fq.ResourceType.T, on_code=Compute,
                                     cycles=3, clifford_correction_classes=("I", "S"))

    def ccz_inject(p: fq.Patch[Compute], r: fq.Resource[fq.ResourceType.CCZ]) -> fq.Patch[Compute]:
        fq.tick()
        return p
    ccz_inject = fq.injection_protocol(spec=ccz_inject_spec)(named(ccz_inject, "ccz_inject"))

    def t_inject(p: fq.Patch[Compute], r: fq.Resource[fq.ResourceType.T]) -> fq.Patch[Compute]:
        fq.tick()
        return p
    t_inject = fq.injection_protocol(spec=t_inject_spec)(named(t_inject, "t_inject"))

    # One CCZ state per CCZ, as in QLX's reference device.
    def ccz_gate(a: fq.Patch[Compute], b: fq.Patch[Compute], c: fq.Patch[Compute]
                 ) -> tuple[fq.Patch[Compute], fq.Patch[Compute], fq.Patch[Compute]]:
        r = fq.produce_resource(region=Device.ccz_factory_0, resource="CCZ")
        a = fq.inject(a, r, protocol=ccz_inject)
        b, c = fq.transversal_cx(b, c)
        return a, b, c
    if n_ccz:
        fq.gadget(implements=(Compute, "ccz"))(named(ccz_gate, "ccz"))

    # One T state per T or T-dagger.
    for gate in ("t", "tdg"):
        def t_gate(a: fq.Patch[Compute]) -> fq.Patch[Compute]:
            r = fq.produce_resource(region=Device.t_factory_0, resource="T")
            return fq.inject(a, r, protocol=t_inject)
        fq.gadget(implements=(Compute, gate))(named(t_gate, gate))

    # Cliffords the surface-code library does not register: one round each.
    for gate in ("s", "sdg", "y"):
        def one_round(a: fq.Patch[Compute]) -> fq.Patch[Compute]:
            fq.tick()
            return a
        fq.gadget(implements=(Compute, gate))(named(one_round, gate))

    def cz_gate(a: fq.Patch[Compute], b: fq.Patch[Compute]) -> tuple[fq.Patch[Compute], fq.Patch[Compute]]:
        a, b = fq.transversal_cx(a, b)
        return a, b
    fq.gadget(implements=(Compute, "cz"))(named(cz_gate, "cz"))

    members = {
        "p_phys": spec["p_phys"],
        "cycle_time_ns": float(spec["cycle_time_ns"]),
        "reaction_time_ns": float(spec["reaction_time_ns"]),
        "compute": fq.region(code=Compute, role="compute",
                             floorplan=("checkerboard", [n_qubits, spec["compute_tiles_per_qubit"]]),
                             ports=[0, 1]),
        "decoder": fq.decoder_config(decoder="mwpm", weights="circuit-level"),
    }
    # One region per kind of state (see the module docstring).
    port = 0
    for kind, number, code, produces, tiles in (("ccz", n_ccz, CczCode, ccz_spec, ccz_tiles),
                                                ("t", n_t, TCode, t_spec, t_tiles)):
        if number:
            members[f"{kind}_factory_0"] = fq.region(code=code, role="factory", produces=produces,
                                                     floorplan=("direct", [number * tiles]), ports=[0])
            members[f"{kind}_link_0"] = fq.interconnect(f"{kind}_factory_0", 0, "compute", port,
                                                        transport=transport(kind, code), latency_ns=200.0)
            port += 1
    Device = fq.device(type(f"SurfaceDevice_{tag}", (), members))
    return Device


def split_factories(total: int, ccz_work: float, t_work: float) -> tuple[int, int]:
    """`total` factories shared between CCZ and T in proportion to the factory time each kind
    needs (states times rounds per state of one stock factory), with at least one of every
    kind the circuit needs."""
    if ccz_work == 0:
        return 0, total
    if t_work == 0:
        return total, 0
    n_ccz = min(total - 1, max(1, round(total * ccz_work / (ccz_work + t_work))))
    return n_ccz, total - n_ccz


def rounds_per_state(spec: dict) -> tuple[float, float]:
    """(CCZ, T): rounds one factory needs per state, cycles per attempt over pipeline depth."""
    from qlx.fabric.protocols.ccz_gidney_fowler import ccz_gidney_fowler_factory
    from qlx.fabric.protocols.distill_15to1 import DISTILL_15TO1_T
    ccz = spec["ccz_factory"]
    if ccz.get("kind", "gidney_fowler") == "tricycle":
        ccz_rounds = tricycle_rounds(ccz) / ccz["states_per_block"]
    else:
        stock = ccz_gidney_fowler_factory(d1=ccz["d1"], d2=ccz["d2"], pipeline_depth=ccz["pipeline_depth"])
        ccz_rounds = stock.cycles_per_attempt / stock.pipeline_depth
    return ccz_rounds, DISTILL_15TO1_T.cycles_per_attempt / DISTILL_15TO1_T.pipeline_depth


# ------------------------------------------------------------------ the correction of lost qubits

def required_tasks(ops: list, ladder: int) -> dict[str, int]:
    """{scheduler task: how many the gates of `ops` require} on the device of `build_device`.

    Counted from the circuit alone. A Hadamard, an X and a Z are one task each. A CX, a CZ and a
    controlled Y are one transversal CX. A Toffoli is two Hadamards, one production and one
    injection of a CCZ state, and one transversal CX. A T gate is one production and one
    injection of a T state, and a rotation is `ladder` of them. A measurement that leaves its
    qubit in the circuit is a product measurement, any other a destructive one. S, S-dagger
    and Y are a round marker in their gadgets and have no task, and a swap relabels wires."""
    def n(*names: str) -> int:
        return sum(count(ops, name) for name in names)

    states = n("ccx") + n("t", "tdg") + ladder * n("rz")
    kept = len(kept_measurements(ops))
    return {
        "fabric.h": n("h") + 2 * n("ccx"),
        "fabric.x": n("x"),
        "fabric.z": n("z"),
        "fabric.transversal_cx": n("cx", "cy", "cz", "ccx"),
        "fabric.produce_resource": states,
        "fabric.inject": states,
        "fabric.measure_product": kept,
        "fabric.mz": n("measure") - kept,
    }


def required_gates(n_qubits: int, ops: list) -> dict[str, int]:
    """{name in QLX's static count: how many the circuit has} for the compute region of the
    device of `build_device`. These are the operations the gate term of the failure budget is
    summed over: the preparation and the first syndrome round of every qubit, the Clifford
    tasks and measurements of `required_tasks`, and for a destructive measurement one more
    syndrome round and the release of the qubit."""
    tasks = required_tasks(ops, 0)
    final = tasks["fabric.mz"]
    return {
        "prep_z": n_qubits,
        "measure_syndrome": n_qubits + final,
        "h": tasks["fabric.h"],
        "x": tasks["fabric.x"],
        "z": tasks["fabric.z"],
        "transversal_cx": tasks["fabric.transversal_cx"],
        "measure_product": tasks["fabric.measure_product"],
        "mz": final,
        "dealloc": final,
    }


def gate_term(counts, budget, rate: float, required: dict[str, int], what: str) -> tuple[int, float]:
    """(gates in QLX's static count, the gate term for the gates the circuit has).

    `counts` is QLX's static count of a lowered piece, `budget` the failure budget QLX gives it
    and `rate` the error of one gate at the code distance, which is the idling error of one
    patch and round in QLX's scaling law. Stops unless QLX's own gate term is its count times
    that rate, all of the count is in the compute region, and the count holds no gate that
    `required` does not have and no more of any."""
    held: dict[str, int] = {}
    for region in counts.per_region.values():
        if region.role == "compute":
            for name, number in region.gate_counts.items():
                held[name] = held.get(name, 0) + int(number)
        elif sum(region.gate_counts.values()):
            raise SystemExit(f"{what}: QLX counts gates outside the compute region")
    if any(number > required.get(name, 0) for name, number in held.items()):
        raise SystemExit(f"{what}: QLX's static count holds gates the circuit does not have: {held} against {required}")
    counted = sum(held.values())
    if abs(float(budget.p_gadget) - rate * counted) > 1e-9 * rate * counted:
        raise SystemExit(f"{what}: QLX's gate term is not its gate count times the error of one gate")
    return counted, rate * sum(required.values())


def paired(wanted: list[str], given: list[str]) -> list[int]:
    """Positions in `given` of the values a gadget takes, paired by type.

    `wanted` holds the types of the gadget's arguments and `given` those of the values of the
    call, both in order. Every argument gets the next value of its own type. A value that is
    passed over must be a syndrome record, and every argument must get a value, or this raises.
    The same rule pairs what a gadget returns with the results of the call."""
    picked: list[int] = []
    k = 0
    for kind in wanted:
        while k < len(given) and given[k] != kind:
            if "syndrome" not in given[k]:
                raise ValueError(f"cannot pair a gadget that takes {wanted} with the values {given}")
            k += 1
        if k == len(given):
            raise ValueError(f"cannot pair a gadget that takes {wanted} with the values {given}")
        picked.append(k)
        k += 1
    if any("syndrome" not in kind for kind in given[k:]):
        raise ValueError(f"cannot pair a gadget that takes {wanted} with the values {given}")
    return picked


class _PairedCall:
    """A gadget call with only the operands the gadget takes and the results it returns.
    Everything else is the call itself."""

    def __init__(self, op, operands: list, results: list):
        self._op, self.operands, self.results = op, operands, results

    def __getattr__(self, name):
        return getattr(self._op, name)


def corrected_call(shipped):
    """The scheduler's handling of a gadget call, with the values of the call paired by type
    with the arguments of the gadget (see the module docstring). `shipped` is QLX's own
    handling. It still walks the gadget, on the values this function has paired."""
    def symbol(attribute) -> str:
        return str(attribute).strip('@"')

    def signature(expander, name: str) -> tuple[list[str], list[str]]:
        """(types of the arguments, types of the returned values) of the gadget `name`."""
        known = vars(expander).setdefault("_paired_gadgets", {})
        if name not in known:
            for top in expander.module.body.operations:
                if top.operation.name == "fabric.gadget" and symbol(top.attributes["sym_name"]) == name:
                    break
            else:
                raise SystemExit(f"the scheduler's correction does not find the gadget {name!r}")
            body = top.regions[0].blocks[0]
            last = body.operations[len(body.operations) - 1]
            if last.operation.name != "fabric.return":
                raise SystemExit(f"the scheduler's correction cannot read what the gadget {name!r} returns")
            known[name] = ([str(value.type) for value in body.arguments], [str(value.type) for value in last.operands])
        return known[name]

    def handle(expander, op, mult):
        name = symbol(op.attributes["callee"])
        takes, returns = signature(expander, name)
        operands, results = list(op.operands), list(op.results)
        try:
            ins = paired(takes, [str(value.type) for value in operands])
            outs = paired(returns, [str(value.type) for value in results])
        except ValueError as error:
            raise SystemExit(f"the scheduler's correction at a call of {name!r}: {error}")
        return shipped(expander, _PairedCall(op, [operands[k] for k in ins], [results[k] for k in outs]), mult)

    return handle


@contextmanager
def scheduler_calls(corrected: bool):
    """Inside the block QLX's scheduler handles gadget calls as shipped, or corrected.

    The scheduler's task walker looks its call handling up when it meets a call, so the
    handling is replaced on the walker for the length of the block and put back after it.
    No file of QLX is changed. A QLX whose scheduler has another layout stops the run."""
    import importlib
    try:
        walker = importlib.import_module("qlx.estimate.schedule.tasks")._TaskExpander
        shipped = walker._handle_call
    except (ImportError, AttributeError) as error:
        raise SystemExit(f"the scheduler of this QLX is not the one the correction was written for: {error}")
    if corrected:
        walker._handle_call = corrected_call(shipped)
    try:
        yield
    finally:
        walker._handle_call = shipped


# ------------------------------------------------------------------ scheduling in pieces

def tasks_estimate(ops: list, ladder: int) -> int:
    """Rough number of scheduler tasks of a list of gates. A wrong guess cannot pass
    unnoticed, because the scheduler's truncation warning is an error (see `schedule`)."""
    weight = {"ccx": 6, "rz": 2 * ladder, "t": 2, "tdg": 2, "swap": 0, "cy": 3}
    return sum(3 if conditioned(op) else weight.get(op[0], 1) for op in ops)


def segments(text: str, ops: list, assembly: dict | None) -> list[tuple[list, int]]:
    """[(gates of a step, how often that step occurs)] for a circuit that instance.json states
    to be an assembly of steps, and [(ops, 1)] otherwise.

    `assembly` gives the lines of the header, the number of steps, the lines of one step and
    the lines that follow the last step. Steps that differ only in the angles of their
    rotations are the same step here, because a rotation is scheduled as a T ladder whatever
    its angle. Every step must read only outcomes that it has measured itself, and the steps
    must add up to the circuit, or the run stops."""
    if not assembly:
        return [(ops, 1)]
    lines = text.splitlines()
    head, per, steps = assembly["header_lines"], assembly["lines_per_step"], assembly["steps"]
    if len(lines) != head + steps * per + assembly["epilogue_lines"]:
        raise SystemExit("the circuit does not have the lines that `assembly` in instance.json states")
    bodies = [lines[head + k * per:head + (k + 1) * per] for k in range(steps)]
    if assembly["epilogue_lines"]:
        bodies.append(lines[head + steps * per:])
    merged: dict[tuple, int] = {}
    total: list = []
    for body in bodies:
        part = parse("\n".join(lines[:head] + body) + "\n")[1]
        total += part
        merged[tuple(part)] = merged.get(tuple(part), 0) + 1
    if total != ops:
        raise SystemExit("the steps that `assembly` in instance.json states do not add up to the circuit")
    return [(list(part), times) for part, times in merged.items()]


def pieces(ops: list, ladder: int, max_tasks: int) -> list[tuple[list, int]]:
    """Cut `ops` into consecutive equal pieces of at most about `max_tasks` tasks.

    Returns [(piece, multiplicity)] with identical pieces merged. Among the smallest few
    numbers of pieces that fit, the one with the fewest distinct pieces is taken, so a circuit
    made of repeated steps is scheduled once per distinct step. A cut that would fall between
    a measurement and a gate that reads its outcome moves forward to the first place after
    that gate, so every piece holds its own feed-forward.
    """
    fewest = max(1, math.ceil(tasks_estimate(ops, ladder) / max_tasks))
    inside = [False] * (len(ops) + 1)          # inside[i]: a cut before gate i splits a feed-forward
    for measured, last_reader in readers(ops).items():
        for i in range(measured + 1, last_reader + 1):
            inside[i] = True
    best = None
    for k in range(fewest, fewest + 12):
        size = math.ceil(len(ops) / k)
        bounds = []
        for i in list(range(0, len(ops), size)) + [len(ops)]:
            while inside[i]:
                i += 1
            if not bounds or i > bounds[-1]:
                bounds.append(i)
        cut = [ops[i:j] for i, j in zip(bounds, bounds[1:])]
        merged: dict[tuple, int] = {}
        for piece in cut:
            merged[tuple(piece)] = merged.get(tuple(piece), 0) + 1
        if best is None or len(merged) < len(best):
            best = merged
        if k == 1:
            break
    return [(list(piece), times) for piece, times in best.items()]


def plan(parts: list, ladder: int, max_tasks: int) -> list[tuple[list, int]]:
    """[(piece, how often it is scheduled)] for the steps of `segments`, each cut by `pieces`."""
    return [(piece, times * repeats) for part, repeats in parts for piece, times in pieces(part, ladder, max_tasks)]


def schedule(n_qubits: int, parts: list, ladder: int, distance: int, spec: dict, n_ccz: int, n_t: int) -> dict:
    """Tier 3 on one device: {mode: totals} for QLX as shipped and corrected (`MODES`).

    Sums rounds and the failure budget over the pieces of `plan`. A piece is lowered once and
    scheduled in both modes. `tasks` of the totals holds the tasks of `required_tasks` that the
    schedule has, and `required` how many the gates require. A corrected schedule that does not
    hold exactly the required tasks stops the run. `gates` holds the gates the gate term is
    summed over: QLX's static count as shipped, the gates of the circuit when corrected."""
    import qlx.estimate as est
    import qlx.logical
    from qlx.estimate import Scaling

    device = build_device(n_qubits, distance, spec, n_ccz, n_t)
    law = scaling_of(spec)
    rate = (law or Scaling.surface()).idle_error_per_round(distance, spec["p_phys"])
    terms = ("p_gadget", "p_idle", "p_factory", "p_decoder_stall", "p_transfer")
    totals = {mode: {"rounds": 0, **{term: 0.0 for term in terms}, "active_volume": 0.0, "pieces": 0,
                     "distinct_pieces": 0, "tasks": {}, "required": {}, "gates": 0} for mode in MODES}
    for piece, times in plan(parts, ladder, spec["max_tasks_per_piece"]):
        lowered = qlx.logical.lower(make_kernel(n_qubits, piece, ladder), device)
        required = required_tasks(piece, ladder)
        gates = required_gates(n_qubits, piece)
        static = est.count(lowered.module)
        for mode in MODES:
            total = totals[mode]
            with warnings.catch_warnings(), scheduler_calls(corrected=mode == "corrected"):
                warnings.simplefilter("error", RuntimeWarning)      # "task count exceeded ...; truncating"
                estimate, diagram = est.schedule(lowered.module) if law is None else est.schedule(lowered.module, scaling=law)
            names = [entry.op_name for entry in diagram.entries]
            if len(names) >= SCHEDULER_LIMIT:
                raise SystemExit(f"{spec['id']}: a piece reached the scheduler's {SCHEDULER_LIMIT} task limit")
            held = {task: names.count(task) for task in required}
            if mode == "corrected" and held != required:
                off = ", ".join(f"{task} {held[task]} of {number}" for task, number in required.items() if held[task] != number)
                raise SystemExit(f"{spec['id']}: the corrected schedule of a piece does not hold the tasks its gates require: {off}")
            for task, number in required.items():
                total["tasks"][task] = total["tasks"].get(task, 0) + times * held[task]
                total["required"][task] = total["required"].get(task, 0) + times * number
            budget = estimate.failure_budget
            counted, corrected_term = gate_term(static, budget, rate, gates, spec["id"])
            total["rounds"] += times * int(diagram.total_rounds)
            for term in terms:
                total[term] += times * float(getattr(budget, term))
            if mode == "corrected":
                total["p_gadget"] += times * (corrected_term - float(budget.p_gadget))
            total["gates"] += times * (sum(gates.values()) if mode == "corrected" else counted)
            total["active_volume"] += times * float(estimate.active_volume or 0.0)
            total["pieces"] += times
            total["distinct_pieces"] += 1
            if abs(estimate.wallclock_ns - diagram.total_rounds * spec["cycle_time_ns"]) > 1e-6 * estimate.wallclock_ns:
                raise SystemExit(f"{spec['id']}: wall time is not rounds times the cycle time")
            regions = estimate.per_region
            total["physical_qubits"] = int(estimate.physical_qubits_peak)
            total["compute_qubits"] = sum(int(r.physical_qubits) for r in regions.values() if r.role == "compute")
            total["factory_qubits"] = sum(int(r.physical_qubits) for r in regions.values() if r.role == "factory")
    for total in totals.values():
        total["failure"] = sum(total[term] for term in terms)
    return totals


def physical(n_qubits: int, ops: list, ladder: int, spec: dict, parts: list | None = None) -> dict:
    """One scenario: the smallest listed compute distance that meets the failure budget.
    `parts` is the circuit as `segments` gives it, the whole circuit as one part by default.

    A schedule of a large circuit takes minutes, so not every distance is scheduled. The
    circuit is scheduled at the first listed distance. The failure probability at the other
    distances is extrapolated with QLX's surface-code scaling law, which multiplies the
    gate and idling terms by a fixed factor per step in distance and leaves the factory and
    transfer terms alone. The first distance that the extrapolation passes is then
    scheduled, and it must meet the budget and agree with the extrapolation to 1%. The
    distance below it is scheduled as well when the extrapolation puts it within 25% of the
    budget. The rounds of the schedule must not depend on the distance.

    The distance is selected for the corrected schedules, and the scenario holds their figures.
    The same selection is then made for QLX as shipped, from the schedules of the same run,
    and goes into `tool_counts` and the `synthesis` sentence. Should it stop, the sentence
    gives the line it stopped with.
    """
    from qlx.estimate import Scaling

    ccz_states = count(ops, "ccx")
    t_states = count(ops, "t") + count(ops, "tdg") + ladder * count(ops, "rz")
    ccz_rounds, t_rounds = rounds_per_state(spec)
    n_ccz, n_t = split_factories(spec["factories"], ccz_states * ccz_rounds, t_states * t_rounds)
    distances = spec["distances"]
    scaling = scaling_of(spec) or Scaling.surface()     # the latter is the default of qlx.estimate.schedule
    scheduled: dict[int, dict] = {}
    parts = [(ops, 1)] if parts is None else parts

    def at(distance: int) -> dict:
        if distance not in scheduled:
            scheduled[distance] = schedule(n_qubits, parts, ladder, distance, spec, n_ccz, n_t)
            for mode, found in scheduled[distance].items():
                print(spec["id"], "d =", distance, mode, "failure", f"{found['failure']:.4g}", "rounds", found["rounds"],
                      "tasks", sum(found["tasks"].values()), "of", sum(found["required"].values()), flush=True)
        return scheduled[distance]

    def select(mode: str) -> tuple[int, dict]:
        """(distance, totals) of the smallest listed distance that meets the budget in `mode`."""
        seen: dict[int, dict] = {}

        def get(distance: int) -> dict:
            seen[distance] = at(distance)[mode]
            return seen[distance]

        first = get(distances[0])
        fixed = first["p_factory"] + first["p_transfer"]
        shrinking = first["failure"] - fixed
        if fixed > spec["max_error"]:
            raise SystemExit(f"{spec['id']}: the factories alone exceed the failure budget")

        def extrapolated(distance: int) -> float:
            ratio = scaling.idle_error_per_round(distance, spec["p_phys"]) / scaling.idle_error_per_round(distances[0], spec["p_phys"])
            return fixed + shrinking * ratio

        passing = [k for k, d in enumerate(distances) if extrapolated(d) <= spec["max_error"]]
        if not passing:
            raise SystemExit(f"{spec['id']}: no distance in {distances} meets the failure budget")
        k = passing[0]
        while get(distances[k])["failure"] > spec["max_error"]:         # the extrapolation was too low: step up
            k += 1
            if k == len(distances):
                raise SystemExit(f"{spec['id']}: no distance in {distances} meets the failure budget")
        while k > 0 and (distances[k - 1] in seen or extrapolated(distances[k - 1]) <= 1.25 * spec["max_error"]):
            if get(distances[k - 1])["failure"] > spec["max_error"]:
                break
            k -= 1                                                       # the distance below passes as well: step down
        found = get(distances[k])
        for d, other in seen.items():
            if other["rounds"] != found["rounds"]:
                raise SystemExit(f"{spec['id']}: the schedule depends on the distance")
            if abs(other["failure"] - extrapolated(d)) > 0.01 * other["failure"]:
                raise SystemExit(f"{spec['id']}: the extrapolated failure probability is off at distance {d}")
        if found["physical_qubits"] != found["compute_qubits"] + found["factory_qubits"]:
            raise SystemExit(f"{spec['id']}: regions do not add up to the device")
        return distances[k], found

    distance, found = select("corrected")
    if found["tasks"] != found["required"]:
        raise SystemExit(f"{spec['id']}: the corrected schedule does not hold the tasks the circuit requires")
    required = sum(found["required"].values())
    states = ccz_states + t_states
    if found["required"]["fabric.inject"] != states or found["required"]["fabric.produce_resource"] != states:
        raise SystemExit(f"{spec['id']}: the pieces do not add up to the states of the circuit")
    try:
        shipped_distance, shipped = select("as_shipped")
        stop = None
    except SystemExit as error:
        shipped_distance, shipped, stop = None, scheduled[distances[0]]["as_shipped"], str(error)

    ccz, tf = spec["ccz_factory"], spec["t_factory"]
    factories = ", ".join(part for part in (f"{n_ccz}×CCZ" if n_ccz else "", f"{n_t}×T" if n_t else "") if part)
    if ccz.get("kind", "gidney_fowler") == "tricycle":
        ccz_design = (f"post-selected tricycle [[{ccz['n']},{ccz['k']}]] CCZ blocks, {ccz['states_per_block']} states "
                      f"per accepted batch of {tricycle_rounds(ccz)} rounds")
    else:
        ccz_design = f"catalysed CCZ factories at distances {ccz['d1']} and {ccz['d2']}"
    cut = "" if found["pieces"] == 1 else f", scheduled in {found['pieces']} consecutive pieces"
    if len(parts) > 1 or parts[0][1] > 1:
        cut += f" cut at the step boundaries, {found['distinct_pieces']} of them distinct"
    control = classical_control(ops)
    if control:
        cut += (f". The {control['feed_forward_measurement_count']} measurements with feed-forward are non-destructive "
                f"Z measurements. The {control['conditioned_gate_count']} classically controlled Clifford gates are "
                f"scheduled on every outcome, in {control['conditional_block_count']} blocks, with no wait for the "
                "outcome and no reaction time")
    cut += (". QLX ran with the correction of this script for the qubits its scheduler and its gate count lose after "
            "a gadget on two or three qubits. The values of a gadget call are paired with the arguments of the gadget "
            f"by type, and the schedule holds all {required} tasks that the gates and measurements of the circuit "
            f"require, {states} injections of a T or CCZ state among them. The gate term of the failure budget is "
            f"summed over all {found['gates']} gates, preparations and measurements of the circuit. As shipped, "
            f"the scheduler holds {sum(shipped['tasks'].values())} of the tasks and "
            f"{shipped['tasks']['fabric.inject']} of the injections, the gate count holds {shipped['gates']} gates, ")
    if stop is None:
        cut += (f"and the script then selects distance {shipped_distance} with {shipped['physical_qubits']} physical "
                f"qubits, {shipped['rounds']} code cycles and a failure probability of {shipped['failure']:.3g}")
    else:
        cut += f"and the script then stops with the line: {stop}"
    counts = {
        **control,
        "magic_state_count": states,
        "required_tasks": required,
        "scheduled_tasks": sum(found["tasks"].values()),
        "scheduled_state_productions": found["tasks"]["fabric.produce_resource"],
        "scheduled_state_injections": found["tasks"]["fabric.inject"],
        "scheduled_product_measurements": found["tasks"]["fabric.measure_product"],
        "code_cycles": found["rounds"],
        "gate_term_gates": found["gates"],
        "as_shipped_scheduled_tasks": sum(shipped["tasks"].values()),
        "as_shipped_gate_term_gates": shipped["gates"],
        "as_shipped_scheduled_state_productions": shipped["tasks"]["fabric.produce_resource"],
        "as_shipped_scheduled_state_injections": shipped["tasks"]["fabric.inject"],
        "as_shipped_scheduled_product_measurements": shipped["tasks"]["fabric.measure_product"],
    }
    if stop is None:
        counts.update({
            "as_shipped_code_distance": shipped_distance,
            "as_shipped_physical_qubits": shipped["physical_qubits"],
            "as_shipped_code_cycles": shipped["rounds"],
            "as_shipped_runtime_seconds": shipped["rounds"] * spec["cycle_time_ns"] / 1e9,
            "as_shipped_achieved_error": shipped["failure"],
        })
    return {
        "scenario_id": spec["id"],
        "architecture": {
            "physical_error_rate": spec["p_phys"],
            "gate_time_ns": spec["gate_time_ns"],
            "measurement_time_ns": spec["measurement_time_ns"],
            "reaction_time_ns": spec["reaction_time_ns"],
            "platform": spec["platform"],
        },
        "code": {
            "family": "surface",
            "distance": distance,
            "distance_source": "selected_by_tool",
            "cycle_time_ns": spec["cycle_time_ns"],
        },
        "factories": factories,
        "synthesis": (f"repeat-until-success T ladders of {ladder} T gates per rotation; "
                      f"{ccz_design}; "
                      f"15-to-1 T factories at distance {tf['distance']}; QLX Tier 3 schedule{cut}"),
        "physical_qubits": found["physical_qubits"],
        "compute_qubits": found["compute_qubits"],
        "factory_qubits": found["factory_qubits"],
        "memory_qubits": 0,
        "runtime_seconds": found["rounds"] * spec["cycle_time_ns"] / 1e9,
        "error_budget": spec["max_error"],
        "achieved_error": found["failure"],
        "logical_qubits": n_qubits * spec["compute_tiles_per_qubit"],
        "t_states_per_rotation": ladder,
        "tool_counts": counts,
    }


# ------------------------------------------------------------------ main

def main() -> None:
    import qlx
    import qlx.logical

    instance = json.loads((HERE / "instance.json").read_text(encoding="utf-8"))
    scenarios = json.loads((HERE / "scenarios.json").read_text(encoding="utf-8"))
    circuit = HERE / instance["circuit_file"]
    digest = hashlib.sha256(circuit.read_bytes()).hexdigest()
    if digest != instance["circuit_sha256"]:
        raise SystemExit(f"{circuit.name} does not match the sha256 in instance.json")
    text = circuit.read_text(encoding="utf-8")
    n_qubits, ops = parse(text)
    parts = segments(text, ops, instance.get("assembly"))
    eps_syn = float(instance["eps_syn"])
    n_rot = count(ops, "rz")
    per_rotation = t_per_rotation(n_rot, eps_syn)
    ladder = math.ceil(per_rotation)

    # Tier 0, without a device.
    machine = qlx.logical.AbstractMachine.from_contract(
        [qlx.logical.RegionSpec("compute", "compute", code="surface", capacity=n_qubits)])
    profile = qlx.logical.logical_profile_k(make_kernel(n_qubits, ops, None), machine)
    laddered = qlx.logical.logical_profile_k(make_kernel(n_qubits, ops, ladder), machine)
    if laddered.rotation_count != 0 or laddered.ccz_count != profile.ccz_count \
            or laddered.t_count != profile.t_count + ladder * profile.rotation_count:
        raise SystemExit("the T-ladder kernel does not hold the counts of the rotation kernel")
    toffoli = int(profile.ccz_count)

    results = {
        "schema_version": "1.0",
        "claim_id": instance["claim_id"],
        "reproduction_id": instance["reproduction_id"],
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "producer": {"entrypoint": "reproduce.py"},
        "tooling": {
            "python": platform.python_version(),
            "packages": {name: metadata.version(name) for name in PINNED},
            "container": {
                "tool": "qlx",
                "tool_version": f"{qlx.__version__}, {CORRECTION}",
                "image": os.environ.get("QLX_IMAGE", "not recorded"),
                "image_id": os.environ.get("QLX_IMAGE_ID", "not recorded"),
            },
        },
        "inputs": {
            "kind": "openqasm_circuit",
            "file": circuit.name,
            "sha256": digest,
            "source_repository": instance["source_repository"],
            "source_path": instance["source_path"],
            "parameters": instance["parameters"],
        },
        "logical": {
            "walk_steps": int(instance["walk_steps"]),
            "num_qubits": int(profile.logical_qubits_peak),
            "t_count": int(profile.t_count),
            "rotation_count": int(profile.rotation_count),
            "rotation_depth": rotation_depth(n_qubits, ops),
            "ccz_count": toffoli,
            "ccix_count": 0,
            "measurement_count": int(profile.measurement_count),
            "toffoli_count": toffoli,
        },
        "derived": {
            "hard_operations": round(T_PER_AND * toffoli + profile.t_count + profile.rotation_count * per_rotation),
            "hard_operations_convention": (
                "4 T per Toffoli (AND gate) + explicit T gates + (1.15 log2(1/eps_rot) + 9.2) T per rotation, "
                "eps_rot = sqrt(eps_syn / rotation_count), applied to QLX's Tier 0 counts"),
            "eps_syn": eps_syn,
        },
        "physical": [physical(n_qubits, ops, ladder, spec, parts) for spec in scenarios],
    }
    (HERE / "results.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(results["logical"], indent=2))
    for item in results["physical"]:
        print(item["scenario_id"], item["physical_qubits"], item["runtime_seconds"],
              "d =", item["code"]["distance"], item["factories"])


if __name__ == "__main__":
    main()
