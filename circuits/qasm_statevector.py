"""A statevector run of an OpenQASM 3 circuit file of this repository, with mid-circuit measurements.

Used by the tests of the measured files of Chs. 2, 4 and 5 to compare a measured file with its unitary
file. It reads the text with qac/logical.py (the second reading of the circuit files, which shares no code
with the generators or with circuits/measured_erasure.py) and applies the gates with numpy. Qubit q is bit q
of the basis index (qiskit's order). rz(theta) is diag(e^{-i theta/2}, e^{i theta/2}).

A measurement projects onto an outcome taken from `forced` (one outcome for all, or a list in order) or
drawn from `rng`, and renormalizes. A measurement whose bit no condition reads is skipped when
`skip_readout` is set, so a file with a final readout can be compared before it.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[1]
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

from qac.logical import parse  # noqa: E402

_S2 = 1 / math.sqrt(2)
_DIAG = {"z": (1, -1), "s": (1, 1j), "sdg": (1, -1j), "t": (1, np.exp(1j * math.pi / 4)),
         "tdg": (1, np.exp(-1j * math.pi / 4))}


class Run:
    def __init__(self, n: int, psi: np.ndarray | None = None):
        self.n = n
        if psi is None:
            psi = np.zeros(2 ** n, dtype=complex)
            psi[0] = 1.0
        self.psi = np.asarray(psi, dtype=complex).reshape([2] * n).copy()

    def _sel(self, fixed: dict) -> tuple:
        sel = [slice(None)] * self.n
        for q, v in fixed.items():
            sel[self.n - 1 - q] = v
        return tuple(sel)

    def _axis(self, q: int, fixed: dict) -> int:
        """Axis of qubit q in the view with the qubits of `fixed` taken out."""
        ax = self.n - 1 - q
        return ax - sum(1 for f in fixed if self.n - 1 - f < ax)

    def flip(self, t: int, fixed: dict) -> None:
        sel = self._sel(fixed)
        self.psi[sel] = np.flip(self.psi[sel], axis=self._axis(t, fixed)).copy()

    def gate(self, name: str, qs, param=None) -> None:
        psi = self.psi
        if name == "x":
            self.flip(qs[0], {})
        elif name == "cx":
            self.flip(qs[1], {qs[0]: 1})
        elif name == "ccx":
            self.flip(qs[2], {qs[0]: 1, qs[1]: 1})
        elif name in _DIAG:
            psi[self._sel({qs[0]: 1})] *= _DIAG[name][1]
        elif name == "rz":
            theta = float(eval(param, {"__builtins__": {}}, {"pi": math.pi}))
            psi[self._sel({qs[0]: 0})] *= np.exp(-0.5j * theta)
            psi[self._sel({qs[0]: 1})] *= np.exp(0.5j * theta)
        elif name == "cz":
            psi[self._sel({qs[0]: 1, qs[1]: 1})] *= -1
        elif name == "h":
            a = psi[self._sel({qs[0]: 0})].copy()
            b = psi[self._sel({qs[0]: 1})].copy()
            psi[self._sel({qs[0]: 0})] = _S2 * (a + b)
            psi[self._sel({qs[0]: 1})] = _S2 * (a - b)
        elif name == "y":
            a = psi[self._sel({qs[0]: 0})].copy()
            b = psi[self._sel({qs[0]: 1})].copy()
            psi[self._sel({qs[0]: 0})] = -1j * b
            psi[self._sel({qs[0]: 1})] = 1j * a
        elif name == "swap":
            a = psi[self._sel({qs[0]: 0, qs[1]: 1})].copy()
            psi[self._sel({qs[0]: 0, qs[1]: 1})] = psi[self._sel({qs[0]: 1, qs[1]: 0})]
            psi[self._sel({qs[0]: 1, qs[1]: 0})] = a
        else:
            raise ValueError(f"gate {name!r} is not simulated")

    def measure(self, q: int, outcome: int | None, rng) -> tuple[int, float]:
        # Both branch weights are summed, so that a drift of the norm is not doubled by each projection.
        w0 = float(np.sum(np.abs(self.psi[self._sel({q: 0})]) ** 2))
        w1 = float(np.sum(np.abs(self.psi[self._sel({q: 1})]) ** 2))
        p1 = w1 / (w0 + w1)
        if outcome is None:
            outcome = int(rng.random() < p1)
        p = p1 if outcome else 1.0 - p1
        self.psi /= math.sqrt(w0 + w1)
        if p < 1e-12:
            raise ValueError("a forced outcome has probability zero")
        self.psi[self._sel({q: 1 - outcome})] = 0.0
        self.psi /= math.sqrt(p)
        return outcome, p

    @property
    def state(self) -> np.ndarray:
        return self.psi.reshape(-1)


def run_text(text: str, psi: np.ndarray | None = None, forced=None, rng=None, skip_readout: bool = True) -> dict:
    """Run a circuit file. Returns the final state, the outcomes, their probabilities and the qubit count."""
    n, ops = parse(text)
    read = {op.condition for op in ops if op.condition is not None}
    r = Run(n, psi)
    rng = np.random.default_rng(0) if rng is None else rng
    bits: dict[int, int] = {}
    outcomes, probs = [], []
    k = 0
    for op in ops:
        if op.name == "measure":
            if skip_readout and op.bit not in read:
                continue
            if forced is None:
                want = None
            elif isinstance(forced, int):
                want = forced
            else:
                want = forced[k]
            k += 1
            m, p = r.measure(op.qubits[0], want, rng)
            bits[op.bit] = m
            outcomes.append(m)
            probs.append(p)
        elif op.condition is not None:
            if bits[op.condition]:
                r.gate(op.name, op.qubits, op.param)
        else:
            r.gate(op.name, op.qubits, op.param)
    return {"state": r.state, "outcomes": outcomes, "probs": probs, "n": n}


def compare(measured: str, unitary: str, psi: np.ndarray | None = None, outcomes=("sampled", 0, 1), seed: int = 7) -> dict:
    """max |measured - unitary| over the amplitudes of the final state, for sampled and forced outcomes.

    No global phase is removed: the measured erasure is exact. Also the largest |p - 1/2| of a
    mid-circuit outcome and the number of mid-circuit measurements."""
    ref = run_text(unitary, psi)["state"]
    out = {"max_error": 0.0, "max_prob_minus_half": 0.0, "runs": []}
    for which in outcomes:
        if which == "sampled":
            r = run_text(measured, psi, rng=np.random.default_rng(seed))
        else:
            r = run_text(measured, psi, forced=int(which))
        err = float(np.max(np.abs(r["state"] - ref)))
        dev = max((abs(p - 0.5) for p in r["probs"]), default=0.0)
        out["runs"].append({"outcomes": str(which), "max_error": err, "measurements": len(r["outcomes"]),
                            "ones": int(sum(r["outcomes"])), "max_prob_minus_half": dev})
        out["max_error"] = max(out["max_error"], err)
        out["max_prob_minus_half"] = max(out["max_prob_minus_half"], dev)
    out["measurements"] = out["runs"][0]["measurements"]
    return out
