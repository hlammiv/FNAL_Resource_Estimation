"""Write the QAC record files for every instance in qac/instances.py.

    python -m qac.build_records                     all instances -> qac/claims/<slug>/
    python -m qac.build_records <slug>              one instance
    python -m qac.build_records --layout [<slug>]   only the inputs of the reproductions

Writes, per claim:
    claim.yaml
    estimates/reported.yaml
    estimates/reproduction-<id>.yaml           (no numbers: QAC's validator rejects them there)
    estimates/attempt-<id>.yaml                in place of the line above, for a reproduction that
                                               was run and stopped without results (see below)
    reproductions/<id>/reproduce.py            byte copy of qac/reproduce_<tool>.py
    reproductions/<id>/circuit.qasm            the circuit, byte for byte (see qac/stage.py)
    reproductions/<id>/instance.json, scenarios.json
    narrative.md

With --layout it writes the four files under reproductions/<id>/ and nothing else. That needs no
text under qac/text/, so the reproductions of a new record can be run before its sentences exist.
`python -m qac.stage <slug> <id>` does the same for one reproduction directory.

It does not write results.json, run.json or requirements.lock.txt. Those come from running
the reproduction (`python -m qac.registry execute --write`), never from this script.

Numbers come from the chapter models and the circuits' counts.json through qac/instances.py.
Sentences come from qac/text/: `common.yaml`, one `<slug>.yaml` per instance, and the
narrative template `narrative.md.in`. The generated files are never edited by hand.

What a `<slug>.yaml` may hold beside the sentences of its record. <block> is the block of a
reproduction in common.yaml: qdk, qlx, bicycle, tables or pbc.
    <block>_deviations, <block>_notes   added to the deviations and notes of one reproduction
    overrides                           dotted paths into common.yaml and the sentences that
                                        replace them in this record. A list item is named by
                                        its index or, for a deviation, by `[its aspect]`
    links                               further links of the claim
    a block name of narrative.md.in     text that replaces that block of the narrative
    <block>_attempt                     for a reproduction that stopped: `message`, the line
                                        the script stopped with, and `reason`
    <block>_headline                    another headline scenario for one reproduction
    walk_steps_phrase                   the noun of the step count in the narrative, where
                                        that of the instance is in the wrong number

A reproduction that stopped. A directory under reproductions/ without results.json is an
attempt. Its record needs `<block>_attempt` in the text, and the build stops without it. The
build writes estimates/attempt-<id>.yaml, a record of kind `attempt` that the schema proposal
adds. An attempt is not in QAC's list of reproductions, so the reproductions after it move up
by one in the placeholders. The slots [[i_qlx]], [[i_bicycle]] and [[i_tables]] hold the index
of a reproduction that has results. A text that names the slot of an attempt stops the build.

Needs PyYAML.
"""

from __future__ import annotations

import copy
import json
import re
import sys
from pathlib import Path

import yaml

from . import bicycle_scenarios as B
from . import instances as I
from . import pbc_scenarios as P
from . import qlx_scenarios as Q
from . import scenarios as S
from . import table_scenarios as T
from .registry import CLAIMS, REPRODUCTION_ID
from .stage import stage_reproduction, staged_variant

HERE = Path(__file__).resolve().parent
TEXT = HERE / "text"
SCHEMA_VERSION = "1.0"
STOCK_ASPECTS = ("logical_qubits", "toffoli_count", "t_count", "physical_qubits", "runtime_seconds", "code_distance")

