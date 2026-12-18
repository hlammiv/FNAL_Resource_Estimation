"""Write the QAC record files for every instance in qac/instances.py.

    python -m qac.build_records            all instances -> qac/claims/<slug>/
    python -m qac.build_records <slug>     one instance

Writes, per claim:
    claim.yaml
    estimates/reported.yaml
    estimates/reproduction-<id>.yaml           (no numbers: QAC's validator rejects them there)
    reproductions/<id>/reproduce.py            byte copy of qac/reproduce_<tool>.py
    reproductions/<id>/circuit.qasm            byte copy of the circuit under circuits/
    reproductions/<id>/instance.json, scenarios.json
    narrative.md

It does not write results.json, run.json or requirements.lock.txt. Those come from running
the reproduction (`python -m qac.registry execute --write`), never from this script.

Numbers come from the chapter models and the circuits' counts.json through qac/instances.py.
Sentences come from qac/text/: `common.yaml`, one `<slug>.yaml` per instance, and the
narrative template `narrative.md.in`. A `<slug>.yaml` may add `<block>_deviations` and
`<block>_notes` for one reproduction, where <block> is its block of common.yaml. The
generated files are never edited by hand.

Needs PyYAML.
"""

from __future__ import annotations

import json
import re
import shutil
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

HERE = Path(__file__).resolve().parent
TEXT = HERE / "text"
SCHEMA_VERSION = "1.0"
STOCK_ASPECTS = ("logical_qubits", "toffoli_count", "t_count", "physical_qubits", "runtime_seconds", "code_distance")
INFORMATION_CUTOFF = "2026-12-11"

# The reproductions of every record. `text` names the block of qac/text/common.yaml that holds
# the tool, scenario and deviation sentences (None: the top level). QAC orders reproductions
# by id, so the PBC one is `reproductions.0` and the QDK one, which carries the findings, is
# `reproductions.1` in the placeholders. `unmapped` lists figures a reproduction does not map:
# QAC's narrative selects comparisons[aspect=...] by first match, and a logical schedule is not
# a physical run time.
REPRODUCTIONS = (
    {"id": P.REPRODUCTION_ID, "script": "reproduce_pbc.py", "scenarios": P.SCENARIOS, "headline": P.HEADLINE,
     "text": "pbc", "unmapped": ("runtime_seconds",)},
    {"id": REPRODUCTION_ID, "script": "reproduce_qdk.py", "scenarios": S.SCENARIOS, "headline": S.HEADLINE, "text": None},
    {"id": Q.REPRODUCTION_ID, "script": "reproduce_qlx.py", "scenarios": Q.SCENARIOS, "headline": Q.HEADLINE, "text": "qlx"},
    {"id": B.REPRODUCTION_ID, "script": "reproduce_bicycle.py", "scenarios": B.SCENARIOS, "headline": B.HEADLINE,
     "text": "bicycle"},
    {"id": T.REPRODUCTION_ID, "script": "reproduce_tables.py", "scenarios": T.SCENARIOS, "headline": T.HEADLINE,
     "text": "tables"},
)
assert [r["id"] for r in REPRODUCTIONS] == sorted(r["id"] for r in REPRODUCTIONS)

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
            raise SystemExit(f"narrative template names an unknown slot [[{key}]]")
        return str(slots[key]).strip()
    return re.sub(r"\[\[([a-z_]+)\]\]", sub, template)


def number_slots(inst: I.Instance) -> dict[str, str]:
    """The model's numbers as they are written inside a sentence."""
    figures = I.reported_figures(inst)
    _, _, r = I.model_result(inst)
    lo, hi = int(r.lq[0]), int(r.lq[1])
    hard = float(figures["hard_operations"]["value"])
    exponent = len(str(int(hard))) - 1
    superscript = str(exponent).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹"))
    return {
        "lq": str(hi),
        "lq_range": str(hi) if lo == hi else f"{lo} to {hi}",
        "hard_ops": f"{hard / 10 ** exponent:.1f} × 10{superscript}",
        "toffoli": f"{figures.get('toffoli_count', {'value': 0})['value']:,}",
        "rotations": f"{figures['rotation_count']['value']:,}",
        "fixed_t": f"{figures['t_count']['value']:,}",
    }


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


