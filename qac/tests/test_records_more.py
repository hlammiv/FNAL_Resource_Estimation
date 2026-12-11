"""The committed bicycle-architecture and cost-table reproductions: staged inputs, logical
counts against ours and the QDK's, the pinned physical numbers, the run record, and the
proposed schema.

Skipped per record when a reproduction has not been run. Rerunning the bicycle one needs
Qiskit and IBM's compiler (see qac/bin/bicycle-python).
"""

import hashlib
import json
import os

import pytest

from qac import bicycle_scenarios as B
from qac import instances as I
from qac import logical as L
from qac import registry as R
from qac import reproduce_bicycle as XB
from qac import table_scenarios as T

KINDS = {
    B.REPRODUCTION_ID: {"module": B, "script": "reproduce_bicycle.py", "command": "bicycle-python reproduce.py"},
    T.REPRODUCTION_ID: {"module": T, "script": "reproduce_tables.py", "command": "tables-python reproduce.py"},
}

# Bicycle compiler 0.3.0 at the pinned commit with Qiskit 2.6.3, in the order of B.IDS:
# (modules, timesteps, T injections, physical qubits, failure probability).
BICYCLE = {
    "su2-bt-2p1d-transport-lamm-2026": [(16, 559104236, 203424, 12746, 0.0048896879821929955),
                                        (16, 288971338, 203424, 30903, 8.212004599932252e-13)],
    "four-nucleon-correlator-lamm-2026": [(4, 217040563, 83604, 3530, 0.001796236412561805),
                                          (4, 87748802, 83604, 21687, 1.2415498999894593e-13)],
    "scalar-de-sitter-step-lamm-2026": [(18, 499180658, 207936, 14282, 0.004416538566277779),
                                        (18, 133423361, 207936, 32439, 2.5781821999891215e-13)],
    "logdet-staggered-lamm-2026": [(2, 157128217, 49542, 1994, 0.001060347940789488),
                                   (2, 83487197, 49542, 20151, 6.950638999914956e-14)],
}
# Cost table of the walking cat machine: (T gates, syndrome extraction cycles, seconds per shot).
TABLES = {
    "su2-bt-2p1d-transport-lamm-2026": (111671, 938684, 5200.30936),
    "four-nucleon-correlator-lamm-2026": (38948, 327389, 1813.73506),
    "scalar-de-sitter-step-lamm-2026": (72661, 610774, 3383.68796),
    "logdet-staggered-lamm-2026": (35342, 297078, 1645.81212),
}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def repro_dir(inst, rid):
    return R.CLAIMS / inst.slug / "reproductions" / rid


@pytest.fixture(scope="module", params=[(i, rid) for rid in KINDS for i in I.INSTANCES],
                ids=lambda p: f"{p[1]}:{p[0].slug}")
def case(request):
    inst, rid = request.param
    if not (repro_dir(inst, rid) / "results.json").exists():
        pytest.skip(f"{rid} not run")
    return inst, rid, json.loads((repro_dir(inst, rid) / "results.json").read_text())


def test_staged_inputs(case):
    inst, rid, _ = case
    d, kind = repro_dir(inst, rid), KINDS[rid]
    assert (d / "circuit.qasm").read_bytes() == inst.qasm_path.read_bytes()
    assert (d / "reproduce.py").read_bytes() == (R.HERE / kind["script"]).read_bytes()
    assert json.loads((d / "scenarios.json").read_text()) == json.loads(json.dumps(kind["module"].SCENARIOS))
    staged = json.loads((d / "instance.json").read_text())
    assert staged["claim_id"] == inst.slug and staged["reproduction_id"] == rid
    assert staged["circuit_sha256"] == inst.qasm_sha256 and staged["eps_syn"] == I.eps_syn(inst)


def test_reproduction_holds_no_local_trace(case):
    inst, rid, _ = case
    d = repro_dir(inst, rid)
    assert sorted(p.name for p in d.iterdir()) == ["circuit.qasm", "instance.json", "reproduce.py",
                                                    "requirements.lock.txt", "results.json", "run.json", "scenarios.json"]
    for name in ("results.json", "run.json", "instance.json", "scenarios.json", "requirements.lock.txt", "reproduce.py"):
        text = (d / name).read_text()
        assert "/home/" not in text and "/Users/" not in text and " @ file:" not in text, name
    run = json.loads((d / "run.json").read_text())
    assert set(run["host"]) == {"platform", "machine"} and run["command"] == KINDS[rid]["command"]
    assert run["reproduction_id"] == rid
    assert run["entrypoint_sha256"] == sha(d / "reproduce.py")
    assert run["results_sha256"] == sha(d / "results.json")
    assert run["lockfile_sha256"] == sha(d / "requirements.lock.txt")


def test_counts_equal_ours_and_the_qdk(case):
    inst, rid, results = case
    assert results["logical"] == L.logical_counts_file(inst.qasm_path, inst.walk_steps)
    assert results["inputs"]["sha256"] == inst.qasm_sha256 and results["claim_id"] == inst.slug
    logical, derived = results["logical"], results["derived"]
    fold = I.hard_operations(logical["toffoli_count"], logical["t_count"], logical["rotation_count"], derived["eps_syn"])
    assert derived["hard_operations"] == round(fold) and derived["eps_syn"] == I.eps_syn(inst)
    qdk = repro_dir(inst, R.REPRODUCTION_ID) / "results.json"
    if qdk.exists():
        other = json.loads(qdk.read_text())
        assert results["logical"] == other["logical"] and results["inputs"] == other["inputs"]
        assert derived["hard_operations"] == other["derived"]["hard_operations"]


