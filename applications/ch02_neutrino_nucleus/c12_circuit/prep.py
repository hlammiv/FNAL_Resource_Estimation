"""Reference state: three orbitals per species, antisymmetrized, then amplified onto zero momentum and trivial cubic symmetry.

loader       real 9-qubit orbital: one multiplexed Y rotation per qubit. The angles come from a table lookup with a select-swap split
             (arXiv:1812.00954) and enter by one addition into a phase gradient register (arXiv:1709.06648).
slater3      Algorithm 1 of arXiv:2509.07279 for three nucleons: six U and three inverse U.
reflections  about the all-zero register, and about the symmetric subspace. The second one averages over the 512 translations and the
             48 cubic operations. The average of a group is the projector, so the reflection is exact.
"""
import math
import numpy as np
from circ import Circ, lf


def inverse_ops(ops):
    out = []
    for op in reversed(ops):
        k = op[0]
        out.append(('E',) + op[1:] if k == 'A' else ('A',) + op[1:] if k == 'E' else (k, op[1], -op[2]) if k in 'PS' else op)
    return out


def angle_tables(psi, b):
    """Integer angle tables of the loader, level k has 2^k entries, address = the k qubits already set (most significant first)."""
    n = int(math.log2(len(psi))); out = []
    for k in range(n):
        x = np.asarray(psi, float).reshape(2 ** k, 2, -1)
        if k == n - 1:
            th = np.arctan2(x[:, 1, 0], x[:, 0, 0])                        # signs enter at the last level
        else:
            th = np.arctan2(np.linalg.norm(x[:, 1], axis=1), np.linalg.norm(x[:, 0], axis=1))
        out.append(np.round(th / (2 * np.pi) * 2 ** b - 0.5).astype(int) % 2 ** b)
    return out


def loaded_state(psi, b):
    """The state the loader makes with b-bit angles. The first level uses a synthesized rotation at the exact angle."""
    v = np.ones(1)
    for k, a in enumerate(angle_tables(psi, b)):
        th = 2 * np.pi * (a + 0.5) / 2 ** b
        if k == 0:
            x = np.asarray(psi, float).reshape(2, -1); th = np.arctan2(*np.linalg.norm(x, axis=1)[::-1])[None]
        v = np.stack([v * np.cos(th), v * np.sin(th)], 1).reshape(-1)
    return v


def one_hot(c, bits):
    """One-hot decoding of n address bits, 2^n - 3 ANDs for n > 1. bits[0] is the most significant."""
    out = [1]
    for i, x in enumerate(bits):
        nxt = []
        if i == 1:
            t = c.AND(bits[0], x); nxt = [1 ^ bits[0] ^ x ^ t, x ^ t, bits[0] ^ t, t]
        else:
            for f in out:
                t = c.AND(f, x); nxt += [f ^ t, t]
        out = nxt
    return out


def lookup(c, addr, table, b, lo):
    """Linear forms of the b bits of table[addr]. The last `lo` address bits select among 2^lo words by swaps."""
    hot = one_hot(c, addr[:len(addr) - lo]); words = []
    for w in range(2 ** lo):
        word = [0] * b
        for h, f in enumerate(hot):
            for k in range(b):
                if table[(h << lo) | w] >> k & 1:
                    word[k] ^= f
        words.append(word)
    for x in reversed(addr[len(addr) - lo:]):
        words = [[u ^ c.AND(x, u ^ v) for u, v in zip(words[i], words[i + 1])] for i in range(0, len(words), 2)]
    return words[0]


def serial_lookup(c, addr, table, out):
    """out ^= table[addr] by unary iteration: 2^k - 2 ANDs for k > 1 address bits, one after the other, k - 1 of them held."""
    def visit(f, i, a):
        if i == len(addr):
            for k, q in enumerate(out):
                if table[a] >> k & 1:
                    c.cx(q, f)
            return
        x = addr[i]; t = c.AND(f, x)
        visit(f ^ t, i + 1, 2 * a); visit(t, i + 1, 2 * a + 1)
        if i:
            c.erase(t)
    visit(1, 0, 0)


def split_cost(k, b, lo):
    n = k - lo
    return (0 if n < 2 else 2 ** n - 3) + b * (2 ** lo - 1)


