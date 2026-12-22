"""Pauli-based-computation reproduction of one explicit circuit, with the open compiler of
Anand et al., arXiv:2612.14103.

Copied unchanged into every claims/<slug>/reproductions/<id>/ as reproduce.py. It reads only
the files beside it, because `qacclaims execute` runs a reproduction in a temporary copy of
its own directory:

    circuit.qasm     the circuit, byte for byte the file named in instance.json
    instance.json    claim and reproduction ids, the circuit's sha256, walk steps, eps_syn
    scenarios.json   the schedule regimes (see qac/pbc_scenarios.py in the source repository)

It writes results.json. The compiler is https://github.com/panand2257/ionq-qldpc-compiler at
the commit named below (Apache-2.0, Python 3.13). It is not installed as a package: the
environment variable PBC_SRC names a clean checkout at that commit, and the interpreter is
that of the compiler's requirements-lock.txt. The stages that run are the tool's own, but for the
critical-path DP of the depth stage, which this script computes itself (see below):

    lowering        the tool's gridsynth transpilation to Clifford+T (total budget 0.1, worst
                    case, seed 42), then its lowering to the generator basis
    Policy A        every gate becomes a Pauli product rotation, and the Clifford ones are
                    moved to the end of the circuit. What is left is a sequence of T-like
                    rotations, each one Pauli product measurement with a magic state
    depth           the critical-path DP (ASAP slots, which is also the single Kahn candidate,
                    K = 1), the greedy parallelizer, and the merging of same-axis rotations
                    within a slot. The DP is that of `asap_slots` below, the two others the tool's
    schedule        the supply-limited scheduler, once per regime of scenarios.json. A batch
                    of up to F commuting measurements takes 1, 1, 2 or 4 times d EC cycles by
                    its surgery tier, and batches run one after another

The paper's Stage 6 (canonicalization of the code-surgery space) is not run, so the output has
no physical qubits, code or failure probability. The seconds are the makespan at a cycle time
from scenarios.json, which is our assumption.

The critical-path DP. The tool's compute_asap_slots tests every pair of rotations for
commutation in a Python loop over the characters of their Pauli strings. On a piece of 70,000
rotations that is over an hour and nine tenths of the run. `asap_slots` computes the same
integers on bit-packed strings: dp[j] is one more than the largest dp[i] of an earlier rotation
that anticommutes with rotation j, and two strings anticommute when x_i.z_j + z_i.x_j is odd.
In every piece the tool's own function is run on the first DP_CHECK rotations, whose DP is the
start of the DP of the piece, and the run stops unless the two agree. With PBC_TOOL_DP=1 the
tool's function is run on the whole piece and this script's is not used.

The number of pairs still grows as the square of the T-like count. A circuit with more than
MAX_WHOLE_T T-like rotations after lowering is compiled in consecutive pieces, and the depths
and makespans of the pieces are added. If the circuit is `walk_steps` identical steps, the
pieces are the steps, each lowered with its share of the synthesis budget. Otherwise the
lowered circuit is cut into pieces of equal T count. Each piece is compiled on its own, so the
Clifford frame is applied at every cut and is not counted. Identical pieces are compiled once.
PBC_WORKERS (default 1) sets how many pieces are compiled at the same time, each in its own process.

A circuit whose instance.json has an `assembly` block (the Trotter circuits of Chs. 5 and 8) is
steps that are identical from the second on, a first step that differs from them in the angles
of some rz gates, and a short epilogue. The script checks that layout on the gates. If the
circuit is too large to compile whole, the generic step is lowered at the per-rotation epsilon
of the whole circuit and compiled once, and the schedule is `walk_steps` copies of it and the
epilogue. A step of at most MAX_WHOLE_T T-like rotations is compiled whole, and a larger one is
cut into pieces of equal T count. The depth of a piece is that of its own rotations, so a cut
inside a layer of gates that commute counts the layer on both sides. The first step is lowered
and counted and is not compiled. tool_counts then also holds the T-like counts of the whole circuit, the first step,
the generic step and the epilogue, and the number of pieces per step and of pieces compiled.

The compiler refuses mid-circuit measurement and classical control (its characterize step), so
a circuit with a measured and a unitary variant is given here in its unitary variant, and this
script reads no `if`.

t_states_per_rotation is the T-like count less 7 per Toffoli and the explicit T gates, per rz
gate. It is left out when that difference is negative.

PBC_TIMINGS (optional) names a file to which the script appends one JSON line per lowering and
per compiled piece with its seconds and the peak memory of its process. Nothing of it enters
results.json.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import platform
import re
import resource
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime, timezone
from importlib import metadata
from multiprocessing import get_context
from pathlib import Path

HERE = Path(__file__).resolve().parent
T_PER_AND = 4                        # the source's fold: a Toffoli is an AND gate into a fresh ancilla
                                     # at 4 T (ruling of 2026-12-20). A tool sees no erasure by measurement
                                     # in a Toffoli of the file, so every Toffoli is folded at 4 T
QISKIT_CCX_T = 7                     # T gates of Qiskit's own decomposition of a ccx, checked below
RUS_SLOPE, RUS_OFFSET = 1.15, 9.2    # the source's repeat-until-success fit, T per rotation
COMPILER_URL = "https://github.com/panand2257/ionq-qldpc-compiler"
COMPILER_COMMIT = "b88d53ff0a264fb4a90957c96b184c0d88f924bc"
PINNED = ("qiskit", "numpy", "pygridsynth", "mpmath")
GRIDSYNTH_BUDGET = 0.1
SEED = 42
CANDIDATES = 1
MAX_WHOLE_T = 70_000
PIECE_T = 21_000
TIERS = 4
DP_CHECK = 2500                      # leading rotations of a piece on which the tool's own DP is run

ONE_QUBIT = ("x", "y", "z", "h", "s", "sdg", "t", "tdg")
_DECL = re.compile(r"^(qubit|bit)(?:\[(\d+)\])?\s+([A-Za-z_]\w*)$")
_GATE = re.compile(r"^([a-z]+)\s*(?:\(([^)]*)\))?\s+(.+)$")
_MEASURE = re.compile(r"^(?:[A-Za-z_]\w*(?:\[\d+\])?\s*=\s*)?measure\s+(.+)$")
_OPERAND = re.compile(r"^([A-Za-z_]\w*)(?:\[(\d+)\])?$")
TWO_QUBIT = ("cx", "cy", "cz", "swap")
_ARITY = {**{g: 1 for g in ONE_QUBIT}, "rz": 1, **{g: 2 for g in TWO_QUBIT}, "ccx": 3}


# ------------------------------------------------------------------ the circuit file

def parse(text: str) -> tuple[int, list[tuple[str, tuple[int, ...], str | None]]]:
    """(declared qubits, [(gate, flat qubit indices, angle text)]) of an OpenQASM 3 file in the
    circuits' gate set. Anything else raises."""
    registers: dict[str, tuple[int, int]] = {}
    n_qubits = 0
    ops: list[tuple[str, tuple[int, ...], str | None]] = []

    def flat(operand: str) -> int:
        m = _OPERAND.match(operand.strip())
        if not m or m.group(1) not in registers:
            raise ValueError(f"unknown qubit operand {operand!r}")
        offset, size = registers[m.group(1)]
        if m.group(2) is None and size != 1:
            raise ValueError(f"whole-register operand {operand!r} is not supported")
        index = int(m.group(2) or 0)
        if index >= size:
            raise ValueError(f"index out of range in {operand!r}")
        return offset + index

    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    for line in text.splitlines():
        for stmt in line.split("//", 1)[0].split(";"):
            stmt = stmt.strip()
            if not stmt or stmt.startswith("OPENQASM") or stmt.startswith("include"):
                continue
            decl = _DECL.match(stmt)
            if decl:
                if decl.group(1) == "qubit":
                    registers[decl.group(3)] = (n_qubits, int(decl.group(2) or 1))
                    n_qubits += int(decl.group(2) or 1)
                continue
            meas = _MEASURE.match(stmt)
            if meas:
                ops.append(("measure", (flat(meas.group(1)),), None))
                continue
            gate = _GATE.match(stmt)
            if not gate or gate.group(1) not in _ARITY:
                raise ValueError(f"cannot read statement {stmt!r}")
            name = gate.group(1)
            qubits = tuple(flat(o) for o in gate.group(3).split(","))
            if len(qubits) != _ARITY[name] or len(set(qubits)) != len(qubits):
                raise ValueError(f"bad operands in {stmt!r}")
            if (name == "rz") != (gate.group(2) is not None):
                raise ValueError(f"unexpected parameter in {stmt!r}")
            ops.append((name, qubits, gate.group(2)))
    if n_qubits == 0:
        raise ValueError("no qubit declaration found")
    return n_qubits, ops


