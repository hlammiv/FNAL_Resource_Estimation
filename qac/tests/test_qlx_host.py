"""The parts of the QLX reproduction script that run without QLX: its reading of the circuit
files, the T-ladder length, the factory split, the cutting into pieces for the scheduler, and
the correction of lost qubits on stand-ins for QLX's objects. The correction on QLX itself is
in test_qlx_scheduler.py."""

import math
import re
import subprocess
import types

import pytest

from estimates import common
from qac import instances as I
from qac import logical as L
from qac import qlx_scenarios as Q
from qac import registry as R
from qac import reproduce_qlx as X
from qac import scenarios as S


@pytest.fixture(scope="module", params=I.INSTANCES, ids=lambda i: i.slug)
def inst(request):
    return request.param


# The record whose circuit has no measurement with feed-forward.
OLDER = ("scalar-de-sitter-step-lamm-2026",)
HEAD = "OPENQASM 3.0;\nbit m;\nbit[2] c;\nqubit[4] q;\n"


def staged(inst):
    """instance.json of the QLX reproduction, as qac/stage.py writes it."""
    from qac import stage
    return stage.staged_instance(inst, {"id": Q.REPRODUCTION_ID, "variant": Q.CIRCUIT_VARIANT})


def parts_of(inst, text, ops):
    return X.segments(text, ops, staged(inst).get("assembly"))


@pytest.fixture(scope="module")
def circuit(inst):
    text = I.circuit_text(inst, Q.CIRCUIT_VARIANT)
    return text, X.parse(text)


def test_script_reads_the_file_as_logical_py_does(inst, circuit):
    text, (n_qubits, ops) = circuit
    ours_n, ours = L.parse(text)
    assert n_qubits == ours_n
    assert ops == [(op.name, op.qubits, op.bit if op.name == "measure" else op.condition) for op in ours]
    assert X.rotation_depth(n_qubits, ops) == L.rotation_depth(ours_n, ours)
    counts = L.logical_counts(text, inst.walk_steps)
    assert X.count(ops, "ccx") == counts["ccz_count"] and X.count(ops, "rz") == counts["rotation_count"]
    assert X.count(ops, "t") + X.count(ops, "tdg") == counts["t_count"]
    assert X.count(ops, "measure") == counts["measurement_count"]
    control = L.classical_control_counts(text)
    mine = X.classical_control(ops)
    if control["conditioned_gate_count"] == 0:
        assert mine == {} and inst.slug in OLDER
    else:
        assert {key: mine[key] for key in control} == control
        assert set(mine) == set(control) | {"conditional_block_count"}
        assert 0 < mine["conditional_block_count"] <= mine["conditioned_gate_count"]


def test_this_reproduction_is_given_the_measured_circuit(inst):
    """QLX takes measurement with feed-forward, so it runs the record's own circuit."""
    assert Q.CIRCUIT_VARIANT == "measured"
    assert staged(inst).get("variant", "measured") == "measured"
    assert staged(inst)["circuit_sha256"] == I.circuit_sha256(inst)


def test_script_refuses_what_it_does_not_know():
    head = "OPENQASM 3.0;\nqubit[3] q;\n"
    for bad in ("crz(0.1) q[0], q[1];", "rz q[0];", "cx q[0], q[0];", "h q[7];", "U(0,0,0) q[0];", "h r[0];"):
        with pytest.raises(ValueError):
            X.parse(head + bad + "\n")


