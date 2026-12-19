#!/usr/bin/env python3
"""Second-pass review of the Ch. 3 circuit (4He dipole Hadamard test). Written by a reviewer who did not
write build.py. It imports nothing from build.py, count.py, test_circuit.py or verify_independent.py. It
reads the exported OpenQASM text, counts.json and the configuration file, and it imports the chapter model
(estimates/ch03_mu2e_0nubb.py, estimates/common.py) for the one-body matrix and the counting rules.

What it does
  --count    recount of the four QASM files with its own parser (qubits, ccx, rz, t/tdg, cx, measurements),
             T totals and T-depth by its own walker, the model's line items from the model's functions, and
             every number quoted in the README against a recomputation.
  --blocks   blocks of the exported files at full instance size:
               each 13-bit addition with its CNOT layers on all 2^27 inputs (target bit, angle, Fourier
               register value), bit-sliced, against integer addition and subtraction,
               PREPARE as a dense 5-qubit unitary,
               SELECT on all 32 address values and both test values by Pauli tracking on the 40 modes,
               the operator the pair encodes, sum_j |PREPARE_j0|^2 U_j, against (O - c_0)/lambda' applied
               to Fock states with fermionic signs.
  --run      each file whole, from the text, as a sparse statevector over all registers. Checkpoints after
             every level of step 1, after steps 2, 5 and 6, before the last Hadamard (the two branches of
             the test as vectors) and at the readout.
  --ci       the configuration file against the study's stored record, and against a fresh run of the
             study script when --regen-ci is given (about 4 minutes, one thread).
  --qiskit   the four files read by qiskit's OpenQASM 3 importer, gate counts against the recount.
  --all      all of the above. --write stores the record in independent_check.json. Without --all, --write
             updates the parts that were run and keeps the rest of an existing record.

Run from the repository root:
    python circuits/ch03_he4_dipole_hadamard/independent_check.py --all --write

The stored record independent_check.json: --count, --blocks and --run on a 32-core workstation with one
thread, --ci (with the study script's output) and --qiskit on the machine that built the directory. Its
section mutation_testing was assembled outside the repository from single-fault copies of build.py and
count.py and attached with --attach-mutations. The D = 600 runs hold up to 9.8e6 basis states, take about
9 minutes with one thread and peak at 1.4 GB. --blocks peaks at 1.3 GB. The --regen-ci option needs
scipy 1.15 or later (the study script uses sph_harm_y).
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

from estimates import common                                   # noqa: E402
from estimates import ch03_mu2e_0nubb as model                 # noqa: E402

FILES = {(100, "measured"): "he4_dipole_D100_measured.qasm", (600, "measured"): "he4_dipole_D600_measured.qasm",
         (100, "toffoli"): "he4_dipole_D100_toffoli.qasm", (600, "toffoli"): "he4_dipole_D600_toffoli.qasm"}
CI_FILE = HERE / "he4_ci_b10_top600.json"
STUDY_RECORD = REPO / "applications" / "ch03_mu2e_0nubb" / "gaps" / "he4D_u1.0_s1.0_b10.0.json"
STUDY_SCRIPT = REPO / "applications" / "ch03_mu2e_0nubb" / "gaps" / "he4D.py"
TOL = 1e-9
PRUNE = 1e-13
U64 = np.uint64
SQ = math.sqrt(0.5)


# --------------------------------------------------------------------------------------------------
# 1. Parser
# --------------------------------------------------------------------------------------------------

GATE_RE = re.compile(r"^([a-z]+)(?:\(([^)]*)\))?\s+(.*)$")
Q_RE = re.compile(r"^([A-Za-z_][A-Za-z_0-9]*)\[(\d+)\]$")


class Program:
    def __init__(self):
        self.regs = {}            # name -> (offset, size), in declaration order
        self.nq = 0
        self.bits = []
        self.stmts = []           # ("g", name, qubits, angle) | ("meas", bit, qubit) | ("if", bit, [gate stmts])
        self.labels = []          # block label of each statement

    def q(self, tok: str) -> int:
        m = Q_RE.match(tok.strip())
        if not m:
            raise ValueError(f"bad qubit {tok!r}")
        off, size = self.regs[m.group(1)]
        k = int(m.group(2))
        if not 0 <= k < size:
            raise ValueError(f"index out of range {tok!r}")
        return off + k

    def reg(self, name: str) -> list:
        off, size = self.regs[name]
        return list(range(off, off + size))

    def name(self, q: int) -> str:
        for n, (off, size) in self.regs.items():
            if off <= q < off + size:
                return f"{n}[{q - off}]"
        raise ValueError(q)


def parse_gate(p: Program, s: str) -> tuple:
    m = GATE_RE.match(s.strip())
    if not m:
        raise ValueError(f"cannot parse {s!r}")
    name, arg, qs = m.group(1), m.group(2), m.group(3)
    qubits = tuple(p.q(t) for t in qs.split(","))
    if len(set(qubits)) != len(qubits):
        raise ValueError(f"repeated qubit in {s!r}")
    return ("g", name, qubits, None if arg is None else float(arg))


def parse(text: str) -> Program:
    p = Program()
    label = None
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith("//"):
            if line.startswith("// block "):
                label = line[len("// block "):].strip()
            continue
        if line.startswith("OPENQASM") or line.startswith("include"):
            continue
        if line.startswith("bit "):
            p.bits.append(line[4:].rstrip(";").strip())
            continue
        m = re.match(r"^qubit\[(\d+)\]\s+(\w+);$", line)
        if m:
            p.regs[m.group(2)] = (p.nq, int(m.group(1)))
            p.nq += int(m.group(1))
            continue
        m = re.match(r"^if\s*\((\w+)\)\s*\{(.*)\}\s*$", line)
        if m:
            body = [parse_gate(p, s) for s in m.group(2).split(";") if s.strip()]
            st = ("if", m.group(1), body)
        else:
            if not line.endswith(";"):
                raise ValueError(f"no terminator: {line!r}")
            line = line[:-1]
            m = re.match(r"^(\w+)\s*=\s*measure\s+(.+)$", line)
            st = ("meas", m.group(1), p.q(m.group(2))) if m else parse_gate(p, line)
        p.stmts.append(st)
        p.labels.append(label)
    return p


def st_qubits(st) -> tuple:
    if st[0] == "g":
        return st[2]
    if st[0] == "meas":
        return (st[2],)
    out = []
    for b in st[2]:
        out.extend(b[2])
    return tuple(dict.fromkeys(out))


def block_ranges(p: Program) -> list:
    """[(label, start, stop)] of the contiguous blocks, in order."""
    out = []
    for i, lab in enumerate(p.labels):
        if not out or out[-1][0] != lab:
            out.append([lab, i, i + 1])
        else:
            out[-1][2] = i + 1
    return [tuple(x) for x in out]


# --------------------------------------------------------------------------------------------------
# 2. Recount, T totals, T-depth
# --------------------------------------------------------------------------------------------------

CLIFFORD = {"x", "z", "s", "sdg", "h", "cx", "cz", "cy"}


def is_and_erasure(p: Program, i: int) -> bool:
    """Statements i-2, i-1, i are  h t; m = measure t; if (m) { cz a, b; x t; }"""
    st = p.stmts[i]
    if st[0] != "if" or i < 2:
        return False
    h, me = p.stmts[i - 2], p.stmts[i - 1]
    body = st[2]
    if len(body) != 2 or body[0][1] != "cz" or body[1][1] != "x":
        return False
    t = body[1][2][0]
    return (h[0] == "g" and h[1] == "h" and h[2] == (t,) and me[0] == "meas" and me[2] == t and me[1] == st[1]
            and t not in body[0][2])


def recount(p: Program) -> dict:
    names = {}
    cond = {}
    n_if = n_meas = n_pattern = 0
    used = set()
    rz_angles = []
    per_block = {}
    for i, st in enumerate(p.stmts):
        used.update(st_qubits(st))
        blk = per_block.setdefault(p.labels[i], dict(ccx=0, rz=0, t=0, cx=0, clifford=0, measure=0, if_=0, stmts=0))
        blk["stmts"] += 1
        if st[0] == "g":
            names[st[1]] = names.get(st[1], 0) + 1
            if st[1] == "rz":
                rz_angles.append(st[3])
                blk["rz"] += 1
            elif st[1] == "ccx":
                blk["ccx"] += 1
            elif st[1] in ("t", "tdg"):
                blk["t"] += 1
            elif st[1] in CLIFFORD:
                blk["clifford"] += 1
                if st[1] == "cx":
                    blk["cx"] += 1
            else:
                raise ValueError(f"gate outside the stated set: {st[1]}")
        elif st[0] == "meas":
            n_meas += 1
            blk["measure"] += 1
        else:
            n_if += 1
            blk["if_"] += 1
            n_pattern += is_and_erasure(p, i)
            for b in st[2]:
                cond[b[1]] = cond.get(b[1], 0) + 1
    quarter = [a for a in rz_angles if abs(a / (math.pi / 4) - round(a / (math.pi / 4))) < 1e-11]
    return dict(qubits_declared=p.nq, qubits_used=len(used), registers={k: v[1] for k, v in p.regs.items()},
                statements=len(p.stmts), gates=names, conditional_gates=cond, ccx=names.get("ccx", 0),
                rz=names.get("rz", 0), t=names.get("t", 0) + names.get("tdg", 0), cx=names.get("cx", 0),
                clifford=sum(v for k, v in names.items() if k in CLIFFORD), measure=n_meas, if_statements=n_if,
                and_erasure_patterns=n_pattern, rz_multiples_of_quarter_pi=len(quarter),
                rz_angles=rz_angles, per_block=per_block)


def t_total(n_rot: int, n_t: int, n_tof: int) -> dict:
    eps = common.eps_rot_for(n_rot, common.EPS_SYN)
    ct = common.t_per_rotation(eps)
    return dict(eps_rot=eps, c_t=ct, t_total=n_rot * ct + n_t + common.toffoli_t(n_tof, "textbook"))


def t_depth(p: Program, c_t: float, w_tof: float = 1.0, w_t: float = 1.0) -> float:
    """Longest path: ccx one layer, t/tdg one layer, rz c_T layers, everything else zero time but ordered."""
    ready = [0.0] * p.nq
    for st in p.stmts:
        qs = st_qubits(st)
        w = 0.0
        if st[0] == "g":
            w = w_tof if st[1] == "ccx" else w_t if st[1] in ("t", "tdg") else c_t if st[1] == "rz" else 0.0
        t = max(ready[q] for q in qs) + w
        for q in qs:
            ready[q] = t
    return max(ready)


GROUPS = {
    "fourier_state": lambda lab: lab == "fourier_state",
    "load_step1_lookups": lambda lab: lab.startswith("load.s1") and lab.endswith("lookup"),
    "load_step1_additions": lambda lab: lab.startswith("load.s1") and lab.endswith("rotate"),
    "load_step2_configuration_lookup": lambda lab: lab == "load.s2.lookup",
    "load_steps3_4_6_identifier": lambda lab: lab in ("load.s34.identifier", "load.s6.unidentifier"),
    "load_step5_index_erasure": lambda lab: lab == "load.s5.erase",
    "insertion_prepare_pair": lambda lab: lab in ("insertion.prepare", "insertion.unprepare"),
    "insertion_select": lambda lab: lab == "insertion.select",
    "hadamard_test_frame": lambda lab: lab.startswith("test."),
}


def check_counts() -> dict:
    stored = json.loads((HERE / "counts.json").read_text())
    out = dict(files={}, mismatches=[])
    for (d, variant), fn in FILES.items():
        p = parse((HERE / fn).read_text())
        rc = recount(p)
        tt = t_total(rc["rz"], rc["t"], rc["ccx"])
        depth = t_depth(p, tt["c_t"])
        groups = {g: dict(ccx=sum(v["ccx"] for k, v in rc["per_block"].items() if pred(k)),
                          rz=sum(v["rz"] for k, v in rc["per_block"].items() if pred(k)),
                          t=sum(v["t"] for k, v in rc["per_block"].items() if pred(k)))
                  for g, pred in GROUPS.items()}
        near = sum(1 for a in rc["rz_angles"]
                   if min(abs(a / (math.pi / 4) - round(a / (math.pi / 4))) * (math.pi / 4), 10) / 2 < tt["eps_rot"])
        key = f"D{d}_{variant}"
        s = stored["circuit"][key]
        cmp = [("logical_qubits", rc["qubits_declared"], s["logical_qubits"]),
               ("qubits_used", rc["qubits_used"], s["logical_qubits"]),
               ("n_toffoli", rc["ccx"], s["n_toffoli"]), ("n_rot", rc["rz"], s["n_rot"]),
               ("n_t_fixed", rc["t"], s["n_t_fixed"]),
               ("n_and_erasures", rc["if_statements"], s["n_and_erasures"]),
               ("and_erasure_patterns", rc["and_erasure_patterns"], s["n_and_erasures"]),
               ("n_measurements", rc["measure"], s["n_measurements"]),
               ("n_clifford", rc["clifford"] - rc["if_statements"], s["n_clifford"]),
               ("registers", rc["registers"], s["registers"]),
               ("t_total", round(tt["t_total"], 6), round(s["t_total"], 6)),
               ("c_t", round(tt["c_t"], 9), round(s["c_t"], 9)),
               ("t_depth", round(depth, 6), round(s["t_depth"], 6)),
               ("qasm_bytes", (HERE / fn).stat().st_size, s["qasm"]["bytes"])]
        for g in GROUPS:
            cmp.append((f"group {g} toffoli", groups[g]["ccx"], s["groups"][g]["toffoli"]))
            cmp.append((f"group {g} rot", groups[g]["rz"], s["groups"][g]["rot"]))
            cmp.append((f"group {g} t", groups[g]["t"], s["groups"][g]["t"]))
        bad = [dict(file=fn, item=n, recount=a, counts_json=b) for n, a, b in cmp if a != b]
        out["mismatches"] += bad
        out["files"][key] = dict(
            file=fn, qubits_declared=rc["qubits_declared"], qubits_used=rc["qubits_used"],
            registers=rc["registers"], ccx=rc["ccx"], rz=rc["rz"], t_tdg=rc["t"], cx=rc["cx"],
            gates=rc["gates"], conditional_gates=rc["conditional_gates"], measurements=rc["measure"],
            if_statements=rc["if_statements"], and_erasure_patterns=rc["and_erasure_patterns"],
            rz_multiples_of_quarter_pi=rc["rz_multiples_of_quarter_pi"],
            rz_within_eps_rot_of_a_quarter_pi_multiple=near, eps_rot=tt["eps_rot"], c_t=tt["c_t"],
            t_total=tt["t_total"], t_depth=depth, groups=groups, items_compared=len(cmp), items_differing=len(bad))
    out["recount_matches"] = not out["mismatches"]
    return out


# --------------------------------------------------------------------------------------------------
# 3. Model side and the README's numbers
# --------------------------------------------------------------------------------------------------

def closed_form_toffoli(d: int, b: int, n_strings: int, mult: int) -> int:
    """Toffoli count of the shot from the construction stated in the README, section 3 (written out here)."""
    L = max(1, math.ceil(math.log2(d)))
    look = sum(2 * max(math.ceil(d / 2 ** (L - l)) - 2, 0) for l in range(L))
    return mult * (look + L * (b - 1) + (d - 2) + (d - 1) * (2 * L - 2) + (n_strings - 1))


def check_model_and_readme(counts: dict) -> dict:
    a = model.Assumptions()
    r = model.model(a, "2028")
    im = r.intermediates
    f = counts["files"]
    rows = []

    def claim(what, quoted, value, tol):
        rows.append(dict(claim=what, readme=quoted, recomputed=value,
                         ok=bool(abs(quoted - value) <= tol)))

    m = {}
    for d in (100, 600):
        L = math.ceil(math.log2(d))
        for tag, gamma in (("g128", a.gamma_trunc.value), ("g24", im["dipole_gamma_lcu"])):
            ins = model.insertion_cost(a, gamma, a.be_queries_2028.value)
            ang = model.load_angle_cost(a, d, ins["n_rot"])
            tof = model.sos_load_toffoli(d)
            dep = model.depth_2028_hadamard(a, gamma, d, True)
            m[(d, tag)] = dict(t=ins["t"] + 7 * tof + ang["t"], tof=tof + ang["toffoli"] + ins["n_toffoli"],
                               rot=ins["n_rot"] + ang["n_rot"], ins_t=ins["t"], ins_rot=ins["n_rot_prepare"],
                               ins_tof=ins["toffoli_select"], c_ins=ins["c_T"], c_load=ang["c_T"], dep=dep,
                               s1=2 ** (L + 1), s2=d, s5=(2 * L - 2) * d, add=ang["toffoli"], b=ang["b"],
                               stage=im["system_qubits"] + max(model.sos_load_ancillae(d),
                                                               L + ang["qubits_step1"]))
    hard = r.hard_ops
    claim("model hard_ops low = functions at D = 100, Gamma = 128", hard[0], m[(100, "g128")]["t"], 1e-6)
    claim("model hard_ops high = functions at D = 600, Gamma = 128", hard[1], m[(600, "g128")]["t"], 1e-6)
    claim("model D range low", 100, float(im["d_range"][0]), 0)
    claim("model D range high", 600, float(im["d_range"][1]), 0)
    claim("model lq low", 120, r.lq[0], 0)
    claim("model lq high", 170, r.lq[1], 0)
    claim("model d_break", 596, im["d_break"], 0)
    C = {k: f[k] for k in f}
    # totals table
    for d, q_t, q_m, q_m24, q_r, q_r24, q_tof, q_mtof, q_mtof24 in (
            (100, 11777, 17020, 12827, 0.692, 0.918, 1571, 1767, 1663),
            (600, 89617, 100516, 96323, 0.892, 0.930, 12691, 13695, 13591)):
        c = C[f"D{d}_measured"]
        claim(f"D={d} measured T total", q_t, c["t_total"], 0.5)
        claim(f"D={d} model T total", q_m, m[(d, "g128")]["t"], 0.5)
        claim(f"D={d} model T at Gamma=24", q_m24, m[(d, "g24")]["t"], 0.5)
        claim(f"D={d} circuit/model", q_r, c["t_total"] / m[(d, "g128")]["t"], 5e-4)
        claim(f"D={d} circuit/model at Gamma=24", q_r24, c["t_total"] / m[(d, "g24")]["t"], 5e-4)
        claim(f"D={d} N_Toffoli circuit", q_tof, c["ccx"], 0)
        claim(f"D={d} N_Toffoli model", q_mtof, m[(d, "g128")]["tof"], 0)
        claim(f"D={d} N_Toffoli model at Gamma=24", q_mtof24, m[(d, "g24")]["tof"], 0)
        claim(f"D={d} N_rot circuit", 48, c["rz"], 0)
        claim(f"D={d} N_rot model", 264, m[(d, "g128")]["rot"], 0)
        claim(f"D={d} N_rot model at Gamma=24", 72, m[(d, "g24")]["rot"], 0)
        claim(f"D={d} c_T circuit", 16.23, c["c_t"], 5e-3)
        claim(f"D={d} c_T model insertion", 17.61, m[(d, "g128")]["c_ins"], 5e-3)
        claim(f"D={d} c_T model load", 17.65, m[(d, "g128")]["c_load"], 5e-3)
        claim(f"D={d} c_T model insertion at Gamma=24", 16.44, m[(d, "g24")]["c_ins"], 5e-3)
        claim(f"D={d} c_T model load at Gamma=24", 16.57, m[(d, "g24")]["c_load"], 5e-3)
        claim(f"D={d} mid-circuit measurements", q_tof, c["measurements"] - 1, 0)
        claim(f"D={d} fixed T", 1, c["t_tdg"], 0)
    for d, q_c, q_comp, q_lad, q_ser in ((100, 1823, 2382, 2912, 6259), (600, 12910, 7040, 14840, 18187)):
        claim(f"D={d} T-depth circuit", q_c, C[f"D{d}_measured"]["t_depth"], 0.5)
        claim(f"D={d} T-depth model compiled", q_comp, m[(d, "g128")]["dep"]["compiled"], 0.5)
        claim(f"D={d} T-depth model ladder", q_lad, m[(d, "g128")]["dep"]["ladder"], 0.5)
        claim(f"D={d} T-depth model serial", q_ser, m[(d, "g128")]["dep"]["serial"], 0.5)
    # line items
    for d, s1, ms1, add, s2, s5, ms5 in ((100, 178, 256, 84, 98, 1188, 1200), (600, 1168, 2048, 120, 598, 10782, 10800)):
        g = C[f"D{d}_measured"]["groups"]
        claim(f"D={d} step 1 lookups circuit", s1, g["load_step1_lookups"]["ccx"], 0)
        claim(f"D={d} step 1 lookups model", ms1, m[(d, "g128")]["s1"], 0)
        claim(f"D={d} step 1 additions circuit", add, g["load_step1_additions"]["ccx"], 0)
        claim(f"D={d} step 1 additions model", add, m[(d, "g128")]["add"], 0)
        claim(f"D={d} step 2 circuit", s2, g["load_step2_configuration_lookup"]["ccx"], 0)
        claim(f"D={d} step 2 model", d, m[(d, "g128")]["s2"], 0)
        claim(f"D={d} step 5 circuit", s5, g["load_step5_index_erasure"]["ccx"], 0)
        claim(f"D={d} step 5 model", ms5, m[(d, "g128")]["s5"], 0)
        claim(f"D={d} identifier Toffolis", 0, g["load_steps3_4_6_identifier"]["ccx"], 0)
        claim(f"D={d} PREPARE pair rz circuit", 38, g["insertion_prepare_pair"]["rz"], 0)
        claim(f"D={d} PREPARE pair rz model", 254, m[(d, "g128")]["ins_rot"], 0)
        claim(f"D={d} PREPARE pair rz model at Gamma=24", 62, m[(d, "g24")]["ins_rot"], 0)
        claim(f"D={d} SELECT circuit", 23, g["insertion_select"]["ccx"], 0)
        claim(f"D={d} SELECT model", 127, m[(d, "g128")]["ins_tof"], 0)
        claim(f"D={d} SELECT model at Gamma=24", 23, m[(d, "g24")]["ins_tof"], 0)
        claim(f"D={d} Fourier state rz", 10, g["fourier_state"]["rz"], 0)
        claim(f"D={d} Fourier state T", 1, g["fourier_state"]["t"], 0)
        claim(f"D={d} model angle bits b", 13, m[(d, "g128")]["b"], 0)
    c6 = C["D600_measured"]
    claim("step 5 at D=600 in T", 75474, 7 * c6["groups"]["load_step5_index_erasure"]["ccx"], 0)
    claim("step 5 share of the D=600 shot", 0.84, 7 * c6["groups"]["load_step5_index_erasure"]["ccx"] / c6["t_total"], 5e-3)
    # variants table
    for d, v, lq, tof, t, ratio, dep in ((100, "measured", 91, 1571, 11777, 0.692, 1823),
                                         (600, "measured", 106, 12691, 89617, 0.892, 12910),
                                         (100, "toffoli", 91, 3142, 22774, 1.338, 3355),
                                         (600, "toffoli", 106, 25382, 178454, 1.775, 25565)):
        c = C[f"D{d}_{v}"]
        claim(f"D={d} {v} logical qubits", lq, c["qubits_declared"], 0)
        claim(f"D={d} {v} Toffoli", tof, c["ccx"], 0)
        claim(f"D={d} {v} T total", t, c["t_total"], 0.5)
        claim(f"D={d} {v} T/model", ratio, c["t_total"] / m[(d, "g128")]["t"], 5e-4)
        claim(f"D={d} {v} T-depth", dep, c["t_depth"], 0.5)
    claim("D=600 toffoli variant over the 1e5 reference count", 1.78, C["D600_toffoli"]["t_total"] / a.rfi_t_2028.value, 5e-3)
    # largest D under the reference count, from the closed form written out above
    cap = a.rfi_t_2028.value
    for d in (100, 600):
        for v, mult in (("measured", 1), ("toffoli", 2)):
            claim(f"closed form equals the recount, D={d} {v}", C[f"D{d}_{v}"]["ccx"],
                  closed_form_toffoli(d, 13, 24, mult), 0)

    def b_of(d):
        return math.ceil(math.log2(2 * math.pi * math.ceil(math.log2(d)) / a.load_angle_error.value))
    for v, mult, quoted in (("measured", 1, 670), ("toffoli", 2, 368)):
        fit = max(d for d in range(2, 3000)
                  if t_total(48, 1, closed_form_toffoli(d, b_of(d), 24, mult))["t_total"] <= cap)
        claim(f"largest D under 1e5 T, {v}", quoted, fit, 0)
    # discrepancy list
    ins128 = model.insertion_cost(a, 128, 1)
    ins24 = model.insertion_cost(a, 24, 1)
    circ_ins = 38 * c6["c_t"] + 7 * 23
    claim("item 1: model insertion T at Gamma=128", 5363, ins128["t"], 0.5)
    claim("item 1: circuit insertion T", 778, circ_ins, 0.5)
    claim("item 1: model insertion T at Gamma=24", 1181, ins24["t"], 0.5)
    claim("item 1: model intermediate dipole_insertion_counts equals insertion_cost(24)", ins24["t"],
          im["dipole_insertion_counts"]["t"] if isinstance(im.get("dipole_insertion_counts"), dict) else float("nan"), 1e-6)
    claim("summary: model insertion / circuit insertion", 6.9, ins128["t"] / circ_ins, 0.05)
    claim("item 3: model step 1 lookups high by, D=100 (percent)", 44, 100 * (256 / 178 - 1), 0.5)
    claim("item 3: model step 1 lookups high by, D=600 (percent)", 75, 100 * (2048 / 1168 - 1), 0.5)
    worst = max(abs(x - y) / y for x, y in ((100, 98), (1200, 1188), (600, 598), (10800, 10782)))
    rows.append(dict(claim="item 4: steps 2 and 5 each differ by less than 2% (largest, as a fraction of the circuit)",
                     readme=0.02, recomputed=worst, ok=bool(worst < 0.02)))
    claim("item 7: toffoli variant over model, D=100", 1.34, C["D100_toffoli"]["t_total"] / hard[0], 5e-3)
    claim("item 7: toffoli variant over model, D=600", 1.78, C["D600_toffoli"]["t_total"] / hard[1], 5e-3)
    claim("item 8: model stage count at D=600", 88, im["peak_lq_load"], 0)
    claim("item 8: model stage formula at D=100", 85, m[(100, "g128")]["stage"], 0)
    claim("item 8: model stage formula at D=600", 88, m[(600, "g128")]["stage"], 0)
    for d, quoted in ((100, 85), (600, 88)):                 # Fourier register reset after step 1, test and address
        L = math.ceil(math.log2(d))                          # on cleared workspace: the larger of the two stages
        claim(f"item 8: tight layout, D={d}", quoted, max(40 + L + (2 * 13 - 1) + 13, 40 + L + (4 * L - 3)), 0)
    claim("item 9: T-depth ratio to compiled, D=600", 1.83, c6["t_depth"] / m[(600, "g128")]["dep"]["compiled"], 5e-3)
    claim("item 9: T-depth ratio to ladder, D=600", 0.87, c6["t_depth"] / m[(600, "g128")]["dep"]["ladder"], 5e-3)
    claim("item 9: N_T/D_T circuit, D=600", 6.9, c6["t_total"] / c6["t_depth"], 0.05)
    claim("item 9: N_T/D_T model, D=600", 14.3, hard[1] / m[(600, "g128")]["dep"]["compiled"], 0.05)
    wall_c = model.wall_one_machine(a, 1, (C["D100_measured"]["t_total"], c6["t_total"]),
                                    (C["D100_measured"]["t_depth"], c6["t_depth"]))
    wall_m = model.wall_one_machine(a, 1, hard, (m[(100, "g128")]["dep"]["compiled"], m[(600, "g128")]["dep"]["compiled"]))
    claim("item 9: shot time with the model's rule, circuit D=600 (s)", 0.129, wall_c[1], 5e-4)
    claim("item 9: shot time, model D=600 (s)", 0.101, wall_m[1], 5e-4)
    claim("item 9: shot time with the model's rule, circuit D=100 (s)", 0.018, wall_c[0], 5e-4)
    claim("item 9: shot time, model D=100 (s)", 0.024, wall_m[0], 5e-4)
    bad = [x for x in rows if not x["ok"]]
    return dict(claims_checked=len(rows), claims_failing=bad, rows=rows,
                model=dict(hard_ops=list(hard), lq=list(r.lq), d_break=im["d_break"],
                           t_at_gamma24=[m[(100, "g24")]["t"], m[(600, "g24")]["t"]]))


# --------------------------------------------------------------------------------------------------
# 4. Physics references, from the definitions
# --------------------------------------------------------------------------------------------------

def radial(n: int, l: int, r: np.ndarray, b: float) -> np.ndarray:
    """Oscillator radial functions written out for n = 0, 1, positive at the origin."""
    x = r / b
    norm = math.sqrt(2 * math.factorial(n) / (b ** 3 * math.gamma(n + l + 1.5)))
    lag = np.ones_like(x) if n == 0 else (l + 1.5 - x * x)
    return norm * x ** l * np.exp(-x * x / 2) * lag


def own_dipole_matrix() -> tuple:
    """40 x 40 matrix of sum_i (1 + tau3_i)/2 j0(q r_i), mode p = 4 orbital + 2 isospin + spin, by Simpson
    quadrature of the radial integrals. Orbitals 0s, 0p(m = -1, 0, 1), 1s, 0d(m = -2..2)."""
    a = model.Assumptions()
    osc = model.he4_oscillator_length(a)
    b, q = osc["b"], osc["q"]
    orbs = [(0, 0, 0)] + [(0, 1, mm) for mm in (-1, 0, 1)] + [(1, 0, 0)] + [(0, 2, mm) for mm in range(-2, 3)]
    n_pts = 40001
    r = np.linspace(0.0, 20.0 * b, n_pts)
    w = np.ones(n_pts)
    w[1:-1:2], w[2:-1:2] = 4, 2
    w *= (r[1] - r[0]) / 3
    j0 = np.sinc(q * r / math.pi)
    o = np.zeros((40, 40))
    for i, (ni, li, mi) in enumerate(orbs):
        for j, (nj, lj, mj) in enumerate(orbs):
            if (li, mi) != (lj, mj):
                continue
            me = float(np.sum(w * radial(ni, li, r, b) * radial(nj, lj, r, b) * j0 * r * r))
            for s in (0, 1):
                o[4 * i + s, 4 * j + s] = me
    return o, orbs


def nonzero_entries(o: np.ndarray) -> list:
    return [(p, q, float(o[p, q])) for p in range(len(o)) for q in range(len(o)) if abs(o[p, q]) > 1e-12]


def apply_one_body(entries: list, mask: int) -> dict:
    """sum_pq o_pq a+_p a_q |mask>, |mask> = a+_p1 a+_p2 ... |0> with p1 < p2 < ..."""
    out = {}
    for p, q, val in entries:
        if not (mask >> q) & 1:
            continue
        m1 = mask ^ (1 << q)
        if (m1 >> p) & 1:
            continue
        sign = (-1) ** (bin(mask & ((1 << q) - 1)).count("1") + bin(m1 & ((1 << p) - 1)).count("1"))
        k = m1 | (1 << p)
        out[k] = out.get(k, 0.0) + sign * val
    return out


def expectation(entries: list, state: dict) -> float:
    tot = 0.0
    for mask, amp in state.items():
        for k, v in apply_one_body(entries, mask).items():
            tot += (np.conj(state.get(k, 0.0)) * v * amp).real
    return float(tot)


def mask_of(cfg) -> int:
    return sum(1 << int(p) for p in cfg)


def tree(abs_amps: np.ndarray, L: int, b: int | None) -> list:
    """levels[l][p]: amplitude of the l-bit prefix p of the rotation tree. b = None is the exact tree."""
    w = np.zeros(2 ** L)
    w[:len(abs_amps)] = np.asarray(abs_amps, dtype=float) ** 2
    levels = [np.ones(1)]
    for l in range(L):
        span = 2 ** (L - l)
        nxt = np.zeros(2 ** (l + 1))
        for p in range(2 ** l):
            left = w[p * span: p * span + span // 2].sum()
            right = w[p * span + span // 2: (p + 1) * span].sum()
            ang = math.atan2(math.sqrt(right), math.sqrt(left)) if left + right > 0 else 0.0
            if b is not None:
                ang = 2 * math.pi * round(ang * 2 ** b / (2 * math.pi)) / 2 ** b
            nxt[2 * p], nxt[2 * p + 1] = levels[-1][p] * math.cos(ang), levels[-1][p] * math.sin(ang)
        levels.append(nxt)
    return levels


def instance(d: int) -> dict:
    data = json.loads(CI_FILE.read_text())
    rows = data["configurations"][:d]
    cfgs = [tuple(r[0]) for r in rows]
    amps = np.array([r[1] for r in rows], dtype=float)
    kept = float(np.sum(amps ** 2))
    return dict(configs=cfgs, amps=amps / math.sqrt(kept), weight=kept, data=data)


# --------------------------------------------------------------------------------------------------
# 5. Sparse statevector over all registers (keys in two 64-bit words)
# --------------------------------------------------------------------------------------------------

class Sparse:
    def __init__(self):
        self.lo = np.zeros(1, U64)
        self.hi = np.zeros(1, U64)
        self.amp = np.ones(1, complex)
        self.pruned = 0.0
        self.peak = 1

    def _w(self, q):
        return (self.lo, U64(q)) if q < 64 else (self.hi, U64(q - 64))

    def bit(self, q) -> np.ndarray:
        w, s = self._w(q)
        return (w >> s) & U64(1)

    def flip(self, q, cond=None):
        w, s = self._w(q)
        if cond is None:
            w ^= U64(1) << s
        else:
            w ^= cond << s

    def phase(self, sel, ph):
        self.amp[sel.astype(bool)] *= ph

    def gate(self, name, qs, angle=None):
        if name == "x":
            self.flip(qs[0])
        elif name == "cx":
            self.flip(qs[1], self.bit(qs[0]))
        elif name == "ccx":
            self.flip(qs[2], self.bit(qs[0]) & self.bit(qs[1]))
        elif name == "z":
            self.phase(self.bit(qs[0]), -1)
        elif name == "cz":
            self.phase(self.bit(qs[0]) & self.bit(qs[1]), -1)
        elif name == "cy":                                   # Y|0> = i|1>, Y|1> = -i|0>
            c, t = self.bit(qs[0]), self.bit(qs[1])
            self.phase(c & (t ^ U64(1)), 1j)
            self.phase(c & t, -1j)
            self.flip(qs[1], c)
        elif name == "s":
            self.phase(self.bit(qs[0]), 1j)
        elif name == "sdg":
            self.phase(self.bit(qs[0]), -1j)
        elif name == "t":
            self.phase(self.bit(qs[0]), np.exp(0.25j * math.pi))
        elif name == "tdg":
            self.phase(self.bit(qs[0]), np.exp(-0.25j * math.pi))
        elif name == "rz":                                   # exp(-i angle Z / 2)
            b = self.bit(qs[0]).astype(bool)
            self.amp[b] *= np.exp(0.5j * angle)
            self.amp[~b] *= np.exp(-0.5j * angle)
        elif name == "h":
            self.h(qs[0])
        else:
            raise ValueError(name)

    def _order(self, lo, hi):
        n = len(lo)
        if n < 100000:
            return np.lexsort((lo, hi))
        hsh = lo * U64(0x9E3779B97F4A7C15) + hi * U64(0xC2B2AE3D27D4EB4F)
        hsh ^= hsh >> U64(29)
        order = np.argsort(hsh, kind="stable")
        hs, ls, his = hsh[order], lo[order], hi[order]
        clash = (hs[1:] == hs[:-1]) & ((ls[1:] != ls[:-1]) | (his[1:] != his[:-1]))
        if clash.any():
            return np.lexsort((lo, hi))
        return order

    def h(self, q):
        w, s = self._w(q)
        m = U64(1) << s
        b = ((w >> s) & U64(1)).astype(float)
        w0 = w & ~m
        lo0, hi0 = (w0, self.hi) if q < 64 else (self.lo, w0)
        order = self._order(lo0, hi0)
        lo0, hi0, b, a = lo0[order], hi0[order], b[order], self.amp[order]
        new = np.ones(len(a), bool)
        new[1:] = (lo0[1:] != lo0[:-1]) | (hi0[1:] != hi0[:-1])
        starts = np.flatnonzero(new)
        assert len(a) - starts[-1] <= 2 and (np.diff(starts) <= 2).all(), "keys are not unique"
        a1 = np.add.reduceat(a * b, starts)
        a0 = np.add.reduceat(a * (1.0 - b), starts)
        glo, ghi = lo0[starts], hi0[starts]
        amp = np.concatenate([(a0 + a1) * SQ, (a0 - a1) * SQ])
        if q < 64:
            lo, hi = np.concatenate([glo, glo | m]), np.concatenate([ghi, ghi])
        else:
            lo, hi = np.concatenate([glo, glo]), np.concatenate([ghi, ghi | m])
        keep = np.abs(amp) > PRUNE
        self.pruned += float(np.sum(np.abs(amp[~keep]) ** 2))
        self.lo, self.hi, self.amp = lo[keep], hi[keep], amp[keep]
        self.peak = max(self.peak, len(self.amp))

    def p_one(self, q) -> float:
        """Probability of 1, as a fraction of the current norm."""
        w = np.abs(self.amp) ** 2
        return float(np.sum(w[self.bit(q).astype(bool)]) / np.sum(w))

    def project(self, q, outcome: int):
        """Keep one outcome and restore the norm the state had before (the kept part is weighed directly,
        so a rounding error in the norm is carried along and not amplified)."""
        total = float(np.sum(np.abs(self.amp) ** 2))
        keep = self.bit(q) == U64(outcome)
        amp = self.amp[keep]
        kept = float(np.sum(np.abs(amp) ** 2))
        self.lo, self.hi, self.amp = self.lo[keep], self.hi[keep], amp * math.sqrt(total / kept)

    def value(self, qubits) -> np.ndarray:
        v = np.zeros(len(self.amp), U64)
        for j, q in enumerate(qubits):
            v |= self.bit(q) << U64(j)
        return v

    def detach(self, qubits):
        """If the state is a product of a state on `qubits` with the rest, remove that factor and return
        (vector on 2^k values, largest residual). Otherwise return None and leave the state alone."""
        k = len(qubits)
        n = 1 << k
        N = len(self.amp)
        if N % n:
            return None
        v = self.value(qubits)
        mlo = sum(1 << q for q in qubits if q < 64)
        mhi = sum(1 << (q - 64) for q in qubits if q >= 64)
        lo_r, hi_r = self.lo & ~U64(mlo), self.hi & ~U64(mhi)
        order = np.lexsort((v, lo_r, hi_r))
        rows = N // n
        if not (v[order].reshape(rows, n) == np.arange(n, dtype=U64)).all():
            return None
        lo2, hi2 = lo_r[order].reshape(rows, n), hi_r[order].reshape(rows, n)
        if not ((lo2 == lo2[:, :1]).all() and (hi2 == hi2[:, :1]).all()):
            return None
        M = self.amp[order].reshape(rows, n)
        i0 = int(np.argmax(np.sum(np.abs(M) ** 2, axis=1)))
        f = M[i0] / np.linalg.norm(M[i0])
        f = f / (f[0] / abs(f[0]))
        u = M @ f.conj()
        resid = float(np.abs(M - np.outer(u, f)).max())
        if resid > TOL:
            return None
        self.lo, self.hi, self.amp = lo2[:, 0].copy(), hi2[:, 0].copy(), u
        return f, resid

    def attach(self, qubits, f: np.ndarray):
        n = len(f)
        N = len(self.amp)
        vlo = np.zeros(n, U64)
        vhi = np.zeros(n, U64)
        idx = np.arange(n, dtype=U64)
        for j, q in enumerate(qubits):
            bitj = (idx >> U64(j)) & U64(1)
            if q < 64:
                vlo |= bitj << U64(q)
            else:
                vhi |= bitj << U64(q - 64)
        self.lo = (np.repeat(self.lo, n) | np.tile(vlo, N))
        self.hi = (np.repeat(self.hi, n) | np.tile(vhi, N))
        self.amp = np.outer(self.amp, f).ravel()
        self.peak = max(self.peak, len(self.amp))

    def as_dict(self) -> dict:
        return {int(l) | (int(h) << 64): complex(a) for l, h, a in zip(self.lo, self.hi, self.amp)}


class StopRun(Exception):
    pass


def compare(got: dict, ref: dict) -> dict:
    k0 = max(ref, key=lambda k: abs(ref[k]))
    g0 = got.get(k0, 0.0)
    ph = g0 / ref[k0] if abs(g0) > 0 else 1.0
    ph = ph / abs(ph)
    dev = max(abs(got.get(k, 0.0) / ph - ref.get(k, 0.0)) for k in set(got) | set(ref))
    outside = sum(abs(v) ** 2 for k, v in got.items() if k not in ref)
    return dict(max_dev=float(dev), norm_outside=float(outside), n_got=len(got), n_ref=len(ref))


def run_file(d: int, variant: str, policy: str = "random", seed: int = 0, entries=None, c0=None, lam=None,
             verbose: bool = False, text: str | None = None) -> dict:
    """Run one exported file whole. policy: 'random', 'zeros' or 'ones' for the mid-circuit outcomes.
    `text` replaces the file's text (used for the run without the PREPARE-dagger block)."""
    t_start = time.time()
    p = parse((HERE / FILES[(d, variant)]).read_text() if text is None else text)
    inst = instance(d)
    cfgs, amps = inst["configs"], inst["amps"]
    L = p.regs["enum"][1]
    bw = p.regs["fou"][1]
    sysq, enum, pool, fou = p.reg("sys"), p.reg("enum"), p.reg("pool"), p.reg("fou")
    test, addr = p.reg("test")[0], p.reg("addr")
    assert len(cfgs) == d and 2 ** (L - 1) < d <= 2 ** L
    lev = tree(np.abs(amps), L, bw)
    lev_exact = tree(np.abs(amps), L, None)
    signs = np.sign(amps)
    rounded = {mask_of(c): float(signs[i] * lev[L][i]) for i, c in enumerate(cfgs)}
    grad = np.exp(-2j * math.pi * np.arange(2 ** bw) / 2 ** bw) / math.sqrt(2 ** bw)

    def enum_key(val, nbits):
        return sum(1 << enum[t] for t in range(nbits) if (val >> (nbits - 1 - t)) & 1)

    def sys_key(mask):
        return sum(1 << sysq[q] for q in range(len(sysq)) if (mask >> q) & 1)

    def sys_mask_of_key(key):
        return sum(1 << q for q in range(len(sysq)) if (key >> sysq[q]) & 1)

    fou_set = set(fou)
    touches = [bool(fou_set.intersection(st_qubits(st))) for st in p.stmts]
    nxt_touch = [None] * len(p.stmts)
    last = None
    for i in range(len(p.stmts) - 1, -1, -1):
        nxt_touch[i] = last
        if touches[i]:
            last = i
    rng = np.random.default_rng(seed)
    st = Sparse()
    cbits = {b: 0 for b in p.bits}
    attached = True
    fvec = None
    res = dict(file=FILES[(d, variant)], policy=policy, seed=seed, qubits=p.nq, checks={}, mid_measurements=0,
               max_dev_p_half=0.0, detach_residual=0.0, fourier_dev=0.0, fourier_detachments=0)
    worst = 0.0
    fails = []

    def check(name, cmp_or_dev):
        nonlocal worst
        dev = cmp_or_dev["max_dev"] if isinstance(cmp_or_dev, dict) else float(cmp_or_dev)
        outside = cmp_or_dev.get("norm_outside", 0.0) if isinstance(cmp_or_dev, dict) else 0.0
        res["checks"][name] = cmp_or_dev if not isinstance(cmp_or_dev, dict) else \
            dict(max_dev=dev, norm_outside=outside)
        worst = max(worst, dev)
        if not (dev < TOL and outside < TOL):
            fails.append(name)

    def try_detach():
        nonlocal attached, fvec
        out = st.detach(fou)
        if out is None:
            return False
        fvec, resid = out
        attached = False
        res["detach_residual"] = max(res["detach_residual"], resid)
        fdev = float(np.abs(fvec / (fvec[0] / abs(fvec[0])) - grad / (grad[0] / abs(grad[0]))).max())
        res["fourier_dev"] = max(res["fourier_dev"], fdev)
        res["fourier_detachments"] += 1
        return True

    def boundary(prev, nxt):
        """Called between blocks, `prev` just ended."""
        if attached:
            try_detach()
        if prev is None:
            return
        m = re.match(r"load\.s1\.level(\d+)\.unlookup$", prev)
        if m:
            l = int(m.group(1))
            if attached:
                fails.append(f"fourier register not a factor after level {l}")
                raise StopRun
            ref = {enum_key(pp, l + 1): complex(lev[l + 1][pp]) for pp in range(2 ** (l + 1)) if lev[l + 1][pp] != 0}
            check(f"step1.level{l}", compare(st.as_dict(), ref))
            if l == L - 1:
                got = st.as_dict()
                ov = sum(abs(got.get(enum_key(i, L), 0.0)) * lev_exact[L][i] for i in range(d))
                res["load_infidelity_vs_exact_amplitudes"] = float(1 - ov ** 2)
        elif prev == "fourier_state":
            if attached:
                fails.append("fourier state is not a product state after its block")
                raise StopRun
            else:
                check("fourier_state_definition", res["fourier_dev"])
        elif prev == "load.s2.lookup":
            ref = {sys_key(mask_of(c)) | enum_key(i, L): complex(signs[i] * lev[L][i]) for i, c in enumerate(cfgs)}
            check("step2", compare(st.as_dict(), ref))
        elif prev == "load.s5.erase":
            got = st.as_dict()
            emask = sum(1 << q for q in enum)
            bad_enum = sum(abs(v) ** 2 for k, v in got.items() if k & emask)
            proj = {}
            for k, v in got.items():
                kk = sys_mask_of_key(k)
                proj[kk] = proj.get(kk, 0.0) + v
            cm = compare(proj, {k: complex(v) for k, v in rounded.items()})
            cm["norm_outside"] += float(bad_enum)
            cm["max_dev"] = max(cm["max_dev"], float(len(got) != d))
            check("step5_index_erased", cm)
        elif prev == "load.s6.unidentifier":
            ref = {sys_key(k): complex(v) for k, v in rounded.items()}
            check("loaded_state_all_workspace_zero", compare(st.as_dict(), ref))
        elif prev == "insertion.unprepare" and entries is not None:
            got = st.as_dict()
            tbit = 1 << test
            amask = sum(1 << q for q in addr)
            wmask = sum(1 << q for q in enum + pool)
            leak = sum(abs(v) ** 2 for k, v in got.items() if k & wmask)
            br0 = {sys_mask_of_key(k): v * math.sqrt(2) for k, v in got.items() if not k & tbit and not k & amask}
            br0_other = sum(abs(v) ** 2 for k, v in got.items() if not k & tbit and k & amask)
            br1 = {sys_mask_of_key(k): v * math.sqrt(2) for k, v in got.items() if k & tbit and not k & amask}
            ref1 = {}
            for mask, a_ in rounded.items():
                for k, v in apply_one_body(entries, mask).items():
                    ref1[k] = ref1.get(k, 0.0) + v * a_ / lam
                ref1[mask] = ref1.get(mask, 0.0) - c0 * a_ / lam
            ref1 = {k: complex(v) for k, v in ref1.items() if abs(v) > 1e-15}
            c_0 = compare(br0, {k: complex(v) for k, v in rounded.items()})
            c_0["norm_outside"] += float(br0_other + leak)
            check("test0_branch_is_the_loaded_state", c_0)
            k0 = max(rounded, key=lambda k: abs(rounded[k]))            # one global phase for both branches
            g0 = br0.get(k0, 0.0)
            ph = g0 / rounded[k0] if abs(g0) > 0 else 1.0
            ph /= abs(ph)
            dev1 = max(abs(br1.get(k, 0.0) / ph - ref1.get(k, 0.0)) for k in set(br1) | set(ref1))
            check("test1_address0_branch_is_(O-c0)/lambda_on_the_loaded_state", float(dev1))

    prev_label = None
    for i, s in enumerate(p.stmts):
        lab = p.labels[i]
        if lab != prev_label:
            try:
                boundary(prev_label, lab)
            except StopRun:                    # the run cannot continue at this size, it is already a failure
                res.update(worst_deviation=worst, failed=fails, passed=False, peak_basis_states=st.peak,
                           z_test=float("nan"), stopped_before=lab, seconds=round(time.time() - t_start, 1))
                return res
            prev_label = lab
        if touches[i] and not attached:
            st.attach(fou, fvec)
            attached = True
        if s[0] == "g":
            st.gate(s[1], s[2], s[3])
        elif s[0] == "meas":
            q = s[2]
            p1 = st.p_one(q)
            if i == len(p.stmts) - 1:
                res["p_one_readout"] = p1
                res["z_test"] = 1 - 2 * p1
                break
            res["mid_measurements"] += 1
            res["max_dev_p_half"] = max(res["max_dev_p_half"], abs(p1 - 0.5))
            if policy == "random":
                out = int(rng.random() < p1)
            else:
                out = 0 if policy == "zeros" else 1
                if (p1 if out else 1 - p1) < 1e-12:
                    out = 1 - out
            st.project(q, out)
            cbits[s[1]] = out
        else:
            if cbits[s[1]]:
                for g in s[2]:
                    st.gate(g[1], g[2], g[3])
        if attached and touches[i] and (nxt_touch[i] is None or nxt_touch[i] - i >= 5):
            try_detach()
    if attached:
        fails.append("fourier register not a factor at the end")
    # end of circuit: workspace, norm, expectation
    got = st.as_dict()
    wmask = sum(1 << q for q in enum + pool)
    res["workspace_norm_at_end"] = float(sum(abs(v) ** 2 for k, v in got.items() if k & wmask))
    res["norm_at_end"] = float(sum(abs(v) ** 2 for v in got.values()))
    if res["workspace_norm_at_end"] > TOL:
        fails.append("workspace not restored")
    if entries is not None:
        exp_o = expectation(entries, rounded)
        z_ref = (exp_o - c0) / lam
        res["z_reference"] = z_ref
        res["exp_o_from_circuit"] = c0 + lam * res["z_test"]
        res["exp_o_reference_rounded_state"] = exp_o
        check("z_test", abs(res["z_test"] - z_ref))
    check("fourier_register_restored", res["fourier_dev"])
    check("detach_residual", res["detach_residual"])
    if variant == "measured":
        check("mid_measurement_probability_one_half", res["max_dev_p_half"])
    res.update(worst_deviation=worst, failed=fails, passed=not fails, peak_basis_states=st.peak,
               pruned_norm=st.pruned, seconds=round(time.time() - t_start, 1))
    if verbose:
        print(f"  {res['file']} {policy}: passed {res['passed']}, worst {worst:.2e}, z {res.get('z_test')}, "
              f"mid {res['mid_measurements']}, peak {st.peak}, {res['seconds']} s", flush=True)
    return res


