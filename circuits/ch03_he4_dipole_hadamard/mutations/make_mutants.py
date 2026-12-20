"""Single-fault mutants of the Ch. 3 generator (build.py) and counter (count.py).
usage: make_mutants.py <source dir> <out dir> [NEG]
<source dir> is circuits/ch03_he4_dipole_hadamard (the folder above this one). Each mutant is written as
<out dir>/<name>/<file>, with <out dir>/manifest.json listing them. NEG, the index of a configuration with a
negative amplitude that exists only at D = 600 (455 in the recorded run), adds the second batch
(M18b, M27, M29, M33).
Then, per mutant: run_mutant.sh <out dir> <work dir> <name>, optionally run_mine.sh, and collect.py."""
import json, sys
from pathlib import Path
src_dir = Path(sys.argv[1]); out = Path(sys.argv[2])
M = []
def mut(name, kind, desc, old, new, file="build.py"):
    M.append(dict(name=name, kind=kind, desc=desc, old=old, new=new, file=file))

mut("M01_fourier_sign_lsb", "angle sign", "Fourier state: sign of the rotation on the least significant qubit flipped",
    "rz_any(c, q, -2 * PI * 2 ** j / 2 ** b)", "rz_any(c, q, (2 if j == 0 else -2) * PI * 2 ** j / 2 ** b)")
mut("M02_mux_ry_sign", "angle sign", "uniformly controlled R_y: sign of the last Gray-code angle flipped",
    "        ry_any(c, target, float(phi))\n        flip =", "        ry_any(c, target, float(-phi if i == n - 1 else phi))\n        flip =")
mut("M03_prepare_children_swapped", "site ordering", "PREPARE tree: left and right child weights swapped",
    "thetas.append(2 * math.atan2(math.sqrt(right), math.sqrt(left)) if left + right > 0 else 0.0)",
    "thetas.append(2 * math.atan2(math.sqrt(left), math.sqrt(right)) if left + right > 0 else 0.0)")
mut("M04_sdg_to_s", "angle sign", "rotation with the phase gradient: S in place of S-dagger",
    '    c.add("h", target)\n    c.add("sdg", target)', '    c.add("h", target)\n    c.add("s", target)')
mut("M05_adder_drop_last_cx", "dropped gate", "adder: last CNOT a[0] -> b[0] dropped",
    '    and_erase(c, a[0], b[0], cr[1], variant)\n    c.add("cx", a[0], b[0])', '    and_erase(c, a[0], b[0], cr[1], variant)')
mut("M06_unary_drop_x", "dropped gate", "unary iteration: the X that restores the address bit after the first AND dropped",
    '        and_compute(c, flag, bit, anc)                # anc = flag AND NOT bit\n        c.add("x", bit)\n',
    '        and_compute(c, flag, bit, anc)                # anc = flag AND NOT bit\n')
mut("M07_ladder_wrong_control", "swapped controls", "step 5 ladder: AND takes identifier bit m in place of m + 1 (compute only)",
    "and_compute(c, work[m - 1], idr[m + 1], work[m])", "and_compute(c, work[m - 1], idr[m], work[m])")
mut("M08_adder_cx_reversed", "swapped controls", "adder: control and target of the carry CNOT onto a[k] exchanged (compute loop)",
    '        c.add("cx", cr[k], a[k])\n        c.add("cx", cr[k], b[k])', '        c.add("cx", a[k], cr[k])\n        c.add("cx", cr[k], b[k])')
mut("M09_mux_control_order", "swapped controls", "uniformly controlled R_y: Gray-code CNOT controls taken in reversed order",
    'c.add("cx", controls[l - 1 - flip], target)', 'c.add("cx", controls[flip], target)')
mut("M10_erase_loop_bound", "loop bound", "step 5: last index not erased (range(1, D - 1))",
    "for i in range(1, D):                          # index 0 needs no flip", "for i in range(1, D - 1):")
mut("M11_ladder_uncompute_bound", "loop bound", "step 5 ladder: uncompute stops one AND early",
    "for m in range(n_id - 2, 0, -1):", "for m in range(n_id - 2, 1, -1):")
mut("M12_enum_bit_order_erase", "site ordering", "step 5: index bits taken least significant first",
    'if (i >> (L - 1 - t)) & 1:\n                    c.add("cx", flag, enum[t])', 'if (i >> t) & 1:\n                    c.add("cx", flag, enum[t])')
mut("M13_jw_string_short", "loop bound", "Jordan-Wigner string: last Z of each X Z..Z X and Y Z..Z Y dropped",
    'zs = tuple((k, "Z") for k in range(p + 1, q))', 'zs = tuple((k, "Z") for k in range(p + 1, q - 1))')
mut("M14_select_spin_order", "site ordering", "SELECT: Paulis applied to the spin partner mode (q ^ 1)",
    "c.add(gate[pauli], flag, sys_q[q])", "c.add(gate[pauli], flag, sys_q[q ^ 1])")
mut("M15_fourier_bit_order", "site ordering", "Fourier state: qubit weights reversed",
    "rz_any(c, q, -2 * PI * 2 ** j / 2 ** b)", "rz_any(c, q, -2 * PI * 2 ** (b - 1 - j) / 2 ** b)")
mut("M16_angle_floor", "loop bound", "angle integer truncated in place of rounded",
    "return int(round(alpha * 2 ** b / (2 * PI)))", "return int(alpha * 2 ** b / (2 * PI))")
