"""Published cost tables applied to one explicit circuit. No estimator is run.

Copied unchanged into every claims/<slug>/reproductions/<id>/ as reproduce.py. It reads only
the files beside it and needs only the Python standard library:

    circuit.qasm     the circuit, byte for byte the file named in instance.json
    instance.json    claim and reproduction ids, the circuit's sha256, walk steps, eps_syn
    scenarios.json   the cost tables (see qac/table_scenarios.py in the source repository)

It writes results.json. Some architectures are published as a paper with tables and without a
tool that takes a circuit. For those, this script counts the gates of the circuit, folds them
into T gates with the source's rule, and applies the numbers of the paper: the physical qubits
of a machine the paper tabulates, the time per T gate that the paper finds for its own compiled
circuits on that machine, and the error rates of its blocks and factories. Every number of a
paper is in scenarios.json with the table it comes from. What the paper does not state, and
this script adds, is marked "added" in the scenario and repeated in the output.
"""

from __future__ import annotations

import hashlib
import json
import math
import platform
import re
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
T_PER_TOFFOLI = 7                    # the source's convention for a Toffoli
RUS_SLOPE, RUS_OFFSET = 1.15, 9.2    # the source's repeat-until-success fit, T per rotation
ONE_QUBIT = ("x", "y", "z", "h", "s", "sdg", "t", "tdg")

_DECL = re.compile(r"^(qubit|bit)(?:\[(\d+)\])?\s+([A-Za-z_]\w*)$")
_GATE = re.compile(r"^([a-z]+)\s*(?:\(([^)]*)\))?\s+(.+)$")
_MEASURE = re.compile(r"^(?:[A-Za-z_]\w*(?:\[\d+\])?\s*=\s*)?measure\s+(.+)$")
_OPERAND = re.compile(r"^([A-Za-z_]\w*)(?:\[(\d+)\])?$")
_ARITY = {**{g: 1 for g in ONE_QUBIT}, "rz": 1, "cx": 2, "cz": 2, "swap": 2, "ccx": 3}


# ------------------------------------------------------------------ the circuit file

def parse(text: str) -> tuple[int, list[tuple[str, tuple[int, ...]]]]:
    """(declared qubits, [(gate, flat qubit indices)]) of an OpenQASM 3 file in the circuits'
    gate set. Anything else raises."""
    registers: dict[str, tuple[int, int]] = {}
    n_qubits = 0
    ops: list[tuple[str, tuple[int, ...]]] = []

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
                ops.append(("measure", (flat(meas.group(1)),)))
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
            ops.append((name, qubits))
    if n_qubits == 0:
        raise ValueError("no qubit declaration found")
    return n_qubits, ops


def rotation_depth(n_qubits: int, ops: list) -> int:
    """Layers that hold a rotation, with the layering rule of the QDK's logical counter. No tool
    is run here, so this one figure is counted by the script."""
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
        elif name in ("cx", "cz", "swap"):
            top = max(layer[q] for q in qubits)
            for q in qubits:
                layer[q] = top
    return len(with_rotation)


def t_per_rotation(n_rot: int, eps_syn: float) -> float:
    """The source's expected T gates per rotation (estimates/common.py)."""
    return RUS_SLOPE * math.log2(1.0 / math.sqrt(eps_syn / n_rot)) + RUS_OFFSET if n_rot else 0.0


def count(ops: list, name: str) -> int:
    return sum(1 for op in ops if op[0] == name)


# ------------------------------------------------------------------ the cost tables

def walking_cat(n_qubits: int, n_t: int, spec: dict) -> dict:
    """One tabulated machine of the walking cat architecture (arXiv:2604.19481) on `n_t` T gates.

    Qubits: the row of the paper's Table 5 for this machine. Time: the syndrome extraction
    cycles (SEC) per T gate of the paper's own compiled circuit on the same machine (Table 29),
    times the T gates, times the duration of an SEC. Failure: our sum of the published rates,
    since the paper states none for an algorithm. One term per pair of T gates for the factory
    output, one per SEC and per block for the memory, one per logical measurement.
    """
    if n_qubits > spec["logical_qubits"]:
        raise SystemExit(f"{spec['id']}: {n_qubits} qubits do not fit the {spec['logical_qubits']} of {spec['configuration']}")
    parts = spec["qubits"]
    calibration = spec["calibration"]
    sec = math.ceil(n_t * calibration["sec"] / calibration["t_gates"])
    sec_ns = spec["sec_poc"] * spec["poc_ns"]
    factory = math.ceil(n_t / 2) * spec["pair_error"]
    memory = sec * (spec["memory_blocks"] * spec["memory_error_per_sec"]
                    + spec["factories"] * spec["factory_block_error_per_sec"])
    measurements = spec["measurements_per_t"] * n_t * spec["measurement_error"]
    return {
        "physical_qubits": sum(parts.values()),
        "factory_qubits": parts["magic"],
        "runtime_seconds": round(sec * sec_ns * 1e-9, 6),
        "achieved_error": factory + memory + measurements,
        "cycle_time_ns": sec_ns,
        "factories": f"{spec['factories']}×T pairs (CH2)",
        "counts": {"syndrome_extraction_cycles": sec, "memory_blocks": spec["memory_blocks"],
                   "error_from_factories": factory, "error_from_memory": memory,
                   "error_from_measurements": measurements},
        "how": (f"{spec['configuration']} of arXiv:2604.19481 Table 5; {calibration['sec'] / calibration['t_gates']:.2f} "
                f"syndrome extraction cycles per T gate, the rate of the paper's compiled circuit on this machine (Table 29); "
                f"failure probability summed by this script from the paper's rates"),
    }