def test_script_reads_both_forms_of_feed_forward():
    one_block = X.parse(HEAD + "h q[3];\nm = measure q[3];\nif (m) { cz q[0], q[1]; x q[3]; }\ncy q[0], q[2];\n")
    one_gate_each = X.parse(HEAD + "h q[3];\nm = measure q[3];\nif (m) { cz q[0], q[1]; }\nif (m) { x q[3]; }\ncy q[0], q[2];\n")
    assert one_block == one_gate_each == (4, [("h", (3,), None), ("measure", (3,), 0), ("cz", (0, 1), 0),
                                              ("x", (3,), 0), ("cy", (0, 2), None)])
    ops = one_block[1]
    assert X.classical_control(ops) == {"feed_forward_measurement_count": 1, "conditioned_gate_count": 2,
                                        "conditional_block_count": 1}
    assert X.readers(ops) == {1: 3} and X.blocks(ops) == 1
    assert X.kept_measurements(ops) == {1}
    # a readout that nothing follows is not kept: the kernel measures it destructively
    _, tail = X.parse(HEAD + "m = measure q[3];\nh q[3];\nc[0] = measure q[3];\nc[1] = measure q[2];\n")
    assert X.kept_measurements(tail) == {0}
    assert [X.conditioned(op) for op in ops] == [False, False, True, True, False]
    # an indexed bit, and two outcomes in turn: two blocks
    _, ops = X.parse(HEAD + "c[1] = measure q[3];\nif (c[1]) { x q[0]; }\nm = measure q[2];\nif (m) { z q[0]; }\n")
    assert [op[2] for op in ops] == [2, 2, 0, 0] and X.blocks(ops) == 2 and X.readers(ops) == {0: 1, 2: 3}
    # the same bit written again between two conditioned gates: still one block per outcome
    _, ops = X.parse(HEAD + "m = measure q[3];\nif (m) { x q[0]; }\nm = measure q[2];\nif (m) { x q[0]; }\n")
    assert X.blocks(ops) == 2 and X.readers(ops) == {0: 1, 2: 3}


@pytest.mark.parametrize("bad", [
    "m = measure q[3];\nif (m) { x q[0]; } else { z q[0]; }",          # else
    "m = measure q[3];\nif (m) { if (m) { x q[0]; } }",                # nested
    "m = measure q[3];\nif (m) { t q[0]; }",                           # conditioned T
    "m = measure q[3];\nif (m) { rz(0.1) q[0]; }",                     # conditioned rotation
    "m = measure q[3];\nif (m) { ccx q[0], q[1], q[2]; }",             # conditioned Toffoli
    "m = measure q[3];\nif (m) { swap q[0], q[1]; }",                  # conditioned relabelling
    "m = measure q[3];\nif (m) { c[0] = measure q[0]; }",              # conditioned measurement
    "if (m) { x q[0]; }",                                              # no measurement has written m
    "m = measure q[3];\nif (c[0]) { x q[0]; }",                        # another bit, not written
    "m = measure q[3];\nif (m == 1) { x q[0]; }",                      # not one declared bit
    "m = measure q[3];\nif (m) { }",                                   # empty block
    "m = measure q[3];\nif (m) { x q[0] }",                            # no semicolon
    "k = measure q[3];",                                               # undeclared bit
    "bit m;",                                                          # declared twice
    "m = measure q[3];\nif (m) { x q[0]; }\nh q[0]",                   # unfinished statement
])
def test_script_refuses_other_classical_control(bad):
    with pytest.raises(ValueError):
        X.parse(HEAD + bad + "\n")


def test_depth_rule_for_a_conditioned_gate():
    """As qac/logical.py: a conditioned gate is walked on every outcome and waits for the outcome."""
    for body in ("rz(0.3) q[3];\nm = measure q[3];\nif (m) { cz q[0], q[1]; }\nrz(0.3) q[0];\n",     # waits: two layers
                 "rz(0.3) q[3];\nm = measure q[3];\ncz q[0], q[1];\nrz(0.3) q[0];\n",                # plain gate: one layer
                 "rz(0.3) q[0];\nm = measure q[3];\nif (m) { cz q[0], q[1]; }\nrz(0.3) q[1];\n",
                 "t q[3];\nt q[3];\nc[1] = measure q[3];\nif (c[1]) { x q[0]; }\nrz(0.3) q[0];\nrz(0.3) q[1];\n",
                 "cy q[0], q[1];\nrz(0.3) q[0];\nrz(0.3) q[1];\ncy q[1], q[2];\nrz(0.3) q[2];\n"):
        n, ops = X.parse(HEAD + body)
        assert X.rotation_depth(n, ops) == L.rotation_depth(*L.parse(HEAD + body)), body
    n, ops = X.parse(HEAD + "rz(0.3) q[3];\nm = measure q[3];\nif (m) { cz q[0], q[1]; }\nrz(0.3) q[0];\n")
    assert X.rotation_depth(n, ops) == 2
    n, ops = X.parse(HEAD + "rz(0.3) q[3];\nm = measure q[3];\ncz q[0], q[1];\nrz(0.3) q[0];\n")
    assert X.rotation_depth(n, ops) == 1


