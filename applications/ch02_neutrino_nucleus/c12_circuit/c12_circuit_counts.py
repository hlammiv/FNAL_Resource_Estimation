"""Counts of the built circuits and the table of c12_refit_study/c12_refit_counts.py with them. Same inputs, 4 T per AND, erasure by
measurement, RUS rotations at eps_syn = 1e-2 per shot, 1 us per T, 10 us per layer, one machine, serial shots.
Usage: c12_circuit_counts.py [hamiltonian.json [inputs_folder]]
Writes c12_circuit_counts.json, or ..._retuned.json with a file, or ..._target.json with a folder as well.
With the folder the time grid is TAUS_TARGET (0.04, 0.10, 0.20 MeV^-1), without it the older 0.05, 0.10, 0.20.
The file sets s, s3, c2, c3. Only the angles change. The folder (../c12_target_study) holds c12_target_inputs.json and
reference_orbitals_A12.npy: overlap, gap, step, the weight of the reference in the symmetric sector and its orbitals.
"""
import json
import math
import os
import sys
sys.dont_write_bytecode = True
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); REFIT = os.path.join(HERE, "..", "c12_refit_study")
sys.path[:0] = [HERE, os.path.join(HERE, "..", "first_quantized_scoping"), os.path.join(HERE, "..", "c12_2033_study"), REFIT]
import scoping as sc                                                   # noqa: E402
import c12_counts as c1                                                # noqa: E402
import c12_refit_counts as hand                                        # noqa: E402
import potential as pot                                                # noqa: E402
import prep as pr                                                      # noqa: E402
from circ import Circ, lf, counts, depth                               # noqa: E402
from hand_layer import hand_layer                                      # noqa: E402
from kinetic import kinetic_layer                                      # noqa: E402

A, TH = 12, sc.T_HOP
LAYER_S, SHOTS_FIRST = 10e-6, 2 * math.ceil(2 * math.log(4 / .05) / .02 ** 2)   # 43,822: first result at the campaign tolerance 0.02 (card R6-ch02-02, 2026-12-25). Was sc.SHOTS_FIRST, 7,012 at 0.05
TAUS_TARGET = (0.04, 0.10, 0.20)                                       # time grid of the 12C target, whole steps of 0.004 (card R7-ch02-02, 2026-12-25). Was sc.TAUS
TAUS = sc.TAUS                                                         # 0.05, 0.10, 0.20 for the two older input sets. main() sets TAUS_TARGET for the target folder
ROT_LAYERS = 25                                                        # c_T = 24.0 to 25.0 here, rounded up
W = 0.000195                                                           # weight of the reference in the symmetric sector, set from the inputs in main()


class B:
    """Bundle: rotations, ANDs, exact T gates, reaction layers (T and measurement layers)."""
    def __init__(s, rot=0., tof=0., fix=0., dep=0.):
        s.rot, s.tof, s.fix, s.dep = rot, tof, fix, dep

    def __add__(s, o):
        return B(s.rot + o.rot, s.tof + o.tof, s.fix + o.fix, s.dep + o.dep)

    def __rmul__(s, k):
        return B(s.rot * k, s.tof * k, s.fix * k, s.dep * k)


def bundle(ops, dep=None, times=1):
    k = counts(ops)
    return B(k['rot'] * times, k['ands'] * times, k['t'] * times, dep or 0)


def from_g(g):
    return B(g.rot, g.tof, g.fix)