MODELS = {"walking_cat": walking_cat}


def physical(n_qubits: int, n_t: int, per_rotation: float, spec: dict) -> dict:
    out = MODELS[spec["model"]](n_qubits, n_t, spec)
    met = out["achieved_error"] <= spec["max_error"]
    return {
        "scenario_id": spec["id"],
        "architecture": {
            "physical_error_rate": spec["p_phys"],
            "gate_time_ns": spec["gate_time_ns"],
            "measurement_time_ns": spec["measurement_time_ns"],
            "platform": spec["platform"],
        },
        "code": {
            "family": spec["code_family"],
            "distance": spec["distance"],
            "distance_source": "imposed",
            "cycle_time_ns": out["cycle_time_ns"],
            "parameters": spec["code_parameters"],
        },
        "factories": out["factories"],
        "synthesis": (f"cost table, no compilation: {n_t} T gates from the source's fold of the circuit; {out['how']}"
                      + ("" if met else "; the failure estimate is above the budget")),
        "physical_qubits": out["physical_qubits"],
        "compute_qubits": out["physical_qubits"] - out["factory_qubits"],
        "factory_qubits": out["factory_qubits"],
        "memory_qubits": 0,
        "runtime_seconds": out["runtime_seconds"],
        "error_budget": spec["max_error"],
        "achieved_error": out["achieved_error"],
        "logical_qubits": spec["logical_qubits"],
        "t_states_per_rotation": round(per_rotation),
        "tool_counts": out["counts"],
    }


def main() -> None:
    instance = json.loads((HERE / "instance.json").read_text(encoding="utf-8"))
    scenarios = json.loads((HERE / "scenarios.json").read_text(encoding="utf-8"))
    circuit = HERE / instance["circuit_file"]
    digest = hashlib.sha256(circuit.read_bytes()).hexdigest()
    if digest != instance["circuit_sha256"]:
        raise SystemExit(f"{circuit.name} does not match the sha256 in instance.json")
    n_qubits, ops = parse(circuit.read_text(encoding="utf-8"))
    eps_syn = float(instance["eps_syn"])
    toffoli, t_count, n_rot = count(ops, "ccx"), count(ops, "t") + count(ops, "tdg"), count(ops, "rz")
    per_rotation = t_per_rotation(n_rot, eps_syn)
    n_t = round(T_PER_TOFFOLI * toffoli + t_count + n_rot * per_rotation)

    results = {
        "schema_version": "1.0",
        "claim_id": instance["claim_id"],
        "reproduction_id": instance["reproduction_id"],
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "producer": {"entrypoint": "reproduce.py"},
        "tooling": {
            "python": platform.python_version(),
            "packages": {},
            "published_tables": sorted({source for spec in scenarios for source in spec["sources"]}),
        },
        "inputs": {
            "kind": "openqasm_circuit",
            "file": circuit.name,
            "sha256": digest,
            "source_repository": instance["source_repository"],
            "source_path": instance["source_path"],
            "parameters": instance["parameters"],
        },
        "logical": {
            "walk_steps": int(instance["walk_steps"]),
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
            "hard_operations": n_t,
            "hard_operations_convention": (
                "7 T per Toffoli + explicit T gates + (1.15 log2(1/eps_rot) + 9.2) T per rotation, "
                "eps_rot = sqrt(eps_syn / rotation_count), applied to this script's gate counts"),
            "eps_syn": eps_syn,
        },
        "physical": [physical(n_qubits, n_t, per_rotation, spec) for spec in scenarios],
    }
    (HERE / "results.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(results["logical"], indent=2))
    for item in results["physical"]:
        print(item["scenario_id"], item["physical_qubits"], item["runtime_seconds"], item["achieved_error"])


if __name__ == "__main__":
    main()