def test_ladder_is_the_sources_rule_rounded_up(inst, circuit):
    _, (_, ops) = circuit
    n_rot, eps = X.count(ops, "rz"), I.eps_syn(inst)
    per_rotation = X.t_per_rotation(n_rot, eps)
    assert per_rotation == pytest.approx(common.t_per_rotation(common.eps_rot_for(n_rot, eps)), rel=1e-12)
    assert X.T_PER_AND == common.T_PER_TOFFOLI["and"] == 4
    fold = X.T_PER_AND * X.count(ops, "ccx") + X.count(ops, "t") + X.count(ops, "tdg") + n_rot * per_rotation
    # every ccx of the file at 4 T, where the source counts an erasing ccx at none
    assert fold == pytest.approx(I.tool_fold(inst, Q.CIRCUIT_VARIANT), rel=1e-12)
    erased = I.erased_toffolis(inst, Q.CIRCUIT_VARIANT)
    assert fold - X.T_PER_AND * erased == pytest.approx(I.circuit_fold(inst, Q.CIRCUIT_VARIANT), rel=1e-12)
    if inst.slug in OLDER:
        assert fold - X.T_PER_AND * erased == pytest.approx(I.check_counts_match_model(inst)[0], rel=1e-12)
    assert 0 <= math.ceil(per_rotation) - per_rotation < 1
    assert X.t_per_rotation(0, 0.01) == 0.0


def test_factory_split():
    assert X.split_factories(10, 0, 5.0) == (0, 10)
    assert X.split_factories(10, 5.0, 0) == (10, 0)
    assert X.split_factories(10, 1.0, 1.0) == (5, 5)
    assert X.split_factories(10, 1.0, 1e6) == (1, 9)         # at least one of a kind that is needed
    assert X.split_factories(10, 1e6, 1.0) == (9, 1)
    for ccz, t in ((163296.0, 221760.0), (342144.0, 1612800.0), (3.0, 7.0)):
        n_ccz, n_t = X.split_factories(10, ccz, t)
        assert n_ccz + n_t == 10 and n_ccz == round(10 * ccz / (ccz + t))


def test_pieces_cover_the_circuit_in_order(inst, circuit):
    text, (_, ops) = circuit
    ladder = math.ceil(X.t_per_rotation(X.count(ops, "rz"), I.eps_syn(inst)))
    # The pieces hold equal numbers of gates. Where the rotations sit unevenly, as in a step of
    # Ch. 8, a piece can thus hold more tasks than the size asked for. The scheduler's limit is
    # what matters, and the script stops if a piece reaches it.
    slack = 1.25 if inst.slug in OLDER or inst.assembly is None else 1.5
    for max_tasks in (30_000, 5_000):
        cut = X.plan(parts_of(inst, text, ops), ladder, max_tasks)
        assert sum(len(piece) * times for piece, times in cut) == len(ops)
        assert all(X.tasks_estimate(piece, ladder) <= slack * max_tasks < X.SCHEDULER_LIMIT / 2 for piece, _ in cut)
        for piece, _ in cut:
            X.readers(piece)                 # raises if a piece reads an outcome it did not measure
    # one piece when the circuit fits
    head = ops[:50]
    while any(X.conditioned(op) for op in head[-1:]) or (head and head[-1][0] == "measure"):
        head = head[:-1]
    assert X.pieces(head, ladder, 30_000) == [(head, 1)]


