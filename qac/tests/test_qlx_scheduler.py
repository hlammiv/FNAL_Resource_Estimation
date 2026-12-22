"""The correction of QLX's scheduler in the QLX reproduction script, run on QLX itself.

Skipped without QLX. On a machine that holds the files of the pinned image, put them on the
path: `PYTHONPATH=<copy of /opt/qlx>/python python -m pytest qac/tests/test_qlx_scheduler.py`.

What is shown here
    the defect   a minimal circuit in which the scheduler as shipped leaves out a task
    by hand      small circuits with gadgets on two and three qubits whose schedule is written out
    by rule      random circuits: every task of the corrected schedule depends on the last task
                 of each qubit it acts on, and an injection on the production of its state too.
                 The rule is walked here from our own reading of the circuit, not from QLX
    control      circuits with gadgets on one qubit only, where the scheduler as shipped is right:
                 as shipped and corrected give the same schedule, task by task
    symmetry     a CZ acts alike on its two qubits, so exchanging them cannot change a schedule
    placement    the script places the tasks itself, with the rule of QLX's list scheduler
                 (`placements`). On random circuits its schedule is the one of QLX's own loop,
                 entry by entry, as shipped and corrected
What is not shown: that the durations QLX gives a task, its placement on the device and its
failure terms are right. The correction does not touch them.
"""

import collections
import math
import random
import warnings

import pytest

pytest.importorskip("qlx")

import qlx.estimate as est
import qlx.logical

from qac import instances as I
from qac import qlx_scenarios as Q
from qac import reproduce_qlx as X

SPEC = Q.SCENARIOS[0]
HEAD = "OPENQASM 3.0;\nbit m;\nbit[4] c;\nqubit[4] q;\n"
LADDER = 2
DISTANCE = 7
GATE_TASKS = tuple(X.required_tasks([], LADDER))


def lowered(body: str, n_ccz: int = 1, n_t: int = 1, ladder: int = LADDER):
    n_qubits, ops = X.parse(HEAD + body)
    device = X.build_device(n_qubits, DISTANCE, SPEC, n_ccz, n_t)
    return n_qubits, ops, qlx.logical.lower(X.make_kernel(n_qubits, ops, ladder), device).module


def scheduled(module, corrected: bool):
    with warnings.catch_warnings(), X.scheduler_calls(corrected):
        warnings.simplefilter("error", RuntimeWarning)
        return est.schedule(module)


def graph(diagram) -> dict[str, set[str]]:
    """{task: the tasks it depends on} of a schedule."""
    return {entry.op_id: set(entry.dependencies) for entry in diagram.entries}


def census(diagram) -> dict[str, int]:
    names = [entry.op_name for entry in diagram.entries]
    return {task: names.count(task) for task in GATE_TASKS}


def figures(estimate, diagram) -> tuple:
    budget = estimate.failure_budget
    return (int(diagram.total_rounds), budget.p_gadget, budget.p_idle, budget.p_factory, budget.p_transfer,
            budget.p_decoder_stall, int(estimate.physical_qubits_peak))


def entries(diagram) -> list[tuple]:
    return [(e.op_id, e.op_name, e.region, e.start_round, e.duration, tuple(e.dependencies), tuple(e.occupied_slots))
            for e in diagram.entries]


