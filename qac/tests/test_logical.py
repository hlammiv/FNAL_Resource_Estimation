"""The circuit files, read by qac/logical.py, against the circuits' own counts and the models."""

import functools
import hashlib
import json

import pytest

from qac import instances as I
from qac import logical as L

# The reader's counts of the four circuits without classical control, as they were before the
# reader learned mid-circuit measurement, conditioned gates and `cy`. Key order included. Since
# 2026-12-20 those of Chs. 2, 4 and 5 are the unitary variants of the records' measured files.
BEFORE_FEED_FORWARD = {
    "su2-bt-2p1d-transport-lamm-2026": {
        "walk_steps": 6, "num_qubits": 176, "t_count": 3840, "rotation_count": 2496, "rotation_depth": 552,
        "ccz_count": 8448, "ccix_count": 0, "measurement_count": 0, "toffoli_count": 8448},
    "four-nucleon-correlator-lamm-2026": {
        "walk_steps": 6, "num_qubits": 36, "t_count": 744, "rotation_count": 1192, "rotation_depth": 811,
        "ccz_count": 2240, "ccix_count": 0, "measurement_count": 1, "toffoli_count": 2240},
    "scalar-de-sitter-step-lamm-2026": {
        "walk_steps": 1, "num_qubits": 192, "t_count": 1664, "rotation_count": 3584, "rotation_depth": 46,
        "ccz_count": 0, "ccix_count": 0, "measurement_count": 0, "toffoli_count": 0},
    "logdet-staggered-lamm-2026": {
        "walk_steps": 84, "num_qubits": 18, "t_count": 0, "rotation_count": 336, "rotation_depth": 336,
        "ccz_count": 4032, "ccix_count": 0, "measurement_count": 1, "toffoli_count": 4032},
}
# Rotation depth the QDK (qdk 1.33.1) reports for the circuit file without feed-forward.
# test_records.py checks it against the committed results.json when the reproduction is present.
QDK_ROTATION_DEPTH = {"scalar-de-sitter-step-lamm-2026": BEFORE_FEED_FORWARD["scalar-de-sitter-step-lamm-2026"]["rotation_depth"]}
# Rotation depth of our walk for the circuits with feed-forward, (measured, unitary). They pin
# the rule of `rotation_depth` for a conditioned gate. The QDK (qdk 1.33.1) reports 1,057, 648,
# 295, 30, 1,153 and 935 for the measured files: it does not make a conditioned gate wait for the
# measured bit (test_records.py).
OUR_ROTATION_DEPTH = {
    "su2-bt-2p1d-transport-lamm-2026": (1057, 552),
    "four-nucleon-correlator-lamm-2026": (596, 811),
    "logdet-staggered-lamm-2026": (336, 336),
    "he4-dipole-hadamard-lamm-2026": (15, 15),
    "scalar-bubble-6x6-lamm-2026": (1209, 1341),
    "scalar-bubble-8x8-lamm-2026": (978, 1130),
}
# AND gates of the measured files that act in place on a data qubit through an ancilla and a CNOT.
# The unitary file keeps each as one Toffoli gate.
IN_PLACE = {"su2-bt-2p1d-transport-lamm-2026": 6912, "logdet-staggered-lamm-2026": 672}
MEASUREMENTS = {
    "su2-bt-2p1d-transport-lamm-2026": 7680,
    "four-nucleon-correlator-lamm-2026": 1121,  # 1,120 AND erasures and the readout
    "scalar-de-sitter-step-lamm-2026": 0,
    "logdet-staggered-lamm-2026": 2353,         # 2,352 AND erasures and the readout
    "he4-dipole-hadamard-lamm-2026": 12692,     # 12,691 AND erasures and the readout
    "scalar-bubble-6x6-lamm-2026": 4320,
    "scalar-bubble-8x8-lamm-2026": 4608,
}
TWO_VARIANTS = tuple(i for i in I.INSTANCES if I.has_unitary_variant(i))
CH03, CH08 = I.REPO / I.CH03, I.REPO / I.CH08


