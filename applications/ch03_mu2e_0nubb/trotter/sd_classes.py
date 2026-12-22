"""The USDB sd-shell Hamiltonian of 27Al sorted into classes of mutually commuting Jordan-Wigner Pauli strings.

Shared by commuting_schedule.py (card R4-ch03-N07) and trotter_error.py (card R4-ch03-N01), both of 2026-12-21.

The Hamiltonian is the one the gaps folder diagonalizes (../gaps/sm.py, KSHELL usdb.snt, 5 valence protons and
6 valence neutrons). Its uncoupled terms fall into three kinds of class. Inside a class every Pauli string
commutes with every other, so the class exponential is the product of its string rotations in any order, and it
conserves proton number, neutron number and M.

  diag   all Z and ZZ strings: the single-particle energies and the n_a n_b terms.
  hop    one pair of modes x < y of one species: the strings X_x Z..Z X_y and Y_x Z..Z Y_y, bare and
         multiplied by Z_q for each spectator mode q that dresses the hop. The class sums to
         (a+_x a_y + a+_y a_x) (sum_q c_q n_q).
  quad   one set of four modes p < q < r < s: the 8 strings with X or Y on the four modes, an even number of
         Y, and Z on the modes between p and q and between r and s. The class sums to the Hermitian terms
         a+ a+ a a + h.c. of every pairing of the four modes that the interaction allows.

Mode order of the Jordan-Wigner chain: protons then neutrons, orbits in the order of the model's SHELLS["sd"]
(0d5/2, 0d3/2, 1s1/2), m ascending. The string count is compared with the model's structured count
(estimates.ch03_mu2e_0nubb.hamiltonian_strings_count, 12900 in sd) by the scripts that use this module.
"""
import pathlib
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
GAPS = HERE.parent / "gaps"
SNT = HERE.parent / "kb3g" / "snt" / "usdb.snt"
for p in (str(GAPS), str(ROOT)):
    if p not in sys.path:
        sys.path.insert(0, p)

SD = {(0, 2, 5), (1, 0, 1), (0, 2, 3)}
ORBIT_ORDER = ((0, 2, 5), (0, 2, 3), (1, 0, 1))      # the model's SHELLS["sd"]
Z_VAL, N_VAL, A_MASS = 5, 6, 27


def load_model():
    from sm import Model
    return Model(str(SNT), SD, Z_VAL, N_VAL, A_MASS)


def global_modes(m):
    """Map (species, local mode index of sm.py) to the Jordan-Wigner position, 0 .. 23."""
    g = {}
    pos = 0
    for t in (-1, 1):
        keyed = []
        for k, (orb, m2) in enumerate(m.sps[t]):
            n, l, j2, _ = m.orbs[orb]
            keyed.append((ORBIT_ORDER.index((n, l, j2)), m2, k))
        for _, _, k in sorted(keyed):
            g[(t, k)] = pos
            pos += 1
    return g


