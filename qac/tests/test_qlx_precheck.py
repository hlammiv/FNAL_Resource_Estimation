"""The factory check of the QLX script made before the scheduler (qac/qlx_precheck.py).

The pre-check must stop the two Ch. 8 records with the line their runs stopped with, at the
factory term those runs printed (qac/side_runs.json), and must pass every record whose QLX
reproduction has results, with the states those runs scheduled.
"""

import json
import shutil

import pytest
import yaml

from qac import build_records as BR
from qac import instances as I
from qac import qlx_precheck as PC
from qac import qlx_scenarios as Q
from qac import registry as R

SIDE = json.loads((R.HERE / "side_runs.json").read_text(encoding="utf-8"))["qlx"]
STOPPED = ("scalar-bubble-6x6-lamm-2026", "scalar-bubble-8x8-lamm-2026")
RAN = tuple(slug for slug in I.BY_SLUG if (R.CLAIMS / slug / "reproductions" / Q.REPRODUCTION_ID / "results.json").exists())
# Per-state errors of the pinned image at p = 1e-3: DISTILL_15TO1_T.output_error and
# ccz_gidney_fowler_factory(d1=15, d2=27, pipeline_depth=4).output_error, printed by its Python.
QLX_T_ERROR = 3.5e-08
QLX_CCZ_ERROR = 5.4323200000000044e-11


def text_of(slug):
    return yaml.safe_load((BR.TEXT / f"{slug}.yaml").read_text(encoding="utf-8"))


def test_formulas_are_those_of_the_pinned_image():
    e_ccz, e_t, source = PC.state_errors(Q.SCENARIOS[0], use_qlx=False)
    assert source == "formulas" and (e_ccz, e_t) == (QLX_CCZ_ERROR, QLX_T_ERROR)
    assert SIDE["t_state_failure"]["p_factory"] == pytest.approx(SIDE["t_state_failure"]["t_states"] * QLX_T_ERROR, rel=1e-2)


def test_formulas_equal_qlx_where_it_imports():
    pytest.importorskip("qlx")
    for spec in Q.SCENARIOS:
        assert PC.state_errors(spec, use_qlx=False)[:2] == PC.state_errors(spec, use_qlx=True)[:2]


@pytest.mark.parametrize("slug", STOPPED)
def test_precheck_reproduces_the_committed_stops(slug):
    decision = PC.decide_record(slug, use_qlx=False)
    assert decision["stops"] and decision["message"] == text_of(slug)["qlx_attempt"]["message"]
    assert decision["message"] == SIDE["stopped_runs"]["message"]
    assert decision["scenario_id"] == Q.SCENARIOS[0]["id"] and len(decision["scenarios"]) == 1
    side = SIDE["corrected_script_up_to_the_stop"][slug]
    assert (decision["counts"]["t_states"], decision["counts"]["ccz_states"]) == (side["t_states"], side["ccz_states"])
    term = decision["scenarios"][0]["factory_term"]
    for mode in ("as_shipped", "corrected"):
        # The run summed the term piece by piece, so the last bits of the float differ.
        assert term == pytest.approx(side[mode]["p_factory"], rel=1e-12)
        assert side[mode]["p_transfer"] == 0.0
    assert term > Q.SCENARIOS[0]["max_error"]


@pytest.mark.parametrize("slug", RAN)
def test_precheck_passes_every_record_that_ran(slug):
    decision = PC.decide_record(slug, use_qlx=False)
    assert not decision["stops"] and len(decision["scenarios"]) == len(Q.SCENARIOS)
    results = json.loads((R.CLAIMS / slug / "reproductions" / Q.REPRODUCTION_ID / "results.json").read_text())
    states = decision["counts"]["t_states"] + decision["counts"]["ccz_states"]
    for scenario in results["physical"]:
        assert scenario["tool_counts"]["magic_state_count"] == states
        assert scenario["t_states_per_rotation"] == decision["counts"]["ladder"]
        # The factory term is a part of the failure the run recorded and met the budget.
        checked = next(s for s in decision["scenarios"] if s["scenario_id"] == scenario["scenario_id"])
        assert checked["factory_term"] <= scenario["achieved_error"] <= scenario["error_budget"]


@pytest.mark.parametrize("slug", STOPPED)
def test_committed_directory_gives_the_same_decision(slug):
    repro_dir = R.CLAIMS / slug / "reproductions" / Q.REPRODUCTION_ID
    assert PC.decide_dir(repro_dir, use_qlx=False) == PC.decide_record(slug, use_qlx=False)


def test_attempt_file(tmp_path):
    slug = STOPPED[0]
    source = R.CLAIMS / slug / "reproductions" / Q.REPRODUCTION_ID
    repro_dir = tmp_path / slug / "reproductions" / Q.REPRODUCTION_ID
    shutil.copytree(source, repro_dir, ignore=shutil.ignore_patterns("__pycache__"))
    decision = PC.decide_dir(repro_dir, use_qlx=False)
    written = json.loads(PC.write_attempt(repro_dir, decision).read_text())
    assert written["decided_by"] == "pre-check" and written["kind"] == "attempt"
    assert written["outcome"] == {"status": "stopped", "message": text_of(slug)["qlx_attempt"]["message"]}
    assert written["claim_id"] == slug and written["reproduction_id"] == Q.REPRODUCTION_ID
    assert written["inputs"]["circuit.qasm"] == I.circuit_sha256(I.BY_SLUG[slug])
    assert not (repro_dir / "results.json").exists() and not (repro_dir / "run.json").exists()
    # The build accepts it when the text names the same line and refuses it otherwise.
    repro = next(r for r in BR.REPRODUCTIONS if r["id"] == Q.REPRODUCTION_ID)
    common, text = BR.load_text("common.yaml"), text_of(slug)
    assert BR.build_attempt(I.BY_SLUG[slug], common, text, repro, tmp_path)["outcome"]["message"] == decision["message"]
    text["qlx_attempt"] = {**text["qlx_attempt"], "message": "another line"}
    with pytest.raises(SystemExit, match="attempt.json"):
        BR.build_attempt(I.BY_SLUG[slug], common, text, repro, tmp_path)


def test_tricycle_rate_is_checked_first():
    spec = {**Q.SCENARIOS[1], "p_phys": 2e-3}
    decision = PC.decide("OPENQASM 3.0;\nqubit[1] q;\nt q[0];\n", 0.01, [spec])
    assert decision["stops"] and decision["message"] == PC.TRICYCLE_STOP.format(id=spec["id"], p=1e-3)