# --------------------------------------------------------------------------------------------------
# 6. Blocks at full instance size
# --------------------------------------------------------------------------------------------------

def block_stmts(p: Program, label: str) -> list:
    return [(i, s) for i, s in enumerate(p.stmts) if p.labels[i] == label]


def adder_exhaustive(p: Program, label: str) -> dict:
    """One rotation block without its Hadamards and phase, on every input: target bit, angle value x and
    Fourier-register value y (2^(2b+1) inputs), carries zero. Bit-sliced, one packed bit array per qubit.
    Reference: y + x for target 0, y - x for target 1 (mod 2^b), everything else unchanged. Each measured AND
    erasure is replaced by the check that its target holds the AND of its two controls on every input, which
    is the condition for the erasure to be exact for both outcomes."""
    sts = block_stmts(p, label)
    fou = p.reg("fou")
    b = len(fou)
    first = sts[0][1]
    assert first[0] == "g" and first[1] == "h"
    target = first[2][0]
    assert sts[-1][1][1] == "sdg" and sts[-2][1][1] == "h" and sts[-1][1][2] == (target,) == sts[-2][1][2]
    body = sts[1:-2]
    carries, ang = [], {}
    for _, s in body:
        if s[0] == "g" and s[1] == "ccx" and s[2][2] not in carries:
            carries.append(s[2][2])
    for _, s in body:
        if s[0] == "g" and s[1] == "cx" and s[2][1] in fou and s[2][0] != target and s[2][0] not in carries:
            ang[fou.index(s[2][1])] = s[2][0]
    assert sorted(ang) == list(range(b)), "could not identify the angle register"
    angq = [ang[k] for k in range(b)]
    nbits = 2 * b + 1                                   # index = x | y << b | t << 2b
    nwords = 1 << (nbits - 6)
    widx = np.arange(nwords, dtype=U64)
    patt = [0xAAAAAAAAAAAAAAAA, 0xCCCCCCCCCCCCCCCC, 0xF0F0F0F0F0F0F0F0, 0xFF00FF00FF00FF00, 0xFFFF0000FFFF0000,
            0xFFFFFFFF00000000]

    def index_bit(j):
        if j < 6:
            return np.full(nwords, patt[j], dtype=U64)
        return np.where((widx >> U64(j - 6)) & U64(1) == 1, U64(0xFFFFFFFFFFFFFFFF), U64(0))
    val = {}
    for k in range(b):
        val[angq[k]] = index_bit(k)
        val[fou[k]] = index_bit(b + k)
    val[target] = index_bit(2 * b)
    for c in carries:
        val[c] = np.zeros(nwords, U64)
    x_in = [val[q].copy() for q in angq]
    y_in = [val[q].copy() for q in fou]
    t_in = val[target].copy()
    n_and = n_erase = 0
    i = 0
    while i < len(body):
        s = body[i][1]
        if s[0] == "g" and s[1] == "x":
            val[s[2][0]] = ~val[s[2][0]]
        elif s[0] == "g" and s[1] == "cx":
            val[s[2][1]] ^= val[s[2][0]]
        elif s[0] == "g" and s[1] == "ccx":
            val[s[2][2]] ^= val[s[2][0]] & val[s[2][1]]
            n_and += 1
        elif s[0] == "g" and s[1] == "h" and is_and_erasure(p, body[i][0] + 2):
            cz, xg = body[i + 2][1][2]
            tq = xg[2][0]
            if not np.array_equal(val[tq], val[cz[2][0]] & val[cz[2][1]]):
                return dict(label=label, passed=False, reason="AND erasure on a qubit that does not hold the AND")
            val[tq] = np.zeros(nwords, U64)
            n_erase += 1
            i += 2
        else:
            raise ValueError(f"unexpected statement in the adder: {s}")
        i += 1
    # reference from the definition of addition, bit by bit: y + x and y + ~x + 1
    ok = True
    for sub, sel in ((False, ~t_in), (True, t_in)):
        carry = np.full(nwords, 0xFFFFFFFFFFFFFFFF, U64) if sub else np.zeros(nwords, U64)
        for k in range(b):
            xk = ~x_in[k] if sub else x_in[k]
            sk = y_in[k] ^ xk ^ carry
            carry = (y_in[k] & xk) | (carry & (y_in[k] ^ xk))
            ok &= not ((val[fou[k]] ^ sk) & sel).any()
    for k in range(b):
        ok &= np.array_equal(val[angq[k]], x_in[k])
    ok &= np.array_equal(val[target], t_in)
    ok &= all(not val[c].any() for c in carries)
    # spot check of the bit-sliced reference against Python integers
    rng = np.random.default_rng(1)
    spot = True
    for idx in rng.integers(0, 1 << nbits, size=2000):
        idx = int(idx)
        x, y, t = idx & ((1 << b) - 1), (idx >> b) & ((1 << b) - 1), idx >> (2 * b)
        got = sum(((int(val[fou[k]][idx >> 6]) >> (idx & 63)) & 1) << k for k in range(b))
        spot &= got == ((y - x) if t else (y + x)) % (1 << b)
    return dict(label=label, passed=bool(ok and spot), inputs=1 << nbits, toffoli_computes=n_and,
                and_erasures_checked=n_erase, target=p.name(target))


