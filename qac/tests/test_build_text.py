"""What qac/build_records.py does with the sentences of a record: blocks of the narrative that
a record replaces, sentences of common.yaml that a record replaces, the record of a reproduction
that stopped, the figure map of a run on the unitary file, and the script a reproduction keeps.

The last test rebuilds every record from the committed inputs and results and compares the
generated files byte for byte.
"""

import hashlib
import json
import shutil

import pytest

yaml = pytest.importorskip("yaml")

from qac import build_records as BR
from qac import instances as I
from qac import registry as R
from qac import stage

BY_NAME = {r["name"]: r for r in BR.REPRODUCTIONS}
# The reproductions that were run and stopped without results, with the line each stopped with.
ATTEMPTS = {
    ("scalar-bubble-6x6-lamm-2026", "qlx"): "qlx-surface-ten-factories: the factories alone exceed the failure budget",
    ("scalar-bubble-8x8-lamm-2026", "qlx"): "qlx-surface-ten-factories: the factories alone exceed the failure budget",
    ("scalar-bubble-8x8-lamm-2026", "tables"): "walking-cat-q70-ch2: 286 qubits do not fit the 204 of 34xQ70 + 9xCH2",
}
STAGED = ["circuit.qasm", "instance.json", "reproduce.py", "scenarios.json"]
BUILT = [i for i in I.INSTANCES if (R.CLAIMS / i.slug / "claim.yaml").exists()]