def by_rule(n_qubits: int, ops: list, ladder: int) -> dict[str, set[str]]:
    """{task: the tasks it depends on} of the circuit on the device of the script, by rule.

    Tasks are numbered per kind in the order of the circuit, as QLX numbers them. A qubit
    starts with an allocation, a preparation and one round of syndrome measurement. A task on a
    qubit depends on the last task on that qubit. An injection also depends on the production
    of its state. A gadget on several qubits is preceded by a barrier over its qubits. After a
    conditional block every qubit of the block gets a join that depends on its last task inside
    the block and on its last task before the block.
    """
    numbers: collections.Counter = collections.Counter()
    deps: dict[str, set[str]] = {}

    def task(kind: str, *after: str) -> str:
        name = f"{kind}_{numbers[kind]}"
        numbers[kind] += 1
        deps[name] = set(after)
        return name

    def gate(last, name: str, a: tuple) -> None:
        if name in ("h", "x", "z"):
            last[a[0]] = task(name, last[a[0]])
        elif name in ("s", "sdg", "y"):
            pass                                          # a round marker, no task
        elif name in ("t", "tdg"):
            last[a[0]] = task("inject", last[a[0]], task("produce_resource"))
        elif name == "rz":
            for _ in range(ladder):
                gate(last, "t", a)
        elif name in ("cx", "cz", "cy"):
            barrier = task("barrier", last[a[0]], last[a[1]])
            last[a[0]] = last[a[1]] = task("transversal_cx", barrier)
        elif name == "ccx":
            last[a[2]] = task("h", last[a[2]])
            barrier = task("barrier", *(last[q] for q in a))
            last[a[0]] = task("inject", barrier, task("produce_resource"))
            last[a[1]] = last[a[2]] = task("transversal_cx", barrier)
            last[a[2]] = task("h", last[a[2]])
        elif name == "swap":
            last[a[0]], last[a[1]] = last[a[1]], last[a[0]]
        else:
            raise ValueError(name)

    last = [task("measure_syndrome", task("prep_z", task("alloc"))) for _ in range(n_qubits)]
    kept = X.kept_measurements(ops)
    index = 0
    while index < len(ops):
        name, a, bit = ops[index]
        if name == "measure":
            if index in kept:
                last[a[0]] = task("measure_product", last[a[0]])
            else:
                task("dealloc", task("mz", task("measure_syndrome", last[a[0]])))
            index += 1
        elif bit is not None:
            stop = index
            while stop < len(ops) and X.conditioned(ops[stop]) and ops[stop][2] == bit:
                stop += 1
            block = ops[index:stop]
            wires = list(dict.fromkeys(q for _, qubits, _ in block for q in qubits))
            inside = list(last)
            for inner_name, inner_a, _ in block:
                gate(inside, inner_name, inner_a)
            for wire in wires:
                last[wire] = task("if", inside[wire], last[wire])
            index = stop
        else:
            gate(last, name, a)
            index += 1
    return deps


def random_body(rng: random.Random, gates: int, one_qubit_only: bool = False, feed_forward: bool = True) -> str:
    lines = []
    for _ in range(gates):
        kind = rng.choice(["one", "one", "t", "rz"] if one_qubit_only else
                          ["one", "t", "rz", "two", "two", "two", "ccx", "swap"] + (["if"] if feed_forward else []))
        a, b, c = rng.sample(range(4), 3)
        if kind == "one":
            lines.append(f"{rng.choice(['h', 'x', 'y', 'z', 's', 'sdg'])} q[{a}];")
        elif kind == "t":
            lines.append(f"{rng.choice(['t', 'tdg'])} q[{a}];")
        elif kind == "rz":
            lines.append(f"rz(0.3) q[{a}];")
        elif kind == "two":
            lines.append(f"{rng.choice(['cx', 'cz', 'cy'])} q[{a}], q[{b}];")
        elif kind == "ccx":
            lines.append(f"ccx q[{a}], q[{b}], q[{c}];")
        elif kind == "swap":
            lines.append(f"swap q[{a}], q[{b}];")
        else:
            inner = " ".join(rng.choice([f"cz q[{b}], q[{c}];", f"x q[{a}];", f"cx q[{c}], q[{b}];", f"h q[{b}];",
                                         f"s q[{c}];", f"cy q[{a}], q[{b}];"]) for _ in range(rng.randint(1, 3)))
            lines.append(f"m = measure q[{a}];\nif (m) {{ {inner} }}")
    lines += [f"c[{k}] = measure q[{k}];" for k in rng.sample(range(4), rng.randint(0, 2))]
    return "\n".join(lines) + "\n"


# ------------------------------------------------------------------ the defect

def test_as_shipped_leaves_out_the_injection_after_a_cx():
    """The minimal circuit of the defect: a CX and then a T gate on its target. As shipped the
    T state is produced and never injected. A QLX that schedules the injection itself fails
    this test, and the correction can then go."""
    _, ops, module = lowered("cx q[0], q[1];\nt q[1];\n")
    required = X.required_tasks(ops, LADDER)
    assert (required["fabric.transversal_cx"], required["fabric.produce_resource"], required["fabric.inject"]) == (1, 1, 1)
    shipped = census(scheduled(module, corrected=False)[1])
    assert shipped == {**required, "fabric.inject": 0}
    assert census(scheduled(module, corrected=True)[1]) == required
    # the same T gate on the control of the CX is scheduled as shipped
    _, ops, module = lowered("cx q[0], q[1];\nt q[0];\n")
    assert census(scheduled(module, corrected=False)[1]) == X.required_tasks(ops, LADDER)


