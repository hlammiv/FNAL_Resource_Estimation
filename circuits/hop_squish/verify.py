"""Classical bit simulation of a squish circuit file, on every element of the group.

A squish is a classical reversible map |g>|0> -> |g>|f(g)> with clean scratch. Its OpenQASM 3 text is read with
qac/logical.py (shares no code with any generator), and only x, cx, ccx, swap, h, z, cz, measure and conditioned
Clifford gates are allowed. On a basis input every qubit holds a bit until an h. An h is accepted only directly
before a measurement of the same qubit (the measured erasure of an AND, arXiv:1709.06648). Its outcome m
multiplies the state by (-1)^(m t), with t the bit before the h. The fix-up `if (c) cz a, b` multiplies it by
(-1)^(m a b), and `if (c) x t` resets the qubit. The erasure is exact on every superposition of care inputs iff,
for each measurement, t(g) XOR (fix-up phase bits)(g) is the same for every g (a global phase). This is checked
measurement by measurement, so no pattern of outcomes can hide an error. Also checked for every g: the group
register returns to g, the output register holds f(g), every other qubit returns to 0.
"""
from __future__ import annotations

import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

from qac.logical import parse  # noqa: E402


def simulate(ops, n_qubits: int, inputs: dict[int, int]):
    """Run one basis input. Returns (final bits, per-measurement phase bit, error or None)."""
    b = [0] * n_qubits
    for q, v in inputs.items():
        b[q] = v
    pending_h: set[int] = set()
    meas_t: dict[int, int] = {}     # bit index -> value of the qubit before its h
    meas_q: dict[int, int] = {}
    phase: dict[int, int] = {}      # bit index -> accumulated phase bit for outcome 1
    for op in ops:
        n, qs = op.name, op.qubits
        if any(q in pending_h for q in qs) and not (n == "measure" and qs[0] in pending_h):
            return b, phase, f"gate {n} on a qubit after its h and before its measurement"
        if n == "measure":
            q = qs[0]
            if q not in pending_h:
                return b, phase, "measurement without a preceding h"
            pending_h.discard(q)
            meas_t[op.bit], meas_q[op.bit] = b[q], q
            phase[op.bit] = b[q]
            b[q] = None                 # outcome-dependent until reset
            continue
        if op.condition is not None:
            k = op.condition
            if n in ("cz", "z") and any(b[q] is None for q in qs):
                return b, phase, f"conditioned {n} on a measured qubit"
            if n == "cz":
                phase[k] ^= b[qs[0]] & b[qs[1]]
            elif n == "z":
                phase[k] ^= b[qs[0]]
            elif n == "x":
                if qs[0] != meas_q[k] or b[qs[0]] is not None:
                    return b, phase, "conditioned x not on its own measured qubit"
                b[qs[0]] = 0            # outcome 1: flip back; outcome 0: already 0
            else:
                return b, phase, f"conditioned gate {n} not handled"
            continue
        if any(b[q] is None for q in qs):
            return b, phase, f"gate {n} on a measured qubit that was not reset"
        if n == "h":
            pending_h.add(qs[0])
        elif n == "x":
            b[qs[0]] ^= 1
        elif n == "cx":
            b[qs[1]] ^= b[qs[0]]
        elif n == "ccx":
            b[qs[2]] ^= b[qs[0]] & b[qs[1]]
        elif n == "swap":
            b[qs[0]], b[qs[1]] = b[qs[1]], b[qs[0]]
        elif n in ("z", "cz", "s", "sdg", "t", "tdg"):
            return b, phase, f"unconditioned phase gate {n} in a classical squish"
        else:
            return b, phase, f"gate {n} not handled"
    if pending_h:
        return b, phase, "h left without a measurement"
    if any(v is None for v in b):
        return b, phase, "a measured qubit is not reset"
    return b, phase, None


def check(text: str, table: dict[int, int], in_qubits: list[int], out_qubits: list[int],
          masks: dict[int, int] | None = None) -> dict:
    """table: group register value -> output value (bit i of each on in_qubits[i] / out_qubits[i]). masks: the
    output bits that are cared about per input (default all); a don't-care output bit may end in either value."""
    n, ops = parse(text)
    errors, ph0 = [], None
    for code, want in table.items():
        inp = {q: (code >> i) & 1 for i, q in enumerate(in_qubits)}
        bits, phase, err = simulate(ops, n, inp)
        if err:
            errors.append((code, err))
            continue
        got_in = sum(bits[q] << i for i, q in enumerate(in_qubits))
        got = sum(bits[q] << i for i, q in enumerate(out_qubits))
        others = [q for q in range(n) if q not in in_qubits and q not in out_qubits and bits[q]]
        if got_in != code:
            errors.append((code, "group register not restored"))
        m = (1 << len(out_qubits)) - 1 if masks is None else masks[code]
        if (got ^ want) & m:
            errors.append((code, f"output {got} != {want}"))
        if others:
            errors.append((code, f"scratch not returned to 0: {others[:5]}"))
        if ph0 is None:
            ph0 = phase
        elif phase != ph0:
            bad = [k for k in phase if phase[k] != ph0.get(k)]
            errors.append((code, f"erasure phase depends on g at measurements {bad[:5]}"))
    return {"inputs": len(table), "n_qubits": n, "ok": not errors, "errors": errors[:20]}
