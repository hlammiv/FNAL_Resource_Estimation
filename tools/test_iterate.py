"""Which tests and figures `python -m tools.iterate` picks for a change."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools import iterate as T  # noqa: E402

ALL = set(T.test_files())


def chosen(repo=(), paper=()):
    return T.select_tests(list(repo), list(paper))[0]


def test_shared_modules_reach_every_test():
    for path in ("estimates/common.py", "estimates/groups.py", "estimates/tests/conftest.py"):
        assert chosen([path]) == ALL


def test_a_chapter_model_reaches_its_tests_and_its_importers():
    picked = chosen(["estimates/ch08_baryogenesis.py"])
    assert "test_ch08_baryogenesis.py" in picked
    assert {"test_table.py", "test_results_table.py", "test_common.py"} <= picked
    assert "test_ch03_mu2e_0nubb.py" not in picked
    # Ch. 6 imports the Ch. 5 and Ch. 9 models, so its tests follow theirs.
    assert "test_ch06_collider.py" in chosen(["estimates/ch05_qgp_transport.py"])


def test_a_chapter_text_reaches_the_tests_that_read_it():
    assert chosen(paper=["applications/app05_baryogenesis.tex"]) == {"test_ch08_baryogenesis.py"}
    assert chosen(paper=["applications/app11_mu2e_0nubb.tex"]) == {"test_ch03_mu2e_0nubb.py"}
    table = chosen(paper=["table_standalone.tex"])
    assert {"test_table.py", "test_results_table.py"} <= table


def test_comments_are_not_imports():
    # common.py names a Ch. 9 function in a comment only.
    assert T.estimates_imports((T.EST / "common.py").read_text(), inside_package=True) == set()


def test_figures_follow_their_models():
    assert T.select_figures(["estimates/ch08_baryogenesis.py"]) == [
        "fig_ch08_asymmetry.py", "fig_ch08_nucleation.py", "fig_ch08_times.py"]
    assert "fig_ch08_asymmetry.py" in T.select_figures(["applications/ch08_baryogenesis/sint/sint_results.json"])
    assert T.select_figures(["paper_tools/cartoon.py"]) and not T.select_figures(["README.md"])


def test_circuit_tests():
    assert T.circuit_tests(["circuits/ch05_bt_link_step/counts.json", "circuits/README.md"]) == [
        "circuits/ch05_bt_link_step/test_circuit.py"]


def test_figures_run_where_resources_json_is(tmp_path, monkeypatch):
    # The runner used paper_tools/ as the working directory, which has no resources.json, so the
    # figures that read it failed. They run in the scratch tree's scripts/, as in sync_paper.sh.
    paper = tmp_path / "paper"
    (paper / "Figures").mkdir(parents=True)
    (paper / "main.tex").write_text("")
    scripts = T.assemble_tree(paper, tmp_path / "tree")
    assert (scripts / "resources.json").exists() and not (T.TOOLS / "resources.json").exists()
    probe = scripts / "fig_probe.py"
    probe.write_text("import json, os, pathlib\nimport resources\njson.load(open('resources.json'))\n"
                     "pathlib.Path(os.environ['FNALFIG_DIR'], 'probe.pdf').write_bytes(b'%PDF-1.4')\n")
    monkeypatch.setattr(T, "TOOLS", scripts)        # figure_args reads the script from TOOLS
    new, failed = T.run_figures(["fig_probe.py"], tmp_path / "out", paper / "Figures", scripts)
    assert failed == [] and new == ["probe.pdf"]