def shot(prep, step, V, estep, eV, ins, inp, halved):
    """One row. step, V: controlled layers of the filter. estep, eV: layers of the evolution. halved: forward and backward evolution in
    the two branches, thus half the steps, one extra potential layer and up to one extra step per filter cycle."""
    g2, gap, dt = inp
    dt = 0.2 / math.ceil(0.2 / dt - 1e-9)                              # whole number of steps in the longest time, as in scoping.py
    n, tf = sc.rodeo(gap, g2); nf = math.ceil(tf / dt - 1e-9)
    filt = (math.ceil(nf / 2) + n) * step + n * V + B(rot=2 * n, dep=ROT_LAYERS * n) if halved else nf * step + V + B(rot=n + 1)
    ev = {t: math.ceil(t / dt - 1e-9) * estep + eV + (B() if halved else B(rot=1)) for t in TAUS}
    deep = prep + filt + ins + ev[0.20]; ct = sc.c_T(deep.rot)
    T = lambda b: b.rot * ct + 4 * b.tof + b.fix                                                               # noqa: E731
    wall = lambda b: max(T(b) * 1e-6, b.dep * LAYER_S)                                                         # noqa: E731
    nab = sc.rodeo_cycles_before_abort(n) / n; at = 1 / g2

    def total(f):
        fail = f(prep) + nab * f(filt)
        return {t: (at - 1) * fail + f(prep) + f(filt) + f(ins) + f(ev[t]) for t in TAUS}
    eT, eW = total(T), {t: v + at * sc.T0_S for t, v in total(wall).items()}
    yr = 365.25 * 86400
    return dict(c_T=ct, rotations=deep.rot, ands=deep.tof, T_step=T(step), T_prep=T(prep), T_filter=T(filt), T_evolution=T(ev[0.20]),
                T_shot=T(deep), T_expected=eT[0.20], layers_shot=deep.dep, T_per_layer=T(deep) / deep.dep if deep.dep else None,
                segments={k: dict(T_s=T(b) * 1e-6, depth_s=b.dep * LAYER_S, layers=b.dep) for k, b in (("prep", prep), ("filter", filt), ("evolution", ev[0.20]))},
                first_d=SHOTS_FIRST * eW[0.10] / 86400, campaign_yr=2 * sc.SHOTS_PER_EST * sum(eW.values()) / yr,
                eps_l=0.1 / T(deep), filter_cycles=n, filter_steps=nf)


def layout(name, build, R, kin_group, cap, parallel, orbs, p, zero_group=None, sharing=True):
    """Step, preparation and register of one point. R: rotations in flight, one synthesis ancilla each. kin_group: rotations
    summed at once in the kinetic layer. cap: lookup ancillas. parallel: species prepared at once. sharing: see circ.depth."""
    ngrad = 1
    coords = [[3 * i + k for k in range(3)] for i in range(3 * A)]
    V = build(p); K = Circ(V.inputs); kinetic_layer(K, coords, TH * p['dt'], lf(9 * A), kin_group)
    d = lambda ops: depth(ops, ROT_LAYERS, R, exclusive=not sharing)['total']                                             # noqa: E731
    two = V.ops + K.ops + V.ops; one = d(V.ops); dstep = d(two) - one
    step, v = bundle(V.ops + K.ops, dstep), bundle(V.ops, one)
    s, P, anc, G = pr.species(orbs, cap=cap, ngrad=ngrad); ds = d(s.ops)
    U = bundle(s.ops, ds * 4 / parallel, 4)
    refl, zero = pr.symmetric_reflection(A), pr.zero_reflection(group=zero_group); m, ok = pr.rounds(W)
    rr = bundle(refl.ops, d(refl.ops)) + bundle(zero.ops, d(zero.ops))
    prep = (2 * m + 1) * U + m * rr + B(rot=4 * 12)                     # and the phase gradient states
    look = s.n - 27 - 2 - ngrad * 12
    # potential: positions, control, held ancillas, synthesis. preparation: positions, 8 swap ancillas, `parallel` species at a time.
    lqV = 9 * A + 1 + (V.peak - V.inputs) + R; lqK = 9 * A + 1 + (K.peak - K.inputs) + R
    lqP = 9 * A + 8 + parallel * (ngrad * 12 + look + ngrad); lqR = max(refl.peak + 8, zero.peak) + 12 * parallel + R
    kv = counts(V.ops)
    info = dict(name=name, V=dict(kv, held=V.peak - V.inputs, layers=one, T=kv['ands'] * 4 + ROT_LAYERS * kv['rot']),
                K=dict(counts(K.ops), held=K.peak - K.inputs, layers=d(K.ops), T=4 * counts(K.ops)['ands'] + counts(K.ops)['t'] + ROT_LAYERS * counts(K.ops)['rot']),
                step_layers=dstep, orbital_step=dict(counts(s.ops), lookup_ancillas=look, layers=ds),
                symmetric_reflection=dict(counts(refl.ops), layers=d(refl.ops)), zero_reflection=dict(counts(zero.ops), layers=d(zero.ops)),
                amplification=dict(rounds=m, success=ok), LQ=dict(potential=lqV, kinetic=lqK, preparation=lqP, reflection=lqR, total=max(lqV, lqK, lqP, lqR)),
                rotations_in_flight=R)
    return dict(step=step, V=v, prep=prep, U=U, refl=rr, K=bundle(K.ops, d(K.ops))), info


