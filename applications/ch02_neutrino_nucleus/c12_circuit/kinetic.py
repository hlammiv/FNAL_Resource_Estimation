"""Kinetic layer exp(-i dt K) for A nucleons on 8^3, K = -2 t sum_coordinates cos(2 pi p / 8), and one symmetric step.

Fourier transform on three bits: exact, 11 T. A controlled S is 3 T, a controlled T is one AND and one T gate.
Momentum phase: cos(2 pi p / 8) = z2 [ (1 + z0)/4 + (1 + sqrt 2)/4 z1 + (1 - sqrt 2)/4 z0 z1 ], z_k = 1 - 2 (bit k of p). Three angles, thus
three groups of equal rotations, each summed into a Hamming weight (arXiv:1709.06648).
"""
import math
from circ import Circ, lf
from potential import emit

R2 = math.sqrt(2)


def controlled_phase(c, a, b, k):
    """phase exp(i pi k / 4) on a AND b, k = 2 (controlled S) or 1 (controlled T), signs included."""
    if k % 2:
        t = c.AND(lf(a), lf(b)); c.ops.append(('S', t, k)); c.erase(t)
    else:                                              # 2 a b = a + b - (a xor b)
        h = k // 2
        for f, s in ((lf(a), h), (lf(b), h), (lf(a) ^ lf(b), -h)):
            c.ops.append(('S', f, s))


def qft8(c, q, inverse=False):
    """q = [bit 0, bit 1, bit 2]. After the transform the momentum bits are q reversed: bit k of p sits on q[2 - k]."""
    seq = [('H', q[2]), (q[1], q[2], 2), (q[0], q[2], 1), ('H', q[1]), (q[0], q[1], 2), ('H', q[0])]
    for g in (reversed(seq) if inverse else seq):
        if g[0] == 'H':
            c.ops.append(g)
        else:
            controlled_phase(c, g[0], g[1], -g[2] if inverse else g[2])


def momentum_phase(c, coords, th, sign=0, group=None):
    """phase exp(+i th sum_coordinates 2 cos(2 pi p / 8)) up to a constant, th = t dt. group: largest number of rotations summed at once."""
    a, b, d = [], [], []
    for q in coords:
        p0, p1, p2 = lf(q[2]), lf(q[1]), lf(q[0])
        a += [p2, p2 ^ p0]; b.append(p2 ^ p1); d.append(p2 ^ p1 ^ p0)
    for co, bits in ((0.25, a), ((1 + R2) / 4, b), ((1 - R2) / 4, d)):
        n = group or len(bits)
        for k in range(0, len(bits), n):               # exp(i 2 th co z) = const exp(-i 4 th co bit)
            emit(c, [(4 * th * co, [(x, 0) for x in bits[k:k + n]])], sign)


def kinetic_layer(c, coords, th, sign=0, group=None):
    for q in coords:
        qft8(c, q)
    momentum_phase(c, coords, th, sign, group)
    for q in coords:
        qft8(c, q, True)


def append(c, sub):
    """Put the operations of a layer built on the same register at the end of c."""
    c.ops += sub.ops; c.n = max(c.n, sub.n); c.peak = max(c.peak, sub.peak)
