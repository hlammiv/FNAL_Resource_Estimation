"""Independent QASM parser, counter and small statevector simulator (review of ch08 circuits)."""
import re, math
import numpy as np

PI = math.pi
RE_RZ = re.compile(r"^rz\(([^)]+)\) q\[(\d+)\];$")
RE_G = re.compile(r"^(\w+) (q\[\d+\](?:, q\[\d+\])*);$")
RE_M = re.compile(r"^c\[(\d+)\] = measure q\[(\d+)\];$")
RE_IF = re.compile(r"^if \(c\[(\d+)\]\) \{ (.*) \}$")
RE_Q = re.compile(r"q\[(\d+)\]")


def parse_line(line):
    """-> (name, qubits tuple, param, cond)"""
    m = RE_IF.match(line)
    if m:
        op = parse_line(m.group(2))
        return (op[0], op[1], op[2], int(m.group(1)))
    m = RE_RZ.match(line)
    if m:
        return ("rz", (int(m.group(2)),), float(m.group(1)), None)
    m = RE_M.match(line)
    if m:
        return ("measure", (int(m.group(2)),), int(m.group(1)), None)
    m = RE_G.match(line)
    if m:
        return (m.group(1), tuple(int(x) for x in RE_Q.findall(m.group(2))), None, None)
    raise ValueError(line)


def read_qasm(path):
    lines = open(path).read().split("\n")
    assert lines[-1] == ""
    lines = lines[:-1]
    head, body = [], []
    for l in lines:
        if l.startswith(("OPENQASM", "include", "qubit[", "bit[")) and not body:
            head.append(l)
        else:
            body.append(l)
    nq = int(re.search(r"qubit\[(\d+)\]", "\n".join(head)).group(1))
    m = re.search(r"bit\[(\d+)\]", "\n".join(head))
    nc = int(m.group(1)) if m else 0
    return head, body, nq, nc


def quarter(theta, tol=1e-9):
    k = theta / (PI / 4)
    return abs(k - round(k)) < tol


# ---------------- statevector ----------------
H = np.array([[1, 1], [1, -1]]) / math.sqrt(2)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Z = np.diag([1, -1]).astype(complex)
S = np.diag([1, 1j])
T = np.diag([1, np.exp(1j * PI / 4)])
ONE = {"h": H, "x": X, "z": Z, "s": S, "sdg": S.conj(), "t": T, "tdg": T.conj()}


def apply1(psi, n, q, U):
    psi = psi.reshape([2] * n)
    ax = n - 1 - q  # qubit q is bit q of the index (little-endian)
    psi = np.moveaxis(np.tensordot(U, psi, axes=([1], [ax])), 0, ax)
    return psi.reshape(-1)


def idx_bits(n):
    return np.arange(2 ** n)


class Sim:
    """Statevector with measurement: on a measure, the outcome branch is chosen by `chooser`
    (returns 0/1 given p1); records outcome probabilities."""

    def __init__(self, n, psi=None, chooser=None):
        self.n = n
        self.idx = np.arange(2 ** n, dtype=np.int64)
        self.psi = psi if psi is not None else np.eye(1, 2 ** n, 0, dtype=complex).reshape(-1)
        self.c = {}
        self.chooser = chooser

    def bit(self, q):
        return (self.idx >> q) & 1

    def run(self, ops, qmap=None):
        for op in ops:
            self.op(op, qmap)

    def op(self, op, qmap=None):
        name, qs, p, cond = op
        if qmap is not None:
            qs = tuple(qmap[q] for q in qs)
            if cond is not None:
                cond = ("m", cond)  # cbits are local to the block run
        if cond is not None and not self.c.get(cond, 0):
            return
        psi = self.psi
        if name == "rz":
            z = self.bit(qs[0])
            psi *= np.where(z, np.exp(0.5j * p), np.exp(-0.5j * p))
        elif name in ONE:
            if name in ("t", "tdg", "s", "sdg", "z"):
                psi *= np.where(self.bit(qs[0]), ONE[name][1, 1], 1.0)
            elif name == "x":
                self.psi = psi[self.idx ^ (1 << qs[0])]
            else:
                self.psi = apply1(psi, self.n, qs[0], ONE[name])
        elif name == "cx":
            a, b = qs
            sel = self.bit(a).astype(bool)
            src = np.where(sel, self.idx ^ (1 << b), self.idx)
            self.psi = psi[src]
        elif name == "cz":
            psi *= np.where(self.bit(qs[0]) & self.bit(qs[1]), -1.0, 1.0)
        elif name == "ccx":
            a, b, t = qs
            sel = (self.bit(a) & self.bit(b)).astype(bool)
            self.psi = psi[np.where(sel, self.idx ^ (1 << t), self.idx)]
        elif name == "measure":
            q = qs[0]
            b = self.bit(q).astype(bool)
            p1 = float(np.sum(np.abs(psi[b]) ** 2))
            out = self.chooser(p1) if self.chooser else (1 if p1 > 0.5 else 0)
            keep = b if out else ~b
            psi = np.where(keep, psi, 0)
            nrm = np.linalg.norm(psi)
            self.psi = psi / nrm
            key = ("m", p) if qmap is not None else p
            self.c[key] = out
            self.last_p1 = p1
        else:
            raise ValueError(name)
