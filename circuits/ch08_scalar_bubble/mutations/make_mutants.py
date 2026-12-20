"""Single-fault mutants of the Ch. 8 generator, each written into a private copy of a mini-repository.
usage: make_mutants.py [out dir]   (make_mutants3.py is the set of 2026-12-20; run it the same way)"""
import json
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
# The mini-repository each mutant gets: these folders of the repository root, copied as they are now.
BASE = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
PARTS = ["applications/ch08_baryogenesis", "circuits/ch08_scalar_bubble", "estimates"]
IGNORE = shutil.ignore_patterns("__pycache__", "mutations", "review2", "*.pkl")
# Output folder (default ./mutants in the current directory). Put it outside the repository: ~0.5 GB for 63 copies.
OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("-") else "mutants")
B = "circuits/ch08_scalar_bubble/build.py"
C = "circuits/ch08_scalar_bubble/count.py"

# (id, category, description, file, old, new, expected occurrences)
M = [
    ("M01", "angle sign", "on-site angle sign flipped on the weight-3 strings only", B,
     "        c.z_string([reg[q] for q in range(len(reg)) if (S >> q) & 1], strings[S])",
     "        c.z_string([reg[q] for q in range(len(reg)) if (S >> q) & 1], "
     "strings[S] * (-1 if bin(S).count('1') == 3 else 1))", 1),
    ("M02", "angle sign", "kinetic ZZ angles with the opposite sign (exp(+i tau Pi^2/2))", B,
     "        c.z_string((reg[a], reg[b]), tau * dpi * dpi * 2.0 ** ((n - 1 - a) + (n - 1 - b)) / 2.0)",
     "        c.z_string((reg[a], reg[b]), -tau * dpi * dpi * 2.0 ** ((n - 1 - a) + (n - 1 - b)) / 2.0)", 1),
    ("M03", "angle sign", "QFT rotation at distance 3 (pi/8 on the ancilla) with the opposite sign; exists at n_q >= 4 only", B,
     "    c.add(\"ccx\", (a, b, anc))\n    c.phase(lam, anc)",
     "    c.add(\"ccx\", (a, b, anc))\n    c.phase(-lam if abs(abs(lam) - PI / 8) < 1e-12 else lam, anc)", 1),
    ("M04", "angle sign", "centering angle of qubit 1 with the opposite sign", B,
     "        out.append(lam)\n    return out",
     "        out.append(-lam if q == 1 else lam)\n    return out", 1),
    ("M05", "angle sign", "inverse QFT: the distance-2 phase (pi/4) not negated", B,
     "        seq = [(o[0], -o[1], o[2], o[3]) if o[0] == \"cp\" else o for o in reversed(seq)]",
     "        seq = [(o[0], (o[1] if abs(o[1] - PI / 4) < 1e-12 else -o[1]), o[2], o[3]) if o[0] == \"cp\" else o "
     "for o in reversed(seq)]", 1),
    ("M06", "drop a gate", "one CX of the closing ladder dropped on weight-4 strings (n_q = 4 only)", B,
     "        for a in reversed(qubits[:-1]):",
     "        for a in reversed(qubits[:-1] if len(qubits) < 4 else qubits[1:-1]):", 1),
    ("M07", "drop a gate", "H on the last qubit of the QFT dropped when n_q = 4", B,
     "        seq.append((\"h\", q))",
     "        if not (n == 4 and q == n - 1):\n            seq.append((\"h\", q))", 1),
    ("M08", "drop a gate", "H before the measurement of the AND ancilla dropped", B,
     "        c.add(\"h\", (anc,))\n        c.add(\"measure\", (anc,), cbit)",
     "        c.add(\"measure\", (anc,), cbit)", 1),
    ("M09", "drop a gate", "the link between sites 14 and 20 left out (a link of the 6^2 lattice only)", B,
     "        c.begin(\"link\", step, (x, y))",
     "        if (x, y) == (14, 20):\n            continue\n        c.begin(\"link\", step, (x, y))", 1),
    ("M10", "drop a gate", "the last gate of step 8 dropped (circuits of 8 or more steps only)", B,
     "        _emit_step(c, inst, d, first if s == 0 else strings, cphase, s)",
     "        _emit_step(c, inst, d, first if s == 0 else strings, cphase, s)\n"
     "        if s == 7:\n            del c.ops[-1]\n            del c.labels[-1]", 1),
    ("M11", "swap controls", "Toffoli of the AND with a control and the target exchanged", B,
     "    c.add(\"ccx\", (a, b, anc))\n    c.phase(",
     "    c.add(\"ccx\", (a, anc, b))\n    c.phase(", 1),
    ("M12", "swap controls", "classically controlled CZ on (control, ancilla) in place of the two controls", B,
     "        c.add(\"cz\", (a, b), None, cbit)",
     "        c.add(\"cz\", (a, anc), None, cbit)", 1),
    ("M13", "swap controls", "controlled-S: both CX with control and target exchanged", B,
     "        c.add(\"cx\", (a, b))\n        c.phase(-lam / 2, b)\n        c.add(\"cx\", (a, b))",
     "        c.add(\"cx\", (b, a))\n        c.phase(-lam / 2, b)\n        c.add(\"cx\", (b, a))", 1),
    ("M14", "swap controls (equivalent)", "QFT controlled phase with its two qubits exchanged: the same unitary, "
     "a different gate list. Expected to pass every physics test", B,
     "            seq.append((\"cp\", PI / 2 ** (cc - q), cc, q))",
     "            seq.append((\"cp\", PI / 2 ** (cc - q), q, cc))", 1),
    ("M15", "wrong index", "link ZZ weight 2^(q+q) in place of 2^(q+q')", B,
     "kappa * dphi * dphi * 2.0 ** (q + qp) / 2.0)",
     "kappa * dphi * dphi * 2.0 ** (q + q) / 2.0)", 1),
    ("M16", "off by one", "QFT loop bound: the controlled phase at distance 3 left out (n_q = 4 only)", B,
     "        for cc in range(q + 1, n):",
     "        for cc in range(q + 1, min(n, q + 3)):", 1),
    ("M17", "off by one", "kinetic weight exponent (n - a) in place of (n - 1 - a)", B,
     "2.0 ** ((n - 1 - a) + (n - 1 - b)) / 2.0)",
     "2.0 ** ((n - a) + (n - 1 - b)) / 2.0)", 1),
    ("M18", "off by one", "centering layer stops one qubit short (the top qubit has a Clifford phase at N_phi = 16: "
     "counts unchanged)", B,
     "    for q in range(n_q):\n        lam = math.fmod(",
     "    for q in range(n_q - 1):\n        lam = math.fmod(", 1),
    ("M19", "off by one", "merged first centering layer applied in steps 1 and 2", B,
     "first if s == 0 else strings, cphase, s)",
     "first if s <= 1 else strings, cphase, s)", 1),
    ("M20", "wrong site ordering", "neighbour at distance 2 on sides of length 5 or more (6^2 and 8^2 only)", B,
     "        nb = np.roll(idx, -1, axis=ax).ravel()",
     "        nb = np.roll(idx, -1 if L < 5 else -2, axis=ax).ravel()", 1),
    ("M21", "off by one", "link block: n_q - 1 rounds in place of n_q", B,
     "    n = len(reg_x)\n    for r in range(n):",
     "    n = len(reg_x)\n    for r in range(n - 1):", 1),
    ("M22", "wrong site ordering", "bit order inside a site register reversed", B,
     "    return [x * inst.n_q + q for q in range(inst.n_q)]",
     "    return [x * inst.n_q + (inst.n_q - 1 - q) for q in range(inst.n_q)]", 1),
    ("M23", "wrong site ordering", "link table built on a column-major site index (same lattice when it is square)", B,
     "    idx = np.arange(V).reshape(dims)",
     "    idx = np.arange(V).reshape(dims, order=\"F\")", 1),
    ("M24", "wrong index", "classically controlled CZ reads bit 0 in place of the bit just measured", B,
     "        c.add(\"cz\", (a, b), None, cbit)",
     "        c.add(\"cz\", (a, b), None, 0)", 1),
    ("M25", "count walker", "tdg classified as Clifford by the walker", B,
     "CLIFFORD_GATES = {\"h\", \"x\", \"z\", \"s\", \"sdg\", \"cx\", \"cz\"}\nT_GATES = {\"t\", \"tdg\"}",
     "CLIFFORD_GATES = {\"h\", \"x\", \"z\", \"s\", \"sdg\", \"cx\", \"cz\", \"tdg\"}\nT_GATES = {\"t\"}", 1),
    ("M26", "count convention", "count.py: 4 T per Toffoli in place of 7", C,
     "    return toffoli_t(n_toffoli, \"textbook\") + n_t + n_rot * c_t",
     "    return toffoli_t(n_toffoli, \"jones\") + n_t + n_rot * c_t", 1),
    ("M27", "wrong value", "Trotter step tau = dt x a m_phi in place of dt / a m_phi", B,
     "        return self.dt_mphi / self.a_mphi",
     "        return self.dt_mphi * self.a_mphi", 1),
    ("M28", "workspace", "every site uses workspace qubit 0 (29 allocated workspace qubits never touched)", B,
     "        anc = inst.n_data + x % nw if nw else None",
     "        anc = inst.n_data if nw else None", 1),
    ("M29", "wrong value", "on-site layer without the factor h^2 on the potential", B,
     "    f = d.h ** 2 * d.s ** 2 * potential_u(phi / d.s, inst.alpha) + 0.5 * d.coordination * (phi - d.phi_c) ** 2",
     "    f = d.s ** 2 * potential_u(phi / d.s, inst.alpha) + 0.5 * d.coordination * (phi - d.phi_c) ** 2", 1),
    ("M30", "wrong value", "exact-phase table: 5 pi/4 written as Z, Tdg (used by the last centering layer at N_phi = 4 only)", B,
     "5: (\"z\", \"t\")", "5: (\"z\", \"tdg\")", 1),
    ("M31", "drop a gate", "the X reset of the AND ancilla dropped on sites 30 and up (sites that reuse a workspace qubit)", B,
     "        kinetic_block(c, reg, d.tau, d.dpi, anc, (x % nw) if nw else None, cphase, step, x)",
     "        _n0 = len(c.ops)\n"
     "        kinetic_block(c, reg, d.tau, d.dpi, anc, (x % nw) if nw else None, cphase, step, x)\n"
     "        if x >= 30:\n"
     "            _keep = [i for i in range(len(c.ops)) if i < _n0 or not (c.ops[i][0] == 'x' and c.ops[i][3] is not None)]\n"
     "            c.ops = [c.ops[i] for i in _keep]\n"
     "            c.labels = [c.labels[i] for i in _keep]", 1),
    ("M32", "angle sign", "link angle sign flipped on the links of sites 30 and up only", B,
     "        link_block(c, regs[x], regs[y], -d.tau * w, d.dphi)",
     "        link_block(c, regs[x], regs[y], (d.tau if x >= 30 else -d.tau) * w, d.dphi)", 1),
    ("M33", "depth walker", "weighted_depth: a conditioned gate does not wait for its measurement", B,
     "        if op[3] is not None:\n            start = max(start, cl_free[op[3]])\n", "", 1),
    ("M34", "export", "QASM writer: rz angles written with six decimals", B,
     "    body = f\"rz({param!r}) {args};\" if name == \"rz\" else f\"{name} {args};\"",
     "    body = f\"rz({param:.6f}) {args};\" if name == \"rz\" else f\"{name} {args};\"", 1),
    ("M35", "export", "manifest: repetitions one short", B,
     "repetitions=inst.n_steps,", "repetitions=inst.n_steps - 1,", 1),
    ("M36", "export", "manifest: prologue and epilogue exchanged (D^dag first, D last)", B,
     "        centering_block(pro, site_register(inst, x), False)\n        centering_block(epi, site_register(inst, x), True)",
     "        centering_block(pro, site_register(inst, x), True)\n        centering_block(epi, site_register(inst, x), False)", 1),
    ("M37", "stand-in", "lambda / m_phi stand-in 0.25 in place of 0.194", B,
     "LAMBDA_STAND_IN = 0.194", "LAMBDA_STAND_IN = 0.25", 1),
    ("M38", "depth walker", "weighted_depth: Toffoli layers not counted", B,
     "\"toffoli\": w_toffoli,", "\"toffoli\": 0.0,", 1),
    ("M39", "count convention", "count.py: synthesis tolerance from rotations plus Toffolis", C,
     "    eps = eps_rot_for(tot[\"rot\"], EPS_SYN)", "    eps = eps_rot_for(tot[\"rot\"] + tot[\"toffoli\"], EPS_SYN)", 1),
    ("M40", "depth walker", "rotation_layers: a conditioned gate does not wait for its measurement", B,
     "        if op[3] is not None:\n            v = max(v, cl_free[op[3]])\n", "", 1),
]


def copy_base(dst):
    for part in PARTS:
        shutil.copytree(os.path.join(BASE, part), os.path.join(dst, part), ignore=IGNORE)


def main():
    if os.path.commonpath([OUT, BASE]) == BASE:
        raise SystemExit(f"{OUT} is inside the repository: give an output folder outside it")
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    index = []
    for mid, cat, desc, rel, old, new, n in M:
        dst = os.path.join(OUT, mid)
        copy_base(dst)
        path = os.path.join(dst, rel)
        src = open(path).read()
        assert src.count(old) == n, (mid, src.count(old))
        open(path, "w").write(src.replace(old, new))
        index.append(dict(id=mid, category=cat, description=desc, file=rel))
    copy_base(os.path.join(OUT, "M00"))
    index.insert(0, dict(id="M00", category="control", description="unmutated copy", file=""))
    json.dump(index, open(os.path.join(OUT, "index.json"), "w"), indent=1)
    print(len(index), "copies")


if __name__ == "__main__":
    main()