@pytest.mark.parametrize("body, lost", [
    ("cx q[0], q[1];\nh q[1];\n", "the target of a CX"),
    ("cz q[0], q[1];\nh q[1];\n", "the second qubit of a CZ"),
    ("cy q[0], q[1];\nh q[1];\n", "the target of a controlled Y"),
    ("ccx q[0], q[1], q[2];\nx q[1];\n", "the second qubit of a Toffoli"),
    ("ccx q[0], q[1], q[2];\nx q[2];\n", "the third qubit of a Toffoli"),
])
def test_which_qubits_the_scheduler_as_shipped_loses(body, lost):
    _, ops, module = lowered(body)
    required = X.required_tasks(ops, LADDER)
    shipped = census(scheduled(module, corrected=False)[1])
    assert sum(shipped.values()) < sum(required.values()), lost
    assert census(scheduled(module, corrected=True)[1]) == required, lost


# ------------------------------------------------------------------ by hand

def test_two_cx_through_one_qubit_by_hand():
    """cx 0,1; h 1; cx 1,2; h 1; h 2. Round 0 prepares the qubits. A transversal CX takes one
    round and a Hadamard none. The second CX must wait for the first, since both act on qubit
    1, so the schedule has three rounds. As shipped the second CX and two of the three
    Hadamards are missing and the schedule has two rounds."""
    _, ops, module = lowered("cx q[0], q[1];\nh q[1];\ncx q[1], q[2];\nh q[1];\nh q[2];\n")
    estimate, diagram = scheduled(module, corrected=True)
    found = {e.op_id: (e.start_round, e.duration, set(e.dependencies)) for e in diagram.entries}
    assert found["transversal_cx_0"] == (1, 1, {"barrier_0"})
    assert found["barrier_0"][2] == {"measure_syndrome_0", "measure_syndrome_1"}
    assert found["h_0"] == (2, 0, {"transversal_cx_0"})
    assert found["barrier_1"][2] == {"h_0", "measure_syndrome_2"}
    assert found["transversal_cx_1"] == (2, 1, {"barrier_1"})
    assert found["h_1"] == found["h_2"] == (3, 0, {"transversal_cx_1"})
    assert diagram.total_rounds == 3 and census(diagram) == X.required_tasks(ops, LADDER)
    assert {task: n for task, n in census(diagram).items() if n} == {"fabric.h": 3, "fabric.transversal_cx": 2}
    _, shipped = scheduled(module, corrected=False)
    assert shipped.total_rounds == 2
    assert {task: n for task, n in census(shipped).items() if n} == {"fabric.h": 1, "fabric.transversal_cx": 1}


def test_t_gate_after_a_cx_by_hand():
    """cx 0,1; t 1. The injection waits for the CX and for its T state. A T state takes as many
    rounds as in the circuit of the one T gate, where the scheduler as shipped is right."""
    _, _, alone = lowered("t q[1];\n")
    rounds_of_one_state = scheduled(alone, corrected=False)[1].total_rounds
    _, ops, module = lowered("cx q[0], q[1];\nt q[1];\n")
    estimate, diagram = scheduled(module, corrected=True)
    found = {e.op_id: (e.start_round, e.duration, set(e.dependencies)) for e in diagram.entries}
    assert found["produce_resource_0"] == (0, rounds_of_one_state, set())
    assert found["transversal_cx_0"] == (1, 1, {"barrier_0"})
    assert found["inject_0"] == (rounds_of_one_state, 0, {"transversal_cx_0", "produce_resource_0"})
    assert diagram.total_rounds == rounds_of_one_state > 2
    # As shipped the compute region ends with the CX at round 2, and the idling term with it.
    shipped_estimate, shipped = scheduled(module, corrected=False)
    assert "inject_0" not in graph(shipped) and shipped.total_rounds == rounds_of_one_state
    assert shipped_estimate.failure_budget.p_idle == pytest.approx(estimate.failure_budget.p_idle * 2 / rounds_of_one_state)