@pytest.fixture(scope="module", params=I.INSTANCES, ids=lambda i: i.slug)
def inst(request):
    return request.param


@pytest.fixture(scope="module", params=TWO_VARIANTS, ids=lambda i: i.slug)
def dual(request):
    return request.param


@functools.lru_cache(maxsize=None)
def read(slug: str, variant: str = "measured") -> tuple[dict, dict]:
    """(logical counts, classical-control counts) of one variant of an instance's circuit."""
    inst = I.BY_SLUG[slug]
    n_qubits, ops = L.parse(I.circuit_text(inst, variant))
    return L._logical(n_qubits, ops, inst.walk_steps), L._classical_control(ops)


@functools.lru_cache(maxsize=None)
def read_file(path) -> tuple[dict, dict, int]:
    n_qubits, ops = L.parse(path.read_text(encoding="utf-8"))
    return L._logical(n_qubits, ops, 1), L._classical_control(ops), len(ops)


def test_instance_table_is_consistent():
    assert len(I.BY_SLUG) == len(I.INSTANCES) == 7
    assert set(QDK_ROTATION_DEPTH) | set(OUR_ROTATION_DEPTH) == set(I.BY_SLUG) == set(MEASUREMENTS)
    assert set(OUR_ROTATION_DEPTH) == {i.slug for i in TWO_VARIANTS}
    for i in I.INSTANCES:
        assert i.slug.endswith("-lamm-2026")
        assert i.classical_status in ("solved_classically", "not_solved_classically_at_target_accuracy",
                                      "contested", "unknown")


def test_circuit_file_is_the_pinned_one(inst):
    assert hashlib.sha256(I.circuit_bytes(inst)).hexdigest() == inst.qasm_sha256 == I.circuit_sha256(inst)
    if inst.assembly is None:
        assert L.sha256(inst.qasm_path) == inst.qasm_sha256
    else:
        with pytest.raises(ValueError):
            inst.qasm_path


def test_circuits_without_feed_forward_read_as_before(inst):
    if inst.slug not in BEFORE_FEED_FORWARD:
        pytest.skip("a circuit with feed-forward")
    variant = "unitary" if I.has_unitary_variant(inst) else "measured"
    path = I.REPO / inst.unitary_qasm if variant == "unitary" else inst.qasm_path
    assert json.dumps(read(inst.slug, variant)[0]) == json.dumps(BEFORE_FEED_FORWARD[inst.slug])
    assert json.dumps(L.logical_counts_file(path, inst.walk_steps)) == json.dumps(BEFORE_FEED_FORWARD[inst.slug])
    assert read(inst.slug, variant)[1] == {"feed_forward_measurement_count": 0, "conditioned_gate_count": 0}
    assert (variant == "unitary") == (inst.chapter in (2, 4, 5)) and inst.assembly is None and inst.model_keys is None


def test_counts_equal_the_circuits_own_count(inst):
    ours = read(inst.slug)[0]
    theirs = I.circuit_counts(inst)
    assert ours["toffoli_count"] == ours["ccz_count"] + ours["ccix_count"] == theirs["toffoli"]
    assert ours["rotation_count"] == theirs["rotations"]
    assert ours["t_count"] == theirs["fixed_t"]
    assert ours["measurement_count"] == MEASUREMENTS[inst.slug]
    assert ours["walk_steps"] == inst.walk_steps
    assert list(ours) == list(BEFORE_FEED_FORWARD["logdet-staggered-lamm-2026"])     # QAC's nine fields, no other


def test_rotation_depth_follows_the_qdk_layering(inst):
    if inst.slug in QDK_ROTATION_DEPTH:
        assert read(inst.slug)[0]["rotation_depth"] == QDK_ROTATION_DEPTH[inst.slug]
    else:
        depth = tuple(read(inst.slug, v)[0]["rotation_depth"] for v in I.VARIANTS)
        assert depth == OUR_ROTATION_DEPTH[inst.slug]


