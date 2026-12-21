"""ASAP layer counts of an OpenQASM 3 circuit file, read with qac/logical.py.

Each qubit (and each classical bit) carries a ready time. A gate starts when all its qubits (and the bit its
condition reads) are ready, and its qubits are ready again after its weight: w_and for a ccx, w_t for t and tdg,
w_rot for rz, w_meas for a measurement (the bit is then ready too), 0 for every Clifford gate. Gates are taken
in file order, so two non-Clifford gates share a layer only if they act on disjoint qubits.
  and_depth        w_and = 1, everything else 0: AND layers (D_T in AND units, the models' T / 7 layers)
  meas_layers      w_meas = 1, everything else 0: measurement layers on the longest path (D_M)
  reaction_depth   w_and = w_meas = 1 (D_R = AND and measurement layers on one path)
Also: ANDs (ccx computes), erasing ccx are not distinguished here (a unitary file's second ccx counts as an AND
layer), measurements, and peak live qubits (a qubit is live from its first to its last use).
"""
from __future__ import annotations

import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

from qac.logical import parse  # noqa: E402


def walk(ops, n: int, w_and=1.0, w_meas=0.0, w_t=0.0, w_rot=0.0) -> float:
    ready = [0.0] * n
    bit_ready: dict[int, float] = {}
    depth = 0.0
    for op in ops:
        start = max(ready[q] for q in op.qubits)
        if op.condition is not None:
            start = max(start, bit_ready.get(op.condition, 0.0))
        w = {"ccx": w_and, "measure": w_meas, "t": w_t, "tdg": w_t, "rz": w_rot}.get(op.name, 0.0)
        end = start + w
        for q in op.qubits:
            ready[q] = end
        if op.name == "measure" and op.bit is not None:
            bit_ready[op.bit] = end
        depth = max(depth, end)
    return depth


def peak_live(ops, n: int, held=()) -> int:
    """Peak of qubits live at once: the `held` qubits (group and output registers) throughout, every other qubit
    from its first to its last use."""
    held = set(held)
    first, last = {}, {}
    for i, op in enumerate(ops):
        for q in op.qubits:
            if q in held:
                continue
            first.setdefault(q, i)
            last[q] = i
    ev = sorted([(i, 1) for i in first.values()] + [(i + 0.5, -1) for i in last.values()])
    live = peak = 0
    for _, d in ev:
        live += d
        peak = max(peak, live)
    return peak + len(held)


def counts(text: str, held=()) -> dict:
    n, ops = parse(text)
    return {"n_qubits": n, "peak_live": peak_live(ops, n, held),
            "ccx": sum(o.name == "ccx" for o in ops), "measure": sum(o.name == "measure" for o in ops),
            "and_depth": walk(ops, n, 1, 0), "meas_layers": walk(ops, n, 0, 1),
            "reaction_depth": walk(ops, n, 1, 1)}
