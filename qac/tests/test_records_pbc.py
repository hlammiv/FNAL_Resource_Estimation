"""The committed Pauli-based-computation reproductions: staged inputs, logical counts against
ours and the QDK's, the pinned schedule of the compiler, the run record, and the proposed
schema.

Skipped per record when the reproduction has not been run. Rerunning one needs the compiler's
source and Python (see qac/bin/pbc-python) and takes hours for the larger circuits.

The circuits of Chs. 2, 3, 4, 5 and 8 are run in their unitary variant, because the compiler
refuses classical control. Their counts are compared with ours for that file, and with the QDK's, which
reads the record's measured circuit, only where the two variants agree.

The Ch. 7 record holds the script the first batch of four records was run with. The later script
adds the gate cy and the step layout of an assembled circuit, which that circuit does not have,
so its result stands. Either script is accepted for it, and run.json pins which one it is. The
other three records of the first batch, Chs. 2, 4 and 5, were run again with the script of today
on their unitary files on 2026-12-20.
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

from _ruling import IN_PLACE_ANDS, check_script, t_per_toffoli

# Compiler at the pinned commit: (pieces, T-like after lowering, depth, makespan in cycles of
# the headline scenario, T gates per rotation). None: the field is left out (see reproduce_pbc.py).
PINNED = {
    "su2-bt-2p1d-transport-lamm-2026": (7, 194080, 13591, 736129, 47),
    "four-nucleon-correlator-lamm-2026": (1, 69394, 19117, 465563, 44),
    "scalar-de-sitter-step-lamm-2026": (8, 165696, 8315, 912907, 46),
    "logdet-staggered-lamm-2026": (1, 41056, 13019, 262613, 38),
    "he4-dipole-hadamard-lamm-2026": (9, 172781, 20849, 433777, None),
    "scalar-bubble-6x6-lamm-2026": (120, 2393280, 142720, 11772140, 59),
}
# Assembled circuits: T-like after lowering of (the whole circuit, step 1, the generic step, the
# epilogue), pieces per step, pieces compiled.
PINNED_STEPS = {
    "scalar-bubble-6x6-lamm-2026": (2393136, 119520, 119664, 0, 6, 6),
    "su2-bt-2p1d-transport-lamm-2026": (194080, 29984, 29984, 14176, 1, 2),
}
# The script the four records of the first batch were run with. The Ch. 7 record still holds it.
FIRST_BATCH = tuple(i.slug for i in I.INSTANCES if not I.has_unitary_variant(i))
FIRST_BATCH_SCRIPT = "f21774b3d65cf7c7f7b2f50401976d1c4ef680abd863194f72701464131da4e7"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def repro_dir(inst, rid=P.REPRODUCTION_ID):
    return R.CLAIMS / inst.slug / "reproductions" / rid


def variant(inst):
    """The variant of the circuit this reproduction is given."""
    return P.CIRCUIT_VARIANT if I.has_unitary_variant(inst) else "measured"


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
    assert (d / "circuit.qasm").read_bytes() == I.circuit_bytes(inst, variant(inst))
    check_script(d, R.HERE / "reproduce_pbc.py", older=(FIRST_BATCH_SCRIPT,) if inst.slug in FIRST_BATCH else ())
    assert json.loads((d / "scenarios.json").read_text()) == json.loads(json.dumps(P.SCENARIOS))
    staged = json.loads((d / "instance.json").read_text())
    assert staged["claim_id"] == inst.slug and staged["reproduction_id"] == P.REPRODUCTION_ID
    assert staged["circuit_sha256"] == I.circuit_sha256(inst, variant(inst)) and staged["eps_syn"] == I.eps_syn(inst)
    assert staged.get("variant", "measured") == variant(inst)
    assert ("assembly" in staged) == (inst.assembly is not None or inst.unitary_layout is not None) == (inst.slug in PINNED_STEPS)


def test_first_batch_is_the_circuits_with_one_file():
    assert FIRST_BATCH == ("scalar-de-sitter-step-lamm-2026",) and set(PINNED) == set(I.BY_SLUG)
    assert {i.slug for i in I.INSTANCES if I.has_unitary_variant(i) and i.assembly is None} | set(FIRST_BATCH) \
        | set(PINNED_STEPS) == set(PINNED)
    assert FIRST_BATCH_SCRIPT != sha(R.HERE / "reproduce_pbc.py")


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
    ours = L.logical_counts(I.circuit_text(inst, variant(inst)), inst.walk_steps)
    assert results["logical"] == ours
    assert results["inputs"]["sha256"] == I.circuit_sha256(inst, variant(inst)) and results["claim_id"] == inst.slug
    assert results["inputs"]["source_path"] == I.source_path(inst, variant(inst))
    per = t_per_toffoli(results)
    fold = I.hard_operations(ours["toffoli_count"], ours["t_count"], ours["rotation_count"], I.eps_syn(inst), per)
    assert results["derived"]["hard_operations"] == round(fold)
    qdk_path = repro_dir(inst, R.REPRODUCTION_ID) / "results.json"
    if variant(inst) == "measured":
        qdk = json.loads(qdk_path.read_text())
        assert results["logical"] == qdk["logical"] and results["inputs"] == qdk["inputs"]
        if per == t_per_toffoli(qdk):
            assert results["derived"]["hard_operations"] == qdk["derived"]["hard_operations"]
        return
    # The unitary file: twice the Toffolis of the record's circuit less those that act in place,
    # no erasure measurement, and otherwise the same counts. The fold ratio is the one
    # instance.json states.
    measured = L.logical_counts(I.circuit_text(inst), inst.walk_steps)
    control = L.classical_control_counts(I.circuit_text(inst))
    for key in ("walk_steps", "num_qubits", "t_count", "rotation_count", "ccix_count"):
        assert ours[key] == measured[key], key
    assert ours["toffoli_count"] == ours["ccz_count"] == 2 * measured["toffoli_count"] - IN_PLACE_ANDS.get(inst.slug, 0)
    assert measured["measurement_count"] - ours["measurement_count"] == control["feed_forward_measurement_count"]
    assert results["inputs"]["parameters"]["circuit_variant"] == inst.unitary_variant
    staged = json.loads((repro_dir(inst) / "instance.json").read_text())
    unitary = I.hard_operations(ours["toffoli_count"], ours["t_count"], ours["rotation_count"], I.eps_syn(inst))
    assert round(unitary) == round(I.circuit_fold(inst, "unitary"))
    assert staged["fold_over_record_circuit"] == pytest.approx(unitary / I.circuit_fold(inst), rel=1e-5)
    assert staged["record_circuit"]["circuit_sha256"] == inst.qasm_sha256
    if qdk_path.exists():
        qdk = json.loads(qdk_path.read_text())
        if qdk["inputs"]["sha256"] == inst.qasm_sha256:        # the QDK was given the record's circuit
            for key in ("num_qubits", "t_count", "rotation_count"):
                assert results["logical"][key] == qdk["logical"][key], key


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
    assert head.get("t_states_per_rotation") == per_rotation
    fixed = 7 * results["logical"]["toffoli_count"] + results["logical"]["t_count"]
    assert (per_rotation is None) == (t_like < fixed)
    assert {"whole": "; compiled whole; " in head["synthesis"], "steps": "one per step" in head["synthesis"],
            "layout": "copies of that step" in head["synthesis"],
            "equal": "consecutive pieces of equal T count; Clifford" in head["synthesis"]} == {
        "whole": pieces == 1, "steps": False, "layout": inst.slug in PINNED_STEPS,
        "equal": pieces > 1 and inst.slug not in PINNED_STEPS}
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
        assert ("t_states_per_rotation" in p) == (per_rotation is not None)
        assert ("t_like_whole_circuit" in c) == (inst.slug in PINNED_STEPS)
    by = {p["scenario_id"]: p["tool_counts"]["makespan_cycles"] for p in physical}
    for f, period in P.REGIMES:
        assert by[f"pbc-f{f}-p{period}-d13"] >= by[f"pbc-f{f}-p{period}-d8"]
    assert by["pbc-f30-p10-d13"] <= by["pbc-f10-p10-d13"] <= by["pbc-f10-p50-d13"] <= by["pbc-f10-p100-d13"] <= by["pbc-f4-p100-d13"]


def test_step_counts_of_an_assembled_circuit(inst, results):
    """The schedule is walk_steps copies of the generic step and the epilogue. The whole circuit
    lowers to step 1, walk_steps - 1 generic steps and the epilogue, so cutting it at the step
    boundaries changes no T count, and what is compiled differs from it by one step's difference."""
    if inst.slug not in PINNED_STEPS:
        pytest.skip("not an assembled circuit")
    whole, first, step, epilogue, per_step, compiled = PINNED_STEPS[inst.slug]
    steps = inst.walk_steps
    for p in results["physical"]:
        c = p["tool_counts"]
        assert (c["t_like_whole_circuit"], c["t_like_first_step"], c["t_like_generic_step"], c["t_like_epilogue"],
                c["pieces_per_step"], c["pieces_compiled"]) == (whole, first, step, epilogue, per_step, compiled)
        assert c["pieces"] == steps * per_step + (compiled - per_step)
        assert c["t_like"] == steps * step + epilogue
    assert whole == first + (steps - 1) * step + epilogue
    assert abs(steps * step + epilogue - whole) == abs(step - first) < 0.005 * step
    # a step that fits is compiled whole (Ch. 5), a larger one in pieces of equal T count (Ch. 8)
    assert per_step == (1 if step <= X.MAX_WHOLE_T else -(-step // P.PIECE_T))
    assert ("compiled whole and once" in results["physical"][0]["synthesis"]) == (per_step == 1)
    staged = json.loads((repro_dir(inst) / "instance.json").read_text())
    assert f"angles of {staged['assembly']['first_step_changed_lines']} rz gates" in results["physical"][0]["synthesis"]


def test_results_pass_the_proposed_schema_and_not_the_stock_one(results):
    jsonschema = pytest.importorskip("jsonschema")
    if not os.environ.get(R.QAC_DIR_ENV):
        pytest.skip(f"${R.QAC_DIR_ENV} is not set")
    checkout = R.qac_checkout()
    with R.assembled_root(checkout) as root:
        schema = json.loads((root / "schemas" / "results.schema.json").read_text())
    # The Ch. 8 instances have one parameter that is a map of scalars, which the proposal allows.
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