def test_toffoli_by_hand():
    """ccx 0,1,2; t 0; t 1; t 2. On this device a Toffoli is a Hadamard on its target, the
    injection of a CCZ state on its first qubit, a transversal CX on the other two, and a
    Hadamard again. Each T gate then waits for the last of these on its own qubit."""
    _, ops, module = lowered("ccx q[0], q[1], q[2];\nt q[0];\nt q[1];\nt q[2];\n")
    _, diagram = scheduled(module, corrected=True)
    found = graph(diagram)
    assert found["h_0"] == {"measure_syndrome_2"}
    assert found["barrier_0"] == {"measure_syndrome_0", "measure_syndrome_1", "h_0"}
    assert found["inject_0"] == {"barrier_0", "produce_resource_0"}             # the CCZ state, on qubit 0
    assert found["transversal_cx_0"] == {"barrier_0"}                           # qubits 1 and 2
    assert found["h_1"] == {"transversal_cx_0"}                                 # qubit 2
    assert found["inject_1"] == {"inject_0", "produce_resource_1"}              # t 0
    assert found["inject_2"] == {"transversal_cx_0", "produce_resource_2"}      # t 1
    assert found["inject_3"] == {"h_1", "produce_resource_3"}                   # t 2
    assert census(diagram) == X.required_tasks(ops, LADDER)
    _, shipped = scheduled(module, corrected=False)
    assert "h_1" not in graph(shipped) and graph(shipped)["inject_3"] != found["inject_3"]


def test_feed_forward_by_hand():
    """cx 0,1; measure 1; if (m) x 0; h 1. The measurement waits for the CX, the Hadamard for
    the measurement, and qubit 0 gets a join after the block. As shipped the measurement and
    the Hadamard on the lost target are missing."""
    _, ops, module = lowered("cx q[0], q[1];\nm = measure q[1];\nif (m) { x q[0]; }\nh q[1];\n")
    _, diagram = scheduled(module, corrected=True)
    found = graph(diagram)
    assert found["measure_product_0"] == {"transversal_cx_0"} and found["h_0"] == {"measure_product_0"}
    assert found["x_0"] == {"transversal_cx_0"} and found["if_0"] == {"x_0", "transversal_cx_0"}
    assert diagram.total_rounds == 3 and census(diagram) == X.required_tasks(ops, LADDER)
    shipped = graph(scheduled(module, corrected=False)[1])
    assert "measure_product_0" not in shipped and "h_0" not in shipped


# ------------------------------------------------------------------ by rule

@pytest.mark.parametrize("seed", range(40))
def test_corrected_schedule_follows_the_wires(seed):
    """Random circuits over the whole gate set, with swaps, feed-forward and final readouts."""
    rng = random.Random(seed)
    body = random_body(rng, rng.randint(4, 30))
    n_qubits, ops, module = lowered(body)
    estimate, diagram = scheduled(module, corrected=True)
    assert graph(diagram) == by_rule(n_qubits, ops, LADDER), body
    assert census(diagram) == X.required_tasks(ops, LADDER), body
    end = {e.op_id: e.start_round + e.duration for e in diagram.entries}
    for e in diagram.entries:
        assert all(e.start_round >= end[dep] for dep in e.dependencies), body       # no task before what it waits for
    assert diagram.total_rounds == max(end.values())


def test_rule_finds_the_defect_in_the_scheduler_as_shipped():
    """The same comparison fails for the scheduler as shipped on most of these circuits, so it
    is a test that can fail."""
    off = 0
    for seed in range(40):
        rng = random.Random(seed)
        n_qubits, ops, module = lowered(random_body(rng, rng.randint(4, 30)))
        off += graph(scheduled(module, corrected=False)[1]) != by_rule(n_qubits, ops, LADDER)
    assert off >= 30


# ------------------------------------------------------------------ control and symmetry

@pytest.mark.parametrize("seed", range(10))
def test_one_qubit_gadgets_give_the_same_schedule_as_shipped_and_corrected(seed):
    rng = random.Random(1000 + seed)
    n_qubits, ops, module = lowered(random_body(rng, rng.randint(5, 40), one_qubit_only=True))
    shipped, corrected = scheduled(module, corrected=False), scheduled(module, corrected=True)
    assert entries(shipped[1]) == entries(corrected[1]) and figures(*shipped) == figures(*corrected)
    assert graph(corrected[1]) == by_rule(n_qubits, ops, LADDER)
    assert census(shipped[1]) == X.required_tasks(ops, LADDER)


