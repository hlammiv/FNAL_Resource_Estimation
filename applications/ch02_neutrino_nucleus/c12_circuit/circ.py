"""A small circuit builder with exact AND, erasure, rotation and depth bookkeeping.

A bit is a linear form over F_2: a Python int whose bit 0 is the constant 1 and whose bit q + 1 is qubit q. Linear parts cost only
CNOT and X. Operations, all acting on real qubits:
  ('A', t, a, b)   t starts in 0 and becomes a AND b   temporary AND, 4 T (arXiv:1709.06648)
  ('E', t, a, b)   t holds a AND b and is erased by an X measurement and a conditional CZ, 0 T
  ('X', t, a)      t ^= a, with t not in a             CNOT and X only
  ('P', a, th)     phase exp(-i th) if a = 1           one synthesized rotation
  ('S', a, k)      phase exp(i pi k / 4) if a = 1      k odd is one T gate, k even is Clifford
  ('H', q)         Hadamard
"""
import math
import numpy as np


def lf(q):
    return 1 << (q + 1)


def qubits_of(a):
    a >>= 1; q = 0; out = []
    while a:
        if a & 1:
            out.append(q)
        a >>= 1; q += 1
    return out


class Circ:
    def __init__(self, n):
        self.ops, self.free, self.n, self.live, self.peak, self.inputs = [], [], n, n, n, n

    # ---- qubits
    def alloc(self):
        q = self.free.pop() if self.free else self.n
        self.n = max(self.n, q + 1); self.live += 1; self.peak = max(self.peak, self.live)
        return q

    def release(self, q):
        self.free.append(q); self.live -= 1

    # ---- gates
    def AND(self, a, b):
        """Linear form of a AND b. Constant and dependent inputs cost nothing."""
        if a == 0 or b == 0 or a == b ^ 1:
            return 0
        if a == 1 or a == b:
            return b
        if b == 1:
            return a
        t = self.alloc(); self.ops.append(('A', t, a, b))
        return lf(t)

    def erase_back_to(self, mark):
        """Undo everything after position `mark` except the phases, which stay. ANDs are erased by measurement."""
        for op in reversed(self.ops[mark:]):
            if op[0] == 'A':
                self.ops.append(('E',) + op[1:]); self.release(op[1])
            elif op[0] == 'X':
                self.ops.append(op)
            elif op[0] == 'E':
                q = op[1]                              # an erased ancilla comes back: a new AND into a fresh qubit
                assert q in self.free, "ancilla of a reversed erasure is in use"
                self.free.remove(q); self.live += 1; self.peak = max(self.peak, self.live)
                self.ops.append(('A',) + op[1:])
            elif op[0] not in 'PS':
                raise ValueError(op)

    def erase(self, form):
        """Erase the AND that produced this one-qubit form."""
        if form in (0, 1):
            return
        t = qubits_of(form)[0]
        for op in reversed(self.ops):
            if op[0] == 'A' and op[1] == t:
                self.ops.append(('E',) + op[1:]); self.release(t); return
        raise ValueError("not an AND output")

    def cx(self, t, a):
        if a:
            assert not (a >> (t + 1)) & 1
            self.ops.append(('X', t, a))

    def phase(self, a, th):
        if a & ~1:
            self.ops.append(('P', a, th))

    # ---- arithmetic
    def maj(self, a, b, c):
        return self.AND(a ^ c, b ^ c) ^ c

    def weight(self, bits, nbits=None):
        """Hamming weight of `bits` as a binary number, k - wt(k) ANDs, or its value mod 2^nbits."""
        col = [b for b in bits if b]; out = []
        while col and (nbits is None or len(out) < nbits):
            nxt, top = [], nbits is not None and len(out) == nbits - 1
            while len(col) > 1:
                if len(col) >= 3:
                    a, b, c = col.pop(0), col.pop(0), col.pop(0)
                    col.append(a ^ b ^ c)
                    if not top:
                        nxt.append(self.maj(a, b, c))
                else:
                    a, b = col.pop(0), col.pop(0)
                    col.append(a ^ b)
                    if not top:
                        nxt.append(self.AND(a, b))
            out.append(col[0]); col = [x for x in nxt if x]
        return out

    def add_into(self, reg, bits):
        """reg += bits (binary, mod 2^len(reg)); reg is a list of qubits. len(reg) - 1 ANDs at most, erased at once."""
        n, car, forms = len(reg), 0, []
        bits = list(bits)[:n] + [0] * (n - len(bits))
        for k in range(n - 1):
            a, b = bits[k], lf(reg[k])
            t = self.AND(a ^ car, b ^ car); forms.append((t, car)); car ^= t
        for k in reversed(range(n)):
            c = 0 if k == 0 else forms[k - 1][0] ^ forms[k - 1][1]
            self.cx(reg[k], bits[k] ^ c)
            if k and forms[k - 1][0] not in (0, 1) and self._is_and(forms[k - 1], bits[k - 1], reg[k - 1]):
                self.erase(forms[k - 1][0])

    def _is_and(self, form, a, r):
        # AND() folds dependent inputs and then returns an input, not a new qubit
        t, car = form
        return t not in (a ^ car, lf(r) ^ car)

    def sum_tree(self, cols):
        """Add weighted bits. cols[k] is a list of forms of weight 2^k. Full adders until every column has at most two bits,
        then half-adder chains only where they remove a rotation. Returns [(form, k)], one rotation each."""
        cols = [[b for b in c if b] for c in cols]; k = 0
        while k < len(cols):
            while len(cols[k]) >= 3:
                a, b, c = cols[k].pop(0), cols[k].pop(0), cols[k].pop(0)
                cols[k].append(a ^ b ^ c); m = self.maj(a, b, c)
                if k + 1 == len(cols):
                    cols.append([])
                if m:
                    cols[k + 1].append(m)
            k += 1
        k = 0
        while k < len(cols):                            # a chain from column k: gain = rotations removed, cost = ANDs
            if len(cols[k]) == 2:
                j, gain, ands = k, 0, 0
                while j < len(cols) and len(cols[j]) == 2:
                    j += 1; ands += 1
                gain = j - k - (0 if j < len(cols) and len(cols[j]) == 1 else 1)
                extra = 1 if j < len(cols) and len(cols[j]) == 1 else 0
                if extra:                               # the carry meets a single bit: one more half adder merges nothing
                    gain -= 1
                if gain * ROT_T > 4 * ands:
                    car = 0
                    for i in range(k, j):
                        a, b = cols[i]; s = a ^ b ^ car
                        car = self.maj(a, b, car) if car else self.AND(a, b); cols[i] = [s]
                    if j == len(cols):
                        cols.append([])
                    cols[j].append(car); k = j; continue
            k += 1
        return [(b, k) for k, c in enumerate(cols) for b in c]


