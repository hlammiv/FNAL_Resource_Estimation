"""Gate-level state-vector run of a circ.py circuit in H, S, T, CNOT, CZ, X, rotations and measurement. ANDs are the four-T gadget of
arXiv:1709.06648, erasures are real X measurements with random outcomes and a conditional CZ."""
import math
import numpy as np
from circ import qubits_of

T = np.exp(1j * np.pi / 4)
LARGEST = 2 ** 21                                                      # nonzero amplitudes before a Hadamard, 24 bytes each and about ten copies


class State:
    """Exact state vector stored as its nonzero amplitudes: integer basis labels and complex values. Up to 62 qubits."""

    def __init__(self, n, vec, rng):
        """vec: amplitudes of the first qubits (qubit 0 is the least significant bit). The others start at 0."""
        assert n < 63
        self.n, self.rng, self.t, self.meas, self.largest = n, rng, 0, 0, 0
        self.key = np.flatnonzero(vec).astype(np.int64); self.amp = np.asarray(vec, complex)[self.key]

    def bit(self, q):
        return (self.key >> q) & 1

    def diag(self, q, ph):
        self.amp[self.bit(q) == 1] *= ph

    def h(self, q):
        if len(self.key) > LARGEST:
            raise MemoryError("state vector too large")
        m = np.int64(1) << np.int64(q); b = self.bit(q)
        key = np.concatenate([self.key & ~m, self.key | m]); amp = np.concatenate([self.amp, self.amp * (1 - 2 * b)]) / math.sqrt(2)
        self.key, inv = np.unique(key, return_inverse=True)
        self.amp = np.bincount(inv, amp.real) + 1j * np.bincount(inv, amp.imag)
        self.largest = max(self.largest, len(self.key)); self.prune()

    def prune(self):
        k = abs(self.amp) > 1e-14; self.key, self.amp = self.key[k], self.amp[k]

    def cnot(self, a, t):
        self.key ^= self.bit(a) << np.int64(t)

    def cz(self, a, b):
        self.amp[(self.bit(a) & self.bit(b)) == 1] *= -1

    def x(self, q):
        self.key ^= np.int64(1) << np.int64(q)

    def measure(self, q):
        p1 = (abs(self.amp[self.bit(q) == 1]) ** 2).sum(); out = int(self.rng.random() < p1); k = self.bit(q) == out
        self.key, self.amp = self.key[k], self.amp[k] / math.sqrt(p1 if out else 1 - p1); self.meas += 1
        return out

    def dense(self, nq):
        """Amplitudes of the first nq qubits. Fails if any other qubit is not back at 0."""
        assert (self.key >> nq == 0).all(), "an ancilla is not back at 0"
        v = np.zeros(1 << nq, complex); v[self.key] = self.amp
        return v

    def fold(self, forms):
        """CNOT and X circuit that puts each (independent) linear form on one qubit. Returns the qubits and the circuit."""
        done, piv, forms = [], [], list(forms)
        for i in range(len(forms)):
            qs = [q for q in qubits_of(forms[i])]
            p = next(q for q in qs if q not in piv)
            for q in qs:
                if q != p:
                    self.cnot(q, p); done.append((q, p))
            if forms[i] & 1:
                self.x(p); done.append((None, p))
            # qubit p now holds forms[i]: old p = new p + the rest of the form
            rest = forms[i] ^ (1 << (p + 1))
            for j in range(i + 1, len(forms)):
                if forms[j] >> (p + 1) & 1:
                    forms[j] ^= rest
            piv.append(p)
        return piv, done

    def unfold(self, done):
        for q, p in reversed(done):
            self.x(p) if q is None else self.cnot(q, p)

    def run(self, ops):
        for op in ops:
            k = op[0]
            if k == 'H':
                self.h(op[1])
            elif k in 'PS':
                ph = np.exp(-1j * op[2]) if k == 'P' else np.exp(1j * np.pi / 4 * op[2])
                (p,), d = self.fold([op[1]]); self.diag(p, ph); self.unfold(d); self.t += k == 'S' and op[2] % 2
            elif k == 'X':
                for q in qubits_of(op[2]):
                    self.cnot(q, op[1])
                if op[2] & 1:
                    self.x(op[1])
            else:
                t = op[1]; (a, b), d = self.fold([op[2], op[3]])
                if k == 'A':
                    self.h(t); self.diag(t, T)
                    self.cnot(a, t); self.cnot(b, t); self.cnot(t, a); self.cnot(t, b)
                    self.diag(a, T.conj()); self.diag(b, T.conj()); self.diag(t, T)
                    self.cnot(t, a); self.cnot(t, b); self.h(t); self.diag(t, 1j); self.t += 4
                else:
                    self.h(t); out = self.measure(t)
                    if out:
                        self.x(t); self.cz(a, b)
                self.unfold(d)
        return self
