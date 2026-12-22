"""Reader, checker and layer counter for the squish circuits of arXiv:2612.19261 (FP).

The circuits are those of the paper's repository, https://github.com/luisdh2/discrete_subgroups_with_fermions,
read at commit b09644e. That repository carries no license, so no circuit or truth-table file of it is copied
here. This module reads a local clone, whose root is given by the environment variable FP_CIRCUITS_DIR (or by
the command line), and treats its files as data: it parses them and runs nothing from them.

Which files are FP's counts (squish_synthesis/README.md, truth_tables/final/basis_table.json):
  hop squish U_Eig.Squish (FP Tab. 10)   circuits/<G>-eig-full/{toffoli.qasm, clifford_t.qasm, spec.pla}
  color squish, base-angle (FP Tab. 5)   per angle of truth_tables/final/basis_table.json: scheme "basis" ->
                                         truth_tables/final/stage_basis/<dir>/{best.qasm, best.qz.qasm, spec.pla};
                                         scheme "value" -> circuits/<G>-<angle>-full/ (the per-value table)
  G = Q8, BT, BO, D27, D54, S108 = Sigma(36x3), S216 = Sigma(72x3), S648 = Sigma(216x3). SU(2) angles th, be
  (theta, beta registers), SU(3) t1 t2 t3 p2 p4 p5 (theta_1..3, phi_2, phi_4, phi_5).
  The flags (FP Tab. 5 "Toffoli", Tab. 11) have no circuit file; FP counts them by formula.

Per circuit:
  1. The Toffoli-level file (x, cx, ccx) is run as bits on every care row of its spec.pla: each output bit that the
     row cares about must match, the input register must come back, every ancilla must return to 0.
  2. Its T count is the number of odd multiples of pi/4 among the rz of the Clifford+T file (FP's ZX-reduced form,
     7-T Toffolis, coherent uncompute), set against the table.
  3. Each ccx is given a role from the bit run: `compute` (target is a clean ancilla or a clean output qubit), `erase` (the gate returns
     its ancilla to 0 on every care row) or `inplace` (any other target). Under the report's rule (4 T per AND,
     arXiv:1709.06648) a compute is an AND at 4 T, an erase a measurement at 0 T, an in-place ccx an AND into an
     idle clean ancilla, a CNOT and a measured erase. `measured_text` writes that form as OpenQASM 3, which is run
     again as bits by verify.check (outputs, ancillas, and the erasure phases on every row) and counted by
     schedule.counts: AND-depth, measurement layers, reaction depth, peak live qubits.
  4. layout "fp" keeps FP's qubit assignment (its n_s ancillas, reused). Layout "fresh" gives each ancilla
     lifetime (clean to clean) its own qubit, which removes the order that reuse imposes. The gate list and the
     counts of ANDs are the same.
"""
from __future__ import annotations

import json
import os
import re
import sys
from dataclasses import dataclass
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import schedule  # noqa: E402
import verify    # noqa: E402

FP_REPO_URL = "https://github.com/luisdh2/discrete_subgroups_with_fermions"
FP_REPO_COMMIT = "b09644e"
FP_REPO_S216_EIG = "07159e2"   # pull request 3: the 340-T Sigma(72x3) eigen-class squish (FP Tab. 10 prints 343)
ENV = "FP_CIRCUITS_DIR"
NAMES = {"Q8": "Q8", "2T": "BT", "2O": "BO", "D27": "D27", "D54": "D54", "S36x3": "S108", "S72x3": "S216",
         "S216x3": "S648"}
# FP Tab. 10 (hop squish T, n_s) and Tab. 5 (color squish T after ->, n_s), keyed by FP file names
FP_TAB10 = {"Q8": (15, 1), "BT": (35, 3), "BO": (66, 5), "D27": (20, 1), "D54": (106, 11), "S108": (214, 23),
            "S216": (340, 39), "S648": (2252, 150)}
FP_TAB5 = {"Q8": (26, 1), "BT": (86, 5), "BO": (281, 11), "D27": (199, 5), "D54": (822, 31), "S108": (3124, 47),
           "S216": (5708, 86), "S648": (18778, 251)}


def root(arg: str | None = None) -> Path | None:
    p = arg or os.environ.get(ENV)
    return Path(p) if p else None


