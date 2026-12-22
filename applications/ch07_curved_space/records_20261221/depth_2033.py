"""Rotation layers and T-depth of the 2033 step, derived from the model's step structure
(cards R4-ch07-N03 and R4-ch07-S05, 2026-12-21).

The model's 2033 T-depth was 27 to 92 rotation layers per step, taken from factory.json, which no longer exists.
This script builds one Trotter step of the 5^3 instance as an explicit list of rotations with the qubits each one
acts on, from the term structure of estimates.ch07_curved_space (step_terms), and derives three things.

1. Plain synthesis, the model printed until 2026-12-21. A greedy schedule in circuit order puts each rotation in
   the first layer after the last gate on its qubits. It is run with no limit on the rotations in one layer and
   with at most 50 and 30 in one layer, the N_anc allowance (one synthesis ancilla per rotation in flight, the
   rule of the 2028 depth input). Hop strings are scheduled twice: with their Jordan-Wigner tails occupying every
   qubit between the two modes, and with only the two end modes occupied.
2. The equal-angle sets of the phasing model (card R4-ch07-S05). Every rotation carries the label of its set.
   The script checks that the members of each set act on disjoint qubits or modes, cuts each set into groups of
   32, and compares the synthesized rotations, ANDs, groups and AND layers per step with the model.
3. The T-depth and F* that follow, beside the model's values.

A greedy schedule is a valid schedule and not an optimum. Wall times are serial on one machine.

Command, from this folder, about a minute:
    python3 depth_2033.py > depth_2033.txt
Writes depth_2033.json.
"""
import json
import math
import sys
from dataclasses import replace
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))   # repository root
from estimates import ch07_curved_space as c   # noqa: E402
from estimates.common import Stated   # noqa: E402


def hop_entries(r=1.0):
    """(a, b) of the nonzero entries of gamma^0 (r - gamma_i), per direction, as in c.wilson_hop_nonzeros."""
    s = [((0, 1), (1, 0)), ((0, -1j), (1j, 0)), ((1, 0), (0, -1))]
    g0 = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, -1, 0], [0, 0, 0, -1]]
    out = []
    for si in s:
        gi = [[0] * 4 for _ in range(4)]
        for x in range(2):
            for y in range(2):
                gi[x][2 + y] = si[x][y]
                gi[2 + x][y] = -si[x][y]
        m = [[r * (x == y) - gi[x][y] for y in range(4)] for x in range(4)]
        prod = [[sum(g0[x][z] * m[z][y] for z in range(4)) for y in range(4)] for x in range(4)]
        out.append([(x, y) for x in range(4) for y in range(4) if abs(prod[x][y]) > 1e-12])
    return out


def build_step(L=5, n=4):
    """One step D [C B C_reversed] of the 2033 instance: a list of (kind, qubits, tail_qubits, label, colour).
    kind is 'rot' for a synthesized rotation and 'cl' for a Clifford or exact-T gate that only orders the qubits.
    Scalar qubit (x, q) is 4x + q, fermion mode (x, a) is 4V + 4x + a, Jordan-Wigner order by that index."""
    V = L ** 3
    site = lambda ix, iy, iz: ((ix % L) * L + (iy % L)) * L + (iz % L)
    coords = [(ix, iy, iz) for ix in range(L) for iy in range(L) for iz in range(L)]
    sq = lambda x, q: n * x + q
    fm = lambda x, a: n * V + 4 * x + a
    nb = lambda xyz, d: site(*[xyz[i] + (i == d) for i in range(3)])
    colour = lambda xyz, d: 2 if (L % 2 and xyz[d] == L - 1) else xyz[d] % 2
    pairs = [(q, p) for q in range(n) for p in range(q + 1, n)]

    def diag():
        ops = []
        for q, p in pairs:
            ops += [("rot", (sq(x, q), sq(x, p)), (), f"site_zz_{q}{p}", 0) for x in range(V)]
        ops += [("rot", tuple(sq(x, q) for q in range(n)), (), "site_zzzz", 0) for x in range(V)]
        for d in range(3):
            for q in range(n):
                for p in range(n):
                    ops += [("rot", (sq(site(*xyz), q), sq(nb(xyz, d), p)), (), f"link{d}_zz_{q}{p}",
                             colour(xyz, d) if q == p else 0) for xyz in coords]
        for a in range(4):
            ops += [("rot", (fm(x, a),), (), f"mass_{a}", 0) for x in range(V)]
        for q in range(n):
            for a in range(4):
                ops += [("rot", (sq(x, q), fm(x, a)), (), f"yukawa_{q}{a}", 0) for x in range(V)]
        return ops

    def hop():
        ops = []
        for d, ent in enumerate(hop_entries()):
            for a, b in ent:
                for st in range(2):
                    for xyz in coords:
                        m1, m2 = fm(site(*xyz), a), fm(nb(xyz, d), b)
                        tail = tuple(range(min(m1, m2) + 1, max(m1, m2)))
                        ops.append(("rot", (m1, m2), tail, f"hop{d}_{a}{b}_{st}", colour(xyz, d) if a == b else 0))
        return ops

    def qft(tag):
        ops = []
        for i in range(n):
            for j in range(i + 1, n):
                if j - i == 1:                      # controlled-S: exact T gates, no synthesized rotation
                    ops += [("cl", (sq(x, i), sq(x, j)), (), "", 0) for x in range(V)]
                else:                               # controlled-R_k, k >= 3: three R_z
                    lab = f"{tag}_cr_{i}{j}"
                    ops += [("rot", (sq(x, i),), (), lab + "_c", 0) for x in range(V)]
                    ops += [("rot", (sq(x, j),), (), lab + "_t", 0) for x in range(V)]
                    ops += [("cl", (sq(x, i), sq(x, j)), (), "", 0) for x in range(V)]
                    ops += [("rot", (sq(x, j),), (), lab + "_u", 0) for x in range(V)]
                    ops += [("cl", (sq(x, i), sq(x, j)), (), "", 0) for x in range(V)]
        return ops

    def pi2():
        ops = []
        for q, p in pairs:
            ops += [("rot", (sq(x, q), sq(x, p)), (), f"pi2_zz_{q}{p}", 0) for x in range(V)]
        return ops

    h = hop()
    blocks = dict(diag=diag(), hop=h, qft=qft("qft_inv") + qft("qft"), pi2=pi2())
    step = blocks["diag"] + h + qft("qft_inv") + blocks["pi2"] + qft("qft") + [
        (k, q, t, lab + "_back" if lab else lab, col) for k, q, t, lab, col in reversed(h)]
    return step, blocks, 2 * n * V