# The reproductions of every record. `text` names the block of qac/text/common.yaml that holds
# the tool, scenario and deviation sentences (None: the top level). `name` is the block's name
# in the keys of a <slug>.yaml and in the index slots. QAC orders reproductions
# by id, so the PBC one is `reproductions.0` and the QDK one, which carries the findings, is
# `reproductions.1` in the placeholders. `unmapped` lists figures a reproduction does not map:
# QAC's narrative selects comparisons[aspect=...] by first match, and a logical schedule is not
# a physical run time. `variant` is the tool's choice between the measured and the unitary file
# of a circuit that has both (qac/stage.py).
# A reproduction that ran the unitary file does not map VARIANT_FIGURES either. They are counts
# and a run time of another file than the one the reported figures are for. results.json still
# holds them, and the deviations of the reproduction state them.
REPRODUCTIONS = (
    {"id": P.REPRODUCTION_ID, "script": "reproduce_pbc.py", "scenarios": P.SCENARIOS, "headline": P.HEADLINE,
     "text": "pbc", "name": "pbc", "unmapped": ("runtime_seconds",), "variant": P.CIRCUIT_VARIANT},
    {"id": REPRODUCTION_ID, "script": "reproduce_qdk.py", "scenarios": S.SCENARIOS, "headline": S.HEADLINE, "text": None,
     "name": "qdk", "variant": S.CIRCUIT_VARIANT},
    {"id": Q.REPRODUCTION_ID, "script": "reproduce_qlx.py", "scenarios": Q.SCENARIOS, "headline": Q.HEADLINE, "text": "qlx",
     "name": "qlx", "variant": Q.CIRCUIT_VARIANT},
    {"id": B.REPRODUCTION_ID, "script": "reproduce_bicycle.py", "scenarios": B.SCENARIOS, "headline": B.HEADLINE,
     "text": "bicycle", "name": "bicycle", "variant": B.CIRCUIT_VARIANT},
    {"id": T.REPRODUCTION_ID, "script": "reproduce_tables.py", "scenarios": T.SCENARIOS, "headline": T.HEADLINE,
     "text": "tables", "name": "tables", "variant": T.CIRCUIT_VARIANT},
)
assert [r["id"] for r in REPRODUCTIONS] == sorted(r["id"] for r in REPRODUCTIONS)

VARIANT_FIGURES = ("toffoli_count", "hard_operations", "runtime_seconds")

# Where each compared aspect is read from in results.json. Physical figures come from the
# headline scenario; build_figure_map fills in its index.
FIGURE_POINTERS = {
    "logical_qubits": "#/logical/num_qubits",
    "toffoli_count": "#/logical/toffoli_count",
    "t_count": "#/logical/t_count",
    "rotation_count": "#/logical/rotation_count",
    "hard_operations": "#/derived/hard_operations",
    "runtime_seconds": "#/physical/{headline}/runtime_seconds",
}


class _Dumper(yaml.SafeDumper):
    pass


def _str(dumper, data):
    style = ">" if len(data) > 90 and "\n" not in data else None
    return dumper.represent_scalar("tag:yaml.org,2002:str", data, style=style)


_Dumper.add_representer(str, _str)


def dump_yaml(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.dump(payload, Dumper=_Dumper, sort_keys=False, allow_unicode=True, width=100),
                    encoding="utf-8")


def load_text(name: str) -> dict:
    path = TEXT / name
    if not path.exists():
        raise SystemExit(f"missing {path.relative_to(HERE.parent)}: the record sentences are kept there")
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def fill(template: str, slots: dict[str, str]) -> str:
    """Replace [[name]] slots. QAC's own {{ placeholders }} pass through untouched."""
    def sub(match: re.Match) -> str:
        key = match.group(1)
        if key not in slots:
            why = ": that reproduction has no results in this record" if key.startswith("i_") else ""
            raise SystemExit(f"the text names an unknown slot [[{key}]]{why}")
        return str(slots[key]).strip()
    return re.sub(r"\[\[([a-z_]+)\]\]", sub, template)


BLOCK = re.compile(r"^\[\[\?([a-z_]+)\]\]\n(.*?)^\[\[/\1\]\]\n", re.S | re.M)
OPTIONAL = re.compile(r"^\[\[\+([a-z_]+)\]\]\n", re.M)