_GATE2 = re.compile(r"^([a-z]+)(?:\(([^)]*)\))?\s+(.*);$")


def read_qasm2(path: Path) -> tuple[int, list[tuple[str, tuple[int, ...], str | None]]]:
    n, ops = None, []
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith(("OPENQASM", "include", "//")):
            continue
        m = re.match(r"^qreg q\[(\d+)\];$", line)
        if m:
            n = int(m.group(1))
            continue
        m = _GATE2.match(line)
        if not m:
            raise ValueError(f"{path.name}: cannot read {line!r}")
        qs = tuple(int(x) for x in re.findall(r"q\[(\d+)\]", m.group(3)))
        ops.append((m.group(1), qs, m.group(2)))
    if n is None:
        raise ValueError(f"{path.name}: no qreg")
    return n, ops


def read_pla(path: Path) -> tuple[int, int, dict[int, tuple[int, int]]]:
    """(n_in, n_out, rows): rows[input] = (value, care mask), input bit i = column i (LSB first), output bit j =
    column n_out - 1 - j (MSB first)."""
    n_in = n_out = None
    rows = {}
    for line in path.read_text().splitlines():
        line = line.strip()
        if line.startswith(".i "):
            n_in = int(line.split()[1])
        elif line.startswith(".o "):
            n_out = int(line.split()[1])
        elif line and line[0] in "01-" and " " in line:
            a, b = line.split()
            if "-" in a:
                raise ValueError("input don't-care cubes are not expected")
            if set(b) == {"-"}:
                continue          # no element of the group
            code = sum(int(ch) << i for i, ch in enumerate(a))
            val = mask = 0
            for j, ch in enumerate(reversed(b)):
                if ch != "-":
                    mask |= 1 << j
                    val |= int(ch) << j
            rows[code] = (val, mask)
    return n_in, n_out, rows


def t_count(ops) -> int:
    t = 0
    for name, _, par in ops:
        if name in ("t", "tdg"):
            t += 1
        elif name == "rz":
            k = float(par.replace("pi", "").replace("*", "") or 1)
            if abs(k * 4 - round(k * 4)) > 1e-9:
                raise ValueError(f"rz({par}) is not a multiple of pi/4")
            t += round(k * 4) % 2
        elif name not in ("x", "z", "h", "s", "sdg", "cx", "cz", "swap"):
            raise ValueError(f"gate {name} in a Clifford+T file")
    return t


def t_depth(n, ops) -> int:
    """T layers on disjoint qubits, ASAP in file order, Clifford gates at zero time (the Clifford+T file)."""
    ready = [0] * n
    for name, qs, par in ops:
        w = 1 if name == "rz" and round(float(par.replace("pi", "").replace("*", "") or 1) * 4) % 2 else 0
        s = max(ready[q] for q in qs) + w
        for q in qs:
            ready[q] = s
    return max(ready)


@dataclass
class Circuit:
    name: str
    n: int
    ops: list
    n_in: int
    n_out: int
    rows: dict
    t_paper: int
    t_depth_paper: int


def _bits_run(c: Circuit, out_msb_low: bool):
    """Run the Toffoli file as bits over all care rows at once. Returns (ok, message, roles of the ccx)."""
    codes = np.array(sorted(c.rows), dtype=np.int64)
    st = np.zeros((c.n, len(codes)), dtype=np.uint8)
    for i in range(c.n_in):
        st[i] = (codes >> i) & 1
    anc = set(range(c.n_in + c.n_out, c.n))
    outs = set(range(c.n_in, c.n_in + c.n_out))
    roles = []
    for name, qs, _ in c.ops:
        if name == "x":
            st[qs[0]] ^= 1
        elif name == "cx":
            st[qs[1]] ^= st[qs[0]]
        elif name == "ccx":
            a, b, t = qs
            before_zero = not st[t].any()
            st[t] ^= st[a] & st[b]
            if (t in anc or t in outs) and before_zero:
                roles.append("compute")
            elif t in anc and not st[t].any():
                roles.append("erase")
            else:
                roles.append("inplace")
        else:
            return False, f"gate {name} in a Toffoli file", roles
    vals = np.array([c.rows[k][0] for k in codes]), np.array([c.rows[k][1] for k in codes])
    got = np.zeros(len(codes), dtype=np.int64)
    for j in range(c.n_out):
        q = c.n_in + (j if out_msb_low else c.n_out - 1 - j)
        got |= st[q].astype(np.int64) << j
    if ((got ^ vals[0]) & vals[1]).any():
        return False, f"{int((((got ^ vals[0]) & vals[1]) != 0).sum())} rows wrong", roles
    for i in range(c.n_in):
        if (st[i] != ((codes >> i) & 1)).any():
            return False, "input register not restored", roles
    if st[c.n_in + c.n_out:].any():
        return False, "ancilla not returned to 0", roles
    return True, "", roles