def layers(step, n_qubits, n_steps, cap=None, tails=False):
    """Rotation layers of n_steps copies of the step under the greedy schedule."""
    d = [0] * n_qubits
    load = {}
    for _ in range(n_steps):
        for kind, qs, tail, _, _ in step:
            touched = qs + tail if tails else qs
            v = max(d[q] for q in touched)
            if kind == "rot":
                v += 1
                if cap is not None:
                    while load.get(v, 0) >= cap:
                        v += 1
                    load[v] = load.get(v, 0) + 1
            for q in touched:
                d[q] = v
    return max(d)


if __name__ == "__main__":
    a = c.Assumptions()
    plain = c.model(replace(a, hwp_2033=Stated(0, "record", "plain synthesis")), "2033").intermediates
    new = c.model(a, "2033").intermediates
    st = c.step_terms(a, "2033")
    step, blocks, nq = build_step()
    n_rot = sum(1 for o in step if o[0] == "rot")
    assert n_rot == plain["per_step_rotations"] == 24375
    for name, key, mult in (("diag", "diag_block", 1), ("hop", "hop_block", 1), ("qft", "qft_pair_rot", 1),
                            ("pi2", "pi2_block", 1)):
        assert sum(1 for o in blocks[name] if o[0] == "rot") == st[key], name
    busiest = [0] * nq
    for kind, qs, _, _, _ in step:
        if kind == "rot":
            for q in qs:
                busiest[q] += 1
    out = dict(card="R4-ch07-N03, R4-ch07-S05", date="2026-12-21", rotations_per_step=n_rot,
               rotations_on_busiest_scalar_qubit=max(busiest[:nq // 2]),
               rotations_on_busiest_fermion_qubit=max(busiest[nq // 2:]))

    # ---- 1. plain synthesis: greedy rotation layers per step in steady state (third step minus second)
    t_rot, n_total, t_shot = plain["t_per_rotation"], 20500, plain["t_per_shot"][0]
    sched = {}
    for name, kw in (("no_limit_end_modes", dict()), ("no_limit_jw_tails", dict(tails=True)),
                     ("cap_50_end_modes", dict(cap=50)), ("cap_30_end_modes", dict(cap=30)),
                     ("cap_50_jw_tails", dict(cap=50, tails=True)), ("cap_30_jw_tails", dict(cap=30, tails=True))):
        l2, l3 = layers(step, nq, 2, **kw), layers(step, nq, 3, **kw)
        per = l3 - l2
        sched[name] = dict(layers_per_step=per, t_depth_per_shot=per * t_rot * n_total,
                           f_star=t_shot / (per * t_rot * n_total))
    out["plain_schedules"] = sched
    out["plain_model_record"] = dict(layers_per_step=list(a.t_depth_layers_per_step_2033.value),
                                     t_depth_per_shot=list(plain["t_depth_per_shot"]), f_star=list(plain["f_star"]),
                                     rotations_in_flight_needed=[math.ceil(n_rot / l) for l in
                                                                 a.t_depth_layers_per_step_2033.value],
                                     n_anc=list(a.n_anc.value), source="factory.json, not on record")
    out["plain_lower_bound_layers_at_n_anc"] = [math.ceil(n_rot / 50), math.ceil(n_rot / 30)]

    # ---- 2. the equal-angle sets of the phasing model
    k = int(a.hwp_group_size.lo)
    sets = {}
    for kind, qs, _, lab, col in step:
        if kind == "rot":
            sets.setdefault((lab, col), []).append(qs)
    worst_overlap = 0
    for key, members in sets.items():
        flat = [q for qs in members for q in qs]
        worst_overlap = max(worst_overlap, len(flat) - len(set(flat)))
    assert worst_overlap == 0, "a set has two rotations on one qubit or mode"
    sizes = [len(m) for m in sets.values()]
    hc = c.hwp_count(sizes, k)
    out["phasing_sets"] = dict(n_sets=len(sets), sizes={str(s_): sizes.count(s_) for s_ in sorted(set(sizes))},
                               members_share_a_qubit=False, synth_per_step=hc["synth"], ands_per_step=hc["ands"],
                               groups_per_step=hc["groups"], and_layers_per_step=hc["and_layers"],
                               model=dict(synth_per_step=new["per_step_synth_rotations"],
                                          ands_per_step=new["per_step_ands"], groups_per_step=new["per_step_groups"],
                                          and_layers_per_step=new["per_step_and_layers"]))
    assert (hc["synth"], hc["ands"], hc["groups"], hc["and_layers"]) == (
        new["per_step_synth_rotations"], new["per_step_ands"], new["per_step_groups"], new["per_step_and_layers"])

    # ---- 3. T-depth of the phasing model: one group in flight, groups in sequence
    tr = new["t_per_rotation"]
    cs_layers = 2 * st["cs_per_qft"] * a.t_per_controlled_s.lo
    d_step = hc["groups"] * tr + hc["and_layers"] + cs_layers
    out["phasing_depth"] = dict(
        groups_in_flight=new["hwp_groups_in_flight"], t_per_rotation=tr, adder_layers_k32=c.hwp_adder_layers(32),
        t_layers_per_step=d_step, meas_layers_per_step=hc["and_layers"],
        t_depth_per_shot_steps_only=d_step * (n_total + 50), model_t_depth_per_shot=new["t_depth_per_shot"][0],
        model_meas_layers_per_shot=new["meas_layers_per_shot"], model_f_star=new["f_star"][0],
        model_t_per_shot=new["t_per_shot"][0], model_wall_per_shot_s=new["t_shot_s"],
        model_wall_per_shot_t_limited_s=new["t_shot_t_limited_s"])
    json.dump(out, open(HERE / "depth_2033.json", "w"), indent=1)

    print("2033 step of the 5^3 instance, from the model's term structure")
    print(f"  rotations per step {n_rot}, on the busiest scalar qubit {out['rotations_on_busiest_scalar_qubit']}, "
          f"on the busiest fermion qubit {out['rotations_on_busiest_fermion_qubit']}")
    print("\n1. plain synthesis (the model until 2026-12-21): greedy rotation layers per step")
    print("   schedule                 layers/step   T-depth/shot    F*")
    for name, v in sched.items():
        print(f"   {name:24s} {v['layers_per_step']:8d}     {v['t_depth_per_shot']:.3e}   {v['f_star']:8.1f}")
    r = out["plain_model_record"]
    print(f"   model (factory.json)     {r['layers_per_step'][0]:5d}-{r['layers_per_step'][1]:<5d}  "
          f"{r['t_depth_per_shot'][0]:.2e}-{r['t_depth_per_shot'][1]:.2e}  {r['f_star'][0]:.0f}-{r['f_star'][1]:.0f}")
    print(f"   27 and 92 layers need {r['rotations_in_flight_needed'][0]} and {r['rotations_in_flight_needed'][1]} "
          f"rotations in one layer. N_anc holds {r['n_anc'][0]} to {r['n_anc'][1]}.")
    print("\n2. equal-angle sets of the phasing model (card R4-ch07-S05)")
    p = out["phasing_sets"]
    print(f"   {p['n_sets']} sets per step, sizes {p['sizes']}, no two members of a set share a qubit or mode")
    print(f"   per step: {p['synth_per_step']} synthesized rotations, {p['ands_per_step']} ANDs, "
          f"{p['groups_per_step']} groups, {p['and_layers_per_step']} AND layers. The model has the same.")
    d = out["phasing_depth"]
    print("\n3. T-depth of the phasing model, one group in flight")
    print(f"   T layers per step {d['t_layers_per_step']:.1f}, measurement layers per step {d['meas_layers_per_step']}")
    print(f"   steps only {d['t_depth_per_shot_steps_only']:.4e}, model {d['model_t_depth_per_shot']:.4e} "
          f"(adds the boost, the closing block and the readout)")
    print(f"   F* = {d['model_f_star']:.2f}, wall per shot {d['model_wall_per_shot_s']:.0f} s against "
          f"{d['model_wall_per_shot_t_limited_s']:.0f} s at the ten-factory rate")
