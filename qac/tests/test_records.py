"""The committed reproductions: staged inputs, the QDK's logical counts, the physical numbers
of the pinned QDK, the run record, and QAC's schemas with and without our proposal.

The circuits of Chs. 2, 3, 4, 5 and 8 have a measured and a unitary file. The QDK is given the measured
one, the record's circuit (qac/scenarios.py, CIRCUIT_VARIANT). It reads the conditioned gates
and counts every measurement, so no fold ratio between the two files applies here.

The schema tests need a checkout of QAC's repository at the pinned commit (QAC_CLAIMS_DIR) and
`jsonschema`. The whole-record tests also need the records' text (claim.yaml). Each is skipped
when what it needs is absent.
"""

import dataclasses
import functools
import hashlib
import json
import os
import re

import pytest

from qac import instances as I
from qac import logical as L
from qac import registry as R
from qac import scenarios as S

QDK_VERSION = "1.33.1"

# (physical qubits, seconds per shot, code distance) from qdk 1.33.1, in the order of S.IDS.
PINNED = {
    "su2-bt-2p1d-transport-lamm-2026": [
        (244087, 0.899487, 17), (342687, 0.825375, 15), (42527, 0.377776, 7), (244087, 539.6922, 17), (154867, 0.674102, 13),
        (176948, 0.80952, 15), (186384, 1066.8825984, 15), (76415, 1.565072, 5), (42527, 226.6656, 7)],
    "four-nucleon-correlator-lamm-2026": [
        (53430, 0.209781, 13), (154114, 0.285345, 17), (11970, 0.108423, 7), (53430, 125.8686, 13), (49410, 0.163251, 11),
        (31256, 0.209781, 13), (34950, 242.43970608, 13), (46802, 0.604071, 7), (11970, 65.0538, 7)],
    "scalar-de-sitter-step-lamm-2026": [
        (315565, 0.08907, 15), (1379345, 0.136574, 23), (61475, 0.041566, 7), (315565, 53.442, 15), (180185, 0.306384, 13),
        (153874, 0.07839, 13), (164875, 89.90265856, 13), (276729, 0.231582, 7), (61475, 24.9396, 7)],
    "logdet-staggered-lamm-2026": [
        (34993, 0.180375, 13), (71653, 0.24089, 17), (7183, 0.09506, 7), (34993, 108.225, 13), (30289, 0.146135, 11),
        (17439, 0.180375, 13), (21133, 208.45578, 13), (32097, 0.52962, 7), (7183, 57.036, 7)],
    "he4-dipole-hadamard-lamm-2026": [
        (122967, 0.764625, 15), (168119, 0.764625, 15), (26001, 0.356825, 7), (122967, 458.775, 15), (100371, 0.662285, 13),
        (110033, 0.764625, 15), (113727, 1007.71458, 15), (53003, 1.478275, 5), (26001, 214.095, 7)],
    "scalar-bubble-6x6-lamm-2026": [
        (852752, 1.754099, 19), (2566647, 2.308025, 25), (80707, 0.830889, 9), (852752, 1052.4594, 19), (201483, 5.47008, 15),
        (230707, 1.589058, 17), (234124, 2323.04747312, 17), (235435, 3.600519, 7), (80707, 498.5334, 9)],
    "scalar-bubble-8x8-lamm-2026": [
        (1029467, 1.588871, 17), (2966557, 2.336575, 25), (119531, 0.841167, 9), (1029467, 953.3226, 17), (306549, 5.60778, 15),
        (367577, 1.604766, 17), (369142, 2351.78329936, 17), (287389, 3.645057, 7), (119531, 504.7002, 9)],
}
# Logical qubits after the QDK's layout (PSSPC and lattice surgery), against the circuit's own.
LAID_OUT = {"su2-bt-2p1d-transport-lamm-2026": 391, "four-nucleon-correlator-lamm-2026": 90,
            "scalar-de-sitter-step-lamm-2026": 425, "logdet-staggered-lamm-2026": 49,
            "he4-dipole-hadamard-lamm-2026": 243, "scalar-bubble-6x6-lamm-2026": 387,
            "scalar-bubble-8x8-lamm-2026": 621}
