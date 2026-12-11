"""The cost-table script: its reading of the circuit files, the walking cat arithmetic against
the paper's own numbers, and the scenario table."""

import math

import pytest

from qac import instances as I
from qac import logical as L
from qac import registry as R
from qac import reproduce_tables as X
from qac import scenarios as S
from qac import table_scenarios as T

CAT = T.SCENARIOS[T.IDS.index("walking-cat-q70-ch2")]


@pytest.mark.parametrize("inst", I.INSTANCES, ids=lambda i: i.slug)
def test_script_reads_the_file_as_logical_py_does(inst):
    text = inst.qasm_path.read_text(encoding="utf-8")
    n_qubits, ops = X.parse(text)
    ours_n, ours = L.parse(text)
    assert n_qubits == ours_n and ops == [(op.name, op.qubits) for op in ours]
    counts = L.logical_counts(text, inst.walk_steps)
    assert X.rotation_depth(n_qubits, ops) == counts["rotation_depth"]
    n_rot = X.count(ops, "rz")
    fold = X.T_PER_TOFFOLI * X.count(ops, "ccx") + X.count(ops, "t") + X.count(ops, "tdg") \
        + n_rot * X.t_per_rotation(n_rot, I.eps_syn(inst))
    assert fold == pytest.approx(I.check_counts_match_model(inst)[0], rel=1e-12)
    assert n_qubits <= CAT["logical_qubits"]


def test_walking_cat_table_is_the_papers():
    """arXiv:2604.19481v1: Table 5 total, Table 1 logical qubits, Sec. V.1 and V.2 block sizes."""
    assert sum(CAT["qubits"].values()) == 13264
    assert CAT["logical_qubits"] == CAT["memory_blocks"] * 6 == 204
    assert CAT["qubits"]["memory"] == CAT["memory_blocks"] * (3 * 70 + 10)
    assert CAT["qubits"]["magic"] == CAT["factories"] * (3 * 54 + 11)
    assert CAT["sec_poc"] * CAT["poc_ns"] == pytest.approx(5.54e6)
    assert CAT["max_error"] == S.QAC_BUDGET and CAT["sources"] == ["https://arxiv.org/abs/2604.19481v1"]


def test_walking_cat_reproduces_the_papers_run_time():
    """Table 29: 4,132,048 T gates take 34,733,136 SEC and 53.5 hours on this machine."""
    out = X.walking_cat(40, CAT["calibration"]["t_gates"], CAT)
    assert out["counts"]["syndrome_extraction_cycles"] == CAT["calibration"]["sec"]
    assert out["runtime_seconds"] / 3600 == pytest.approx(53.5, abs=0.05)
    assert out["physical_qubits"] == 13264 and out["factory_qubits"] == 1557


def test_walking_cat_failure_terms():
    out = X.walking_cat(18, 1000, CAT)
    counts = out["counts"]
    sec = math.ceil(1000 * 34733136 / 4132048)
    assert counts["syndrome_extraction_cycles"] == sec
    assert counts["error_from_factories"] == pytest.approx(500 * 7.2e-8)
    assert counts["error_from_memory"] == pytest.approx(sec * (34 * 9.71e-11 + 9 * 3.03e-10))
    assert counts["error_from_measurements"] == pytest.approx(2000 * 1e-10)
    assert out["achieved_error"] == pytest.approx(sum(v for k, v in counts.items() if k.startswith("error_from")))
    with pytest.raises(SystemExit):
        X.walking_cat(205, 1000, CAT)


def test_registration():
    assert T.REPRODUCTION_ID > "tour-de-gross-2026-12" and T.HEADLINE == T.IDS[0]
    assert R.INTERPRETERS[T.REPRODUCTION_ID] == "tables-python" and (R.BIN / "tables-python").exists()
    assert set(X.MODELS) == {s["model"] for s in T.SCENARIOS}
