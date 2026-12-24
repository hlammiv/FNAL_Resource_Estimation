"""Reversible circuits for exp(-i dt V), V = sum_n [ (c2/2) :rt(n)^2: + (c3/6) :rt3(n)^3: ], for A labeled nucleons on 8^3.

Identity used (tested against the site sum). With m_i, w_i = other nucleons at distance 0 and 1 from r_i, W_ie = nucleons j > i at
distance one from the site r_i + e (six directions e):
  V = c2 sum_i [ m_i / 2 + s w_i + s^2 sum_e W_ie ] + c3 sum_i [ C(m_i,2)/3 + s3 w_i m_i / 2 + s3^2 C(w_i,2) + s3^3 sum_e C(W_ie,2) ]
j > i is enough for W_ie: a triple with all three members at distance one from an unoccupied or occupied center is met once, at its
smallest label. The full lists needed by m_i and w_i use a lighter comparison for j < i.
m_i is kept in two bits: at most three other nucleons share a site by the exclusion principle.

  stored_layer   the flags of a batch of nucleons are held, everything is erased by measurement
  counter_layer  the flags of g pairs at a time are added into counters and erased. The counters are uncomputed by the reverse circuit.
"""
import itertools
import math
import numpy as np
from circ import Circ, lf, counts, ROT_T

AXES = range(3)


def pos(i, ax, k):
    """Linear form of bit k of coordinate ax of nucleon i."""
    return lf(9 * i + 3 * ax + k)


def register(A, dims=3):
    """Positions as linear forms. dims < 3 fixes the other coordinates to 0 (used for the state-vector test)."""
    nq = 3 * dims
    return [[[lf(nq * i + 3 * ax + k) if ax < dims else 0 for k in range(3)] for ax in AXES] for i in range(A)], nq * A


# ---- one pair
def gray_inputs(x, y):
    u = [x[0] ^ x[1] ^ y[0] ^ y[1], x[1] ^ x[2] ^ y[1] ^ y[2], x[2] ^ y[2]]
    return u, x[0] ^ x[1]


def axis_light(c, x, y):
    """[|d| <= 1] on one axis of length 8, two ANDs, no subtraction. Gray code, form found by exhaustive search."""
    (u0, u1, u2), g = gray_inputs(x, y)
    f1 = c.AND(u0, u1 ^ g); f2 = c.AND(u1 ^ u2, u0 ^ g ^ f1)
    return 1 ^ u1 ^ f2


def axis_heavy(c, x, y):
    """[|d| <= 1] and [d in {0, 2, -2}], three ANDs."""
    (u0, u1, u2), g = gray_inputs(x, y)
    f1 = c.AND(u0, g); f2 = c.AND(u0 ^ u1 ^ u2, u2 ^ g ^ f1); f3 = c.AND(u1 ^ u2, u1 ^ f2)
    return 1 ^ u2 ^ f3, 1 ^ u0 ^ u2 ^ f2 ^ f3, u0, u1


def near(c, a, par):
    """m = [r_i = r_j], w = [distance one], from the axis flags |d| <= 1 and the axis parities: five ANDs."""
    A3 = c.AND(c.AND(a[0], a[1]), a[2])
    Q = c.AND(A3, 1 ^ c.maj(*par))                     # all |d| <= 1 and at most one of them odd
    w = c.AND(Q, par[0] ^ par[1] ^ par[2])
    return Q ^ w, w, A3, Q


def pair_light(c, x, y):
    par = [x[k][0] ^ y[k][0] for k in AXES]
    return near(c, [axis_light(c, x[k], y[k]) for k in AXES], par)[:2]