def rotation_depth(n_qubits: int, ops: list) -> int:
    """Layers that hold a rotation, with the layering rule of the QDK's logical counter. The
    compiler reports no such figure, so this one is counted by the script."""
    layer = [0] * n_qubits
    with_rotation: set[int] = set()
    for name, qubits, *_ in ops:
        if name in ("t", "tdg"):
            layer[qubits[0]] += 1
        elif name == "rz":
            with_rotation.add(layer[qubits[0]])
            layer[qubits[0]] += 1
        elif name == "ccx":
            top = max(layer[q] for q in qubits) + 1
            for q in qubits:
                layer[q] = top
        elif name in TWO_QUBIT:
            top = max(layer[q] for q in qubits)
            for q in qubits:
                layer[q] = top
    return len(with_rotation)


def hard_operations(toffoli: int, t_count: int, n_rot: int, eps_syn: float) -> int:
    """The source's fold of a circuit into T gates (estimates/common.py), rounded."""
    per_rotation = RUS_SLOPE * math.log2(1.0 / math.sqrt(eps_syn / n_rot)) + RUS_OFFSET if n_rot else 0.0
    return round(T_PER_AND * toffoli + t_count + n_rot * per_rotation)


def count(ops: list, name: str) -> int:
    return sum(1 for op in ops if op[0] == name)