def test_last_piece_of_a_ch8_circuit_is_the_same_as_shipped_and_corrected():
    """The last centering layer of the 6x6 circuit of Ch. 8, the epilogue of the `exact` assembly
    of its manifest, holds one-qubit gates only, on 174 qubits. Through the script's own
    `schedule` both modes give the same totals."""
    inst = I.BY_SLUG["scalar-bubble-6x6-lamm-2026"]
    text = I.circuit_text(inst, Q.CIRCUIT_VARIANT)
    n_qubits, ops = X.parse(text)
    head = [line for line in text.splitlines()[:8] if line.split()[0].rstrip(";") in ("OPENQASM", "include")
            or line.startswith(("qubit", "bit"))]
    epilogue = I.manifest_entry(inst)["full_circuits"]["exact"]["epilogue"]
    declared, last = X.parse("\n".join(head + epilogue) + "\n")
    assert declared == n_qubits == 174 and len(last) == len(epilogue) and all(len(op[1]) == 1 for op in last)
    ladder = math.ceil(X.t_per_rotation(X.count(ops, "rz"), I.eps_syn(inst)))
    totals = X.schedule(n_qubits, [(last, 1)], ladder, 15, SPEC, 1, 9)
    assert totals["as_shipped"] == totals["corrected"]
    assert totals["corrected"]["tasks"] == totals["corrected"]["required"] == X.required_tasks(last, ladder)


def test_exchanging_the_qubits_of_a_cz_does_not_change_the_corrected_schedule():
    bodies = ("cz q[0], q[1];\nt q[1];\nh q[0];\n", "cz q[1], q[0];\nt q[1];\nh q[0];\n")
    one, other = (scheduled(lowered(body)[2], corrected=True) for body in bodies)
    assert graph(one[1]) == graph(other[1]) and census(one[1]) == census(other[1])
    assert figures(*one)[0] == figures(*other)[0] and figures(*one)[2:] == figures(*other)[2:]
    # through the script, which also corrects the gate term: the same totals for both orders
    totals = []
    for body in bodies:
        n_qubits, ops = X.parse(HEAD + body)
        totals.append(X.schedule(n_qubits, [(ops, 1)], LADDER, DISTANCE, SPEC, 1, 1))
    assert totals[0]["corrected"] == totals[1]["corrected"]
    assert totals[0]["as_shipped"] != totals[1]["as_shipped"]
    assert totals[0]["as_shipped"]["tasks"]["fabric.inject"] == 0 and totals[1]["as_shipped"]["tasks"]["fabric.inject"] == 1
    assert totals[0]["as_shipped"]["gates"] == totals[1]["as_shipped"]["gates"] + 1      # the Hadamard on the lost qubit


# ------------------------------------------------------------------ the gate term

def static_count(module) -> dict[str, int]:
    held: dict[str, int] = {}
    for region in est.count(module).per_region.values():
        for name, number in region.gate_counts.items():
            held[name] = held.get(name, 0) + int(number)
    return held


def test_static_count_as_shipped_leaves_out_gates_on_a_lost_qubit():
    """QLX's count of gates, which its gate term is summed over, is made before scheduling. It
    holds the three Hadamards on the control of a CX and none of the three on its target."""
    n_qubits, ops, module = lowered("cx q[0], q[1];\nh q[0];\nh q[0];\nh q[0];\n")
    assert static_count(module) == {k: v for k, v in X.required_gates(n_qubits, ops).items() if v}
    assert static_count(module)["h"] == 3
    n_qubits, ops, module = lowered("cx q[0], q[1];\nh q[1];\nh q[1];\nh q[1];\n")
    assert "h" not in static_count(module) and X.required_gates(n_qubits, ops)["h"] == 3
    # a Toffoli: the Hadamard after it, on the third qubit, is not counted
    n_qubits, ops, module = lowered("ccx q[0], q[1], q[2];\n")
    assert static_count(module)["h"] == 1 and X.required_gates(n_qubits, ops)["h"] == 2