def block_names(template: str) -> set[str]:
    return {m.group(1) for m in BLOCK.finditer(template)} | {m.group(1) for m in OPTIONAL.finditer(template)}


def apply_blocks(template: str, text: dict) -> str:
    """Resolve the blocks of the narrative template with the sentences of one record.

    `[[?name]]` and `[[/name]]`, each on its own line, enclose a paragraph that a record may
    replace by its text of that name. `[[+name]]` on its own line stands for a paragraph that
    only a record with a text of that name has. The marker lines leave no trace.
    """
    def block(match: re.Match) -> str:
        name, default = match.groups()
        return str(text[name]).strip() + "\n" if name in text else default

    def optional(match: re.Match) -> str:
        name = match.group(1)
        return str(text[name]).strip() + "\n\n" if name in text else ""

    return OPTIONAL.sub(optional, BLOCK.sub(block, template))


_SELECT = re.compile(r"^([a-z_]+)\[(.+)\]$")


def apply_overrides(common_text: dict, overrides: dict) -> dict:
    """common.yaml with the sentences one record replaces.

    A key is a dotted path. A token of digits is an index into a list, and `name[aspect]` is
    the deviation of that aspect in the list `name`. The path must exist, so that an override
    cannot outlive the sentence it replaces.
    """
    out = copy.deepcopy(common_text)
    for path, value in overrides.items():
        steps: list = []
        for token in path.split("."):
            select = _SELECT.match(token)
            steps += [select.group(1), ("aspect", select.group(2))] if select else [token]
        node = out
        try:
            for depth, step in enumerate(steps):
                if isinstance(step, tuple):
                    key = next(k for k, item in enumerate(node) if item["aspect"] == step[1])
                else:
                    key = int(step) if isinstance(node, list) else step
                node[key]                                   # the path must exist
                if depth == len(steps) - 1:
                    node[key] = value
                else:
                    node = node[key]
        except (KeyError, IndexError, ValueError, StopIteration, TypeError):
            raise SystemExit(f"override {path!r} names nothing in common.yaml")
    return out


def completed_index(inst: I.Instance, claims: Path = CLAIMS) -> dict[str, int]:
    """Position of each reproduction that has results in QAC's list `reproductions`.

    QAC orders by the name of the estimate record, which is the order of the ids.
    """
    done = [r for r in REPRODUCTIONS if (claims / inst.slug / "reproductions" / r["id"] / "results.json").exists()]
    return {r["name"]: k for k, r in enumerate(done)}


def number_slots(inst: I.Instance) -> dict[str, str]:
    """The model's numbers as they are written inside a sentence.

    A circuit with a measured and a unitary variant adds the folds of both, their ratio and
    the reproductions that run the unitary one.
    """
    figures = I.reported_figures(inst)
    lo, hi = I.model_figures(inst)["lq"]
    hard = float(figures["hard_operations"]["value"])
    exponent = len(str(int(hard))) - 1
    superscript = str(exponent).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹"))
    slots = {
        "lq": str(hi),
        "lq_range": str(hi) if lo == hi else f"{lo} to {hi}",
        "hard_ops": f"{hard / 10 ** exponent:.1f} × 10{superscript}",
        "toffoli": f"{figures.get('toffoli_count', {'value': 0})['value']:,}",
        "rotations": f"{figures['rotation_count']['value']:,}",
        "fixed_t": f"{figures['t_count']['value']:,}",
    }
    if I.erased_toffolis(inst):
        slots.update(
            erased=f"{I.erased_toffolis(inst):,}",
            and_count=f"{figures['toffoli_count']['value'] - I.erased_toffolis(inst):,}",
            tool_fold=f"{round(I.tool_fold(inst)):,}",
            tool_ratio=f"{I.tool_fold(inst) / hard:.3g}",
        )
    if I.has_unitary_variant(inst):
        slots.update(
            hard_ops_exact=f"{round(hard):,}",
            circuit_fold=f"{round(I.circuit_fold(inst)):,}",
            unitary_fold=f"{round(I.circuit_fold(inst, 'unitary')):,}",
            unitary_ratio=f"{I.unitary_over_measured(inst):.3g}",
            unitary_toffoli=f"{I.circuit_counts(inst, 'unitary')['toffoli']:,}",
            unitary_reproductions=", ".join(r["id"] for r in REPRODUCTIONS if staged_variant(inst, r) == "unitary"),
            assembly_statement=I.assembly_statement(inst) or "",
        )
    return slots


