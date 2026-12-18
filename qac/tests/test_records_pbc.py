"""The committed Pauli-based-computation reproductions: staged inputs, logical counts against
ours and the QDK's, the pinned schedule of the compiler, the run record, and the proposed
schema.

Skipped per record when the reproduction has not been run. Rerunning one needs the compiler's
source and Python (see qac/bin/pbc-python) and takes hours for the larger circuits.
"""

import hashlib
import json
import os

import pytest

from qac import instances as I
from qac import logical as L
from qac import pbc_scenarios as P
from qac import registry as R
from qac import reproduce_pbc as X

# Compiler at the pinned commit: (pieces, T-like after lowering, depth, makespan in cycles of
# the headline scenario, T gates per rotation).
PINNED = {
    "su2-bt-2p1d-transport-lamm-2026": (6, 177024, 12420, 673632, 46),
    "four-nucleon-correlator-lamm-2026": (1, 69394, 19117, 465563, 44),
    "scalar-de-sitter-step-lamm-2026": (8, 165696, 8315, 912907, 46),
    "logdet-staggered-lamm-2026": (1, 41056, 13019, 262613, 38),
}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def repro_dir(inst, rid=P.REPRODUCTION_ID):
    return R.CLAIMS / inst.slug / "reproductions" / rid


@pytest.fixture(scope="module", params=I.INSTANCES, ids=lambda i: i.slug)
def inst(request):
    if not (repro_dir(request.param) / "results.json").exists():
        pytest.skip("PBC reproduction not run")
    return request.param


@pytest.fixture(scope="module")
def results(inst):
    return json.loads((repro_dir(inst) / "results.json").read_text())


def test_staged_inputs(inst):
    d = repro_dir(inst)
    assert (d / "circuit.qasm").read_bytes() == inst.qasm_path.read_bytes()
    assert (d / "reproduce.py").read_bytes() == (R.HERE / "reproduce_pbc.py").read_bytes()
    assert json.loads((d / "scenarios.json").read_text()) == json.loads(json.dumps(P.SCENARIOS))
    staged = json.loads((d / "instance.json").read_text())
    assert staged["claim_id"] == inst.slug and staged["reproduction_id"] == P.REPRODUCTION_ID
    assert staged["circuit_sha256"] == inst.qasm_sha256 and staged["eps_syn"] == I.eps_syn(inst)


def test_reproduction_holds_no_local_trace(inst):
    d = repro_dir(inst)
    assert sorted(p.name for p in d.iterdir()) == ["circuit.qasm", "instance.json", "reproduce.py",
                                                    "requirements.lock.txt", "results.json", "run.json", "scenarios.json"]
    for name in ("results.json", "run.json", "instance.json", "scenarios.json", "requirements.lock.txt", "reproduce.py"):
        text = (d / name).read_text()
        assert "/home/" not in text and "/Users/" not in text and " @ file:" not in text, name
    run = json.loads((d / "run.json").read_text())
    assert set(run["host"]) == {"platform", "machine"} and run["command"] == "pbc-python reproduce.py"
    assert run["reproduction_id"] == P.REPRODUCTION_ID and run["python"].startswith("3.13.")
    assert run["entrypoint_sha256"] == sha(d / "reproduce.py")
    assert run["results_sha256"] == sha(d / "results.json")
    assert run["lockfile_sha256"] == sha(d / "requirements.lock.txt")


def test_counts_equal_ours_and_the_qdk(inst, results):
    assert results["logical"] == L.logical_counts_file(inst.qasm_path, inst.walk_steps)
    assert results["inputs"]["sha256"] == inst.qasm_sha256 and results["claim_id"] == inst.slug
    qdk = json.loads((repro_dir(inst, R.REPRODUCTION_ID) / "results.json").read_text())
    assert results["logical"] == qdk["logical"] and results["inputs"] == qdk["inputs"]
    assert results["derived"]["hard_operations"] == qdk["derived"]["hard_operations"]


def test_pinned_tool_and_lockfile(inst, results):
    tooling = results["tooling"]
    assert tooling["built_from_source"] == {"tool": "ionq-qldpc-compiler", "tool_version": f"git {P.COMPILER_COMMIT[:7]}",
                                            "repository": P.COMPILER_URL, "commit": P.COMPILER_COMMIT}
    lock = (repro_dir(inst) / "requirements.lock.txt").read_text().split()
    assert set(tooling["packages"]) == set(X.PINNED)
    for name, version in tooling["packages"].items():
        assert f"{name}=={version}" in lock
    assert "ortools==9.15.6755" in lock


def test_schedule_numbers_of_the_pinned_tool(inst, results):
    physical = results["physical"]
    assert [p["scenario_id"] for p in physical] == list(P.IDS)
    pieces, t_like, depth, makespan, per_rotation = PINNED[inst.slug]
    head = physical[P.IDS.index(P.HEADLINE)]
    counts = head["tool_counts"]
    assert (counts["pieces"], counts["t_like"], counts["depth"], counts["makespan_cycles"]) == (pieces, t_like, depth, makespan)
    assert head["t_states_per_rotation"] == per_rotation
    for p, spec in zip(physical, P.SCENARIOS):
        c = p["tool_counts"]
        assert p["scope"] == "logical_schedule" and "physical_qubits" not in p and "architecture" not in p
        assert (c["factories"], c["period_cycles"], p["code"]["distance"]) == (spec["factories"], spec["period_cycles"], spec["distance"])
        assert p["runtime_seconds"] == pytest.approx(c["makespan_cycles"] * 1e-6, rel=1e-12)
        assert (c["pieces"], c["t_like"], c["depth"]) == (pieces, t_like, depth)
        assert c["batches"] == sum(c[f"batches_tier{k}"] for k in range(4)) >= -(-c["t_like_simplified"] // spec["factories"])
        assert c["depth"] <= c["asap_depth"] <= c["greedy_depth"]
        # batches run one after another, each taking at least one factory period
        assert c["makespan_cycles"] >= (c["batches"] - c["pieces"]) * spec["period_cycles"]
    by = {p["scenario_id"]: p["tool_counts"]["makespan_cycles"] for p in physical}
    for f, period in P.REGIMES:
        assert by[f"pbc-f{f}-p{period}-d13"] >= by[f"pbc-f{f}-p{period}-d8"]
    assert by["pbc-f30-p10-d13"] <= by["pbc-f10-p10-d13"] <= by["pbc-f10-p50-d13"] <= by["pbc-f10-p100-d13"] <= by["pbc-f4-p100-d13"]


def test_results_pass_the_proposed_schema_and_not_the_stock_one(results):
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
        expected |= {(f"physical/{k}", "additionalProperties"), (f"physical/{k}", "required"),
                     (f"physical/{k}/code", "additionalProperties"), (f"physical/{k}/code/family", "enum")}
    assert refused == expected
