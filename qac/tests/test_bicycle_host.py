"""The parts of the bicycle-architecture reproduction that run without Qiskit and without the
compiler: the qubit count of the paper's Eq. (25), the module count, the classes of rotation
angles, and the scenario table against the constants of the script.

Also the committed results of the records whose circuit has a measured and a unitary variant
(Chs. 2, 3, 4, 5 and 8). This tool is given the unitary file, so its counts are compared with our count
of that file and not of the record's circuit. Skipped per record until the reproduction has run.
"""

import hashlib
import json
import math

import pytest

from estimates import common
from qac import bicycle_scenarios as B
from qac import instances as I
from qac import logical as L
from qac import registry as R
from qac import reproduce_bicycle as X
from qac import scenarios as S
import _ruling


def test_qubit_count_reproduces_the_papers_example():
    """arXiv:2506.03094 Sec. 4: 100 logical qubits on ten two-gross modules with the factory for
    p = 1e-3 take q = 8138 physical qubits."""
    spec = B.SCENARIOS[B.IDS.index("bicycle-two-gross-p1e3")]
    n_modules = X.modules(100, spec["data_qubits_per_module"])
    assert n_modules == 10
    compute, factory = X.physical_qubits(n_modules, spec["module"], spec["factory"])
    assert compute + factory == 8138 and factory == 463 + 29


def test_modules():
    assert [X.modules(n, 11) for n in (1, 11, 12, 18, 36, 176, 192)] == [1, 1, 2, 2, 4, 16, 18]


def test_rotation_kinds():
    quarter = math.pi / 4
    assert [X.rotation_kind(k * quarter) for k in (1, -1, 3, 7)] == ["t"] * 4
    assert [X.rotation_kind(k * quarter) for k in (0, 2, -2, 4)] == ["clifford"] * 4
    assert X.rotation_kind(0.3) == X.rotation_kind(quarter + 1e-6) == "synthesized"


def test_scenario_table():
    assert B.HEADLINE == B.IDS[0] and B.REPRODUCTION_ID > "qlx-2026-12" > R.REPRODUCTION_ID
    assert R.INTERPRETERS[B.REPRODUCTION_ID] == "bicycle-python" and (R.BIN / "bicycle-python").exists()
    for spec in B.SCENARIOS:
        assert spec["max_error"] == S.QAC_BUDGET and spec["model"] == f"{spec['code']}_{spec['p_phys']:.0e}".replace("e-0", "e-")
        assert spec["timestep_ns"] * spec["timesteps_per_cycle"] == 1000
        assert spec["module"] == {"code": 576, "lpu": 158, "adapter": 34} and spec["distance"] == 18
        assert spec["module"]["adapter"] == 2 * (spec["distance"] - 1)          # arXiv:2506.03094 Sec. 2.4
        assert spec["id"].startswith("bicycle-")
    assert [s["factory"]["qubits"] for s in B.SCENARIOS] == [463, 18600]
    assert [s["factory"]["adapter"] for s in B.SCENARIOS] == [29, 49]


def test_script_constants_mirror_the_scenario_module():
    assert (X.COMPILER_URL, X.COMPILER_COMMIT, X.COMPILER_VERSION) == (B.COMPILER_URL, B.COMPILER_COMMIT, B.COMPILER_VERSION)
    assert X.T_PER_AND == common.T_PER_TOFFOLI["and"] == 4
    # Qiskit's own decomposition of a ccx, which the compiler is given
    assert X.QISKIT_CCX_T == common.T_PER_TOFFOLI["textbook"] == 7


def run_text(inst):
    """The text of the file this reproduction is given."""
    return I.circuit_text(inst, B.CIRCUIT_VARIANT if I.has_unitary_variant(inst) else "measured")


@pytest.mark.parametrize("inst", I.INSTANCES, ids=lambda i: i.slug)
def test_fold_and_rotation_depth_as_logical_py(inst):
    text = run_text(inst)
    n_qubits, ops = L.parse(text)
    assert all(op.condition is None for op in ops)       # the script's walker has no classical control
    counts = L.logical_counts(text, inst.walk_steps)
    assert X.rotation_depth(n_qubits, [(op.name, op.qubits) for op in ops]) == counts["rotation_depth"]
    fold = X.hard_operations(counts["toffoli_count"], counts["t_count"], counts["rotation_count"], I.eps_syn(inst))
    assert fold == round(I.hard_operations(counts["toffoli_count"], counts["t_count"], counts["rotation_count"], I.eps_syn(inst)))


def test_rotation_depth_takes_every_two_qubit_clifford_of_logical_py():
    """A two-qubit Clifford gate brings its qubits to a common layer. The Ch. 3 circuit has cy."""
    for name in sorted(L.CLIFFORD_2Q):
        ops = [("rz", (0,)), (name, (0, 1)), ("rz", (1,))]
        assert X.rotation_depth(2, ops) == 2 == L.rotation_depth(2, [L.Op(n, q, "0.3" if n == "rz" else None) for n, q in ops])
    assert X.rotation_depth(2, [("rz", (0,)), ("rz", (1,))]) == 1


