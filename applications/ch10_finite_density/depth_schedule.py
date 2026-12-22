"""T-depth of the Ch. 10 Trotter step from the model's own step structure (card R4-ch10-N03, 2026-12-21).

Until 2026-12-22 the model inputs t_depth_2028 and t_depth_2033 came from a schedule script and its output that no
longer exist (the archived depths, ARCHIVED_DEPTH below). This script does not recover that schedule. It builds a
T-depth from what the repository holds, prints it beside the archived and the model's values, and writes
depth_schedule_output.json.

Since 2026-12-22 (card R4-ch10-N03-F, option (a)) the model takes its depth inputs from that file. 2028:
link_parallel_packed_hop (low) and link_parallel (high), one hop at a time in the ~100 ancillas. 2033:
link_parallel_packed_hop at each end. The reference T counts beside them are the t_per_shot of each end. The
schedules here do not read the model's depth inputs, so a rerun gives the same depths.

    python applications/ch10_finite_density/depth_schedule.py          (from the repository root, a few seconds)

LAYER RULES (the ones the Ch. 5 model states for its schedules, estimates/ch05_qgp_transport.py)
  A Toffoli or AND is one T layer. An exact T gate is one layer. A synthesized rotation is t_rot layers,
  t_rot = 1.15 log2(1/eps_rot) + 9.2 at the circuit's own tolerance. The squish circuits of the hop take the layers
  measured on the circuits of arXiv:2612.19261 (groups.squish_layers).

SCHEDULES BUILT HERE
  serial        every primitive after the other. An upper bound on the T-depth under the layer rules.
  link_parallel electric term on all links at once (each link owns its register), each link serial inside.
                Plaquettes in colour classes (two plaquettes of a class share no link), each plaquette a serial chain.
                The classes are computed here from the lattice by exact graph colouring.
                Hops in rounds: the links of direction i that start at x_i = 0 (or 1) touch each site once, which gives
                2d matchings. A round holds as many hops of one matching as the ancilla count allows at the hop
                workspace of groups.hop_workspace (76 clean qubits for Sigma(36x3), one field at a time).
                Each hop serial inside, its fields one after another. Mass term on all sites at once.
  link_parallel_packed_hop
                the same, with the inside of a hop packed by the widths the Ch. 5 model records for the low end of
                its own 2033 schedule (fields side by side, the frame on both sites at once, three diagonalizers
                at once). A packed hop holds the workspace once per field, which sets its rounds. Those widths
                are a record of the Ch. 5 schedule. Nothing in the repository shows that they hold for this
                chapter's register, so this row is a sensitivity, not a derivation.

The four stages of a step are added, with no overlap between stages.

WHAT IS COMPARED
  The model keeps the ratio F* = N_T / D_T of its depth input (it scales the depth by T_now / T_ref).
  So the comparison is F* of each schedule here against the archived F* (archived.f_star) and the model's F*.
  The script also checks one numerical fact about the archived depths: each equals a + b t_rot with integer a
  and half-integer b at the t_rot of the circuit it was built for. That fixes how many rotation layers the lost
  schedule had. It does not say which rotations shared a layer.
"""

from __future__ import annotations

import itertools
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from estimates import ch10_finite_density as m  # noqa: E402
from estimates.common import REACTION_TIME_S, eps_rot_for, t_per_rotation  # noqa: E402
from estimates.groups import GROUPS, MAGNETIC, PRIMCOST, hop_workspace, squish_layers  # noqa: E402

HERE = Path(__file__).resolve().parent
OUT = HERE / "depth_schedule_output.json"

# The archived depths (the model inputs t_depth_2028, t_depth_2033 until 2026-12-22, card R4-ch10-N03-F), the T counts
# they were scheduled for (the old t_depth_2028_ref_t, t_depth_2033_ref_t) and the circuits they were built for:
# one 2028 step with 10,908 rotations, and 2e3 steps of the 2033 step with 75,872 rotations each (model docstring, r19).
ARCHIVED_DEPTH = {"2028": (26719.289742577264, 40488.90205167576), "2033": (98454105.32846098, 315713175.1043646)}
ARCHIVED_REF_T = {"2028": 399956.82855117304, "2033": 5520918805.389598}
ARCHIVED_N_ROT = {"2028": 10908.0, "2033": 2000 * 75872.0}
ARCHIVED_STEPS = {"2028": 1, "2033": 2000}


# --------------------------------------------------------------------------- #
# Lattice structure
# --------------------------------------------------------------------------- #

