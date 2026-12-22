"""The inputs of the reproduction directories, as qac/stage.py lays them out.

For the record without a second variant the layout must stay what is committed. For the
records of Chs. 2, 3, 4, 5 and 8 each reproduction holds the measured or the unitary file, as its
tool's scenario module says.
"""

import hashlib
import json

import pytest

pytest.importorskip("yaml")

from qac import build_records as BR
from qac import instances as I
from qac import logical as L
from qac import registry as R
from qac import stage
import _ruling

STAGED = ("circuit.qasm", "instance.json", "reproduce.py", "scenarios.json")
OLD_KEYS = ["claim_id", "reproduction_id", "circuit_file", "circuit_sha256", "source_repository", "source_path",
            "walk_steps", "walk_steps_meaning", "eps_syn", "parameters"]
PAIRS = [(inst, repro) for inst in I.INSTANCES for repro in BR.REPRODUCTIONS]


def committed(inst, repro):
    return R.CLAIMS / inst.slug / "reproductions" / repro["id"]


@pytest.fixture(params=PAIRS, ids=lambda p: f"{p[0].slug}/{p[1]['id']}")
def pair(request):
    inst, repro = request.param
    if not (committed(inst, repro) / "instance.json").exists():
        pytest.skip("not laid out")
    return request.param


def test_variant_table():
    assert {r["id"]: r["variant"] for r in BR.REPRODUCTIONS} == {
        "pbc-2026-12": BR.P.CIRCUIT_VARIANT, "qdk-2026-12": BR.S.CIRCUIT_VARIANT, "qlx-2026-12": BR.Q.CIRCUIT_VARIANT,
        "tour-de-gross-2026-12": BR.B.CIRCUIT_VARIANT, "vendor-tables-2026-12": BR.T.CIRCUIT_VARIANT}
    assert all(r["variant"] in I.VARIANTS for r in BR.REPRODUCTIONS)
    old = I.BY_SLUG["scalar-de-sitter-step-lamm-2026"]
    assert {stage.staged_variant(old, r) for r in BR.REPRODUCTIONS} == {"measured"}
    with pytest.raises(SystemExit):
        stage.staged_variant(I.BY_SLUG["scalar-bubble-6x6-lamm-2026"], {"id": "x", "variant": "toffoli"})


def test_committed_layout_is_what_stage_writes(pair):
    inst, repro = pair
    d = committed(inst, repro)
    variant = stage.staged_variant(inst, repro)
    assert (d / "circuit.qasm").read_bytes() == I.circuit_bytes(inst, variant)
    assert (d / "instance.json").read_text() == json.dumps(stage.staged_instance(inst, repro), indent=2) + "\n"
    assert json.loads((d / "scenarios.json").read_text()) == json.loads(json.dumps(list(repro["scenarios"])))
    if I.has_unitary_variant(inst) or repro["id"] in stage.RESTAGED_IN_EVERY_RECORD:
        # The four older records keep the script they were run with until they are rebuilt.
        # A run made before the ruling of 2026-12-20 keeps its script, which differs from
        # today's only in the fold. A directory without a run holds today's script.
        _ruling.check_script(d, R.HERE / repro["script"])


