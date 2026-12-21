"""Bicycle-architecture reproduction of one explicit circuit, with IBM's public compiler.

Copied unchanged into every claims/<slug>/reproductions/<id>/ as reproduce.py. It reads only
the files beside it, because `qacclaims execute` runs a reproduction in a temporary copy of
its own directory:

    circuit.qasm     the circuit, byte for byte the file named in instance.json
    instance.json    claim and reproduction ids, the circuit's sha256, walk steps, eps_syn
    scenarios.json   the physical scenarios (see qac/bicycle_scenarios.py in the source repository)

It writes results.json. The architecture is the bicycle architecture of Yoder et al., "Tour de
gross", arXiv:2506.03094. Three programs do the work, and none of them is ours:

    Qiskit                 reads the OpenQASM file, writes every Toffoli as seven T gates and
                           moves the Clifford gates to the end of the circuit (the Litinski
                           transformation). What is left is a list of Pauli rotations
    bicycle_compiler       compiles each rotation to the instructions of the architecture,
                           with rotations of other angles synthesized by its built-in gridsynth
    bicycle_numerics       adds up the duration and the logical error of the instructions
                           with the presets of the paper's Table 2

The two binaries are built from https://github.com/qiskit-community/bicycle-architecture-compiler
at the commit named below (`cargo build --release --locked`) and must be on PATH. If the
environment variable BICYCLE_TABLES names a directory that holds `table_gross` and
`table_two-gross` (written by `bicycle_compiler <code> generate <file>`), the Clifford tables
are read from there. Otherwise the compiler rebuilds its table on every call.

The tool counts timesteps and does not count physical qubits. This script applies the paper's
Eq. (25) and Table 1 for the qubits, and the duration of a timestep from scenarios.json for the
seconds. Both are marked in the output.

The circuit must be a gate list with measurements and no classical control. Qiskit's
transformation refuses a classically controlled gate, and the compiler's input has two
operations, a Pauli rotation and a Pauli measurement, each in a fixed basis. A circuit that
erases an ancilla by measurement and feed-forward (Chs. 3 and 8) is thus run in its unitary
variant, and instance.json then names the record's circuit and the ratio of the two folds.

The code is imposed, so the failure probability the tool adds up can come out above the
scenario's budget. Such a scenario is kept in the output with that probability, and its
`synthesis` text says that it is above the budget.
"""

from __future__ import annotations

import csv
import hashlib
import io
import json
import math
import os
import platform
import shutil
import subprocess
from datetime import datetime, timezone
from importlib import metadata
from pathlib import Path

HERE = Path(__file__).resolve().parent
T_PER_AND = 4                        # the source's fold: a Toffoli is an AND gate into a fresh ancilla
                                     # at 4 T (ruling of 2026-12-20). A tool sees no erasure by measurement
                                     # in a Toffoli of the file, so every Toffoli is folded at 4 T
QISKIT_CCX_T = 7                     # T gates of Qiskit's own decomposition of a ccx, checked below
RUS_SLOPE, RUS_OFFSET = 1.15, 9.2    # the source's repeat-until-success fit, T per rotation
COMPILER_URL = "https://github.com/qiskit-community/bicycle-architecture-compiler"
COMPILER_COMMIT = "ad97e823fc4077a9ee3d5fe57cabc25b6d9201d6"
COMPILER_VERSION = "0.3.0"
PINNED = ("qiskit", "qiskit-qasm3-import")
_PAULI = {(True, True): "Y", (True, False): "Z", (False, True): "X", (False, False): "I"}
_COUNTED = ("t_injs", "automorphisms", "measurements", "joint_measurements", "idles")


# ------------------------------------------------------------------ pure arithmetic

def modules(n_qubits: int, per_module: int) -> int:
    """Modules that hold `n_qubits` logical qubits (arXiv:2506.03094 Sec. 3.1)."""
    return math.ceil(n_qubits / per_module)


def physical_qubits(n_modules: int, module: dict, factory: dict) -> tuple[int, int]:
    """(compute, factory) physical qubits: arXiv:2506.03094 Eq. (25), q = M (c + u + a) - a + a' + f.

    The modules with their processing units and the adapters between them are counted as
    compute, the T factory and its adapter as factory.
    """
    compute = n_modules * (module["code"] + module["lpu"] + module["adapter"]) - module["adapter"]
    return compute, factory["qubits"] + factory["adapter"]