def pair_heavy(c, x, y):
    """m, w and the six flags [|r_y - r_x - e| = 1], order +x, -x, +y, -y, +z, -z: 29 ANDs."""
    par = [x[k][0] ^ y[k][0] for k in AXES]
    a, b, u0, u1 = zip(*[axis_heavy(c, x[k], y[k]) for k in AXES])
    m, w, A3, Q = near(c, a, par)
    SS = c.AND(A3 ^ Q, 1 ^ par[0] ^ par[1] ^ par[2])   # d = e + e', perpendicular
    R = c.AND(c.AND(c.AND(b[0], b[1]), b[2]), 1 ^ c.maj(*u0))
    D2 = R ^ m                                         # d = 2 e
    S = [c.AND(SS, par[0]), c.AND(SS, par[1])]; S.append(S[0] ^ S[1])
    T = [c.AND(D2, u0[0]), c.AND(D2, u0[1])]; T.append(D2 ^ T[0] ^ T[1])
    out = []
    for k in AXES:
        plus = c.AND(S[k], x[k][0] ^ u0[k]) ^ c.AND(T[k], u1[k] ^ x[k][1])
        out += [m ^ plus, m ^ plus ^ S[k] ^ T[k]]
    return m, w, out


# ---- phases
def square_bits(c, v):
    """Weighted bits of v^2 for a binary number v: at most n(n-1)/2 ANDs."""
    out = [(b, 2 * k) for k, b in enumerate(v)]
    return out + [(c.AND(v[k], v[l]), k + l + 1) for k in range(len(v)) for l in range(k + 1, len(v))]


def emit(c, groups, sign=0):
    """groups: [(theta, [(form, k)])], phase exp(-i theta sum 2^k bit). Each group is summed, rotated and erased before the next.
    sign: linear form of a control qubit. Then every rotation acts on bit XOR control, which gives exp(-i phase) for control 0 and
    exp(+i phase) for control 1 up to a phase that depends on the control only."""
    for th, terms in groups:
        cols = [[] for _ in range(max([k for _, k in terms], default=0) + 1)]
        for b, k in terms:
            cols[k].append(b)
        mark = len(c.ops); out = c.sum_tree(cols)
        for b, k in out:
            c.phase(b ^ sign, th * 2 ** k)
        c.erase_back_to(mark)


def site_groups(ms, ws, prods, Ws, p):
    """Phase groups of a batch from its counters. ms: (m0, m1, m0 m1). Two ways to add the terms linear and quadratic in a counter."""
    c2, c3, s, s3 = p['c2'] * p['dt'], p['c3'] * p['dt'], p['s'], p['s3']
    g = [(c2 / 2, [(m[0], 0) for m in ms]), (c2 + c3 / 3, [(m[1], 0) for m in ms]), (2 * c3 / 3, [(m[2], 0) for m in ms]),
         (c3 * s3 / 2, [t for q in prods for t in q])]
    alt = []
    for vals, al, be in ((ws, c3 * s3 ** 2 / 2, c2 * s - c3 * s3 ** 2 / 2), (Ws, c3 * s3 ** 3 / 2, c2 * s ** 2 - c3 * s3 ** 3 / 2)):
        sq = [t for v, q in vals for t in q]; lin = [(b, k) for v, _ in vals for k, b in enumerate(v)]
        cross = [t for v, q in vals for t in q[len(v):]]
        nb = max([len(v) for v, _ in vals], default=0)
        A = [(al, sq), (be, lin)]
        B = [(al, cross)] + [(al * 4 ** k + be * 2 ** k, [(v[k], 0) for v, _ in vals if len(v) > k]) for k in range(nb)]
        alt.append((A, B))
    return g, alt


def emit_cheapest(c, g, alt, sign):
    def cost(gr):
        t = Circ(c.n); t.live = t.peak = c.n; emit(t, gr); k = counts(t.ops)
        return 4 * k['ands'] + ROT_T * k['rot']
    emit(c, g + sum((min(a, key=cost) for a in alt), []), sign)


