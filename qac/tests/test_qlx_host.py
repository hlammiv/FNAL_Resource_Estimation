"""The parts of the QLX reproduction script that run without QLX: its reading of the circuit
files, the T-ladder length, the factory split and the cutting into pieces for the scheduler."""

import math
import re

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


@pytest.fixture(scope="module")
def circuit(inst):
    text = inst.qasm_path.read_text(encoding="utf-8")
    return text, X.parse(text)


def test_script_reads_the_file_as_logical_py_does(inst, circuit):
    text, (n_qubits, ops) = circuit
    ours_n, ours = L.parse(text)
    assert n_qubits == ours_n
    assert ops == [(op.name, op.qubits) for op in ours]
    assert X.rotation_depth(n_qubits, ops) == L.rotation_depth(ours_n, ours)
    counts = L.logical_counts(text, inst.walk_steps)
    assert X.count(ops, "ccx") == counts["ccz_count"] and X.count(ops, "rz") == counts["rotation_count"]
    assert X.count(ops, "t") + X.count(ops, "tdg") == counts["t_count"]


def test_script_refuses_what_it_does_not_know():
    head = "OPENQASM 3.0;\nqubit[3] q;\n"
    for bad in ("crz(0.1) q[0], q[1];", "rz q[0];", "cx q[0], q[0];", "h q[7];", "U(0,0,0) q[0];", "h r[0];"):
        with pytest.raises(ValueError):
            X.parse(head + bad + "\n")


def test_ladder_is_the_sources_rule_rounded_up(inst, circuit):
    _, (_, ops) = circuit
    n_rot, eps = X.count(ops, "rz"), I.eps_syn(inst)
    per_rotation = X.t_per_rotation(n_rot, eps)
    assert per_rotation == pytest.approx(common.t_per_rotation(common.eps_rot_for(n_rot, eps)), rel=1e-12)
    fold = X.T_PER_TOFFOLI * X.count(ops, "ccx") + X.count(ops, "t") + X.count(ops, "tdg") + n_rot * per_rotation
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
    _, (_, ops) = circuit
    ladder = math.ceil(X.t_per_rotation(X.count(ops, "rz"), I.eps_syn(inst)))
    for max_tasks in (30_000, 5_000):
        cut = X.pieces(ops, ladder, max_tasks)
        assert sum(len(piece) * times for piece, times in cut) == len(ops)
        assert all(X.tasks_estimate(piece, ladder) <= 1.25 * max_tasks for piece, _ in cut)
    # one piece when the circuit fits
    assert X.pieces(ops[:50], ladder, 30_000) == [(ops[:50], 1)]


def test_repeated_steps_are_scheduled_once():
    inst = I.BY_SLUG["su2-bt-2p1d-transport-lamm-2026"]
    _, ops = X.parse(inst.qasm_path.read_text(encoding="utf-8"))
    ladder = math.ceil(X.t_per_rotation(X.count(ops, "rz"), I.eps_syn(inst)))
    cut = X.pieces(ops, ladder, Q.SCENARIOS[0]["max_tasks_per_piece"])
    # six identical Trotter steps: every distinct piece is scheduled once and counted six times
    assert all(times == inst.walk_steps == 6 for _, times in cut) and len(cut) <= 3
    assert [op for piece, _ in cut for op in piece] == ops[:len(ops) // 6]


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
