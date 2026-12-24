"""Resource counts for A = 12 on 8^3 with the computed inputs, using first_quantized_scoping/scoping.py unchanged.

scoping.instance is run with three substitutions made in memory: the reference preparation, the overlap and gap, and the
product-formula step. Conventions are the report's (4 T per AND, 1 us per T, 0.1 ms per attempt, one machine).
Usage: c12_counts.py    writes c12_counts.json
"""
import json, math, os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "first_quantized_scoping"))
import scoping as sc                                                   # noqa: E402
G = sc.G
SLATER, DT = sc.slater, sc.dt_calibrated
load = lambda f: json.load(open(os.path.join(HERE, f)))                # noqa: E731


def hub_unitary():
    """One application of the hub-cluster preparation for three alphas, before amplification.
    Nucleon 4 of each cluster is uniform (Hadamards). Nine real loaders on 9 qubits (511 rotations). Nine modular 3-bit
    additions of three axes, 2 ANDs each. Three permutation registers of 6 signed terms (5 rotations each way) and three
    controlled swaps of 9 bits per species. AND of the 9 returned register bits."""
    return G(rot=9 * 511 + 3 * 2 * 5, tof=9 * 3 * 2 + 3 * 3 * 9 + 8)


def hub_prep(NA):
    """Amplitude amplification of the antisymmetric component, weight NA, then the merge of spin-up and spin-down registers
    into six antisymmetric protons (neutrons): a Dicke(6,3) state (20 rotations) and 9 controlled swaps of 9 bits."""
    m = max(0, math.ceil(math.pi / (4 * math.asin(math.sqrt(NA))) - 0.5))
    U = hub_unitary()
    return (2 * m + 1) * U + m * G(tof=8 + 128) + 2 * G(rot=20, tof=81), m


def momentum_measurement(A=12):
    """Total momentum of A nucleons on 8^3: QFT_8 and inverse per coordinate, one modular 3-bit addition per coordinate."""
    return G(rot=3 * A * 6, tof=3 * A * 2, fix=3 * A * 12)


def run(route="PF2", gamma2=0.1, gap=4.44, dt=None, prep=None, w_P=1.0):
    """prep: gate bundle replacing the Slater step. w_P < 1: that many preparations are measured for total momentum and
    only the P = 0 outcome goes on, so every attempt carries (1/w_P - 1) failed preparations (gamma2 is then the overlap
    after projection)."""
    base = prep if prep is not None else SLATER((3, 3, 3, 3))
    if prep is None and w_P == 1.0:
        sc.slater = SLATER
    else:
        eff = base if w_P == 1.0 else (1 / w_P) * (base + momentum_measurement())
        sc.slater = lambda *a, **k: eff
    sc.dt_calibrated = DT if dt is None else (lambda A, eps=None: dt)
    r = sc.instance("12C", route, gamma2=gamma2, gap=gap)
    sc.slater, sc.dt_calibrated = SLATER, DT
    one = r["T_deepest_circuit"] - (r["T_prep_deterministic"] - sc.T_of(base, r["rotations_deepest"]))
    return dict(route=route, gamma2=gamma2, gap=gap, dt=dt, LQ=r["register"]["total"], T_per_shot=one, T_filter=r["T_filter_per_attempt"],
                T_prep_with_repeats=r["T_prep_deterministic"], T_evolution=r["T_evolution"]["0.2"], T_step=r["T_per_step"],
                steps=(r.get("steps") or r.get("walk_queries"))["0.2"], T_expected=r["T_expected_per_accepted_shot"]["0.2"],
                attempts=1 / gamma2, first_d=r["wall_first_d"], campaign_yr=r["wall_campaign_yr"], eps_l=0.1 / one)


def main(inp):
    out = dict(inputs=inp, rows={})

    def add(name, **k):
        out["rows"][name] = r = run(**k)
        print(f"{name:58s} {r['route']:4s} g2 {r['gamma2']:.3g} gap {r['gap']:.3g} dt {r['dt']} LQ {r['LQ']} T/shot {r['T_per_shot']:.3g} "
              f"(filter {r['T_filter']:.3g}, evol {r['T_evolution']:.3g}) E[T] {r['T_expected']:.3g} first {r['first_d']:.1f} d campaign {r['campaign_yr']:.2f} yr")
    hub, m = hub_prep(inp["NA"])
    out["hub"] = dict(rounds=m, rotations=hub.rot, ands=hub.tof, T=sc.T_of(hub, 1e6))
    print("hub preparation", out["hub"])
    g2, g2lo, g2hi = inp["gamma2"]; gp, gplo, gphi = inp["gap"]; dt, dtlo, dthi = inp["dt"]
    add("yesterday (all assumed)")
    add("yesterday, GQSP", route="GQSP")
    d = inp["determinant"]
    add("computed overlap, best determinant, P measured", gamma2=d["g2_after_P0"], w_P=d["w0"])
    add("computed overlap, hub reference only", gamma2=g2, prep=hub)
    add("computed gap only", gap=gp)
    add("computed step only", dt=dt)
    for rt in ("PF2", "GQSP"):
        add(f"all computed, central, {rt}", route=rt, gamma2=g2, gap=gp, dt=dt if rt == "PF2" else None, prep=hub)
        add(f"all computed, unfavorable ends, {rt}", route=rt, gamma2=g2lo, gap=gplo, dt=dtlo if rt == "PF2" else None, prep=hub)
        add(f"all computed, favorable ends, {rt}", route=rt, gamma2=g2hi, gap=gphi, dt=dthi if rt == "PF2" else None, prep=hub)
    add("all computed, overlap 10 times smaller", gamma2=g2 / 10, gap=gp, dt=dt, prep=hub)
    add("all computed, chapter step rule kept (0.001)", gamma2=g2, gap=gp, dt=0.001, prep=hub)
    add("all computed, rigorous step bound", gamma2=g2, gap=gp, dt=sc.dt_bound(12), prep=hub)
    # thresholds for a five-year campaign with the other inputs central
    def solve(f, lo, hi):
        for _ in range(60):
            mid = math.sqrt(lo * hi)
            lo, hi = (mid, hi) if f(mid) > 5 else (lo, mid)
        return hi
    th = dict(gamma2=solve(lambda x: run(gamma2=x, gap=gp, dt=dt, prep=hub)["campaign_yr"], 1e-5, 0.99),
              gap=solve(lambda x: run(gamma2=g2, gap=x, dt=dt, prep=hub)["campaign_yr"], 1e-2, 50),
              dt=solve(lambda x: run(gamma2=g2, gap=gp, dt=x, prep=hub)["campaign_yr"], 1e-6, 1e-2))
    out["five_year_thresholds"] = th
    print("five-year thresholds", th)
    json.dump(out, open(os.path.join(HERE, "c12_counts.json"), "w"), indent=1)


if __name__ == "__main__":
    main(load("c12_inputs.json"))