# Rotation depth of qdk 1.33.1 where it is not that of qac/logical.py: the measured files of
# Chs. 2, 4 and 8, where our walk gives 596, 336, 1209 and 978. The QDK layers a conditioned gate
# without a wait for the measured bit (test_qdk_rotation_depth_has_no_classical_wait).
QDK_ROTATION_DEPTH = {"four-nucleon-correlator-lamm-2026": 648, "logdet-staggered-lamm-2026": 295,
                      "scalar-bubble-6x6-lamm-2026": 1153, "scalar-bubble-8x8-lamm-2026": 935}
# Measurements of the file that are a final readout and feed no conditioned gate.
READOUTS = {"su2-bt-2p1d-transport-lamm-2026": 0, "four-nucleon-correlator-lamm-2026": 1,
            "scalar-de-sitter-step-lamm-2026": 0, "logdet-staggered-lamm-2026": 1,
            "he4-dipole-hadamard-lamm-2026": 1, "scalar-bubble-6x6-lamm-2026": 0,
            "scalar-bubble-8x8-lamm-2026": 0}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def repro_dir(inst):
    return R.CLAIMS / inst.slug / "reproductions" / R.REPRODUCTION_ID


def variant_of(inst):
    """Which file of the instance the QDK reproduction is given."""
    return S.CIRCUIT_VARIANT if I.has_unitary_variant(inst) else "measured"


@functools.lru_cache(maxsize=None)
def parsed(slug):
    """(declared qubits, operations) of the circuit the QDK reproduction is given, read by us."""
    inst = I.BY_SLUG[slug]
    return L.parse(I.circuit_text(inst, variant_of(inst)))


@pytest.fixture(scope="module", params=I.INSTANCES, ids=lambda i: i.slug)
def inst(request):
    if not (repro_dir(request.param) / "results.json").exists():
        pytest.skip("reproduction not run")
    return request.param


@pytest.fixture(scope="module")
def results(inst):
    return json.loads((repro_dir(inst) / "results.json").read_text())


def test_staged_inputs(inst):
    d = repro_dir(inst)
    variant = variant_of(inst)
    assert (d / "circuit.qasm").read_bytes() == I.circuit_bytes(inst, variant)
    assert sha(d / "circuit.qasm") == I.circuit_sha256(inst, variant)
    assert (d / "reproduce.py").read_bytes() == (R.HERE / "reproduce_qdk.py").read_bytes()
    assert json.loads((d / "scenarios.json").read_text()) == json.loads(json.dumps(S.SCENARIOS))
    staged = json.loads((d / "instance.json").read_text())
    assert staged["claim_id"] == inst.slug and staged["reproduction_id"] == R.REPRODUCTION_ID
    assert staged["circuit_sha256"] == I.circuit_sha256(inst, variant) and staged["walk_steps"] == inst.walk_steps
    assert staged["source_path"] == I.source_path(inst, variant) and staged["eps_syn"] == I.eps_syn(inst)


def test_the_qdk_is_given_the_record_circuit(inst, results):
    """The measured file, which is the record's circuit, so the reproduction states no fold ratio."""
    staged = json.loads((repro_dir(inst) / "instance.json").read_text())
    assert results["inputs"]["sha256"] == inst.qasm_sha256
    if not I.has_unitary_variant(inst):
        assert "variant" not in staged
        return
    assert staged["variant"] == S.CIRCUIT_VARIANT == "measured"
    assert "record_circuit" not in staged and "fold_over_record_circuit" not in staged
    assert results["inputs"]["parameters"]["circuit_variant"] == I.variant_name(inst, "measured")


def test_reproduction_holds_no_local_trace(inst):
    """Nothing of the machine that ran it: no home directory, no host name, no absolute path."""
    d = repro_dir(inst)
    for name in ("results.json", "run.json", "instance.json", "scenarios.json", "requirements.lock.txt", "reproduce.py"):
        text = (d / name).read_text()
        assert "/home/" not in text and "/Users/" not in text and " @ file:" not in text, name
    run = json.loads((d / "run.json").read_text())
    assert set(run["host"]) == {"platform", "machine"} and run["command"] == "python reproduce.py"