def fill_all(node, slots: dict[str, str]):
    """`fill` on every string of a loaded text file."""
    if isinstance(node, str):
        return fill(node, slots)
    if isinstance(node, list):
        return [fill_all(item, slots) for item in node]
    if isinstance(node, dict):
        return {key: fill_all(value, slots) for key, value in node.items()}
    return node


def verdict(reported: float, reproduced: float) -> str:
    """QAC's verdict enum from the two numbers: equal, within a factor of two, or not."""
    if reported == reproduced:
        return "matches"
    if reported and 0.5 <= reproduced / reported <= 2.0:
        return "within_factor"
    return "differs"


def assumptions_as_reported(inst: I.Instance, conventions: dict) -> dict:
    """The source's stated conventions, each with a locator into this repository. `conventions`
    holds the notes of common.yaml on the conventions that need a sentence."""
    from estimates import common
    _, a, _ = I.model_result(inst)
    model = f"estimates/{inst.model_name}.py"
    return {
        "t_gate_time": {"value": float(a.t_gate_s.lo), "unit": "seconds",
                        "locator": f"{model}, Assumptions.t_gate_s"},
        "shot_overhead": {"value": float(a.shot_overhead_s.lo), "unit": "seconds",
                          "locator": f"{model}, Assumptions.shot_overhead_s"},
        "magic_state_factories": {"value": common.FACTORY_BASELINE, "unit": "count",
                                  "locator": "estimates/common.py, FACTORY_BASELINE"},
        "reaction_time": {"value": common.REACTION_TIME_S, "unit": "seconds",
                          "locator": "estimates/common.py, REACTION_TIME_S"},
        "t_gates_per_toffoli": {"value": common.T_PER_TOFFOLI["and"], "unit": "count",
                                "locator": "estimates/common.py, T_PER_TOFFOLI['and']",
                                "note": conventions["t_gates_per_toffoli"]},
        "measurement_layer_time": {"value": common.MEAS_LAYER_TIME_S, "unit": "seconds",
                                   "locator": "estimates/common.py, MEAS_LAYER_TIME_S",
                                   "note": conventions["measurement_layer_time"]},
        "synthesis_error_per_shot": {"value": I.eps_syn(inst), "unit": "dimensionless",
                                     "locator": ("estimates/common.py, EPS_SYN" if inst.eps_syn_key is None else
                                                 f"{model}, model(Assumptions(), '2028').intermediates['{inst.eps_syn_key}']")},
        "rotation_synthesis": {"value": "repeat-until-success, 1.15 log2(1/eps_rot) + 9.2 T gates per rotation, "
                                        "eps_rot = sqrt(eps_syn / N_rot)",
                               "locator": "estimates/common.py, t_per_rotation and eps_rot_for"},
        "logical_faults_per_shot": {"value": S.FNAL_FAULTS_PER_SHOT, "unit": "dimensionless",
                                    "locator": "README.md, Conventions every model shares, Fault budget"},
        "target_precision": {"value": inst.precision, "unit": "dimensionless",
                             "locator": inst.precision_locator},
        "physical_error_rate": {"value": "not stated", "locator": "circuits/README.md, Not yet verified"},
        "code_distance": {"value": "not stated", "locator": "circuits/README.md, Not yet verified"},
        "qec_scheme": {"value": "not stated", "locator": "circuits/README.md, Not yet verified"},
    }