@pytest.mark.parametrize("spec", Q.SCENARIOS, ids=lambda s: s["id"])
def test_gate_term_is_the_gate_count_times_the_error_of_one_gate(spec):
    """In every scenario, at two distances: QLX's gate term is its static count times the idling
    error of one patch and round, and the script's is the same rate times the gates of the circuit."""
    from qlx.estimate import Scaling
    body = ("h q[2];\nm = measure q[2];\nif (m) { cz q[0], q[1]; x q[2]; z q[0]; }\nt q[0];\nccx q[0], q[1], q[2];\n"
            "cx q[3], q[2];\nh q[2];\ny q[2];\nc[0] = measure q[0];\nc[1] = measure q[1];\n")
    n_qubits, ops = X.parse(HEAD + body)
    gates = X.required_gates(n_qubits, ops)
    assert gates == {"prep_z": 4, "measure_syndrome": 6, "h": 4, "x": 1, "z": 1, "transversal_cx": 3,
                     "measure_product": 1, "mz": 2, "dealloc": 2}
    for distance in (7, 11):
        rate = (X.scaling_of(spec) or Scaling.surface()).idle_error_per_round(distance, spec["p_phys"])
        totals = X.schedule(n_qubits, [(ops, 1)], LADDER, distance, spec, 1, 1)
        assert totals["corrected"]["gates"] == sum(gates.values()) == 24
        assert totals["corrected"]["p_gadget"] == pytest.approx(24 * rate, rel=1e-12)
        assert totals["as_shipped"]["gates"] < 24
        assert totals["as_shipped"]["p_gadget"] == pytest.approx(totals["as_shipped"]["gates"] * rate, rel=1e-9)
        for term in ("p_factory", "p_transfer", "p_decoder_stall"):
            assert totals["corrected"][term] == totals["as_shipped"][term]


@pytest.mark.parametrize("seed", range(20))
def test_static_count_never_holds_more_than_the_circuit(seed):
    rng = random.Random(2000 + seed)
    n_qubits, ops, module = lowered(random_body(rng, rng.randint(4, 30)))
    held, gates = static_count(module), X.required_gates(n_qubits, ops)
    assert set(held) <= set(gates) and all(held[name] <= gates[name] for name in held)
    n_qubits, ops, module = lowered(random_body(rng, rng.randint(4, 30), one_qubit_only=True))
    assert static_count(module) == {k: v for k, v in X.required_gates(n_qubits, ops).items() if v}


# ------------------------------------------------------------------ the script's own check

def test_script_stops_on_a_schedule_with_a_missing_task(monkeypatch):
    """With the correction switched off inside the script, its count of the tasks stops the run."""
    from contextlib import contextmanager

    @contextmanager
    def never_corrected(corrected):
        yield

    n_qubits, ops = X.parse(HEAD + "cx q[0], q[1];\nt q[1];\n")
    fine = X.schedule(n_qubits, [(ops, 1)], LADDER, DISTANCE, SPEC, 1, 1)
    assert fine["corrected"]["tasks"] == fine["corrected"]["required"]
    assert fine["as_shipped"]["tasks"]["fabric.inject"] == 0 and fine["as_shipped"]["required"]["fabric.inject"] == 1
    monkeypatch.setattr(X, "scheduler_calls", never_corrected)
    with pytest.raises(SystemExit, match="does not hold the tasks its gates require: fabric.inject 0 of 1"):
        X.schedule(n_qubits, [(ops, 1)], LADDER, DISTANCE, SPEC, 1, 1)


def test_correction_leaves_the_scheduler_as_it_was():
    import importlib
    walker = importlib.import_module("qlx.estimate.schedule.tasks")._TaskExpander
    before = walker._handle_call
    with X.scheduler_calls(corrected=True):
        assert walker._handle_call is not before
    assert walker._handle_call is before
    with pytest.raises(RuntimeError):
        with X.scheduler_calls(corrected=True):
            raise RuntimeError("inside")
    assert walker._handle_call is before


# ------------------------------------------------------------------ the placement of the script

def placed(module, how: str, corrected: bool = True, **keywords):
    with warnings.catch_warnings(), X.scheduler_calls(corrected), X.solver_calls(how) as checked:
        warnings.simplefilter("error", RuntimeWarning)
        estimate, diagram = est.schedule(module, **keywords)
    return estimate, diagram, checked