# ---- layouts
def build_batch(c, R, B, p, sign=0):
    """Phase of the nucleons in batch B with all flags stored."""
    A, mark = len(R), len(c.ops); M, W, E = {}, {}, {}
    for i in B:
        for j in range(i + 1, A):
            M[i, j], W[i, j], E[i, j] = pair_heavy(c, R[i], R[j])
            M[j, i], W[j, i] = M[i, j], W[i, j]
        for j in range(i):
            if (i, j) not in M:
                M[i, j], W[i, j] = pair_light(c, R[i], R[j])
    ms, ws, prods, Ws = [], [], [], []
    for i in B:
        o = [j for j in range(A) if j != i]
        m = c.weight([M[i, j] for j in o], 2) + [0, 0]
        w = c.weight([W[i, j] for j in o])
        ms.append((m[0], m[1], c.AND(m[0], m[1])))
        prods.append([(c.AND(w[k], m[l]), k + l) for k in range(len(w)) for l in range(2)])
        ws.append((w, square_bits(c, w)))
        for e in range(6):
            v = c.weight([E[i, j][e] for j in range(i + 1, A)])
            if v:
                Ws.append((v, square_bits(c, v)))
    emit_cheapest(c, *site_groups(ms, ws, prods, Ws, p), sign)
    c.erase_back_to(mark)


def stored_layer(A, p, batches, dims=3, control=False):
    R, n = register(A, dims); c = Circ(n + control)
    for B in batches:
        build_batch(c, R, B, p, lf(n) if control else 0)
    return c


def counter_layer(A, p, g=1, dims=3, control=False, order=None):
    """One nucleon at a time, flags of g pairs at a time, counters in place."""
    R, n = register(A, dims); c = Circ(n + control); sign = lf(n) if control else 0
    for i in range(A):
        mark = len(c.ops)
        js = list(range(i)); jh = list(range(i + 1, A))
        bits = lambda k: [c.alloc() for _ in range(k)]                                                          # noqa: E731
        nw, nW = (A - 1).bit_length(), len(jh).bit_length()
        mc, wc, Wc = bits(2), bits(nw), [bits(nW) for _ in range(6 if dims == 3 or jh else 0)]
        seen = 0; seenh = 0
        for heavy, lst in ((True, jh), (False, js)):
            for a in range(0, len(lst), g):
                grp = lst[a:a + g]; mk = len(c.ops); f = []
                for j in grp:
                    f.append(pair_heavy(c, R[i], R[j]) if heavy else pair_light(c, R[i], R[j]) + (None,))
                seen += len(grp)
                c.add_into(mc[:min(2, seen.bit_length())], c.weight([x[0] for x in f], 2))
                c.add_into(wc[:seen.bit_length()], c.weight([x[1] for x in f]))
                if heavy:
                    seenh += len(grp)
                    for e in range(6):
                        c.add_into(Wc[e][:seenh.bit_length()], c.weight([x[2][e] for x in f]))
                # erase the flags of this group, keep the counters
                unflag(c, mk, set(mc + wc + [q for v in Wc for q in v]))
        top = len(c.ops)
        m, w = [lf(q) for q in mc], [lf(q) for q in wc]
        q0 = (m[0], m[1], c.AND(m[0], m[1]))
        g0, alt = site_groups([q0], [(w, square_bits(c, w))], [[(c.AND(w[k], m[l]), k + l) for k in range(len(w)) for l in range(2)]],
                              [], p)
        emit_cheapest(c, g0, alt[:1], sign)
        c.erase_back_to(top)
        for v in Wc:                                   # one direction at a time
            v = [lf(q) for q in v]
            if v:
                mk = len(c.ops)
                g1, alt = site_groups([], [], [], [(v, square_bits(c, v))], p)
                emit_cheapest(c, [], alt[1:], sign); c.erase_back_to(mk)
        reverse(c, mark, top)
        for q in reversed(mc + wc + [q for v in Wc for q in v]):
            c.release(q)
    return c