def load(path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


# ------------------------------------------------------------------ blocks of the narrative

TEMPLATE = "first\n[[?middle]]\ndefault [[slot]]\nsecond line\n[[/middle]]\n[[+extra]]\nlast\n"


def test_block_keeps_its_default_and_leaves_no_marker():
    assert BR.block_names(TEMPLATE) == {"middle", "extra"}
    assert BR.apply_blocks(TEMPLATE, {}) == "first\ndefault [[slot]]\nsecond line\nlast\n"


def test_block_is_replaced_by_the_text_of_a_record():
    out = BR.apply_blocks(TEMPLATE, {"middle": "own sentence\n", "extra": "one more\n"})
    assert out == "first\nown sentence\none more\n\nlast\n"


def test_blocks_of_the_template_are_closed_and_named_once():
    template = (BR.TEXT / "narrative.md.in").read_text(encoding="utf-8")
    names = BR.block_names(template)
    assert {"qlx_section", "tables_section", "pbc_intro", "qlx_reproducing", "tables_reproducing", "qdk_note"} <= names
    resolved = BR.apply_blocks(template, {})
    assert "[[?" not in resolved and "[[/" not in resolved and "[[+" not in resolved
    for inst in BUILT:
        text = BR.load_text(f"{inst.slug}.yaml")
        # a text may not name a block the template does not have under a block-like key
        for key in text:
            if key.endswith(("_section", "_intro", "_closing", "_reproducing", "_comparison")):
                assert key in names or f"[[{key}]]" in template, (inst.slug, key)


def test_the_first_four_records_replace_no_block_and_no_sentence():
    template = (BR.TEXT / "narrative.md.in").read_text(encoding="utf-8")
    for inst in I.INSTANCES:
        if I.has_unitary_variant(inst):
            continue
        text = BR.load_text(f"{inst.slug}.yaml")
        assert "overrides" not in text and not set(text) & BR.block_names(template), inst.slug
        assert not [k for k in text if k.endswith(("_attempt", "_headline"))]


# ------------------------------------------------------------------ sentences a record replaces

COMMON = {"interpretation": "shared", "notes": ["a", "b"],
          "tool": {"deviations": [{"aspect": "Code distance", "why": "old"}, {"aspect": "Other", "why": "kept"}]}}


def test_override_by_key_index_and_aspect():
    out = BR.apply_overrides(COMMON, {"interpretation": "own", "notes.1": "c",
                                      "tool.deviations[Code distance].why": "new"})
    assert out["interpretation"] == "own" and out["notes"] == ["a", "c"]
    assert [d["why"] for d in out["tool"]["deviations"]] == ["new", "kept"]
    assert COMMON["interpretation"] == "shared" and COMMON["notes"] == ["a", "b"]      # the shared text is not changed
    assert COMMON["tool"]["deviations"][0]["why"] == "old"


@pytest.mark.parametrize("path", ["no_such_key", "notes.2", "tool.deviations[No such aspect].why", "tool.missing.why"])
def test_override_of_a_sentence_that_does_not_exist_stops_the_build(path):
    with pytest.raises(SystemExit):
        BR.apply_overrides(COMMON, {path: "x"})


def test_every_override_of_a_record_names_a_sentence_of_common_yaml():
    common = BR.load_text("common.yaml")
    for inst in BUILT:
        overrides = BR.load_text(f"{inst.slug}.yaml").get("overrides", {})
        BR.apply_overrides(common, overrides)          # raises on a path that is not there
        for path in overrides:
            if path.endswith("interpretation_label"):
                assert overrides[path] in ("consistent_with_caveats", "architecture_dependent", "inconclusive")


def test_an_unknown_slot_stops_the_build():
    assert BR.fill("a [[x]] b {{ kept | n }}", {"x": " 1 "}) == "a 1 b {{ kept | n }}"
    with pytest.raises(SystemExit, match="unknown slot"):
        BR.fill("[[y]]", {})
    with pytest.raises(SystemExit, match="no results in this record"):
        BR.fill("[[i_qlx]]", {})


# ------------------------------------------------------------------ reproductions that stopped

def test_the_attempts_are_the_directories_without_results():
    found = set()
    for inst in BUILT:
        for repro in BR.REPRODUCTIONS:
            d = R.CLAIMS / inst.slug / "reproductions" / repro["id"]
            done = R.CLAIMS / inst.slug / "estimates" / f"reproduction-{repro['id']}.yaml"
            stopped = R.CLAIMS / inst.slug / "estimates" / f"attempt-{repro['id']}.yaml"
            if (d / "results.json").exists():
                assert done.exists() and not stopped.exists(), (inst.slug, repro["id"])
            else:
                found.add((inst.slug, repro["name"]))
                assert stopped.exists() and not done.exists(), (inst.slug, repro["id"])
                assert sorted(p.name for p in d.iterdir()) == STAGED, (inst.slug, repro["id"])
    assert found == set(ATTEMPTS)


@pytest.mark.parametrize("slug,name", sorted(ATTEMPTS))
def test_attempt_record(slug, name):
    repro = BY_NAME[name]
    record = load(R.CLAIMS / slug / "estimates" / f"attempt-{repro['id']}.yaml")
    assert record["kind"] == "attempt" and record["claim_id"] == slug and record["reproduction_id"] == repro["id"]
    assert set(record["scenarios"]) == {s["id"] for s in repro["scenarios"]}
    outcome = record["outcome"]
    assert outcome["status"] == "stopped" and outcome["message"] == ATTEMPTS[slug, name]
    assert len(outcome["reason"]) >= 40
    assert "figure_map" not in record and "results_file" not in record and "interpretation" not in record

    def numbers(node):
        if isinstance(node, dict):
            return [x for v in node.values() for x in numbers(v)]
        if isinstance(node, list):
            return [x for v in node for x in numbers(v)]
        return [node] if isinstance(node, (int, float)) and not isinstance(node, bool) else []
    assert numbers({k: v for k, v in record.items() if k != "schema_version"}) == []
    # QAC's own list of reproductions has the ones with results only, in the order of their ids
    index = BR.completed_index(I.BY_SLUG[slug])
    assert name not in index and (index["pbc"], index["qdk"]) == (0, 1)
    assert sorted(index.values()) == list(range(len(index)))
    narrative = (R.CLAIMS / slug / "narrative.md").read_text(encoding="utf-8")
    assert f"reproductions.{len(index)}." not in narrative


def test_index_slots():
    full = {"pbc": 0, "qdk": 1, "qlx": 2, "bicycle": 3, "tables": 4}
    for inst in BUILT:
        expected = {k: v for k, v in full.items() if (inst.slug, k) not in ATTEMPTS}
        expected = {k: n for n, k in enumerate(expected)}
        assert BR.completed_index(inst) == expected, inst.slug


def tree_without_circuits(inst, tmp_path):
    shutil.copytree(R.CLAIMS / inst.slug, tmp_path / inst.slug, ignore=shutil.ignore_patterns("circuit.qasm"))
    return tmp_path


def test_attempt_without_its_text_stops_the_build(tmp_path, monkeypatch):
    inst = I.BY_SLUG["scalar-bubble-8x8-lamm-2026"]
    claims = tree_without_circuits(inst, tmp_path)
    monkeypatch.setattr(BR, "stage_reproduction", lambda *a, **k: None)
    load_text = BR.load_text

    def without(key):
        def loader(name):
            text = load_text(name)
            text.pop(key, None)
            return text
        return loader
    monkeypatch.setattr(BR, "load_text", without("tables_attempt"))
    with pytest.raises(SystemExit):
        BR.build(inst, claims)
    # and a text for an attempt beside results is refused as well
    monkeypatch.setattr(BR, "load_text", lambda name: {**load_text(name), "pbc_attempt": {"message": "m", "reason": "r" * 50}}
                        if name.startswith(inst.slug) else load_text(name))
    with pytest.raises(SystemExit, match="pbc_attempt"):
        BR.build(inst, claims)


# ------------------------------------------------------------------ the figure map and the headline

@pytest.mark.parametrize("inst", BUILT, ids=lambda i: i.slug)
def test_a_unitary_run_maps_no_count_of_the_other_file(inst):
    for repro in BR.REPRODUCTIONS:
        path = R.CLAIMS / inst.slug / "estimates" / f"reproduction-{repro['id']}.yaml"
        if not path.exists():
            continue
        mapped = set(load(path)["figure_map"])
        unitary = stage.staged_variant(inst, repro) == "unitary"
        assert unitary == (I.has_unitary_variant(inst) and repro["name"] in ("pbc", "bicycle"))
        assert mapped.isdisjoint(BR.VARIANT_FIGURES) == unitary, (inst.slug, repro["id"])
        assert {"logical_qubits", "t_count", "rotation_count"} <= mapped


def test_headline_of_one_record():
    for inst in BUILT:
        record = load(R.CLAIMS / inst.slug / "estimates" / f"reproduction-{BY_NAME['bicycle']['id']}.yaml")
        results = json.loads((R.CLAIMS / inst.slug / "reproductions" / BY_NAME["bicycle"]["id"] / "results.json").read_text())
        rows = {p["scenario_id"]: p for p in results["physical"]}
        headline = rows[record["headline_scenario"]]
        # the headline scenario of a reproduction meets its failure budget
        assert headline["achieved_error"] <= headline["error_budget"], inst.slug
        usual = rows[BY_NAME["bicycle"]["headline"]]
        moved = record["headline_scenario"] != BY_NAME["bicycle"]["headline"]
        assert moved == (usual["achieved_error"] > usual["error_budget"]) == (inst.chapter == 8)
        assert record["interpretation"]["label"] == ("architecture_dependent" if moved else "consistent_with_caveats")
        k = list(rows).index(record["headline_scenario"])
        # a run of the unitary file maps no run time: it is the run time of another file
        if stage.staged_variant(inst, BY_NAME["bicycle"]) == "unitary":
            assert "runtime_seconds" not in record["figure_map"]
        else:
            assert record["figure_map"]["runtime_seconds"] == f"#/physical/{k}/runtime_seconds"


def test_plural_slots():
    for inst in BUILT:
        narrative = (R.CLAIMS / inst.slug / "narrative.md").read_text(encoding="utf-8")
        one = inst.slug == "he4-dipole-hadamard-lamm-2026"
        assert ("logical.t_count | n }} T gate,\n" in narrative) == one
        assert ("logical.t_count | n }} T gates,\n" in narrative) != one
        assert "[[" not in narrative and "]]" not in narrative.replace("]](", "")


# ------------------------------------------------------------------ the script a reproduction keeps

def test_stage_keeps_the_script_that_run_json_pins(tmp_path):
    inst, repro = I.BY_SLUG["logdet-staggered-lamm-2026"], BY_NAME["tables"]
    current = (R.HERE / repro["script"]).read_bytes()
    d = tmp_path / "r"
    d.mkdir()
    (d / "reproduce.py").write_text("# the script of an earlier run\n")
    pinned = hashlib.sha256((d / "reproduce.py").read_bytes()).hexdigest()
    (d / "run.json").write_text(json.dumps({"entrypoint_sha256": pinned}))
    stage.stage_reproduction(inst, d, repro)
    assert (d / "reproduce.py").read_text() == "# the script of an earlier run\n" and stage.run_pins_script(d)
    stage.stage_reproduction(inst, d, repro, keep_run_script=False)        # the stage command, before a rerun
    assert (d / "reproduce.py").read_bytes() == current and not stage.run_pins_script(d)
    (d / "reproduce.py").write_text("# edited by hand\n")                   # no longer the pinned one
    stage.stage_reproduction(inst, d, repro)
    assert (d / "reproduce.py").read_bytes() == current
    (d / "run.json").unlink()
    (d / "reproduce.py").write_text("# no run record\n")
    stage.stage_reproduction(inst, d, repro)
    assert (d / "reproduce.py").read_bytes() == current


def test_every_committed_script_is_the_one_its_run_names():
    for inst in BUILT:
        for repro in BR.REPRODUCTIONS:
            d = R.CLAIMS / inst.slug / "reproductions" / repro["id"]
            if (d / "run.json").exists():
                assert stage.run_pins_script(d), (inst.slug, repro["id"])
            else:
                assert (d / "reproduce.py").read_bytes() == (R.HERE / repro["script"]).read_bytes()


# ------------------------------------------------------------------ the committed files are current

@pytest.mark.parametrize("inst", BUILT, ids=lambda i: i.slug)
def test_committed_records_are_what_the_build_writes(inst, tmp_path, monkeypatch):
    claims = tree_without_circuits(inst, tmp_path)
    monkeypatch.setattr(BR, "stage_reproduction", lambda *a, **k: None)     # staging is test_stage.py
    for stale in list((claims / inst.slug / "estimates").iterdir()):
        stale.unlink()
    (claims / inst.slug / "claim.yaml").unlink()
    (claims / inst.slug / "narrative.md").unlink()
    BR.build(inst, claims)
    committed = R.CLAIMS / inst.slug
    names = ["claim.yaml", "narrative.md"] + sorted(f"estimates/{p.name}" for p in (committed / "estimates").iterdir())
    assert sorted(f"estimates/{p.name}" for p in (claims / inst.slug / "estimates").iterdir()) == names[2:]
    for name in names:
        assert (claims / inst.slug / name).read_bytes() == (committed / name).read_bytes(), name


# ------------------------------------------------------------------ QAC's validator on an attempt

@pytest.fixture(scope="module")
def checkout():
    import os
    pytest.importorskip("jsonschema")
    if not os.environ.get(R.QAC_DIR_ENV):
        pytest.skip(f"${R.QAC_DIR_ENV} is not set")
    return R.qac_checkout()


def test_validator_rules_for_an_attempt(checkout, tmp_path):
    """The rules the schema proposal adds to QAC's validator, on a copy of the 8x8 record."""
    slug, rid = "scalar-bubble-8x8-lamm-2026", "vendor-tables-2026-12"
    claims = tree_without_circuits(I.BY_SLUG[slug], tmp_path)
    record = claims / slug / "estimates" / f"attempt-{rid}.yaml"
    directory = claims / slug / "reproductions" / rid
    assert R.validate(checkout, claims=claims) == (0, [])

    def problems():
        code, lines = R.validate(checkout, claims=claims)
        assert code == 1 and lines
        return "\n".join(lines)

    kept = record.read_text(encoding="utf-8")
    record.unlink()                                             # a directory that no record names
    assert f"reproductions/{rid}" in problems()
    record.write_text(kept + "count: 5\n", encoding="utf-8")    # a number in the record
    assert f"attempt-{rid}.yaml" in problems()
    record.write_text(kept.replace("status: stopped", "status: finished"), encoding="utf-8")
    assert f"attempt-{rid}.yaml" in problems()
    record.write_text(kept, encoding="utf-8")
    (directory / "results.json").write_text("{}\n")             # results beside an attempt
    assert "an attempt has no results" in problems()
    (directory / "results.json").unlink()
    (directory / "reproduce.py").unlink()                       # no script to rerun
    assert f"reproductions/{rid}" in problems()