def dense_unitary(p: Program, sts: list, qubits: list) -> np.ndarray:
    k = len(qubits)
    pos = {q: j for j, q in enumerate(qubits)}
    U = np.eye(2 ** k, dtype=complex)
    idx = np.arange(2 ** k)
    one = {"x": np.array([[0, 1], [1, 0]]), "z": np.diag([1, -1]), "h": np.array([[1, 1], [1, -1]]) * SQ,
           "s": np.diag([1, 1j]), "sdg": np.diag([1, -1j]), "t": np.diag([1, np.exp(0.25j * math.pi)]),
           "tdg": np.diag([1, np.exp(-0.25j * math.pi)])}
    for _, s in sts:
        assert s[0] == "g", "measurement inside a block taken as a unitary"
        name, qs = s[1], [pos[q] for q in s[2]]
        if name in one or name == "rz":
            g = one[name] if name != "rz" else np.diag([np.exp(-0.5j * s[3]), np.exp(0.5j * s[3])])
            bit = (idx >> qs[0]) & 1
            partner = idx ^ (1 << qs[0])
            U = g[bit, bit][:, None] * U + g[bit, 1 - bit][:, None] * U[partner]
        elif name == "cx":
            perm = np.where((idx >> qs[0]) & 1, idx ^ (1 << qs[1]), idx)
            U = U[perm]
        else:
            raise ValueError(name)
    return U


