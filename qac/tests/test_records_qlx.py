"""The committed QLX reproductions: staged inputs, Tier 0 counts against ours and the QDK's,
the physical numbers of the pinned image, the run record, and the proposed schema.

Skipped per record when the reproduction has not been run. Rerunning one needs the QLX
container image (`python -m qac.registry execute --reproduction qlx-2026-12`).

Every record holds the script of today, which corrects the qubits QLX loses after a gadget on
two or three qubits (qac/reproduce_qlx.py). All five were run with it on a 32-core workstation
without docker, on the files of the image outside the container (qac/bin/qlx-python). The
figures of a scenario are the corrected ones. Those of QLX as shipped are in qac/side_runs.json,
from runs of the same script with QLX_AS_SHIPPED=1. For the Ch. 7 record they are pinned here to
the results it held before the correction. The records of Chs. 2 and 4 were run on their
measured files on 2026-12-20, and their pins are the as-shipped figures of those runs, which
have no earlier result. The Ch. 5 pins are those of the second-order circuit, from a side run of
2026-12-22.

The script places the tasks of the scheduler itself, with the rule of QLX's list scheduler, and
every record holds how much of that was checked against QLX in its run.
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

from _ruling import check_script, t_per_toffoli

QLX_VERSION = "0.1.0"
# The record whose circuit has no measurement with feed-forward.
OLDER = ("scalar-de-sitter-step-lamm-2026",)

# (physical qubits, seconds per shot, code distance, "n×CCZ, m×T") from the pinned image with the
# correction of the script, in the order of Q.IDS.
PINNED = {
    "su2-bt-2p1d-transport-lamm-2026": [(269520, 0.24901, 17, "2×CCZ, 8×T"), (241408, 277.379, 17, "3×CCZ, 7×T"),
                                        (123136, 277.379, 11, "3×CCZ, 7×T")],
    "four-nucleon-correlator-lamm-2026": [(84412, 0.078126, 13, "1×CCZ, 9×T"), (72952, 79.381, 13, "1×CCZ, 9×T"),
                                          (60280, 79.381, 9, "1×CCZ, 9×T")],
    "scalar-de-sitter-step-lamm-2026": [(275448, 0.22033, 17, "10×T"), (275448, 220.33, 17, "10×T"),
                                        (146424, 220.33, 11, "10×T")],
    "logdet-staggered-lamm-2026": [(84816, 0.031784, 13, "3×CCZ, 7×T"), (45244, 38.242, 13, "4×CCZ, 6×T"),
                                   (36604, 38.242, 7, "4×CCZ, 6×T")],
    "he4-dipole-hadamard-lamm-2026": [(205480, 0.065023, 15, "9×CCZ, 1×T"), (102340, 95.086, 15, "9×CCZ, 1×T"),
                                      (41284, 95.086, 9, "9×CCZ, 1×T")],
}
# The same for QLX as shipped. For the Ch. 7 record these are the results it held before the
# correction, from a run of the earlier script inside the container. The Ch. 3 circuit changed with
# the ruling of 2026-12-19 after those runs, the records of Chs. 2, 4 and 5 run measured files
# since 2026-12-20, and the Ch. 5 circuit is second order since 2026-12-22. Their rows are the
# as-shipped figures of the runs on the new circuits, which have no earlier result.
AS_SHIPPED = {
    "su2-bt-2p1d-transport-lamm-2026": [(269520, 0.248884, 17, "2×CCZ, 8×T"), (241408, 277.254, 17, "3×CCZ, 7×T"),
                                        (123136, 277.254, 11, "3×CCZ, 7×T")],
    "four-nucleon-correlator-lamm-2026": [(84412, 0.078125, 13, "1×CCZ, 9×T"), (72952, 79.375, 13, "1×CCZ, 9×T"),
                                          (60280, 79.375, 9, "1×CCZ, 9×T")],
    "scalar-de-sitter-step-lamm-2026": [(275448, 0.220328, 17, "10×T"), (275448, 220.328, 17, "10×T"),
                                        (115704, 220.328, 9, "10×T")],
    "logdet-staggered-lamm-2026": [(84816, 0.031774, 13, "3×CCZ, 7×T"), (45244, 38.236, 13, "4×CCZ, 6×T"),
                                   (36604, 38.236, 7, "4×CCZ, 6×T")],
    "he4-dipole-hadamard-lamm-2026": [(205480, 0.063208, 15, "9×CCZ, 1×T"), (102340, 93.404, 15, "9×CCZ, 1×T"),
                                      (41284, 93.404, 9, "9×CCZ, 1×T")],
}
# Failure probability of QLX as shipped in the results the records held before, same order.
AS_SHIPPED_ERROR = {
    "su2-bt-2p1d-transport-lamm-2026": [0.0032882596025024004, 0.003437593821920001, 0.0022582693763642755],
    "four-nucleon-correlator-lamm-2026": [0.009298274841984, 0.0094332165872, 0.0015185473236872388],
    "scalar-de-sitter-step-lamm-2026": [0.0033358332600000005, 0.0033358332600000005, 0.008812566906080208],
    "logdet-staggered-lamm-2026": [0.0020290547681664005, 0.00237788043312, 0.007403200687522698],
    "he4-dipole-hadamard-lamm-2026": [0.002059948815731201, 0.0030195215162100012, 0.0024560595538408382],
}
# (tasks scheduled as shipped, tasks required, state injections scheduled as shipped, states,
#  gates in the gate term as shipped, gates of the circuit). The same in every scenario.
TASKS = {
    "su2-bt-2p1d-transport-lamm-2026": (202769, 236960, 52431, 65152, 82410, 110176),
    "four-nucleon-correlator-lamm-2026": (62560, 66127, 24268, 24512, 13998, 17321),
    "scalar-de-sitter-step-lamm-2026": (116586, 154368, 36447, 73344, 8842, 9984),
    "logdet-staggered-lamm-2026": (37467, 40155, 9660, 9744, 18137, 20741),
    "he4-dipole-hadamard-lamm-2026": (134513, 149641, 12159, 13156, 109900, 125027),
}


# QLX as shipped on the circuits of the records, from qac/side_runs.json.
SIDE = json.loads((R.HERE / "side_runs.json").read_text(encoding="utf-8"))["qlx"]["as_shipped"]["records"]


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
    check_script(d, R.HERE / "reproduce_qlx.py")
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
        if t_per_toffoli(results) == t_per_toffoli(other):
            assert results["derived"]["hard_operations"] == other["derived"]["hard_operations"]
        assert results["inputs"] == other["inputs"]


def test_tooling_names_the_image(inst, results):
    tooling = results["tooling"]
    # the version says that the script corrected the tool, and the image that it ran outside the container
    assert X.CORRECTION == "lost qubits corrected at run time by reproduce.py"
    assert tooling["container"] == {"tool": "qlx", "tool_version": f"{QLX_VERSION}, {X.CORRECTION}",
                                    "image": Q.IMAGE_OUTSIDE, "image_id": Q.IMAGE_ID}
    assert set(tooling["packages"]) == set(X.PINNED) and tooling["python"].startswith("3.10.")
    lock = (repro_dir(inst) / "requirements.lock.txt").read_text().split()
    for name, version in tooling["packages"].items():
        assert f"{name}=={version}" in lock
    # The same pip packages in every record.
    first = repro_dir(I.BY_SLUG[OLDER[0]]) / "requirements.lock.txt"
    if first.exists():
        assert sorted(lock) == sorted(first.read_text().split())


def test_fold_of_the_counts(inst, results):
    logical, derived = results["logical"], results["derived"]
    fold = I.hard_operations(logical["toffoli_count"], logical["t_count"], logical["rotation_count"], derived["eps_syn"],
                             t_per_toffoli(results))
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
    kernel = X.classical_control(ops)
    for p in results["physical"]:
        counts = p["tool_counts"]
        if ours["conditioned_gate_count"] == 0:
            assert not set(counts) & set(ours) and "feed-forward" not in p["synthesis"] and kernel == {}
            continue
        assert {key: counts[key] for key in ours} == ours
        assert {key: counts[key] for key in kernel} == kernel
        assert counts["scheduled_product_measurements"] == len(X.kept_measurements(ops)) == ours["feed_forward_measurement_count"]
        assert (f"The {ours['feed_forward_measurement_count']} measurements with feed-forward are non-destructive Z "
                "measurements") in p["synthesis"]
        assert f"The {ours['conditioned_gate_count']} classically controlled Clifford gates" in p["synthesis"]
        assert "no wait for the outcome and no reaction time" in p["synthesis"]
    if ours["conditioned_gate_count"]:
        # every measurement of the file is in the kernel: those with feed-forward and the final readout
        assert results["logical"]["measurement_count"] >= ours["feed_forward_measurement_count"]
        assert inst.slug not in OLDER


CORRECTED_KEYS = {"magic_state_count", "required_tasks", "scheduled_tasks", "scheduled_state_productions",
                  "scheduled_state_injections", "scheduled_product_measurements", "code_cycles", "gate_term_gates"}
CHECK_KEYS = {"entries_checked_against_tool", "placements_checked_against_tool"}
AS_SHIPPED_KEYS = {"scheduled_tasks", "gate_term_gates", "scheduled_state_productions", "scheduled_state_injections",
                   "scheduled_product_measurements", "code_distance", "physical_qubits", "code_cycles",
                   "runtime_seconds", "achieved_error"}


def test_every_task_is_scheduled(inst, results, circuit):
    """The corrected schedule of every scenario holds the tasks the circuit requires, counted
    here from the circuit file: one injection and one production for every T and CCZ state, one
    product measurement for every measurement with feed-forward, and every Clifford task. The
    gate term is summed over the gates of the circuit."""
    text, ops, parts = circuit
    logical = results["logical"]
    for p, spec in zip(results["physical"], Q.SCENARIOS):
        counts = p["tool_counts"]
        ladder = p["t_states_per_rotation"]
        states = logical["ccz_count"] + logical["t_count"] + ladder * logical["rotation_count"]
        assert set(counts) == CORRECTED_KEYS | CHECK_KEYS | set(X.classical_control(ops))
        assert counts["magic_state_count"] == counts["scheduled_state_injections"] == counts["scheduled_state_productions"] == states
        required = dict.fromkeys(X.required_tasks([], ladder), 0)
        gates = 0
        for piece, times in X.plan(parts, ladder, spec["max_tasks_per_piece"]):
            for task, number in X.required_tasks(piece, ladder).items():
                required[task] += times * number
            gates += times * sum(X.required_gates(logical["num_qubits"], piece).values())
        assert counts["required_tasks"] == counts["scheduled_tasks"] == sum(required.values())
        assert counts["scheduled_product_measurements"] == required["fabric.measure_product"]
        assert required["fabric.inject"] == required["fabric.produce_resource"] == states
        assert counts["gate_term_gates"] == gates
        assert counts["code_cycles"] * spec["cycle_time_ns"] / 1e9 == pytest.approx(p["runtime_seconds"], rel=1e-12)
        text_ = p["synthesis"]
        assert "QLX ran with the correction of this script" in text_
        assert (f"the schedule holds all {counts['required_tasks']} tasks that the gates and measurements of the circuit "
                f"require, {states} injections of a T or CCZ state among them") in text_
        assert f"summed over all {gates} gates, preparations and measurements of the circuit" in text_
        assert "As shipped" not in text_


def test_placement_was_checked_against_the_tool(inst, results, circuit):
    """The script places the tasks itself (`placements`). In the run of every scenario QLX's own
    loop gave the same schedule for the smallest piece, entry by entry, and QLX's enumeration the
    same placement wherever it was compared. The counts are those of the record."""
    text, ops, parts = circuit
    for p, spec in zip(results["physical"], Q.SCENARIOS):
        counts, ladder = p["tool_counts"], p["t_states_per_rotation"]
        planned = X.plan(parts, ladder, spec["max_tasks_per_piece"])
        sizes = [sum(X.required_tasks(piece, ladder).values()) for piece, _ in planned]
        piece = planned[min(range(len(planned)), key=sizes.__getitem__)][0]
        required = X.required_tasks(piece, ladder)
        # The schedule of the smallest piece holds its required tasks and entries that are no task
        # of a gate: a barrier with each transversal CX, three entries that set up each qubit, and
        # one entry for each measurement with feed-forward and each conditioned gate. A final
        # readout adds two.
        n_qubits = results["logical"]["num_qubits"]
        entries = (min(sizes) + required["fabric.transversal_cx"] + 3 * n_qubits + required["fabric.measure_product"]
                   + sum(1 for op in piece if X.conditioned(op)))
        assert 0 <= counts["entries_checked_against_tool"] - entries <= 2 * required["fabric.mz"]
        assert 0 < counts["placements_checked_against_tool"] < counts["required_tasks"] / X.SOLVER_CHECK
        assert p["synthesis"].endswith(
            "The tasks are placed by this script with the rule of QLX's list scheduler. QLX's own loop gives the same "
            f"schedule for one piece of {counts['entries_checked_against_tool']} tasks, and QLX's enumeration of the patch "
            f"slots the same placement in each of the {counts['placements_checked_against_tool']} cases compared")


def test_as_shipped_figures_are_those_of_the_earlier_results(inst, results):
    """What a run of the script with QLX_AS_SHIPPED=1 records for QLX as shipped, kept in
    qac/side_runs.json, is what the records held before the correction: distance, qubits, run
    time and failure probability, to the last digit. The side run is of the record's circuit."""
    assert len(AS_SHIPPED[inst.slug]) == len(Q.SCENARIOS)
    side = SIDE[inst.slug]
    assert side["circuit_sha256"] == results["inputs"]["sha256"] and list(side["scenarios"]) == list(Q.IDS)
    tasks, required, injections, states, gates, all_gates = TASKS[inst.slug]
    for p, (qubits, seconds, distance, factories), error in zip(results["physical"], AS_SHIPPED[inst.slug], AS_SHIPPED_ERROR[inst.slug]):
        counts, shipped = p["tool_counts"], side["scenarios"][p["scenario_id"]]
        assert set(shipped) == AS_SHIPPED_KEYS
        assert (shipped["physical_qubits"], shipped["code_distance"]) == (qubits, distance), p["scenario_id"]
        assert shipped["runtime_seconds"] == pytest.approx(seconds, rel=1e-12)
        assert shipped["achieved_error"] == pytest.approx(error, rel=1e-12)
        assert shipped["code_cycles"] * p["code"]["cycle_time_ns"] / 1e9 == pytest.approx(seconds, rel=1e-12)
        assert p["factories"] == factories                              # the split of the factories does not depend on the schedule
        # as shipped: every state is produced, some injections and other tasks are missing
        assert (shipped["scheduled_tasks"], counts["required_tasks"]) == (tasks, required)
        assert (shipped["scheduled_state_injections"], counts["magic_state_count"]) == (injections, states)
        assert (shipped["gate_term_gates"], counts["gate_term_gates"]) == (gates, all_gates)
        assert shipped["scheduled_state_productions"] == states
        assert tasks < required and injections < states and gates < all_gates
        assert shipped["scheduled_product_measurements"] <= counts["scheduled_product_measurements"]
        # the correction adds tasks: the schedule is no shorter and the failure probability no lower
        assert counts["code_cycles"] >= shipped["code_cycles"]
        assert p["achieved_error"] > shipped["achieved_error"] or p["code"]["distance"] > distance


def test_readme_states_both(inst, results):
    """The table of qac/README.md holds, for every scenario, the figures as shipped and corrected."""
    readme = (R.HERE / "README.md").read_text(encoding="utf-8")
    for p in results["physical"]:
        c, s = p["tool_counts"], SIDE[inst.slug]["scenarios"][p["scenario_id"]]
        row = (f"| `{inst.slug}` | `{p['scenario_id']}` | {s['code_cycles']:,} | {c['code_cycles']:,} "
               f"| {s['code_distance']} | {p['code']['distance']} "
               f"| {s['physical_qubits']:,} | {p['physical_qubits']:,} "
               f"| {s['achieved_error']:.3g} | {p['achieved_error']:.3g} "
               f"| {s['scheduled_tasks']:,} of {c['required_tasks']:,} "
               f"| {s['scheduled_state_injections']:,} of {c['magic_state_count']:,} |")
        assert row in readme, row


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
