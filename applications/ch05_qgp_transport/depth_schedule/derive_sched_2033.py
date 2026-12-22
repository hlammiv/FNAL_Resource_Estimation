"""Re-derive the 2033 layer schedule of Ch. 5 (SCHED_2033) from the step structure. Card R4-ch05-N01, 2026-12-21.

Run from the repository root (about 10 s, needs numpy and scipy):

    python applications/ch05_qgp_transport/depth_schedule/derive_sched_2033.py

The output is stored beside this script as sched_2033.json.

SCHED_2033 in estimates/ch05_qgp_transport.py holds eleven schedule constants. They came from a depth analysis
(factory.json and a scratch script) that is no longer available. This script recomputes the constants that follow
from the structure of one Trotter step and compares them with the model. It does not change the model.

What the structure fixes:

  plaquette classes   Two plaquette terms can run at once when they share no link. The fewest classes is the
                      chromatic number of the graph that joins plaquettes sharing a link. Lower bounds: the
                      plaquettes on one link, and n_plaquettes over the largest set of plaquettes with no shared
                      link. The largest set and the split into classes are found exactly with scipy's
                      mixed-integer solver, and the split is checked and stored.
  hop rounds          Two hops can run at once when they share no site. The fewest rounds is the edge-chromatic
                      number of the lattice graph. Lower bounds: the links on one site, and
                      ceil(n_links / (n_sites // 2)). The split into rounds is found, checked and stored.
  product tree        The model counts 6 U_mul per plaquette: 3 to multiply the four links and 3 to undo. A
                      binary tree over four factors has depth 2, so 4 U_mul run in sequence.
  fields              The staggered fields of a hop, n_stag in the model.

The lost schedule was built on the 3^3 lattice (81 links, 81 plaquettes, 27 sites) that the chapter used until
2026-11-13. The model now uses 2^3 (24 links, 24 plaquettes, 8 sites). Both lattices are computed here.

What the structure does not fix:

  classes_hi, hop_rounds_hi   The high schedule runs fewer objects at once than the classes allow. How many run
                      at once is a workspace choice of the lost analysis. The structure only bounds each number
                      between the fewest classes and one object at a time. The model's own hop workspace
                      (groups.hop_workspace, 283 qubits, equal to the whole 2033 ancilla) holds one hop at a time,
                      which is 24 hop rounds on the 2^3 lattice.
  tof_width, inv_width, fft_tof_width, rot_width, tr_rot_layers_lo
                      These are packing widths inside the primitive gate circuits. The primitive circuits are not
                      in this repository, so the widths cannot be recomputed. They enter the low schedule only.

The wall times use the high schedule, so they rest on classes_hi and hop_rounds_hi. The block "walls" reruns the
model with other values in place of the two numbers and stores the wall times beside the model's own.
"""

from __future__ import annotations

import itertools
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

OUT = HERE / "sched_2033.json"
CARD, DATE = "R4-ch05-N01", "2026-12-21"


def lattice(L: int, d: int):
    """Sites, links (site, direction) and plaquettes (as sets of 4 links) of the periodic L^d lattice."""
    sites = list(itertools.product(range(L), repeat=d))

    def shift(x, mu):
        y = list(x)
        y[mu] = (y[mu] + 1) % L
        return tuple(y)

    links = [(x, mu) for x in sites for mu in range(d)]
    ends = {(x, mu): (x, shift(x, mu)) for (x, mu) in links}
    plaqs = []
    for x in sites:
        for mu in range(d):
            for nu in range(mu + 1, d):
                p = frozenset([(x, mu), (shift(x, mu), nu), (shift(x, nu), mu), (x, nu)])
                assert len(p) == 4
                plaqs.append(p)
    return sites, links, ends, plaqs