def test_repeated_steps_are_scheduled_once():
    """On six copies of the generic step of the unitary Ch. 5 file, steps 2 to 6 of that file. In
    the measured file, which the record runs, each step writes other bits of the erasure register,
    so no two steps are equal and every piece is scheduled."""
    inst = I.BY_SLUG["su2-bt-2p1d-transport-lamm-2026"]
    _, measured = X.parse(inst.qasm_path.read_text(encoding="utf-8"))
    ladder = math.ceil(X.t_per_rotation(X.count(measured, "rz"), I.eps_syn(inst)))
    assert all(times == 1 for _, times in X.plan([(measured, 1)], ladder, Q.SCENARIOS[0]["max_tasks_per_piece"]))
    _, whole = X.parse(I.circuit_text(inst, "unitary"))
    steps, per, _, tail = inst.unitary_layout
    assert len(whole) == steps * per + tail and whole[per:2 * per] == whole[(steps - 1) * per:steps * per]
    ops = whole[per:2 * per] * 6
    ladder = math.ceil(X.t_per_rotation(X.count(ops, "rz"), I.eps_syn(inst)))
    cut = X.pieces(ops, ladder, Q.SCENARIOS[0]["max_tasks_per_piece"])
    # six identical Trotter steps: every distinct piece is scheduled once and counted six times
    assert all(times == inst.walk_steps == 6 for _, times in cut) and len(cut) <= 3
    assert [op for piece, _ in cut for op in piece] == ops[:len(ops) // 6]
    assert X.plan([(ops, 1)], ladder, Q.SCENARIOS[0]["max_tasks_per_piece"]) == cut


def test_a_cut_never_splits_a_feed_forward():
    body = "".join(f"h q[{k % 3}];\nm = measure q[3];\nif (m) {{ cz q[0], q[1]; x q[3]; }}\n" for k in range(40))
    _, ops = X.parse(HEAD + body)
    assert len(ops) == 160
    for max_tasks in (7, 16, 50, 1000):
        cut = X.pieces(ops, 5, max_tasks)
        assert sum(len(piece) * times for piece, times in cut) == len(ops)
        for piece, _ in cut:
            assert not X.conditioned(piece[0]) and X.readers(piece) is not None
    # identical blocks are one piece, counted as often as they occur
    assert [(len(piece), times) for piece, times in X.pieces(ops[:4] * 3, 5, 20)] == [(4, 3)]
    # a cut that falls inside a feed-forward moves to its end
    _, six = X.parse(HEAD + "h q[0];\nh q[1];\nm = measure q[3];\nif (m) { cz q[0], q[1]; x q[3]; }\nh q[2];\n")
    assert X.tasks_estimate(six, 5) == 10
    assert X.pieces(six, 5, 5) == [(six[:5], 1), (six[5:], 1)]
    # without feed-forward the pieces are equal, up to the last one
    plain = [("h", (k % 3,), None) for k in range(101)]
    cut = X.pieces(plain, 5, 16)
    assert sum(len(piece) * times for piece, times in cut) == 101
    assert len({len(piece) for piece, _ in cut}) <= 2
    with pytest.raises(ValueError):
        X.readers(ops[2:])                   # starts inside a feed-forward


def test_steps_of_an_assembled_circuit(inst, circuit):
    """Ch. 8: the circuit is cut at the step boundaries of instance.json. Its steps differ only
    in rotation angles, so one step is scheduled and counted as often as it occurs. The headline
    circuit has no lines after the last step (ruling of 2026-12-19)."""
    text, (_, ops) = circuit
    parts = parts_of(inst, text, ops)
    if inst.assembly is None:
        assert parts == [(ops, 1)] and "assembly" not in staged(inst)
        return
    assembly = staged(inst)["assembly"]
    ((step, times),) = parts
    assert times == assembly["steps"] == inst.walk_steps and assembly["epilogue_lines"] == 0
    assert len(step) == assembly["lines_per_step"]
    assert step * times == ops
    ladder = math.ceil(X.t_per_rotation(X.count(ops, "rz"), I.eps_syn(inst)))
    cut = X.plan(parts, ladder, Q.SCENARIOS[0]["max_tasks_per_piece"])
    assert all(n == times for _, n in cut)
    assert [op for piece, _ in cut for op in piece] == step
    # a wrong statement of the steps stops the run
    for key, value in (("lines_per_step", assembly["lines_per_step"] + 1), ("steps", assembly["steps"] - 1)):
        with pytest.raises(SystemExit):
            X.segments(text, ops, {**assembly, key: value})


def test_required_tasks_of_a_small_circuit():
    """Each gate and the tasks the device of the script gives it, counted by hand."""
    _, ops = X.parse(HEAD + "h q[0];\nx q[1];\nz q[2];\ny q[0];\ns q[1];\nsdg q[2];\nt q[0];\ntdg q[1];\nrz(0.3) q[2];\n"
                     "cx q[0], q[1];\ncz q[1], q[2];\ncy q[2], q[0];\nswap q[0], q[1];\nccx q[0], q[1], q[2];\n"
                     "m = measure q[3];\nif (m) { cz q[0], q[1]; x q[3]; }\nc[0] = measure q[0];\n")
    assert X.required_tasks(ops, 5) == {
        "fabric.h": 1 + 2,                    # the Hadamard, and two around the CCZ of the Toffoli
        "fabric.x": 1 + 1,                    # one plain, one conditioned
        "fabric.z": 1,
        "fabric.transversal_cx": 3 + 1 + 1,   # cx, cz, cy, the Toffoli, the conditioned cz
        "fabric.produce_resource": 1 + 2 + 5, # one CCZ state, two T states, a ladder of five
        "fabric.inject": 1 + 2 + 5,
        "fabric.measure_product": 1,          # the measurement that is read
        "fabric.mz": 1,                       # the final readout
    }
    assert X.required_gates(4, ops) == {"prep_z": 4, "measure_syndrome": 4 + 1, "h": 3, "x": 2, "z": 1,
                                        "transversal_cx": 5, "measure_product": 1, "mz": 1, "dealloc": 1}
    assert sum(X.required_tasks([], 3).values()) == 0 and X.required_gates(2, []) == {
        "prep_z": 2, "measure_syndrome": 2, "h": 0, "x": 0, "z": 0, "transversal_cx": 0, "measure_product": 0,
        "mz": 0, "dealloc": 0}


def test_required_tasks_add_up_over_the_pieces(inst, circuit):
    """The pieces of every circuit require the tasks of the whole circuit, and its states."""
    text, (n_qubits, ops) = circuit
    ladder = math.ceil(X.t_per_rotation(X.count(ops, "rz"), I.eps_syn(inst)))
    whole = X.required_tasks(ops, ladder)
    counts = L.logical_counts(text, inst.walk_steps)
    states = counts["ccz_count"] + counts["t_count"] + ladder * counts["rotation_count"]
    assert whole["fabric.inject"] == whole["fabric.produce_resource"] == states
    assert whole["fabric.measure_product"] + whole["fabric.mz"] == counts["measurement_count"]
    assert whole["fabric.measure_product"] == L.classical_control_counts(text)["feed_forward_measurement_count"]
    summed = dict.fromkeys(whole, 0)
    for piece, times in X.plan(parts_of(inst, text, ops), ladder, Q.SCENARIOS[0]["max_tasks_per_piece"]):
        for task, number in X.required_tasks(piece, ladder).items():
            summed[task] += times * number
    # A measurement that a later piece still acts on is kept in its own piece as well, so the
    # split between the two kinds of measurement is the only thing a cut may move.
    for task in whole:
        if task not in ("fabric.measure_product", "fabric.mz"):
            assert summed[task] == whole[task], task
    assert summed["fabric.measure_product"] + summed["fabric.mz"] == counts["measurement_count"]


PATCH, SYNDROME, RESOURCE = "!fabric.patch<@c>", "!fabric.syndrome<@c>", "!fabric.resource<T>"


def test_values_of_a_call_are_paired_by_type():
    # one qubit: the patch is first, as shipped
    assert X.paired([PATCH], [PATCH, SYNDROME]) == [0]
    # two and three qubits: every patch argument gets a patch, the syndrome records are passed over
    assert X.paired([PATCH, PATCH], [PATCH, SYNDROME, PATCH, SYNDROME]) == [0, 2]
    assert X.paired([PATCH, PATCH, PATCH], [PATCH, SYNDROME] * 3) == [0, 2, 4]
    # a gadget that takes the syndrome record gets it
    assert X.paired([PATCH, SYNDROME], [PATCH, SYNDROME]) == [0, 1]
    assert X.paired([PATCH, SYNDROME, PATCH], [PATCH, SYNDROME, PATCH, SYNDROME]) == [0, 1, 2]
    assert X.paired([], []) == [] and X.paired([], [SYNDROME]) == []
    for wanted, given in (([PATCH, PATCH], [PATCH, SYNDROME]),               # an argument without a value
                          ([PATCH], [PATCH, SYNDROME, PATCH, SYNDROME]),     # a patch left over
                          ([PATCH], [RESOURCE, PATCH]),                      # a value passed over that is no syndrome
                          ([SYNDROME], [PATCH, SYNDROME]),
                          ([PATCH], [])):
        with pytest.raises(ValueError):
            X.paired(wanted, given)


def _fake_module():
    """Stand-ins for the few attributes of QLX's objects that the correction reads: a module
    with a CX gadget on two patches and a call that passes patch and syndrome of two qubits."""
    def value(kind):
        return types.SimpleNamespace(type=kind)

    def op(name, **fields):
        return types.SimpleNamespace(operation=types.SimpleNamespace(name=name), **fields)

    ret = op("fabric.return", operands=[value(PATCH), value(PATCH)])
    body = types.SimpleNamespace(arguments=[value(PATCH), value(PATCH)], operations=[op("fabric.transversal_cx"), ret])
    gadget = op("fabric.gadget", attributes={"sym_name": '"cx_gadget"'}, regions=[types.SimpleNamespace(blocks=[body])])
    other = op("fabric.gadget", attributes={"sym_name": '"h_gadget"'}, regions=[types.SimpleNamespace(blocks=[
        types.SimpleNamespace(arguments=[value(PATCH)], operations=[op("fabric.h")])])])
    module = types.SimpleNamespace(body=types.SimpleNamespace(operations=[op("fabric.code", attributes={}), other, gadget]))
    operands = [value(PATCH), value(SYNDROME), value(PATCH), value(SYNDROME)]
    results = [value(PATCH), value(SYNDROME), value(PATCH), value(SYNDROME)]
    call = op("fabric.call", attributes={"callee": "@cx_gadget"}, operands=operands, results=results, marker="the call")
    return module, call


def test_corrected_call_hands_the_shipped_handling_the_paired_values():
    module, call = _fake_module()
    seen = []

    def shipped(expander, op, mult):
        seen.append((op.operands, op.results, op.attributes, op.marker, mult))
        return "done"

    expander = types.SimpleNamespace(module=module)
    assert X.corrected_call(shipped)(expander, call, 3) == "done"
    operands, results, attributes, marker, mult = seen[0]
    assert [id(v) for v in operands] == [id(call.operands[0]), id(call.operands[2])]       # the two patches
    assert [id(v) for v in results] == [id(call.results[0]), id(call.results[2])]
    assert attributes is call.attributes and marker == "the call" and mult == 3            # all else is the call itself
    assert len(call.operands) == 4 and len(call.results) == 4                             # and the call is not changed
    # a callee that is not in the module, a gadget without a return, and values that cannot be paired stop the run
    call.attributes = {"callee": "@missing"}
    with pytest.raises(SystemExit, match="does not find the gadget 'missing'"):
        X.corrected_call(shipped)(expander, call, 1)
    call.attributes = {"callee": "@h_gadget"}
    with pytest.raises(SystemExit, match="cannot read what the gadget 'h_gadget' returns"):
        X.corrected_call(shipped)(expander, call, 1)
    call.attributes = {"callee": "@cx_gadget"}
    call.operands = call.operands[:2]
    with pytest.raises(SystemExit, match="at a call of 'cx_gadget'"):
        X.corrected_call(shipped)(types.SimpleNamespace(module=module), call, 1)
    assert len(seen) == 1


def test_gate_term_of_the_script():
    """QLX's gate term must be its count times the rate. The script's is the rate times the
    gates of the circuit. A count the script cannot account for stops the run."""
    def counts(compute, factory=None):
        return types.SimpleNamespace(per_region={
            "compute": types.SimpleNamespace(role="compute", gate_counts=compute),
            "t_factory_0": types.SimpleNamespace(role="factory", gate_counts=factory or {})})

    rate = 3e-10
    required = {"prep_z": 3, "measure_syndrome": 3, "h": 4, "transversal_cx": 2}
    held = {"prep_z": 3, "measure_syndrome": 3, "h": 1, "transversal_cx": 2}
    budget = types.SimpleNamespace(p_gadget=9 * rate)
    counted, term = X.gate_term(counts(held), budget, rate, required, "test")
    assert counted == 9 and term == pytest.approx(12 * rate, rel=1e-12)
    # nothing lost: the script's term is QLX's
    counted, term = X.gate_term(counts(required), types.SimpleNamespace(p_gadget=12 * rate), rate, required, "test")
    assert counted == 12 and term == pytest.approx(12 * rate, rel=1e-12)
    for bad_counts, bad_budget in ((counts(held), types.SimpleNamespace(p_gadget=9.1 * rate)),           # another rule
                                   (counts({**held, "h": 5}), types.SimpleNamespace(p_gadget=13 * rate)),  # more than the circuit has
                                   (counts({**held, "s": 1}), types.SimpleNamespace(p_gadget=10 * rate)),  # a gate the script does not know
                                   (counts(held, {"h": 1}), budget)):                                   # gates in a factory
        with pytest.raises(SystemExit):
            X.gate_term(bad_counts, bad_budget, rate, required, "test")


def test_script_says_what_it_corrects():
    """The script names the correction in the tool version it records, and keeps no source of QLX."""
    source = (R.HERE / "reproduce_qlx.py").read_text(encoding="utf-8")
    assert X.MODES == ("as_shipped", "corrected") and X.CORRECTION in source
    assert 'f"{qlx.__version__}, {CORRECTION}"' in source
    assert "The correction of lost qubits." in X.__doc__ and "changes no file of QLX" in X.__doc__
    assert "QLX_AS_SHIPPED=1" in X.__doc__ and "QLX_TOOL_SOLVER=1" in X.__doc__ and "QLX_WORKERS=n" in X.__doc__
    for theirs in ("_copy_value_state", "_walk_block", "value_to_region", "Copyright"):
        assert theirs not in source


def test_scenario_mirrors_the_first_qdk_one():
    head = next(s for s in S.SCENARIOS if s["id"] == S.HEADLINE)
    q = Q.SCENARIOS[0]
    assert Q.IDS == ("qlx-surface-ten-factories", "qlx-atoms-tricycle-ccz", "qlx-atoms-erasure-tricycle-ccz")
    assert Q.HEADLINE == Q.IDS[0] and "scaling" not in q
    assert q["p_phys"] == head["architecture"]["error_rate"] == 1e-3
    assert q["gate_time_ns"] == head["architecture"]["gate_time_ns"]
    assert q["measurement_time_ns"] == head["architecture"]["measurement_time_ns"]
    assert q["cycle_time_ns"] == head["code_cycle_override_ns"] == 1000
    assert q["max_error"] == head["max_error"] == 0.01
    assert q["factories"] == common.FACTORY_BASELINE == 10
    assert q["reaction_time_ns"] == round(common.REACTION_TIME_S * 1e9)
    assert q["max_tasks_per_piece"] < X.SCHEDULER_LIMIT / 3
    assert q["distances"] == sorted(q["distances"]) and all(d % 2 == 1 for d in q["distances"])


def test_atom_scenarios_change_the_clock_the_ccz_source_and_the_threshold():
    """Zhou et al., arXiv:2505.15907: p = 0.1%, 1 ms cycle and reaction time, 1 us gates and
    500 us measurement. Wu et al., arXiv:2201.03540: threshold 4.15% at 98% erasures."""
    surface, atoms, erasure = Q.SCENARIOS
    changed = {"id", "platform", "gate_time_ns", "measurement_time_ns", "cycle_time_ns", "reaction_time_ns", "ccz_factory"}
    assert {k for k in atoms if atoms[k] != surface.get(k)} == changed
    assert (atoms["p_phys"], atoms["cycle_time_ns"], atoms["reaction_time_ns"]) == (1e-3, 1e6, 1e6)
    assert (atoms["gate_time_ns"], atoms["measurement_time_ns"]) == (1e3, 5e5)
    assert atoms["ccz_factory"] is Q._TRICYCLE_84_6 and atoms["p_phys"] == Q._TRICYCLE_84_6["valid_at_p_phys"]
    assert {k for k in erasure if erasure[k] != atoms.get(k)} == {"id", "platform", "scaling"}
    assert erasure["scaling"] == {"kind": "threshold", "A": 0.03, "p_threshold": 0.0415}


def test_wrapper_runs_the_recorded_image():
    wrapper = (R.BIN / "qlx-python").read_text(encoding="utf-8")
    assert re.search(r"^IMAGE_ID=(\S+)$", wrapper, re.M).group(1) == Q.IMAGE_ID
    assert re.search(r"^IMAGE=(\S+)$", wrapper, re.M).group(1) == Q.IMAGE
    assert re.fullmatch(r"sha256:[0-9a-f]{64}", Q.IMAGE_ID)
    assert "--network none" in wrapper and R.INTERPRETERS[Q.REPRODUCTION_ID] == "qlx-python"
    # without docker: the files of the image, pinned by a checksum, and a name that says so
    assert re.search(r"^FILES_SHA256=(\S+)$", wrapper, re.M).group(1) == Q.IMAGE_FILES_SHA256
    outside = re.search(r'^OUTSIDE="([^"]+)"$', wrapper, re.M).group(1)
    assert f"{Q.IMAGE}, {outside}" == Q.IMAGE_OUTSIDE and 'QLX_IMAGE="$IMAGE, $OUTSIDE"' in wrapper
    assert re.fullmatch(r"[0-9a-f]{64}", Q.IMAGE_FILES_SHA256)


def test_wrapper_refuses_files_that_are_not_the_images(tmp_path):
    """The run outside the container starts only on a copy with the pinned checksum."""
    (tmp_path / "python" / "qlx").mkdir(parents=True)
    (tmp_path / "python" / "qlx" / "__init__.py").write_text("__version__ = 'other'\n")
    done = subprocess.run(["sh", str(R.BIN / "qlx-python"), "-c", "print('ran')"], capture_output=True, text=True,
                          env={"PATH": "/usr/bin:/bin", "QLX_RUNTIME": str(tmp_path), "QLX_PYTHON": "python3"})
    assert done.returncode == 1 and "ran" not in done.stdout
    assert "is not /opt/qlx/python of image" in done.stderr
    done = subprocess.run(["sh", str(R.BIN / "qlx-python"), "-c", "print('ran')"], capture_output=True, text=True,
                          env={"PATH": "/usr/bin:/bin", "QLX_RUNTIME": str(tmp_path)})
    assert done.returncode != 0 and "QLX_PYTHON" in done.stderr


def test_tricycle_code_is_the_published_one():
    """The polynomials of Table 2 of arXiv:2508.10714 give the [[84,6]] code of its Table 1:
    commuting checks of weight 8 (X) and at most 6 (Z), six logical qubits, paired logicals."""
    np = pytest.importorskip("numpy")
    tri = Q._TRICYCLE_84_6
    hx, hz, lx, lz = X.tricycle_matrices(tri)
    assert hx.shape == (28, 84) and hz.shape == (84, 84) and lx.shape == lz.shape == (6, 84)
    assert not ((hz @ hx.T) % 2).any()
    assert set(hx.sum(axis=1)) == {8} and max(hz.sum(axis=1)) == 6
    assert not ((hz @ lx.T) % 2).any() and not ((hx @ lz.T) % 2).any()
    assert ((lx @ lz.T) % 2 == np.eye(6, dtype=int)).all()
    wrong = {**tri, "k": 7}
    with pytest.raises(SystemExit):
        X.tricycle_matrices(wrong)


def test_tricycle_rounds_and_error():
    """Eleven rounds per attempt at 8.5% acceptance: 130 rounds per accepted batch of two
    states. The state error is the published rate times those eleven rounds and three qubits."""
    tri = Q._TRICYCLE_84_6
    assert X.tricycle_rounds(tri) == math.ceil(11 / 0.085) == 130
    assert X.tricycle_state_error(tri) == pytest.approx(7e-14 * 11 * 3)
    assert X.tricycle_rounds(tri) / tri["states_per_block"] == 65