def test_qdk_logical_counts_equal_ours(inst, results):
    """Qubits, T gates, rotations, Toffolis and measurements are ours on every file. So is the
    rotation depth, except on the two measured Ch. 8 files, where the QDK's is pinned."""
    ours = L._logical(*parsed(inst.slug), inst.walk_steps)
    assert list(results["logical"]) == list(ours)
    assert (inst.slug in QDK_ROTATION_DEPTH) == (results["logical"]["rotation_depth"] != ours["rotation_depth"])
    assert results["logical"] == {**ours, "rotation_depth": QDK_ROTATION_DEPTH.get(inst.slug, ours["rotation_depth"])}
    assert results["inputs"]["kind"] == "openqasm_circuit"
    assert results["inputs"]["sha256"] == I.circuit_sha256(inst, variant_of(inst))
    assert results["claim_id"] == inst.slug and results["tooling"]["packages"] == {"qdk": QDK_VERSION}


def test_qdk_rotation_depth_has_no_classical_wait(inst, results):
    """Where the QDK's rotation depth is not ours, the classical wait is the whole difference.

    Our walk makes a conditioned gate wait for the measured bit (qac/logical.py, rotation_depth).
    Without that wait the depth is the QDK's on every file, whether each conditioned gate is
    walked like a plain gate or left out. The outcome the QDK draws for a measurement thus does
    not move its depth on these files. The wait adds layers on the two Ch. 8 files and the Ch. 4
    file and none on the Ch. 3 and Ch. 5 files. On the Ch. 2 file it removes 52. The depth counts
    the layers that hold a rotation, and the wait moves rotations into shared layers.
    """
    n_qubits, ops = parsed(inst.slug)
    walked = [dataclasses.replace(op, condition=None) for op in ops]
    left_out = [op for op in ops if op.condition is None]
    qdk = results["logical"]["rotation_depth"]
    assert L.rotation_depth(n_qubits, walked) == L.rotation_depth(n_qubits, left_out) == qdk
    assert L.rotation_depth(n_qubits, ops) - qdk == {"four-nucleon-correlator-lamm-2026": -52,
                                                     "logdet-staggered-lamm-2026": 41,
                                                     "scalar-bubble-6x6-lamm-2026": 56,
                                                     "scalar-bubble-8x8-lamm-2026": 43}.get(inst.slug, 0)


def test_measurements_reach_the_estimate(inst, results):
    """The QDK counts every measurement of the file, and each is one logical step of the estimate.

    The count is the erasure measurements with feed-forward plus the readouts. With d code
    cycles to a logical step, the run time of a scenario is measurements + rotations + T gates
    + 3 per Toffoli + (T states per rotation) x (rotation depth) steps, times the stretch
    factor. The Majorana scenario records a cycle that is not one d-th of its logical step and
    is left out.
    """
    logical = results["logical"]
    control = L._classical_control(parsed(inst.slug)[1])
    assert logical["measurement_count"] == control["feed_forward_measurement_count"] + READOUTS[inst.slug]
    assert (control["conditioned_gate_count"] > 0) == I.has_unitary_variant(inst)
    fixed = (logical["measurement_count"] + logical["rotation_count"] + logical["t_count"]
             + 3 * logical["toffoli_count"])
    checked = 0
    for p, spec in zip(results["physical"], S.SCENARIOS):
        if spec.get("code") == "three_aux":
            continue
        stretch = re.search(r"stretched by a factor of (\d+)$", p["synthesis"])
        steps = (fixed + p["t_states_per_rotation"] * logical["rotation_depth"]) * (int(stretch.group(1)) if stretch else 1)
        assert p["runtime_seconds"] * 1e9 == pytest.approx(steps * p["code"]["distance"] * p["code"]["cycle_time_ns"], rel=1e-9)
        checked += 1
    assert checked == len(S.IDS) - 1