def qasm2(n_qubits: int, ops: list) -> str:
    """The unitary core as OpenQASM 2 on one register, the compiler's input format. The final
    readout measurement is dropped: the compiler takes a unitary circuit."""
    lines = ['OPENQASM 2.0;', 'include "qelib1.inc";', f"qreg q[{n_qubits}];"]
    for name, qubits, angle in ops:
        if name == "measure":
            continue
        operands = ",".join(f"q[{i}]" for i in qubits)
        lines.append(f"{name}({angle}) {operands};" if angle is not None else f"{name} {operands};")
    return "\n".join(lines) + "\n"


def identical_steps(ops: list, steps: int) -> int | None:
    """Gates per step if the gates (readout aside) are `steps` identical blocks, else None."""
    gates = [op for op in ops if op[0] != "measure"]
    if steps < 2 or len(gates) % steps:
        return None
    size = len(gates) // steps
    block = gates[:size]
    return size if all(gates[k * size:(k + 1) * size] == block for k in range(1, steps)) else None


def step_layout(gates: list, layout: dict) -> tuple[int, int]:
    """(gates per step, differing rz gates of step 1) of a circuit laid out as instance.json's
    `assembly` block says: `steps` steps of `lines_per_step` gates and an epilogue of
    `epilogue_lines` gates, the steps from the second on identical, and step 1 equal to them
    but for the angles of `first_step_changed_lines` rz gates. Anything else raises."""
    steps, size, tail = int(layout["steps"]), int(layout["lines_per_step"]), int(layout["epilogue_lines"])
    if steps < 2 or len(gates) != steps * size + tail:
        raise ValueError(f"{len(gates)} gates are not {steps} steps of {size} and an epilogue of {tail}")
    block = gates[size:2 * size]
    if any(gates[k * size:(k + 1) * size] != block for k in range(2, steps)):
        raise ValueError("the steps after the first are not identical")
    changed = 0
    for first, generic in zip(gates[:size], block):
        if first == generic:
            continue
        if first[:2] != generic[:2] or first[0] != "rz":
            raise ValueError(f"step 1 differs from the other steps in more than an rz angle: {first} against {generic}")
        changed += 1
    if changed != int(layout["first_step_changed_lines"]):
        raise ValueError(f"step 1 differs in {changed} rz angles, instance.json states {layout['first_step_changed_lines']}")
    return size, changed