def test_the_tool_is_given_the_unitary_variant():
    """Qiskit's transformation refuses `if_else` and the compiler's input has no classical
    control (qac/bicycle_scenarios.py), so the measured file cannot be run."""
    assert B.CIRCUIT_VARIANT == "unitary"
    for inst in I.INSTANCES:
        if I.has_unitary_variant(inst):
            assert L.classical_control_counts(run_text(inst)) == {"feed_forward_measurement_count": 0,
                                                                  "conditioned_gate_count": 0}
            assert L.classical_control_counts(I.circuit_text(inst))["conditioned_gate_count"] > 0


# ------------------------------------------------------- committed results, Chs. 2, 3, 4, 5 and 8

# Bicycle compiler 0.3.0 at the pinned commit with Qiskit 2.6.3 on the unitary file, in the order
# of B.IDS: (modules, timesteps, T injections, physical qubits, failure probability).
UNITARY_RUNS = {
    "su2-bt-2p1d-transport-lamm-2026": [(16, 559104236, 203424, 12746, 0.0048896879821929955),
                                        (16, 288971338, 203424, 30903, 8.212004599932252e-13)],
    "four-nucleon-correlator-lamm-2026": [(4, 217040563, 83604, 3530, 0.001796236412561805),
                                          (4, 87748802, 83604, 21687, 1.2415498999894593e-13)],
    "logdet-staggered-lamm-2026": [(2, 157128217, 49542, 1994, 0.001060347940789488),
                                   (2, 83487197, 49542, 20151, 6.950638999914956e-14)],
    "he4-dipole-hadamard-lamm-2026": [(10, 671168552, 178731, 8138, 0.005094647393561655),
                                      (10, 656654652, 178731, 26295, 1.5199856199766139e-12)],
    "scalar-bubble-6x6-lamm-2026": [(16, 6631857246, 2744964, 12746, 0.05863620203360274),
                                    (16, 1841263406, 2744964, 30903, 3.736914379982674e-12)],
    "scalar-bubble-8x8-lamm-2026": [(26, 7203185476, 2978624, 20426, 0.06416038496871226),
                                    (26, 1995128899, 2978624, 38583, 4.587896589978501e-12)],
}
# The scenarios whose failure probability came out above the budget of 1e-2.
ABOVE_BUDGET = {("scalar-bubble-6x6-lamm-2026", "bicycle-two-gross-p1e3"),
                ("scalar-bubble-8x8-lamm-2026", "bicycle-two-gross-p1e3")}
TWO_VARIANTS = [i for i in I.INSTANCES if I.has_unitary_variant(i)]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


@pytest.fixture(scope="module", params=TWO_VARIANTS, ids=lambda i: i.slug)
def record(request):
    inst = request.param
    d = R.CLAIMS / inst.slug / "reproductions" / B.REPRODUCTION_ID
    if not (d / "results.json").exists():
        pytest.skip(f"{B.REPRODUCTION_ID} not run")
    return inst, d, json.loads((d / "results.json").read_text())


def test_every_record_with_two_variants_is_pinned():
    assert set(UNITARY_RUNS) == {i.slug for i in TWO_VARIANTS}


def test_unitary_run_inputs(record):
    inst, d, results = record
    staged = json.loads((d / "instance.json").read_text())
    assert (d / "circuit.qasm").read_bytes() == I.circuit_bytes(inst, "unitary")
    _ruling.check_script(d, R.HERE / "reproduce_bicycle.py")
    assert staged["variant"] == "unitary" and staged["circuit_sha256"] == I.circuit_sha256(inst, "unitary")
    assert staged["record_circuit"]["circuit_sha256"] == inst.qasm_sha256 != staged["circuit_sha256"]
    assert staged["fold_over_record_circuit"] == pytest.approx(I.unitary_over_measured(inst), abs=5e-6)
    assert results["inputs"]["sha256"] == staged["circuit_sha256"] and results["claim_id"] == inst.slug
    assert results["inputs"]["source_path"] == I.source_path(inst, "unitary")
    assert results["inputs"]["parameters"]["circuit_variant"] == I.variant_name(inst, "unitary")


def test_unitary_run_holds_no_local_trace(record):
    inst, d, _ = record
    assert sorted(p.name for p in d.iterdir()) == ["circuit.qasm", "instance.json", "reproduce.py",
                                                    "requirements.lock.txt", "results.json", "run.json", "scenarios.json"]
    for name in ("results.json", "run.json", "instance.json", "scenarios.json", "requirements.lock.txt", "reproduce.py"):
        text = (d / name).read_text()
        assert "/home/" not in text and "/Users/" not in text and " @ file:" not in text and "@" not in text, name
    run = json.loads((d / "run.json").read_text())
    assert set(run["host"]) == {"platform", "machine"} and run["command"] == "bicycle-python reproduce.py"
    assert run["reproduction_id"] == B.REPRODUCTION_ID and run["executed_by"] == {"name": "Henry Lamm"}
    assert run["entrypoint_sha256"] == sha(d / "reproduce.py")
    assert run["results_sha256"] == sha(d / "results.json")
    assert run["lockfile_sha256"] == sha(d / "requirements.lock.txt")
    older = R.CLAIMS / I.INSTANCES[0].slug / "reproductions" / B.REPRODUCTION_ID
    assert (d / "requirements.lock.txt").read_bytes() == (older / "requirements.lock.txt").read_bytes()


