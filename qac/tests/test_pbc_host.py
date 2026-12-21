"""The parts of the Pauli-based-computation reproduction that run without the compiler: the
reading of the circuit, its OpenQASM 2 core, the step detection, the step layout of an
assembled circuit, the equal-T cut, the plan of the pieces, and the scenario table against the
constants of the script.

A circuit with a measured and a unitary variant is read in the variant the reproduction is
given (pbc_scenarios.CIRCUIT_VARIANT), because the compiler refuses classical control."""

import json
import sys

import pytest

from qac import instances as I
from qac import logical as L
from qac import pbc_scenarios as P
from qac import registry as R
from qac import reproduce_pbc as X


NEW = [i for i in I.INSTANCES if I.has_unitary_variant(i)]
ASSEMBLED = [i for i in I.INSTANCES if i.assembly is not None]


def variant(inst):
    return P.CIRCUIT_VARIANT if I.has_unitary_variant(inst) else "measured"


def staged_text(inst):
    """The circuit this reproduction is given, checked against its pinned checksum."""
    return I.circuit_text(inst, variant(inst))


def staged_instance(inst):
    return json.loads((R.CLAIMS / inst.slug / "reproductions" / P.REPRODUCTION_ID / "instance.json").read_text())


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
    text = staged_text(inst)
    n_qubits, ops = X.parse(text)
    counts = L.logical_counts(text, inst.walk_steps)
    assert n_qubits == counts["num_qubits"]
    assert X.count(ops, "t") + X.count(ops, "tdg") == counts["t_count"]
    assert X.rotation_depth(n_qubits, ops) == counts["rotation_depth"]
    assert X.count(ops, "ccx") == counts["toffoli_count"] and X.count(ops, "rz") == counts["rotation_count"]
    assert X.count(ops, "measure") == counts["measurement_count"]
    fold = X.hard_operations(counts["toffoli_count"], counts["t_count"], counts["rotation_count"], I.eps_syn(inst))
    assert fold == round(I.hard_operations(counts["toffoli_count"], counts["t_count"], counts["rotation_count"], I.eps_syn(inst)))


@pytest.mark.parametrize("inst", I.INSTANCES, ids=lambda i: i.slug)
def test_qasm2_core(inst):
    n_qubits, ops = X.parse(staged_text(inst))
    core = X.qasm2(n_qubits, ops).splitlines()
    assert core[:3] == ["OPENQASM 2.0;", 'include "qelib1.inc";', f"qreg q[{n_qubits}];"]
    assert len(core) == 3 + len(ops) - X.count(ops, "measure") and not any("measure" in line for line in core)
    _, again = X.parse("OPENQASM 3.0;\n" + f"qubit[{n_qubits}] q;\n" + "\n".join(core[3:]))
    assert again == [op for op in ops if op[0] != "measure"]


def test_identical_steps():
    """Only the Ch. 5 file is a run of identical steps, six blocks of 10,080 gates. The Ch. 8
    circuits are not: their first step has other angles."""
    found = {}
    for inst in I.INSTANCES:
        _, ops = X.parse(staged_text(inst))
        found[inst.slug] = X.identical_steps(ops, inst.walk_steps)
    assert found.pop("su2-bt-2p1d-transport-lamm-2026") == 10080
    assert len(found) == len(I.INSTANCES) - 1 and set(found.values()) == {None}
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


# -------------------------------------------------------- the circuits of Chs. 2, 3, 4, 5 and 8

def test_the_reproduction_is_given_the_unitary_variant():
    assert P.CIRCUIT_VARIANT == "unitary" and [i.chapter for i in NEW] == [5, 2, 4, 3, 8, 8]
    for inst in NEW:
        staged = staged_instance(inst)
        assert staged["variant"] == "unitary" and staged["circuit_sha256"] == inst.unitary_sha256
        assert staged["record_circuit"]["circuit_sha256"] == inst.qasm_sha256
        assert staged["fold_over_record_circuit"] == pytest.approx(I.unitary_over_measured(inst), rel=1e-5)


@pytest.mark.parametrize("inst", NEW, ids=lambda i: i.slug)
def test_measured_variant_is_refused(inst):
    """The script reads no classical control, as the compiler takes none."""
    with pytest.raises(ValueError, match="cannot read statement 'if"):
        X.parse(I.circuit_text(inst, "measured"))


