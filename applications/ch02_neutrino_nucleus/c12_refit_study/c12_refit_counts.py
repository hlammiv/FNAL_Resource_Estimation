"""Counts for A = 12 on 8^3 with the smeared two- plus three-body model, in the conventions of first_quantized_scoping/scoping.py.

V = c2 sum_n e2(n) + c3 sum_n e3(n), e2 and e3 the pair and triple sums of the smeared densities (s = 0.3 and s3 = 0.4). It is
diagonal in position. The potential layer is recounted here from per-particle sums:
  m_i = other nucleons on the site of i, w_i = nucleons at distance one from i, p_i, a_i = nucleons at d^2 = 2 and at (2,0,0),
  w_ie = nucleons other than i at distance one from the site r_i + e (six e):
  sum e2 = sum_i [ (1+6s^2) m_i + 2s w_i + 2s^2 p_i + s^2 a_i ] / 2
  sum e3 = sum_i [ C(m_i,2)/3 + s3 w_i m_i / 2 + s3^2 C(w_i,2) + s3^3 sum_e C(w_ie,2) / 3 ]
check_identity() tests this against the site sum. The circuit is a construction-level count, not compiled.
Usage: c12_refit_counts.py       reads c12_refit_inputs.json, writes c12_refit_counts.json
"""
import json, math, os, sys
sys.dont_write_bytecode = True
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "first_quantized_scoping"), os.path.join(HERE, "..", "c12_2033_study")]
import scoping as sc                                                   # noqa: E402
import c12_counts as c1                                                # noqa: E402
G, A = sc.G, 12
S, S3 = 0.3, 0.4


def check_identity(ntest=200, L=8):
    rng = np.random.default_rng(0); worst = 0
    E = [(0, 0, 0)] + [tuple(int(v) for v in s * np.eye(3, dtype=int)[k]) for k in range(3) for s in (1, -1)]
    for _ in range(ntest):
        r = rng.integers(0, 3, size=(A, 3)) if _ % 2 else rng.integers(0, L, size=(A, 3))
        r = np.array(r)
        rt = {}
        for q in r:
            for e in E:
                n = tuple((q + e) % L); rt.setdefault(n, []).append(e == (0, 0, 0))
        e2 = e3 = 0.0
        for f in rt.values():
            m, w = sum(f), len(f) - sum(f); C = math.comb
            e2 += C(m, 2) + S * m * w + S * S * C(w, 2); e3 += C(m, 3) + S3 * w * C(m, 2) + S3 ** 2 * m * C(w, 2) + S3 ** 3 * C(w, 3)
        d1 = lambda a, b: np.minimum((a - b) % L, (b - a) % L)         # noqa: E731
        p2 = p3 = 0.0
        for i in range(A):
            o = [d1(r[j], r[i]) for j in range(A) if j != i]
            m = sum(v.sum() == 0 for v in o); w = sum(v.sum() == 1 for v in o)
            p = sum((v ** 2).sum() == 2 for v in o); a = sum((v ** 2).sum() == 4 and v.max() == 2 for v in o)
            p2 += ((1 + 6 * S * S) * m + 2 * S * w + 2 * S * S * p + S * S * a) / 2
            we = [sum(d1(r[j], (r[i] + e) % L).sum() == 1 for j in range(A) if j != i) for e in E[1:]]
            p3 += math.comb(m, 2) / 3 + S3 * w * m / 2 + S3 ** 2 * math.comb(w, 2) + S3 ** 3 * sum(math.comb(v, 2) for v in we) / 3
        worst = max(worst, abs(e2 - p2), abs(e3 - p3))
    return worst