def test_unitary_run_counts_equal_ours(record):
    """Qiskit's count of the unitary file against qac/logical.py, all nine fields, and the fold."""
    inst, d, results = record
    ours = L.logical_counts(I.circuit_text(inst, "unitary"), inst.walk_steps)
    assert results["logical"] == ours
    measured = L.logical_counts(I.circuit_text(inst), inst.walk_steps)
    in_place = _ruling.IN_PLACE_ANDS.get(inst.slug, 0)
    assert ours["toffoli_count"] == 2 * measured["toffoli_count"] - in_place
    assert {k: ours[k] for k in ("num_qubits", "t_count", "rotation_count")} == \
           {k: measured[k] for k in ("num_qubits", "t_count", "rotation_count")}
    derived = results["derived"]
    assert derived["eps_syn"] == I.eps_syn(inst)
    per = _ruling.t_per_toffoli(results)
    assert derived["hard_operations"] == round(I.hard_operations(ours["toffoli_count"], ours["t_count"],
                                                                 ours["rotation_count"], I.eps_syn(inst), per))
    if per == 4:
        assert derived["hard_operations"] == round(I.circuit_fold(inst, "unitary"))
        assert derived["hard_operations"] / round(I.circuit_fold(inst)) == pytest.approx(I.unitary_over_measured(inst), rel=1e-5)


def test_unitary_run_numbers_of_the_pinned_tool(record):
    inst, d, results = record
    assert results["tooling"]["built_from_source"] == {
        "tool": "bicycle-architecture-compiler", "tool_version": B.COMPILER_VERSION,
        "repository": B.COMPILER_URL, "commit": B.COMPILER_COMMIT}
    lock = (d / "requirements.lock.txt").read_text().split()
    assert set(results["tooling"]["packages"]) == set(X.PINNED)
    for name, version in results["tooling"]["packages"].items():
        assert f"{name}=={version}" in lock
    logical, physical = results["logical"], results["physical"]
    assert [p["scenario_id"] for p in physical] == list(B.IDS)
    fixed = X.QISKIT_CCX_T * logical["toffoli_count"] + logical["t_count"]
    for p, spec, (n_modules, timesteps, t_injections, qubits, error) in zip(physical, B.SCENARIOS, UNITARY_RUNS[inst.slug]):
        counts = p["tool_counts"]
        assert (counts["modules"], counts["timesteps"], counts["t_injections"]) == (n_modules, timesteps, t_injections)
        assert p["physical_qubits"] == qubits == p["compute_qubits"] + p["factory_qubits"] and p["memory_qubits"] == 0
        assert p["achieved_error"] == pytest.approx(error, rel=1e-9) and p["error_budget"] == spec["max_error"]
        # a scenario above the budget is kept and marked, and no other is marked
        assert (p["achieved_error"] > p["error_budget"]) == p["synthesis"].endswith("is above the budget")
        assert (p["achieved_error"] > p["error_budget"]) == ((inst.slug, p["scenario_id"]) in ABOVE_BUDGET)
        assert p["achieved_error"] <= 1
        assert n_modules == X.modules(logical["num_qubits"], 11) and p["logical_qubits"] == 11 * n_modules
        assert (p["compute_qubits"], p["factory_qubits"]) == X.physical_qubits(n_modules, spec["module"], spec["factory"])
        assert p["runtime_seconds"] == pytest.approx(timesteps * 125e-9, rel=1e-12)
        assert p["code"] == {"family": "bivariate_bicycle", "distance": 18, "distance_source": "imposed",
                             "cycle_time_ns": 1000, "parameters": "two-gross [[288,12,18]]"}
        assert p["architecture"]["physical_error_rate"] == spec["p_phys"]
        # every Toffoli is seven T gates and every other rotation is synthesized
        assert f"{fixed} rotations by pi/4 and {logical['rotation_count']} rotations synthesized" in p["synthesis"]
        assert t_injections > fixed and p["t_states_per_rotation"] == round((t_injections - fixed) / logical["rotation_count"])
    first, second = physical
    assert second["tool_counts"]["timesteps"] < first["tool_counts"]["timesteps"]
    assert second["tool_counts"]["t_injections"] == first["tool_counts"]["t_injections"]
    assert second["physical_qubits"] - first["physical_qubits"] == (18600 + 49) - (463 + 29)
    assert second["achieved_error"] <= second["error_budget"]
