#!/usr/bin/env python3
"""T count, T-depth and reaction depth of the unary-iteration link load of the Ch. 4 2033 row, counted on the circuit.

Cards R4-ch04-N02, R4-ch04-N03 and R4-ch04-N09, 2026-12-21. The model carries F* = N_T / D_T = 4 for the
link-variable load (parallelism_2033, parallelism_codesign) and 34 LQ per parallel subtree (subtree_lq) from an
audit file that is no longer on disk. This script rebuilds the load and counts it.

Card R9-ch04-07, 2026-12-28. The report bounds a shot by (D_T + D_M) x 10 us, with D_M the layers of mid-circuit
measurement with feed-forward (ruling of 2026-12-20). Each measured erasure of an AND is one such layer. The
script reports the reaction depth D_R = D_T + D_M of every load beside its T-depth, from the same scheduler, and
N_T / D_R. The T-depth and every earlier key of the stored output are unchanged.

The circuit
    Unary iteration over an n-bit address (Babbush et al., arXiv:1805.03662, Sec. III.A). Level k holds one
    ancilla t_k. With p the parent (the level above, or the control at the top):
        AND(p, not a_k) -> t_k     walk the a_k = 0 half     CNOT(p -> t_k)     walk the a_k = 1 half     erase t_k
    The CNOT turns t_k into p AND a_k, which is the merge of an erasure and a recomputation in that paper. At the
    last level t_n marks one address, and the data of that address is written by CNOTs controlled on t_n. Those
    are Clifford gates. A full tree over L = 2^n addresses computes L - 1 ANDs. That is the 4 L - 4 T gates of
    the paper.
The weights
    One AND is 4 T in one layer, and its erasure is a measurement with a Clifford fix-up at 0 T (Gidney,
    arXiv:1709.06648, Fig. 3). These are the weights of circuits/ch04_logdet_staggered/count.py.
    T-depth: an AND is one layer and an erasure none. Reaction depth: an AND is one layer and an erasure is one
    layer, because the gates after the fix-up wait for the measurement to be decoded. In a single tree the next
    AND into an ancilla waits for the erasure of that ancilla, so D_R = 2 D_T exactly.
The two orderings (the same two as count.py)
    as_written   a gate waits for every earlier gate on any of its qubits.
    commuting    a gate waits only for earlier gates it does not commute with. Two gates commute when, on
                 every qubit they share, both are diagonal (controls) or both are X-type (targets).
Parallel subtrees
    k subtrees each walk one slice of the address range at the same time. Each has its own ancilla chain. In the
    as_written ordering each also reads its own copy of the address, made by CNOTs. In the commuting ordering the
    subtrees may share the address, because they only use it as controls.
The multiplexed rotation
    The other load the chapter names. One rotation per address on the flag qubit, with CNOTs from the address
    bits between them. Every rotation is a chain of T gates on one qubit, so D_T = N_T. It has no AND and no
    erasure, so D_R = D_T.

Every circuit is checked first on all basis states for small n: the address fires its own leaf once, no other
leaf fires, and every ancilla ends clean.

    python unary_iteration_depth.py            # prints the table and writes unary_iteration_depth.json
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T_PER_AND = 4          # arXiv:1709.06648, Fig. 3: T-count 4, measurement depth 1
ERASE_LAYERS = 1       # one layer of measurement with feed-forward per measured erasure (ruling of 2026-12-20)
N_MODEL = 17           # 13 site bits + 4 column-index bits, the address of the 8^3 x 16 load


# --------------------------------------------------------------------------- the circuit
def unary_iteration(n, lo=0, hi=None, tag="", controlled=True):
    """Gate list for a walk over the addresses lo <= address < hi of an n-bit register.

    Gates: ("and", c1, c2, negate_c2, t), ("cx", c, t), ("erase", c1, c2, t), ("leaf", t, address).
    Qubits are strings: "ctrl", ("a", tag, k) for address bit k (k = 0 is the most significant), ("t", tag, k).
    With controlled = False the top level has no control, so it needs no AND and no ancilla."""
    hi = 2 ** n if hi is None else hi
    gates = []

    def node(k, parent, base):
        half = 2 ** (n - k - 1)
        left = base < hi and base + half > lo
        right = base + half < hi and base + 2 * half > lo
        a, t = ("a", tag, k), ("t", tag, k)

        def below(side_base):
            if k == n - 1:
                gates.append(("leaf", t, side_base))
            else:
                node(k + 1, t, side_base)

        if parent is None:                       # uncontrolled top level: a_0 itself selects the half
            for side, present in ((0, left), (1, right)):
                if not present:
                    continue
                if n == 1:
                    gates.append(("leaf_bit", a, side, base + side * half))
                else:
                    node_top(k + 1, a, side, base + side * half)
            return
        if left:
            gates.append(("and", parent, a, True, t))
            below(base)
            if right:
                gates.append(("cx", parent, t))
                below(base + half)
        elif right:
            gates.append(("and", parent, a, False, t))
            below(base + half)
        if left or right:
            gates.append(("erase", parent, a, t))

    def node_top(k, top_bit, top_value, base):
        """Level 1 under an uncontrolled top level: the parent is the address bit a_0 or its negation."""
        half = 2 ** (n - k - 1)
        left = base < hi and base + half > lo
        right = base + half < hi and base + 2 * half > lo
        a, t = ("a", tag, k), ("t", tag, k)

        def below(side_base):
            if k == n - 1:
                gates.append(("leaf", t, side_base))
            else:
                node(k + 1, t, side_base)

        if left:
            gates.append(("and2", top_bit, top_value, a, True, t))
            below(base)
            if right:
                gates.append(("cx2", top_bit, top_value, t))
                below(base + half)
        elif right:
            gates.append(("and2", top_bit, top_value, a, False, t))
            below(base + half)
        if left or right:
            gates.append(("erase", top_bit, a, t))

    node(0, "ctrl" if controlled else None, 0)
    return gates


def address_copies(n, tags):
    """CNOT fan-out of the address into one copy per tag."""
    return [("cx", ("a", "", k), ("a", tag, k)) for tag in tags for k in range(n)]


def parallel_load(n, k, copies):
    """k subtrees over k slices of the 2^n addresses. copies = True gives each subtree its own address copy."""
    size = 2 ** n
    cuts = [round(j * size / k) for j in range(k + 1)]
    gates, tags = [], [f"s{j}" for j in range(k)]
    if copies:
        gates += address_copies(n, tags)
    per_tree = []
    for j, tag in enumerate(tags):
        g = unary_iteration(n, cuts[j], cuts[j + 1], tag if copies else "", controlled=False)
        if not copies:                           # shared address, separate ancilla chains
            g = [tuple(("t", tag, q[2]) if isinstance(q, tuple) and q and q[0] == "t" else q for q in gate)
                 for gate in g]
        per_tree.append(g)
    for g in per_tree:
        gates += g
    return gates


def multiplexed_rotation(n):
    """Uniformly controlled rotation on one flag qubit: 2^n rotations with a CNOT from an address bit between
    each pair (Gray-code order). The angles do not matter for the count."""
    gates = []
    for i in range(2 ** n):
        gates.append(("rot", "flag"))
        bit = (i ^ (i + 1)).bit_length() - 1 if i + 1 < 2 ** n else n - 1
        gates.append(("cx", ("a", "", n - 1 - min(bit, n - 1)), "flag"))
    return gates


# --------------------------------------------------------------------------- the check
def simulate(gates, n, address, ctrl=1, tags=("",)):
    """Run the gate list on one computational basis state. Returns the list of leaves that fired."""
    bits = {"ctrl": ctrl}
    for k in range(n):
        bits[("a", "", k)] = (address >> (n - 1 - k)) & 1
    fired = []
    for g in gates:
        kind = g[0]
        if kind == "and":
            _, c1, c2, neg, t = g
            assert bits.get(t, 0) == 0, "AND onto a qubit that is not clean"
            bits[t] = bits.get(c1, 0) & (bits.get(c2, 0) ^ int(neg))
        elif kind == "and2":
            _, c1, v1, c2, neg, t = g
            assert bits.get(t, 0) == 0
            bits[t] = int(bits.get(c1, 0) == v1) & (bits.get(c2, 0) ^ int(neg))
        elif kind == "cx":
            _, c, t = g
            bits[t] = bits.get(t, 0) ^ bits.get(c, 0)
        elif kind == "cx2":
            _, c, v, t = g
            bits[t] = bits.get(t, 0) ^ 1          # t becomes [c == v] AND a_k from [c == v] AND not a_k
            bits[t] = bits[t] if bits.get(c, 0) == v else bits[t] ^ 1
        elif kind == "erase":
            bits[g[3]] = 0
        elif kind == "leaf":
            if bits.get(g[1], 0):
                fired.append(g[2])
        elif kind == "leaf_bit":
            if bits.get(g[1], 0) == g[2]:
                fired.append(g[3])
    assert all(v == 0 for q, v in bits.items() if isinstance(q, tuple) and q[0] == "t"), "ancilla left dirty"
    return fired


def check_small():
    """Exhaustive check on basis states."""
    checked = 0
    for n in range(1, 7):
        g = unary_iteration(n)
        for addr in range(2 ** n):
            assert simulate(g, n, addr, 1) == [addr]
            assert simulate(g, n, addr, 0) == []
            checked += 2
        if n >= 2:
            g = unary_iteration(n, controlled=False)
            for addr in range(2 ** n):
                assert simulate(g, n, addr) == [addr]
                checked += 1
        for k in (2, 3, 5):
            if 2 ** n < k:
                continue
            for copies in (True, False):
                g = parallel_load(n, k, copies) if n >= 2 else None
                if g is None:
                    continue
                for addr in range(2 ** n):
                    assert simulate(g, n, addr) == [addr], (n, k, copies, addr)
                    checked += 1
    return checked


# --------------------------------------------------------------------------- the count
def roles(g):
    """[(qubit, role)] with role 'z' diagonal on the qubit, 'x' X-type on it, 'o' anything else."""
    kind = g[0]
    if kind == "and":
        return [(g[1], "z"), (g[2], "z"), (g[4], "x")]
    if kind == "and2":
        return [(g[1], "z"), (g[3], "z"), (g[5], "x")]
    if kind == "cx":
        return [(g[1], "z"), (g[2], "x")]
    if kind == "cx2":
        return [(g[1], "z"), (g[3], "x")]
    if kind == "erase":
        return [(g[1], "z"), (g[2], "z"), (g[3], "o")]
    if kind in ("leaf", "leaf_bit"):
        return [(g[1], "z")]
    if kind == "rot":
        return [(g[1], "o")]
    raise ValueError(kind)


def schedule(gates, weight):
    """Depth of the gate list in both orderings. weight maps a gate kind to the layers it takes (default 0)."""
    depth = {}
    for ordering in ("as_written", "commuting"):
        front = {}
        deepest = 0.0
        for g in gates:
            rs = roles(g)
            start = 0.0
            for q, r in rs:
                f = front.get(q)
                if f is None:
                    continue
                if ordering == "as_written":
                    start = max(start, f["z"], f["x"], f["o"])
                elif r == "z":
                    start = max(start, f["x"], f["o"])
                elif r == "x":
                    start = max(start, f["z"], f["o"])
                else:
                    start = max(start, f["z"], f["x"], f["o"])
            end = start + weight.get(g[0], 0.0)
            for q, r in rs:
                f = front.setdefault(q, {"z": 0.0, "x": 0.0, "o": 0.0})
                f[r] = max(f[r], end)
            deepest = max(deepest, end)
        depth[ordering] = deepest
    return depth


def count(gates, t_rot=1.0):
    """T count, T-depth and reaction depth in both orderings, and the qubits touched.

    The reaction depth is the same schedule with one more layer per measured erasure (ERASE_LAYERS)."""
    weight = {"and": 1.0, "and2": 1.0, "rot": t_rot}
    n_t = sum(T_PER_AND for g in gates if g[0] in ("and", "and2")) + sum(t_rot for g in gates if g[0] == "rot")
    depth = schedule(gates, weight)
    reaction = schedule(gates, {**weight, "erase": float(ERASE_LAYERS)})
    qubits = {q for g in gates for q, _ in roles(g)}
    return {"n_and": sum(g[0] in ("and", "and2") for g in gates), "n_t": n_t, "t_depth": depth,
            "f_star": {o: (n_t / d if d else None) for o, d in depth.items()},
            "ancilla_qubits": sum(isinstance(q, tuple) and q[0] == "t" for q in qubits),
            "address_copy_qubits": sum(isinstance(q, tuple) and q[0] == "a" and q[1] != "" for q in qubits),
            "n_erase": sum(g[0] == "erase" for g in gates),
            "reaction_depth": reaction,
            "meas_layers": {o: reaction[o] - depth[o] for o in depth},
            "t_per_reaction_layer": {o: (n_t / d if d else None) for o, d in reaction.items()}}


def main():
    sys.setrecursionlimit(10000)
    checked = check_small()
    out = {"cards": "R4-ch04-N02, R4-ch04-N03, R4-ch04-N09, 2026-12-21",
           "command": "python unary_iteration_depth.py",
           "sources": {"unary iteration": "arXiv:1805.03662 Sec. III.A: L - 1 ANDs, T-count 4 L - 4, log L ancillae",
                       "AND": "arXiv:1709.06648 Fig. 3: T-count 4 and measurement depth 1 to compute, T-count 0 to erase"},
           "basis_states_checked": checked, "t_per_and": T_PER_AND, "single_tree": [], "model_address_bits": N_MODEL}
    print(f"basis-state checks passed: {checked}")
    print(" n        L   ANDs      N_T      D_T   F* (as written, commuting)      D_R   N_T / D_R")
    for n in list(range(2, 13)) + [N_MODEL]:
        c = count(unary_iteration(n))
        assert c["n_and"] == 2 ** n - 1 and c["n_t"] == 4 * 2 ** n - 4
        # one erasure per AND, each in sequence with the ANDs: D_R = 2 D_T in both orderings
        assert c["n_erase"] == c["n_and"]
        assert all(c["reaction_depth"][o] == 2 * c["t_depth"][o] == 2 * (2 ** n - 1) for o in c["t_depth"])
        out["single_tree"].append({"n": n, "L": 2 ** n, **c})
        print(f"{n:2d} {2 ** n:8d} {c['n_and']:6d} {c['n_t']:8.0f} {c['t_depth']['as_written']:8.0f}   "
              f"{c['f_star']['as_written']:.3f} {c['f_star']['commuting']:.3f}                "
              f"{c['reaction_depth']['as_written']:8.0f}   {c['t_per_reaction_layer']['as_written']:.3f}")
    n = N_MODEL
    out["parallel_subtrees"] = []
    print(f"\nparallel subtrees at n = {n} (uncontrolled walk)")
    print(" k copies      N_T      D_T      F*   ancillas  address copies  LQ per subtree      D_R   N_T / D_R")
    for k in (1, 2, 3, 4):
        for copies in (True, False):
            g = parallel_load(n, k, copies)
            c = count(g)
            ordering = "as_written" if copies else "commuting"
            other = "commuting" if copies else "as_written"
            per = (c["ancilla_qubits"] + c["address_copy_qubits"]) / k
            row = {"k": k, "own_address_copy": copies, "ordering": ordering, "n_t": c["n_t"],
                   "t_depth": c["t_depth"][ordering], "f_star": c["f_star"][ordering],
                   "t_depth_other_ordering": c["t_depth"][other],
                   "ancilla_qubits": c["ancilla_qubits"], "address_copy_qubits": c["address_copy_qubits"],
                   "lq_per_subtree": per, "lq_all_subtrees": c["ancilla_qubits"] + c["address_copy_qubits"],
                   "n_erase": c["n_erase"], "reaction_depth": c["reaction_depth"][ordering],
                   "reaction_depth_other_ordering": c["reaction_depth"][other],
                   "meas_layers": c["meas_layers"][ordering],
                   "t_per_reaction_layer": c["t_per_reaction_layer"][ordering]}
            out["parallel_subtrees"].append(row)
            print(f"{k:2d} {str(copies):6s} {c['n_t']:8.0f} {row['t_depth']:8.0f} {row['f_star']:7.3f} "
                  f"{c['ancilla_qubits']:9d} {c['address_copy_qubits']:14d} {per:8.1f}             "
                  f"{row['reaction_depth']:8.0f}   {row['t_per_reaction_layer']:.3f}")
    out["multiplexed_rotation"] = []
    print("\nmultiplexed rotation on the flag qubit, t_rot T gates per rotation in sequence")
    for n in (4, 8, 12):
        c = count(multiplexed_rotation(n), t_rot=30.0)
        assert c["n_erase"] == 0 and c["reaction_depth"] == c["t_depth"]      # no AND, so no erasure
        out["multiplexed_rotation"].append({"n": n, "n_t": c["n_t"], "t_depth": c["t_depth"],
                                            "f_star": c["f_star"], "reaction_depth": c["reaction_depth"],
                                            "t_per_reaction_layer": c["t_per_reaction_layer"]})
        print(f"n = {n:2d}: N_T = {c['n_t']:.0f}, D_T = {c['t_depth']['commuting']:.0f}, "
              f"F* = {c['f_star']['commuting']:.3f}, D_R = {c['reaction_depth']['commuting']:.0f}, "
              f"N_T / D_R = {c['t_per_reaction_layer']['commuting']:.3f}")
    three = next(r for r in out["parallel_subtrees"] if r["k"] == 3 and r["own_address_copy"])
    one = out["single_tree"][-1]
    out["summary"] = {
        "f_star_single_tree": one["f_star"]["as_written"],
        "f_star_single_tree_commuting": one["f_star"]["commuting"],
        "model_parallelism_2033": 4,
        "f_star_three_subtrees": three["f_star"],
        "model_subtree_f_star": 12,
        "lq_per_subtree_uncontrolled": three["lq_per_subtree"],
        "lq_per_subtree_with_a_control_copy": three["lq_per_subtree"] + 2,
        "model_subtree_lq": 34,
        "lq_three_subtrees": three["lq_all_subtrees"],
        "model_extra_lq_for_baseline": 102,
        "f_star_multiplexed_rotation": out["multiplexed_rotation"][-1]["f_star"]["commuting"],
        # card R9-ch04-07, 2026-12-28: the reaction depth D_R = D_T + D_M, one layer per measured erasure
        "erase_layers_per_erasure": ERASE_LAYERS,
        "t_count_single_tree": one["n_t"],
        "t_depth_single_tree": one["t_depth"]["as_written"],
        "reaction_depth_single_tree": one["reaction_depth"]["as_written"],
        "reaction_depth_single_tree_commuting": one["reaction_depth"]["commuting"],
        "reaction_over_t_depth_single_tree": one["reaction_depth"]["as_written"] / one["t_depth"]["as_written"],
        "t_per_reaction_layer_single_tree": one["t_per_reaction_layer"]["as_written"],
        "t_count_three_subtrees": three["n_t"],
        "t_depth_three_subtrees": three["t_depth"],
        "reaction_depth_three_subtrees": three["reaction_depth"],
        "reaction_depth_three_subtrees_other_ordering": three["reaction_depth_other_ordering"],
        "reaction_over_t_depth_three_subtrees": three["reaction_depth"] / three["t_depth"],
        "t_per_reaction_layer_three_subtrees": three["t_per_reaction_layer"],
        "reaction_over_t_depth_multiplexed_rotation":
            out["multiplexed_rotation"][-1]["reaction_depth"]["commuting"]
            / out["multiplexed_rotation"][-1]["t_depth"]["commuting"],
        "t_per_reaction_layer_multiplexed_rotation":
            out["multiplexed_rotation"][-1]["t_per_reaction_layer"]["commuting"],
    }
    out["reaction_depth_card"] = ("R9-ch04-07, 2026-12-28: reaction_depth, meas_layers, n_erase and "
                                  "t_per_reaction_layer added to every row. Earlier keys unchanged")
    path = HERE / "unary_iteration_depth.json"
    path.write_text(json.dumps(out, indent=1) + "\n")
    print("\nsummary", json.dumps(out["summary"], indent=1))
    print("wrote", path.name)


if __name__ == "__main__":
    main()