def test_fold_reproduces_the_model(inst):
    fold, model = I.check_counts_match_model(inst)
    counts = json.loads((I.REPO / inst.counts_json).read_text())
    if inst.chapter == 7:
        # Known and declared in the record: the file is the step with both end shears (72,661 T),
        # the model's shot is the step with the first shear (68,703 T) plus a stated 30,000 T preparation.
        assert fold == pytest.approx(counts["variants"]["full"]["t_total"], rel=1e-12)
        assert model == pytest.approx(counts["variants"]["in_shear_only"]["t_total"] + 30000.0, rel=1e-12)
        assert round(fold) == 72661 and round(model) == 98703
    elif inst.chapter == 3:
        # Known and declared in the record: since the ruling of 2026-12-19 the circuit and the
        # model have the same Toffolis. The circuit's rotation tree has 19 angles and the model's
        # 31 (circuits/ch03_he4_dipole_hadamard/README.md).
        block = counts["without_prepare_dagger"]["circuit"]["D600_measured"]
        assert fold == pytest.approx(block["t_total"], rel=1e-12)
        assert model == pytest.approx(counts["model"]["hard_ops"][1], rel=1e-12)
        assert fold / model == pytest.approx(block["t_over_model"], rel=1e-12)
        assert round(fold) == 51224 and round(model) == 51425
    elif inst.chapter == 8:
        # Since the ruling of 2026-12-19 the headline circuit equals the model on every line item.
        name = inst.counts_path[1]
        block = counts["instances"][name]["variants"]
        assert fold == pytest.approx(block["measure_second_order_readout_dropped"]["t_total"], rel=1e-12)
        assert model == pytest.approx(counts["model"]["instances"][name]["t_total"], rel=1e-12)
        assert fold == pytest.approx(model, rel=1e-12)
        assert round(model) == {20: 896492, 12: 958519}[inst.walk_steps]
    else:
        # Since the ruling of 2026-12-20 an AND is erased by a measurement at no T. The measured
        # files of Chs. 2, 4 and 5 do that, so a tool's fold of the file is the model.
        assert fold == pytest.approx(model, rel=1e-12)
        assert I.erased_toffolis(inst) == 0 and I.tool_fold(inst) == pytest.approx(fold, rel=1e-12)


def test_reported_figures_have_locators(inst):
    figures = I.reported_figures(inst)
    assert {"logical_qubits", "t_count", "rotation_count", "hard_operations", "runtime_seconds"} <= set(figures)
    assert ("toffoli_count" in figures) == (I.circuit_counts(inst)["toffoli"] > 0)
    for figure in figures.values():
        assert figure["unit"] in ("count", "seconds") and len(figure["locator"]) >= 3
        assert figure["locator"].split(",")[0].strip().split(" ")[0] and (
            I.REPO / figure["locator"].split(",")[0].strip()).exists()
    # one shot by the wall rule of 2026-12-20: max(1 us per T, 10 us per layer of the reaction depth) + 0.1 ms
    serial = I.model_figures(inst)["hard_ops"] * 1e-6
    assert figures["runtime_seconds"]["value"] == pytest.approx(max(serial, I.reaction_depth(inst)[0] * 1e-5) + 1e-4, rel=1e-5)
    # the reaction depth sets the shot of Chs. 2, 3 and 4, the T count that of the others
    depth_bound = {"four-nucleon-correlator-lamm-2026", "he4-dipole-hadamard-lamm-2026", "logdet-staggered-lamm-2026"}
    assert (I.reaction_depth(inst)[0] * 1e-5 > serial) == (inst.slug in depth_bound)
    assert figures["hard_operations"]["value"] == round(I.model_figures(inst)["hard_ops"])