def build_claim(inst: I.Instance, common_text: dict, text: dict, results: dict | None) -> dict:
    figures = I.reported_figures(inst)
    findings = []
    for aspect in ("logical_qubits", "toffoli_count", "t_count", "rotation_count", "hard_operations", "runtime_seconds"):
        if aspect not in figures:
            continue
        note = text.get("finding_notes", {}).get(aspect) or common_text["finding_notes"][aspect]
        if results is None:
            findings.append({"aspect": aspect, "verdict": "not_compared", "note": note})
            continue
        pointer = build_figure_map(figures, results)[aspect]
        node = results
        for token in pointer[2:].split("/"):
            node = node[int(token)] if isinstance(node, list) else node[token]
        findings.append({"aspect": aspect, "verdict": verdict(figures[aspect]["value"], node), "note": note})
    for aspect in ("physical_qubits", "code_distance"):
        findings.append({"aspect": aspect, "verdict": "not_compared", "note": common_text["finding_notes"][aspect]})

    return {
        "schema_version": SCHEMA_VERSION,
        "id": inst.slug,
        "title": text["title"],
        "short_title": text["short_title"],
        "headline": text["headline"],
        "claim_type": "literature_resource_estimate",
        "domain": text["domain"],
        "taxonomy": "application",
        "source": dict(I.SOURCE),
        "assertion": {
            "what_is_claimed": text["what_is_claimed"],
            "workload": {
                "system": text["system"],
                "target_observable": text["target_observable"],
                "target_precision": {"value": inst.precision, "unit": "dimensionless",
                                     "locator": inst.precision_locator, "note": text["precision_note"]},
            },
            "method": text["method"],
            "architecture_assumed": common_text["architecture_assumed"],
        },
        "assumptions_as_reported": assumptions_as_reported(inst, common_text["convention_notes"]),
        "assessment": {
            "reproduction_status": "logical_counts_reproduced" if results is not None else "not_attempted",
            "summary_plain": common_text["summary_plain"],
            "what_this_shows": common_text["what_this_shows"] + text.get("what_this_shows", []),
            "what_this_does_not_show": text["what_this_does_not_show"] + common_text["what_this_does_not_show"],
            "findings": findings,
            "classical_status": inst.classical_status,
            "classical_status_note": text["classical_status_note"],
        },
        "review": {
            "prepared_by": [{"name": "Henry Lamm", "affiliation": "Fermilab", "github": "hlammiv"}],
            "reviewed_by": [],
            "approved_by": [],
            "information_cutoff": inst.information_cutoff,
        },
        "links": [
            {"label": "Source repository", "url": I.REPO_URL},
            {"label": "Circuit file", "url": f"{I.REPO_URL}/blob/main/{inst.qasm}"},
            {"label": "Chapter model", "url": f"{I.REPO_URL}/blob/main/estimates/{inst.model_name}.py"},
            *text.get("links", []),
            *common_text["links"],
        ],
        "publication": {"status": "draft", "notes": common_text["publication_notes"]},
    }


def build_reported(inst: I.Instance, common_text: dict) -> dict:
    return {
        "schema_version": SCHEMA_VERSION,
        "kind": "reported",
        "claim_id": inst.slug,
        "figures": I.reported_figures(inst),
        "notes": common_text["reported_notes"],
    }


def folded_at_and(results: dict) -> bool:
    """True if a results.json folds its counts at 4 T per Toffoli, the source's convention since
    2026-12-20. A run made before folds at 7 T, and its fold is not compared with the reported
    figure. Its physical figures do not use the fold. A circuit without Toffoli gates folds the
    same way under both conventions."""
    return (results["derived"]["hard_operations_convention"].startswith("4 T per Toffoli")
            or results["logical"]["toffoli_count"] == 0)