ROT_T = 26.0


def counts(ops):
    c = dict(ands=0, rot=0, t=0, erase=0, cnot=0)
    for op in ops:
        if op[0] == 'A':
            c['ands'] += 1; c['cnot'] += bin(op[2] >> 1).count('1') + bin(op[3] >> 1).count('1')
        elif op[0] == 'E':
            c['erase'] += 1
        elif op[0] == 'P':
            c['rot'] += 1
        elif op[0] == 'S':
            c['t'] += op[2] % 2
        elif op[0] == 'X':
            c['cnot'] += bin(op[2] >> 1).count('1')
    return c


def depth(ops, rot_layers=26, in_flight=10 ** 9, exclusive=False):
    """Longest path in reaction layers. AND 1, T 1, erasure 1, rotation rot_layers, Clifford 0. At most `in_flight` rotations at once.
    exclusive=False: operations that only read a qubit may share a layer (Clifford fan-out at no time, the convention of
    layer_schedule.py). exclusive=True: a qubit takes part in one non-Clifford operation per layer.
    Returns total, and the T layers and measurement layers on the longest path."""
    wr, rd = {}, {}                                      # per qubit: time and split of the last write, latest read
    servers = [(0, 0, 0)] * min(in_flight, 4096)
    end = (0, 0, 0)
    for op in ops:
        k = op[0]
        if k in 'AE':
            reads, w, d = qubits_of(op[2]) + qubits_of(op[3]), op[1], 1
        elif k == 'X':
            reads, w, d = qubits_of(op[2]), op[1], 0
        elif k == 'P':
            reads, w, d = qubits_of(op[1]), None, rot_layers
        elif k == 'S':
            reads, w, d = qubits_of(op[1]), None, op[2] % 2
        else:
            reads, w, d = [], op[1], 0
        start = (0, 0, 0)
        for q in reads:
            start = max(start, wr.get(q, (0, 0, 0)))
            if exclusive and d:
                start = max(start, rd.get(q, (0, 0, 0)))
        if w is not None:
            start = max(start, wr.get(w, (0, 0, 0)), rd.get(w, (0, 0, 0)))
        if k == 'P' and in_flight < 10 ** 9:
            i = min(range(len(servers)), key=lambda i: servers[i]); start = max(start, servers[i])
        fin = (start[0] + d, start[1] + (0 if k == 'E' else d), start[2] + (d if k == 'E' else 0))
        if k == 'P' and in_flight < 10 ** 9:
            servers[i] = fin
        for q in reads:
            rd[q] = max(rd.get(q, (0, 0, 0)), fin)
        if w is not None:
            wr[w] = fin; rd[w] = max(rd.get(w, (0, 0, 0)), fin)
        end = max(end, fin)
    return dict(total=end[0], t_layers=end[1], meas_layers=end[2])


def run_classical(ops, n, inputs):
    """Run on many basis states at once. inputs: bool array (n_in, N). Checks that every AND target starts at 0 and that every
    erased qubit equals the AND of its inputs, so the X measurement leaves no phase. Returns final bits and summed phases."""
    N = inputs.shape[1]
    q = np.zeros((n, N), bool); q[:len(inputs)] = inputs
    ph = np.zeros(N)

    def ev(a):
        v = np.full(N, bool(a & 1))
        for i in qubits_of(a):
            v ^= q[i]
        return v
    for op in ops:
        k = op[0]
        if k == 'A':
            assert not q[op[1]].any(), "AND target not clean"
            q[op[1]] = ev(op[2]) & ev(op[3])
        elif k == 'E':
            assert (q[op[1]] == (ev(op[2]) & ev(op[3]))).all(), "erased qubit is not the AND of its inputs"
            q[op[1]] = False
        elif k == 'X':
            q[op[1]] ^= ev(op[2])
        elif k == 'P':
            ph += op[2] * ev(op[1])
        elif k == 'S':
            ph -= math.pi / 4 * op[2] * ev(op[1])
        else:
            raise ValueError("Hadamard in a classical run")
    return q, ph
