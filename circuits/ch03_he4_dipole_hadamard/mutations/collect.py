"""Assemble the mutation record (mutations.json) from the summaries of run_mutant.sh and run_mine.sh.
usage: collect.py <work dir> <out dir>/manifest.json <record.json>"""
import json, re, sys
from pathlib import Path
work = Path(sys.argv[1]); manifest = json.loads(Path(sys.argv[2]).read_text()); out = Path(sys.argv[3])
rows = []
for m in manifest:
    d = work / m["name"]
    s = (d / "summary.txt").read_text() if (d / "summary.txt").exists() else ""
    row = dict(name=m["name"], kind=m["kind"], fault=m["desc"], file=m["file"])
    row["exports_changed"] = sorted(set(re.findall(r"qasm_differs he4_dipole_(D\d+_\w+)", s)))
    row["generator_or_count_script_failed"] = ("build_rc 0" not in s) or ("count_rc 0" not in s)
    failed = re.findall(r"^FAILED .*::(\w+)", s, flags=re.M)
    kinds = {}
    for f in failed:
        kinds[f] = kinds.get(f, 0) + 1
    tail = re.search(r"^(\d+ failed, )?(\d+) passed.*$", s, flags=re.M)
    row["pytest_summary"] = tail.group(0) if tail else None
    row["pytest_tests_failing"] = kinds
    row["caught_by_builder_pytest"] = bool(failed)
    ms = (d / "mine_summary.txt").read_text() if (d / "mine_summary.txt").exists() else ""
    mm = re.search(r"^mine: (\{.*\})$", ms, flags=re.M)
    if mm:
        row["reviewer_checker"] = eval(mm.group(1))
    elif "no record" in ms:
        row["reviewer_checker"] = "stopped on a structure it does not accept"
    bv = re.search(r"builder_verify_rc (\d+)", ms)
    if bv:
        row["builder_verify_independent_at_600"] = "fails" if bv.group(1) != "0" else "passes"
    rows.append(row)
out.write_text(json.dumps(rows, indent=1) + "\n")
for r in rows:
    print(r["name"], "| pytest:", "CAUGHT" if r["caught_by_builder_pytest"] else "passes", "| exports changed:", len(r["exports_changed"]),
          "| mine:", r.get("reviewer_checker"), "| builder verify 600:", r.get("builder_verify_independent_at_600"))