def rotation_kind(angle: float) -> str:
    """"t" for an odd multiple of pi/4, "clifford" for an even one, else "synthesized"."""
    k = angle / (math.pi / 4)
    if abs(k - round(k)) < 1e-9:
        return "t" if round(k) % 2 else "clifford"
    return "synthesized"


def hard_operations(toffoli: int, t_count: int, n_rot: int, eps_syn: float) -> int:
    """The source's fold of a circuit into T gates (estimates/common.py), rounded."""
    per_rotation = RUS_SLOPE * math.log2(1.0 / math.sqrt(eps_syn / n_rot)) + RUS_OFFSET if n_rot else 0.0
    return round(T_PER_AND * toffoli + t_count + n_rot * per_rotation)


def rotation_depth(n_qubits: int, ops: list) -> int:
    """Layers that hold a rotation, with the layering rule of the QDK's logical counter.
    `ops` are (gate name, qubit indices) pairs."""
    layer = [0] * n_qubits
    with_rotation: set[int] = set()
    for name, qubits in ops:
        if name in ("t", "tdg"):
            layer[qubits[0]] += 1
        elif name == "rz":
            with_rotation.add(layer[qubits[0]])
            layer[qubits[0]] += 1
        elif name == "ccx":
            top = max(layer[q] for q in qubits) + 1
            for q in qubits:
                layer[q] = top
        elif name in ("cx", "cy", "cz", "swap"):
            top = max(layer[q] for q in qubits)
            for q in qubits:
                layer[q] = top
    return len(with_rotation)


# ------------------------------------------------------------------ Qiskit

def load(text: str):
    from qiskit import qasm2, qasm3
    if text.lstrip().startswith("OPENQASM 3"):
        return qasm3.loads(text)
    return qasm2.loads(text, custom_instructions=qasm2.LEGACY_CUSTOM_INSTRUCTIONS)


def pauli_rotations(circuit):
    """The circuit as Pauli rotations and Pauli measurements, with no Clifford gate left.

    Optimization level 0 keeps the circuit as written: the translation of a Toffoli is the
    textbook one with seven T gates. The Clifford that the transformation leaves at the end of
    the circuit is dropped, since it changes the basis of the final readout and no rotation.
    """
    from qiskit import transpile
    from qiskit.quantum_info import get_clifford_gate_names
    from qiskit.transpiler.passes import LitinskiTransformation
    basis = ["rz", "t", "tdg"] + get_clifford_gate_names()
    flat = transpile(circuit, basis_gates=basis, optimization_level=0)
    return flat, LitinskiTransformation(fix_clifford=False, use_ppr=True)(flat)


def write_lines(pbc, path: Path) -> dict:
    """Write `pbc` in the compiler's line format. Returns how many rotations of each kind."""
    index = {qubit: i for i, qubit in enumerate(pbc.qubits)}
    kinds = {"t": 0, "clifford": 0, "synthesized": 0, "measurement": 0}
    with path.open("w", encoding="utf-8") as out:
        for inst in pbc.data:
            basis = ["I"] * pbc.num_qubits
            if inst.name == "pauli_product_rotation":
                pauli = inst.operation.pauli()
                for qubit, z, x in zip(inst.qubits, pauli.z, pauli.x):
                    basis[index[qubit]] = _PAULI[(bool(z), bool(x))]
                angle = float(inst.operation.params[0])
                kinds[rotation_kind(angle)] += 1
                line = {"Rotation": {"basis": basis, "angle": repr(angle)}}
            elif inst.name == "pauli_product_measurement":
                z_bits, x_bits, phase = inst.operation._to_pauli_data()
                for qubit, z, x in zip(inst.qubits, z_bits, x_bits):
                    basis[index[qubit]] = _PAULI[(bool(z), bool(x))]
                kinds["measurement"] += 1
                line = {"Measurement": {"basis": basis, "flip_result": bool(phase == 2)}}
            else:
                raise SystemExit(f"not a Pauli-based instruction: {inst.name}")
            out.write(json.dumps(line, separators=(",", ":")) + "\n")
    return kinds