def main():
    p = dict(pot.PARAMS)
    if len(sys.argv) > 1:
        h = json.load(open(sys.argv[1]))["parameters"]; p.update({k: float(h[k]) for k in ("s", "s3", "c2", "c3")})
        assert abs(h["t"] - TH) < 1e-9, "another hopping: set TH"
    global W, TAUS
    src = sys.argv[2] if len(sys.argv) > 2 else None
    TAUS = TAUS_TARGET if src else sc.TAUS
    inp = json.load(open(os.path.join(src, "c12_target_inputs.json") if src else os.path.join(REFIT, "c12_refit_inputs.json"))); out = dict(parameters=p, inputs=inp)
    orbs = np.load(os.path.join(src or REFIT, "reference_orbitals_A12.npy")).reshape(3, -1); W = inp["w"]
    g, e, d = inp["gamma2"], inp["gap"], inp["dt"]
    cases = {"central": (g[0], e[0], d[0]), "unfavorable ends": (g[1], e[1], d[1]), "favorable ends": (g[2], e[2], d[2]),
             "step 0.001": (g[0], e[0], 0.001), "overlap ten times smaller": (g[0] / 10, e[0], d[0]), "gap 1.1 MeV": (g[0], 1.1, d[0])}
    if src:
        cases["step 0.001, unfavorable overlap and gap"] = (g[1], e[1], 0.001)

    # 1. the hand count, as counted and as built
    hc, items = hand_layer(A, p); k = counts(hc.ops); lay, held = hand.smeared_layer()
    out["hand_check"] = dict(counted=dict(ands=lay.tof, rot_controlled=lay.rot, held=held), built=dict(ands=k['ands'], rot=k['rot'], rot_controlled=2 * k['rot'],
                             held=hc.peak - hc.inputs, ands_per_nucleon={a: b / A for a, b in items.items()}))
    print("hand count", out["hand_check"])

    # 2. tradeoff
    tab = pot.segment_table(A, p); out["tradeoff"] = []
    forms = [("one pair at a time", lambda q: pot.counter_layer(A, q, 1, control=True)), ("two pairs at a time", lambda q: pot.counter_layer(A, q, 2, control=True)),
             ("four pairs at a time", lambda q: pot.counter_layer(A, q, 4, control=True)), ("one nucleon at a time", lambda q: pot.stored_layer(A, q, [[i] for i in range(A)], control=True))]
    for bud in (700, 870, 1500, 5000):
        bt = pot.best_batches(A, tab, bud)
        forms.append((f"batches {'+'.join(str(len(x)) for x in bt)}", lambda q, bt=bt: pot.stored_layer(A, q, bt, control=True)))
    for name, f in forms:
        c = f(p); k = counts(c.ops); r = dict(name=name, ands=k['ands'], rot=k['rot'], held=c.peak - c.inputs, T=4 * k['ands'] + ROT_LAYERS * k['rot'], cnot=k['cnot'])
        for R in (4, 8, 16):
            r[f"layers_{R}"] = depth(c.ops, ROT_LAYERS, R)['total']
        out["tradeoff"].append(r); print(r)

    # 3. three complete points
    pts = {"best": layout("one nucleon at a time", forms[3][1], 12, None, 10 ** 9, 4, orbs, p),
           "compact": layout("four pairs at a time", forms[2][1], 8, 36, 97, 1, orbs, p, 12),
           "smallest": layout("one pair at a time", forms[0][1], 4, 36, 0, 1, orbs, p, 12)}
    pts["fewest T"] = layout(forms[5][0], forms[5][1], 12, None, 10 ** 9, 4, orbs, p)
    pts["best, one gate per qubit and layer"] = layout("one nucleon at a time", forms[3][1], 12, None, 10 ** 9, 4, orbs, p, sharing=False)
    ins = B(fix=16, dep=8)                                              # two controlled exp(i q x), each a controlled T, S and Z
    # The constant stands at three units of momentum, the insertion since card MD1223-98-1 (2026-12-25). With q = 2 pi n / 8 per site and
    # x = b0 + 2 b1 + 4 b2 the phase is exp(i pi n / 4) on b0, exp(i pi n / 2) on b1 and exp(i pi n) on b2. n = 1: T, S and Z. n = 3: T cubed,
    # S cubed and Z. Controlled, T or T cubed is one AND and one T gate (5 T), S or S cubed is three T gates and Z is a Clifford gate:
    # 8 T per insertion at n = 1 and at n = 3. Checked gate by gate in estimates/tests/test_ch02_nu_nucleus.py.
    out["points"] = {n: i for n, (b, i) in pts.items()}
    for n, i in out["points"].items():
        print(n, json.dumps(i, default=float))

    # 4. the table
    old = from_g(sc.kinetic_layer(A)); hp, _ = hand.prep_amplified(inp["w"]); hV, hP = from_g(lay), from_g(hp); hins = from_g(sc.insertion())
    hrow = lambda c: shot(hP, hV + old, hV, hV + old, hV, hins, c, False)                                      # noqa: E731
    out["hand_table"] = {n: dict(hrow(c), LQ=842) for n, c in cases.items()}
    out["table"] = {q: {n: dict(shot(b["prep"], b["step"], b["V"], b["step"], b["V"], ins, c, True), LQ=i["LQ"]["total"]) for n, c in cases.items()}
                    for q, (b, i) in pts.items()}
    b, _ = pts["best"]; c = cases["central"]; two = lambda x: B(2 * x.rot, x.tof, x.fix)                       # noqa: E731
    nodep = lambda x: B(x.rot, x.tof, x.fix)                                                                   # noqa: E731
    Vb, Kb = nodep(b["V"]), nodep(b["K"])
    out["waterfall_central"] = {
        "hand count": hrow(c),
        "potential layer built, still two rotations per controlled phase": shot(hP, two(Vb) + old, two(Vb), two(Vb) + old, two(Vb), hins, c, False),
        "and kinetic layer built": shot(hP, two(Vb) + two(Kb), two(Vb), two(Vb) + two(Kb), two(Vb), hins, c, False),
        "and one rotation per controlled phase": shot(hP, Vb + Kb, Vb, Vb + Kb, Vb, hins, c, False),
        "and half the filter steps": shot(hP, Vb + Kb, Vb, Vb + Kb, Vb, ins, c, True),
        "and reference by table lookup": shot(nodep(b["prep"]), Vb + Kb, Vb, Vb + Kb, Vb, ins, c, True)}
    for n, r in out["waterfall_central"].items():
        print(f"{n:66s} T/shot {r['T_shot']:.3g} prep {r['T_prep']:.3g} filter {r['T_filter']:.3g} evol {r['T_evolution']:.3g} step {r['T_step']:.4g}")
    for q, t in [("hand", out["hand_table"])] + list(out["table"].items()):
        for n, r in t.items():
            print(f"{q:9s} {n:26s} LQ {r['LQ']} T/step {r['T_step']:.3g} T/shot {r['T_shot']:.3g} (prep {r['T_prep']:.3g} filt {r['T_filter']:.3g} ev {r['T_evolution']:.3g}) E[T] {r['T_expected']:.3g} "
                  f"T/layer {r['T_per_layer'] or 0:.1f} first {r['first_d']:.2f} d campaign {r['campaign_yr']:.3f} yr eps_l {r['eps_l']:.1e} c_T {r['c_T']:.1f}")
            if q != "hand" and n == "central":
                print("      ", {k: {a: round(x, 2) for a, x in v.items()} for k, v in r['segments'].items()})
    json.dump(out, open(os.path.join(HERE, "c12_circuit_counts_target.json" if src else "c12_circuit_counts_retuned.json" if len(sys.argv) > 1 else "c12_circuit_counts.json"), "w"), indent=1, default=float)


if __name__ == "__main__":
    main()