def test_bicycle_numbers_of_the_pinned_tool(case):
    inst, rid, results = case
    if rid != B.REPRODUCTION_ID:
        pytest.skip("bicycle reproduction only")
    tooling = results["tooling"]
    assert tooling["built_from_source"] == {"tool": "bicycle-architecture-compiler", "tool_version": B.COMPILER_VERSION,
                                            "repository": B.COMPILER_URL, "commit": B.COMPILER_COMMIT}
    lock = (repro_dir(inst, rid) / "requirements.lock.txt").read_text().split()
    assert set(tooling["packages"]) == set(XB.PINNED)
    for name, version in tooling["packages"].items():
        assert f"{name}=={version}" in lock
    logical = results["logical"]
    physical = results["physical"]
    assert [p["scenario_id"] for p in physical] == list(B.IDS)
    for p, spec, (n_modules, timesteps, t_injections, qubits, error) in zip(physical, B.SCENARIOS, BICYCLE[inst.slug]):
        counts = p["tool_counts"]
        assert (counts["modules"], counts["timesteps"], counts["t_injections"]) == (n_modules, timesteps, t_injections)
        assert p["physical_qubits"] == qubits == p["compute_qubits"] + p["factory_qubits"] and p["memory_qubits"] == 0
        assert p["achieved_error"] == pytest.approx(error, rel=1e-9) and p["achieved_error"] <= p["error_budget"] == spec["max_error"]
        assert n_modules == XB.modules(logical["num_qubits"], 11) and p["logical_qubits"] == 11 * n_modules
        assert (p["compute_qubits"], p["factory_qubits"]) == XB.physical_qubits(n_modules, spec["module"], spec["factory"])
        assert p["runtime_seconds"] == pytest.approx(timesteps * 125e-9, rel=1e-12)
        assert p["code"] == {"family": "bivariate_bicycle", "distance": 18, "distance_source": "imposed",
                             "cycle_time_ns": 1000, "parameters": "two-gross [[288,12,18]]"}
        assert p["architecture"]["physical_error_rate"] == spec["p_phys"]
        # every Toffoli is seven T gates and every other rotation is synthesized
        fixed = 7 * logical["toffoli_count"] + logical["t_count"]
        assert f"{fixed} rotations by pi/4 and {logical['rotation_count']} rotations synthesized" in p["synthesis"]
        assert t_injections > fixed and p["t_states_per_rotation"] == round((t_injections - fixed) / logical["rotation_count"])
    first, second = physical
    assert second["tool_counts"]["timesteps"] < first["tool_counts"]["timesteps"]
    assert second["tool_counts"]["t_injections"] == first["tool_counts"]["t_injections"]
    assert second["physical_qubits"] - first["physical_qubits"] == (18600 + 49) - (463 + 29)


def test_cost_table_numbers(case):
    inst, rid, results = case
    if rid != T.REPRODUCTION_ID:
        pytest.skip("cost-table reproduction only")
    assert results["tooling"]["packages"] == {} and results["tooling"]["published_tables"] == ["https://arxiv.org/abs/2604.19481v1"]
    assert (repro_dir(inst, rid) / "requirements.lock.txt").read_text().strip() == ""
    (p,) = results["physical"]
    n_t, sec, seconds = TABLES[inst.slug]
    assert results["derived"]["hard_operations"] == n_t and p["scenario_id"] == T.HEADLINE
    assert p["tool_counts"]["syndrome_extraction_cycles"] == sec and p["runtime_seconds"] == pytest.approx(seconds, rel=1e-12)
    assert p["physical_qubits"] == 13264 and p["factory_qubits"] == 1557 and p["logical_qubits"] == 204
    assert p["achieved_error"] <= p["error_budget"] and "above the budget" not in p["synthesis"]
    assert p["synthesis"].startswith("cost table, no compilation")
    assert p["code"]["cycle_time_ns"] == pytest.approx(5.54e6) and p["architecture"]["physical_error_rate"] == 1e-4


def test_results_pass_the_proposed_schema_and_not_the_stock_one(case):
    inst, rid, results = case
    jsonschema = pytest.importorskip("jsonschema")
    if not os.environ.get(R.QAC_DIR_ENV):
        pytest.skip(f"${R.QAC_DIR_ENV} is not set")
    checkout = R.qac_checkout()
    with R.assembled_root(checkout) as root:
        schema = json.loads((root / "schemas" / "results.schema.json").read_text())
    assert list(jsonschema.Draft202012Validator(schema).iter_errors(results)) == []
    with R.assembled_root(checkout, stock=True) as root:
        schema = json.loads((root / "schemas" / "results.schema.json").read_text())
    refused = {("/".join(str(x) for x in e.absolute_path), e.validator)
               for e in jsonschema.Draft202012Validator(schema).iter_errors(results)}
    expected = {("", "additionalProperties"), ("tooling", "additionalProperties"), ("tooling/packages", "required"),
                ("inputs", "required"), ("inputs", "additionalProperties")}
    for k in range(len(results["physical"])):
        expected |= {(f"physical/{k}", "additionalProperties"), (f"physical/{k}/architecture", "additionalProperties"),
                     (f"physical/{k}/code", "additionalProperties"), (f"physical/{k}/code/family", "enum")}
    assert refused == expected