def load(base: Path, qasm: Path, ct: Path, pla: Path, name: str) -> Circuit:
    n, ops = read_qasm2(qasm)
    n_in, n_out, rows = read_pla(pla)
    cn, cops = read_qasm2(ct)
    return Circuit(name, n, ops, n_in, n_out, rows, t_count(cops), t_depth(cn, cops))


def check_unitary(c: Circuit) -> dict:
    """Bit run of FP's Toffoli file; finds which end of the output register is the MSB of the pla column."""
    for msb_low in (False, True):
        ok, msg, roles = _bits_run(c, msb_low)
        if ok:
            return {"ok": True, "out_msb_low": msb_low, "roles": roles}
    return {"ok": False, "message": msg, "roles": roles}


def measured_text(c: Circuit, roles: list[str], out_msb_low: bool, layout: str = "fp") -> tuple[str, dict]:
    """OpenQASM 3 of the measured form. layout "fp": FP's qubits; "fresh": one qubit per ancilla lifetime.
    Returns (text, info) with info the qubit index lists of the registers."""
    n_io = c.n_in + c.n_out
    codes = np.array(sorted(c.rows), dtype=np.int64)
    st = np.zeros((c.n, len(codes)), dtype=np.uint8)
    for i in range(c.n_in):
        st[i] = (codes >> i) & 1
    # qubit renaming for "fresh": a new physical qubit each time an ancilla leaves |0> on every row
    phys = list(range(c.n))
    n_phys = c.n
    clean = [True] * c.n
    lines, nbits = [], 0
    spare_needed = False
    it = iter(roles)

    def P(q):
        return f"q[{phys[q]}]"

    def erase(a, b, t):
        nonlocal nbits
        k = nbits
        nbits += 1
        return [f"h {t};", f"c[{k}] = measure {t};", f"if (c[{k}]) {{ cz {a}, {b}; }}", f"if (c[{k}]) {{ x {t}; }}"]

    for name, qs, _ in c.ops:
        if name == "x":
            st[qs[0]] ^= 1
            lines.append(f"x {P(qs[0])};")
        elif name == "cx":
            a, t = qs
            if layout == "fresh" and t >= n_io and clean[t] and st[a].any():
                phys[t], n_phys = n_phys, n_phys + 1
            st[t] ^= st[a]
            lines.append(f"cx {P(a)}, {P(t)};")
        else:
            role = next(it)
            a, b, t = qs
            if role == "compute":
                if layout == "fresh" and clean[t] and t >= n_io:
                    phys[t], n_phys = n_phys, n_phys + 1
                st[t] ^= st[a] & st[b]
                lines.append(f"ccx {P(a)}, {P(b)}, {P(t)};")
            elif role == "erase":
                st[t] ^= st[a] & st[b]
                lines += erase(P(a), P(b), P(t))
            else:
                # AND into an idle clean ancilla s, CNOT onto t, measured erase of s
                idle = [q for q in range(n_io, c.n) if not st[q].any() and q not in qs]
                if layout == "fresh":
                    s_name, n_phys = f"q[{n_phys}]", n_phys + 1
                elif not idle:
                    s_name = "w[0]"
                    spare_needed = True
                else:
                    s_name = P(idle[0])
                st[t] ^= st[a] & st[b]
                lines += [f"ccx {P(a)}, {P(b)}, {s_name};", f"cx {s_name}, {P(t)};"] + erase(P(a), P(b), s_name)
        for q in qs:
            clean[q] = not st[q].any()
    head = ["OPENQASM 3.0;", 'include "stdgates.inc";', f"qubit[{n_phys}] q;"]
    if spare_needed:
        head.append("qubit[1] w;")
    head.append(f"bit[{max(nbits, 1)}] c;")
    outs = [c.n_in + (j if out_msb_low else c.n_out - 1 - j) for j in range(c.n_out)]
    return "\n".join(head + lines) + "\n", {"in": list(range(c.n_in)), "out": outs, "n_phys": n_phys,
                                           "spare": spare_needed}


