"""OpenQASM 3 text -> the logical counts QAC records (schemas/results.schema.json, `logical`).

Standard library only. This is a second reading of the circuit files, independent of the
generators under circuits/ and of the QDK. The reproductions take their numbers from the QDK;
tests compare the two, so a disagreement shows up as a failing test and not as a silent choice.

The circuits use one gate set (circuits/README.md): Clifford gates, `t`/`tdg`, `ccx`, `rz`
with an angle that is not a multiple of pi/4, and `measure`. The circuits of Chs. 3 and 8 erase
an AND or a controlled-phase ancilla by measurement, so they also hold classically controlled
Clifford gates, in two forms:

    m = measure t;     if (m) { cz a, b; x t; }                   one block, several gates
    c[0] = measure t;  if (c[0]) { cz a, b; }  if (c[0]) { x t; }   one gate per block

Any other statement raises, so a new gate cannot be miscounted. That includes an `else`, a
nested `if`, a condition that is not one declared bit, a condition on a bit that no earlier
measurement has written, and a conditioned gate that is not a Clifford gate.

Mapping to QAC's names (`logical_counts`):
    num_qubits         declared qubits
    t_count            t + tdg
    rotation_count     rz
    ccz_count          ccx (the QDK counts a Toffoli as a CCZ; ccix_count is zero)
    toffoli_count      ccz_count + ccix_count
    measurement_count  measure statements, mid-circuit and final
    rotation_depth     layers that hold at least one rotation, with the QDK's layering rule
                       (see `rotation_depth`)

QAC's `logical` block allows these fields and no other, and the committed results of the
records fix its keys. The counts of classical control are thus their own block
(`classical_control_counts`):
    feed_forward_measurement_count   measurements whose outcome a later condition reads
    conditioned_gate_count           gates inside an `if`. All are Clifford gates, so none
                                     enters t_count, rotation_count or ccz_count
"""

from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Iterator

CLIFFORD_1Q = frozenset({"x", "y", "z", "h", "s", "sdg"})
CLIFFORD_2Q = frozenset({"cx", "cy", "cz", "swap"})
T_GATES = frozenset({"t", "tdg"})

_DECL = re.compile(r"^(qubit|bit)(?:\[(\d+)\])?\s+([A-Za-z_]\w*)$")
_GATE = re.compile(r"^([a-z]+)\s*(?:\(([^)]*)\))?\s+(.+)$")
_MEASURE = re.compile(r"^(?:([A-Za-z_]\w*(?:\[\d+\])?)\s*=\s*)?measure\s+(.+)$")
_OPERAND = re.compile(r"^([A-Za-z_]\w*)(?:\[(\d+)\])?$")
# One `if (bit) { gates }` block, or one statement up to its semicolon.
_CHUNK = re.compile(r"\s*(?:if\s*\(([^(){};]*)\)\s*\{([^{}]*)\}|([^;{}]*);)")


@dataclass(frozen=True)
class Op:
    """One statement of the circuit: a gate or a measurement on flat qubit indices."""
    name: str
    qubits: tuple[int, ...]
    param: str | None = None      # the angle expression of an rz, as written
    bit: int | None = None        # a measurement: the flat index of the classical bit it writes
    condition: int | None = None  # a gate inside `if (bit) { }`: the flat index of that bit