def test_instance_json(pair):
    inst, repro = pair
    staged = json.loads((committed(inst, repro) / "instance.json").read_text())
    text = (committed(inst, repro) / "instance.json").read_text()
    assert "/home/" not in text and "/Users/" not in text and "@" not in text
    assert staged["circuit_sha256"] == hashlib.sha256((committed(inst, repro) / "circuit.qasm").read_bytes()).hexdigest()
    assert (I.REPO / staged["source_path"]).exists() and staged["walk_steps"] == inst.walk_steps
    if not I.has_unitary_variant(inst):
        assert list(staged) == OLD_KEYS and staged["parameters"] == inst.parameters
        assert staged["circuit_sha256"] == inst.qasm_sha256 and staged["source_path"] == inst.qasm
        return
    variant = staged["variant"]
    assert variant == repro["variant"] and list(staged)[:len(OLD_KEYS)] == OLD_KEYS
    assert staged["circuit_sha256"] == I.circuit_sha256(inst, variant)
    assert staged["source_path"] == I.source_path(inst, variant)
    assert staged["parameters"] == {**inst.parameters, "circuit_variant": I.variant_name(inst, variant)}
    whole = variant == "unitary" and inst.unitary_layout is not None       # the Ch. 5 file, committed whole
    assert ("assembly" in staged) == (inst.assembly is not None or whole)
    if whole:
        a = staged["assembly"]
        assert a["statement"] == I.layout_statement(inst) and "manifest" not in a and a["steps"] == inst.walk_steps
        lines = (committed(inst, repro) / "circuit.qasm").read_text().split("\n")
        assert lines.pop() == "" and len(lines) == a["header_lines"] + a["steps"] * a["lines_per_step"] + a["epilogue_lines"]
        step = [lines[a["header_lines"] + k * a["lines_per_step"]:][:a["lines_per_step"]] for k in range(a["steps"])]
        assert all(s == step[1] for s in step[2:]) and step[0] != step[1]
    if inst.assembly is not None:
        a = staged["assembly"]
        assert a["statement"] == I.assembly_statement(inst, variant) and (I.REPO / a["manifest"]).exists()
        lines = (committed(inst, repro) / "circuit.qasm").read_text().split("\n")
        assert lines.pop() == "" and a["steps"] == inst.walk_steps and inst.assembly[1] == "headline"
        assert len(lines) == a["header_lines"] + a["steps"] * a["lines_per_step"] + a["epilogue_lines"]
        assert all(line.startswith(("OPENQASM", "include", "qubit", "bit")) for line in lines[:a["header_lines"]])
        step = [lines[a["header_lines"] + k * a["lines_per_step"]:][:a["lines_per_step"]] for k in range(a["steps"])]
        assert all(s == step[1] for s in step[2:])
        changed = [(x, y) for x, y in zip(step[0], step[1]) if x != y]
        assert len(changed) == a["first_step_changed_lines"] > 0
        assert all(x.startswith("rz(") and y.startswith("rz(") and x.split(")")[1] == y.split(")")[1] for x, y in changed)
    if variant == "measured":
        assert "record_circuit" not in staged and "fold_over_record_circuit" not in staged
        assert staged["circuit_sha256"] == inst.qasm_sha256
    else:
        assert staged["record_circuit"] == {"variant": "measured", "circuit_variant": inst.variant,
                                            "circuit_sha256": inst.qasm_sha256, "source_path": inst.qasm}
        assert staged["circuit_sha256"] != inst.qasm_sha256
        assert staged["fold_over_record_circuit"] == pytest.approx(I.unitary_over_measured(inst), rel=1e-5)
        assert staged["fold_over_record_circuit"] > 1 and (I.REPO / staged["fold_locator"].split(",")[0]).exists()


def test_staged_circuit_reads_as_its_variant(pair):
    inst, repro = pair
    if not I.has_unitary_variant(inst) or repro["id"] not in ("qdk-2026-12", "pbc-2026-12"):
        pytest.skip("one measured and one unitary directory per record are read")
    text = (committed(inst, repro) / "circuit.qasm").read_text()
    ours, control = L.logical_counts(text, inst.walk_steps), L.classical_control_counts(text)
    theirs = I.circuit_counts(inst, repro["variant"])
    assert (ours["toffoli_count"], ours["rotation_count"], ours["t_count"]) == (
        theirs["toffoli"], theirs["rotations"], theirs["fixed_t"])
    assert (control["conditioned_gate_count"] > 0) == (repro["variant"] == "measured")


@pytest.mark.parametrize("inst", I.INSTANCES, ids=lambda i: i.slug)
def test_layout_writes_the_four_inputs_and_nothing_else(inst, tmp_path):
    if not (R.CLAIMS / inst.slug / "reproductions").exists():
        pytest.skip("not laid out")
    BR.layout(inst, tmp_path)
    written = sorted(p.relative_to(tmp_path / inst.slug).as_posix() for p in (tmp_path / inst.slug).rglob("*") if p.is_file())
    assert written == sorted(f"reproductions/{r['id']}/{name}" for r in BR.REPRODUCTIONS for name in STAGED)
    for repro in BR.REPRODUCTIONS:
        for name in STAGED:
            if name == "reproduce.py":
                # A fresh layout writes today's script. A committed run keeps the script it was run with.
                if I.has_unitary_variant(inst) or repro["id"] in stage.RESTAGED_IN_EVERY_RECORD:
                    assert (tmp_path / inst.slug / "reproductions" / repro["id"] / name).read_bytes() == \
                           (R.HERE / repro["script"]).read_bytes()
                    _ruling.check_script(committed(inst, repro), R.HERE / repro["script"])
                continue
            assert (tmp_path / inst.slug / "reproductions" / repro["id"] / name).read_bytes() == \
                   (committed(inst, repro) / name).read_bytes(), (repro["id"], name)


