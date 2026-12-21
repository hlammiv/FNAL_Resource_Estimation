"""The cost-table script: its reading of the circuit files, the walking cat arithmetic against
the paper's own numbers, the scenario table, and the runs of the records with two files.

The script is run here on every circuit in a temporary directory. For a record with a committed
results.json the fresh output must equal it, so a change to the script cannot alter a record
without a failing test."""

import hashlib
import json
import math
import re
import subprocess
import sys

import pytest

from qac import instances as I
from qac import logical as L
from qac import registry as R
from qac import reproduce_tables as X
from qac import scenarios as S
from qac import table_scenarios as T
from estimates import common
import _ruling

CAT = T.SCENARIOS[T.IDS.index("walking-cat-q70-ch2")]
SCRIPT = R.HERE / "reproduce_tables.py"
STAGED = ["circuit.qasm", "instance.json", "reproduce.py", "scenarios.json"]
OUTPUTS = ["requirements.lock.txt", "results.json", "run.json"]

# The circuit with more qubits than the tabulated machine holds. The table has no row for it and
# its reproduction has no results.json.
NO_ROW = {"scalar-bubble-8x8-lamm-2026": "walking-cat-q70-ch2: 286 qubits do not fit the 204 of 34xQ70 + 9xCH2"}
# The circuit whose failure estimate is above the budget on the tabulated machine.
ABOVE_BUDGET = {"scalar-bubble-6x6-lamm-2026"}
# Runs of the records with two files, all on the measured file: T gates, syndrome extraction
# cycles, seconds per shot, failure estimate, measurements with feed-forward, conditioned gates.
RUNS = {
    "su2-bt-2p1d-transport-lamm-2026": (83255, 699825, 3877.0305, 0.0072326920300000005, 7680, 15360),
    "four-nucleon-correlator-lamm-2026": (27748, 233244, 1292.17176, 0.0024105657296, 1120, 2240),
    "logdet-staggered-lamm-2026": (16526, 138915, 769.5891, 0.0014356763859999999, 2352, 4704),
    "he4-dipole-hadamard-lamm-2026": (51224, 430579, 2385.40766, 0.0044500112436, 12691, 25382),
    "scalar-bubble-6x6-lamm-2026": (896492, 7535726, 41747.92204, 0.07788138101839999, 4320, 8640),
}
NEW = [i for i in I.INSTANCES if I.has_unitary_variant(i)]
LARGEST_T_COUNT_IN_BUDGET = 115109


def repro_dir(inst):
    return R.CLAIMS / inst.slug / "reproductions" / T.REPRODUCTION_ID


def run_script(inst, tmp_path):
    """Run the script of the source tree beside the staged inputs of one record, in a copy."""
    for name in ("circuit.qasm", "instance.json", "scenarios.json"):
        (tmp_path / name).write_bytes((repro_dir(inst) / name).read_bytes())
    (tmp_path / "reproduce.py").write_bytes(SCRIPT.read_bytes())
    done = subprocess.run([sys.executable, "reproduce.py"], cwd=tmp_path, capture_output=True, text=True)
    results = tmp_path / "results.json"
    return done, json.loads(results.read_text(encoding="utf-8")) if results.exists() else None


def test_variant_is_the_records_circuit():
    """A cost table needs the gate counts only, so it takes the measured file."""
    assert T.CIRCUIT_VARIANT == "measured" and len(NEW) == 6 and set(NO_ROW) | ABOVE_BUDGET | set(RUNS) == {i.slug for i in NEW}