def smeared_layer(A=12):
    """ANDs at 4 T, uncompute measured, rotations controlled (two each)."""
    j = A - 1
    diff = 2 * 6 * j                         # r_j - r_i in place, three 3-bit modular subtractions of 2 ANDs, and the reverse
    axis = 15 * j                            # flags d = 0, +-1, 2, -2 (mod 8) on each axis
    combo = 34 * j                           # the 25 displacements with |d|_1 <= 2
    count = (8 + 8 + 6 * 8 + 2 * 8)          # Hamming weights of 11 flags: m, w, six w_e, and p, a
    binom = 6 * 12 + 12 + 1 + 12             # C(w_e,2), C(w,2), C(m,2), w m
    rot = 6 * 6 + 10 + 3 + 5 + 4 + 4         # phases on those registers
    held = (15 + 34) * j + count + binom     # flags and counters alive at once
    return G(rot=2 * rot * A, tof=A * (diff + axis + combo + count + binom)), held


def prep_amplified(w):
    """Slater step for four species of three (scoping.slater), then amplitude amplification of the component with zero total
    momentum and trivial cubic symmetry, weight w. Each round: two preparations and one reflection. The reflection uses the
    Fourier transforms of c12_counts.momentum_measurement twice, 48 cubic operations controlled on a six-qubit register
    (72 controlled swaps of 3-bit registers and 36 controlled negations of 2 ANDs, both ways) and two multi-controlled phases."""
    base = c1.SLATER((3, 3, 3, 3), k=9)
    m = max(0, math.ceil(math.pi / (4 * math.asin(math.sqrt(w))) - 0.5))
    refl = 2 * c1.momentum_measurement() + G(tof=2 * (72 * 3 + 36 * 2) + 2 * 130, rot=2)
    return (2 * m + 1) * base + m * refl, m


def main():
    inp = json.load(open(os.path.join(HERE, "c12_refit_inputs.json"))); out = dict(inputs=inp, identity_error=check_identity(), rows={})
    print("site sum against per-particle sum, largest difference", out["identity_error"])
    layer, held = smeared_layer(); old = sc.potential_layer
    lq = 9 * A + held + 8 + 6 + 4            # positions (species fixed, no spin qubit), held flags, ladder, symmetry register, control and flags
    prep, m = prep_amplified(inp["w"]); out.update(potential=dict(ands=layer.tof, rot=layer.rot), LQ=lq, amplification_rounds=m)
    onsite = old(A)
    print(f"potential layer {layer.tof:.0f} ANDs + {layer.rot:.0f} rotations (on-site model {onsite.tof:.0f} + {onsite.rot:.0f}); LQ {lq}; {m} rounds")
    sc.potential_layer = lambda A, **k: smeared_layer(A)[0]

    def add(name, **k):
        r = c1.run(prep=prep, **k); r["LQ"] = lq; out["rows"][name] = r
        print(f"{name:44s} g2 {k['gamma2']:.2f} gap {k['gap']} dt {k['dt']} LQ {lq} T/step {r['T_step']:.3g} T/shot {r['T_per_shot']:.3g} (prep {r['T_prep_with_repeats']:.3g} filter "
              f"{r['T_filter']:.3g} evol {r['T_evolution']:.3g}) E[T] {r['T_expected']:.3g} eps_l {r['eps_l']:.1e} first {r['first_d']:.1f} d campaign {r['campaign_yr']:.2f} yr")
    g, e, d = inp["gamma2"], inp["gap"], inp["dt"]
    add("central", gamma2=g[0], gap=e[0], dt=d[0])
    add("unfavorable ends", gamma2=g[1], gap=e[1], dt=d[1])
    add("favorable ends", gamma2=g[2], gap=e[2], dt=d[2])
    add("central, step 0.001", gamma2=g[0], gap=e[0], dt=0.001)
    add("central, overlap 10 times smaller", gamma2=g[0] / 10, gap=e[0], dt=d[0])
    add("central, gap 1.1 MeV", gamma2=g[0], gap=1.1, dt=d[0])
    sc.potential_layer = old
    json.dump(out, open(os.path.join(HERE, "c12_refit_counts.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
