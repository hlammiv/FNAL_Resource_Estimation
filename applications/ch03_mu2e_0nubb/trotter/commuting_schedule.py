"""A schedule of the 12900 sd-shell Trotter rotations with at most G commuting rotations in flight.

Card R4-ch03-N07, 2026-12-21. The model's 2033 T-depth divides the Trotter rotations by
Assumptions.trotter_concurrency = 12. That value traced to an audit file that no longer exists. This script
builds an explicit schedule for the 27Al sd step and counts its layers.

A layer is a set of at most G Pauli strings that all commute with each other, so one Clifford circuit
diagonalizes them together and their rotations run at the same time. The schedule keeps every class of
sd_classes.py contiguous, so the product formula it defines is the product of the class exponentials in the
order written to the output (trotter_error.py simulates exactly that order).

  diag   one class of 300 strings, cut into layers of G.
  hop    the 16 hop classes alternate proton, neutron. A proton hop and a neutron hop act on disjoint pairs,
         so their bare strings commute. The strings a class puts at its two ends are those whose spectator is
         not a mode of the neighbouring pair, so the last strings of one class share a layer with the first
         strings of the next.
  quad   greedy. The open layer takes strings from a class that commutes with every string already in it.
         When no class does, the layer closes with empty slots.

The script checks the result string by string: every string once, every layer mutually commuting and no
larger than G. Usage (repository root): python3 applications/ch03_mu2e_0nubb/trotter/commuting_schedule.py
"""
import json
import math
import sys

import numpy as np

import sd_classes as sc

from estimates import ch03_mu2e_0nubb as ch3  # noqa: E402  (sd_classes puts the repository root on sys.path)

G_MODEL = 12
G_TABLE = (8, 10, 12, 16, 24)


def build(classes, G, terms):
    g = terms["g"]
    layers, order = [], []
    open_layer = []                                         # (x, z) of the strings in the unfinished layer

    def push(strings):
        for s in strings:
            open_layer.append(s)
            if len(open_layer) == G:
                layers.append(list(open_layer))
                open_layer.clear()

    def close():
        if open_layer:
            layers.append(list(open_layer))
            open_layer.clear()

    byname = {tuple(n): s for n, s in classes}
    # ---- diag
    order.append(["diag"])
    push(byname[("diag",)])
    close()
    # ---- hops, alternating species
    hop_names = [tuple(n) for n, _ in classes if n[0] == "hop"]
    n_p = len(g) // 2
    prot = [n for n in hop_names if n[1] < n_p]
    neut = [n for n in hop_names if n[1] >= n_p]
    chain = [x for pair in zip(prot, neut) for x in pair]
    assert len(chain) == len(hop_names)
    for i, name in enumerate(chain):
        strings = byname[name]
        nb = set()
        for j in (i - 1, i + 1):
            if 0 <= j < len(chain):
                nb.update(chain[j][1:])
        avoid = sum(1 << q for q in nb)
        lo, hi = min(name[1:]), max(name[1:])
        chain_mask = sum(1 << k for k in range(lo + 1, hi))
        # a string is safe when its spectator is not a mode of a neighbouring pair. The spectator bit is the
        # z mask with the chain and the Y bits of the pair removed.
        pair_mask = (1 << lo) | (1 << hi)

        def spectator(s):
            return (s[1] & ~pair_mask) ^ chain_mask

        safe = [s for s in strings if spectator(s) & avoid == 0]
        rest = [s for s in strings if spectator(s) & avoid != 0]
        free = (G - len(open_layer)) % G
        if free > len(safe):                                 # not enough safe strings to fill the open layer
            close()
            free = 0
        head = safe[:free]
        tail_n = (len(strings) - len(head)) % G
        enough = tail_n <= len(safe) - len(head)
        tail = safe[len(head):len(head) + tail_n] if enough else []
        middle = safe[len(head) + len(tail):] + rest
        order.append(list(name))
        push(head + middle + tail)
        if not enough:                                       # the last layer holds unsafe strings: close it
            close()
    # ---- quads, greedy
    quads = [(tuple(n), s) for n, s in classes if n[0] == "quad"]
    QX = np.array([[s[0] for s in st] for _, st in quads], dtype=np.uint64)       # (Q, 8)
    QZ = np.array([[s[1] for s in st] for _, st in quads], dtype=np.uint64)
    nq = len(quads)
    adj = np.zeros((nq, nq), dtype=bool)
    for i in range(nq):
        c = sc.commute(QX[i][:, None, None], QZ[i][:, None, None], QX[None, :, :], QZ[None, :, :])
        adj[i] = c.all(axis=(0, 2))
    np.fill_diagonal(adj, False)
    unused = np.ones(nq, dtype=bool)
    while unused.any():
        deg = (adj & unused[None, :]).sum(axis=1)
        if open_layer:
            lx = np.array([s[0] for s in open_layer], dtype=np.uint64)
            lz = np.array([s[1] for s in open_layer], dtype=np.uint64)
            ok = sc.commute(lx[:, None, None], lz[:, None, None], QX[None, :, :], QZ[None, :, :]).all(axis=(0, 2))
            cand = np.flatnonzero(ok & unused)
            if len(cand) == 0:
                close()
                continue
        else:
            cand = np.flatnonzero(unused)
        pick = cand[np.argmin(deg[cand])]                    # the class with the fewest partners left goes first
        unused[pick] = False
        order.append(list(quads[pick][0]))
        push(quads[pick][1])
    close()
    return layers, order, adj