def assumptions_as_reported(inst: I.Instance) -> dict:
    """The source's stated conventions, each with a locator into this repository."""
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
        "t_gates_per_toffoli": {"value": common.T_PER_TOFFOLI["textbook"], "unit": "count",
                                "locator": "estimates/common.py, T_PER_TOFFOLI"},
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
        "assumptions_as_reported": assumptions_as_reported(inst),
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
            "information_cutoff": INFORMATION_CUTOFF,
        },
        "links": [
            {"label": "Source repository", "url": I.REPO_URL},
            {"label": "Circuit file", "url": f"{I.REPO_URL}/blob/main/{inst.qasm}"},
            {"label": "Chapter model", "url": f"{I.REPO_URL}/blob/main/estimates/{inst.model_name}.py"},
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


def build_figure_map(figures: dict, results: dict | None, repro: dict = REPRODUCTIONS[1]) -> dict:
    if results is None:
        headline = [s["id"] for s in repro["scenarios"]].index(repro["headline"])
    else:
        headline = [p["scenario_id"] for p in results["physical"]].index(repro["headline"])
    return {aspect: FIGURE_POINTERS[aspect].format(headline=headline)
            for aspect in figures if aspect in FIGURE_POINTERS and aspect not in repro.get("unmapped", ())}


def build_reproduction(inst: I.Instance, common_text: dict, text: dict, results: dict | None,
                       repro: dict = REPRODUCTIONS[1]) -> dict:
    """The reproduction record. Strings only."""
    tool_text = common_text if repro["text"] is None else common_text[repro["text"]]
    return {
        "schema_version": SCHEMA_VERSION,
        "kind": "reproduction",
        "claim_id": inst.slug,
        "reproduction_id": repro["id"],
        "results_file": f"reproductions/{repro['id']}/results.json",
        "tool": tool_text["tool"],
        "headline_scenario": repro["headline"],
        "scenarios": {s["id"]: tool_text["scenarios"][s["id"]] for s in repro["scenarios"]},
        "figure_map": build_figure_map(I.reported_figures(inst), results, repro),
        "deviations_from_reported": (text.get("deviations", []) + text.get(f"{repro['text']}_deviations", [])
                                     + tool_text["deviations"]),
        "interpretation": {"label": "consistent_with_caveats", "statement": tool_text["interpretation"]},
        "notes": tool_text["reproduction_notes"] + text.get(f"{repro['text']}_notes", []),
    }


def stage_reproduction(inst: I.Instance, dest: Path, repro: dict = REPRODUCTIONS[1]) -> None:
    """Everything reproduce.py reads, beside it. Outputs of a run are left alone."""
    dest.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(inst.qasm_path, dest / "circuit.qasm")
    shutil.copyfile(HERE / repro["script"], dest / "reproduce.py")
    instance = {
        "claim_id": inst.slug,
        "reproduction_id": repro["id"],
        "circuit_file": "circuit.qasm",
        "circuit_sha256": inst.qasm_sha256,
        "source_repository": I.REPO_URL,
        "source_path": inst.qasm,
        "walk_steps": inst.walk_steps,
        "walk_steps_meaning": inst.walk_steps_meaning,
        "eps_syn": I.eps_syn(inst),
        "parameters": inst.parameters,
    }
    (dest / "instance.json").write_text(json.dumps(instance, indent=2) + "\n", encoding="utf-8")
    (dest / "scenarios.json").write_text(json.dumps(list(repro["scenarios"]), indent=2) + "\n", encoding="utf-8")


def build(inst: I.Instance, claims: Path = CLAIMS) -> Path:
    common_text = load_text("common.yaml")
    text = fill_all(load_text(f"{inst.slug}.yaml"), number_slots(inst))
    claim_dir = claims / inst.slug
    all_results = {}
    for repro in REPRODUCTIONS:
        repro_dir = claim_dir / "reproductions" / repro["id"]
        stage_reproduction(inst, repro_dir, repro)
        results_path = repro_dir / "results.json"
        all_results[repro["id"]] = json.loads(results_path.read_text(encoding="utf-8")) if results_path.exists() else None
    results = all_results[REPRODUCTION_ID]        # the findings compare the source with the QDK reproduction

    dump_yaml(claim_dir / "claim.yaml", build_claim(inst, common_text, text, results))
    dump_yaml(claim_dir / "estimates" / "reported.yaml", build_reported(inst, common_text))
    for repro in REPRODUCTIONS:
        dump_yaml(claim_dir / "estimates" / f"reproduction-{repro['id']}.yaml",
                  build_reproduction(inst, common_text, text, all_results[repro["id"]], repro))
    template = (TEXT / "narrative.md.in").read_text(encoding="utf-8")
    slots = {key: value for key, value in text.items() if isinstance(value, str)}
    slots.update(circuit_path=inst.qasm, slug=inst.slug, reproduction_id=REPRODUCTION_ID,
                 qlx_reproduction_id=Q.REPRODUCTION_ID, qlx_image=Q.IMAGE, qlx_image_id=Q.IMAGE_ID,
                 bicycle_reproduction_id=B.REPRODUCTION_ID, bicycle_commit=B.COMPILER_COMMIT[:12],
                 pbc_reproduction_id=P.REPRODUCTION_ID, pbc_commit=P.COMPILER_COMMIT[:12],
                 tables_reproduction_id=T.REPRODUCTION_ID,
                 walk_steps_meaning=inst.walk_steps_meaning, headline_index=str(S.IDS.index(S.HEADLINE)))
    (claim_dir / "narrative.md").write_text(fill(template, slots), encoding="utf-8")
    return claim_dir


def main(argv: list[str] | None = None) -> int:
    slugs = (argv if argv is not None else sys.argv[1:]) or list(I.BY_SLUG)
    for slug in slugs:
        if slug not in I.BY_SLUG:
            raise SystemExit(f"unknown instance {slug!r}; known: {', '.join(I.BY_SLUG)}")
        print(build(I.BY_SLUG[slug]).relative_to(HERE.parent))
    return 0


if __name__ == "__main__":
    sys.exit(main())