def test_fold_of_the_qdk_counts(inst, results):
    logical, derived = results["logical"], results["derived"]
    assert derived["eps_syn"] == I.eps_syn(inst)
    fold = I.hard_operations(logical["toffoli_count"], logical["t_count"], logical["rotation_count"], derived["eps_syn"])
    assert derived["hard_operations"] == round(fold) and derived["hard_operations_convention"].startswith("4 T per Toffoli")
    # The QDK counts every Toffoli of the file. The source would count one that erases an AND at
    # no T. No file of a record holds such a Toffoli since the measured files of Chs. 2, 4 and 5.
    assert fold == pytest.approx(I.tool_fold(inst), rel=1e-12)
    assert fold - I.check_counts_match_model(inst)[0] == pytest.approx(4 * I.erased_toffolis(inst), rel=1e-12)


def test_physical_numbers_of_the_pinned_qdk(inst, results):
    physical = results["physical"]
    assert [p["scenario_id"] for p in physical] == list(S.IDS)
    for p, spec, (qubits, seconds, distance) in zip(physical, S.SCENARIOS, PINNED[inst.slug]):
        assert (p["physical_qubits"], p["code"]["distance"]) == (qubits, distance), p["scenario_id"]
        assert p["runtime_seconds"] == pytest.approx(seconds, rel=1e-9), p["scenario_id"]
        assert p["physical_qubits"] == p["compute_qubits"] + p["factory_qubits"] + p["memory_qubits"]
        assert p["achieved_error"] <= p["error_budget"] == spec["max_error"]
        assert p["code"]["family"] == "surface" and p["code"]["distance_source"] == "selected_by_tool"
        assert p["logical_qubits"] == LAID_OUT[inst.slug] > results["logical"]["num_qubits"]
        if spec["max_t_factories"] is not None:
            t_copies = sum(int(n) for n in re.findall(r"(\d+)×T\b", p["factories"]))
            assert 0 < t_copies <= spec["max_t_factories"]


def test_scenarios_order_as_expected(inst, results):
    by = {p["scenario_id"]: p for p in results["physical"]}
    head = by[S.HEADLINE]
    assert by["litinski19-t-factories-p1e4"]["physical_qubits"] < head["physical_qubits"]
    assert by["litinski19-t-factories-p1e4"]["code"]["distance"] < head["code"]["distance"]
    assert by["gsj24-ccx-factories"]["physical_qubits"] > head["physical_qubits"]
    slow = by["slow-clock-p1e3"]
    assert slow["physical_qubits"] == head["physical_qubits"]
    assert slow["runtime_seconds"] == pytest.approx(600 * head["runtime_seconds"], rel=1e-9)
    assert slow["code"]["cycle_time_ns"] == 600 * head["code"]["cycle_time_ns"]
    # The hardware scenarios: cultivation needs fewer qubits than distillation on the same device,
    # atom transport sets a cycle near a millisecond, and each names its model and code variant.
    assert by["cultivation-t-states"]["physical_qubits"] < head["physical_qubits"]
    atoms, majorana = by["neutral-atom-low-move"], by["majorana-three-aux-p1e5"]
    assert 1e6 < atoms["code"]["cycle_time_ns"] < 2e6 and atoms["runtime_seconds"] > 100 * head["runtime_seconds"]
    assert "SurfaceCodeLowMove" in atoms["code"]["parameters"] and "ThreeAux" in majorana["code"]["parameters"]
    assert majorana["code"]["distance"] < head["code"]["distance"]
    assert {p["architecture"]["platform"] for p in results["physical"]} == {"gate_based", "neutral_atom", "majorana"}
    assert all("parameters" not in by[sid]["code"] for sid in S.IDS[:6])
    assert by["slow-clock-p1e4"]["code"]["distance"] < slow["code"]["distance"]
    assert by["slow-clock-p1e4"]["code"]["cycle_time_ns"] == slow["code"]["cycle_time_ns"]


def test_run_record(inst):
    d = repro_dir(inst)
    run = json.loads((d / "run.json").read_text())
    assert run["reproduction_id"] == R.REPRODUCTION_ID and run["python"].startswith("3.10.")
    assert run["entrypoint_sha256"] == sha(d / "reproduce.py")
    assert run["results_sha256"] == sha(d / "results.json")
    assert run["lockfile_sha256"] == sha(d / "requirements.lock.txt")
    assert f"qdk=={QDK_VERSION}" in (d / "requirements.lock.txt").read_text().split()


# ---------------------------------------------------------------- QAC's schemas