def test_cy_is_read_as_a_two_qubit_clifford_gate():
    text = "OPENQASM 3.0;\nqubit[2] a;\nqubit[1] b;\nrz(0.1) a[0];\ncy a[0], b[0];\nrz(0.2) b[0];\nrz(0.3) a[1];\n"
    n_qubits, ops = X.parse(text)
    assert ops[1] == ("cy", (0, 2), None) and X.qasm2(n_qubits, ops).splitlines()[4] == "cy q[0],q[2];"
    assert X.rotation_depth(n_qubits, ops) == L.logical_counts(text, 1)["rotation_depth"] == 2
    with pytest.raises(ValueError):
        X.parse("OPENQASM 3.0;\nqubit[2] a;\ncy a[0], a[0];\n")
    _, he4 = X.parse(staged_text(I.BY_SLUG["he4-dipole-hadamard-lamm-2026"]))
    assert X.count(he4, "cy") == 4


@pytest.mark.parametrize("inst", ASSEMBLED, ids=lambda i: i.slug)
def test_step_layout_of_the_staged_circuit(inst):
    layout = staged_instance(inst)["assembly"]
    n_qubits, ops = X.parse(staged_text(inst))
    assert X.count(ops, "measure") == 0
    size, changed = X.step_layout(ops, layout)
    entry = I.manifest_entry(inst, "unitary")
    spec = entry["full_circuits"][inst.assembly[1]]
    assert (size, changed) == (entry["unit_gates"], len(spec["first_step_replace"]))
    # The headline assembly has no epilogue (ruling of 2026-12-19)
    assert spec["epilogue"] == [] and layout["epilogue_lines"] == 0
    assert len(ops) == inst.walk_steps * size
    # the generic step is the committed one-step file, gate for gate
    _, unit = X.parse((I.REPO / inst.unitary_qasm).read_text(encoding="utf-8"))
    assert ops[size:2 * size] == unit


def _toy(steps=3, first_angle="0.5", epilogue=(("s", (1,), None),)):
    step = [("rz", (0,), "0.1"), ("cx", (0, 1), None), ("rz", (1,), "0.2"), ("t", (1,), None)]
    first = [("rz", (0,), first_angle)] + step[1:]
    return first + step * (steps - 1) + list(epilogue)


def test_step_layout_refuses_any_other_layout():
    layout = {"steps": 3, "lines_per_step": 4, "first_step_changed_lines": 1, "epilogue_lines": 1}
    assert X.step_layout(_toy(), layout) == (4, 1)
    assert X.step_layout(_toy(first_angle="0.1"), {**layout, "first_step_changed_lines": 0}) == (4, 0)
    for wrong in ({"steps": 4}, {"lines_per_step": 3}, {"epilogue_lines": 0}, {"first_step_changed_lines": 2}, {"steps": 1}):
        with pytest.raises(ValueError):
            X.step_layout(_toy(), {**layout, **wrong})
    later = _toy()
    later[8] = ("rz", (0,), "0.7")                       # step 3 is not step 2
    with pytest.raises(ValueError, match="not identical"):
        X.step_layout(later, layout)
    gate = _toy()
    gate[3] = ("tdg", (1,), None)                        # step 1 differs in a gate that is no rz
    with pytest.raises(ValueError, match="more than an rz angle"):
        X.step_layout(gate, layout)
    qubit = _toy()
    qubit[0] = ("rz", (1,), "0.5")                       # step 1 has its rz on another qubit
    with pytest.raises(ValueError, match="more than an rz angle"):
        X.step_layout(qubit, layout)


def _fake_lower(calls):
    """Stands in for the compiler's lowering: an rz becomes 3 T gates, a ccx 7, and the budget
    is divided by the number of rz gates."""
    def lower(text, budget, work, name):
        lines = text.splitlines()
        out = lines[:3]
        for line in lines[3:]:
            out += [f"t {line.split()[-1]}"] * 3 if line.startswith("rz") else [line]
        rotations = sum(line.startswith("rz") for line in lines)
        calls.append((name, budget, rotations))
        return "\n".join(out) + "\n", (budget / rotations if rotations else 0.0)
    return lower


def test_lower_at_uses_the_epsilon_of_the_whole_circuit(monkeypatch):
    calls = []
    monkeypatch.setattr(X, "lower", _fake_lower(calls))
    text = X.qasm2(2, _toy())
    lowered = X.lower_at(text, 1e-3, None, "part")
    assert [(name, rotations) for name, _, rotations in calls] == [("part.count", 6), ("part", 6)]
    assert calls[0][1] == 1.0 and calls[1][1] == pytest.approx(6e-3, rel=1e-12) and X.t_like(lowered) == 3 * 6 + 3
    del calls[:]
    assert X.lower_at(X.qasm2(2, [("h", (0,), None)]), 1e-3, None, "plain") == X.qasm2(2, [("h", (0,), None)])
    assert [name for name, *_ in calls] == ["plain.count"]
    # a lowering that synthesizes another number of rotations the second time is caught
    monkeypatch.setattr(X, "lower", lambda text, budget, work, name: (text, budget / (7 if name.endswith(".count") else 8)))
    with pytest.raises(SystemExit, match="per rotation"):
        X.lower_at(text, 1e-3, None, "part")