def measure_circuit(c: Circuit) -> dict:
    u = check_unitary(c)
    res = {"name": c.name, "qubits_fp": c.n, "n_in": c.n_in, "n_out": c.n_out, "care_rows": len(c.rows),
           "unitary_ok": u["ok"], "t_clifford_t": c.t_paper, "t_depth_clifford_t": c.t_depth_paper}
    if not u["ok"]:
        res["message"] = u.get("message")
        return res
    roles = u["roles"]
    res.update(ccx=len(roles), compute=roles.count("compute"), erase=roles.count("erase"),
               inplace=roles.count("inplace"))
    res["and"] = res["compute"] + res["inplace"]
    res["t_at_4"] = 4 * res["and"]
    # the unitary Toffoli file, every ccx one layer (FP's coherent form before ZX)
    from qac.logical import Op  # noqa: F401
    n, ops = c.n, c.ops
    ready = [0] * n
    for name, qs, _ in ops:
        s = max(ready[q] for q in qs) + (1 if name == "ccx" else 0)
        for q in qs:
            ready[q] = s
    res["toffoli_depth_unitary"] = max(ready)
    table = {k: v for k, (v, m) in c.rows.items()}
    masks = {k: m for k, (v, m) in c.rows.items()}
    for layout in ("fp", "fresh"):
        text, info = measured_text(c, roles, u["out_msb_low"], layout)
        chk = verify.check(text, table, info["in"], info["out"], masks)
        cnt = schedule.counts(text, held=info["in"] + info["out"])
        res[layout] = {"verified": chk["ok"], "errors": chk["errors"][:3], **cnt}
    return res


def fp_tables(base: Path) -> dict:
    """{FP group: {"eig": (qasm, clifford_t, pla), "colour": {angle: (qasm, clifford_t, pla, scheme)}}}."""
    ss = base / "squish_synthesis"
    bt = json.loads((ss / "truth_tables/final/basis_table.json").read_text())
    out = {}
    for g in FP_TAB10:
        d = ss / "circuits" / f"{g}-eig-full"
        entry = {"eig": (d / "toffoli.qasm", d / "clifford_t.qasm", d / "spec.pla"), "colour": {}}
        for ang, v in bt[g].items():
            if v["scheme"] == "basis":
                s = ss / "truth_tables/final/stage_basis" / v["dir"]
                entry["colour"][ang] = (s / "best.qasm", s / "best.qz.qasm", s / "spec.pla", "basis", v["sq"])
            else:
                s = ss / "circuits" / f"{g}-{ang}-full"
                entry["colour"][ang] = (s / "toffoli.qasm", s / "clifford_t.qasm", s / "spec.pla", "value", v["sq"])
        out[g] = entry
    return out


def run_all(base: Path, groups=None) -> dict:
    res = {}
    for g, e in fp_tables(base).items():
        if groups and g not in groups:
            continue
        r = {"eig": measure_circuit(load(base, *e["eig"], f"{g}-eig-full"))}
        r["colour"] = {}
        for ang, (q, ct, pla, scheme, sq) in e["colour"].items():
            m = measure_circuit(load(base, q, ct, pla, f"{g}-{ang}"))
            m["scheme"], m["t_basis_table"] = scheme, sq
            r["colour"][ang] = m
        res[g] = r
    return res


if __name__ == "__main__":
    base = root(sys.argv[1] if len(sys.argv) > 1 else None)
    if base is None:
        sys.exit(f"set {ENV} or pass the clone root")
    groups = sys.argv[2].split(",") if len(sys.argv) > 2 and sys.argv[2] else None
    out = run_all(base, groups)
    dest = sys.argv[3] if len(sys.argv) > 3 else None
    js = json.dumps(out, indent=1, default=str)
    if dest:
        Path(dest).write_text(js)
    else:
        print(js)
