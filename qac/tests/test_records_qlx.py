"""The committed QLX reproductions: staged inputs, Tier 0 counts against ours and the QDK's,
the physical numbers of the pinned image, the run record, and the proposed schema.

Skipped per record when the reproduction has not been run. Rerunning one needs the QLX
container image (`python -m qac.registry execute --reproduction qlx-2026-12`).

The four older records were run inside the container with the script of that time, and they
keep it. The records of Chs. 3 and 8 were run with the script of today on a 32-core workstation
without docker, on the files of the image outside the container (qac/bin/qlx-python).
"""

import hashlib
import json
import math
import os
import re

import pytest

from qac import instances as I
from qac import logical as L
from qac import qlx_scenarios as Q
from qac import registry as R
from qac import reproduce_qlx as X

QLX_VERSION = "0.1.0"
OLDER = ("su2-bt-2p1d-transport-lamm-2026", "four-nucleon-correlator-lamm-2026",
         "scalar-de-sitter-step-lamm-2026", "logdet-staggered-lamm-2026")
OLDER_SCRIPT_SHA256 = "2105b69f380775ff260d38a15de4f946c790d1fae9973f9988b42d4b8e25daeb"

# (physical qubits, seconds per shot, code distance, "n×CCZ, m×T") from the pinned image, in the order of Q.IDS.
PINNED = {
    "su2-bt-2p1d-transport-lamm-2026": [(269520, 0.256506, 17, "2×CCZ, 8×T"), (241408, 282.252, 17, "3×CCZ, 7×T"),
                                        (123136, 282.252, 11, "3×CCZ, 7×T")],
    "four-nucleon-correlator-lamm-2026": [(92476, 0.090891, 15, "1×CCZ, 9×T"), (75824, 87.962, 15, "2×CCZ, 8×T"),
                                          (55088, 87.962, 9, "2×CCZ, 8×T")],
    "scalar-de-sitter-step-lamm-2026": [(275448, 0.220328, 17, "10×T"), (275448, 220.328, 17, "10×T"),
                                        (115704, 220.328, 9, "10×T")],
    "logdet-staggered-lamm-2026": [(91084, 0.040838, 13, "4×CCZ, 6×T"), (40052, 52.526, 13, "5×CCZ, 5×T"),
                                   (31412, 52.526, 7, "5×CCZ, 5×T")],
    "he4-dipole-hadamard-lamm-2026": [(205480, 0.07393, 15, "9×CCZ, 1×T"), (102340, 100.815, 15, "9×CCZ, 1×T"),
                                      (41284, 100.815, 9, "9×CCZ, 1×T")],
}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def repro_dir(inst, rid=Q.REPRODUCTION_ID):
    return R.CLAIMS / inst.slug / "reproductions" / rid


@pytest.fixture(scope="module", params=I.INSTANCES, ids=lambda i: i.slug)
def inst(request):
    if not (repro_dir(request.param) / "results.json").exists():
        pytest.skip("QLX reproduction not run")
    return request.param


@pytest.fixture(scope="module")
def results(inst):
    return json.loads((repro_dir(inst) / "results.json").read_text())


@pytest.fixture(scope="module")
def circuit(inst):
    """(text, gates, steps) of the staged circuit, read by the script of today."""
    text = (repro_dir(inst) / "circuit.qasm").read_text(encoding="utf-8")
    _, ops = X.parse(text)
    staged = json.loads((repro_dir(inst) / "instance.json").read_text())
    return text, ops, X.segments(text, ops, staged.get("assembly"))


def test_staged_inputs(inst):
    d = repro_dir(inst)
    assert (d / "circuit.qasm").read_bytes() == I.circuit_bytes(inst, Q.CIRCUIT_VARIANT)
    if inst.slug in OLDER:
        assert sha(d / "reproduce.py") == OLDER_SCRIPT_SHA256       # the script these four were run with
    else:
        assert (d / "reproduce.py").read_bytes() == (R.HERE / "reproduce_qlx.py").read_bytes()
    assert json.loads((d / "scenarios.json").read_text()) == json.loads(json.dumps(Q.SCENARIOS))
    staged = json.loads((d / "instance.json").read_text())
    assert staged["claim_id"] == inst.slug and staged["reproduction_id"] == Q.REPRODUCTION_ID
    assert staged["circuit_sha256"] == I.circuit_sha256(inst, Q.CIRCUIT_VARIANT) and staged["eps_syn"] == I.eps_syn(inst)
    assert staged.get("variant", "measured") == "measured"           # QLX runs the record's own circuit


def test_reproduction_holds_no_local_trace(inst):
    d = repro_dir(inst)
    for name in ("results.json", "run.json", "instance.json", "scenarios.json", "requirements.lock.txt", "reproduce.py"):
        text = (d / name).read_text()
        assert "/home/" not in text and "/Users/" not in text and " @ file:" not in text, name
    run = json.loads((d / "run.json").read_text())
    assert set(run["host"]) == {"platform", "machine"} and run["command"] == "qlx-python reproduce.py"


