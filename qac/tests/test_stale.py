"""The ledger of run inputs and the staleness report (qac/stale.py)."""

import copy
import json
import shutil

import pytest

from qac import build_records as BR
from qac import instances as I
from qac import qlx_scenarios as Q
from qac import registry as R
from qac import stale as ST

LEDGER = ST.load_ledger()
RUNS = sorted(str(p.parent.relative_to(R.CLAIMS)).replace("/reproductions/", "/")
              for p in R.CLAIMS.glob("*/reproductions/*/results.json"))
BY_ID = {r["id"]: r for r in BR.REPRODUCTIONS}


def test_every_committed_run_is_pinned_and_nothing_else():
    assert sorted(LEDGER["runs"]) == RUNS
    for key, entry in LEDGER["runs"].items():
        slug, rid = key.split("/")
        results = (R.CLAIMS / slug / "reproductions" / rid / "results.json").read_bytes()
        assert entry["results_sha256"] == ST.sha256(results), key
        assert entry["instance"]["circuit_sha256"] == json.loads(results)["inputs"]["sha256"], key


def test_report_has_every_reproduction():
    rows = ST.report()
    assert len(rows) == len(I.BY_SLUG) * len(BR.REPRODUCTIONS)
    assert not [r for r in rows if r["status"] == "unpinned"]
    attempts = {(r["record"], r["reproduction"]) for r in rows if r["status"] == "attempt"}
    assert attempts == {(p.parents[1].name, p.name) for p in R.CLAIMS.glob("*/reproductions/*")
                        if p.is_dir() and not (p / "results.json").exists()}


@pytest.mark.parametrize("key", RUNS)
def test_pin_from_the_directory_equals_the_backfill(key, tmp_path):
    """The files the build stages today are the ones of the commit of the run, while it is current."""
    slug, rid = key.split("/")
    row = ST.check(slug, BY_ID[rid], LEDGER)
    if row["status"] != "current":
        pytest.skip(f"{key} is {row['status']}")
    entry = ST.pin(R.CLAIMS / slug / "reproductions" / rid, tmp_path / "ledger.json")
    assert {**entry, "pinned_from": None} == {**LEDGER["runs"][key], "pinned_from": None}


def _copy(slug, rid, tmp_path):
    shutil.copytree(R.CLAIMS / slug / "reproductions" / rid, tmp_path / slug / "reproductions" / rid,
                    ignore=shutil.ignore_patterns("__pycache__"))
    return tmp_path / slug / "reproductions" / rid


SLUG, RID = "logdet-staggered-lamm-2026", "qdk-2026-12"


def test_changed_scenarios_and_instance_are_stale():
    ledger = copy.deepcopy(LEDGER)
    assert ST.check(SLUG, BY_ID[RID], ledger)["status"] == "current"
    ledger["runs"][f"{SLUG}/{RID}"]["scenarios_sha256"] = "0" * 64
    ledger["runs"][f"{SLUG}/{RID}"]["instance"]["eps_syn"] = 0.5
    row = ST.check(SLUG, BY_ID[RID], ledger)
    assert row["status"] == "stale"
    assert "scenarios.json changed" in row["reasons"] and "instance.json: eps_syn changed" in row["reasons"]


def test_changed_circuit_is_stale_and_rewritten_results_unpinned(tmp_path):
    repro_dir = _copy(SLUG, RID, tmp_path)
    results = json.loads((repro_dir / "results.json").read_text())
    results["inputs"]["sha256"] = "f" * 64
    (repro_dir / "results.json").write_text(json.dumps(results))
    row = ST.check(SLUG, BY_ID[RID], LEDGER, claims=tmp_path)
    assert row["status"] == "stale" and row["reasons"][0].startswith("circuit: ran on ffffffffffff")
    assert "results.json changed after its inputs were pinned" in row["notes"]
    ledger = {"about": [], "runs": {}}
    assert ST.check(SLUG, BY_ID[RID], ledger)["status"] == "unpinned"


def test_tool_pin_is_compared(monkeypatch):
    rid = Q.REPRODUCTION_ID
    monkeypatch.setattr(ST, "tool_pin", lambda repro_id: {"container.image_id": "sha256:another"})
    row = ST.check(SLUG, BY_ID[rid], LEDGER)
    assert row["status"] == "stale" and row["reasons"][0].startswith("tool: ran with container.image_id")


def test_seven_t_fold_is_refolded_from_the_counts():
    """A run folded at 7 T per Toffoli gives the 4-T fold of the run at 4 T on the same file.
    No committed run folds at 7 T since 2026-12-22, so the earlier fold is put back here: the QLX
    run of Ch. 3 recorded 89,297 before it was rerun."""
    base = R.CLAIMS / "he4-dipole-hadamard-lamm-2026" / "reproductions"
    new = json.loads((base / Q.REPRODUCTION_ID / "results.json").read_text())
    assert ST.fold_note(new) is None and new["derived"]["hard_operations_convention"].startswith("4 T per Toffoli")
    old = json.loads(json.dumps(new))
    old["derived"]["hard_operations"] = new["derived"]["hard_operations"] + 3 * new["logical"]["toffoli_count"]
    old["derived"]["hard_operations_convention"] = "7 T per Toffoli" + new["derived"]["hard_operations_convention"][len("4 T per Toffoli"):]
    assert old["derived"]["hard_operations"] == 89297
    assert ST.fold_note(old).endswith(f"{new['derived']['hard_operations']:,}")
    for run in R.CLAIMS.glob("*/reproductions/*/results.json"):
        assert ST.fold_note(json.loads(run.read_text())) is None, run


def test_attempt_rows():
    rows = {(r["record"], r["reproduction"]): r for r in ST.report(["scalar-bubble-6x6-lamm-2026"])}
    row = rows[("scalar-bubble-6x6-lamm-2026", Q.REPRODUCTION_ID)]
    assert row["status"] == "attempt" and row["notes"][0].startswith("pre-check still stops")