def check_insertion(p: Program, o: np.ndarray, cfg_masks: list) -> dict:
    """PREPARE, PREPARE-dagger and SELECT of one file, and the operator they encode."""
    addr, sysq, test = p.reg("addr"), p.reg("sys"), p.reg("test")[0]
    k = len(addr)
    out = {}
    prep, unprep = block_stmts(p, "insertion.prepare"), block_stmts(p, "insertion.unprepare")
    for sts in (prep, unprep):
        assert all(set(st_qubits(s)) <= set(addr) for _, s in sts), "PREPARE acts outside the address register"
    order = list(reversed(addr))                       # addr[0] is the most significant address bit
    P, Pd = dense_unitary(p, prep, order), dense_unitary(p, unprep, order)
    col = P[:, 0]
    out["prepare_inverse_dev"] = float(np.abs(Pd @ P - np.eye(2 ** k)).max())
    out["prepare_first_column_imag"] = float(np.abs((col / (col[0] / abs(col[0]))).imag).max())
    probs = np.abs(col) ** 2
    # SELECT by Pauli tracking: every control is a classical bit for a fixed test and address value
    sel = block_stmts(p, "insertion.select")
    sys_pos = {q: j for j, q in enumerate(sysq)}
    paulis = {}
    restored = True
    n_and_checks = 0
    for tv in (0, 1):
        for j in range(2 ** k):
            bits = {}
            for t_ in range(k):
                bits[addr[t_]] = (j >> (k - 1 - t_)) & 1
            bits[test] = tv
            start = dict(bits)
            ph, xm, zm = 1 + 0j, 0, 0                 # operator = ph * X^xm * Z^zm
            i = 0
            while i < len(sel):
                s = sel[i][1]
                if s[0] == "g" and s[1] == "h" and is_and_erasure(p, sel[i][0] + 2):
                    cz, xg = sel[i + 2][1][2]
                    tq = xg[2][0]
                    assert bits.get(tq, 0) == (bits.get(cz[2][0], 0) & bits.get(cz[2][1], 0)), "AND erasure on a wrong value"
                    bits[tq] = 0
                    n_and_checks += 1
                    i += 3
                    continue
                assert s[0] == "g", s
                name, qs = s[1], s[2]
                if name in ("cx", "cy", "cz") and qs[1] in sys_pos:
                    assert qs[0] not in sys_pos
                    if bits.get(qs[0], 0):
                        qb = 1 << sys_pos[qs[1]]
                        hit = -1 if xm & qb else 1
                        if name == "cx":
                            xm ^= qb
                        elif name == "cz":
                            ph *= hit
                            zm ^= qb
                        else:
                            ph *= 1j * hit
                            xm ^= qb
                            zm ^= qb
                else:
                    assert not set(qs) & set(sys_pos), f"mode qubit used as a control or outside a Pauli: {s}"
                    if name == "x":
                        bits[qs[0]] = bits.get(qs[0], 0) ^ 1
                    elif name == "cx":
                        bits[qs[1]] = bits.get(qs[1], 0) ^ bits.get(qs[0], 0)
                    elif name == "ccx":
                        bits[qs[2]] = bits.get(qs[2], 0) ^ (bits.get(qs[0], 0) & bits.get(qs[1], 0))
                    elif name == "z":
                        ph *= -1 if bits.get(qs[0], 0) else 1
                    elif name == "cz":
                        ph *= -1 if bits.get(qs[0], 0) & bits.get(qs[1], 0) else 1
                    else:
                        raise ValueError(f"unexpected gate in SELECT: {s}")
                i += 1
            restored &= all(bits.get(q, 0) == start.get(q, 0) for q in bits)
            paulis[(tv, j)] = (ph, xm, zm)
    out["select_cases"] = len(paulis)
    out["select_controls_and_workspace_restored"] = bool(restored)
    out["select_and_erasures_checked"] = n_and_checks
    out["select_identity_when_test_is_0"] = all(paulis[(0, j)] == (1 + 0j, 0, 0) for j in range(2 ** k))
    used = [j for j in range(2 ** k) if probs[j] > 1e-20]
    out["addresses_with_weight"] = len(used)
    out["prepare_weight_on_unused_addresses"] = float(sum(probs[j] for j in range(2 ** k) if j >= len(used)))
    out["distinct_strings"] = len({paulis[(1, j)][1:] for j in used})
    # the encoded operator W = sum_j |P_j0|^2 U_j against (O - c_0)/lambda' in the Pauli basis
    entries = nonzero_entries(o)
    c0 = float(np.trace(o)) / 2
    lam = float(np.abs(np.diag(o)).sum() / 2 + np.abs(np.triu(o, 1)).sum())
    ref = {}
    for q_ in range(len(o)):
        if abs(o[q_, q_]) > 1e-12:
            ref[(0, 1 << q_)] = ref.get((0, 1 << q_), 0) - o[q_, q_] / 2 / lam
    for a_ in range(len(o)):
        for b_ in range(a_ + 1, len(o)):
            if abs(o[a_, b_]) > 1e-12:
                zs = sum(1 << q_ for q_ in range(a_ + 1, b_))
                xm = (1 << a_) | (1 << b_)
                ref[(xm, zs)] = ref.get((xm, zs), 0) + o[a_, b_] / 2 / lam            # X Z..Z X
                # Y_a Z..Z Y_b = (i X_a Z_a) Z..Z (i X_b Z_b) = - X_a Z_a Z..Z X_b Z_b, and moving Z_a
                # through X_b (different qubits) costs nothing: -(X_a X_b)(Z_a Z..Z Z_b)
                ref[(xm, zs | xm)] = ref.get((xm, zs | xm), 0) - o[a_, b_] / 2 / lam
    circ = {}
    for j in range(2 ** k):
        ph, xm, zm = paulis[(1, j)]
        if probs[j] > 1e-20:
            circ[(xm, zm)] = circ.get((xm, zm), 0) + probs[j] * ph
    out["pauli_terms_circuit"] = len(circ)
    out["pauli_terms_reference"] = len(ref)
    out["encoded_operator_pauli_dev"] = float(max(abs(circ.get(kk, 0) - ref.get(kk, 0)) for kk in set(circ) | set(ref)))
    # and against the fermionic definition, applied to Fock states (no Jordan-Wigner formula on this side)
    rng = np.random.default_rng(7)
    states = list(cfg_masks)
    for _ in range(300):
        npart = int(rng.integers(0, 41))
        states.append(mask_of(rng.choice(40, size=npart, replace=False)))
    dev = 0.0
    for mk in states:
        got = {}
        for (xm, zm), cf in circ.items():
            sgn = -1 if bin(zm & mk).count("1") & 1 else 1
            got[mk ^ xm] = got.get(mk ^ xm, 0) + cf * sgn
        want = {kk: v / lam for kk, v in apply_one_body(entries, mk).items()}
        want[mk] = want.get(mk, 0) - c0 / lam
        dev = max(dev, max(abs(got.get(kk, 0) - want.get(kk, 0)) for kk in set(got) | set(want)))
    out["encoded_operator_fock_dev"] = float(dev)
    out["fock_states_tried"] = len(states)
    out["c0"], out["lambda"] = c0, lam
    out["passed"] = bool(out["prepare_inverse_dev"] < TOL and out["select_controls_and_workspace_restored"]
                         and out["select_identity_when_test_is_0"] and out["encoded_operator_pauli_dev"] < TOL
                         and out["encoded_operator_fock_dev"] < TOL and out["prepare_first_column_imag"] < TOL)
    return out