# ------------------------------------------------------------------ the compiler

def binary(name: str) -> str:
    found = shutil.which(name)
    if not found:
        raise SystemExit(f"{name} is not on PATH: build it from {COMPILER_URL} at {COMPILER_COMMIT[:12]}")
    return found


def tool_version() -> str:
    seen = set()
    for name in ("bicycle_compiler", "bicycle_numerics"):
        out = subprocess.run([binary(name), "--version"], capture_output=True, text=True, check=True).stdout
        seen.add(out.split()[-1])
    if seen != {COMPILER_VERSION}:
        raise SystemExit(f"the binaries report version {sorted(seen)}, this script is pinned to {COMPILER_VERSION}")
    return COMPILER_VERSION


def compile_and_add(lines: Path, n_qubits: int, spec: dict, accuracy: str) -> dict:
    """One run of bicycle_compiler piped into bicycle_numerics: totals over the whole circuit."""
    command = [binary("bicycle_compiler"), spec["code"], "--accuracy", accuracy]
    tables = os.environ.get("BICYCLE_TABLES")
    if tables and (Path(tables) / f"table_{spec['code']}").exists():
        command += ["--measurement-table", str(Path(tables) / f"table_{spec['code']}")]
    quiet = dict(os.environ, RUST_LOG="error")
    with lines.open("rb") as source:
        compiler = subprocess.Popen(command, stdin=source, stdout=subprocess.PIPE, env=quiet)
        numerics = subprocess.Popen([binary("bicycle_numerics"), str(n_qubits), spec["model"]],
                                    stdin=compiler.stdout, stdout=subprocess.PIPE, env=quiet)
        compiler.stdout.close()
        totals = dict.fromkeys(_COUNTED, 0)
        rows, last = 0, None
        for row in csv.DictReader(io.TextIOWrapper(numerics.stdout, encoding="utf-8")):
            rows += 1
            for key in _COUNTED:
                totals[key] += int(row[key])
            last = row
        if compiler.wait() != 0 or numerics.wait() != 0:
            raise SystemExit(f"{spec['id']}: the compiler or the numerics exited with an error")
    if last is None:
        raise SystemExit(f"{spec['id']}: the numerics wrote no row")
    return {"rows": rows, "timesteps": int(last["end_time"]), "total_error": float(last["total_error"]),
            "module_qubits": int(last["qubits"]), **totals}


def physical(n_qubits: int, kinds: dict, n_rot: int, eps_syn: float, lines: Path, spec: dict) -> dict:
    accuracy = f"{eps_syn / n_rot:.3e}" if n_rot else "1e-9"
    run = compile_and_add(lines, n_qubits, spec, accuracy)
    if run["rows"] != sum(kinds.values()):
        raise SystemExit(f"{spec['id']}: {run['rows']} rows for {sum(kinds.values())} Pauli instructions")
    if run["total_error"] > 1:
        raise SystemExit(f"{spec['id']}: the tool's sum of failure rates is {run['total_error']:.3g}, "
                         f"which is no probability")
    met = run["total_error"] <= spec["max_error"]
    n_modules = modules(n_qubits, spec["data_qubits_per_module"])
    if run["module_qubits"] != n_modules * spec["data_qubits_per_module"]:
        raise SystemExit(f"{spec['id']}: the tool laid out {run['module_qubits']} qubits, expected {n_modules} modules")
    compute, factory = physical_qubits(n_modules, spec["module"], spec["factory"])
    per_rotation = (run["t_injs"] - kinds["t"]) / kinds["synthesized"] if kinds["synthesized"] else 0.0
    cycle_ns = spec["timestep_ns"] * spec["timesteps_per_cycle"]
    return {
        "scenario_id": spec["id"],
        "architecture": {
            "physical_error_rate": spec["p_phys"],
            "gate_time_ns": spec["timestep_ns"],
            "measurement_time_ns": spec["timestep_ns"],
            "platform": spec["platform"],
        },
        "code": {
            "family": "bivariate_bicycle",
            "distance": spec["distance"],
            "distance_source": "imposed",
            "cycle_time_ns": cycle_ns,
            "parameters": f"{spec['code']} {spec['code_parameters']}",
        },
        "factories": f"1×T ({spec['factory']['kind']})",
        "synthesis": (
            f"Pauli-based computation after the Litinski transformation: {kinds['t']} rotations by pi/4 and "
            f"{kinds['synthesized']} rotations synthesized by gridsynth to {accuracy} each, "
            f"{run['t_injs']} T injections in all; {n_modules} modules in a line; "
            f"{run['timesteps']} timesteps at {spec['timestep_ns']:g} ns (assumed); "
            f"physical qubits from arXiv:2506.03094 Eq. (25) and Table 1"
            + ("" if met else ". The failure probability of the shot is above the budget")),
        "physical_qubits": compute + factory,
        "compute_qubits": compute,
        "factory_qubits": factory,
        "memory_qubits": 0,
        "runtime_seconds": round(run["timesteps"] * spec["timestep_ns"] * 1e-9, 9),
        "error_budget": spec["max_error"],
        "achieved_error": run["total_error"],
        "logical_qubits": run["module_qubits"],
        "t_states_per_rotation": round(per_rotation),
        "tool_counts": {
            "modules": n_modules,
            "timesteps": run["timesteps"],
            "t_injections": run["t_injs"],
            "in_module_measurements": run["measurements"],
            "inter_module_measurements": run["joint_measurements"],
            "automorphisms": run["automorphisms"],
            "idles": run["idles"],
        },
    }