def _run_main(tmp_path, monkeypatch, gates, instance, max_whole, piece_t):
    """main() on a toy circuit with the lowering and the compiler replaced."""
    text = "OPENQASM 3.0;\nqubit[2] q;\n" + "".join(
        (f"{g}({a}) " if a is not None else f"{g} ") + ", ".join(f"q[{i}]" for i in q) + ";\n" for g, q, a in gates)
    (tmp_path / "circuit.qasm").write_text(text)
    import hashlib
    (tmp_path / "instance.json").write_text(json.dumps({
        "claim_id": "toy", "reproduction_id": P.REPRODUCTION_ID, "circuit_file": "circuit.qasm",
        "circuit_sha256": hashlib.sha256(text.encode()).hexdigest(), "source_repository": "r", "source_path": "p",
        "eps_syn": 0.01, "parameters": {}, **instance}))
    (tmp_path / "scenarios.json").write_text(json.dumps(list(P.SCENARIOS[:1])))
    seen = {}

    def compile_all(src, pieces, scenarios):
        seen["pieces"] = pieces
        return [{"t_like": X.t_like(p), "t_like_simplified": X.t_like(p), "depth": 1, "asap_depth": 1, "greedy_depth": 1,
                 "pauli_weight_sum": X.t_like(p), "raw_rotations": 0,
                 "schedules": {scenarios[0]["id"]: {"makespan_cycles": 10, "batches": 1, "batches_by_tier": [1, 0, 0, 0]}}}
                for p in pieces]

    monkeypatch.setattr(X, "HERE", tmp_path)
    monkeypatch.setattr(X, "source_dir", lambda: tmp_path)
    monkeypatch.setattr(X, "use_compiler", lambda path: None)
    monkeypatch.setattr(X, "lower", _fake_lower([]))
    monkeypatch.setattr(X, "compile_all", compile_all)
    monkeypatch.setattr(X, "MAX_WHOLE_T", max_whole)
    monkeypatch.setattr(X, "PIECE_T", piece_t)
    monkeypatch.setattr(X.metadata, "version", lambda name: "0")
    X.main()
    return json.loads((tmp_path / "results.json").read_text())["physical"][0], seen["pieces"]


LAYOUT = {"steps": 3, "lines_per_step": 4, "first_step_changed_lines": 1, "epilogue_lines": 1}
EXTRA = {"t_like_whole_circuit", "t_like_first_step", "t_like_generic_step", "t_like_epilogue", "pieces_per_step",
         "pieces_compiled"}


def test_plan_of_an_assembled_circuit(tmp_path, monkeypatch, capsys):
    """Above the limit the schedule is walk_steps copies of the generic step and the epilogue."""
    gates = _toy(epilogue=(("rz", (1,), "0.9"),))
    head, pieces = _run_main(tmp_path, monkeypatch, gates, {"walk_steps": 3, "assembly": LAYOUT}, max_whole=5, piece_t=4)
    counts = head["tool_counts"]
    # a step lowers to 3 + 3 + 1 = 7 T-like, cut into pieces of 4 and 3. The epilogue is one piece of 3
    assert len(pieces) == counts["pieces"] == 3 * 2 + 1 and pieces[:2] == pieces[2:4] == pieces[4:6]
    assert [X.t_like(p) for p in pieces[:2]] == [4, 3] and X.t_like(pieces[6]) == 3
    assert "".join(p.split("\n", 3)[3] for p in pieces[:2]).splitlines() == ["t q[0];"] * 3 + ["cx q[0],q[1];"] + ["t q[1];"] * 4
    assert {k: counts[k] for k in EXTRA} == {"t_like_whole_circuit": 24, "t_like_first_step": 7, "t_like_generic_step": 7,
                                             "t_like_epilogue": 3, "pieces_per_step": 2, "pieces_compiled": 3}
    assert counts["t_like"] == 3 * 7 + 3 and "Compiled as 3 copies of that step and the epilogue" in head["synthesis"]
    assert "angles of 1 rz gates" in head["synthesis"]
    # an epilogue without a T gate is no piece
    plain = tmp_path / "plain"
    plain.mkdir()
    head, pieces = _run_main(plain, monkeypatch, _toy(), {"walk_steps": 3, "assembly": LAYOUT}, max_whole=5, piece_t=4)
    assert len(pieces) == 6 and head["tool_counts"]["t_like_epilogue"] == 0 and head["tool_counts"]["pieces_compiled"] == 2
    # no epilogue at all, as in the Ch. 8 headline circuits: nothing is lowered for it
    bare = tmp_path / "bare"
    bare.mkdir()
    head, pieces = _run_main(bare, monkeypatch, _toy(epilogue=()), {"walk_steps": 3, "assembly": {**LAYOUT, "epilogue_lines": 0}},
                             max_whole=5, piece_t=4)
    assert len(pieces) == 6 and head["tool_counts"]["t_like_epilogue"] == 0 and head["tool_counts"]["pieces_compiled"] == 2
    assert "3 steps and no epilogue" in head["synthesis"] and "Compiled as 3 copies of that step, each" in head["synthesis"]
    capsys.readouterr()