def sha256(path: str | Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def _statements(text: str) -> Iterator[tuple[str | None, str]]:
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


def parse(text: str) -> tuple[int, list[Op]]:
    """Return (declared qubits, operations in file order)."""
    registers: dict[str, tuple[int, int]] = {}     # name -> (offset, size)
    bits: dict[str, tuple[int, int]] = {}
    n_qubits = n_bits = 0
    written: set[int] = set()                      # classical bits a measurement has written
    ops: list[Op] = []

    def flat(operand: str, table: dict[str, tuple[int, int]] | None = None, kind: str = "qubit") -> int:
        table = registers if table is None else table
        m = _OPERAND.match(operand.strip())
        if not m or m.group(1) not in table:
            raise ValueError(f"unknown {kind} operand {operand!r}")
        offset, size = table[m.group(1)]
        index = int(m.group(2)) if m.group(2) is not None else 0
        if m.group(2) is None and size != 1:
            raise ValueError(f"whole-register operand {operand!r} is not supported")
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
            ops.append(Op("measure", (flat(meas.group(2)),), bit=bit))
            continue
        gate = _GATE.match(stmt)
        if not gate:
            raise ValueError(f"cannot read statement {stmt!r}")
        name, param, operands = gate.group(1), gate.group(2), gate.group(3)
        arity = {"ccx": 3, "rz": 1}.get(name) or (1 if name in CLIFFORD_1Q | T_GATES else
                                                 2 if name in CLIFFORD_2Q else None)
        if arity is None:
            raise ValueError(f"gate {name!r} is outside the circuits' gate set")
        qubits = tuple(flat(o) for o in operands.split(","))
        if len(qubits) != arity or len(set(qubits)) != arity:
            raise ValueError(f"bad operands in {stmt!r}")
        if (name == "rz") != (param is not None):
            raise ValueError(f"unexpected parameter in {stmt!r}")
        control = None
        if condition is not None:
            if name not in CLIFFORD_1Q | CLIFFORD_2Q:
                raise ValueError(f"gate {name!r} inside `if ({condition})`: only Clifford gates may be conditioned")
            control = flat(condition, bits, "bit")
            if control not in written:
                raise ValueError(f"`if ({condition})` reads a bit that no measurement has written")
        ops.append(Op(name, qubits, param, condition=control))
    if n_qubits == 0:
        raise ValueError("no qubit declaration found")
    return n_qubits, ops


def rotation_depth(n_qubits: int, ops: list[Op]) -> int:
    """Rotation depth under the layering rule of the QDK's logical counter.

    Every qubit carries a layer index. A T gate or a rotation takes the next layer of its
    qubit. A Toffoli takes the next layer common to its three qubits. A two-qubit Clifford
    gate brings its qubits to their common latest layer, and single-qubit Cliffords and
    measurements are free. The depth is the number of layers that hold at least one rotation.

    A classically controlled gate is walked as if its condition holds, on every outcome. It
    also waits for the outcome: a measurement gives its bit the layer of the measured qubit,
    and a conditioned gate brings its qubits to the latest layer among them and that bit. The
    measurement and the classical feed-forward take no layer of their own. The depth walkers
    of the two circuit directories make the same choice.

    The QDK's counter does not make a conditioned gate wait for the measured bit. On the two
    Ch. 8 files its rotation depth is thus lower (1,156 against 1,215 and 939 against 986,
    qdk 1.33.1). The outcome it draws for a measurement does not change that depth. The counts
    do not depend on the outcomes either, because only Clifford gates are conditioned.
    """
    layer = [0] * n_qubits
    bit_layer: dict[int, int] = {}
    has_rotation: set[int] = set()
    for op in ops:
        if op.condition is not None:
            top = max(bit_layer[op.condition], *(layer[q] for q in op.qubits))
            for q in op.qubits:
                layer[q] = top
        elif op.name == "measure":
            if op.bit is not None:
                bit_layer[op.bit] = layer[op.qubits[0]]
        elif op.name in T_GATES:
            layer[op.qubits[0]] += 1
        elif op.name == "rz":
            q = op.qubits[0]
            has_rotation.add(layer[q])
            layer[q] += 1
        elif op.name == "ccx":
            top = max(layer[q] for q in op.qubits) + 1
            for q in op.qubits:
                layer[q] = top
        elif op.name in CLIFFORD_2Q:
            top = max(layer[q] for q in op.qubits)
            for q in op.qubits:
                layer[q] = top
    return len(has_rotation)


def _logical(n_qubits: int, ops: list[Op], walk_steps: int) -> dict[str, int]:
    names = [op.name for op in ops]
    ccz = names.count("ccx")
    return {
        "walk_steps": int(walk_steps),
        "num_qubits": n_qubits,
        "t_count": sum(names.count(g) for g in T_GATES),
        "rotation_count": names.count("rz"),
        "rotation_depth": rotation_depth(n_qubits, ops),
        "ccz_count": ccz,
        "ccix_count": 0,
        "measurement_count": names.count("measure"),
        "toffoli_count": ccz,
    }


def _classical_control(ops: list[Op]) -> dict[str, int]:
    last_write: dict[int, int] = {}       # classical bit -> index of the measurement that last wrote it
    read: set[int] = set()                # measurements whose outcome a condition has read
    for index, op in enumerate(ops):
        if op.name == "measure" and op.bit is not None:
            last_write[op.bit] = index
        elif op.condition is not None:
            read.add(last_write[op.condition])
    return {
        "feed_forward_measurement_count": len(read),
        "conditioned_gate_count": sum(op.condition is not None for op in ops),
    }


def logical_counts(text: str, walk_steps: int) -> dict[str, int]:
    """The `logical` block of a QAC results.json for one circuit file."""
    n_qubits, ops = parse(text)
    return _logical(n_qubits, ops, walk_steps)


def classical_control_counts(text: str) -> dict[str, int]:
    """Measurements with feed-forward and classically controlled gates of one circuit file.

    Both are zero for a unitary gate list with a final readout.
    """
    return _classical_control(parse(text)[1])


def logical_counts_file(path: str | Path, walk_steps: int) -> dict[str, int]:
    return logical_counts(Path(path).read_text(encoding="utf-8"), walk_steps)


def classical_control_counts_file(path: str | Path) -> dict[str, int]:
    return classical_control_counts(Path(path).read_text(encoding="utf-8"))