def test_parser_refuses_what_it_does_not_know():
    head = 'OPENQASM 3.0;\ninclude "stdgates.inc";\nqubit[3] q;\n'
    assert L.logical_counts(head + "ccx q[0], q[1], q[2];\nrz(0.3) q[0];\nt q[1];\ntdg q[2];\n", 1) == {
        "walk_steps": 1, "num_qubits": 3, "t_count": 2, "rotation_count": 1, "rotation_depth": 1,
        "ccz_count": 1, "ccix_count": 0, "measurement_count": 0, "toffoli_count": 1}
    for bad in ("crz(0.1) q[0], q[1];", "rz q[0];", "cx q[0], q[0];", "h q[7];", "U(0,0,0) q[0];", "h r[0];",
                "cy q[0];", "cy q[1], q[1];", "h q[0]", "reset q[0];", "barrier q[0], q[1];", "qubit[2] q;"):
        with pytest.raises(ValueError):
            L.logical_counts(head + bad + "\n", 1)


def test_rotation_depth_rule():
    head = "OPENQASM 3.0;\nqubit[3] q;\n"
    # two rotations on different qubits share a layer; a CNOT then forces the next one later
    assert L.logical_counts(head + "rz(0.1) q[0];\nrz(0.2) q[1];\n", 1)["rotation_depth"] == 1
    assert L.logical_counts(head + "rz(0.1) q[0];\ncx q[0], q[1];\nrz(0.2) q[1];\n", 1)["rotation_depth"] == 2
    assert L.logical_counts(head + "rz(0.1) q[0];\nrz(0.2) q[0];\nrz(0.3) q[1];\n", 1)["rotation_depth"] == 2
    # cy is a two-qubit Clifford gate like cx and cz
    assert L.logical_counts(head + "rz(0.1) q[0];\ncy q[0], q[1];\nrz(0.2) q[1];\n", 1)["rotation_depth"] == 2


# ---------------------------------------------------------------- measurement and feed-forward

HEAD = 'OPENQASM 3.0;\ninclude "stdgates.inc";\nqubit[4] q;\nbit m;\nbit[2] c;\n'
# The two forms of an AND erasure in the circuit files: Ch. 3 and Ch. 8.
ERASE_CH03 = "h q[2];\nm = measure q[2];\nif (m) { cz q[0], q[1]; x q[2]; }\n"
ERASE_CH08 = "h q[2];\nc[1] = measure q[2];\nif (c[1]) { cz q[0], q[1]; }\nif (c[1]) { x q[2]; }\n"


@pytest.mark.parametrize("erase", (ERASE_CH03, ERASE_CH08), ids=("one block", "one gate per block"))
def test_both_forms_of_a_measured_erasure_read_the_same(erase):
    text = HEAD + "ccx q[0], q[1], q[2];\n" + erase + "t q[3];\nm = measure q[3];\n"
    assert L.logical_counts(text, 1) == {
        "walk_steps": 1, "num_qubits": 4, "t_count": 1, "rotation_count": 0, "rotation_depth": 0,
        "ccz_count": 1, "ccix_count": 0, "measurement_count": 2, "toffoli_count": 1}
    assert L.classical_control_counts(text) == {"feed_forward_measurement_count": 1, "conditioned_gate_count": 2}
    ops = L.parse(text)[1]
    conditioned = [op for op in ops if op.condition is not None]
    assert [(op.name, op.qubits) for op in conditioned] == [("cz", (0, 1)), ("x", (2,))]
    assert len({op.condition for op in conditioned}) == 1
    assert [op.bit for op in ops if op.name == "measure"][0] == conditioned[0].condition


def test_conditioned_gates_do_not_enter_the_gate_counts():
    """The T-count convention of the records: t + tdg, rz and ccx written in the file. A measured
    erasure adds one measurement and two conditioned Clifford gates and nothing to those."""
    body = "ccx q[0], q[1], q[2];\nrz(0.3) q[0];\ntdg q[1];\n"
    plain, erased = L.logical_counts(HEAD + body, 1), L.logical_counts(HEAD + body + ERASE_CH03, 1)
    assert {k: v for k, v in erased.items() if k != "measurement_count"} == \
           {k: v for k, v in plain.items() if k != "measurement_count"}
    assert (plain["measurement_count"], erased["measurement_count"]) == (0, 1)