def t_like(lowered: str) -> int:
    return sum(1 for line in lowered.splitlines() if line.startswith(("t ", "tdg ")))


def split_equal_t(lowered: str, n: int) -> list[str]:
    """`n` consecutive pieces of a lowered circuit with equal T counts (the last takes the rest)."""
    lines = lowered.splitlines()
    header = [line for line in lines[:5] if line.startswith(("OPENQASM", "include", "qreg"))]
    body = [line for line in lines if line and not line.startswith(("OPENQASM", "include", "qreg", "creg", "barrier", "measure"))]
    per = sum(1 for line in body if line.startswith(("t ", "tdg "))) / n
    pieces: list[list[str]] = [[] for _ in range(n)]
    current = seen = 0
    for line in body:
        is_t = line.startswith(("t ", "tdg "))
        if is_t and seen >= per * (current + 1) and current < n - 1:
            current += 1
        seen += is_t
        pieces[current].append(line)
    return ["\n".join(header + piece) + "\n" for piece in pieces]


# ------------------------------------------------------------------ the compiler

def source_dir() -> Path:
    where = os.environ.get("PBC_SRC")
    if not where:
        raise SystemExit(f"set PBC_SRC to a checkout of {COMPILER_URL} at {COMPILER_COMMIT[:12]}")
    path = Path(where).resolve()
    head = subprocess.run(["git", "-C", str(path), "rev-parse", "HEAD"], capture_output=True, text=True)
    if head.returncode != 0 or head.stdout.strip() != COMPILER_COMMIT:
        raise SystemExit(f"{path} is not a checkout at {COMPILER_COMMIT[:12]}")
    dirty = subprocess.run(["git", "-C", str(path), "status", "--porcelain", "--untracked-files=no"],
                           capture_output=True, text=True, check=True).stdout.strip()
    if dirty:
        raise SystemExit(f"{path} has local changes to tracked files")
    return path


def use_compiler(path: Path) -> None:
    sys.dont_write_bytecode = True
    for entry in (str(path / "src"), str(path)):
        if entry not in sys.path:
            sys.path.insert(0, entry)


def timing(**entry) -> None:
    """Append one line to the file PBC_TIMINGS names, if it is set. Not part of the results."""
    where = os.environ.get("PBC_TIMINGS")
    if where:
        entry["peak_rss_mb"] = round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024)
        with open(where, "a", encoding="utf-8") as log:
            log.write(json.dumps(entry) + "\n")


def lower(text: str, budget: float, work: Path, name: str) -> tuple[str, float]:
    """The tool's gridsynth transpilation and lowering. Returns (lowered QASM, epsilon per rotation)."""
    from qasmbench_tools.grid_trans import transpile_qasm_file_to_grid_trans
    from qasmbench_tools.pbc_compatibility import make_circuit_pbc_compatible
    started = time.monotonic()
    source, clifford_t, lowered = work / f"{name}.qasm", work / f"{name}.clifford_t.qasm", work / f"{name}.lowered.qasm"
    source.write_text(text, encoding="utf-8")
    result = transpile_qasm_file_to_grid_trans(source, clifford_t, total_error_budget=budget,
                                               seed_transpiler=SEED, mode="worst_case")
    done = make_circuit_pbc_compatible(clifford_t, lowered)
    if getattr(done, "status", "ok") == "failed":
        raise SystemExit(f"lowering of {name} failed: {done.error}")
    out = lowered.read_text(encoding="utf-8")
    for path in (source, clifford_t, lowered):
        path.unlink()
    timing(stage="lower", name=name, seconds=round(time.monotonic() - started, 1), budget=budget,
           epsilon=float(result.epsilon), synthesized_rotations=int(result.num_approximate_angle_rotations),
           t_like=t_like(out))
    return out, float(result.epsilon)


