"""The parts of the QLX reproduction script that run without QLX: its reading of the circuit
files, the T-ladder length, the factory split and the cutting into pieces for the scheduler."""

import importlib.util
import math
import re
import subprocess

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


# The four records that were run before the circuits with feed-forward existed. Their staged
# reproduce.py is the script of that time (see test_records_qlx.py).
OLDER = ("su2-bt-2p1d-transport-lamm-2026", "four-nucleon-correlator-lamm-2026",
         "scalar-de-sitter-step-lamm-2026", "logdet-staggered-lamm-2026")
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
    fold = X.T_PER_TOFFOLI * X.count(ops, "ccx") + X.count(ops, "t") + X.count(ops, "tdg") + n_rot * per_rotation
    assert fold == pytest.approx(I.circuit_fold(inst, Q.CIRCUIT_VARIANT), rel=1e-12)
    if inst.slug in OLDER:
        assert fold == pytest.approx(I.check_counts_match_model(inst)[0], rel=1e-12)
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
    inst = I.BY_SLUG["su2-bt-2p1d-transport-lamm-2026"]
    _, ops = X.parse(inst.qasm_path.read_text(encoding="utf-8"))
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
    in rotation angles, so one step is scheduled and counted as often as it occurs, and the
    lines after the last step are their own piece."""
    text, (_, ops) = circuit
    parts = parts_of(inst, text, ops)
    if inst.assembly is None:
        assert parts == [(ops, 1)] and "assembly" not in staged(inst)
        return
    assembly = staged(inst)["assembly"]
    (step, times), (epilogue, once) = parts
    assert times == assembly["steps"] == inst.walk_steps and once == 1
    assert len(step) == assembly["lines_per_step"] and len(epilogue) == assembly["epilogue_lines"]
    assert step * times + epilogue == ops
    assert all(len(op[1]) == 1 and op[2] is None for op in epilogue)       # the last layer of one-qubit phases
    ladder = math.ceil(X.t_per_rotation(X.count(ops, "rz"), I.eps_syn(inst)))
    cut = X.plan(parts, ladder, Q.SCENARIOS[0]["max_tasks_per_piece"])
    assert all(n == times for _, n in cut[:-1]) and cut[-1] == (epilogue, 1)
    assert [op for piece, _ in cut[:-1] for op in piece] == step
    # a wrong statement of the steps stops the run
    for key, value in (("lines_per_step", assembly["lines_per_step"] + 1), ("steps", assembly["steps"] - 1)):
        with pytest.raises(SystemExit):
            X.segments(text, ops, {**assembly, key: value})


def test_older_circuits_are_read_and_cut_as_by_the_script_of_their_records(inst, circuit):
    """The four older records keep the reproduce.py they were run with. The script of today
    reads their circuits to the same gates, depth and pieces, so it would schedule the same."""
    if inst.slug not in OLDER:
        pytest.skip("run with the script of today")
    text, (n_qubits, ops) = circuit
    path = R.CLAIMS / inst.slug / "reproductions" / Q.REPRODUCTION_ID / "reproduce.py"
    spec = importlib.util.spec_from_file_location(f"staged_qlx_{inst.slug.replace('-', '_')}", path)
    old = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(old)
    old_n, old_ops = old.parse(text)
    assert old_n == n_qubits and old_ops == [op[:2] for op in ops] and not any(X.conditioned(op) for op in ops)
    assert old.rotation_depth(old_n, old_ops) == X.rotation_depth(n_qubits, ops)
    ladder = math.ceil(X.t_per_rotation(X.count(ops, "rz"), I.eps_syn(inst)))
    assert old.t_per_rotation(X.count(ops, "rz"), I.eps_syn(inst)) == X.t_per_rotation(X.count(ops, "rz"), I.eps_syn(inst))
    for spec_ in Q.SCENARIOS:
        mine = X.plan(parts_of(inst, text, ops), ladder, spec_["max_tasks_per_piece"])
        assert [([op[:2] for op in piece], times) for piece, times in mine] == old.pieces(old_ops, ladder, spec_["max_tasks_per_piece"])
    assert X.classical_control(ops) == {}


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
