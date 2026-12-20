"""QDK reproduction of one explicit circuit: logical counts and physical scenarios.

Copied unchanged into every claims/<slug>/reproductions/<id>/ as reproduce.py. It reads only
the files beside it and needs only the `qdk` package, because `qacclaims execute` runs a
reproduction in a temporary copy of its own directory:

    circuit.qasm     the circuit, byte for byte the file named in instance.json
    instance.json    claim and reproduction ids, the circuit's sha256, walk steps, eps_syn
    scenarios.json   the physical scenarios (see qac/scenarios.py in the source repository)

It writes results.json. The logical counts are the QDK's reading of the OpenQASM file. The
physical figures come from the QDK resource estimator (qdk.qre), one shot of the circuit.
"""

from __future__ import annotations

import hashlib
import json
import math
import platform
from datetime import datetime, timezone
from importlib import metadata
from pathlib import Path

from qdk import code
from qdk.openqasm import ProgramType, import_openqasm
from qdk.qre import PSSPC, LatticeSurgery, estimate, instruction_name
from qdk.qre import instruction_ids, property_keys
from qdk.qre.application import OpenQASMApplication
from qdk.qre.models import (GateBased, GSJ24CCXFactory, GSJ24Factory, Litinski19Factory, Majorana,
                            NeutralAtom, RoundBasedFactory, SurfaceCode, SurfaceCodeLowMove, ThreeAux)
from qdk.qsharp import logical_counts

HERE = Path(__file__).resolve().parent
T_PER_AND = 4                        # the source's fold: a Toffoli is an AND gate into a fresh ancilla
                                     # at 4 T (ruling of 2026-12-20). A tool sees no erasure by measurement
                                     # in a Toffoli of the file, so every Toffoli is folded at 4 T
RUS_SLOPE, RUS_OFFSET = 1.15, 9.2    # the source's repeat-until-success fit, T per rotation


def hard_operations(counts: dict, eps_syn: float) -> int:
    """The source's fold of a circuit into T gates, applied to the QDK's counts.

    4 T per Toffoli, the explicit T gates, and 1.15 log2(1/eps_rot) + 9.2 T per rotation with
    eps_rot = sqrt(eps_syn / N_rot). Rounded to an integer.
    """
    n_rot = counts["rotationCount"]
    per_rotation = RUS_SLOPE * math.log2(1.0 / math.sqrt(eps_syn / n_rot)) + RUS_OFFSET if n_rot else 0.0
    toffoli = counts["cczCount"] + counts["ccixCount"]
    return round(T_PER_AND * toffoli + counts["tCount"] + n_rot * per_rotation)


def architecture(spec: dict):
    """The qubit model of a scenario, with every parameter taken from scenarios.json."""
    arch = spec["architecture"]
    model = arch.get("model", "gate_based")
    if model == "gate_based":
        return GateBased(error_rate=arch["error_rate"], gate_time=arch["gate_time_ns"],
                         measurement_time=arch["measurement_time_ns"])
    if model == "neutral_atom":
        return NeutralAtom(
            rydberg_time=arch["gate_time_ns"], rydberg_error=arch["error_rate"],
            one_qubit_time=arch["one_qubit_time_ns"], one_qubit_error=arch["one_qubit_error"],
            measurement_time=arch["measurement_time_ns"], measurement_error=arch["measurement_error"],
            handoff_time=arch["handoff_time_ns"], atom_spacing=arch["atom_spacing_um"],
            data_qubit_spacing=arch["data_qubit_spacing_um"], max_velocity=arch["max_velocity_m_per_s"],
            max_acceleration=arch["max_acceleration_m_per_s2"])
    if model == "majorana":
        if arch["gate_time_ns"] != arch["measurement_time_ns"]:
            raise ValueError("the Majorana model has one time for every operation")
        return Majorana(error_rate=arch["error_rate"], time=arch["gate_time_ns"],
                        t_error_rate=arch["t_error_rate"])
    raise ValueError(f"unknown qubit model {model!r}")