def unflag(c, mark, keep):
    """Erase the ANDs made since `mark` that are still held, and leave the additions into the counters alone."""
    held = {}
    for op in c.ops[mark:]:
        if op[0] == 'A':
            held[op[1]] = op
        elif op[0] == 'E':
            held.pop(op[1], None)
    order = [op for op in c.ops[mark:] if op[0] == 'A' and held.get(op[1]) is op]
    for op in reversed(order):
        c.ops.append(('E',) + op[1:]); c.release(op[1])


def reverse(c, a, b):
    for op in reversed(c.ops[a:b]):
        if op[0] == 'A':
            c.ops.append(('E',) + op[1:]); c.release(op[1])
        elif op[0] == 'E':
            c.free.remove(op[1]); c.live += 1; c.peak = max(c.peak, c.live); c.ops.append(('A',) + op[1:])
        else:
            c.ops.append(op)


def segment_table(A, p):
    """Exact ANDs, rotations and held qubits of every batch of consecutive nucleons."""
    t = {}
    for i, k in itertools.combinations(range(A + 1), 2):
        R, n = register(A); c = Circ(n); build_batch(c, R, list(range(i, k)), p); q = counts(c.ops)
        t[i, k] = (q['ands'], q['rot'], c.peak - n)
    return t


def best_batches(A, table, budget, rot_t=ROT_T):
    """Partition of the nucleons into consecutive batches with at most `budget` ancillas each and the fewest T."""
    best = {0: (0.0, [])}
    for k in range(1, A + 1):
        o = [(best[i][0] + 4 * table[i, k][0] + rot_t * table[i, k][1], best[i][1] + [(i, k)]) for i in range(k)
             if i in best and table[i, k][2] <= budget]
        if o:
            best[k] = min(o)
    return [list(range(*s)) for s in best[A][1]] if A in best else None


# ---- reference value
def site_sum(r, p, L=8):
    """V from the densities, r of shape (A, 3), normal ordered: :rt^2: / 2 = e2 and :rt^3: / 6 = e3 of the one-nucleon weights."""
    E = [(0, 0, 0)] + [tuple(s * int(k == a) for k in range(3)) for a in range(3) for s in (1, -1)]
    f = {}
    for q in r:
        for e in E:
            f.setdefault(tuple((int(q[k]) + e[k]) % L for k in range(3)), []).append(e == (0, 0, 0))
    v = 0.0
    for x in f.values():
        for coup, s, n in ((p['c2'], p['s'], 2), (p['c3'], p['s3'], 3)):
            v += coup * sum(math.prod(1.0 if o else s for o in y) for y in itertools.combinations(x, n))
    return v


PARAMS = dict(s=0.3, s3=0.4, c2=-35.52, c3=21.59, dt=0.003)


def random_configurations(rng, n, A=12, L=8):
    """Uniform, clustered and very dense configurations with at most one nucleon of a species (label // 3) on a site."""
    out = []
    while len(out) < n:
        kind = len(out) % 5
        if kind == 0:
            r = rng.integers(0, L, (A, 3))
        elif kind < 4:                                 # boxes of side 2, 3 and 4, wrapped around the boundary
            r = (rng.integers(0, kind + 1, (A, 3)) + rng.integers(0, L, 3)) % L
        else:                                          # full sites: four nucleons on each of three neighboring sites
            c = rng.integers(0, L, 3); st = [c, (c + [1, 0, 0]) % L, (c + rng.permutation([1, 0, 0]) * rng.choice([-1, 1])) % L]
            r = np.array([st[k % 3] for k in range(A)])
        if len({(k // 3,) + tuple(int(v) for v in q) for k, q in enumerate(r)}) == A:
            out.append(r)
    return np.array(out)


def to_bits(r, dims=3):
    """(N, A, 3) integers to input bits (3 dims A, N)."""
    N, A, _ = r.shape
    return np.array([(r[:, i, ax] >> k) & 1 for i in range(A) for ax in range(dims) for k in range(3)], bool)