def lower_at(text: str, epsilon: float, work: Path, name: str) -> str:
    """Lower a part of the circuit at the per-rotation epsilon of the whole circuit. The tool
    takes a total budget and divides it by the number of rotations it synthesizes. So the part
    is lowered twice: once at a budget of 1 to learn that number, then at epsilon times it."""
    probe, coarse = lower(text, 1.0, work, f"{name}.count")
    if coarse == 0.0:
        return probe                 # no rotation to synthesize
    rotations = round(1.0 / coarse)
    lowered, used = lower(text, epsilon * rotations, work, name)
    if not math.isclose(used, epsilon, rel_tol=1e-9):
        raise SystemExit(f"{name} is lowered at {used:g} per rotation, the whole circuit at {epsilon:g}")
    return lowered


def asap_slots(paulis: list):
    """The tool's critical-path DP (critical_path_dp.compute_asap_slots) on bit-packed strings.

    Returns the tool's CriticalPathResult with the same dp, asap and slots. See the module
    docstring for the rule and for the check against the tool's own function."""
    import numpy as np
    import critical_path_dp as cp
    n = len(paulis)
    if n == 0 or os.environ.get("PBC_TOOL_DP") == "1":
        return cp.compute_asap_slots(paulis)
    width = len(paulis[0])
    if any(len(p) != width or set(p) - set("IXYZ") for p in paulis):
        raise SystemExit("a Pauli string of the T-like sequence is not a word in I, X, Y, Z of one length")
    letters = np.frombuffer("".join(paulis).encode("ascii"), dtype=np.uint8).reshape(n, width)

    def packed(bits):
        bits = np.concatenate([bits, np.zeros((n, (-width) % 64), dtype=bool)], axis=1)
        return np.packbits(bits, axis=1, bitorder="little").view(np.uint64)

    x = packed((letters == ord("X")) | (letters == ord("Y")))
    z = packed((letters == ord("Z")) | (letters == ord("Y")))
    dp = np.ones(n, dtype=np.int64)
    for j in range(1, n):
        overlap = np.bitwise_xor.reduce((x[:j] & z[j]) ^ (z[:j] & x[j]), axis=1)
        for shift in (32, 16, 8, 4, 2, 1):          # parity of each 64-bit word
            overlap ^= overlap >> np.uint64(shift)
        anticommutes = (overlap & np.uint64(1)).astype(bool)
        if anticommutes.any():
            dp[j] = dp[:j][anticommutes].max() + 1
    values = [int(v) for v in dp]
    checked = min(n, DP_CHECK)
    if cp.compute_asap_slots(paulis[:checked]).dp != values[:checked]:
        raise SystemExit(f"the critical-path DP of this script differs from the tool's on the first {checked} rotations")
    asap = [v - 1 for v in values]
    slots: dict = {}
    for j, slot in enumerate(asap):
        slots.setdefault(slot, []).append(j)
    return cp.CriticalPathResult(M0=max(values), dp=values, asap=asap, slots=slots, wall_time_s=0.0)