CODE_VARIANTS = {
    "surface": "",
    "surface_low_move": "rotated surface code, one mobile ancilla per plaquette (SurfaceCodeLowMove)",
    "three_aux": "pairwise-measurement surface code, three auxiliary qubits (ThreeAux)",
}


def surface_code(spec: dict):
    kind = spec.get("code", "surface")
    override = spec["code_cycle_override_ns"]
    if kind == "surface":
        return SurfaceCode.q(code_cycle_override=override) if override is not None else SurfaceCode.q()
    if override is not None:
        raise ValueError(f"{spec['id']}: a cycle override is defined for the plain surface code only")
    if kind == "surface_low_move":
        return SurfaceCodeLowMove.q()
    if kind == "three_aux":
        return ThreeAux.q()
    raise ValueError(f"unknown code {kind!r}")


def isa_query(spec: dict):
    if spec["factory"] == "litinski19":
        return surface_code(spec) * Litinski19Factory.q()
    if spec["factory"] == "gsj24_ccx":
        return (surface_code(spec)
                * RoundBasedFactory.q(use_cache=False, code_query=surface_code(spec))
                * GSJ24CCXFactory.q())
    if spec["factory"] == "round_based":
        return surface_code(spec) * RoundBasedFactory.q(use_cache=False, code_query=surface_code(spec))
    if spec["factory"] == "cultivation":
        return surface_code(spec) * GSJ24Factory.q()
    raise ValueError(f"unknown factory {spec['factory']!r}")


def t_factories(entry) -> int:
    return sum(result.copies for iid, result in entry.factories.items() if iid == instruction_ids.T)


def choose(candidates: list, spec: dict):
    """The recorded estimate: fewest qubits, or the fastest within a factory limit.

    `candidates` are (entry, slow-down factor) pairs.
    """
    limit = spec["max_t_factories"]
    allowed = [c for c in candidates if limit is None or t_factories(c[0]) <= limit]
    if not allowed:
        raise SystemExit(f"{spec['id']}: no estimate with at most {limit} T factories")
    if spec["select"] == "fewest_qubits":
        return min(allowed, key=lambda c: (c[0].qubits, c[0].runtime, c[1]))
    if spec["select"] == "fastest":
        return min(allowed, key=lambda c: (c[0].runtime, c[0].qubits, c[1]))
    raise ValueError(f"unknown selection rule {spec['select']!r}")


