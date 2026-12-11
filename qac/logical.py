"""OpenQASM 3 text -> the logical counts QAC records (schemas/results.schema.json, `logical`).

Standard library only. This is a second reading of the circuit files, independent of the
generators under circuits/ and of the QDK. The reproductions take their numbers from the QDK;
tests compare the two, so a disagreement shows up as a failing test and not as a silent choice.

The circuits use one gate set (circuits/README.md): Clifford gates, `t`/`tdg`, `ccx`, `rz`
with an angle that is not a multiple of pi/4, and at most one `measure`. Any other statement
raises, so a new gate cannot be miscounted.

Mapping to QAC's names:
    num_qubits         declared qubits
    t_count            t + tdg
    rotation_count     rz
    ccz_count          ccx (the QDK counts a Toffoli as a CCZ; ccix_count is zero)
    toffoli_count      ccz_count + ccix_count
    measurement_count  measure statements
    rotation_depth     layers that hold at least one rotation, with the QDK's layering rule
                       (see `rotation_depth`)
"""

from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Iterator

CLIFFORD_1Q = frozenset({"x", "y", "z", "h", "s", "sdg"})
CLIFFORD_2Q = frozenset({"cx", "cz", "swap"})
T_GATES = frozenset({"t", "tdg"})

_DECL = re.compile(r"^(qubit|bit)(?:\[(\d+)\])?\s+([A-Za-z_]\w*)$")
_GATE = re.compile(r"^([a-z]+)\s*(?:\(([^)]*)\))?\s+(.+)$")
_MEASURE = re.compile(r"^(?:[A-Za-z_]\w*(?:\[\d+\])?\s*=\s*)?measure\s+(.+)$")
_OPERAND = re.compile(r"^([A-Za-z_]\w*)(?:\[(\d+)\])?$")


@dataclass(frozen=True)
class Op:
    """One statement of the circuit: a gate or a measurement on flat qubit indices."""
    name: str
    qubits: tuple[int, ...]
    param: str | None = None      # the angle expression of an rz, as written


def sha256(path: str | Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def _statements(text: str) -> Iterator[str]:
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    for line in text.splitlines():
        for stmt in line.split("//", 1)[0].split(";"):
            stmt = stmt.strip()
            if stmt:
                yield stmt


def parse(text: str) -> tuple[int, list[Op]]:
    """Return (declared qubits, operations in file order)."""
    registers: dict[str, tuple[int, int]] = {}     # name -> (offset, size)
    n_qubits = 0
    ops: list[Op] = []

    def flat(operand: str) -> int:
        m = _OPERAND.match(operand.strip())
        if not m or m.group(1) not in registers:
            raise ValueError(f"unknown qubit operand {operand!r}")
        offset, size = registers[m.group(1)]
        index = int(m.group(2)) if m.group(2) is not None else 0
        if m.group(2) is None and size != 1:
            raise ValueError(f"whole-register operand {operand!r} is not supported")
        if index >= size:
            raise ValueError(f"index out of range in {operand!r}")
        return offset + index

    for stmt in _statements(text):
        if stmt.startswith("OPENQASM") or stmt.startswith("include"):
            continue
        decl = _DECL.match(stmt)
        if decl:
            kind, size, name = decl.group(1), int(decl.group(2) or 1), decl.group(3)
            if kind == "qubit":
                registers[name] = (n_qubits, size)
                n_qubits += size
            continue
        meas = _MEASURE.match(stmt)
        if meas:
            ops.append(Op("measure", (flat(meas.group(1)),)))
            continue
        gate = _GATE.match(stmt)
        if not gate:
            raise ValueError(f"cannot read statement {stmt!r}")
        name, param, operands = gate.group(1), gate.group(2), gate.group(3)
        qubits = tuple(flat(o) for o in operands.split(","))
        arity = {"ccx": 3, "rz": 1}.get(name) or (1 if name in CLIFFORD_1Q | T_GATES else
                                                 2 if name in CLIFFORD_2Q else None)
        if arity is None:
            raise ValueError(f"gate {name!r} is outside the circuits' gate set")
        if len(qubits) != arity or len(set(qubits)) != arity:
            raise ValueError(f"bad operands in {stmt!r}")
        if (name == "rz") != (param is not None):
            raise ValueError(f"unexpected parameter in {stmt!r}")
        ops.append(Op(name, qubits, param))
    if n_qubits == 0:
        raise ValueError("no qubit declaration found")
    return n_qubits, ops


def rotation_depth(n_qubits: int, ops: list[Op]) -> int:
    """Rotation depth under the layering rule of the QDK's logical counter.

    Every qubit carries a layer index. A T gate or a rotation takes the next layer of its
    qubit. A Toffoli takes the next layer common to its three qubits. A two-qubit Clifford
    gate brings its qubits to their common latest layer, and single-qubit Cliffords and
    measurements are free. The depth is the number of layers that hold at least one rotation.
    """
    layer = [0] * n_qubits
    has_rotation: set[int] = set()
    for op in ops:
        if op.name in T_GATES:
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


def logical_counts(text: str, walk_steps: int) -> dict[str, int]:
    """The `logical` block of a QAC results.json for one circuit file."""
    n_qubits, ops = parse(text)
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


def logical_counts_file(path: str | Path, walk_steps: int) -> dict[str, int]:
    return logical_counts(Path(path).read_text(encoding="utf-8"), walk_steps)
