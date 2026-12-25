"""Counts for the frozen target Hamiltonian. The model form is that of ../c12_refit_study, so its construction-level potential
layer and its symmetric preparation are imported and only the inputs change. Reads c12_target_inputs.json, writes c12_target_counts.json."""
import importlib.util, json, math, os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); p = os.path.join(HERE, "..", "c12_refit_study"); sys.path.insert(0, p)
import c12_refit_counts as rc                                          # noqa: E402
c1, sc = rc.c1, rc.sc
inp = json.load(open(os.path.join(HERE, "c12_target_inputs.json"))); out = dict(inputs=inp, rows={})
layer, held = rc.smeared_layer(); lq = 9 * rc.A + held + 8 + 6 + 4; old = sc.potential_layer; sc.potential_layer = lambda A, **k: rc.smeared_layer(A)[0]


def case(name, w, gamma2, gap, dt, show=True):
    prep, m = rc.prep_amplified(w); r = c1.run(prep=prep, gamma2=gamma2, gap=gap, dt=dt); r.update(LQ=lq, rounds=m, w=w)
    if show:
        out["rows"][name] = r
        print(f"{name:46s} w {w:.3g} ({m} rounds) g2 {gamma2:.2f} gap {gap:g} dt {dt:g} | LQ {lq} T/step {r['T_step']:.3g} T/shot {r['T_per_shot']:.3g} (prep {r['T_prep_with_repeats']:.3g} filter {r['T_filter']:.3g} "
              f"evol {r['T_evolution']:.3g}) E[T] {r['T_expected']:.3g} eps_l {r['eps_l']:.1e} first {r['first_d']:.1f} d campaign {r['campaign_yr']:.2f} yr")
    return r["campaign_yr"]


w, g, e, d = inp["w"], inp["gamma2"], inp["gap"], inp["dt"]
case("central", w, g[0], e[0], d[0]); case("unfavorable ends together", w, g[1], e[1], d[1]); case("favorable ends together", w, g[2], e[2], d[2])
case("unfavorable overlap only", w, g[1], e[0], d[0]); case("unfavorable gap only", w, g[0], e[1], d[0]); case("unfavorable step only", w, g[0], e[0], d[1])
case("step 0.001", w, g[0], e[0], 0.001); case("unfavorable overlap and gap, step 0.001", w, g[1], e[1], 0.001)


def edge(f, lo, hi):                                                    # f(lo) above five years, f(hi) below
    for _ in range(50):
        mid = math.sqrt(lo * hi); lo, hi = (mid, hi) if f(mid) > 5 else (lo, mid)
    return hi


out["five_year_limits"] = dict(overlap2=edge(lambda x: case("", w, x, e[0], d[0], False), 1e-3, 0.99), gap=edge(lambda x: case("", w, g[0], x, d[0], False), 1e-2, 50), dt=edge(lambda x: case("", w, g[0], e[0], x, False), 1e-5, 1e-2),
                               gap_unfavorable_others=edge(lambda x: case("", w, g[1], x, d[1], False), 1e-2, 50))
print("five-year limits, one input at a time, others central:", out["five_year_limits"]); sc.potential_layer = old
json.dump(out, open(os.path.join(HERE, "c12_target_counts.json"), "w"), indent=1)