def test_parser_refuses_classical_control_it_does_not_know():
    measured = "m = measure q[2];\n"
    for bad in (
        "if (m) { x q[2]; }",                                   # no measurement has written m
        measured + "if (c[0]) { x q[2]; }",                     # nor c[0]
        measured + "if (k) { x q[2]; }",                        # undeclared bit
        measured + "if (c) { x q[2]; }",                        # a whole register
        measured + "if (m == 1) { x q[2]; }",
        measured + "if (!m) { x q[2]; }",
        measured + "if (m) { t q[0]; }",                        # only Clifford gates may be conditioned
        measured + "if (m) { rz(0.3) q[0]; }",
        measured + "if (m) { ccx q[0], q[1], q[3]; }",
        measured + "if (m) { m = measure q[0]; }",
        measured + "if (m) { x q[2]; } else { z q[2]; }",
        measured + "if (m) { if (m) { x q[2]; } }",
        measured + "if (m) { x q[2] }",                         # gate without its semicolon
        measured + "if (m) { }",
        measured + "if (m) x q[2];",
        measured + "if (m) { x q[2]; ",
        measured + "if (m) { cz q[0], q[0]; }",
        measured + "while (m) { x q[2]; }",
        "k = measure q[2];",                                    # undeclared target
        "c = measure q[2];",
        "measure q[2] -> m;",
        "bit m;",                                               # declared twice
    ):
        with pytest.raises(ValueError):
            L.logical_counts(HEAD + bad + "\n", 1)
    # a comment may hold anything
    assert L.logical_counts(HEAD + measured + "// if (m) { t q[0]; }\n/* else { } */\n", 1)["t_count"] == 0


def test_rotation_depth_rule_for_a_conditioned_gate():
    def depth(body):
        return L.logical_counts(HEAD + body, 1)["rotation_depth"]

    # Walked as applied: the conditioned cz brings q[1] to the layer of q[0], as a plain cz does.
    assert depth("rz(0.1) q[0];\nm = measure q[2];\nif (m) { cz q[0], q[1]; }\nrz(0.2) q[1];\n") == 2
    assert depth("rz(0.1) q[0];\nm = measure q[2];\ncz q[0], q[1];\nrz(0.2) q[1];\n") == 2
    assert depth("rz(0.1) q[0];\nm = measure q[2];\nrz(0.2) q[1];\n") == 1
    # It waits for the outcome: the measured qubit is two layers deep, q[0] and q[1] are not.
    assert depth("rz(0.1) q[2];\nrz(0.1) q[2];\nm = measure q[2];\nif (m) { cz q[0], q[1]; }\nrz(0.2) q[1];\n") == 3
    assert depth("rz(0.1) q[2];\nrz(0.1) q[2];\nm = measure q[2];\nif (m) { x q[1]; }\nrz(0.2) q[1];\n") == 3
    assert depth("rz(0.1) q[2];\nrz(0.1) q[2];\nm = measure q[2];\nx q[1];\nrz(0.2) q[1];\n") == 2
    # The wait is for the layer at the time of the measurement, not for later gates on that qubit.
    assert depth("m = measure q[2];\nrz(0.1) q[2];\nrz(0.1) q[2];\nif (m) { x q[1]; }\nrz(0.2) q[1];\n") == 2
    # A measurement and a conditioned gate on the measured qubit itself take no layer.
    assert depth("rz(0.1) q[2];\nm = measure q[2];\nif (m) { x q[2]; }\nrz(0.2) q[2];\n") == 2


# ---------------------------------------------------------------- the new circuit directories

CH03_FILES = (("circuit", "D100_measured"), ("circuit", "D100_toffoli"), ("circuit", "D600_measured"),
              ("circuit", "D600_toffoli"), ("without_prepare_dagger", "D600_measured"),
              ("without_prepare_dagger", "D600_toffoli"))


