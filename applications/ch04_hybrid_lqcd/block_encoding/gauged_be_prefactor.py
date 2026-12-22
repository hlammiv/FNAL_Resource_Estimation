#!/usr/bin/env python3
"""Prefactor of the gauged block encoding of the Ch. 4 staggered matrix, worked out from two constructions.

Card R4-ch04-N10, item 1, 2026-12-21. The model counts one T gate per unit of D V log2 V for a block-encoding
query of the gauged M (scaling_prefactor = 1, tagged Uncited) and divides M by alpha_M = 4 + am. This script
derives both numbers, the T gates per query and the subnormalization, for two explicit constructions. It
changes nothing in the model.

M = am + (1/2) sum_mu eta_mu(x) [U_mu(x) d(x+mu,y) - U_mu(x-mu)^dag d(x-mu,y)], one flavor, N_c colors.

Construction LCU (linear combination of the hop unitaries)
    H_mu = eta_mu U_mu T_mu is unitary: a sign, the link matrix on the color index, and a shift by one site.
    M = am 1 + (1/2) sum_mu (H_mu - H_mu^dag) is a combination of 2 D + 1 unitaries with weights am and 1/2.
    The subnormalization is the sum of the weights, am + D. That is the alpha_M = 4 + am the chapter uses.
    SELECT applies U_mu(x) to the color register. The link data are read by a lookup over the D V links
    (unary iteration, arXiv:1805.03662 Sec. III.A and III.C: 4 L - 4 T gates for L addresses, whatever the word
    size) and applied as rotations by addition into a phase-gradient register (arXiv:1709.06648: 4 b + O(1) T
    gates for b bits). The lookup is erased by measurement (arXiv:1902.02134 App. C: L/k + k Toffolis, about
    2 sqrt(L)). If the angles of a link are loaded in n_stage groups, a query makes n_stage lookups.
Construction SA (sparse access, the oracle pair of arXiv:2203.10236 Theorem 4.1 that arXiv:2407.13080 adapts)
    U_A = D_s O_c O_A D_s block-encodes A / s for a matrix with at most s = 2^m entries per column, each of
    modulus at most 1. M has entries of modulus up to 1/2, so the subnormalization is 2^m / 2. With the
    4-qubit column index of the model and 2 qubits for the row color, m = 6 and the subnormalization is 32.
    arXiv:2407.13080 states the same rule for the U(1) matrix (its Eq. 34: the entry is multiplied by the
    dimension of the column register). O_A reads one matrix entry per address (site, hop, color pair).

Both numerical checks run on small lattices with random links:
    LCU   4^3 x 4, SU(3): every H_mu is unitary and the combination reproduces M built entry by entry.
    SA    4 x 4, U(1), D = 2: the explicit U_A is unitary and its block is M / (2^m / 2).

    python gauged_be_prefactor.py        # prints the table and writes gauged_be_prefactor.json
"""
from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
AM = 0.04
D = 4
NC = 3
ANGLE_BITS = 14        # log2(pi / eps_rot) at the model's synthesis budget, see main()
LATTICES = {"8^3x16": 8 ** 3 * 16, "24^3x48": 24 ** 3 * 48, "48^3x96": 48 ** 3 * 96}


# --------------------------------------------------------------------------- small numerical checks
def haar_su(n, rng):
    z = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    q, r = np.linalg.qr(z)
    q = q * (np.diagonal(r) / np.abs(np.diagonal(r)))
    return q / np.linalg.det(q) ** (1.0 / n)


def eta(x, mu):
    return -1.0 if sum(x[:mu]) % 2 else 1.0


def lattice(dims):
    sites = list(itertools.product(*[range(n) for n in dims]))
    return sites, {s: i for i, s in enumerate(sites)}


def shift(x, mu, step, dims):
    y = list(x)
    y[mu] = (y[mu] + step) % dims[mu]
    return tuple(y)


def check_lcu(rng):
    """M built entry by entry against am + (1/2) sum_mu (H_mu - H_mu^dag), SU(3) on 4^3 x 4."""
    dims = (4, 4, 4, 4)
    sites, index = lattice(dims)
    v = len(sites)
    links = {(x, mu): haar_su(NC, rng) for x in sites for mu in range(D)}
    m = AM * np.eye(v * NC, dtype=complex)
    for x in sites:
        i = index[x]
        for mu in range(D):
            f, b = index[shift(x, mu, 1, dims)], index[shift(x, mu, -1, dims)]
            m[NC * i:NC * i + NC, NC * f:NC * f + NC] += 0.5 * eta(x, mu) * links[(x, mu)]
            m[NC * i:NC * i + NC, NC * b:NC * b + NC] -= 0.5 * eta(x, mu) * links[(shift(x, mu, -1, dims), mu)].conj().T
    lcu = AM * np.eye(v * NC, dtype=complex)
    unit_defect = 0.0
    for mu in range(D):
        h = np.zeros((v * NC, v * NC), complex)
        for x in sites:
            i, f = index[x], index[shift(x, mu, 1, dims)]
            h[NC * i:NC * i + NC, NC * f:NC * f + NC] = eta(x, mu) * links[(x, mu)]
        unit_defect = max(unit_defect, np.abs(h @ h.conj().T - np.eye(v * NC)).max())
        lcu += 0.5 * (h - h.conj().T)
    return {"lattice": "4^3x4, SU(3), Haar-random links", "hop_unitarity_defect": float(unit_defect),
            "combination_minus_M": float(np.abs(lcu - m).max()), "unitaries": 2 * D + 1,
            "weights": {"identity": AM, "each_hop": 0.5}, "subnormalization": AM + D,
            "norm_of_M_on_these_links": float(np.linalg.norm(m, 2))}