def build_figure_map(figures: dict, results: dict | None, repro: dict = REPRODUCTIONS[1],
                     unitary: bool = False) -> dict:
    """Which value of results.json answers each reported figure.

    `unitary` is true for a reproduction that ran the unitary file of a circuit that has both.
    """
    if results is None:
        headline = [s["id"] for s in repro["scenarios"]].index(repro["headline"])
    else:
        headline = [p["scenario_id"] for p in results["physical"]].index(repro["headline"])
    skip = tuple(repro.get("unmapped", ())) + (VARIANT_FIGURES if unitary else ())
    if results is not None and not folded_at_and(results):
        skip += ("hard_operations",)
    return {aspect: FIGURE_POINTERS[aspect].format(headline=headline)
            for aspect in figures if aspect in FIGURE_POINTERS and aspect not in skip}


def circuit_note(inst: I.Instance, common_text: dict, repro: dict) -> str:
    """The note on what circuit.qasm is, for the variant and the assembly of this reproduction."""
    notes = common_text["circuit_notes"]
    if not I.has_unitary_variant(inst):
        return notes["file"]
    key = staged_variant(inst, repro) + ("_assembled" if inst.assembly is not None else "")
    return notes[key]


def _tool_text(common_text: dict, repro: dict) -> dict:
    return common_text if repro["text"] is None else common_text[repro["text"]]


def _deviations(text: dict, tool_text: dict, repro: dict) -> list:
    # `<None>_deviations` is the key the QDK block had before the blocks were named.
    own = text.get(f"{repro['name']}_deviations", []) or text.get(f"{repro['text']}_deviations", [])
    return text.get("deviations", []) + own + tool_text["deviations"]


def _notes(inst: I.Instance, common_text: dict, text: dict, tool_text: dict, repro: dict) -> list:
    generic = common_text["circuit_notes"]["file"]
    notes = [circuit_note(inst, common_text, repro) if note == generic else note
             for note in tool_text["reproduction_notes"]]
    return notes + (text.get(f"{repro['name']}_notes", []) or text.get(f"{repro['text']}_notes", []))


def build_reproduction(inst: I.Instance, common_text: dict, text: dict, results: dict | None,
                       repro: dict = REPRODUCTIONS[1]) -> dict:
    """The reproduction record. Strings only."""
    tool_text = _tool_text(common_text, repro)
    return {
        "schema_version": SCHEMA_VERSION,
        "kind": "reproduction",
        "claim_id": inst.slug,
        "reproduction_id": repro["id"],
        "results_file": f"reproductions/{repro['id']}/results.json",
        "tool": tool_text["tool"],
        "headline_scenario": repro["headline"],
        "scenarios": {s["id"]: tool_text["scenarios"][s["id"]] for s in repro["scenarios"]},
        "figure_map": build_figure_map(I.reported_figures(inst), results, repro,
                                       unitary=staged_variant(inst, repro) == "unitary"),
        "deviations_from_reported": _deviations(text, tool_text, repro),
        "interpretation": {"label": tool_text.get("interpretation_label", "consistent_with_caveats"),
                           "statement": tool_text["interpretation"]},
        "notes": _notes(inst, common_text, text, tool_text, repro)
                 + ([common_text["fold_before_ruling"]] if results is not None and not folded_at_and(results) else []),
    }