@pytest.fixture(scope="module")
def checkout():
    pytest.importorskip("jsonschema")
    if not os.environ.get(R.QAC_DIR_ENV):
        pytest.skip(f"${R.QAC_DIR_ENV} is not set")
    return R.qac_checkout()


def schema_errors(root, name, document):
    from jsonschema import Draft202012Validator, FormatChecker
    schema = json.loads((root / "schemas" / name).read_text())
    return sorted("/".join(map(str, e.absolute_path)) + ": " + e.message.split(" is ")[-1][:60]
                  for e in Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(document))


def test_results_pass_the_proposed_schema(inst, results, checkout):
    # The two Ch. 8 instances carry `stand_in_couplings` as a map of scalars (qac/instances.py).
    # The proposal allows one such map as an instance parameter, and nothing deeper.
    nested = sorted(k for k, v in results["inputs"]["parameters"].items() if isinstance(v, (dict, list)))
    assert nested == (["stand_in_couplings"] if inst.chapter == 8 else [])
    with R.assembled_root(checkout) as root:
        assert schema_errors(root, "results.schema.json", results) == []
        deeper = json.loads(json.dumps(results))
        deeper["inputs"]["parameters"]["probe"] = {"a": {"b": 1}}
        assert schema_errors(root, "results.schema.json", deeper) != []


def test_run_record_passes_the_proposed_schema(inst, checkout):
    with R.assembled_root(checkout) as root:
        assert schema_errors(root, "run.schema.json", json.loads((repro_dir(inst) / "run.json").read_text())) == []


def test_stock_results_schema_refuses_what_the_proposal_adds(inst, results, checkout):
    """v1.0 is written for chemistry. This pins what it refuses in our results, so that the
    proposal stays as small as it is and a change at QAC shows up here."""
    from jsonschema import Draft202012Validator
    with R.assembled_root(checkout, stock=True) as root:
        schema = json.loads((root / "schemas" / "results.schema.json").read_text())
    refused = {("/".join(str(x) for x in e.absolute_path), e.validator)
               for e in Draft202012Validator(schema).iter_errors(results)}
    expected = {("", "additionalProperties"),                    # the top-level `derived` block
                ("tooling/packages", "required"),                # `qdk-chemistry` pin
                ("inputs", "required"), ("inputs", "additionalProperties")}
    expected |= {(f"physical/{k}", "additionalProperties") for k in range(len(S.IDS))}   # logical_qubits, t_states_per_rotation
    expected |= {(f"physical/{k}/architecture", "additionalProperties") for k in range(len(S.IDS))}   # platform
    expected |= {(f"physical/{k}/code", "additionalProperties")                           # the code variant
                 for k, spec in enumerate(S.SCENARIOS) if spec.get("code", "surface") != "surface"}
    assert refused == expected


def have_text():
    return all((R.CLAIMS / i.slug / "claim.yaml").exists() for i in I.INSTANCES)


@pytest.mark.skipif(not have_text(), reason="the records' text is not in this checkout")
def test_whole_records_validate_under_the_proposal(checkout):
    pytest.importorskip("yaml")
    code, problems = R.validate(checkout)
    assert (code, problems) == (0, [])


@pytest.mark.skipif(not have_text(), reason="the records' text is not in this checkout")
def test_whole_records_fail_the_stock_schemas_in_the_known_places(checkout):
    pytest.importorskip("yaml")
    code, problems = R.validate(checkout, stock=True)
    assert code == 1
    seen = set()
    for line in problems:
        m = re.match(r"\[error\] claims/([a-z0-9-]+)/claim\.yaml#(\S+): '(\w+)' is not one of", line)
        assert m, line
        slug, where, value = m.groups()
        seen.add((slug, "domain" if where == "domain" else "finding", value))
    import yaml
    expected = set()
    for i in I.INSTANCES:
        domain = yaml.safe_load((R.CLAIMS / i.slug / "claim.yaml").read_text())["domain"]
        assert domain in ("high_energy_physics", "nuclear_physics")     # the two the proposal adds
        expected |= {(i.slug, "domain", domain), (i.slug, "finding", "rotation_count"), (i.slug, "finding", "hard_operations")}
    assert seen == expected and len(problems) == len(expected)