@pytest.mark.parametrize("section,key", CH03_FILES)
def test_ch03_files_equal_their_counts_json(section, key):
    counts = json.loads((CH03 / "counts.json").read_text())
    if section == "circuit":
        theirs = counts["circuit"][key]
        path = CH03 / theirs["qasm"]["file"]
        assert path.stat().st_size == theirs["qasm"]["bytes"]
    else:
        # The two files without PREPARE-dagger have no `qasm` or `n_ops` in counts.json. The
        # block they leave out holds rotations and Clifford gates only.
        full = counts["circuit"][key]
        theirs = {**counts["without_prepare_dagger"]["circuit"][key], "registers": full["registers"]}
        path = CH03 / f"he4_dipole_{key}_noprepdag.qasm"
        theirs["n_measurements"] = full["n_measurements"]
    ours, control, n_ops = read_file(path)
    assert ours["num_qubits"] == theirs["logical_qubits"] == sum(theirs["registers"].values())
    assert ours["toffoli_count"] == theirs["n_toffoli"]
    assert ours["rotation_count"] == theirs["n_rot"] and ours["t_count"] == theirs["n_t_fixed"]
    assert ours["measurement_count"] == theirs["n_measurements"]
    assert control == {"feed_forward_measurement_count": theirs["n_and_erasures"],
                       "conditioned_gate_count": 2 * theirs["n_and_erasures"]}
    if section != "circuit":
        return
    # counts.json takes an erasure (h, measure, the two conditioned gates) as one operation
    assert n_ops - 3 * theirs["n_and_erasures"] == theirs["n_ops"]
    assert n_ops == (theirs["n_toffoli"] + theirs["n_rot"] + theirs["n_t_fixed"] + theirs["n_clifford"]
                     + 4 * theirs["n_and_erasures"] + 1)


def ch08_units():
    counts = json.loads((CH08 / "counts.json").read_text())
    return [(name, cphase) for name, block in counts["instances"].items() for cphase in block["one_step_unit"]]


@pytest.mark.parametrize("name,cphase", ch08_units())
def test_ch08_step_files_equal_their_counts_json(name, cphase):
    theirs = json.loads((CH08 / "counts.json").read_text())["instances"][name]["one_step_unit"][cphase]
    ours, control, n_ops = read_file(CH08 / theirs["file"])
    assert ours["num_qubits"] == theirs["qubits"] and n_ops == theirs["n_gates"]
    assert ours["toffoli_count"] == theirs["n_toffoli"]
    assert ours["rotation_count"] == theirs["n_rot"] and ours["t_count"] == theirs["n_t_fixed"]
    assert ours["measurement_count"] == theirs["n_measure"]
    assert control == {"feed_forward_measurement_count": theirs["n_measure"],
                       "conditioned_gate_count": 2 * theirs["n_measure"]}


def test_ch08_has_no_file_the_tests_above_miss():
    listed = {u["file"] for b in json.loads((CH08 / "counts.json").read_text())["instances"].values()
              for u in b["one_step_unit"].values()}
    assert listed == {p.name for p in CH08.glob("*.qasm")} and len(listed) == 7
    assert len(list(CH03.glob("*.qasm"))) == len(CH03_FILES) == 6


def test_ch08_assemblies_have_the_checksums_of_the_manifest():
    manifest = json.loads((CH08 / "manifest.json").read_text())
    for entry in manifest["files"]:
        unit = (CH08 / entry["unit_file"]).read_text(encoding="utf-8")
        assert hashlib.sha256(unit.encode()).hexdigest() == entry["unit_sha256"]
        for name, full in entry["full_circuits"].items():
            text = I.assemble(unit, entry, name)
            assert hashlib.sha256(text.encode()).hexdigest() == full["sha256"], (entry["unit_file"], name)
            assert len(text.encode()) == full["bytes"]
    with pytest.raises(ValueError):
        I.assemble(unit, entry, "readout_dropped")
    with pytest.raises(ValueError):
        I.assemble(unit.replace("rz(", "rz( ", 1), entry, "exact")