def compile_piece(args: tuple[str, str, list[dict]]) -> dict:
    """Policy A, depth and the schedules of one lowered piece. Runs in a worker process."""
    src, lowered, scenarios = args
    started = time.monotonic()
    use_compiler(Path(src))
    import contextlib
    import io
    from qiskit import QuantumCircuit
    import first_pass_ppr as fp
    with contextlib.redirect_stdout(io.StringIO()):
        fp.load_qiskit_support()
    from critical_path_dp import greedy_parallel_slots
    from ec_demand_pass import PPRToECDemandConfig
    from efficient_policy_a import run_efficient_policy_a
    from efficient_scheduler import EfficientSchedulerConfig, simplified_slots_to_cliques, solve_efficient_schedule
    from schedule_simplification import simplify_asap_slots
    from surgery_tiers import SurgeryCostConfig

    circuit = QuantumCircuit.from_qasm_str(lowered)
    _, raw = fp.expand_circuit_to_raw_pprs(circuit)
    policy = run_efficient_policy_a(raw)
    t_pprs = [p for p in policy.final_sequence if abs(abs(p.qiskit_angle) - math.pi / 4) < 1e-9]
    paulis = [str(p.pauli) for p in t_pprs]
    asap = asap_slots(paulis)
    greedy, _ = simplify_asap_slots(greedy_parallel_slots(paulis), t_pprs)
    # With K = 1 the tool's single candidate is the ASAP slot assignment (compute_candidate_slots).
    simplified, stats = simplify_asap_slots(asap.slots, t_pprs)
    ec = PPRToECDemandConfig(code_distance=8, ppm_d_factor=1, ppm_constant_cycles=0, injection_cycles=0,
                             feedforward_cycles=0, correction_cycles=0)
    cliques = simplified_slots_to_cliques(simplified, ec)
    out = {
        "raw_rotations": len(raw),
        "t_like": len(t_pprs),
        "t_like_simplified": int(stats.N_T_simplified),
        "pauli_weight_sum": sum(sum(c in "XYZ" for c in p) for p in paulis),
        "asap_depth": int(asap.M0),
        "greedy_depth": len(greedy),
        "depth": len(simplified),
        "schedules": {},
    }
    for spec in scenarios:
        run = solve_efficient_schedule(cliques, EfficientSchedulerConfig(num_factories=spec["factories"],
                                                                         factory_period=spec["period_cycles"]),
                                       surgery_cost_config=SurgeryCostConfig(code_distance=spec["distance"]),
                                       num_qubits=circuit.num_qubits)
        tiers = {}
        for demand in run.scheduled_demands:
            tiers[demand.start_cycle] = demand.tier_id
        histogram = [0] * TIERS
        for tier in tiers.values():
            histogram[int(tier)] += 1
        out["schedules"][spec["id"]] = {"makespan_cycles": int(run.makespan_cycles or 0),
                                        "batches": len(tiers), "batches_by_tier": histogram}
    timing(stage="compile", piece=hashlib.sha256(lowered.encode()).hexdigest()[:12],
           seconds=round(time.monotonic() - started, 1), t_like=out["t_like"], depth=out["depth"])
    return out


def compile_all(src: Path, pieces: list[str], scenarios: list[dict]) -> list[dict]:
    """Compile the distinct pieces, in parallel if PBC_WORKERS > 1, and return one result per piece."""
    keys = [hashlib.sha256(piece.encode()).hexdigest() for piece in pieces]
    distinct = list(dict.fromkeys(keys))
    jobs = [(str(src), pieces[keys.index(key)], scenarios) for key in distinct]
    workers = max(1, min(int(os.environ.get("PBC_WORKERS", "1")), len(jobs)))
    # Always in fresh processes: OR-Tools, which the scheduler imports, fails to load after the
    # lowering stage has loaded another copy of the HiGHS library into the process.
    with ProcessPoolExecutor(max_workers=workers, mp_context=get_context("spawn")) as pool:
        done = list(pool.map(compile_piece, jobs))
    by_key = dict(zip(distinct, done))
    return [by_key[key] for key in keys]