def independence_number(n_items: int, cliques) -> int:
    """Largest set of items with no two in one clique (exact, scipy's mixed-integer solver)."""
    import numpy as np
    from scipy.optimize import Bounds, LinearConstraint, milp
    A = np.zeros((len(cliques), n_items))
    for r, g in enumerate(cliques):
        A[r, list(g)] = 1
    res = milp(-np.ones(n_items), constraints=LinearConstraint(A, -np.inf, 1), integrality=np.ones(n_items),
               bounds=Bounds(0, 1))
    assert res.status == 0, res.message
    return int(round(-res.fun))


def coloring(n_items: int, cliques, k: int):
    """A split of the items into k classes with no two items of one clique in a class, or None if the solver
    proves there is none (exact, scipy's mixed-integer solver). Item 0 is put in class 0."""
    import numpy as np
    from scipy.optimize import Bounds, LinearConstraint, milp
    from scipy.sparse import lil_matrix
    nv, rows = n_items * k, n_items + len(cliques) * k
    A, lo, hi = lil_matrix((rows, nv)), np.zeros(rows), np.ones(rows)
    for i in range(n_items):
        for c in range(k):
            A[i, i * k + c] = 1
        lo[i] = 1
    r = n_items
    for g in cliques:
        for c in range(k):
            for i in g:
                A[r, i * k + c] = 1
            lo[r] = -np.inf
            r += 1
    ub = np.ones(nv)
    ub[1:k] = 0
    res = milp(np.zeros(nv), constraints=LinearConstraint(A.tocsr(), lo, hi), integrality=np.ones(nv),
               bounds=Bounds(np.zeros(nv), ub))
    if res.status == 2:            # infeasible
        return None
    assert res.status == 0, res.message
    x = res.x.reshape(n_items, k)
    return [int(np.argmax(x[i])) for i in range(n_items)]


def check_coloring(col, cliques, k: int) -> bool:
    """True when every item has a class below k and no clique holds two items of one class."""
    return all(0 <= c < k for c in col) and all(len({col[i] for i in g}) == len(g) for g in cliques)


def fewest_classes(n_items: int, cliques, lower: int):
    """Fewest classes and one such split. `lower` is a proven lower bound, so the first split found is exact."""
    k = lower
    while True:
        col = coloring(n_items, cliques, k)
        if col is not None:
            assert check_coloring(col, cliques, k)
            return k, col
        k += 1