def check_blocks(keys=None, verbose=False) -> dict:
    o_model = np.asarray(model.he4_dipole_one_body(model.Assumptions())[0], dtype=float)
    o_own, _ = own_dipole_matrix()
    dip = model.he4_dipole(model.Assumptions())
    out = dict(dipole_matrix_own_quadrature_vs_model=float(np.abs(o_own - o_model).max()),
               c0_model=dip["identity_coefficient"], lambda_model=dip["lam_lcu"], files={})
    for (d, variant), fn in FILES.items():
        if keys and (d, variant) not in keys:
            continue
        p = parse((HERE / fn).read_text())
        inst = instance(d)
        try:
            ins = check_insertion(p, o_model, [mask_of(c) for c in inst["configs"]])
            ins["c0_minus_model"] = ins["c0"] - dip["identity_coefficient"]
            ins["lambda_minus_model"] = ins["lambda"] - dip["lam_lcu"]
        except (AssertionError, ValueError, KeyError, IndexError) as e:       # a structure the check does not accept
            ins = dict(passed=False, reason=f"{type(e).__name__}: {e}")
        res = dict(insertion=ins, adders=[])
        L = p.regs["enum"][1]
        for l in range(L):
            try:
                r = adder_exhaustive(p, f"load.s1.level{l}.rotate")
            except (AssertionError, ValueError, KeyError, IndexError) as e:
                r = dict(label=f"load.s1.level{l}.rotate", passed=False, reason=f"{type(e).__name__}: {e}")
            res["adders"].append(r)
            if verbose:
                print(f"  {fn} adder level {l}: {r['passed']}", flush=True)
        res["passed"] = bool(res["insertion"]["passed"] and all(r["passed"] for r in res["adders"]))
        out["files"][f"D{d}_{variant}"] = res
        if verbose:
            print(f"  {fn}: insertion {res['insertion']['passed']}, adders {all(r['passed'] for r in res['adders'])}",
                  flush=True)
    out["passed"] = bool(all(v["passed"] for v in out["files"].values())
                         and out["dipole_matrix_own_quadrature_vs_model"] < 1e-8)
    return out