def physical(spec: dict, n_qubits: int, per_rotation: float, plan: dict, compiled: list[dict]) -> dict:
    schedules = [piece["schedules"][spec["id"]] for piece in compiled]
    makespan = sum(s["makespan_cycles"] for s in schedules)
    by_tier = [sum(s["batches_by_tier"][k] for s in schedules) for k in range(TIERS)]
    t_total = sum(piece["t_like"] for piece in compiled)
    entry = {
        "scenario_id": spec["id"],
        "scope": "logical_schedule",
        "code": {
            "family": "qldpc",
            "distance": spec["distance"],
            "distance_source": "imposed",
            "cycle_time_ns": spec["cycle_ns"],
            "parameters": "generalized code surgery, distance d of the tool's surgery cost model",
        },
        "factories": f"{spec['factories']}×T, one batch every {spec['period_cycles']} EC cycles",
        "synthesis": (
            f"gridsynth to Clifford+T at a total budget of {GRIDSYNTH_BUDGET:g} (worst case, {plan['epsilon']:.3e} "
            f"per rotation), Policy A, ASAP depth, supply-limited schedule; {plan['how']}; "
            f"{makespan} EC cycles at {spec['cycle_ns']:g} ns (assumed); Stage 6 (space) not run, no physical qubits"),
        "runtime_seconds": round(makespan * spec["cycle_ns"] * 1e-9, 9),
        "logical_qubits": n_qubits,
        "t_states_per_rotation": round(per_rotation),
        "tool_counts": {
            "pieces": len(compiled),
            "t_like": t_total,
            "t_like_simplified": sum(piece["t_like_simplified"] for piece in compiled),
            "depth": sum(piece["depth"] for piece in compiled),
            "asap_depth": sum(piece["asap_depth"] for piece in compiled),
            "greedy_depth": sum(piece["greedy_depth"] for piece in compiled),
            "mean_pauli_weight": round(sum(piece["pauli_weight_sum"] for piece in compiled) / t_total, 3),
            "makespan_cycles": makespan,
            "factories": spec["factories"],
            "period_cycles": spec["period_cycles"],
            "batches": sum(by_tier),
            **{f"batches_tier{k}": by_tier[k] for k in range(TIERS)},
            **plan.get("counts", {}),
        },
    }
    if per_rotation < 0:
        # The Qiskit pass inside the tool's lowering merges T gates of neighbouring Toffolis. When
        # it removes more of them than the rotations add (the Ch. 3 circuit), the T-like count
        # less 7 per Toffoli says nothing about a rotation, and the optional field is left out.
        del entry["t_states_per_rotation"]
    return entry