def structure(L: int, d: int) -> dict:
    sites, links, ends, plaqs = lattice(L, d)
    out = dict(L=L, d=d, n_sites=len(sites), n_links=len(links), n_plaquettes=len(plaqs))
    # plaquette classes: the plaquettes on one link are pairwise in conflict
    on_link = [[j for j, p in enumerate(plaqs) if l in p] for l in links]
    clique = max(len(g) for g in on_link)
    packing = math.ceil(len(plaqs) / (len(links) // 4))
    alpha = independence_number(len(plaqs), on_link)
    lower = max(clique, math.ceil(len(plaqs) / alpha))
    k, col = fewest_classes(len(plaqs), on_link, lower)
    out["plaquette_classes"] = dict(
        plaquettes_per_link=clique, lower_bound_clique=clique, lower_bound_packing=packing,
        largest_class=alpha, lower_bound_largest_class=math.ceil(len(plaqs) / alpha),
        fewest_classes=k, found_at_lower_bound=(k == lower),
        class_sizes=sorted((col.count(c) for c in range(k)), reverse=True), classes=col)
    if d >= 3:
        # hop rounds: the links on one site are pairwise in conflict
        on_site = [[j for j, l in enumerate(links) if s in ends[l]] for s in sites]
        degree = max(len(g) for g in on_site)
        packing_h = math.ceil(len(links) / (len(sites) // 2))
        lower_h = max(degree, packing_h)
        kh, colh = fewest_classes(len(links), on_site, lower_h)
        out["hop_matchings"] = dict(
            site_degree=degree, lower_bound_degree=degree, lower_bound_packing=packing_h,
            fewest_rounds=kh, found_at_lower_bound=(kh == lower_h),
            round_sizes=sorted((colh.count(c) for c in range(kh)), reverse=True), rounds=colh)
    return out


def walls(patch: dict) -> dict:
    """The model's 2033 record with SCHED_2033 entries replaced by `patch`. The model's dict is restored."""
    from estimates import ch05_qgp_transport as m
    keep = dict(m.SCHED_2033)
    try:
        m.SCHED_2033.update(patch)
        a = m.Assumptions()
        r = m.model(a, "2033")
        i = r.intermediates
        return dict(
            sched=dict(classes_hi=m.SCHED_2033["classes_hi"], hop_rounds_hi=m.SCHED_2033["hop_rounds_hi"],
                       classes_lo=m.SCHED_2033["classes_lo"], hop_rounds_lo=m.SCHED_2033["hop_rounds_lo"]),
            hard_ops=list(r.hard_ops),
            meas_layers_per_step=list(i["meas_layers_per_step_2033"]),
            wall_per_shot_first_result_h=list(i["wall_per_shot_first_result_2033_h"]),
            wall_first_result_yr=list(i["wall_first_result_yr"]),
            campaign_two_spacings_yr=list(i["campaign_two_spacings_yr_own"]),
            f_star=list(i["f_star"]))
    finally:
        m.SCHED_2033.clear()
        m.SCHED_2033.update(keep)


def derive() -> dict:
    from estimates import ch05_qgp_transport as m
    from estimates.groups import PRIMCOST, hop_workspace

    a = m.Assumptions()
    S = dict(m.SCHED_2033)
    L_now, d_now = int(a.L_2033.lo), int(a.dim_2033.lo)
    built = structure(3, 3)            # the lattice the lost schedule was built on
    now = structure(L_now, d_now)      # the lattice the model uses
    check_2028 = structure(int(a.L_2028.lo), int(a.dim_2028.lo))

    mul_per_plaquette = PRIMCOST["KS"]["U_mul"](3)        # per link, and 1 plaquette per link at d = 3
    tree_depth = math.ceil(math.log2(4))                  # binary tree over the 4 links of a plaquette
    mul_tree = 2 * tree_depth                             # compute and undo
    n_stag = int(a.n_stag.lo)
    hw = hop_workspace(m.hop_group(a, a.group_2033.value))
    anc_2033 = int(max(a.anc_2033.hi, m.hop_ws_2033(a)))   # the model's 2033 ancilla (lq_range)
    hops_at_once = max(1, anc_2033 // hw["peak"])
    hop_rounds_workspace = math.ceil(now["n_links"] / hops_at_once)

    cls_built = built["plaquette_classes"]["fewest_classes"]
    hop_built = built["hop_matchings"]["fewest_rounds"]
    cls_now = now["plaquette_classes"]["fewest_classes"]
    hop_now = now["hop_matchings"]["fewest_rounds"]

    rows = {
        "classes_lo": dict(model=S["classes_lo"], rederived_3cubed=cls_built, rederived_present=cls_now,
                           status="re-derived on 3^3, agrees" if cls_built == S["classes_lo"] else "differs on 3^3",
                           present_lattice="agrees" if cls_now == S["classes_lo"] else "differs",
                           largest_class_3cubed=built["plaquette_classes"]["largest_class"],
                           counting_bound_3cubed=built["plaquette_classes"]["lower_bound_packing"],
                           note="On 3^3 at most 15 plaquettes share no link, so 81 plaquettes need 6 classes. The "
                                "model's 5 equals the bound from counting links alone, ceil(81 / (81 // 4)), which "
                                "no split reaches."),
        "hop_rounds_lo": dict(model=S["hop_rounds_lo"], rederived_3cubed=hop_built, rederived_present=hop_now,
                              status="re-derived on 3^3, agrees" if hop_built == S["hop_rounds_lo"]
                              else "differs on 3^3",
                              present_lattice="agrees" if hop_now == S["hop_rounds_lo"] else "differs"),
        "mul_tree": dict(model=S["mul_tree"], rederived=mul_tree, u_mul_per_plaquette=mul_per_plaquette,
                         status="re-derived, agrees" if mul_tree == S["mul_tree"] else "differs"),
        "n_fields_parallel": dict(model=S["n_fields_parallel"], rederived=n_stag,
                                  status="re-derived, agrees" if n_stag == S["n_fields_parallel"] else "differs"),
        "classes_hi": dict(model=S["classes_hi"], bounds_3cubed=[cls_built, built["n_plaquettes"]],
                           bounds_present=[cls_now, now["n_plaquettes"]],
                           status="no derivation on record",
                           note="The structure bounds the number between the fewest classes and one plaquette at a "
                                "time. Where it sits is a workspace choice of the lost analysis."),
        "hop_rounds_hi": dict(model=S["hop_rounds_hi"], bounds_3cubed=[hop_built, built["n_links"]],
                              bounds_present=[hop_now, now["n_links"]],
                              hop_workspace_peak=hw["peak"], ancilla_2033=anc_2033, hops_at_once=hops_at_once,
                              rounds_at_model_workspace=hop_rounds_workspace,
                              status="no derivation on record",
                              model_workspace="agrees" if hop_rounds_workspace == S["hop_rounds_hi"] else "differs",
                              note=f"The 2033 ancilla ({anc_2033}) holds {hops_at_once} hop at a time at the peak "
                                   f"workspace ({hw['peak']}), so the {now['n_links']} links take "
                                   f"{hop_rounds_workspace} rounds. The model holds {S['hop_rounds_hi']}."),
    }
    for k in ("tof_width", "inv_width", "fft_tof_width", "rot_width", "tr_rot_layers_lo"):
        rows[k] = dict(model=S[k], status="no derivation on record",
                       note="A packing width inside the primitive gate circuits, which are not in the repository. "
                            "It enters the low schedule only, not the wall times.")

    w_model = walls({})
    w_cases = {
        "model": w_model,
        "hop_rounds_hi_at_model_workspace": walls(dict(hop_rounds_hi=hop_rounds_workspace)),
        "low_schedule_on_present_lattice": walls(dict(classes_lo=cls_now, hop_rounds_lo=hop_now)),
        "high_schedule_fastest_bound": walls(dict(classes_hi=cls_now, hop_rounds_hi=hop_now)),
        "high_schedule_slowest_bound": walls(dict(classes_hi=now["n_plaquettes"], hop_rounds_hi=now["n_links"])),
    }
    return dict(
        card=CARD, date=DATE,
        command="python applications/ch05_qgp_transport/depth_schedule/derive_sched_2033.py",
        model_sched_2033=S,
        lattice_schedule_was_built_on=built,
        lattice_model_uses=now,
        check_2028=dict(structure=check_2028, model_classes_lo=m.SCHED_2028["classes_lo"],
                        agrees=check_2028["plaquette_classes"]["fewest_classes"] == m.SCHED_2028["classes_lo"]),
        constants=rows,
        walls=w_cases,
        summary=dict(
            agree=[k for k, v in rows.items() if v["status"].endswith("agrees")],
            differ_on_3cubed=[k for k, v in rows.items() if v["status"] == "differs on 3^3"],
            differ_on_present_lattice=[k for k, v in rows.items() if v.get("present_lattice") == "differs"],
            differ_from_model_workspace=[k for k, v in rows.items() if v.get("model_workspace") == "differs"],
            no_derivation=[k for k, v in rows.items() if v["status"].startswith("no derivation")],
            wall_first_result_yr_model=w_model["wall_first_result_yr"],
            wall_first_result_yr_hop_rounds_at_model_workspace=
            w_cases["hop_rounds_hi_at_model_workspace"]["wall_first_result_yr"],
            wall_first_result_yr_bounds=[w_cases["high_schedule_fastest_bound"]["wall_first_result_yr"],
                                         w_cases["high_schedule_slowest_bound"]["wall_first_result_yr"]]),
    )


def main() -> int:
    out = derive()
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out["constants"], indent=1))
    print(json.dumps(out["summary"], indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