def check_unprepare_redundant(entries, c0, lam) -> dict:
    """The test qubit's statistics cannot depend on a unitary applied to the address register after the
    controlled SELECT. Run the D = 100 files with the insertion.unprepare block deleted and compare <Z>.
    Also the T totals the four files would have without that block, by the same counting rule."""
    out = dict(runs={}, t_total_without_unprepare={})
    for variant in ("toffoli", "measured"):
        lines, skip = [], False
        for ln in (HERE / FILES[(100, variant)]).read_text().splitlines():
            if ln.startswith("// block "):
                skip = ln.strip() == "// block insertion.unprepare"
            if not skip:
                lines.append(ln)
        text = "\n".join(lines) + "\n"
        full = run_file(100, variant, "random", 5, entries, c0, lam)
        cut = run_file(100, variant, "random", 5, entries, c0, lam, text=text)
        out["runs"][variant] = dict(z_full=full["z_test"], z_without_unprepare=cut["z_test"],
                                    difference=abs(full["z_test"] - cut["z_test"]),
                                    z_check_passed_without_unprepare="z_test" not in cut["failed"],
                                    rz_without_unprepare=recount(parse(text))["rz"])
    for (d, variant), fn in FILES.items():
        rc = recount(parse((HERE / fn).read_text()))
        n_un = rc["per_block"]["insertion.unprepare"]["rz"]
        out["t_total_without_unprepare"][f"D{d}_{variant}"] = dict(
            rz=rc["rz"] - n_un, t_total=t_total(rc["rz"] - n_un, rc["t"], rc["ccx"])["t_total"],
            t_total_as_exported=t_total(rc["rz"], rc["t"], rc["ccx"])["t_total"])
    a = model.Assumptions()
    ins = model.insertion_cost(a, a.gamma_trunc.value, 1)
    out["model_rotations_in_prepare_dagger"] = ins["n_rot_prepare"] // 2
    out["model_t_in_prepare_dagger"] = ins["n_rot_prepare"] / 2 * ins["c_T"]
    out["redundant"] = bool(all(v["difference"] < TOL and v["z_check_passed_without_unprepare"]
                                for v in out["runs"].values()))
    return out