def main() -> None:
    instance = json.loads((HERE / "instance.json").read_text(encoding="utf-8"))
    scenarios = json.loads((HERE / "scenarios.json").read_text(encoding="utf-8"))
    path = HERE / instance["circuit_file"]
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if digest != instance["circuit_sha256"]:
        raise SystemExit(f"{path.name} does not match the sha256 in instance.json")
    eps_syn = float(instance["eps_syn"])
    steps = int(instance["walk_steps"])
    layout = instance.get("assembly")
    n_qubits, ops = parse(path.read_text(encoding="utf-8"))
    toffoli, t_count, n_rot = count(ops, "ccx"), count(ops, "t") + count(ops, "tdg"), count(ops, "rz")

    src = source_dir()
    use_compiler(src)
    with tempfile.TemporaryDirectory(prefix="pbc-") as tmp:
        work = Path(tmp)
        whole, epsilon = lower(qasm2(n_qubits, ops), GRIDSYNTH_BUDGET, work, "whole")
        n_whole = t_like(whole)
        block = identical_steps(ops, steps)
        extra: dict[str, int] = {}
        if n_whole <= MAX_WHOLE_T:
            pieces, how = [whole], "compiled whole"
        elif block is not None:
            gates = [op for op in ops if op[0] != "measure"]
            step, step_eps = lower(qasm2(n_qubits, gates[:block]), GRIDSYNTH_BUDGET / steps, work, "step")
            if not math.isclose(step_eps, epsilon, rel_tol=1e-9):
                raise SystemExit(f"a step is lowered at {step_eps:g} per rotation, the whole circuit at {epsilon:g}")
            pieces = [step] * steps
            how = (f"{n_whole} T-like after lowering, above {MAX_WHOLE_T}: compiled in {steps} pieces, one per step, "
                   f"each lowered with 1/{steps} of the budget; the steps are identical, so one is compiled; "
                   f"Clifford frame applied at each cut and not counted")
        elif layout is not None:
            gates = [op for op in ops if op[0] != "measure"]
            size, changed = step_layout(gates, layout)
            first = t_like(lower_at(qasm2(n_qubits, gates[:size]), epsilon, work, "first"))
            step = lower_at(qasm2(n_qubits, gates[size:2 * size]), epsilon, work, "step")
            # An assembly may have no epilogue. Nothing is then lowered for it.
            tail = gates[steps * size:]
            epilogue = lower_at(qasm2(n_qubits, tail), epsilon, work, "epilogue") if tail else ""
            # A step or an epilogue that fits is one piece, as a whole circuit that fits is.
            n, n_tail = (1 if 0 < t_like(part) <= MAX_WHOLE_T else math.ceil(t_like(part) / PIECE_T)
                         for part in (step, epilogue))
            pieces = split_equal_t(step, n) * steps + (split_equal_t(epilogue, n_tail) if n_tail else [])
            extra = {"t_like_whole_circuit": n_whole, "t_like_first_step": first, "t_like_generic_step": t_like(step),
                     "t_like_epilogue": t_like(epilogue), "pieces_per_step": n, "pieces_compiled": n + n_tail}
            parts = (f"{steps} steps and an epilogue", f"{steps} copies of that step and the epilogue") if tail else \
                    (f"{steps} steps and no epilogue", f"{steps} copies of that step")
            how = (f"{n_whole} T-like after lowering, above {MAX_WHOLE_T}: the circuit is {parts[0]}, and steps 2 to "
                   f"{steps} are identical. Compiled as {parts[1]}, "
                   f"each lowered at the epsilon of the whole circuit. The step ({t_like(step)} T-like) is "
                   + (f"cut into {n} consecutive pieces of equal T count and compiled once" if n > 1 else
                      "compiled whole and once") + ". Step 1 differs from it in "
                   f"the angles of {changed} rz gates and lowers to {first} T-like. It is counted as one of the "
                   f"copies and not compiled. Clifford frame applied at each cut and not counted")
        else:
            n = math.ceil(n_whole / PIECE_T)
            pieces = split_equal_t(whole, n)
            how = (f"{n_whole} T-like after lowering, above {MAX_WHOLE_T}: cut into {n} consecutive pieces of equal "
                   f"T count; Clifford frame applied at each cut and not counted")
        compiled = compile_all(src, pieces, scenarios)

    fixed = QISKIT_CCX_T * toffoli + t_count     # the lowering writes each ccx as seven T gates
    per_rotation = (sum(piece["t_like"] for piece in compiled) - fixed) / n_rot if n_rot else 0.0
    plan = {"epsilon": epsilon, "how": how, "counts": extra}
    results = {
        "schema_version": "1.0",
        "claim_id": instance["claim_id"],
        "reproduction_id": instance["reproduction_id"],
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "producer": {"entrypoint": "reproduce.py"},
        "tooling": {
            "python": platform.python_version(),
            "packages": {name: metadata.version(name) for name in PINNED},
            "built_from_source": {
                "tool": "ionq-qldpc-compiler",
                "tool_version": f"git {COMPILER_COMMIT[:7]}",
                "repository": COMPILER_URL,
                "commit": COMPILER_COMMIT,
            },
        },
        "inputs": {
            "kind": "openqasm_circuit",
            "file": path.name,
            "sha256": digest,
            "source_repository": instance["source_repository"],
            "source_path": instance["source_path"],
            "parameters": instance["parameters"],
        },
        "logical": {
            "walk_steps": steps,
            "num_qubits": n_qubits,
            "t_count": t_count,
            "rotation_count": n_rot,
            "rotation_depth": rotation_depth(n_qubits, ops),
            "ccz_count": toffoli,
            "ccix_count": 0,
            "measurement_count": count(ops, "measure"),
            "toffoli_count": toffoli,
        },
        "derived": {
            "hard_operations": hard_operations(toffoli, t_count, n_rot, eps_syn),
            "hard_operations_convention": (
                "4 T per Toffoli (AND gate) + explicit T gates + (1.15 log2(1/eps_rot) + 9.2) T per rotation, "
                "eps_rot = sqrt(eps_syn / rotation_count), applied to this script's gate counts"),
            "eps_syn": eps_syn,
        },
        "physical": [physical(spec, n_qubits, per_rotation, plan, compiled) for spec in scenarios],
    }
    (HERE / "results.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(results["logical"], indent=2))
    for item in results["physical"]:
        counts = item["tool_counts"]
        print(item["scenario_id"], counts["t_like"], counts["depth"], counts["makespan_cycles"], item["runtime_seconds"])


if __name__ == "__main__":
    main()