def loader(c, q, tables, grad, top_angle, cap=10 ** 9):
    """q: qubits, most significant first. grad: qubits of the gradient state sum_k exp(-2 pi i k / 2^b)|k> / 2^(b/2), bit 0 first.
    cap: largest number of lookup ancillas. A level that does not fit uses the serial lookup
    into b qubits, run a second time to clear them."""
    b = len(grad)
    for k, tab in enumerate(tables):
        t = lf(q[k])
        # exp(-i th Y) = S H exp(-i th Z) H S^dagger ; exp(-i th Y)|0> = cos th |0> + sin th |1>
        c.ops += [('S', t, -2), ('H', q[k])]
        if k == 0:
            c.phase(t, -2 * top_angle)
        else:
            mark = len(c.ops); addr = [lf(x) for x in q[:k]]
            if min(split_cost(k, b, l) for l in range(k + 1)) > cap:
                out = [c.alloc() for _ in range(b)]; serial_lookup(c, addr, tab, out)
                c.add_into(grad, [1 ^ lf(x) ^ t for x in out]); serial_lookup(c, addr, tab, out)
                for x in reversed(out):
                    c.release(x)
                c.ops += [('H', q[k]), ('S', t, 2)]; continue
            lo = min((split_cost(k, b, l), l) for l in range(k + 1) if split_cost(k, b, l) <= cap)[1]
            a = lookup(c, addr, tab, b, lo); flag = len(c.ops)
            c.add_into(grad, [1 ^ x ^ t for x in a])   # -a - 1 for target 0, a for target 1
            add = c.ops[flag:]; del c.ops[flag:]
            keep = c.ops[mark:]; c.ops += add
            for op in reversed(keep):
                c.ops.append(('E',) + op[1:]); c.release(op[1])
        c.ops += [('H', q[k]), ('S', t, 2)]


def mcz(c, forms):
    """Phase -1 if all forms are 1: k - 2 ANDs and one CZ, tree of depth log2 k."""
    mark = len(c.ops); v = list(forms)
    while len(v) > 2:
        v = [c.AND(v[i], v[i + 1]) if i + 1 < len(v) else v[i] for i in range(0, len(v), 2)] if len(v) != 3 else [c.AND(v[0], v[1]), v[2]]
    a, b = v
    c.ops += [('S', a, 2), ('S', b, 2), ('S', a ^ b, -2)]
    c.erase_back_to(mark)


def mcz_grouped(c, forms, g):
    """The same phase with about g + k/g ancillas and nearly twice the ANDs: the ANDs of g forms at a time are copied out and erased."""
    top = len(c.ops); out = []
    for a in range(0, len(forms), g):
        mark = len(c.ops); v = forms[a]
        for f in forms[a + 1:a + g]:
            v = c.AND(v, f)
        held = [op for op in c.ops[mark:]]; t = c.alloc(); c.cx(t, v); out.append(lf(t))
        for op in reversed(held):
            c.ops.append(('E',) + op[1:]); c.release(op[1])
    a = list(c.ops[top:]); mcz(c, out); c.ops += inverse_ops(a)
    for f in reversed(out):
        c.release(f.bit_length() - 2)


def cswap(c, ctl, x, y):
    for a, b in zip(x, y):
        t = c.AND(ctl, lf(a) ^ lf(b)); c.cx(a, t); c.cx(b, t); c.erase(t)


def clear_flag(c, anc, reg):
    """anc ^= [reg = 0], len(reg) - 1 ANDs."""
    mark = len(c.ops); v = [1 ^ lf(q) for q in reg]
    while len(v) > 1:
        v = [c.AND(v[i], v[i + 1]) if i + 1 < len(v) else v[i] for i in range(0, len(v), 2)]
    c.cx(anc, v[0]); n = len(c.ops) - 1
    keep = c.ops[mark:n]
    for op in reversed(keep):
        c.ops.append(('E',) + op[1:]); c.release(op[1])


def slater3(c, P, anc, U):
    """P: three registers, anc: two clean qubits, U(c, reg, n, inverse): orbital unitary n = 0, 1, 2."""
    U(c, P[0], 0, False); U(c, P[1], 1, False)
    c.ops += [('H', anc[0]), ('S', lf(anc[0]), 4)]                          # (|0> - |1>) / sqrt 2
    cswap(c, lf(anc[0]), P[0], P[1])
    U(c, P[0], 1, True); clear_flag(c, anc[0], P[0]); U(c, P[0], 1, False)
    U(c, P[2], 2, False)
    # (|00> - |10> - |01>) / sqrt 3: one rotation on qubit 0, a controlled Hadamard (two T) onto qubit 1 conditioned on qubit 0 = 0
    a, b = anc; th = math.asin(1 / math.sqrt(3))
    c.ops += [('S', lf(a), -2), ('H', a)]; c.phase(lf(a), -2 * th); c.ops += [('H', a), ('S', lf(a), 2)]
    c.cx(a, 1); controlled_h(c, a, b); c.cx(a, 1)
    c.ops += [('S', lf(a), 4), ('S', lf(b), 4)]
    cswap(c, lf(a), P[0], P[2]); cswap(c, lf(b), P[1], P[2])
    for r in (0, 1):
        U(c, P[r], 2, True); clear_flag(c, anc[r], P[r]); U(c, P[r], 2, False)