def test_tier0_counts_equal_ours_and_the_qdk(inst, results):
    """QLX's Tier 0 counts of qubits, T gates, rotations, CCZ gates and measurements equal our
    count of the same file. The rotation depth is the script's own walk, since QLX gives none."""
    text = I.circuit_text(inst, Q.CIRCUIT_VARIANT)
    assert results["logical"] == L.logical_counts(text, inst.walk_steps)
    assert results["inputs"]["sha256"] == I.circuit_sha256(inst, Q.CIRCUIT_VARIANT) and results["claim_id"] == inst.slug
    qdk = repro_dir(inst, R.REPRODUCTION_ID) / "results.json"
    if qdk.exists():
        other = json.loads(qdk.read_text())
        if other["inputs"]["sha256"] != results["inputs"]["sha256"]:
            pytest.skip("the QDK reproduction ran another variant of the circuit")
        # On a file with feed-forward the QDK walks a conditioned gate on a drawn outcome, so
        # its rotation depth is not ours (qac/logical.py). Every other field must agree.
        skip = set() if inst.slug in OLDER else {"rotation_depth"}
        assert {k: v for k, v in results["logical"].items() if k not in skip} == \
               {k: v for k, v in other["logical"].items() if k not in skip}
        assert results["derived"]["hard_operations"] == other["derived"]["hard_operations"]
        assert results["inputs"] == other["inputs"]


def test_tooling_names_the_image(inst, results):
    tooling = results["tooling"]
    image = Q.IMAGE if inst.slug in OLDER else Q.IMAGE_OUTSIDE
    assert tooling["container"] == {"tool": "qlx", "tool_version": QLX_VERSION, "image": image, "image_id": Q.IMAGE_ID}
    assert set(tooling["packages"]) == set(X.PINNED) and tooling["python"].startswith("3.10.")
    lock = (repro_dir(inst) / "requirements.lock.txt").read_text().split()
    for name, version in tooling["packages"].items():
        assert f"{name}=={version}" in lock
    # The same pip packages in every record, inside the container or outside it. Two versions
    # of pip list them in a different order.
    first = repro_dir(I.BY_SLUG[OLDER[0]]) / "requirements.lock.txt"
    if first.exists():
        assert sorted(lock) == sorted(first.read_text().split())


def test_fold_of_the_counts(inst, results):
    logical, derived = results["logical"], results["derived"]
    fold = I.hard_operations(logical["toffoli_count"], logical["t_count"], logical["rotation_count"], derived["eps_syn"])
    assert derived["hard_operations"] == round(fold) and derived["eps_syn"] == I.eps_syn(inst)


def test_physical_numbers_of_the_pinned_image(inst, results):
    physical = results["physical"]
    assert [p["scenario_id"] for p in physical] == list(Q.IDS)
    n = results["logical"]["num_qubits"]
    ladder = math.ceil(X.t_per_rotation(results["logical"]["rotation_count"], results["derived"]["eps_syn"]))
    assert len(PINNED[inst.slug]) == len(Q.SCENARIOS)
    for p, spec, (qubits, seconds, distance, factories) in zip(physical, Q.SCENARIOS, PINNED[inst.slug]):
        assert (p["physical_qubits"], p["code"]["distance"], p["factories"]) == (qubits, distance, factories), p["scenario_id"]
        assert p["runtime_seconds"] == pytest.approx(seconds, rel=1e-12), p["scenario_id"]
        assert p["physical_qubits"] == p["compute_qubits"] + p["factory_qubits"] and p["memory_qubits"] == 0
        assert p["achieved_error"] <= p["error_budget"] == spec["max_error"]
        assert p["code"] == {"family": "surface", "distance": distance, "distance_source": "selected_by_tool",
                             "cycle_time_ns": spec["cycle_time_ns"]}
        assert p["logical_qubits"] == spec["compute_tiles_per_qubit"] * n and p["t_states_per_rotation"] == ladder
        assert p["compute_qubits"] == p["logical_qubits"] * (2 * distance ** 2 - 1)      # rotated surface code tiles
        assert sum(int(k) for k in re.findall(r"(\d+)×", p["factories"])) == spec["factories"]
        assert ("CCZ" in p["factories"]) == (results["logical"]["toffoli_count"] > 0)
        assert p["architecture"]["physical_error_rate"] == spec["p_phys"]
        assert p["architecture"]["reaction_time_ns"] == spec["reaction_time_ns"]
    for p, spec in zip(physical, Q.SCENARIOS):
        rounds = p["runtime_seconds"] * 1e9 / spec["cycle_time_ns"]
        assert abs(rounds - round(rounds)) < 1e-6      # a whole number of code cycles