@pytest.mark.parametrize("seed", range(40))
def test_placement_of_the_script_is_the_schedule_of_the_list_scheduler(seed, monkeypatch):
    """Random circuits on devices with one to three factories of a kind. The entries of the
    script's placement are those of QLX's own loop, as shipped and corrected, and so are the
    figures. Here every placement on several patch slots is also made by QLX's enumeration."""
    monkeypatch.setattr(X, "SOLVER_CHECK", 1)
    rng = random.Random(3000 + seed)
    n_qubits, ops, module = lowered(random_body(rng, rng.randint(4, 40)), n_ccz=rng.randint(1, 3), n_t=rng.randint(1, 3))
    for corrected in (False, True):
        tool, script, both = (placed(module, how, corrected) for how in ("tool", "script", "both"))
        assert list(tool[1].entries) == list(script[1].entries) == list(both[1].entries)
        assert figures(*tool[:2]) == figures(*script[:2]) == figures(*both[:2])
        assert tool[2] == {"several": 0, "checked": 0, "whole": 0}
        assert script[2]["checked"] == script[2]["several"] and script[2]["whole"] == 0
        assert both[2]["whole"] == len(tool[1].entries) and both[2]["checked"] == script[2]["checked"]


def test_placements_on_several_slots_occur_and_are_sampled():
    body = "".join(f"cx q[{a}], q[{b}];\nt q[{b}];\n" for a, b in ((0, 1), (1, 2), (2, 3), (3, 0), (0, 2), (1, 3)))
    _, _, module = lowered(body)
    _, _, checked = placed(module, "script")
    assert checked["several"] >= 6 and checked["checked"] == checked["several"] // X.SOLVER_CHECK


def test_a_wrong_placement_stops_the_run(monkeypatch):
    """With both loops, a schedule of the script that is not QLX's stops the run. So does a single
    placement that QLX's enumeration does not make."""
    _, _, module = lowered("cx q[0], q[1];\nt q[1];\ncx q[2], q[3];\ncx q[1], q[2];\n")
    right = X.placements
    monkeypatch.setattr(X, "placements", lambda *args: right(*args)[:-1])
    with pytest.raises(SystemExit, match="not the schedule of QLX's own loop"):
        placed(module, "both")
    monkeypatch.setattr(X, "placements", right)
    monkeypatch.setattr(X, "SOLVER_CHECK", 1)
    solvers = __import__("importlib").import_module("qlx.estimate.schedule.solvers")
    choices = solvers._slot_choices
    monkeypatch.setattr(solvers, "_slot_choices", lambda task, regions: list(reversed(choices(task, regions))))
    with pytest.raises(SystemExit, match="not the one of QLX's enumeration"):
        placed(module, "script")


def test_another_objective_is_left_to_the_tool():
    objectives = __import__("importlib").import_module("qlx.estimate.schedule.objectives")
    _, _, module = lowered("cx q[0], q[1];\nt q[1];\ncx q[1], q[2];\n")
    tool = placed(module, "tool", objective=objectives.MinimizeQubitPeak())
    script = placed(module, "script", objective=objectives.MinimizeQubitPeak())
    assert list(tool[1].entries) == list(script[1].entries) and script[2] == {"several": 0, "checked": 0, "whole": 0}
    wall = placed(module, "both", objective=objectives.MinimizeWallClock())
    assert wall[2]["whole"] == len(wall[1].entries)


def test_placement_leaves_the_scheduler_as_it_was():
    solvers = __import__("importlib").import_module("qlx.estimate.schedule.solvers")
    before = solvers.ListScheduler.solve
    with X.solver_calls("script"):
        assert solvers.ListScheduler.solve is not before
    assert solvers.ListScheduler.solve is before
    with pytest.raises(RuntimeError):
        with X.solver_calls("both"):
            raise RuntimeError("inside")
    assert solvers.ListScheduler.solve is before