def build_attempt(inst: I.Instance, common_text: dict, text: dict, repro: dict, claims: Path = CLAIMS) -> dict:
    """The record of a reproduction that was run and stopped without results. Strings only.

    Kind `attempt` of the schema proposal. It names the tool, the scenarios the script was
    given, the line the script stopped with and the reason. It has no figure map, because
    there is no results.json to point into.

    The deviations are those of the record's circuit, which the script was given, and the notes
    are the one on the circuit file and those of the attempt. The sentences of the tool's block
    that say how a run turns the circuit into figures are left out, because this run gave none
    and several of them name a results.json.

    attempt.json beside the script, which qac/qlx_precheck.py writes for a run it stops before
    the scheduler, must name the line of the text.
    """
    tool_text = _tool_text(common_text, repro)
    attempt = text.get(f"{repro['name']}_attempt")
    if not attempt:
        raise SystemExit(f"{inst.slug}: reproductions/{repro['id']}/ has no results.json. A reproduction that "
                         f"stopped needs `{repro['name']}_attempt` (message, reason) in qac/text/{inst.slug}.yaml")
    decided = claims / inst.slug / "reproductions" / repro["id"] / "attempt.json"
    if decided.exists():
        line = json.loads(decided.read_text(encoding="utf-8"))["outcome"]["message"]
        if line != attempt["message"]:
            raise SystemExit(f"{inst.slug}: attempt.json of {repro['id']} stops with {line!r}, the text with "
                             f"{attempt['message']!r}")
    return {
        "schema_version": SCHEMA_VERSION,
        "kind": "attempt",
        "claim_id": inst.slug,
        "reproduction_id": repro["id"],
        "tool": tool_text["tool"],
        "scenarios": {s["id"]: tool_text["scenarios"][s["id"]] for s in repro["scenarios"]},
        "outcome": {"status": "stopped", "message": attempt["message"], "reason": attempt["reason"]},
        "deviations_from_reported": text.get("deviations", []) + text.get(f"{repro['name']}_deviations", []),
        "notes": [circuit_note(inst, common_text, repro)] + attempt.get("notes", []),
    }


def with_headline(repro: dict, text: dict) -> dict:
    """The reproduction with the headline scenario a record names for it, if it names one.

    `<block>_headline` in a <slug>.yaml. It is for a record in which the usual headline
    scenario of a tool does not meet its failure budget and another one does.
    """
    headline = text.get(f"{repro['name']}_headline")
    if headline is None:
        return repro
    if headline not in [s["id"] for s in repro["scenarios"]]:
        raise SystemExit(f"{repro['id']} has no scenario {headline!r}")
    return {**repro, "headline": headline}


def layout(inst: I.Instance, claims: Path = CLAIMS) -> Path:
    """The inputs of every reproduction of one record, and no other file of the record."""
    claim_dir = claims / inst.slug
    for repro in REPRODUCTIONS:
        stage_reproduction(inst, claim_dir / "reproductions" / repro["id"], repro)
    return claim_dir


