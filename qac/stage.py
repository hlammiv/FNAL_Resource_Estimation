"""Lay out the inputs of one reproduction directory.

    python -m qac.stage <slug> <reproduction id>

Writes into qac/claims/<slug>/reproductions/<reproduction id>/ and nowhere else:
    circuit.qasm     the circuit this reproduction runs
    instance.json    what reproduce.py needs to know about it
    scenarios.json   the scenario table of the tool
    reproduce.py     byte copy of qac/reproduce_<tool>.py

It leaves results.json, run.json and requirements.lock.txt alone, and it writes no file of the
record outside that directory. `python -m qac.build_records` calls the same function for every
reproduction of a record. The command is for a record whose circuit has two variants, after the
tool's `CIRCUIT_VARIANT` or its script has changed, and for the QLX reproduction of every
record, whose directories all hold the script of today. It refuses any other pair.

Which script. A reproduction that has been run keeps the script it was run with. run.json pins
that script by checksum, so `python -m qac.build_records` leaves a reproduce.py alone when the
run.json beside it names its checksum. Thus a change to qac/reproduce_<tool>.py does not reach
a record that already has results. The command above always writes the current script. After
it, or after run.json is deleted, the reproduction has to be run again with
`python -m qac.registry execute --write`.

Which circuit. A circuit of Chs. 2, 3, 4, 5 and 8 has a measured and a unitary variant
(qac/instances.py). A reproduction gets the one its tool names in `CIRCUIT_VARIANT` of its
scenario module: "measured", the record's circuit, or "unitary". The other circuits have one
file and every reproduction gets it.

For a circuit with two variants instance.json also holds
    variant                           "measured" or "unitary"
    parameters.circuit_variant        the name of the file's variant in its circuit directory
    assembly                          for an assembled circuit: the manifest, the assembly, one
                                      sentence on its relation to the directory's headline circuit,
                                      and where the steps begin and end in circuit.qasm. For the
                                      unitary Ch. 5 file, which is committed whole: one sentence
                                      and where its steps begin and end
    record_circuit                    for a unitary run: checksum and source of the record's circuit
    fold_over_record_circuit          for a unitary run: T gates of this file over T gates of the
                                      record's circuit, both folded from counts.json
"""

from __future__ import annotations

import hashlib
import json
import shutil
import sys
from pathlib import Path

from . import instances as I
from .registry import CLAIMS

HERE = Path(__file__).resolve().parent
# Reproductions that the command restages in every record, also one with a single circuit file.
# The QLX script corrects a defect of the tool (see qac/reproduce_qlx.py), so no record keeps an
# earlier one.
RESTAGED_IN_EVERY_RECORD = ("qlx-2026-12",)


def staged_variant(inst: I.Instance, repro: dict) -> str:
    """The variant of the circuit a reproduction is given."""
    if not I.has_unitary_variant(inst):
        return "measured"
    variant = repro["variant"]
    if variant not in I.VARIANTS:
        raise SystemExit(f"{repro['id']}: CIRCUIT_VARIANT is {variant!r}, expected one of {I.VARIANTS}")
    return variant


