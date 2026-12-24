"""The potential layer as the hand count of c12_refit_study/c12_refit_counts.py describes it, built as gates.

Per nucleon i: all other registers shifted by -r_i in place, five one-hot flags per axis, the 25 displacements of |d|_1 <= 2, counters m, w,
six w_e, p and a, then the binomials, one phase per bit, everything undone. The binomials are built from products and adders."""
from circ import Circ, lf
from potential import register, AXES


def binary_sum(c, terms, nbits):
    """Exact binary sum of weighted bits, one bit per column. nbits holds the largest value, so the top carries are not built."""
    cols = {}
    for b, k in terms:
        if b:
            cols.setdefault(k, []).append(b)
    out, k = [], 0
    while cols and k < nbits:
        col = cols.pop(k, [])
        while len(col) > 1:
            if len(col) > 2:
                x, y, z = col.pop(0), col.pop(0), col.pop(0); col.append(x ^ y ^ z); m = c.maj(x, y, z) if k + 1 < nbits else 0
            else:
                x, y = col.pop(0), col.pop(0); col.append(x ^ y); m = c.AND(x, y) if k + 1 < nbits else 0
            if m:
                cols.setdefault(k + 1, []).append(m)
        out.append((col[0] if col else 0, k)); k += 1
    return [t for t in out if t[0]]


def binomial2(c, v):
    """C(v, 2) = sum_k C(2^k, 2) v_k + sum_{k<l} 2^(k+l) v_k v_l."""
    t = []
    for k, b in enumerate(v):
        t += [(b, j) for j in range(2 * k) if (2 ** k * (2 ** k - 1) // 2 >> j) & 1]
        t += [(c.AND(b, v[l]), k + l) for l in range(k + 1, len(v))]
    return binary_sum(c, t, 6)                                                             # at most C(11, 2) = 55


def hand_layer(A, p):
    R, n = register(A); c = Circ(n); items = dict(shift=0, axis=0, displacements=0, counters=0, binomials=0)
    cs, ct, s, s3 = p['c2'] * p['dt'], p['c3'] * p['dt'], p['s'], p['s3']

    def tick(name, since):
        items[name] += sum(o[0] == 'A' for o in c.ops[since:]); return len(c.ops)

    def shift(j, i, back):
        for ax in AXES:
            reg = [9 * j + 3 * ax + k for k in range(3)]
            for q in reg if not back else []:
                c.cx(q, 1)
            c.add_into(reg, R[i][ax])
            for q in reg if not back else []:
                c.cx(q, 1)
    for i in range(A):
        js = [j for j in range(A) if j != i]; mk = len(c.ops)
        for j in js:
            shift(j, i, False)
        mk = tick('shift', mk); top = mk; F = []
        for j in js:
            fl = []
            for ax in AXES:
                b0, b1, b2 = R[j][ax]
                y = c.AND(b1, b2); x0 = 1 ^ b1 ^ b2 ^ y; z = c.AND(x0, 1 ^ b0); seven = c.AND(y, b0); two = c.AND(b1 ^ y, 1 ^ b0)
                fl.append((z, x0 ^ z, seven, two, y ^ seven))                                   # 0, +1, -1, +2, -2
            F.append(fl)
        mk = tick('axis', mk); G = []
        for f in F:
            ZZ = [c.AND(f[(k + 1) % 3][0], f[(k + 2) % 3][0]) for k in AXES]
            m = c.AND(ZZ[0], f[0][0]); e1 = [[c.AND(ZZ[k], f[k][q]) for q in (1, 2)] for k in AXES]
            e2 = [[c.AND(ZZ[k], f[k][q]) for q in (3, 4)] for k in AXES]; dg = {}
            for k in AXES:                                                                        # e + e' in the plane normal to k
                u, v = (k + 1) % 3, (k + 2) % 3
                for a in (1, 2):
                    h = c.AND(f[k][0], f[u][a])
                    for b in (1, 2):
                        dg[(u, a, v, b)] = c.AND(h, f[v][b])
            we = []
            for k in AXES:
                for a in (1, 2):
                    x = m ^ e2[k][a - 1]
                    for key, d in dg.items():
                        if (k, a) in (key[:2], key[2:]):
                            x ^= d
                    we.append(x)
            pp = 0
            for d in dg.values():
                pp ^= d
            G.append((m, sum_x(sum(e1, [])), we, pp, sum_x(sum(e2, []))))
        mk = tick('displacements', mk)
        m = c.weight([g[0] for g in G], 2); w = c.weight([g[1] for g in G]); we = [c.weight([g[2][e] for g in G]) for e in range(6)]
        pc, ac = c.weight([g[3] for g in G]), c.weight([g[4] for g in G]); mk = tick('counters', mk)
        be = [binomial2(c, v) for v in we]; bw = binomial2(c, w); mm = c.AND(m[0], m[1])
        wm = binary_sum(c, [(c.AND(w[k], m[l]), k + l) for k in range(len(w)) for l in range(2)], 5)     # at most 8 x 3
        mk = tick('binomials', mk)
        ph = [(ct * s3 ** 3 / 3, b) for b in be] + [(ct * s3 ** 2, bw), (ct * s3 / 2, wm), (cs * s, list(zip(w, range(9)))),
                                                    (cs * s * s, list(zip(pc, range(9)))), (cs * s * s / 2, list(zip(ac, range(9))))]
        for th, bits in ph:
            for b, k in bits:
                c.phase(b, th * 2 ** k)
        h = cs * (1 + 6 * s * s) / 2
        c.phase(m[0], h); c.phase(m[1], 2 * h + ct / 3); c.phase(mm, 2 * ct / 3)
        c.erase_back_to(top); mk = len(c.ops)
        for j in js:
            shift(j, i, True)
        tick('shift', mk)
    return c, items


def sum_x(v):
    x = 0
    for b in v:
        x ^= b
    return x