def test_plan_of_the_other_circuits_is_unchanged(tmp_path, monkeypatch, capsys):
    """Whole, identical steps and equal-T pieces: no key is added to tool_counts, and an
    assembled circuit below the limit is compiled whole."""
    one, two, three, four = (tmp_path / name for name in ("a", "b", "c", "d"))
    for path in (one, two, three, four):
        path.mkdir()
    head, pieces = _run_main(one, monkeypatch, _toy(), {"walk_steps": 3, "assembly": LAYOUT}, max_whole=100, piece_t=4)
    assert len(pieces) == 1 and not EXTRA & set(head["tool_counts"]) and "compiled whole" in head["synthesis"]
    step = _toy()[4:8]
    head, pieces = _run_main(two, monkeypatch, step * 3, {"walk_steps": 3}, max_whole=5, piece_t=4)
    assert len(pieces) == 3 and len(set(pieces)) == 1 and not EXTRA & set(head["tool_counts"])
    assert "the steps are identical, so one is compiled" in head["synthesis"]
    head, pieces = _run_main(three, monkeypatch, _toy(), {"walk_steps": 3}, max_whole=5, piece_t=4)
    assert len(pieces) == 6 and not EXTRA & set(head["tool_counts"]) and "cut into 6 consecutive pieces" in head["synthesis"]
    # a layout that the gates do not have is an error, not a fall back to the equal-T cut
    with pytest.raises(ValueError):
        _run_main(four, monkeypatch, _toy(), {"walk_steps": 3, "assembly": {**LAYOUT, "epilogue_lines": 0}}, max_whole=5, piece_t=4)
    capsys.readouterr()


def test_timing_log_is_optional_and_outside_the_results(tmp_path, monkeypatch):
    monkeypatch.delenv("PBC_TIMINGS", raising=False)
    X.timing(stage="lower", seconds=1.0)
    assert list(tmp_path.iterdir()) == []
    monkeypatch.setenv("PBC_TIMINGS", str(tmp_path / "t.jsonl"))
    X.timing(stage="lower", seconds=1.0)
    X.timing(stage="compile", seconds=2.0)
    lines = [json.loads(line) for line in (tmp_path / "t.jsonl").read_text().splitlines()]
    assert [line["stage"] for line in lines] == ["lower", "compile"] and all(line["peak_rss_mb"] > 0 for line in lines)
    assert sys.platform.startswith("linux")        # ru_maxrss is in kB on Linux


def test_t_states_per_rotation_is_left_out_when_the_subtraction_fails():
    spec = dict(P.SCENARIOS[1])
    piece = {"t_like": 100, "t_like_simplified": 90, "depth": 5, "asap_depth": 5, "greedy_depth": 9, "pauli_weight_sum": 250,
             "schedules": {spec["id"]: {"makespan_cycles": 40, "batches": 2, "batches_by_tier": [1, 1, 0, 0]}}}
    plan = {"epsilon": 1e-3, "how": "compiled whole"}
    kept = X.physical(spec, 4, 46.2, plan, [piece])
    assert kept["t_states_per_rotation"] == 46 and kept["tool_counts"]["mean_pauli_weight"] == 2.5
    assert X.physical(spec, 4, 0.0, plan, [piece])["t_states_per_rotation"] == 0
    left_out = X.physical(spec, 4, -88.3, plan, [piece])
    assert "t_states_per_rotation" not in left_out
    assert {k: v for k, v in kept.items() if k != "t_states_per_rotation"} == left_out
    assert list(kept)[:8] == ["scenario_id", "scope", "code", "factories", "synthesis", "runtime_seconds", "logical_qubits",
                              "t_states_per_rotation"]