def test_stage_command_touches_one_directory(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(stage, "CLAIMS", tmp_path)
    slug, rid = "scalar-bubble-6x6-lamm-2026", "pbc-2026-12"
    assert stage.main([slug, rid]) == 0
    assert capsys.readouterr().out.strip() == f"{slug}/reproductions/{rid}"
    assert sorted(p.relative_to(tmp_path).as_posix() for p in tmp_path.rglob("*") if p.is_file()) == \
           sorted(f"{slug}/reproductions/{rid}/{name}" for name in STAGED)
    # a record with one circuit file is not restaged by this command
    for bad in ([slug], [slug, "no-such-reproduction"], ["no-such-record", rid], [],
                ["scalar-de-sitter-step-lamm-2026", rid]):
        with pytest.raises(SystemExit):
            stage.main(bad)
    assert not (tmp_path / "scalar-de-sitter-step-lamm-2026").exists()
    # except its QLX reproduction, which holds the script of today in every record
    assert stage.RESTAGED_IN_EVERY_RECORD == (BR.Q.REPRODUCTION_ID,)
    assert stage.main(["logdet-staggered-lamm-2026", BR.Q.REPRODUCTION_ID]) == 0
    staged = tmp_path / "logdet-staggered-lamm-2026" / "reproductions" / BR.Q.REPRODUCTION_ID
    assert sorted(p.name for p in staged.iterdir()) == sorted(STAGED)
    assert (staged / "reproduce.py").read_bytes() == (R.HERE / "reproduce_qlx.py").read_bytes()


def test_number_slots_of_a_record_with_two_variants():
    old = BR.number_slots(I.BY_SLUG["scalar-de-sitter-step-lamm-2026"])
    assert sorted(old) == ["fixed_t", "hard_ops", "lq", "lq_range", "rotations", "toffoli"]
    # Ch. 4 has a measured file since 2026-12-20. Its 672 AND gates that act in place stay one
    # Toffoli gate each in the unitary file, so that file has 1,680 more Toffoli gates and not 2,352.
    ch4 = BR.number_slots(I.BY_SLUG["logdet-staggered-lamm-2026"])
    assert (ch4["toffoli"], ch4["circuit_fold"], ch4["hard_ops_exact"]) == ("2,352", "16,526", "16,526")
    assert (ch4["unitary_toffoli"], ch4["unitary_fold"], ch4["unitary_ratio"]) == ("4,032", "23,246", "1.41")
    new = BR.number_slots(I.BY_SLUG["scalar-bubble-6x6-lamm-2026"])
    assert {"fixed_t", "hard_ops", "lq", "lq_range", "rotations", "toffoli"} < set(new)
    assert (new["hard_ops_exact"], new["circuit_fold"], new["unitary_fold"]) == ("896,492", "896,492", "913,772")
    assert new["unitary_ratio"] == "1.02" and new["unitary_toffoli"] == "8,640" and new["lq_range"] == "174"
    assert new["unitary_reproductions"] == ", ".join(r["id"] for r in BR.REPRODUCTIONS if r["variant"] == "unitary")
    he4 = BR.number_slots(I.BY_SLUG["he4-dipole-hadamard-lamm-2026"])
    assert (he4["lq_range"], he4["circuit_fold"], he4["unitary_fold"], he4["unitary_ratio"]) == (
        "91 to 106", "51,224", "101,988", "1.99")
    assert he4["hard_ops_exact"] == "51,425"
    assert he4["assembly_statement"] == "" and new["assembly_statement"].startswith("The circuit is the `headline` assembly")
