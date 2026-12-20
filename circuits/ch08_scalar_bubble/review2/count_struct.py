"""Count gates from the QASM step files and the headline assembly; structural checks."""
import sys, json, math, collections
import os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from qparse import *

D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "")   # circuits/ch08_scalar_bubble/
man = json.load(open(D + "manifest.json"))


def count(ops):
    c = collections.Counter()
    for name, qs, p, cond in ops:
        key = name if cond is None else "if_" + name
        c[key] += 1
        if name == "rz":
            if quarter(p):
                c["rz_quarter_multiple"] += 1
            if abs(math.remainder(p, PI / 8)) < 1e-9:
                c["rz_pi8_multiple"] += 1
            if abs(math.remainder(p, 2 * PI)) < 1e-6:
                c["rz_near_identity"] += 1
    return c


def feedforward_check(ops, n_data):
    """every measure: preceded on that qubit by h; ancilla used only as ccx target/phase/h/measure/x;
    after measure the next two ops are if(c) cz on the ccx controls and if(c) x on the ancilla."""
    bad = []
    last_ccx = {}
    anc_zero = collections.defaultdict(lambda: True)
    for i, (name, qs, p, cond) in enumerate(ops):
        if name == "ccx":
            a, b, t = qs
            if t < n_data:
                bad.append((i, "ccx target is data"))
            if not anc_zero[t]:
                bad.append((i, "ccx onto ancilla not known to be |0>"))
            last_ccx[t] = (a, b)
            anc_zero[t] = False
        if name == "measure":
            q = qs[0]
            if ops[i - 1][0] != "h" or ops[i - 1][1] != (q,):
                bad.append((i, "measure not preceded by h"))
            n1, n2 = ops[i + 1], ops[i + 2]
            a, b = last_ccx[q]
            if not (n1[0] == "cz" and set(n1[1]) == {a, b} and n1[3] == p):
                bad.append((i, f"bad cz feedforward {n1}"))
            if not (n2[0] == "x" and n2[1] == (q,) and n2[3] == p):
                bad.append((i, f"bad reset {n2}"))
            # the ancilla's phase op between ccx and h must be diagonal
            anc_zero[q] = True
        if cond is not None and name not in ("cz", "x"):
            bad.append((i, "non-Pauli conditioned"))
        for q in qs:
            if q >= n_data and name not in ("ccx", "measure", "h", "x", "rz", "t", "tdg", "s", "sdg", "z"):
                bad.append((i, f"ancilla used by {name}"))
            if q >= n_data and name in ("rz", "t", "tdg") and False:
                pass
    # ancilla ops between ccx and h: only diagonal single-qubit
    return bad


for inst, nsite, nq_site, steps in [("bubble_6x6_nphi16", 36, 4, 20), ("family_8x8_nphi8", 64, 3, 12)]:
    for mode in ("", "_toffoli"):
        f = D + f"{inst}_step{mode}.qasm"
        head, body, nq, nc = read_qasm(f)
        ops = [parse_line(l) for l in body]
        c = count(ops)
        used = sorted({q for o in ops for q in o[1]})
        print(f"== {inst}{mode}: declared qubits {nq}, cbits {nc}, used {len(used)} (max {used[-1]}), lines {len(ops)}")
        print("   per step:", dict(sorted(c.items())))
        print("   per site-step: rz %.3f  T %.3f  ccx %.3f" % (c["rz"] / nsite, (c["t"] + c["tdg"]) / nsite, c["ccx"] / nsite))
        if mode == "":
            n_data = nsite * nq_site
            bad = feedforward_check(ops, n_data)
            print("   feedforward issues:", bad[:5], len(bad))
            entry = [e for e in man["files"] if e["unit_file"] == f"{inst}_step.qasm"][0]
            hl = entry["full_circuits"]["headline"]
            # assemble myself
            first = list(body)
            for idx, old, new in hl["first_step_replace"]:
                assert first[idx] == old, idx
                first[idx] = new
            full_body = hl["prologue"] + first + body * (entry["repetitions"] - 1) + hl["epilogue"]
            fops = [parse_line(l) for l in full_body]
            fc = count(fops)
            print(f"   headline assembled ({entry['repetitions']} reps, prologue {len(hl['prologue'])}, epilogue {len(hl['epilogue'])}):",
                  "rz", fc["rz"], "T", fc["t"] + fc["tdg"], "ccx", fc["ccx"], "measure", fc["measure"],
                  "rz quarter", fc["rz_quarter_multiple"], "rz pi/8 mult", fc["rz_pi8_multiple"], "near-identity", fc["rz_near_identity"])
            T_tot = fc["t"] + fc["tdg"] + 7 * fc["ccx"]
            print(f"   exact T incl. 7T/Toffoli: {T_tot}  per site-step {T_tot / (nsite * entry['repetitions'])}")