def check(layers, classes, G):
    all_strings = [s for _, st in classes for s in st]
    placed = [s for lay in layers for s in lay]
    assert len(placed) == len(all_strings) == len(set(placed)) and set(placed) == set(all_strings)
    for lay in layers:
        assert 1 <= len(lay) <= G
        x = np.array([s[0] for s in lay], dtype=np.uint64)
        z = np.array([s[1] for s in lay], dtype=np.uint64)
        assert sc.commute(x[:, None], z[:, None], x[None, :], z[None, :]).all()
    return True


def main():
    m = sc.load_model()
    terms = sc.sort_terms(m)
    classes = sc.class_list(terms)
    cnt = sc.counts(terms)
    model_cnt = ch3.hamiltonian_strings_count(*ch3.step_space("sd"))
    assert all(cnt[k] == model_cnt[k] for k in ("gamma", "supports4", "hops_bare", "hops_dressed", "zz", "z")), \
        (cnt, model_cnt)
    n_str = cnt["gamma"]
    table = {}
    keep = None
    for G in G_TABLE:
        layers, order, adj = build(classes, G, terms)
        check(layers, classes, G)
        sizes = [len(lay) for lay in layers]
        table[G] = dict(in_flight=G, layers_per_step=len(layers), layers_if_every_layer_full=math.ceil(n_str / G),
                        layers_not_full=sum(1 for s in sizes if s < G), empty_slots=len(layers) * G - n_str,
                        effective_concurrency=n_str / len(layers))
        if G == G_MODEL:
            keep = (layers, order, adj)
    layers, order, adj = keep
    row = table[G_MODEL]
    # the model's 2033 T-depth with its own inputs, and the same with the layers of this schedule
    a = ch3.Assumptions()
    r = ch3.model(a, "2033")
    it = r.intermediates
    conc = a.trotter_concurrency.value
    d_model = it["t_depth_per_shot"]
    t_shot = it["t_per_shot"]
    cnts = it["insertion_sd_counts"]
    gms = it["gamma_ins_sd"]
    d_sched, tails = [], []
    for c_, g_ in zip(cnts, gms):
        n_rot_prep = c_["n_rot_circuit"] - c_["n_rot"]
        tail = ch3.depth_2033(a, c_, g_, conc) - n_rot_prep * c_["c_T"] / conc
        tails.append(tail)
        d_sched.append(n_rot_prep / n_str * row["layers_per_step"] * c_["c_T"] + tail)
    deg = adj.sum(axis=1)
    out = dict(
        card="R4-ch03-N07", date="2026-12-21", space="sd", nucleus="27Al", interaction="USDB",
        strings_per_step=n_str, class_counts=cnt, model_class_counts={k: model_cnt[k] for k in cnt},
        classes=dict(diag=1, hop=cnt["hops_bare"], quad=cnt["supports4"]),
        quad_classes_commuting_partners=dict(min=int(deg.min()), median=float(np.median(deg)), max=int(deg.max())),
        in_flight=G_MODEL, schedule=row, by_in_flight={str(k): v for k, v in table.items()},
        ancillae_for_the_rotations=dict(per_rotation=(1, 2), total=(G_MODEL, 2 * G_MODEL),
                                        note="one parity ancilla per rotation in flight, plus one for the "
                                             "repeat-until-success synthesis, as the model's note counts them"),
        model=dict(trotter_concurrency=conc, t_per_shot=t_shot, t_depth_per_shot=d_model,
                   f_star_per_end=it["f_star_per_end"], insertion_tail_layers=tails),
        with_this_schedule=dict(t_depth_per_shot=d_sched,
                                t_depth_over_model=[x / y for x, y in zip(d_sched, d_model)],
                                f_star_per_end=[t / d for t, d in zip(t_shot, d_sched)],
                                f_star_at_least_10=all(t / d >= 10 for t, d in zip(t_shot, d_sched))),
        class_order=order,
    )
    (sc.HERE / "commuting_schedule_sd.json").write_text(json.dumps(out, indent=1) + "\n")
    brief = {k: v for k, v in out.items() if k != "class_order"}
    print(json.dumps(brief, indent=1))


if __name__ == "__main__":
    sys.exit(main())
