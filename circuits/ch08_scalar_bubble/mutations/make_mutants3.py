"""The 44 mutants of the rerun, four of them moved to the lines of the second-order generator, plus
mutants of the second-order code paths and of the N_phi = 8 instance (2026-12-20)."""
import importlib.util, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("mm2", os.path.join(HERE, "make_mutants2.py"))
mm2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mm2)
mm = mm2.mm
B = mm.B
EMIT = "        _emit_step(c, inst, d, first if s == 0 else strings, cphase, s, scale if s == 0 else 1.0)"
moved = {
    "M10": (EMIT, EMIT + "\n        if s == 7:\n            del c.ops[-1]\n            del c.labels[-1]"),
    "M19": ("first if s == 0 else strings, cphase, s, scale", "first if s <= 1 else strings, cphase, s, scale"),
    "M32": ("link_block(c, regs[x], regs[y], -d.tau * w * diagonal_scale, d.dphi)",
            "link_block(c, regs[x], regs[y], (d.tau if x >= 30 else -d.tau) * w * diagonal_scale, d.dphi)"),
    "M42": ("    rec.update(_full_record(full, text))",
            "    rec.update(_full_record(build_circuit(inst, cphase, \"explicit\", product=\"first_order\") "
            "if name == \"exact\" else full, text))"),
}
for i, t in enumerate(mm.M):
    if t[0] in moved:
        old, new = moved[t[0]]
        mm.M[i] = (t[0], t[1], t[2], t[3], old, new, 1)
mm.M += [
    # second-order form and field-basis boundary (ruling of 2026-12-19)
    ("M45", "second order", "first_step_scale 1 for the second-order product (the headline at first order)", B,
     "    return 0.5 if product == \"second_order\" else 1.0", "    return 1.0 if product == \"second_order\" else 1.0", 1),
    ("M46", "second order", "link angles of step 1 not halved", B,
     "-d.tau * w * diagonal_scale, d.dphi)", "-d.tau * w, d.dphi)", 1),
    ("M47", "second order", "on-site angles of step 1 not halved", B,
     "    first = {S: scale * angle for S, angle in strings.items()}",
     "    first = {S: angle for S, angle in strings.items()}", 1),
    ("M48", "second order", "merged first centering phases halved with the diagonal layer", B,
     "first[1 << q] = first.get(1 << q, 0.0) + lam", "first[1 << q] = first.get(1 << q, 0.0) + scale * lam", 1),
    ("M49", "second order", "half angles in the diagonal layer of step 2 as well", B,
     "scale if s == 0 else 1.0)", "scale if s <= 1 else 1.0)", 1),
    ("M50", "second order", "kinetic layer of step 1 at half the step", B,
     "        kinetic_block(c, reg, d.tau, d.dpi, anc,", "        kinetic_block(c, reg, d.tau * diagonal_scale, d.dpi, anc,", 1),
    ("M51", "boundary", "last centering layer kept in the headline (readout_dropped)", B,
     "    if boundary != \"readout_dropped\":\n        for x, reg in enumerate(regs):\n            c.begin(\"centering_out\"",
     "    if True:\n        for x, reg in enumerate(regs):\n            c.begin(\"centering_out\"", 1),
    ("M52", "boundary", "first centering layer merged into step 1 with the wrong sign", B,
     "first[1 << q] = first.get(1 << q, 0.0) + lam", "first[1 << q] = first.get(1 << q, 0.0) - lam", 1),
    ("M53", "boundary", "readout_dropped without the merged first centering layer (both centering layers dropped)", B,
     "    if boundary != \"explicit\":\n        for q, lam in enumerate(centering_angles(inst.n_q)):",
     "    if boundary == \"exact\":\n        for q, lam in enumerate(centering_angles(inst.n_q)):", 1),
    ("M54", "headline", "HEADLINE product first_order", B,
     "HEADLINE = dict(cphase=\"measure\", boundary=\"readout_dropped\", product=\"second_order\")",
     "HEADLINE = dict(cphase=\"measure\", boundary=\"readout_dropped\", product=\"first_order\")", 1),
    ("M55", "export", "manifest: the headline assembly built with the exact boundary", B,
     "    \"headline\": dict(product=HEADLINE[\"product\"], boundary=HEADLINE[\"boundary\"]),",
     "    \"headline\": dict(product=HEADLINE[\"product\"], boundary=\"exact\"),", 1),
    ("M56", "export", "manifest: the record of the headline assembly taken from the exact circuit", B,
     "    rec.update(_full_record(full, text))",
     "    rec.update(_full_record(build_circuit(inst, cphase, \"exact\", product=\"first_order\") "
     "if name == \"headline\" else full, text))", 1),
    # N_phi = 8 (n_q = 3) and the 8^2 lattice
    ("M57", "angle sign", "QFT phase pi/4 (distance 2) with the opposite sign at n_q = 3 only", B,
     "            seq.append((\"cp\", PI / 2 ** (cc - q), cc, q))",
     "            seq.append((\"cp\", (-1 if n == 3 and cc - q == 2 else 1) * PI / 2 ** (cc - q), cc, q))", 1),
    ("M58", "drop a gate", "H on the last qubit of the QFT dropped when n_q = 3", B,
     "        seq.append((\"h\", q))", "        if not (n == 3 and q == n - 1):\n            seq.append((\"h\", q))", 1),
    ("M59", "off by one", "QFT loop bound: the controlled phase at distance 2 left out (n_q = 3 only)", B,
     "        for cc in range(q + 1, n):", "        for cc in range(q + 1, n if n != 3 else q + 2):", 1),
    ("M60", "drop a gate", "on-site weight-3 string left out at n_q = 3 only", B,
     "    for S in sorted(strings, key=lambda m: (bin(m).count(\"1\"), m)):\n",
     "    for S in sorted(strings, key=lambda m: (bin(m).count(\"1\"), m)):\n"
     "        if len(reg) == 3 and S == 7:\n            continue\n", 1),
    ("M61", "drop a gate", "the link between sites 50 and 58 left out (a link of the 8^2 lattice only)", B,
     "        c.begin(\"link\", step, (x, y))",
     "        if (x, y) == (50, 58):\n            continue\n        c.begin(\"link\", step, (x, y))", 1),
    ("M62", "wrong value", "conjugate spacing with K - 1 in place of K at n_q = 3 only", B,
     "dpi=2.0 * PI / (inst.K * dphi)", "dpi=2.0 * PI / ((inst.K - (inst.n_q == 3)) * dphi)", 1),
]
if __name__ == "__main__":
    if "--check" in sys.argv:
        bad = 0
        for mid, cat, desc, rel, old, new, n in mm.M:
            t = open(os.path.join(mm.BASE, rel)).read()
            if t.count(old) != n:
                print("NO MATCH", mid, desc, t.count(old)); bad += 1
        print(len(mm.M), "mutants defined,", bad, "without a match")
    else:
        mm.main()
