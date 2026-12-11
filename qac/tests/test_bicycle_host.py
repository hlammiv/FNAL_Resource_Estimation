"""The parts of the bicycle-architecture reproduction that run without Qiskit and without the
compiler: the qubit count of the paper's Eq. (25), the module count, the classes of rotation
angles, and the scenario table against the constants of the script."""

import math

import pytest

from estimates import common
from qac import bicycle_scenarios as B
from qac import instances as I
from qac import logical as L
from qac import registry as R
from qac import reproduce_bicycle as X
from qac import scenarios as S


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
    assert X.T_PER_TOFFOLI == common.T_PER_TOFFOLI["textbook"]


@pytest.mark.parametrize("inst", I.INSTANCES, ids=lambda i: i.slug)
def test_fold_and_rotation_depth_as_logical_py(inst):
    text = inst.qasm_path.read_text(encoding="utf-8")
    n_qubits, ops = L.parse(text)
    counts = L.logical_counts(text, inst.walk_steps)
    assert X.rotation_depth(n_qubits, [(op.name, op.qubits) for op in ops]) == counts["rotation_depth"]
    fold = X.hard_operations(counts["toffoli_count"], counts["t_count"], counts["rotation_count"], I.eps_syn(inst))
    assert fold == round(I.hard_operations(counts["toffoli_count"], counts["t_count"], counts["rotation_count"], I.eps_syn(inst)))