@pytest.mark.parametrize("spec", Q.SCENARIOS, ids=lambda s: s["id"])
def test_scenario_holds_the_corrected_figures_only(spec, monkeypatch):
    """One scenario of a small circuit through the script, as the records run it: nothing of QLX
    as shipped, and the checks of the placement in `tool_counts` and in the sentence. With
    QLX's own loop throughout the figures are the same and the checks are left out."""
    body = "ccx q[0], q[1], q[2];\ncx q[0], q[1];\nt q[1];\nrz(0.3) q[2];\nh q[1];\nc[0] = measure q[1];\n"
    n_qubits, ops = X.parse(HEAD + body)
    monkeypatch.delenv("QLX_AS_SHIPPED", raising=False)
    monkeypatch.delenv("QLX_TOOL_SOLVER", raising=False)
    found = X.physical(n_qubits, ops, LADDER, spec)
    counts, text = found["tool_counts"], found["synthesis"]
    assert not any(key.startswith("as_shipped") for key in counts) and "As shipped" not in text
    assert counts["required_tasks"] == counts["scheduled_tasks"] == 14
    assert counts["entries_checked_against_tool"] >= 14 and counts["placements_checked_against_tool"] >= 0
    assert (f"QLX's own loop gives the same schedule for one piece of {counts['entries_checked_against_tool']} tasks") in text
    assert text.endswith(f"the same placement in each of the {counts['placements_checked_against_tool']} cases compared")
    monkeypatch.setenv("QLX_TOOL_SOLVER", "1")
    tool = X.physical(n_qubits, ops, LADDER, spec)
    assert "placed by this script" not in tool["synthesis"] and tool["synthesis"] in text
    assert {k: v for k, v in counts.items() if "checked" not in k} == tool["tool_counts"]
    assert {k: v for k, v in found.items() if k not in ("tool_counts", "synthesis")} == \
           {k: v for k, v in tool.items() if k not in ("tool_counts", "synthesis")}
    monkeypatch.setenv("QLX_AS_SHIPPED", "1")
    assert X.physical(n_qubits, ops, LADDER, spec) == X.physical(n_qubits, ops, LADDER, spec, as_shipped=True)


@pytest.mark.parametrize("spec", Q.SCENARIOS, ids=lambda s: s["id"])
def test_scenario_records_both(spec, monkeypatch):
    """One scenario of a small circuit through the script with QLX as shipped scheduled as well:
    the figures are the corrected ones, and `tool_counts` and the sentence hold what QLX as
    shipped gives."""
    body = "ccx q[0], q[1], q[2];\ncx q[0], q[1];\nt q[1];\nrz(0.3) q[2];\nh q[1];\nc[0] = measure q[1];\n"
    n_qubits, ops = X.parse(HEAD + body)
    monkeypatch.delenv("QLX_TOOL_SOLVER", raising=False)
    found = X.physical(n_qubits, ops, LADDER, spec, as_shipped=True)
    counts = found["tool_counts"]
    assert counts["magic_state_count"] == 4 == counts["scheduled_state_injections"] == counts["scheduled_state_productions"]
    assert counts["required_tasks"] == counts["scheduled_tasks"] == sum(X.required_tasks(ops, LADDER).values()) == 14
    assert counts["as_shipped_scheduled_tasks"] < 14 and counts["as_shipped_scheduled_state_injections"] < 4
    assert counts["as_shipped_scheduled_state_productions"] == 4
    assert counts["gate_term_gates"] == sum(X.required_gates(n_qubits, ops).values()) > counts["as_shipped_gate_term_gates"]
    assert counts["code_cycles"] * spec["cycle_time_ns"] / 1e9 == pytest.approx(found["runtime_seconds"])
    assert counts["as_shipped_code_distance"] == found["code"]["distance"] == spec["distances"][0]
    assert counts["as_shipped_physical_qubits"] == found["physical_qubits"]
    assert counts["as_shipped_achieved_error"] < found["achieved_error"] <= found["error_budget"]
    assert all(isinstance(value, (int, float)) and not isinstance(value, bool) for value in counts.values())
    text = found["synthesis"]
    assert "QLX ran with the correction of this script" in text
    assert f"holds all 14 tasks that the gates and measurements of the circuit require, 4 injections" in text
    assert (f"As shipped, the scheduler holds {counts['as_shipped_scheduled_tasks']} of the tasks and "
            f"{counts['as_shipped_scheduled_state_injections']} of the injections, the gate count holds "
            f"{counts['as_shipped_gate_term_gates']} gates, and the script then selects distance "
            f"{counts['as_shipped_code_distance']} with {counts['as_shipped_physical_qubits']} physical qubits, "
            f"{counts['as_shipped_code_cycles']} code cycles") in text