def lattice(d: int, L: int) -> dict:
    sites = list(itertools.product(range(L), repeat=d))
    idx = {s: k for k, s in enumerate(sites)}

    def shift(s, i):
        t = list(s)
        t[i] = (t[i] + 1) % L
        return tuple(t)
    links = [(s, i) for s in sites for i in range(d)]
    plaq = []
    for s in sites:
        for i in range(d):
            for j in range(i + 1, d):
                plaq.append(frozenset([(s, i), (shift(s, i), j), (shift(s, j), i), (s, j)]))
    return dict(sites=sites, idx=idx, links=links, plaquettes=plaq, shift=shift)


def chromatic_number(n: int, conflict) -> int:
    """Exact chromatic number of a small graph by backtracking. conflict(i, j) -> bool."""
    adj = [[j for j in range(n) if j != i and conflict(i, j)] for i in range(n)]
    order = sorted(range(n), key=lambda i: -len(adj[i]))

    def colourable(k):
        col = {}

        def rec(pos):
            if pos == n:
                return True
            v = order[pos]
            used = {col[u] for u in adj[v] if u in col}
            for c in range(min(k, max(col.values(), default=-1) + 2)):
                if c not in used:
                    col[v] = c
                    if rec(pos + 1):
                        return True
                    del col[v]
            return False
        return rec(0)
    k = 1
    while not colourable(k):
        k += 1
    return k


def plaquette_classes(d: int, L: int) -> int:
    p = lattice(d, L)["plaquettes"]
    return chromatic_number(len(p), lambda i, j: bool(p[i] & p[j]))


def hop_matchings(d: int, L: int) -> list:
    """The 2d matchings of the hop links on the periodic L = 2 lattice: direction i, start coordinate x_i = 0 or 1."""
    lat = lattice(d, L)
    out = []
    for i in range(d):
        for start in range(L):
            cls = [(s, i) for s in lat["sites"] if s[i] == start]
            touched = [s for s, _ in cls] + [lat["shift"](s, i) for s, _ in cls]
            assert len(set(touched)) == len(touched) == len(lat["sites"]), "not a perfect matching"
            out.append(cls)
    return out


# --------------------------------------------------------------------------- #
# Layers of each stage
# --------------------------------------------------------------------------- #