@pytest.mark.parametrize("inst", I.INSTANCES, ids=lambda i: i.slug)
def test_script_reads_the_file_as_logical_py_does(inst):
    text = I.circuit_text(inst, T.CIRCUIT_VARIANT)
    n_qubits, ops = X.parse(text)
    ours_n, ours = L.parse(text)
    assert n_qubits == ours_n and ops == [(op.name, op.qubits, op.bit, op.condition) for op in ours]
    counts = L.logical_counts(text, inst.walk_steps)
    assert X.rotation_depth(n_qubits, ops) == counts["rotation_depth"]
    assert X.classical_control(ops) == L.classical_control_counts(text)
    assert (X.classical_control(ops)["conditioned_gate_count"] > 0) == I.has_unitary_variant(inst)
    assert X.count(ops, "measure") == counts["measurement_count"]
    n_rot = X.count(ops, "rz")
    assert X.T_PER_AND == common.T_PER_TOFFOLI["and"] == 4
    fold = X.T_PER_AND * X.count(ops, "ccx") + X.count(ops, "t") + X.count(ops, "tdg") \
        + n_rot * X.t_per_rotation(n_rot, I.eps_syn(inst))
    # The script folds every ccx of the file at 4 T. The source would count a ccx that erases an
    # AND ancilla at none. No file a record runs holds one since the measured files of Chs. 2, 4 and 5.
    assert fold == pytest.approx(I.tool_fold(inst), rel=1e-12)
    erased = I.erased_toffolis(inst)
    assert fold - X.T_PER_AND * erased == pytest.approx(I.check_counts_match_model(inst)[0], rel=1e-12)
    assert (n_qubits > CAT["logical_qubits"]) == (inst.slug in NO_ROW)


@pytest.mark.parametrize("inst", NEW, ids=lambda i: i.slug)
def test_script_reads_the_unitary_file_too(inst):
    """The unitary file is not what the table is given. Its fold over the measured one is the
    ratio a reproduction on the unitary file states."""
    text = I.circuit_text(inst, "unitary")
    n_qubits, ops = X.parse(text)
    assert ops == [(op.name, op.qubits, op.bit, op.condition) for op in L.parse(text)[1]]
    assert X.classical_control(ops) == {"feed_forward_measurement_count": 0, "conditioned_gate_count": 0}
    measured = X.parse(I.circuit_text(inst))[1]
    in_place = _ruling.IN_PLACE_ANDS.get(inst.slug, 0)
    assert X.count(ops, "ccx") == 2 * X.count(measured, "ccx") - in_place and X.count(ops, "rz") == X.count(measured, "rz")
    assert X.rotation_depth(n_qubits, ops) == L.logical_counts(text, inst.walk_steps)["rotation_depth"]


HEAD = "OPENQASM 3.0;\nqubit[3] q;\nbit m;\nbit[2] c;\n"


def test_both_forms_of_classical_control():
    one = X.parse(HEAD + "ccx q[0], q[1], q[2];\nh q[2];\nm = measure q[2];\nif (m) { cz q[0], q[1]; x q[2]; }\n")[1]
    two = X.parse(HEAD + "ccx q[0], q[1], q[2];\nh q[2];\nc[1] = measure q[2];\n"
                         "if (c[1]) { cz q[0], q[1]; }\nif (c[1]) { x q[2]; }\n")[1]
    assert [op[:2] for op in one] == [op[:2] for op in two] == [("ccx", (0, 1, 2)), ("h", (2,)), ("measure", (2,)),
                                                                ("cz", (0, 1)), ("x", (2,))]
    assert [op[2:] for op in one] == [(None, None), (None, None), (0, None), (None, 0), (None, 0)]
    assert [op[2:] for op in two] == [(None, None), (None, None), (2, None), (None, 2), (None, 2)]
    for ops in (one, two):
        assert X.classical_control(ops) == {"feed_forward_measurement_count": 1, "conditioned_gate_count": 2}
        assert X.count(ops, "ccx") == 1 and X.count(ops, "measure") == 1
    assert X.parse(HEAD + "cy q[0], q[1];\n")[1] == [("cy", (0, 1), None, None)]