def check_sparse_access(rng):
    """The explicit U_A = D_s O_c O_A D_s for the U(1) matrix in D = 2 on 4 x 4, three column qubits."""
    dims = (4, 4)
    d2 = 2
    sites, index = lattice(dims)
    v = len(sites)
    phase = {(x, mu): np.exp(2j * np.pi * rng.random()) for x in sites for mu in range(d2)}
    m = AM * np.eye(v, dtype=complex)
    for x in sites:
        for mu in range(d2):
            m[index[x], index[shift(x, mu, 1, dims)]] += 0.5 * eta(x, mu) * phase[(x, mu)]
            m[index[x], index[shift(x, mu, -1, dims)]] -= 0.5 * eta(x, mu) * np.conj(phase[(shift(x, mu, -1, dims), mu)])
    e_max = float(np.abs(m).max())                       # 1/2
    a = m / e_max                                        # entries of modulus at most 1
    mq = 3                                               # column qubits: 4 hops, 1 diagonal, 3 empty slots
    s = 2 ** mq

    def row_of(j, slot):                                 # c(j, slot): row of the slot-th entry of column j
        x = sites[j]
        if slot < 2 * d2:
            mu, step = divmod(slot, 2)
            return index[shift(x, mu, -1 if step == 0 else 1, dims)]
        return j                                         # slot 4 is the diagonal, slots 5-7 hold zeros

    dim = 2 * s * v
    o_c = np.zeros((dim, dim), complex)
    o_a = np.zeros((dim, dim), complex)
    for slot in range(s):
        for j in range(v):
            i = row_of(j, slot)
            entry = a[i, j] if slot <= 2 * d2 else 0.0
            col0, col1 = slot * v + j, s * v + slot * v + j          # flag 0, flag 1
            rest = math.sqrt(max(0.0, 1.0 - abs(entry) ** 2))
            o_a[col0, col0], o_a[col1, col0] = entry, rest
            o_a[col0, col1], o_a[col1, col1] = -rest, np.conj(entry)
            for flag in (0, 1):
                o_c[flag * s * v + slot * v + i, flag * s * v + slot * v + j] = 1.0
    h1 = np.array([[1, 1], [1, -1]]) / math.sqrt(2)
    ds = h1
    for _ in range(mq - 1):
        ds = np.kron(ds, h1)
    big_ds = np.kron(np.eye(2), np.kron(ds, np.eye(v)))
    u_a = big_ds @ o_c @ o_a @ big_ds
    block = u_a[:v, :v]
    return {"lattice": "4x4, U(1), D = 2, random phases", "column_qubits": mq,
            "U_A_unitarity_defect": float(np.abs(u_a @ u_a.conj().T - np.eye(dim)).max()),
            "largest_entry_of_M": e_max, "subnormalization": s * e_max,
            "block_minus_M_over_subnormalization": float(np.abs(block - m / (s * e_max)).max()),
            "norm_bound_am_plus_D": AM + d2}


# --------------------------------------------------------------------------- the count
def lookup_t(addresses):
    """Unary-iteration lookup, arXiv:1805.03662: 4 L - 4 T gates."""
    return 4 * (addresses - 1)


def erase_t(addresses):
    """Measurement-based erasure, arXiv:1902.02134 App. C: L/k + k Toffolis at k = sqrt(L), 4 T each as ANDs."""
    k = 2 ** round(0.5 * math.log2(addresses))
    return 4 * (math.ceil(addresses / k) + k)


def add_t(bits):
    """One b-bit addition into a phase-gradient register, arXiv:1709.06648: 4 b + O(1) T gates."""
    return 4 * bits