def build(inst: I.Instance, claims: Path = CLAIMS) -> Path:
    claim_dir = claims / inst.slug
    index = completed_index(inst, claims)
    # The shared sentences and the narrative template address the PBC and the QDK reproduction
    # by their position, so both must have results.
    if (index.get("pbc"), index.get("qdk")) != (0, 1) and index:
        raise SystemExit(f"{inst.slug}: the PBC and the QDK reproduction must both have results")
    # Slots a record's own text and the narrative template share.
    shared = {f"i_{name}": str(k) for name, k in index.items()}
    shared.update(circuit_path=inst.qasm, slug=inst.slug, reproduction_id=REPRODUCTION_ID,
                  qlx_reproduction_id=Q.REPRODUCTION_ID, qlx_image=Q.IMAGE, qlx_image_id=Q.IMAGE_ID,
                  bicycle_reproduction_id=B.REPRODUCTION_ID, bicycle_commit=B.COMPILER_COMMIT[:12],
                  pbc_reproduction_id=P.REPRODUCTION_ID, pbc_commit=P.COMPILER_COMMIT[:12],
                  tables_reproduction_id=T.REPRODUCTION_ID,
                  walk_steps_meaning=inst.walk_steps_meaning, headline_index=str(S.IDS.index(S.HEADLINE)))
    text = fill_all(load_text(f"{inst.slug}.yaml"), {**number_slots(inst), **shared})
    common_text = apply_overrides(load_text("common.yaml"), text.get("overrides", {}))
    reproductions = [with_headline(repro, text) for repro in REPRODUCTIONS]
    all_results = {}
    for repro in reproductions:
        repro_dir = claim_dir / "reproductions" / repro["id"]
        stage_reproduction(inst, repro_dir, repro)
        results_path = repro_dir / "results.json"
        all_results[repro["id"]] = json.loads(results_path.read_text(encoding="utf-8")) if results_path.exists() else None
    results = all_results[REPRODUCTION_ID]        # the findings compare the source with the QDK reproduction

    dump_yaml(claim_dir / "claim.yaml", build_claim(inst, common_text, text, results))
    dump_yaml(claim_dir / "estimates" / "reported.yaml", build_reported(inst, common_text))
    any_results = any(r is not None for r in all_results.values())
    for repro in reproductions:
        done = claim_dir / "estimates" / f"reproduction-{repro['id']}.yaml"
        stopped = claim_dir / "estimates" / f"attempt-{repro['id']}.yaml"
        # Before the first run of a record no reproduction has results, and none is an attempt.
        if all_results[repro["id"]] is not None or not any_results:
            if repro["name"] + "_attempt" in text and any_results:
                raise SystemExit(f"{inst.slug}: {repro['id']} has results.json and `{repro['name']}_attempt` in its text")
            dump_yaml(done, build_reproduction(inst, common_text, text, all_results[repro["id"]], repro))
            stopped.unlink(missing_ok=True)
        else:
            dump_yaml(stopped, build_attempt(inst, common_text, text, repro, claims))
            done.unlink(missing_ok=True)
    template = apply_blocks((TEXT / "narrative.md.in").read_text(encoding="utf-8"), text)
    slots = {key: value for key, value in text.items() if isinstance(value, str)}
    slots.update(shared)
    # The template counts T gates and steps in the plural. A record with one of either says so.
    t_count = results["logical"]["t_count"] if results else I.reported_figures(inst)["t_count"]["value"]
    slots["t_noun"] = "T gate" if t_count == 1 else "T gates"
    slots["walk_steps_meaning"] = text.get("walk_steps_phrase", inst.walk_steps_meaning)
    slots.update(as_shipped_slots(inst, claim_dir, all_results[Q.REPRODUCTION_ID]))
    (claim_dir / "narrative.md").write_text(fill(template, slots), encoding="utf-8")
    return claim_dir


def as_shipped_slots(inst: I.Instance, claim_dir: Path, results: dict | None) -> dict[str, str]:
    """The tasks and state injections QLX schedules as shipped, for the narrative. They are from a
    side run (qac/side_runs.json, qlx.as_shipped), which must be of the circuit of the record.
    Every scenario of a record has the same two counts. A record without a QLX result has none."""
    if results is None:
        return {}
    side = json.loads((HERE / "side_runs.json").read_text(encoding="utf-8"))["qlx"]["as_shipped"]["records"]
    rec = side.get(inst.slug)
    if rec is None or rec["circuit_sha256"] != results["inputs"]["sha256"]:
        raise SystemExit(f"{inst.slug}: qac/side_runs.json has no as-shipped QLX run of the circuit of this record")
    rows = {(row["scheduled_tasks"], row["scheduled_state_injections"]) for row in rec["scenarios"].values()}
    if len(rows) != 1:
        raise SystemExit(f"{inst.slug}: the scenarios of the as-shipped QLX run differ in their tasks")
    (tasks, injections), = rows
    return {"qlx_as_shipped_tasks": f"{tasks:,}", "qlx_as_shipped_injections": f"{injections:,}"}


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    only_layout = "--layout" in args
    slugs = [a for a in args if a != "--layout"] or list(I.BY_SLUG)
    for slug in slugs:
        if slug not in I.BY_SLUG:
            raise SystemExit(f"unknown instance {slug!r}; known: {', '.join(I.BY_SLUG)}")
    for slug in slugs:
        print((layout if only_layout else build)(I.BY_SLUG[slug]).relative_to(HERE.parent))
    return 0


if __name__ == "__main__":
    sys.exit(main())