def staged_instance(inst: I.Instance, repro: dict) -> dict:
    """The content of instance.json."""
    variant = staged_variant(inst, repro)
    instance = {
        "claim_id": inst.slug,
        "reproduction_id": repro["id"],
        "circuit_file": "circuit.qasm",
        "circuit_sha256": I.circuit_sha256(inst, variant),
        "source_repository": I.REPO_URL,
        "source_path": I.source_path(inst, variant),
        "walk_steps": inst.walk_steps,
        "walk_steps_meaning": inst.walk_steps_meaning,
        "eps_syn": I.eps_syn(inst),
        "parameters": inst.parameters,
    }
    if not I.has_unitary_variant(inst):
        return instance
    instance["parameters"] = {**inst.parameters, "circuit_variant": I.variant_name(inst, variant)}
    instance["variant"] = variant
    if inst.assembly is not None:
        entry = I.manifest_entry(inst, variant)
        spec = entry["full_circuits"][inst.assembly[1]]
        if spec["prologue"]:
            # The reproduction scripts read steps from the first line after the header.
            raise ValueError(f"{inst.slug}: the {inst.assembly[1]} assembly has a prologue, which no script reads")
        instance["assembly"] = {
            "manifest": inst.assembly[0], "name": inst.assembly[1],
            "statement": I.assembly_statement(inst, variant),
            # The lines of circuit.qasm, in order. Every line after the header is one gate, one
            # measurement or one `if`. Step 1 differs from the other steps in the angles of
            # `first_step_changed_lines` of its rz lines and in nothing else.
            "header_lines": 3 + bool(entry["classical_bits"]),
            "steps": entry["repetitions"],
            "lines_per_step": entry["unit_gates"],
            "first_step_changed_lines": len(spec["first_step_replace"]),
            "epilogue_lines": len(spec["epilogue"]),
        }
    elif variant == "unitary" and inst.unitary_layout is not None:
        steps, per, changed, tail = inst.unitary_layout
        instance["assembly"] = {
            "statement": I.layout_statement(inst),
            "header_lines": 3, "steps": steps, "lines_per_step": per,
            "first_step_changed_lines": changed, "epilogue_lines": tail,
        }
    if variant == "unitary":
        instance["record_circuit"] = {
            "variant": "measured",
            "circuit_variant": I.variant_name(inst),
            "circuit_sha256": I.circuit_sha256(inst),
            "source_path": I.source_path(inst),
        }
        instance["fold_over_record_circuit"] = float(f"{I.unitary_over_measured(inst):.6g}")
        instance["fold_locator"] = (f"{inst.counts_json}, {'/'.join(inst.unitary_counts_path)} over "
                                    f"{'/'.join(inst.counts_path)}, each folded as estimates/common.py does")
    return instance


def run_pins_script(dest: Path) -> bool:
    """True if run.json in `dest` names the checksum of the reproduce.py beside it."""
    run, script = dest / "run.json", dest / "reproduce.py"
    if not (run.exists() and script.exists()):
        return False
    pinned = json.loads(run.read_text(encoding="utf-8")).get("entrypoint_sha256")
    return pinned == hashlib.sha256(script.read_bytes()).hexdigest()


def stage_reproduction(inst: I.Instance, dest: Path, repro: dict, keep_run_script: bool = True) -> None:
    """Everything reproduce.py reads, beside it. Outputs of a run are left alone.

    With `keep_run_script` a reproduce.py that run.json pins is left alone: it is the script
    the results beside it were made with.
    """
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "circuit.qasm").write_bytes(I.circuit_bytes(inst, staged_variant(inst, repro)))
    if not (keep_run_script and run_pins_script(dest)):
        shutil.copyfile(HERE / repro["script"], dest / "reproduce.py")
    (dest / "instance.json").write_text(json.dumps(staged_instance(inst, repro), indent=2) + "\n", encoding="utf-8")
    (dest / "scenarios.json").write_text(json.dumps(list(repro["scenarios"]), indent=2) + "\n", encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    from .build_records import REPRODUCTIONS
    args = sys.argv[1:] if argv is None else argv
    by_id = {r["id"]: r for r in REPRODUCTIONS}
    if len(args) != 2 or args[0] not in I.BY_SLUG or args[1] not in by_id:
        raise SystemExit(f"usage: python -m qac.stage <slug> <reproduction id>\n"
                         f"slugs: {', '.join(I.BY_SLUG)}\nreproduction ids: {', '.join(by_id)}")
    inst = I.BY_SLUG[args[0]]
    if not I.has_unitary_variant(inst) and args[1] not in RESTAGED_IN_EVERY_RECORD:
        raise SystemExit(f"{inst.slug} has one circuit file, so {args[1]} has no choice to restage. "
                         "Its inputs are written by python -m qac.build_records only")
    stage_reproduction(inst, CLAIMS / args[0] / "reproductions" / args[1], by_id[args[1]], keep_run_script=False)
    print(f"{args[0]}/reproductions/{args[1]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
