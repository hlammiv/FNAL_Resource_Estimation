"""The circuit files, read by qac/logical.py, against the circuits' own counts and the models."""

import json

import pytest

from qac import instances as I
from qac import logical as L

# Rotation depth the QDK (qdk 1.33.1) reports for each circuit file. test_records.py checks the
# same numbers against the committed results.json when the reproductions are present.
QDK_ROTATION_DEPTH = {
    "su2-bt-2p1d-transport-lamm-2026": 552,
    "four-nucleon-correlator-lamm-2026": 811,
    "scalar-de-sitter-step-lamm-2026": 46,
    "logdet-staggered-lamm-2026": 336,
}
MEASUREMENTS = {
    "su2-bt-2p1d-transport-lamm-2026": 0,
    "four-nucleon-correlator-lamm-2026": 1,
    "scalar-de-sitter-step-lamm-2026": 0,
    "logdet-staggered-lamm-2026": 1,
}


@pytest.fixture(scope="module", params=I.INSTANCES, ids=lambda i: i.slug)
def inst(request):
    return request.param


def test_instance_table_is_consistent():
    assert len(I.BY_SLUG) == len(I.INSTANCES) == 4
    assert set(QDK_ROTATION_DEPTH) == set(I.BY_SLUG)
    for i in I.INSTANCES:
        assert i.slug.endswith("-lamm-2026")
        assert i.classical_status in ("solved_classically", "not_solved_classically_at_target_accuracy",
                                      "contested", "unknown")


def test_circuit_file_is_the_pinned_one(inst):
    assert L.sha256(inst.qasm_path) == inst.qasm_sha256


def test_counts_equal_the_circuits_own_count(inst):
    ours = L.logical_counts_file(inst.qasm_path, inst.walk_steps)
    theirs = I.circuit_counts(inst)
    assert ours["toffoli_count"] == ours["ccz_count"] + ours["ccix_count"] == theirs["toffoli"]
    assert ours["rotation_count"] == theirs["rotations"]
    assert ours["t_count"] == theirs["fixed_t"]
    assert ours["measurement_count"] == MEASUREMENTS[inst.slug]
    assert ours["walk_steps"] == inst.walk_steps


def test_rotation_depth_follows_the_qdk_layering(inst):
    assert L.logical_counts_file(inst.qasm_path, inst.walk_steps)["rotation_depth"] == QDK_ROTATION_DEPTH[inst.slug]


def test_fold_reproduces_the_model(inst):
    fold, model = I.check_counts_match_model(inst)
    if inst.chapter == 7:
        # Known and declared in the record: the file is the step with both end shears (72,661 T),
        # the model's shot is the step with the first shear (68,703 T) plus a stated 30,000 T preparation.
        counts = json.loads((I.REPO / inst.counts_json).read_text())
        assert fold == pytest.approx(counts["variants"]["full"]["t_total"], rel=1e-12)
        assert model == pytest.approx(counts["variants"]["in_shear_only"]["t_total"] + 30000.0, rel=1e-12)
        assert round(fold) == 72661 and round(model) == 98703
    else:
        assert fold == pytest.approx(model, rel=1e-12)


def test_reported_figures_have_locators(inst):
    figures = I.reported_figures(inst)
    assert {"logical_qubits", "t_count", "rotation_count", "hard_operations", "runtime_seconds"} <= set(figures)
    assert ("toffoli_count" in figures) == (I.circuit_counts(inst)["toffoli"] > 0)
    for figure in figures.values():
        assert figure["unit"] in ("count", "seconds") and len(figure["locator"]) >= 3
        assert figure["locator"].split(",")[0].strip().split(" ")[0] and (
            I.REPO / figure["locator"].split(",")[0].strip()).exists()
    # one shot at the report's serial rate: 1 us per T plus 0.1 ms
    assert figures["runtime_seconds"]["value"] == pytest.approx(
        I.model_result(inst)[2].hard_ops[inst.hard_ops_end] * 1e-6 + 1e-4, rel=1e-5)


def test_parser_refuses_what_it_does_not_know():
    head = 'OPENQASM 3.0;\ninclude "stdgates.inc";\nqubit[3] q;\n'
    assert L.logical_counts(head + "ccx q[0], q[1], q[2];\nrz(0.3) q[0];\nt q[1];\ntdg q[2];\n", 1) == {
        "walk_steps": 1, "num_qubits": 3, "t_count": 2, "rotation_count": 1, "rotation_depth": 1,
        "ccz_count": 1, "ccix_count": 0, "measurement_count": 0, "toffoli_count": 1}
    for bad in ("crz(0.1) q[0], q[1];", "rz q[0];", "cx q[0], q[0];", "h q[7];", "U(0,0,0) q[0];", "h r[0];"):
        with pytest.raises(ValueError):
            L.logical_counts(head + bad + "\n", 1)


def test_rotation_depth_rule():
    head = "OPENQASM 3.0;\nqubit[3] q;\n"
    # two rotations on different qubits share a layer; a CNOT then forces the next one later
    assert L.logical_counts(head + "rz(0.1) q[0];\nrz(0.2) q[1];\n", 1)["rotation_depth"] == 1
    assert L.logical_counts(head + "rz(0.1) q[0];\ncx q[0], q[1];\nrz(0.2) q[1];\n", 1)["rotation_depth"] == 2
    assert L.logical_counts(head + "rz(0.1) q[0];\nrz(0.2) q[0];\nrz(0.3) q[1];\n", 1)["rotation_depth"] == 2