mut("M17_export_feedforward_qubit", "swapped controls", "QASM export of the AND erasure: CZ on (a, t) in place of (a, b)",
    'lines.append(f"if (m) {{ cz {a}, {b}; x {t}; }}")', 'lines.append(f"if (m) {{ cz {a}, {t}; x {t}; }}")')
mut("M18_sign_index_450", "dropped gate", "step 2: the sign Z of configuration 450 dropped (exists only at D = 600)",
    "if inst.amps[i] < 0 and flag is not None:", "if inst.amps[i] < 0 and flag is not None and i != 450:")
mut("M19_erase_low_bits_large_L", "loop bound", "step 5: only the first 7 index bits are flipped (differs only for L > 7, i.e. D = 600)",
    "            for t in range(L):\n                if (i >> (L - 1 - t)) & 1:", "            for t in range(min(L, 7)):\n                if (i >> (L - 1 - t)) & 1:")
mut("M20_quarter_tolerance", "dropped gate", "rz_any: tolerance for 'multiple of pi/4' raised to 1e-3, which drops the smallest Fourier rotation",
    "def is_quarter_multiple(theta: float, tol: float = 1e-11) -> bool:", "def is_quarter_multiple(theta: float, tol: float = 1e-3) -> bool:")
mut("M21_depth_walker_min", "count walker", "weighted_depth: min in place of max over the gate's qubits",
    "t = max(ready[q] for q in qs) + weight.get(classify(op), 0.0)", "t = min(ready[q] for q in qs) + weight.get(classify(op), 0.0)")
mut("M22_sign_index_3", "dropped gate", "step 2: the sign Z of configuration 3 dropped",
    "if inst.amps[i] < 0 and flag is not None:", "if inst.amps[i] < 0 and flag is not None and i != 3:")
mut("M23_identifier_cnot_dropped", "dropped gate", "identifier: the CNOTs of row 0 are skipped in steps 3-4 and 6",
    "        for k, r in enumerate(rows):\n            for p in range(inst.n_modes):\n                if (r >> p) & 1:",
    "        for k, r in enumerate(rows):\n            for p in range(inst.n_modes):\n                if (r >> p) & 1 and k != 0:")
mut("M24_unary_drop_cx", "dropped gate", "unary iteration: the CNOT that turns the AND to the upper half dropped",
    '        c.add("cx", flag, anc)                        # anc = flag AND bit\n', '')
mut("M25_count_4T_per_toffoli", "count walker", "count.py: every Toffoli counted at 4 T (the 'jones' key) where the convention is 7 T",
    '"textbook"', '"jones"', file="count.py")
mut("M26_count_group_t", "count walker", "count.py: c_T from N_rot + 1",
    "eps = eps_rot_for(n_rot, EPS_SYN)", "eps = eps_rot_for(n_rot + 1, EPS_SYN)", file="count.py")
manifest = []
for m in M:
    text = (src_dir / m["file"]).read_text()
    n = text.count(m["old"])
    assert n == 1 or m["name"].startswith("M25"), (m["name"], n)
    d = out / m["name"]; d.mkdir(parents=True, exist_ok=True)
    (d / m["file"]).write_text(text.replace(m["old"], m["new"]))
    manifest.append({k: m[k] for k in ("name", "kind", "desc", "file")})
(out / "manifest.json").write_text(json.dumps(manifest, indent=1))
print(len(M), "mutants")

# second batch
M2 = []
def mut2(name, kind, desc, old, new, file="build.py"):
    M2.append(dict(name=name, kind=kind, desc=desc, old=old, new=new, file=file))
NEG = int(sys.argv[3]) if len(sys.argv) > 3 else None
if NEG is not None:
    mut2("M18b_sign_large_index", "dropped gate", f"step 2: the sign Z of configuration {NEG} (negative amplitude) dropped. It exists only at D = 600",
         "if inst.amps[i] < 0 and flag is not None:", f"if inst.amps[i] < 0 and flag is not None and i != {NEG}:")
    mut2("M27_angle_bit_level9", "angle sign", "step 1: lowest bit of one angle at level 9 flipped (exists only at D = 600)",
         "            row.append(angle_integer(alpha, b))", "            row.append(angle_integer(alpha, b) ^ (1 if (l, p) == (9, 200) else 0))")
    mut2("M29_unprepare_rz_not_negated", "angle sign", "inverse of PREPARE: rz angles not negated",
         'out.append(("rz", op[1], -op[2]))', 'out.append(("rz", op[1], op[2]))')
    mut2("M33_select_signs", "angle sign", "SELECT: sign Z applied to the strings with positive coefficient",
         '        if coeff < 0:\n            c.add("z", flag)\n    unary_iterate(c, addr', '        if coeff > 0:\n            c.add("z", flag)\n    unary_iterate(c, addr')
    for m in M2:
        text = (src_dir / m["file"]).read_text()
        assert text.count(m["old"]) == 1, m["name"]
        d = out / m["name"]; d.mkdir(parents=True, exist_ok=True)
        (d / m["file"]).write_text(text.replace(m["old"], m["new"]))
        manifest.append({k: m[k] for k in ("name", "kind", "desc", "file")})
    (out / "manifest.json").write_text(json.dumps(manifest, indent=1))
    print(len(M2), "more")