def stage_layers(a, d: int, L: int, n_stag: int, eps: float) -> dict:
    """Layers of each piece of one Trotter step at rotation tolerance eps, as (constant, rotation count) pairs."""
    g = GROUPS[a.group.value].primitives
    ham = a.ham.value
    n_sites, n_links = L ** d, d * L ** d
    n_plaq = (d * (d - 1) // 2) * n_sites
    t_rot = t_per_rotation(eps, a.rot_synthesis_paper.value)
    # electric: two U_FFT and one U_phi per link
    n_f = PRIMCOST[ham]["U_F"](d)
    elec = (n_f * (g["U_FFT"].toffoli + g["U_FFT"].t_gates) + g["U_phi"].toffoli, n_f * g["U_FFT"].n_rot + g["U_phi"].n_rot)
    # one plaquette: the per-link multiplicities times links per plaquette
    per = n_links / n_plaq
    plaq = (sum(per * PRIMCOST[ham][p](d) * (g[p].toffoli + g[p].t_gates) for p in MAGNETIC),
            sum(per * PRIMCOST[ham][p](d) * g[p].n_rot for p in MAGNETIC))
    # one hop
    it = {x["name"]: x for x in m._hop_link(a, n_stag, eps)["items"]}
    sq, rot, fl, dg, ph = (it[k] for k in ("colour_squish_and_parity", "colour_rotations", "hop_squish_and_flags",
                                          "hop_diagonalizers", "hop_phasing_hwp"))
    sq_dt, sq_dm = squish_layers(a.group.value, sq["t_direct"], fl["t_direct"])
    hop_const = sq_dt + sq["toffoli"] + fl["toffoli"] + dg["t_direct"] + ph["toffoli"]
    hop_rot = rot["n_rot"] + dg["n_rot"] + ph["n_rot"]
    # packed inside (widths of the low end of the Ch. 5 2033 schedule, ch05_qgp_transport.step_depth_2033)
    nf = n_stag
    rot_per_frame = rot["n_rot"] / (4 * nf)
    n_diag = dg["t_direct"] / 2
    hop_packed = ((sq_dt + sq["toffoli"] + fl["toffoli"]) / nf + n_diag / (3 * nf) * 2 + 5,
                  2 * rot_per_frame / nf + n_diag / (3 * nf) * 2 + 1)
    ms = m._mass_site(a, n_stag, eps)
    mass = (ms["n_toffoli"], ms["n_rot"])
    serial = (n_links * elec[0] + n_plaq * plaq[0] + n_links * hop_const + n_sites * mass[0],
              n_links * elec[1] + n_plaq * plaq[1] + n_links * hop_rot + n_sites * mass[1])
    return dict(t_rot=t_rot, n_sites=n_sites, n_links=n_links, n_plaquettes=n_plaq, electric=elec, plaquette=plaq,
                hop=(hop_const, hop_rot), hop_packed=hop_packed, mass=mass, serial=serial,
                squish_layers=(sq_dt, sq_dm))


def _lay(pair, t_rot):
    return pair[0] + pair[1] * t_rot


def step_depths(a, d: int, L: int, n_stag: int, eps: float, n_anc: float) -> dict:
    s = stage_layers(a, d, L, n_stag, eps)
    t = s["t_rot"]
    classes = plaquette_classes(d, L)
    match = hop_matchings(d, L)
    per_matching = len(match[0])
    peak = hop_workspace(a.group.value)["peak"]
    at_once = max(1, min(per_matching, int(n_anc // peak)))
    rounds = len(match) * math.ceil(per_matching / at_once)
    # the packed hop runs its fields side by side, so it holds the workspace once per field
    at_once_packed = max(1, min(per_matching, int(n_anc // (peak * n_stag))))
    rounds_packed = len(match) * math.ceil(per_matching / at_once_packed)
    fixed = _lay(s["electric"], t) + classes * _lay(s["plaquette"], t) + _lay(s["mass"], t)
    return dict(
        t_rot=t, plaquette_classes=classes, hop_matchings=len(match), hops_per_matching=per_matching,
        hop_workspace_peak=peak, ancilla=n_anc, hops_at_once=at_once, hop_rounds=rounds,
        hops_at_once_packed=at_once_packed, hop_rounds_packed=rounds_packed,
        layers=dict(electric=_lay(s["electric"], t), plaquette_chain=_lay(s["plaquette"], t),
                    hop_serial=_lay(s["hop"], t), hop_packed=_lay(s["hop_packed"], t), mass=_lay(s["mass"], t)),
        pieces_constant_and_rotations=dict(electric=s["electric"], plaquette=s["plaquette"], hop=s["hop"],
                                           hop_packed=s["hop_packed"], mass=s["mass"]),
        serial=_lay(s["serial"], t),
        link_parallel=fixed + rounds * _lay(s["hop"], t),
        link_parallel_packed_hop=fixed + rounds_packed * _lay(s["hop_packed"], t),
        link_parallel_all_matchings=fixed + len(match) * _lay(s["hop"], t),     # 2d rounds, ancilla not checked
        ancilla_for_all_matchings=per_matching * peak,
    )


def archived_decomposition(era: str, a) -> dict:
    """Each archived depth as a + b t_rot at the tolerance of the circuit it was built for. Scans b over halves."""
    n_rot = ARCHIVED_N_ROT[era]
    t_ref = t_per_rotation(eps_rot_for(n_rot, a.eps_syn.lo), a.rot_synthesis_paper.value)
    vals = ARCHIVED_DEPTH[era]
    out = {"t_rot_reference": t_ref, "n_rot_reference": n_rot, "t_depth": list(vals), "ref_t": ARCHIVED_REF_T[era],
           "f_star": [ARCHIVED_REF_T[era] / vals[1], ARCHIVED_REF_T[era] / vals[0]]}
    for name, v in zip(("low", "high"), vals):
        per_step = v / ARCHIVED_STEPS[era]
        hits = []
        b2 = 0
        while b2 / 2.0 * t_ref <= per_step:
            const = per_step - b2 / 2.0 * t_ref
            if abs(const - round(const)) < 2e-7 * max(1.0, per_step / 4e4):
                hits.append((b2 / 2.0, int(round(const))))
            b2 += 1
        out[name] = dict(archived_per_step=per_step, decompositions=hits)
    return out


def era_report(a, era: str) -> dict:
    it = m.model(a, era).intermediates
    if era == "2028":
        d, L, ns = a.d_2028.value, a.L_2028.value, a.n_stag_2028.value
        ends = {"shot": dict(eps=it["eps_rot"], steps=1, t=it["t_per_shot_value"], anc=a.n_anc_2028.lo,
                             model_depth=it["t_depth_per_shot"], share=it["toffoli_layer_share_2028"]["share"])}
    else:
        d, L, ns = a.d_2033.value, a.L_2033.value, a.n_stag_2033.value
        ends = {}
        for k, end in enumerate(("low", "high")):
            ends[end] = dict(eps=it["qsvt_eps_rot"][k], steps=it["qsvt_step_equivalents"][k], t=it["t_per_shot"][k],
                             anc=a.n_anc_2033.value[1 - k],          # low depth end at 750 ancilla, high at 250
                             model_depth=it["t_depth_by_end"][end], share=it["toffoli_layer_share_2033"][end])
    out = {"model_f_star": list(it["f_star"] if era == "2028" else it["f_star_matched"]),
           "archived": archived_decomposition(era, a), "ends": {}}
    for name, e in ends.items():
        sd = step_depths(a, d, L, ns, e["eps"], e["anc"])
        row = dict(eps_rot=e["eps"], steps=e["steps"], t_per_shot=e["t"], model_t_depth=list(e["model_depth"]),
                   model_f_star=[e["t"] / e["model_depth"][1], e["t"] / e["model_depth"][0]], step=sd, schedules={})
        for sched in ("serial", "link_parallel", "link_parallel_packed_hop", "link_parallel_all_matchings"):
            depth = e["steps"] * sd[sched]
            d_r = depth * (1.0 + e["share"])
            wall = max(e["t"] * a.t_gate_s.lo, d_r * REACTION_TIME_S) + a.shot_overhead_s.lo
            row["schedules"][sched] = dict(
                t_depth=depth, f_star=e["t"] / depth, model_depth_over_this=[x / depth for x in e["model_depth"]],
                wall_per_shot_s_if_used=wall,
                wall_per_shot_s_model=max(e["t"] * a.t_gate_s.lo, e["model_depth"][1] * (1.0 + e["share"])
                                          * REACTION_TIME_S) + a.shot_overhead_s.lo)
        out["ends"][name] = row
    return out


def main() -> int:
    a = m.Assumptions()
    res = {"card": "R4-ch10-N03", "date": "2026-12-21",
           "command": "python applications/ch10_finite_density/depth_schedule.py",
           "note": "wall_per_shot_s_if_used is what the model's wall rule gives with the depth of each schedule. "
                   "The archived depths and their F* are under archived. model_* are the live model.",
           "adopted": {"card": "R4-ch10-N03-F", "option": "a", "date": "2026-12-22",
                       "t_depth_2028": ["2028.ends.shot.schedules.link_parallel_packed_hop.t_depth",
                                        "2028.ends.shot.schedules.link_parallel.t_depth"],
                       "t_depth_2028_ref_t": "2028.ends.shot.t_per_shot",
                       "t_depth_2033": ["2033.ends.low.schedules.link_parallel_packed_hop.t_depth",
                                        "2033.ends.high.schedules.link_parallel_packed_hop.t_depth"],
                       "t_depth_2033_ref_t": ["2033.ends.low.t_per_shot", "2033.ends.high.t_per_shot"]},
           "2028": era_report(a, "2028"), "2033": era_report(a, "2033")}
    OUT.write_text(json.dumps(res, indent=1) + "\n")
    for era in ("2028", "2033"):
        r = res[era]
        print(f"{era}: model F* {r['model_f_star'][0]:.1f}-{r['model_f_star'][1]:.1f}, "
              f"archived F* {r['archived']['f_star'][0]:.1f}-{r['archived']['f_star'][1]:.1f}")
        for end, dec in r["archived"].items():
            if isinstance(dec, dict):
                print(f"  archived {end}: {dec['archived_per_step']:.4f} per step = "
                      + " or ".join(f"{c} + {b} t_rot" for b, c in dec["decompositions"]))
        for name, e in r["ends"].items():
            sd = e["step"]
            print(f"  end {name}: t_rot {sd['t_rot']:.3f}, plaquette classes {sd['plaquette_classes']}, hop rounds "
                  f"{sd['hop_rounds']} ({sd['hops_at_once']} at once at {sd['ancilla']:g} ancilla, packed "
                  f"{sd['hop_rounds_packed']}), "
                  f"model D_T {e['model_t_depth'][0]:.4g}-{e['model_t_depth'][1]:.4g}")
            for sched, v in e["schedules"].items():
                print(f"    {sched:30s} D_T {v['t_depth']:.4g}  F* {v['f_star']:.2f}  "
                      f"wall/shot {v['wall_per_shot_s_if_used']:.4g} s (model {v['wall_per_shot_s_model']:.4g} s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