def physical(counts, spec: dict) -> dict:
    """One scenario. `counts` is the QDK's LogicalCounts of the circuit, read once in main()."""
    arch = spec["architecture"]
    candidates = []
    for factor in spec["slow_down_factors"]:
        table = estimate(
            OpenQASMApplication(counts),
            architecture(spec),
            isa_query(spec),
            PSSPC.q(ccx_magic_states=spec["ccx_magic_states"]) * LatticeSurgery.q(slow_down_factor=factor),
            max_error=spec["max_error"],
            name=spec["id"],
        )
        candidates += [(entry, factor) for entry in table]
    if not candidates:
        raise SystemExit(f"{spec['id']}: the estimator returned no estimate")
    entry, factor = choose(candidates, spec)
    slowed = "" if factor == 1.0 else f", circuit depth stretched by a factor of {factor:g}"
    surgery = entry.source.get(instruction_ids.LATTICE_SURGERY)
    props = entry.properties
    factories = ", ".join(f"{result.copies}×{instruction_name(iid)}"
                          for iid, result in entry.factories.items()) or "none"
    magic = "CCX and T magic states" if spec["ccx_magic_states"] else "T magic states"
    design = {"litinski19": "Litinski 2019 T factories",
              "gsj24_ccx": "round-based T factory feeding GSJ24 8T->CCX factory",
              "round_based": "round-based T factories",
              "cultivation": "GSJ24 magic state cultivation"}[spec["factory"]]
    variant = CODE_VARIANTS[spec.get("code", "surface")]
    return {
        "scenario_id": spec["id"],
        "architecture": {
            "physical_error_rate": arch["error_rate"],
            "gate_time_ns": arch["gate_time_ns"],
            "measurement_time_ns": arch["measurement_time_ns"],
            "platform": arch.get("model", "gate_based"),
        },
        "code": {
            "family": "surface",
            "distance": int(surgery.transform.distance),
            "distance_source": "selected_by_tool",
            "cycle_time_ns": int(surgery.instruction.get_property(property_keys.CODE_CYCLE_TIME)),
            **({"parameters": variant} if variant else {}),
        },
        "factories": factories,
        "synthesis": f"PSSPC with {magic}; {design}; lattice surgery{slowed}",
        "physical_qubits": int(entry.qubits),
        "compute_qubits": int(props.get(property_keys.PHYSICAL_COMPUTE_QUBITS, 0)),
        "factory_qubits": int(props.get(property_keys.PHYSICAL_FACTORY_QUBITS, 0)),
        "memory_qubits": int(props.get(property_keys.PHYSICAL_MEMORY_QUBITS, 0)),
        "runtime_seconds": entry.runtime / 1e9,
        "error_budget": spec["max_error"],
        "achieved_error": float(entry.error),
        "logical_qubits": int(props[property_keys.LOGICAL_COMPUTE_QUBITS]
                              + props.get(property_keys.LOGICAL_MEMORY_QUBITS, 0)),
        "t_states_per_rotation": int(props[property_keys.NUM_TS_PER_ROTATION]),
    }


def main() -> None:
    instance = json.loads((HERE / "instance.json").read_text(encoding="utf-8"))
    scenarios = json.loads((HERE / "scenarios.json").read_text(encoding="utf-8"))
    circuit = HERE / instance["circuit_file"]
    digest = hashlib.sha256(circuit.read_bytes()).hexdigest()
    if digest != instance["circuit_sha256"]:
        raise SystemExit(f"{circuit.name} does not match the sha256 in instance.json")
    source = circuit.read_text(encoding="utf-8")

    import_openqasm(source, name="circuit", program_type=ProgramType.File)
    logical = logical_counts(code.qasm_import.circuit)
    counts = dict(logical)

    results = {
        "schema_version": "1.0",
        "claim_id": instance["claim_id"],
        "reproduction_id": instance["reproduction_id"],
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "producer": {"entrypoint": "reproduce.py"},
        "tooling": {
            "python": platform.python_version(),
            "packages": {"qdk": metadata.version("qdk")},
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
            "num_qubits": int(counts["numQubits"]),
            "t_count": int(counts["tCount"]),
            "rotation_count": int(counts["rotationCount"]),
            "rotation_depth": int(counts["rotationDepth"]),
            "ccz_count": int(counts["cczCount"]),
            "ccix_count": int(counts["ccixCount"]),
            "measurement_count": int(counts["measurementCount"]),
            "toffoli_count": int(counts["cczCount"]) + int(counts["ccixCount"]),
        },
        "derived": {
            "hard_operations": hard_operations(counts, float(instance["eps_syn"])),
            "hard_operations_convention": (
                "4 T per Toffoli (AND gate) + explicit T gates + (1.15 log2(1/eps_rot) + 9.2) T per rotation, "
                "eps_rot = sqrt(eps_syn / rotation_count), applied to the QDK's counts"),
            "eps_syn": float(instance["eps_syn"]),
        },
        "physical": [physical(logical, spec) for spec in scenarios],
    }
    (HERE / "results.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(results["logical"], indent=2))
    for item in results["physical"]:
        print(item["scenario_id"], item["physical_qubits"], item["runtime_seconds"],
              "d =", item["code"]["distance"], item["factories"])


if __name__ == "__main__":
    main()