@pytest.mark.parametrize("body", [
    "m = measure q[0];\nif (m) { t q[1]; }",                         # a conditioned T gate
    "m = measure q[0];\nif (m) { rz(0.3) q[1]; }",                   # a conditioned rotation
    "m = measure q[0];\nif (m) { ccx q[0], q[1], q[2]; }",           # a conditioned Toffoli
    "m = measure q[0];\nif (m) { c[0] = measure q[1]; }",            # a conditioned measurement
    "if (m) { x q[1]; }",                                            # a bit no measurement has written
    "m = measure q[0];\nif (c[0]) { x q[1]; }",                      # another unwritten bit
    "m = measure q[0];\nif (m) { x q[1]; } else { z q[1]; }",        # else
    "m = measure q[0];\nif (m) { if (m) { x q[1]; } }",              # nested
    "m = measure q[0];\nif (m == 1) { x q[1]; }",                    # not one declared bit
    "m = measure q[0];\nif (m) { x q[1] }",                          # no semicolon in the block
    "m = measure q[0];\nif (m) { }",                                 # an empty block
    "d = measure q[0];",                                             # an undeclared bit
    "bit m;",                                                        # declared twice
    "cu q[0], q[1];",                                                # outside the gate set
    "x q[0]",                                                        # no semicolon
])
def test_refused_statements(body):
    with pytest.raises(ValueError):
        X.parse(HEAD + body + "\n")


def test_rotation_depth_waits_for_the_outcome():
    """A conditioned gate is walked on every outcome and waits for the measured qubit."""
    wait = HEAD + "rz(0.1) q[0];\nrz(0.1) q[0];\nm = measure q[0];\nif (m) { cz q[1], q[2]; }\nrz(0.1) q[1];\n"
    assert X.rotation_depth(*X.parse(wait)) == 3
    assert X.rotation_depth(*X.parse(wait.replace("if (m) { cz q[1], q[2]; }\n", ""))) == 2
    one_qubit = HEAD + "rz(0.1) q[0];\nm = measure q[0];\nif (m) { x q[1]; }\nrz(0.1) q[1];\n"
    assert X.rotation_depth(*X.parse(one_qubit)) == 2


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


def test_range_of_the_table():
    """The machine holds 204 logical qubits. At the budget of the scenarios it carries 115,109
    T gates. Both limits are those of the one tabulated machine with a compiled circuit."""
    assert X.walking_cat(204, 1000, CAT)["physical_qubits"] == 13264
    with pytest.raises(SystemExit, match="205 qubits do not fit the 204"):
        X.walking_cat(205, 1000, CAT)
    assert X.walking_cat(10, LARGEST_T_COUNT_IN_BUDGET, CAT)["achieved_error"] <= CAT["max_error"]
    assert X.walking_cat(10, LARGEST_T_COUNT_IN_BUDGET + 1, CAT)["achieved_error"] > CAT["max_error"]
    for inst in I.INSTANCES:
        above = round(I.circuit_fold(inst)) > LARGEST_T_COUNT_IN_BUDGET
        assert above == (inst.slug in ABOVE_BUDGET or inst.slug in NO_ROW), inst.slug


def test_feed_forward_is_stated_and_adds_nothing():
    plain = X.physical(100, 1000, 20.0, CAT)
    none = X.physical(100, 1000, 20.0, CAT, {"feed_forward_measurement_count": 0, "conditioned_gate_count": 0})
    with_control = X.physical(100, 1000, 20.0, CAT, {"feed_forward_measurement_count": 7, "conditioned_gate_count": 14})
    assert plain == none and "feed-forward" not in plain["synthesis"] and "above the budget" not in plain["synthesis"]
    assert set(with_control["tool_counts"]) - set(plain["tool_counts"]) == {"feed_forward_measurement_count", "conditioned_gate_count"}
    assert with_control["tool_counts"]["feed_forward_measurement_count"] == 7
    assert with_control["tool_counts"]["conditioned_gate_count"] == 14
    assert with_control["synthesis"] == plain["synthesis"] + (
        ". The 7 measurements with feed-forward and the 14 classically controlled Clifford gates of the circuit "
        "add no time and no failure term in this table")
    for key in ("physical_qubits", "runtime_seconds", "achieved_error", "logical_qubits"):
        assert with_control[key] == plain[key]
    above = X.physical(100, LARGEST_T_COUNT_IN_BUDGET + 1, 20.0, CAT)
    assert above["achieved_error"] > above["error_budget"]
    assert above["synthesis"].endswith("from the paper's rates. The failure estimate is above the budget")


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