# --------------------------------------------------------------------------------------------------
# 7. The configuration file
# --------------------------------------------------------------------------------------------------

def check_ci(regen: bool = False, cache: str | None = None) -> dict:
    data = json.loads(CI_FILE.read_text())
    rows = data["configurations"]
    amps = np.array([r[1] for r in rows])
    cfgs = [tuple(r[0]) for r in rows]
    study = json.loads(STUDY_RECORD.read_text())
    cum = np.cumsum(amps ** 2)
    out = dict(
        n=len(rows), sorted_by_decreasing_abs=bool((np.diff(np.abs(amps)) <= 1e-12).all()),
        configs_distinct=len(set(cfgs)) == len(cfgs),
        configs_sorted_four_modes=all(len(c) == 4 and list(c) == sorted(c) and 0 <= c[0] and c[-1] < 40 for c in cfgs),
        two_protons_two_neutrons=all(sum(1 for p in c if (p // 2) % 2 == 0) == 2 for c in cfgs),
        leading_weight=float(amps[0] ** 2), leading_weight_study=study["w0"],
        weight_first_100=float(cum[99]), weight_600=float(cum[-1]),
        e0_file=data["e0_mev"], e0_study=study["E0"], dipole_exact_file=data["dipole_exact"],
        dipole_exact_study=study["O_exact"],
        d_infid=dict(file={thr: int(np.argmax(1 - cum <= float(thr)) + 1) for thr in ("0.01", "0.001", "0.0001")},
                     study={thr: study[f"D_infid_{thr}"] for thr in ("0.01", "0.001", "0.0001")}),
        abs_amp_at_cut_100=[float(abs(amps[99])), float(abs(amps[100]))],
        abs_amp_at_cut_600=float(abs(amps[599])))
    out["cut_100_splits_equal_amplitudes"] = bool(abs(abs(amps[99]) - abs(amps[100])) < 1e-9)
    o = np.asarray(model.he4_dipole_one_body(model.Assumptions())[0], dtype=float)
    entries = nonzero_entries(o)
    c0 = float(np.trace(o)) / 2
    lam = float(np.abs(np.diag(o)).sum() / 2 + np.abs(np.triu(o, 1)).sum())
    out["exp_o"] = {}
    for d in (100, 600):
        inst = instance(d)
        L = math.ceil(math.log2(d))
        exact = {mask_of(c): float(a) for c, a in zip(inst["configs"], inst["amps"])}
        lev = tree(np.abs(inst["amps"]), L, 13)
        rnd = {mask_of(c): float(np.sign(a) * lev[L][i]) for i, (c, a) in enumerate(zip(inst["configs"], inst["amps"]))}
        e_x, e_r = expectation(entries, exact), expectation(entries, rnd)
        ov = float(sum(abs(exact[k]) * abs(rnd[k]) for k in exact))
        out["exp_o"][str(d)] = dict(truncated_exact_angles=e_x, truncated_13_bit_angles=e_r, shift_from_rounding=e_r - e_x,
                                    z_13_bit=(e_r - c0) / lam, infidelity_from_rounding=1 - ov ** 2)
    out["passed"] = bool(out["sorted_by_decreasing_abs"] and out["configs_distinct"] and out["configs_sorted_four_modes"]
                         and out["two_protons_two_neutrons"] and abs(out["leading_weight"] - study["w0"]) < 1e-10
                         and out["d_infid"]["file"] == out["d_infid"]["study"]
                         and abs(data["dipole_exact"] - study["O_exact"]) < 1e-10)
    if regen or cache:
        out["regenerated"] = regen_ci(cfgs, amps, entries, cache)
        out["passed"] = bool(out["passed"] and out["regenerated"]["passed"])
    return out


def regen_ci(cfgs, amps, entries, cache) -> dict:
    """Run the study script unchanged (or read a cached run) and compare its ground state with the file."""
    import contextlib
    import io
    import os
    import runpy
    import tempfile
    source = "study script run now"
    if cache and Path(cache).exists():
        z = np.load(cache)
        psi, basis, o_ex, H = z["psi"], [tuple(int(x) for x in r) for r in z["basis"]], float(z["O_ex"]), z["H"]
        source = "stored arrays of a run of the study script made for this review (psi, basis, H, O_ex)"
    else:
        argv, cwd = sys.argv, os.getcwd()
        with tempfile.TemporaryDirectory() as tmp:
            try:
                sys.argv = [str(STUDY_SCRIPT), "1.0", "1.0", "10.0"]
                os.chdir(tmp)
                with contextlib.redirect_stdout(io.StringIO()):
                    g = runpy.run_path(str(STUDY_SCRIPT), run_name="he4D_review")
            finally:
                sys.argv = argv
                os.chdir(cwd)
        psi, o_ex, H = np.asarray(g["psi"]), float(g["O_ex"]), np.asarray(g["H"])
        basis = [tuple(int(x) for x in P + N) for P, N in g["basis"]]
    k = int(np.argmax(np.abs(psi)))
    psi = psi * (abs(psi[k]) / psi[k])
    full = {tuple(sorted(b)): complex(a) for b, a in zip(basis, psi)}
    dev = max(abs(full[c] - a) for c, a in zip(cfgs, amps))
    stored = set(cfgs)
    rest = max(abs(v) for c, v in full.items() if c not in stored)
    state = {mask_of(c): v for c, v in full.items() if abs(v) > 1e-15}
    e_full = expectation(entries, state)
    e0 = float((psi.conj() @ H @ psi).real)
    resid = float(np.linalg.norm(H @ psi - e0 * psi))
    order = np.argsort(-np.abs(psi))
    mags = np.abs(psi[order])
    n100 = int(np.sum(np.abs(mags - mags[99]) < 1e-10))
    n600 = int(np.sum(np.abs(mags - mags[599]) < 1e-10))
    first100 = int(np.argmax(np.abs(mags - mags[99]) < 1e-10))
    first600 = int(np.argmax(np.abs(mags - mags[599]) < 1e-10))
    return dict(source=source, sector_dimension=len(psi),
                tied_amplitudes_at_cut_100=dict(size=n100, positions=[first100 + 1, first100 + n100],
                                                kept=100 - first100),
                tied_amplitudes_at_cut_600=dict(size=n600, positions=[first600 + 1, first600 + n600],
                                                kept=600 - first600),
                max_amplitude_dev_file_vs_rerun=float(dev), largest_abs_amp_not_in_file=float(rest),
                smallest_abs_amp_in_file=float(np.abs(amps).min()),
                file_holds_the_600_largest=bool(np.abs(amps).min() >= rest - 1e-12),
                cut_600_gap=[float(mags[599]), float(mags[600])], cut_100_gap=[float(mags[99]), float(mags[100])],
                max_imag=float(np.abs(psi.imag).max()), exp_o_full_state_own_slater_condon=e_full,
                exp_o_full_state_study=o_ex, eigen_residual=resid,
                passed=bool(dev < 1e-9 and np.abs(amps).min() >= rest - 1e-12 and abs(e_full - o_ex) < 1e-9
                            and resid < 1e-8))


def check_qiskit(recount_rec: dict | None = None) -> dict:
    """A third reading of the four files, by qiskit's OpenQASM 3 importer, against this file's recount."""
    try:
        from qiskit import qasm3
    except ImportError:
        return dict(skipped="qiskit is not installed")
    out = dict(files={}, matches=True)
    for (d, variant), fn in FILES.items():
        text = (HERE / fn).read_text()
        qc = qasm3.loads(text)
        ops = qc.count_ops()
        rc = recount(parse(text))
        got = dict(qubits=qc.num_qubits, ccx=ops.get("ccx", 0), rz=ops.get("rz", 0),
                   t_tdg=ops.get("t", 0) + ops.get("tdg", 0), cx=ops.get("cx", 0), measure=ops.get("measure", 0),
                   if_else=ops.get("if_else", 0))
        want = dict(qubits=rc["qubits_declared"], ccx=rc["ccx"], rz=rc["rz"], t_tdg=rc["t"], cx=rc["cx"],
                    measure=rc["measure"], if_else=rc["if_statements"])
        out["files"][f"D{d}_{variant}"] = dict(qiskit=got, equal_to_recount=got == want)
        out["matches"] = bool(out["matches"] and got == want)
    return out


# --------------------------------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------------------------------

def main() -> None:
    ap = argparse.ArgumentParser()
    for flag in ("--count", "--blocks", "--run", "--ci", "--qiskit", "--all", "--write", "--regen-ci", "--quiet"):
        ap.add_argument(flag, action="store_true")
    ap.add_argument("--ci-cache", default=None, help="npz with psi, basis, O_ex, H from a run of the study script")
    ap.add_argument("--only", default=None, help="restrict --run and --blocks to one size, 100 or 600")
    ap.add_argument("--attach-mutations", default=None,
                    help="JSON record of the generator mutations (made outside the repository) to store with --write")
    args = ap.parse_args()
    verbose = not args.quiet
    out_path = HERE / "independent_check.json"
    rec = json.loads(out_path.read_text()) if (args.write and out_path.exists() and not args.all) else {}
    keys = [k for k in FILES if args.only is None or k[0] == int(args.only)]
    if args.count or args.all:
        rec["recount"] = check_counts()
        for v in rec["recount"]["files"].values():
            v.pop("rz_angles", None)
        rec["model_and_readme"] = check_model_and_readme(rec["recount"])
        if verbose:
            print("recount matches counts.json:", rec["recount"]["recount_matches"], rec["recount"]["mismatches"])
            for k, v in rec["recount"]["files"].items():
                print(f"  {k}: {v['qubits_declared']} qubits, ccx {v['ccx']}, rz {v['rz']}, t/tdg {v['t_tdg']}, "
                      f"cx {v['cx']}, measurements {v['measurements']}, T {v['t_total']:.1f}, T-depth {v['t_depth']:.1f}")
            mr = rec["model_and_readme"]
            print(f"README numbers: {mr['claims_checked']} checked, {len(mr['claims_failing'])} differ")
            for x in mr["claims_failing"]:
                print("   differs:", x)
    if args.qiskit or args.all:
        rec["qiskit_import"] = check_qiskit()
        if verbose:
            print("qiskit import:", rec["qiskit_import"].get("matches", rec["qiskit_import"]))
    if args.ci or args.all:
        rec["ci_data"] = check_ci(args.regen_ci, args.ci_cache)
        if verbose:
            print("configuration file:", {k: v for k, v in rec["ci_data"].items()})
    if args.blocks or args.all:
        rec.setdefault("blocks", {})
        b = check_blocks(keys, verbose)
        files = dict(rec["blocks"].get("files", {}))
        files.update(b["files"])
        b["files"] = files
        b["passed"] = bool(all(v["passed"] for v in files.values()) and b["dipole_matrix_own_quadrature_vs_model"] < 1e-8)
        rec["blocks"] = b
        if verbose:
            print("blocks passed:", b["passed"], "dipole matrix dev", b["dipole_matrix_own_quadrature_vs_model"])
    if args.run or args.all:
        o = np.asarray(model.he4_dipole_one_body(model.Assumptions())[0], dtype=float)
        entries = nonzero_entries(o)
        c0 = float(np.trace(o)) / 2
        lam = float(np.abs(np.diag(o)).sum() / 2 + np.abs(np.triu(o, 1)).sum())
        runs = rec.setdefault("whole_file_runs", {})
        for d, variant in keys:
            plist = [("random", 11), ("random", 12), ("zeros", 0), ("ones", 0)] if variant == "measured" else [("none", 0)]
            runs[f"D{d}_{variant}"] = []
            for pol, seed in plist:
                try:
                    r = run_file(d, variant, "random" if pol == "none" else pol, seed, entries, c0, lam, verbose)
                except (AssertionError, ValueError, KeyError, IndexError, ZeroDivisionError) as e:
                    r = dict(file=FILES[(d, variant)], policy=pol, seed=seed, passed=False, z_test=float("nan"),
                             failed=[f"simulation stopped: {type(e).__name__}: {e}"])
                runs[f"D{d}_{variant}"].append(r)
        rec["whole_file_runs_passed"] = bool(all(r["passed"] for v in runs.values() for r in v))
        try:
            rec["prepare_dagger_redundancy"] = check_unprepare_redundant(entries, c0, lam)
        except (AssertionError, ValueError, KeyError, IndexError, ZeroDivisionError) as e:
            rec["prepare_dagger_redundancy"] = dict(redundant=None, reason=f"{type(e).__name__}: {e}")
        if verbose:
            print("PREPARE-dagger has no effect on <Z>:", rec["prepare_dagger_redundancy"]["redundant"],
                  rec["prepare_dagger_redundancy"].get("t_total_without_unprepare"))
        zs = {k: sorted({round(r["z_test"], 12) for r in v}) for k, v in runs.items()}
        rec["z_test_by_file"] = zs
        if verbose:
            print("whole-file runs passed:", rec["whole_file_runs_passed"], zs)
    if args.attach_mutations:
        rec["mutation_testing"] = json.loads(Path(args.attach_mutations).read_text())
    if args.write:
        parts = [k for k in ("count", "blocks", "run", "ci", "qiskit") if getattr(args, k) or args.all]
        rec.setdefault("environment", {})
        for k in parts:
            rec["environment"][k] = dict(numpy=np.__version__, python=sys.version.split()[0],
                                         date=time.strftime("%Y-%m-%d"))
        out_path.write_text(json.dumps(rec, indent=1, default=float) + "\n")
        if verbose:
            print("wrote", out_path.name)


if __name__ == "__main__":
    main()