def main() -> None:
    instance = json.loads((HERE / "instance.json").read_text(encoding="utf-8"))
    scenarios = json.loads((HERE / "scenarios.json").read_text(encoding="utf-8"))
    path = HERE / instance["circuit_file"]
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if digest != instance["circuit_sha256"]:
        raise SystemExit(f"{path.name} does not match the sha256 in instance.json")
    eps_syn = float(instance["eps_syn"])

    circuit = load(path.read_text(encoding="utf-8"))
    ops = circuit.count_ops()
    toffoli, t_count, n_rot = int(ops.get("ccx", 0)), int(ops.get("t", 0) + ops.get("tdg", 0)), int(ops.get("rz", 0))
    index = {qubit: i for i, qubit in enumerate(circuit.qubits)}
    gates = [(inst.operation.name, tuple(index[q] for q in inst.qubits)) for inst in circuit.data]
    flat, pbc = pauli_rotations(circuit)
    lines = HERE / "circuit.pbc.jsonl"
    try:
        kinds = write_lines(pbc, lines)
        if kinds["clifford"] or kinds["t"] != QISKIT_CCX_T * toffoli + t_count:
            raise SystemExit(f"unexpected rotations after the transformation: {kinds}")
        version = tool_version()
        scenario_results = [physical(circuit.num_qubits, kinds, n_rot, eps_syn, lines, spec) for spec in scenarios]
    finally:
        lines.unlink(missing_ok=True)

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
                "tool": "bicycle-architecture-compiler",
                "tool_version": version,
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
            "walk_steps": int(instance["walk_steps"]),
            "num_qubits": int(circuit.num_qubits),
            "t_count": t_count,
            "rotation_count": n_rot,
            "rotation_depth": rotation_depth(circuit.num_qubits, gates),
            "ccz_count": toffoli,
            "ccix_count": 0,
            "measurement_count": int(ops.get("measure", 0)),
            "toffoli_count": toffoli,
        },
        "derived": {
            "hard_operations": hard_operations(toffoli, t_count, n_rot, eps_syn),
            "hard_operations_convention": (
                "4 T per Toffoli (AND gate) + explicit T gates + (1.15 log2(1/eps_rot) + 9.2) T per rotation, "
                "eps_rot = sqrt(eps_syn / rotation_count), applied to Qiskit's gate counts"),
            "eps_syn": eps_syn,
        },
        "physical": scenario_results,
    }
    (HERE / "results.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(results["logical"], indent=2))
    for item in results["physical"]:
        print(item["scenario_id"], item["physical_qubits"], item["runtime_seconds"],
              item["achieved_error"], item["tool_counts"]["timesteps"])


if __name__ == "__main__":
    main()