@pytest.mark.parametrize("inst", I.INSTANCES, ids=lambda i: i.slug)
def test_script_run_equals_the_committed_results(inst, tmp_path):
    """The script as it is now, run beside the staged inputs. It reproduces a committed
    results.json apart from the time stamp and the interpreter, and it stops on the circuit
    that the machine does not hold."""
    done, fresh = run_script(inst, tmp_path)
    committed = repro_dir(inst) / "results.json"
    logical = L.logical_counts(I.circuit_text(inst), inst.walk_steps)
    assert json.dumps(logical, indent=2) in done.stdout and f"hard_operations {round(I.tool_fold(inst))}\n" in done.stdout
    if inst.slug in NO_ROW:
        assert done.returncode == 1 and done.stderr.strip() == NO_ROW[inst.slug]
        assert fresh is None and not committed.exists()
        return
    assert done.returncode == 0 and fresh["logical"] == logical
    assert fresh["inputs"]["sha256"] == I.circuit_sha256(inst, T.CIRCUIT_VARIANT)
    if not committed.exists():
        pytest.skip("not run")
    was = json.loads(committed.read_text(encoding="utf-8"))
    for results in (was, fresh):
        results.pop("generated_at")
        results["tooling"].pop("python")
    assert fresh == was


@pytest.mark.parametrize("inst", NEW, ids=lambda i: i.slug)
def test_runs_of_the_measured_circuits(inst):
    d = repro_dir(inst)
    present = sorted(p.name for p in d.iterdir())
    if inst.slug in NO_ROW:
        assert present == STAGED
        return
    if not (d / "results.json").exists():
        pytest.skip("not run")
    assert present == sorted(STAGED + OUTPUTS)
    results = json.loads((d / "results.json").read_text(encoding="utf-8"))
    n_t, sec, seconds, error, feed_forward, conditioned = RUNS[inst.slug]
    assert results["logical"] == L.logical_counts(I.circuit_text(inst), inst.walk_steps)
    assert results["inputs"]["sha256"] == inst.qasm_sha256 and results["claim_id"] == inst.slug
    assert results["inputs"]["parameters"]["circuit_variant"] == inst.variant
    assert results["derived"]["hard_operations"] == n_t == round(I.circuit_fold(inst))
    assert results["tooling"]["packages"] == {} and (d / "requirements.lock.txt").read_text().strip() == ""
    (p,) = results["physical"]
    counts = p["tool_counts"]
    assert p["scenario_id"] == T.HEADLINE and counts["syndrome_extraction_cycles"] == sec
    assert p["runtime_seconds"] == pytest.approx(seconds, rel=1e-12) and p["achieved_error"] == pytest.approx(error, rel=1e-12)
    assert (p["physical_qubits"], p["factory_qubits"], p["logical_qubits"]) == (13264, 1557, 204)
    assert (counts["feed_forward_measurement_count"], counts["conditioned_gate_count"]) == (feed_forward, conditioned)
    assert {"feed_forward_measurement_count": feed_forward, "conditioned_gate_count": conditioned} \
        == L.classical_control_counts(I.circuit_text(inst))
    assert (p["achieved_error"] > p["error_budget"]) == (inst.slug in ABOVE_BUDGET) == ("above the budget" in p["synthesis"])
    assert f"The {feed_forward} measurements with feed-forward and the {conditioned} classically controlled" in p["synthesis"]
    # the run record, with no trace of the machine
    run = json.loads((d / "run.json").read_text(encoding="utf-8"))
    assert set(run["host"]) == {"platform", "machine"} and run["command"] == "tables-python reproduce.py"
    assert run["executed_by"] == {"name": "Henry Lamm"} and run["reproduction_id"] == T.REPRODUCTION_ID
    for name, key in (("reproduce.py", "entrypoint_sha256"), ("results.json", "results_sha256"),
                      ("requirements.lock.txt", "lockfile_sha256")):
        assert run[key] == hashlib.sha256((d / name).read_bytes()).hexdigest()
    assert (d / "reproduce.py").read_bytes() == SCRIPT.read_bytes()
    for name in STAGED[1:] + OUTPUTS:
        text = (d / name).read_text(encoding="utf-8")
        assert "/home/" not in text and "/Users/" not in text and " @ file:" not in text, name
        assert not re.search(r"[\w.+-]+@[\w-]+\.\w", text), name