def controlled_h(c, a, t):
    """H = exp(-i pi Y / 8) Z exp(i pi Y / 8) exactly, so the controlled gate is a CZ between two T-type Y rotations."""
    c.ops += [('S', lf(t), -2), ('H', t), ('S', lf(t), -1), ('H', t), ('S', lf(t), 2)]
    c.ops += [('S', lf(a), 2), ('S', lf(t), 2), ('S', lf(a) ^ lf(t), -2)]
    c.ops += [('S', lf(t), -2), ('H', t), ('S', lf(t), 1), ('H', t), ('S', lf(t), 2)]


def group_action(c, coords, ctl):
    """coords[i][axis] = three qubits. ctl: dict with T (three registers of 3 qubits), N (3 sign qubits), s (swap xy), q (two qubits,
    00, 01, 10: no swap, swap xz, swap yz). Applies permutation, then inversion of axes, then translation: 21 ANDs per nucleon."""
    for r in coords:
        cswap(c, lf(ctl['s']), r[0], r[1]); cswap(c, lf(ctl['q'][0]), r[0], r[2]); cswap(c, lf(ctl['q'][1]), r[1], r[2])
        for ax in range(3):
            x, n = r[ax], lf(ctl['N'][ax])             # x -> -x mod 8: bit 1 ^= n x0, bit 2 ^= n (x0 or x1)
            t1 = c.AND(n, lf(x[0])); t2 = c.AND(n ^ t1, lf(x[1]))
            c.cx(x[2], t1 ^ t2); c.erase(t2); c.cx(x[1], t1); c.erase(t1)
            c.add_into(x, [lf(q) for q in ctl['T'][ax]])


def symmetric_reflection(A=12, use="TC"):
    """1 - 2 P, P the projector on zero momentum (T) and trivial cubic symmetry (C), all nucleons together. use: one factor only, for tests."""
    n = 9 * A; c = Circ(n + 15); q = list(range(n, n + 15))
    ctl = dict(T=[q[0:3], q[3:6], q[6:9]], N=q[9:12], s=q[12], q=q[13:15])
    coords = [[[9 * i + 3 * a + k for k in range(3)] for a in range(3)] for i in range(A)]
    a, b = ctl['q']; th = math.asin(1 / math.sqrt(3))
    c.ops += [('H', x) for x in (q[:9] if 'T' in use else []) + (q[9:13] if 'C' in use else [])]
    if 'C' in use:
        c.ops += [('S', lf(a), -2), ('H', a)]; c.phase(lf(a), -2 * th); c.ops += [('H', a), ('S', lf(a), 2)]
        c.cx(a, 1); controlled_h(c, a, b); c.cx(a, 1)
    group_action(c, coords, ctl); W = list(c.ops)
    # preparation inverse, reflection, preparation
    npre = next(i for i, o in enumerate(W) if o[0] == 'A'); pre = W[:npre]
    c.ops += inverse_ops(pre); mcz(c, [1 ^ lf(x) for x in q]); c.ops += pre
    c.ops += inverse_ops(W[npre:]) + inverse_ops(pre)
    return c


def zero_reflection(n=12 * 9 + 8, group=None):
    c = Circ(n); f = [1 ^ lf(q) for q in range(n)]
    mcz_grouped(c, f, group) if group else mcz(c, f)
    return c


def rounds(w):
    m = max(0, math.ceil(math.pi / (4 * math.asin(math.sqrt(w))) - 0.5))
    return m, math.sin((2 * m + 1) * math.asin(math.sqrt(w))) ** 2


def species(orbs, b=12, cap=10 ** 9, ngrad=1, k=9):
    """Circuit of one species. Orbitals as real vectors of length 2^k. Returns the circuit and its qubits."""
    c = Circ(3 * k + 2 + ngrad * b); P = [list(range(k * i, k * (i + 1))) for i in range(3)]; anc = [3 * k, 3 * k + 1]
    G = [list(range(3 * k + 2 + b * g, 3 * k + 2 + b * (g + 1))) for g in range(ngrad)]
    tabs = [angle_tables(o, b) for o in orbs]
    top = [math.atan2(*np.linalg.norm(np.asarray(o, float).reshape(2, -1), axis=1)[::-1]) for o in orbs]

    def U(c, reg, n, inv):
        mark = len(c.ops); g = G[P.index(reg) % ngrad]
        loader(c, reg[::-1], tabs[n], g, top[n], cap)
        if inv:
            ops = inverse_ops(c.ops[mark:]); del c.ops[mark:]; c.ops += ops
    slater3(c, P, anc, U)
    return c, P, anc, G