def count(v, bits=ANGLE_BITS):
    units_m = D * v * math.log2(v)
    alpha_m = AM + D
    rows = []
    for n_stage in (1, 3, 8):
        links = D * v
        t = n_stage * (lookup_t(links) + erase_t(links)) + 16 * add_t(bits)
        rows.append({"construction": "LCU", "lookups_per_query": n_stage, "addresses_per_lookup": links,
                     "t_per_query": t, "prefactor": t / units_m, "subnormalization": alpha_m,
                     "per_shot_t_over_model": t / units_m})
    slots = 2 ** 6                                         # 4 column-index qubits and 2 row-color qubits
    entries = v * 2 * D * NC * NC
    t = lookup_t(entries) + erase_t(entries) + 2 * add_t(bits)
    alpha_sa = slots * 0.5
    rows.append({"construction": "SA", "lookups_per_query": 1, "addresses_per_lookup": entries,
                 "t_per_query": t, "prefactor": t / units_m, "subnormalization": alpha_sa,
                 "per_shot_t_over_model": t / units_m * alpha_sa / alpha_m})
    return {"V": v, "units_D_V_log2V": units_m, "model_prefactor": 1.0, "model_subnormalization": alpha_m,
            "rows": rows}


def main():
    rng = np.random.default_rng(20261221)
    out = {"card": "R4-ch04-N10 item 1, 2026-12-21", "command": "python gauged_be_prefactor.py",
           "model": {"scaling_prefactor": 1.0, "unit": "D V log2 V T gates per block-encoding query of M",
                     "subnormalization": AM + D},
           "sources": {"sparse access": "arXiv:2203.10236 Theorem 4.1: U_A = D_s O_c O_A D_s block-encodes A/s, s = 2^m",
                       "entry scaling": "arXiv:2407.13080 Eq. 34: the entry is multiplied by the dimension of the "
                                        "column register (64 for the U(1) matrix)",
                       "lookup": "arXiv:1805.03662 Sec. III.A, III.C: 4 L - 4 T gates for L addresses",
                       "lookup erasure": "arXiv:1902.02134 App. C: L/k + k Toffolis",
                       "addition": "arXiv:1709.06648: 4 n + O(1) T gates into a phase-gradient register"},
           "angle_bits": ANGLE_BITS,
           "angle_bits_note": "the model's synthesis budget 3.369e-4 over 500 queries of 8 angles gives eps_rot = "
                              "2.9e-4 per rotation and log2(pi / eps_rot) = 13.4",
           "not_counted": "the shifts of O_c and the preparation of the 2 D + 1 weights, both O(log V) T gates per "
                          "query, and the QSVT phase rotations",
           "check_lcu": check_lcu(rng), "check_sparse_access": check_sparse_access(rng),
           "lattices": {name: count(v) for name, v in LATTICES.items()}}
    eps_rot = math.sqrt(3.369e-4 / (500 * 8))
    assert math.ceil(math.log2(math.pi / eps_rot)) == ANGLE_BITS
    assert out["check_lcu"]["hop_unitarity_defect"] < 1e-12 and out["check_lcu"]["combination_minus_M"] < 1e-12
    assert out["check_sparse_access"]["U_A_unitarity_defect"] < 1e-12
    assert out["check_sparse_access"]["block_minus_M_over_subnormalization"] < 1e-12
    # the gauged W = M^dag M of the 2028 comparison: two queries of the LCU encoding of M at V = 4^4
    v = 4 ** 4
    units_w = D * D * v * math.log2(v)
    m_rows = count(v)["rows"]
    out["gauged_W_4^4"] = {"units_D2_V_log2V": units_w, "model_prefactor": 1.0,
                           "rows": [{"construction": "LCU, product of the encodings of M^dag and M",
                                     "lookups_per_query_of_M": r["lookups_per_query"],
                                     "t_per_query_of_W": 2 * r["t_per_query"],
                                     "prefactor": 2 * r["t_per_query"] / units_w,
                                     "subnormalization": (0.4 + D) ** 2}
                                    for r in m_rows if r["construction"] == "LCU"]}
    (HERE / "gauged_be_prefactor.json").write_text(json.dumps(out, indent=1) + "\n")
    print("LCU check", json.dumps(out["check_lcu"]))
    print("SA check ", json.dumps(out["check_sparse_access"]))
    for name, lat in out["lattices"].items():
        print(f"\n{name}: D V log2 V = {lat['units_D_V_log2V']:.4g}, model prefactor 1, subnormalization {AM + D}")
        print("  construction lookups  addresses   T per query  prefactor  subnorm.  per-shot T / model")
        for r in lat["rows"]:
            print(f"  {r['construction']:12s} {r['lookups_per_query']:7d} {r['addresses_per_lookup']:10d} "
                  f"{r['t_per_query']:12.4g} {r['prefactor']:10.3f} {r['subnormalization']:9.2f} "
                  f"{r['per_shot_t_over_model']:10.2f}")
    print("\ngauged W at 4^4:", json.dumps(out["gauged_W_4^4"]["rows"]))
    print("wrote gauged_be_prefactor.json")


if __name__ == "__main__":
    main()