def sort_terms(m):
    """Sort the uncoupled terms of the sm.py model into the three kinds of class.

    Returns a dict with
      diag_same[t]   {(a, b): c}       c n_a n_b, one species
      diag_pn        {(a, b): c}       c n_a(proton) n_b(neutron)
      hops           {(t, x, y): {(tq, q): c}}   x < y local modes of species t. The class operator is
                                       (a+_x a_y + h.c.) sum_q c n_q, spectator q of species tq
      quads          {support: [term]} support = sorted tuple of four global modes. term = (c, p_ops, n_ops),
                                       T = c (p_ops)(n_ops) and the class operator is the sum of T + T^dag.
                                       p_ops and n_ops are operator lists for sm.Model._apply
    """
    g = global_modes(m)
    diag_same = {-1: {}, 1: {}}
    diag_pn = {}
    hops = {}
    quads = {}

    def add_hop(t, x, y, tq, q, c):
        # c n_q a+_x a_y. Its Hermitian partner comes from the conjugate key. Keep x < y only.
        if x < y:
            d = hops.setdefault((t, x, y), {})
            d[(tq, q)] = d.get((tq, q), 0.0) + c

    for t in (-1, 1):
        for (al, be, ga, de), c in m.same[t].items():
            assert abs(m.same[t][(ga, de, al, be)] - c) < 1e-12            # Hermitian
            A, B = {al, be}, {ga, de}
            shared = A & B
            if len(shared) == 2:
                diag_same[t][(al, be)] = diag_same[t].get((al, be), 0.0) + c
            elif len(shared) == 1:
                # a+_al a+_be a_de a_ga with one repeated mode q, normal ordered to +-n_q a+_x a_y
                if al == ga:
                    add_hop(t, be, de, t, al, c)
                elif al == de:
                    add_hop(t, be, ga, t, al, -c)
                elif be == ga:
                    add_hop(t, al, de, t, be, -c)
                else:
                    add_hop(t, al, ga, t, be, c)
            elif (al, be) < (ga, de):
                sup = tuple(sorted(g[(t, k)] for k in (al, be, ga, de)))
                ops = [(al, True), (be, True), (de, False), (ga, False)]
                quads.setdefault(sup, []).append((c, ops if t == -1 else None, ops if t == 1 else None))
    for (al, ga, be, de), c in m.pn.items():
        assert abs(m.pn[(ga, al, de, be)] - c) < 1e-12                      # Hermitian
        if al == ga and be == de:
            diag_pn[(al, be)] = diag_pn.get((al, be), 0.0) + c
        elif al == ga:
            add_hop(1, be, de, -1, al, c)
        elif be == de:
            add_hop(-1, al, ga, 1, be, c)
        elif (al, ga, be, de) < (ga, al, de, be):
            sup = tuple(sorted((g[(-1, al)], g[(-1, ga)], g[(1, be)], g[(1, de)])))
            quads.setdefault(sup, []).append((c, [(al, True), (ga, False)], [(be, True), (de, False)]))
    return dict(g=g, diag_same=diag_same, diag_pn=diag_pn, hops=hops, quads=quads)


# ---------------------------------------------------------------- Pauli strings of each class (x mask, z mask)

def _between(lo, hi):
    return sum(1 << k for k in range(lo + 1, hi))


def quad_strings(sup):
    p, q, r, s = sup
    chain = _between(p, q) | _between(r, s)
    x = sum(1 << k for k in sup)
    out = []
    for ymask in range(16):
        if bin(ymask).count("1") % 2:
            continue
        y = sum(1 << sup[i] for i in range(4) if (ymask >> i) & 1)
        out.append((x, chain | y))
    return out                                                              # 8 strings


def hop_strings(gx, gy, spectators):
    """gx < gy global modes. spectators = global modes q that dress the hop. Bare strings included."""
    lo, hi = min(gx, gy), max(gx, gy)
    chain = _between(lo, hi)
    x = (1 << lo) | (1 << hi)
    out = []
    for yy in (0, x):
        out.append((x, chain | yy))
        for q in spectators:
            out.append((x, (chain | yy) ^ (1 << q)))
    return out


def class_list(terms):
    """Every class with its strings: list of (name, strings). name is a JSON-friendly list."""
    g = terms["g"]
    zz = set()
    for t in (-1, 1):
        for (a, b) in terms["diag_same"][t]:
            zz.add(tuple(sorted((g[(t, a)], g[(t, b)]))))
    for (a, b) in terms["diag_pn"]:
        zz.add(tuple(sorted((g[(-1, a)], g[(1, b)]))))
    diag = [(0, 1 << k) for k in range(len(g))] + [(0, (1 << i) | (1 << j)) for i, j in sorted(zz)]
    out = [(["diag"], diag)]
    for (t, x, y), spect in sorted(terms["hops"].items(), key=lambda kv: (g[(kv[0][0], kv[0][1])], g[(kv[0][0], kv[0][2])])):
        qs = sorted(g[k] for k in spect)
        out.append((["hop", g[(t, x)], g[(t, y)]], hop_strings(g[(t, x)], g[(t, y)], qs)))
    for sup in sorted(terms["quads"]):
        out.append((["quad", *sup], quad_strings(sup)))
    return out


def counts(terms):
    cl = class_list(terms)
    n_diag = len(cl[0][1])
    hops = [c for c in cl if c[0][0] == "hop"]
    quads = [c for c in cl if c[0][0] == "quad"]
    n_modes = len(terms["g"])
    return dict(modes=n_modes, z=n_modes, zz=n_diag - n_modes, hops_bare=len(hops),
                hops_dressed=sum(len(s) // 2 - 1 for _, s in hops), supports4=len(quads),
                gamma=sum(len(s) for _, s in cl))


def commute(xa, za, xb, zb):
    """True where the Pauli strings commute. Arguments are numpy uint64 arrays that broadcast."""
    return ((np.bitwise_count(xa & zb) + np.bitwise_count(za & xb)) & 1) == 0
