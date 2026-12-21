"""Which committed reproduction results still answer the inputs of today.

    python -m qac.stale                      every record and reproduction
    python -m qac.stale <slug> ...           some records
    python -m qac.stale --json               the same, as JSON
    python -m qac.stale --pin <slug>/<id>    record the inputs of a run in qac/run_inputs.json
    python -m qac.stale --backfill           pin every committed run from the git history

What a run depends on. The physical figures of a reproduction depend on the circuit file, on
the fields of instance.json that the scripts compute with (`PHYSICAL_KEYS`), on scenarios.json,
on the tool (QLX image, compiler commit) and on the script. They do not depend on the text of a
record or on the rule that folds Toffoli gates into T gates, with one exception: the cost-table
script (qac/reproduce_tables.py) prices the folded T count, so for that tool the fold is
physical. The fold of a script is in the script.

Where each input is recorded.
    circuit      results.json, inputs.sha256 (written by every script)
    script       run.json, entrypoint_sha256 (written by QAC's `qacclaims execute`)
    tool         results.json, tooling (image id or compiler commit)
    instance     qac/run_inputs.json: the physical fields of instance.json at the run
    scenarios    qac/run_inputs.json: sha256 of scenarios.json at the run
qac/run_inputs.json also holds the sha256 of the results.json it belongs to. A results.json
that no longer has that checksum was rewritten after the pin and is reported as unpinned.
`python -m qac.registry execute --write` pins every run it writes. A run made elsewhere and
copied in is pinned with --pin, from the files of its directory before the next build. The
runs committed before the ledger existed were pinned with --backfill, from the instance.json
and scenarios.json of the commit that last changed their results.json.

What is compared. Today's inputs are those qac/stage.py would write now, computed in memory:
no file is written. A reproduction is
    current   every input of the run is today's
    stale     an input that enters the physical figures changed. The reasons are listed
    unpinned  no entry in qac/run_inputs.json, or results.json changed after the entry
    attempt   a directory without results.json. For QLX the factory check of
              qac/qlx_precheck.py is made again and its line compared with the record's text
Notes that do not make a result stale: a newer script in qac/ (the directory keeps the script
it ran with), a change of the descriptive fields of instance.json, and the fold of a run made
before the ruling of 2026-12-20 (7 T per Toffoli). The 4-T fold of such a run is printed: it
is its hard_operations less 3 per Toffoli, from the counts results.json holds.

Exit status 1 if any reproduction is stale or unpinned, 0 otherwise.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path

from . import bicycle_scenarios as B
from . import instances as I
from . import pbc_scenarios as P
from . import qlx_scenarios as Q
from . import table_scenarios as T
from .registry import CLAIMS

HERE = Path(__file__).resolve().parent
LEDGER = HERE / "run_inputs.json"
# The fields of instance.json that the scripts compute with. The others are copied into
# results.json as they are and describe the circuit.
PHYSICAL_KEYS = ("circuit_file", "circuit_sha256", "walk_steps", "eps_syn", "assembly")
FOLD_IS_PHYSICAL = (T.REPRODUCTION_ID,)
LEDGER_ABOUT = [
    "The inputs each committed run of qac/claims was made from. Written by python -m qac.stale "
    "--pin and by python -m qac.registry execute --write, read by python -m qac.stale.",
    "results_sha256 is the checksum of the results.json of the run, instance the fields of "
    "instance.json that the scripts compute with, scenarios_sha256 the checksum of scenarios.json.",
]


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def physical_instance(instance: dict) -> dict:
    return {key: instance[key] for key in PHYSICAL_KEYS if key in instance}


def scenarios_bytes(repro: dict) -> bytes:
    """scenarios.json as qac/stage.py writes it."""
    return (json.dumps(list(repro["scenarios"]), indent=2) + "\n").encode("utf-8")


def tool_pin(repro_id: str) -> dict:
    """The tool a reproduction is pinned to today, as results.json records it."""
    if repro_id == Q.REPRODUCTION_ID:
        return {"container.image_id": Q.IMAGE_ID}
    if repro_id == P.REPRODUCTION_ID:
        return {"built_from_source.commit": P.COMPILER_COMMIT}
    if repro_id == B.REPRODUCTION_ID:
        return {"built_from_source.commit": B.COMPILER_COMMIT}
    return {}


def _dig(node: dict, dotted: str):
    for key in dotted.split("."):
        node = node.get(key, {}) if isinstance(node, dict) else {}
    return node or None


def load_ledger(path: Path = LEDGER) -> dict:
    if not path.exists():
        return {"about": LEDGER_ABOUT, "runs": {}}
    return json.loads(path.read_text(encoding="utf-8"))


def save_ledger(ledger: dict, path: Path = LEDGER) -> None:
    ledger["runs"] = dict(sorted(ledger["runs"].items()))
    path.write_text(json.dumps(ledger, indent=2) + "\n", encoding="utf-8")


def pin_entry(results: bytes, instance: bytes, scenarios: bytes, source: str) -> dict:
    return {"results_sha256": sha256(results),
            "instance": physical_instance(json.loads(instance)),
            "scenarios_sha256": sha256(scenarios),
            "pinned_from": source}


def pin(repro_dir: Path, ledger_path: Path = LEDGER, claims: Path = CLAIMS) -> dict:
    """Pin the run in `repro_dir` from the files beside its results.json."""
    entry = pin_entry((repro_dir / "results.json").read_bytes(), (repro_dir / "instance.json").read_bytes(),
                      (repro_dir / "scenarios.json").read_bytes(), "the files of the run")
    ledger = load_ledger(ledger_path)
    ledger["runs"][str(repro_dir.relative_to(claims).as_posix()).replace("/reproductions/", "/")] = entry
    save_ledger(ledger, ledger_path)
    return entry


def _git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(HERE.parent), *args], capture_output=True, text=True, check=True).stdout


def backfill(ledger_path: Path = LEDGER, claims: Path = CLAIMS) -> list[str]:
    """Pin every committed run without an entry from the commit that last changed its results.json."""
    ledger = load_ledger(ledger_path)
    done = []
    for results in sorted(claims.glob("*/reproductions/*/results.json")):
        repro_dir = results.parent
        key = f"{repro_dir.parents[1].name}/{repro_dir.name}"
        if key in ledger["runs"]:
            continue
        rel = results.relative_to(HERE.parent).as_posix()
        commit = _git("log", "-1", "--format=%H", "--", rel).strip()
        if not commit or _git("status", "--porcelain", "--", rel).strip():
            continue                                   # uncommitted: pin it with --pin
        at = lambda name: subprocess.run(["git", "-C", str(HERE.parent), "show", f"{commit}:{(repro_dir / name).relative_to(HERE.parent).as_posix()}"],
                                         capture_output=True, check=True).stdout
        ledger["runs"][key] = pin_entry(at("results.json"), at("instance.json"), at("scenarios.json"),
                                        f"git {commit[:12]}")
        done.append(key)
    save_ledger(ledger, ledger_path)
    return done


def fold_note(results: dict) -> str | None:
    """A note on a run folded at 7 T per Toffoli, with its 4-T fold."""
    convention = results["derived"].get("hard_operations_convention", "")
    toffoli = results["logical"].get("toffoli_count", 0)
    if convention.startswith("7 T per Toffoli") and toffoli:
        refold = results["derived"]["hard_operations"] - 3 * toffoli
        return f"fold 7 T per Toffoli (before the ruling), at 4 T it is {refold:,}"
    return None


def check(slug: str, repro: dict, ledger: dict, claims: Path = CLAIMS) -> dict:
    """The status of one reproduction of one record (see the module docstring)."""
    from .stage import staged_instance, staged_variant
    inst = I.BY_SLUG[slug]
    repro_dir = claims / slug / "reproductions" / repro["id"]
    today = staged_instance(inst, repro)
    out = {"record": slug, "reproduction": repro["id"], "status": "current", "reasons": [], "notes": []}
    results_path = repro_dir / "results.json"
    if not results_path.exists():
        out["status"] = "attempt"
        if repro["id"] == Q.REPRODUCTION_ID:
            from .qlx_precheck import decide
            decision = decide(I.circuit_text(inst, staged_variant(inst, repro)), I.eps_syn(inst), list(repro["scenarios"]))
            expected = _attempt_message(slug, repro)
            if decision["message"] != expected:
                out["status"] = "stale"
                out["reasons"].append(f"the pre-check now gives {decision['message']!r}, the record's text {expected!r}")
            else:
                term = decision["scenarios"][-1].get("factory_term")
                out["notes"].append(f"pre-check still stops: {decision['message']}"
                                    + (f" (factory term {term:.3g})" if term is not None else ""))
        else:
            out["notes"].append("no pre-check for this tool: rerun it to see whether it still stops")
        return out
    raw = results_path.read_bytes()
    results = json.loads(raw)
    if results["inputs"]["sha256"] != today["circuit_sha256"]:
        out["reasons"].append(f"circuit: ran on {results['inputs']['sha256'][:12]}, today {today['circuit_sha256'][:12]} "
                              f"({today['source_path']})")
    for dotted, value in tool_pin(repro["id"]).items():
        ran = _dig(results.get("tooling", {}), dotted)
        if ran != value:
            out["reasons"].append(f"tool: ran with {dotted} {str(ran)[:19]}, today {value[:19]}")
    entry = ledger["runs"].get(f"{slug}/{repro['id']}")
    if entry is None or entry["results_sha256"] != sha256(raw):
        out["status"] = "unpinned"
        out["notes"].append("no entry in qac/run_inputs.json" if entry is None
                            else "results.json changed after its inputs were pinned")
    else:
        now = physical_instance(today)
        changed = sorted(k for k in set(now) | set(entry["instance"]) if now.get(k) != entry["instance"].get(k)
                         and k != "circuit_sha256")
        if changed:
            out["reasons"].append(f"instance.json: {', '.join(changed)} changed")
        if entry["scenarios_sha256"] != sha256(scenarios_bytes(repro)):
            ran_ids = [p["scenario_id"] for p in results["physical"]]
            ids_now = [s["id"] for s in repro["scenarios"]]
            out["reasons"].append("scenarios.json changed" + ("" if ran_ids == ids_now else
                                                              f" (ran {', '.join(ran_ids)}, today {', '.join(ids_now)})"))
    run_path = repro_dir / "run.json"
    script_now = sha256((HERE / repro["script"]).read_bytes())
    if run_path.exists() and json.loads(run_path.read_text(encoding="utf-8")).get("entrypoint_sha256") != script_now:
        why = "newer script in qac/" + (": it holds the fold, which this tool prices" if repro["id"] in FOLD_IS_PHYSICAL else "")
        (out["reasons"] if repro["id"] in FOLD_IS_PHYSICAL else out["notes"]).append(why)
    note = fold_note(results)
    if note:
        out["notes"].append(note)
    if out["reasons"]:
        out["status"] = "stale"
    return out


def _attempt_message(slug: str, repro: dict) -> str | None:
    import yaml
    text = yaml.safe_load((HERE / "text" / f"{slug}.yaml").read_text(encoding="utf-8"))
    return (text.get(f"{repro['name']}_attempt") or {}).get("message")


def report(slugs: list[str] | None = None, claims: Path = CLAIMS, ledger_path: Path = LEDGER) -> list[dict]:
    from .build_records import REPRODUCTIONS
    ledger = load_ledger(ledger_path)
    return [check(slug, repro, ledger, claims) for slug in (slugs or list(I.BY_SLUG)) for repro in REPRODUCTIONS]


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if args[:1] == ["--backfill"]:
        for key in backfill():
            print("pinned", key)
        return 0
    if args[:1] == ["--pin"]:
        for key in args[1:]:
            slug, _, rid = key.partition("/")
            print("pinned", key, pin(CLAIMS / slug / "reproductions" / rid)["results_sha256"][:12])
        return 0
    as_json = "--json" in args
    slugs = [a for a in args if a != "--json"]
    for slug in slugs:
        if slug not in I.BY_SLUG:
            raise SystemExit(f"unknown instance {slug!r}; known: {', '.join(I.BY_SLUG)}")
    rows = report(slugs or None)
    if as_json:
        print(json.dumps(rows, indent=2))
    else:
        for row in rows:
            print(f"{row['record']:36s} {row['reproduction']:24s} {row['status']}")
            for line in row["reasons"]:
                print(f"    stale: {line}")
            for line in row["notes"]:
                print(f"    note: {line}")
        counts = {s: sum(r["status"] == s for r in rows) for s in ("current", "stale", "unpinned", "attempt")}
        print(", ".join(f"{n} {s}" for s, n in counts.items()))
    return int(any(r["status"] in ("stale", "unpinned") for r in rows))


if __name__ == "__main__":
    sys.exit(main())