def test_atom_scenarios_against_the_surface_one(inst, results):
    """Without Toffoli gates the tricycle blocks are not used, so the atom scenario is the first
    one on a clock a thousand times slower. With them the factory qubits drop, since a tricycle
    block is far smaller than a catalysed factory. Erasure conversion lowers the distance."""
    surface, atoms, erasure = results["physical"]
    assert atoms["code"]["distance"] == surface["code"]["distance"] > erasure["code"]["distance"]
    assert atoms["compute_qubits"] == surface["compute_qubits"] > erasure["compute_qubits"]
    assert erasure["runtime_seconds"] == atoms["runtime_seconds"] and erasure["factories"] == atoms["factories"]
    if results["logical"]["toffoli_count"] == 0:
        assert atoms["physical_qubits"] == surface["physical_qubits"]
        assert atoms["runtime_seconds"] == pytest.approx(1000 * surface["runtime_seconds"], rel=1e-12)
        assert "tricycle" in atoms["synthesis"]       # the device is described even where it idles
    else:
        assert atoms["factory_qubits"] < surface["factory_qubits"]
        assert "tricycle [[84,6]]" in atoms["synthesis"] and "130 rounds" in atoms["synthesis"]
        assert "catalysed CCZ factories at distances 15 and 27" in surface["synthesis"]


def test_large_circuits_are_scheduled_in_pieces(inst, results, circuit):
    text = results["physical"][0]["synthesis"]
    cut = re.search(r"scheduled in (\d+) consecutive pieces", text)
    _, ops, parts = circuit
    ladder = results["physical"][0]["t_states_per_rotation"]
    plan = X.plan(parts, ladder, Q.SCENARIOS[0]["max_tasks_per_piece"])
    assert (int(cut.group(1)) if cut else 1) == sum(times for _, times in plan)
    assert f"T ladders of {ladder} T gates" in text
    steps = re.search(r"pieces cut at the step boundaries, (\d+) of them distinct", text)
    if inst.assembly is None:
        assert steps is None and parts == [(ops, 1)]
    else:
        # one step is scheduled once and counted as often as it occurs
        assert int(steps.group(1)) == len(plan) and parts[0][1] == inst.walk_steps
        assert sum(times for _, times in plan) == inst.walk_steps * (len(plan) - 1) + 1


def test_feed_forward_is_recorded(inst, results, circuit):
    """A circuit with feed-forward: every scenario states how many measurements and conditioned
    gates the kernel held, and they equal our count of the file. Without any, nothing is added."""
    text, ops, _ = circuit
    ours = L.classical_control_counts(text)
    for p in results["physical"]:
        if ours["conditioned_gate_count"] == 0:
            assert "tool_counts" not in p and "feed-forward" not in p["synthesis"]
            continue
        counts = p["tool_counts"]
        assert {key: counts[key] for key in ours} == ours
        kernel = X.classical_control(ops)
        assert {key: counts[key] for key in kernel} == kernel
        assert set(counts) == set(kernel) | {"scheduled_product_measurements", "magic_state_count",
                                             "scheduled_state_productions", "scheduled_state_injections"}
        # What the schedule itself holds. Every T and CCZ state is produced. QLX's scheduler loses
        # a qubit after it has been the target of a two-qubit gate, so some measurements and some
        # injections have no task (see the script). The sentence in `synthesis` gives both numbers.
        logical = results["logical"]
        states = logical["ccz_count"] + logical["t_count"] + p["t_states_per_rotation"] * logical["rotation_count"]
        assert counts["magic_state_count"] == counts["scheduled_state_productions"] == states
        assert 0 < counts["scheduled_state_injections"] <= states
        assert 0 <= counts["scheduled_product_measurements"] <= len(X.kept_measurements(ops)) == ours["feed_forward_measurement_count"]
        assert (f"The schedule holds {counts['scheduled_product_measurements']} of these measurements and "
                f"{counts['scheduled_state_injections']} of the {states} injections of a T or CCZ state as tasks") in p["synthesis"]
        assert (f"The {ours['feed_forward_measurement_count']} measurements with feed-forward are non-destructive Z "
                "measurements") in p["synthesis"]
        assert f"The {ours['conditioned_gate_count']} classically controlled Clifford gates" in p["synthesis"]
        assert "no wait for the outcome and no reaction time" in p["synthesis"]
    if ours["conditioned_gate_count"]:
        # every measurement of the file is in the kernel: those with feed-forward and the final readout
        assert results["logical"]["measurement_count"] >= ours["feed_forward_measurement_count"]
        assert inst.slug not in OLDER


def test_run_record(inst):
    d = repro_dir(inst)
    run = json.loads((d / "run.json").read_text())
    assert run["reproduction_id"] == Q.REPRODUCTION_ID and run["python"].startswith("3.10.")
    assert run["entrypoint_sha256"] == sha(d / "reproduce.py")
    assert run["results_sha256"] == sha(d / "results.json")
    assert run["lockfile_sha256"] == sha(d / "requirements.lock.txt")


def test_results_pass_the_proposed_schema_and_not_the_stock_one(inst, results):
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
    for k in range(len(Q.IDS)):
        expected |= {(f"physical/{k}", "additionalProperties"), (f"physical/{k}/architecture", "additionalProperties")}
    assert refused == expected
