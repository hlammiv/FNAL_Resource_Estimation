"""The parts of the Pauli-based-computation reproduction that run without the compiler: the
reading of the circuit, its OpenQASM 2 core, the step detection, the equal-T cut, and the
scenario table against the constants of the script."""

import pytest

from qac import instances as I
from qac import logical as L
from qac import pbc_scenarios as P
from qac import registry as R
from qac import reproduce_pbc as X


def test_scenario_table():
    assert P.HEADLINE == "pbc-f10-p10-d13" and P.IDS.index(P.HEADLINE) == 1
    assert P.REPRODUCTION_ID < R.REPRODUCTION_ID       # QAC orders by id: this one is reproductions.0
    assert R.INTERPRETERS[P.REPRODUCTION_ID] == "pbc-python" and (R.BIN / "pbc-python").exists()
    assert len(P.SCENARIOS) == len(P.REGIMES) * len(P.DISTANCES) == 10
    for spec in P.SCENARIOS:
        assert spec["id"] == f"pbc-f{spec['factories']}-p{spec['period_cycles']}-d{spec['distance']}"
        assert spec["cycle_ns"] == 1000 and len(spec["label"]) <= 60


def test_script_constants_mirror_the_scenario_module():
    assert (X.COMPILER_URL, X.COMPILER_COMMIT) == (P.COMPILER_URL, P.COMPILER_COMMIT)
    assert (X.GRIDSYNTH_BUDGET, X.SEED, X.CANDIDATES) == (P.GRIDSYNTH_BUDGET, P.SEED, P.CANDIDATES)
    assert (X.MAX_WHOLE_T, X.PIECE_T) == (P.MAX_WHOLE_T, P.PIECE_T)
    assert len(X.COMPILER_COMMIT) == 40


@pytest.mark.parametrize("inst", I.INSTANCES, ids=lambda i: i.slug)
def test_counts_as_logical_py(inst):
    text = inst.qasm_path.read_text(encoding="utf-8")
    n_qubits, ops = X.parse(text)
    counts = L.logical_counts(text, inst.walk_steps)
    assert n_qubits == counts["num_qubits"]
    assert X.rotation_depth(n_qubits, ops) == counts["rotation_depth"]
    assert X.count(ops, "ccx") == counts["toffoli_count"] and X.count(ops, "rz") == counts["rotation_count"]
    assert X.count(ops, "measure") == counts["measurement_count"]
    fold = X.hard_operations(counts["toffoli_count"], counts["t_count"], counts["rotation_count"], I.eps_syn(inst))
    assert fold == round(I.hard_operations(counts["toffoli_count"], counts["t_count"], counts["rotation_count"], I.eps_syn(inst)))


@pytest.mark.parametrize("inst", I.INSTANCES, ids=lambda i: i.slug)
def test_qasm2_core(inst):
    n_qubits, ops = X.parse(inst.qasm_path.read_text(encoding="utf-8"))
    core = X.qasm2(n_qubits, ops).splitlines()
    assert core[:3] == ["OPENQASM 2.0;", 'include "qelib1.inc";', f"qreg q[{n_qubits}];"]
    assert len(core) == 3 + len(ops) - X.count(ops, "measure") and not any("measure" in line for line in core)
    _, again = X.parse("OPENQASM 3.0;\n" + f"qubit[{n_qubits}] q;\n" + "\n".join(core[3:]))
    assert again == [op for op in ops if op[0] != "measure"]


def test_identical_steps():
    """Only the Ch. 5 file is a run of identical steps, six blocks of 10,080 gates."""
    found = {}
    for inst in I.INSTANCES:
        _, ops = X.parse(inst.qasm_path.read_text(encoding="utf-8"))
        found[inst.chapter] = X.identical_steps(ops, inst.walk_steps)
    assert found == {5: 10080, 2: None, 7: None, 4: None}
    gate = [("h", (0,), None)]
    assert X.identical_steps(gate * 6, 3) == 2 and X.identical_steps(gate * 6, 1) is None
    assert X.identical_steps(gate * 5 + [("x", (0,), None)], 3) is None


def test_split_equal_t():
    body = []
    for k in range(40):
        body += [f"h q[{k % 3}];", f"t q[{k % 3}];", "cx q[0],q[1];"] + (["tdg q[2];"] if k % 2 else [])
    lowered = "\n".join(["OPENQASM 2.0;", 'include "qelib1.inc";', "qreg q[3];"] + body) + "\n"
    pieces = X.split_equal_t(lowered, 4)
    assert [X.t_like(p) for p in pieces] == [15, 15, 15, 15] and X.t_like(lowered) == 60
    assert all(p.startswith('OPENQASM 2.0;\ninclude "qelib1.inc";\nqreg q[3];\n') for p in pieces)
    assert sum(len(p.splitlines()) - 3 for p in pieces) == len(body)
    assert "".join("\n".join(p.splitlines()[3:]) + "\n" for p in pieces) == "\n".join(body) + "\n"