@pytest.mark.parametrize("variant", I.VARIANTS)
def test_assembled_circuit_equals_its_counts_json(dual, variant):
    if dual.assembly is None:
        pytest.skip("a whole file, covered by test_ch03_files_equal_their_counts_json")
    node = json.loads((I.REPO / dual.counts_json).read_text())
    for key in (dual.counts_path if variant == "measured" else dual.unitary_counts_path):
        node = node[key]
    ours, control = read(dual.slug, variant)
    assert ours["num_qubits"] == node["qubits_declared"]
    assert ours["toffoli_count"] == node["n_toffoli"]
    assert ours["rotation_count"] == node["n_rot"] and ours["t_count"] == node["n_t_fixed"]
    assert ours["measurement_count"] == node["n_measure"]
    assert control == {"feed_forward_measurement_count": node["n_measure"], "conditioned_gate_count": node["n_conditioned"]}
    entry = I.manifest_entry(dual, variant)
    assert dual.assembly[1] == "headline"
    full = entry["full_circuits"]["headline"]
    assert (full["n_toffoli"], full["n_rot"], full["n_t_fixed"]) == (node["n_toffoli"], node["n_rot"], node["n_t_fixed"])
    assert full["sha256"] == I.circuit_sha256(dual, variant) and entry["repetitions"] == dual.walk_steps
    assert (full["product"], full["boundary"]) == ("second_order", "readout_dropped") == (node["product"], node["boundary"])
    # The record holds the headline circuit, not the step repeated or the first-order circuit of
    # before the ruling: both of those have more rotations.
    for name in ("exact", "explicit"):
        other = entry["full_circuits"][name]
        assert other["n_rot"] > full["n_rot"] and other["sha256"] != full["sha256"]


# ---------------------------------------------------------------- the two variants of an instance

def test_unitary_variant_is_the_same_circuit_with_a_second_toffoli(dual):
    measured, control = read(dual.slug)
    unitary, none = read(dual.slug, "unitary")
    erasures = control["feed_forward_measurement_count"]
    in_place = IN_PLACE.get(dual.slug, 0)
    assert none == {"feed_forward_measurement_count": 0, "conditioned_gate_count": 0}
    assert control["conditioned_gate_count"] == 2 * erasures and erasures == measured["toffoli_count"]
    assert unitary["toffoli_count"] == 2 * measured["toffoli_count"] - in_place
    assert unitary["measurement_count"] == measured["measurement_count"] - erasures
    for key in ("walk_steps", "num_qubits", "t_count", "rotation_count"):
        assert unitary[key] == measured[key], key
    assert I.circuit_counts(dual, "unitary") == {"toffoli": unitary["toffoli_count"], "rotations": unitary["rotation_count"],
                                                 "fixed_t": unitary["t_count"]}
    assert hashlib.sha256(I.circuit_bytes(dual, "unitary")).hexdigest() == dual.unitary_sha256


def test_ratio_of_the_two_folds(dual):
    counts = json.loads((I.REPO / dual.counts_json).read_text())
    ratio = I.unitary_over_measured(dual)
    four_per_erasure = 4 * (read(dual.slug)[1]["feed_forward_measurement_count"] - IN_PLACE.get(dual.slug, 0))
    assert I.circuit_fold(dual, "unitary") - I.circuit_fold(dual) == pytest.approx(four_per_erasure, rel=1e-12)
    if dual.chapter in (2, 4, 5):
        block = counts["measured"]
        block = block if dual.chapter == 2 else block[{4: "literal", 5: "full"}[dual.chapter]]
        measured = block["t_total_report" if dual.chapter == 2 else "t_total"]
        assert ratio == pytest.approx(block["t_total_tool_fold_unitary_file"] / measured, rel=1e-12)
        assert f"{ratio:.3f}" == {2: "1.161", 4: "1.407", 5: "1.037"}[dual.chapter]
    elif dual.chapter == 3:
        block = counts["without_prepare_dagger"]["circuit"]
        assert ratio == pytest.approx(block["D600_toffoli"]["t_total"] / block["D600_measured"]["t_total"], rel=1e-12)
        assert f"{ratio:.3f}" == "1.991"
    else:
        block = counts["instances"][dual.counts_path[1]]["variants"]
        assert ratio == pytest.approx(block["toffoli_second_order_readout_dropped"]["t_total"]
                                      / block["measure_second_order_readout_dropped"]["t_total"], rel=1e-12)
        assert f"{ratio:.3f}" == "1.019"


def test_what_the_instances_take_from_the_models():
    import estimates
    he4, b6, b8 = (I.BY_SLUG[s] for s in ("he4-dipole-hadamard-lamm-2026", "scalar-bubble-6x6-lamm-2026",
                                          "scalar-bubble-8x8-lamm-2026"))
    # Ch. 3: the model gives a band over D. The record is its D = 600 end.
    m3 = estimates.load(3)
    a3 = m3.Assumptions()
    r3 = m3.model(a3, "2028")
    assert tuple(r3.intermediates["d_range"]) == (100, 600) and he4.parameters["configurations_D"] == 600
    assert I.model_figures(he4)["hard_ops_band"] == tuple(r3.hard_ops) and he4.hard_ops_end == 1
    # since the ruling of 2026-12-20 the register is the circuit's, the provisioned band a record
    assert I.model_figures(he4)["lq"] == tuple(r3.intermediates["peak_lq"]) == (91, 106) and tuple(r3.lq) == (120, 170)
    assert "The model provisions 120 to 170" in I.reported_figures(he4)["logical_qubits"]["note"]
    note = I.reported_figures(he4)["hard_operations"]["note"]
    assert "6,945 to 51,425 for D = 100 to 600" in note and note.endswith("This is the D = 600 end")
    assert he4.precision == float(a3.eps_2028.lo) and "eps_2028" in he4.precision_locator
    # Ch. 8: the benchmark is the model's headline row, the 8x8 circuit one of its family rows.
    m8 = estimates.load(8)
    a8 = m8.Assumptions()
    r8 = m8.model(a8, "2028")
    assert I.model_figures(b6)["hard_ops"] == float(r8.hard_ops[1]) and I.model_figures(b6)["lq"] == (174, 174)
    rows = {row[0]: row for row in m8.INSTANCE_ROWS(a8, "2028", r8)}
    family = rows["family $8^2$, $N_\\phi{=}16$"]
    assert I.model_figures(b8)["hard_ops"] == family[2][1] == r8.intermediates["family_8x8_nphi16_t_raw"]
    assert I.model_figures(b8)["lq"] == tuple(family[1]) == (286, 286)
    assert "not printed in the chapter" in family[3]["note"]
    assert "intermediates['family_8x8_nphi16_t_raw']" in I.reported_figures(b8)["hard_operations"]["locator"]
    assert b6.precision == b8.precision == float(a8.accuracy.lo)
    assert (b6.walk_steps, b8.walk_steps) == (int(a8.n_trot_2028.lo), int(a8.n_trot_family.lo))
    for b in (b6, b8):
        p = I.manifest_entry(b)["parameters"]
        q = b.parameters
        assert (p["n_steps"], p["n_q"], p["n_workspace"]) == (q["trotter_steps"], q["qubits_per_site"], q["workspace_qubits"])
        assert (p["dt_mphi"], p["a_mphi"]) == (q["dt_m_phi"], q["a_m_phi"]) and 2 ** p["n_q"] == q["field_points_per_site"]
        assert q["stand_in_couplings"] == {"alpha": p["alpha"], "lambda_over_m_phi": p["lam_over_mphi"]}
        assert q["lattice"].startswith("x".join(str(d) for d in p["dims"]))
        assert I.assembly_statement(b).count(".") == 4 and "headline circuit" in I.assembly_statement(b)   # two sentences and two file names
    assert I.assembly_statement(he4) is None
