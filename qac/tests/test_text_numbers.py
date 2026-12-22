"""Numbers written out in the sentences of the records of Chs. 3, 5 and 8, against their sources.

Most numbers of a record are slots that qac/build_records.py fills, or placeholders that QAC
renders from results.json. The ones below are typed into qac/text/<slug>.yaml, inside a sentence.
Each is recomputed here from a results.json, a counts.json, the manifest or the circuit, and the
sentence with the recomputed number must be in the text. A rerun that changes a result thus
fails here until the sentence is changed.

Numbers from a run that is no reproduction of a record are in qac/side_runs.json, with what was
run. The sentences are compared with that file as well. The file was copied from the logs of
those runs by hand, and the logs are not in the repository.
"""

import json
import math
import re

import pytest

pytest.importorskip("yaml")

from qac import instances as I
from qac import logical as L
from qac import registry as R

HE4 = I.BY_SLUG["he4-dipole-hadamard-lamm-2026"]
B6 = I.BY_SLUG["scalar-bubble-6x6-lamm-2026"]
WORDS = {2: "two", 3: "three", 4: "four", 6: "six", 8: "eight", 9: "nine", 11: "eleven"}
SIDE = json.loads((R.HERE / "side_runs.json").read_text(encoding="utf-8"))
OTHERS = [i for i in I.INSTANCES if i.slug != "he4-dipole-hadamard-lamm-2026"]


def sentences(inst):
    """The text file of a record with every run of white space as one blank."""
    return re.sub(r"\s+", " ", (R.HERE / "text" / f"{inst.slug}.yaml").read_text(encoding="utf-8"))


def results(inst, rid):
    return json.loads((R.CLAIMS / inst.slug / "reproductions" / rid / "results.json").read_text())


def scenario(inst, rid, scenario_id):
    (row,) = [p for p in results(inst, rid)["physical"] if p["scenario_id"] == scenario_id]
    return row


def source_readme(inst):
    return (I.REPO / inst.qasm).with_name("README.md").read_text(encoding="utf-8")


def has(inst, *phrases):
    text = sentences(inst)
    missing = [p for p in phrases if p not in text]
    assert not missing, missing


def qdk_logical_steps(inst):
    """Logical steps of the QDK's headline scenario: one per measurement, rotation and T gate,
    three per Toffoli, and the T states of a rotation times the rotation depth."""
    r = results(inst, "qdk-2026-12")
    lo, p = r["logical"], r["physical"][0]
    return (lo["measurement_count"] + lo["rotation_count"] + lo["t_count"] + 3 * lo["toffoli_count"]
            + p["t_states_per_rotation"] * lo["rotation_depth"])


def ladder(inst):
    """T gates of one rotation under the source's rule, rounded up. Used for circuits whose AND
    gates are all erased by a measurement, so each Toffoli is one AND gate at 4 T."""
    from estimates.common import T_PER_TOFFOLI
    c = I.circuit_counts(inst)
    assert I.erased_toffolis(inst, "measured") == 0
    return math.ceil((I.circuit_fold(inst) - T_PER_TOFFOLI["and"] * c["toffoli"] - c["fixed_t"]) / c["rotations"])


def bicycle_load(inst):
    """Per T injection and per Pauli rotation: the instructions of the compiled circuit in the
    first bicycle scenario. The Pauli rotations are those of the `synthesis` text."""
    row = scenario(inst, "tour-de-gross-2026-12", "bicycle-two-gross-p1e3")
    counts = row["tool_counts"]
    quarter, synthesized = map(int, re.search(r"(\d+) rotations by pi/4 and (\d+) rotations synthesized",
                                               row["synthesis"]).groups())
    injections, rotations = counts["t_injections"], quarter + synthesized
    return {"in_module": counts["in_module_measurements"] / injections,
            "automorphisms": counts["automorphisms"] / injections,
            "inter_module": counts["inter_module_measurements"] / injections,
            "injections_per_rotation": injections / rotations,
            "in_module_per_rotation": counts["in_module_measurements"] / rotations}


def bicycle_speedup(inst):
    """Run time at a physical error rate of 1e-3 over that at 1e-4."""
    return (scenario(inst, "tour-de-gross-2026-12", "bicycle-two-gross-p1e3")["runtime_seconds"]
            / scenario(inst, "tour-de-gross-2026-12", "bicycle-two-gross-p1e4")["runtime_seconds"])


def pbc_serial_time(inst):
    """The sum of the stage times of a PBC run, written as the narrative writes a duration."""
    seconds = SIDE["pbc"]["stage_seconds"][inst.slug]["sum_seconds"]
    return f"{seconds / 60:.1f} minutes" if seconds < 3600 else f"{seconds / 3600:.1f} hours"


def test_side_runs_file_is_consistent():
    """The arithmetic inside qac/side_runs.json, and what it shares with committed results."""
    # the last centering layer of the 6x6 circuit of before the ruling, now the epilogue of the `exact` assembly
    piece = SIDE["qlx"]["t_state_failure"]
    epilogue = I.manifest_entry(B6)["full_circuits"]["exact"]["epilogue"]
    assert piece["rotations"] == sum(line.startswith("rz") for line in epilogue)
    assert piece["t_gates"] == sum(line.startswith("t ") for line in epilogue)
    assert piece["ladder_t_per_rotation"] == ladder(B6)
    assert piece["t_states"] == piece["rotations"] * piece["ladder_t_per_rotation"] + piece["t_gates"] == 1620
    assert f"{piece['p_factory'] / piece['t_states']:.1e}" == "3.5e-08"
    for inst in (B6,):
        ours = I.circuit_counts(inst)
        # the scheduling part of the corrected script: the states of the circuit, all of them produced
        # in both modes, and factory and transfer terms that do not depend on the mode
        up_to_stop = SIDE["qlx"]["corrected_script_up_to_the_stop"]
        side = up_to_stop[inst.slug]
        assert up_to_stop["code_distance"] == 7 and up_to_stop["failure_budget"] == 0.01
        assert side["t_states"] == ladder(inst) * ours["rotations"] + ours["fixed_t"] and side["ccz_states"] == ours["toffoli"]
        states = side["t_states"] + side["ccz_states"]
        for mode in ("as_shipped", "corrected"):
            assert side[mode]["state_productions"] == states
            assert side[mode]["p_factory"] == side["as_shipped"]["p_factory"] > up_to_stop["failure_budget"]
            assert side[mode]["p_transfer"] == 0
        assert side["corrected"]["tasks"] == side["tasks_required"] > side["as_shipped"]["tasks"]
        assert side["corrected"]["state_injections"] == states > side["as_shipped"]["state_injections"]
        assert side["corrected"]["code_cycles"] >= side["as_shipped"]["code_cycles"]
        diag = SIDE["qdk"]["rotation_depth_diagnostic"][inst.slug]
        assert diag["as_read"] == pytest.approx(results(inst, "qdk-2026-12")["physical"][0]["runtime_seconds"], rel=1e-6)
    for inst in (HE4, B6):
        # one machine, serial: the sum of the stages is above the wall time of the run with several workers
        run = json.loads((R.CLAIMS / inst.slug / "reproductions" / "pbc-2026-12" / "run.json").read_text())
        stages = SIDE["pbc"]["stage_seconds"][inst.slug]
        if stages["workers"] == 1:
            # one piece at a time: the stages are the run, less the time outside them
            assert 0.99 * run["duration_seconds"] < stages["sum_seconds"] <= run["duration_seconds"]
        else:
            assert run["duration_seconds"] < stages["sum_seconds"] < stages["workers"] * run["duration_seconds"]
    slow, fast = (SIDE["bicycle"]["preset_two_gross"][k] for k in ("two-gross_1e-3", "two-gross_1e-4"))
    assert fast["t_injection"] < slow["t_injection"]
    assert all(slow[k] == fast[k] for k in ("in_module_measurement", "inter_module_measurement", "shift", "idle"))


# ------------------------------------------------------------------ Ch. 3

def he4_counts():
    counts = json.loads((I.REPO / HE4.counts_json).read_text())
    return counts, counts["model"]["by_d"]["600"]["hadamard_shot"], counts["without_prepare_dagger"]["circuit"]["D600_measured"]


def test_he4_model_and_circuit():
    counts, model, circuit = he4_counts()
    assert counts["model"]["gamma_dipole"] == model["gamma"] == 24 and model["prepare_dagger"] is False
    assert model["erasure"] == "measured" and model["n_toffoli"] == circuit["n_toffoli"]
    registers = counts["circuit"]["D600_measured"]["registers"]
    with_block = counts["circuit"]["D600_measured"]["t_total"]
    fold, hard = I.circuit_fold(HE4), I.reported_figures(HE4)["hard_operations"]["value"]
    assert round(model["t_total"]) == hard and fold == pytest.approx(circuit["t_total"])
    # the model's 41 rotations are the ten of the phase-gradient state and a tree of 31
    assert model["n_rot"] == 41 == 10 + 31 and circuit["n_rot"] == 10 + 19
    assert model["items"]["insertion_prepare"]["rot"] == 31 and circuit["groups"]["insertion_prepare"]["rot"] == 19
    has(HE4,
        f"the model at D = 600 with {model['n_toffoli']:,} Toffoli gates and {model['n_rot']} rotations",
        f"That shot has {model['n_toffoli']:,} Toffoli gates and {model['n_rot']} rotations",
        f"That is the whole difference between the circuit's T count and the model's, {model["t_total"] - fold:.1f} T gates",
        f"with it the shot has {round(with_block):,} T gates",
        f"It is {fold / hard:.3f} of the model's figure",
        f"T gates, {fold / hard:.3f} of the model's figure",
        f"{registers['sys']} mode qubits, {registers['enum']} index qubits, {registers['pool']} workspace qubits, "
        f"{registers['fou']} qubits for the phase-gradient state, one test qubit and five",
        "The shot is under the reference count of 100,000 T gates only if")
    assert registers["test"] == 1 and registers["addr"] == 5 and sum(registers.values()) == 106
    assert fold < counts["largest_d_under_reference_count"]["reference_count"] == 100000 < I.circuit_fold(HE4, "unitary")
    assert "4.7e-13" in source_readme(HE4)
    has(HE4, "to a deviation of 4.7e-13 or less")


def test_he4_depth_tie_and_minimality():
    from estimates.common import FACTORY_BASELINE, REACTION_TIME_S
    counts, model, circuit = he4_counts()
    layers = I.model_result(HE4)[2].intermediates["meas_layers_hadamard"][HE4.hard_ops_end]
    compiled = model["t_depth"]["compiled"]
    depth, reaction = circuit["t_depth"], circuit["reaction_depth"]
    ladder_depth, ladder_shot = counts["model"]["circuit_ladder_t_depth"][1], counts["model"]["built_ladder_t_shot_s"][1]
    model_reaction, _ = I.reaction_depth(HE4)
    reported = I.reported_figures(HE4)["runtime_seconds"]["value"]
    assert reported == pytest.approx(counts["model"]["t_shot_s"][1], rel=1e-6) == I.shot_seconds(HE4)
    # the reaction depth sets the reported shot time: max(T count x 1 us, D_R x 10 us) + 0.1 ms
    assert model_reaction == pytest.approx(compiled + layers) and model_reaction * REACTION_TIME_S > 51425e-6
    assert reported == pytest.approx(model_reaction * REACTION_TIME_S + 1e-4, rel=1e-5)
    assert round(ladder_depth) == round(depth)
    assert ladder_shot == pytest.approx(reaction * REACTION_TIME_S + 1e-4, rel=1e-6)
    per_layer = I.circuit_fold(HE4) / reaction
    assert per_layer < FACTORY_BASELINE == 10 and REACTION_TIME_S == 1e-5
    has(HE4,
        f"The reported wall time follows from the model's reaction depth of {round(model_reaction):,} layers",
        f"The model's T depth of {round(compiled):,} layers takes each multi-controlled flip as a tree of AND gates",
        f"The other {round(layers):,} layers are erasure measurements",
        f"The circuit builds a ladder and has a T depth of {round(depth):,} layers and a reaction depth of {round(reaction):,}",
        f"the shot time it gives, {ladder_shot:.3f} s against the reported {reported:.4f} s",
        f"A wall time of {reported:.4f} s from a reaction depth of {round(model_reaction):,} layers at ten microseconds each",
        f"The model's T depth at D = 600 is {round(compiled):,} layers",
        f"a T depth of {round(depth):,} layers, {depth / compiled:.2f} times that value, and a reaction depth of {round(reaction):,} layers",
        f"The model records the depth of the ladder the circuit builds as {round(ladder_depth):,} layers and the shot "
        f"time it gives as {ladder_shot:.3f} s",
        f"It has {per_layer:.1f} T gates per layer of its reaction depth, below the ten that ten factories supply",
        f"For the depth of the circuit as built the model records {ladder_shot:.3f} s",
        f"The circuit builds a ladder of {round(depth):,} layers, {round(reaction):,} with the erasure measurements")
    has(HE4, f"and the model records that depth with a shot time of {ladder_shot:.3f} s")
    # the tie of the truncation, from the README beside the circuit
    readme = source_readme(HE4)
    assert "24 tied at positions 590 to 613, of which 11 are kept at D = 600" in readme
    assert "Minimality. The counts are upper bounds for these constructions." in readme
    # the rotations near a multiple of pi/4, by the rule of the source's test, read from the record's file
    angles = [float(a) for a in re.findall(r"^\s*rz\(([^)]+)\)", I.circuit_text(HE4), re.M)]
    assert len(angles) == circuit["n_rot"]
    near = sum(abs(a / (math.pi / 4) - round(a / (math.pi / 4))) * (math.pi / 4) / 2 < circuit["eps_rot"] for a in angles)
    has(HE4, "a group of 24 configurations of equal amplitude, of which 11 are kept",
        f"Of the {len(angles)} rotations, {near} lie within the synthesis tolerance of a multiple of π/4",
        f"{near * circuit['c_t']:.0f} T gates in all", "The counts are upper bounds for these constructions, and nothing was minimized")


def test_he4_tools():
    share = results(HE4, "qdk-2026-12")["logical"]["measurement_count"] / qdk_logical_steps(HE4)
    assert 0.22 < share < 0.28
    has(HE4, "about a quarter of its logical steps", "about a quarter of the steps of this circuit")
    counts = scenario(HE4, "qlx-2026-12", "qlx-surface-ten-factories")["tool_counts"]
    shipped = SIDE["qlx"]["as_shipped"]["records"][HE4.slug]["scenarios"]["qlx-surface-ten-factories"]
    made, placed = counts["magic_state_count"], shipped["scheduled_state_injections"]
    assert made == counts["scheduled_state_injections"] == counts["scheduled_state_productions"]
    has(HE4, f"leaves {made - placed} of the {made:,} state injections of this circuit without a task",
        "With the correction every injection has a task")
    unitary = round(I.circuit_fold(HE4, "unitary"))
    row = scenario(HE4, "tour-de-gross-2026-12", "bicycle-two-gross-p1e3")
    injections = row["tool_counts"]["t_injections"]
    has(HE4, f"{injections:,} T injections, {injections / unitary:.2f} times that fold",
        f"about {row['t_states_per_rotation']} T gates on each of the {I.circuit_counts(HE4)['rotations']} rotations")
    d13 = scenario(HE4, "pbc-2026-12", "pbc-f10-p10-d13")["tool_counts"]
    f30 = scenario(HE4, "pbc-2026-12", "pbc-f30-p10-d13")["tool_counts"]
    change = 100 * abs(1 - f30["makespan_cycles"] / d13["makespan_cycles"])
    has(HE4, f"{d13['t_like']:,} T-like rotations after the tool's lowering, {d13['t_like'] / unitary:.2f} times that fold",
        f"T-like rotations, {d13['t_like'] / unitary:.2f} times the source's fold of the same file",
        f"cut into {WORDS[d13['pieces']]} consecutive pieces",
        f"changes the makespan by {change:.1f} percent",
        f"{100 * d13['batches_tier1'] / d13['batches']:.0f} percent are in the second of the four surgery tiers")
    assert d13["t_like_simplified"] < round(I.circuit_fold(HE4))         # "fewer than the T count of the measured circuit"
    # the factory period sets the makespan, the number of factories does not
    p50 = scenario(HE4, "pbc-2026-12", "pbc-f10-p50-d13")["tool_counts"]["makespan_cycles"] / d13["makespan_cycles"]
    p100 = scenario(HE4, "pbc-2026-12", "pbc-f10-p100-d13")["tool_counts"]["makespan_cycles"] / d13["makespan_cycles"]
    has(HE4, "so the number of factories does not set it",
        f"A period of 50 cycles gives {p50:.1f} times the makespan and a period of 100 cycles {p100:.1f} times")
    stages = SIDE["pbc"]["stage_seconds"][HE4.slug]
    has(HE4, f"compiled {WORDS[stages['workers']]} pieces at a time. The stage times of that run add up to "
             f"{pbc_serial_time(HE4)}",
        f"compiled {WORDS[stages['workers']]} pieces at a time and took",
        f"that run add up to {pbc_serial_time(HE4)}, which is the serial time on one machine. The sum is from")


def test_he4_qlx_notes():
    """With every task scheduled, what is left for this circuit is the wait for a measured outcome."""
    synthesis = scenario(HE4, "qlx-2026-12", "qlx-surface-ten-factories")["synthesis"]
    pieces = int(re.search(r"scheduled in (\d+) consecutive pieces", synthesis).group(1))
    has(HE4, "One effect of the tool works the other way for this circuit. The schedule does not wait for a measured outcome",
        "The run time of this record is thus not an upper bound for a machine that must wait",
        f"This circuit is scheduled in {WORDS[pieces]} consecutive pieces")
    import yaml
    text = yaml.safe_load((R.HERE / "text" / f"{HE4.slug}.yaml").read_text(encoding="utf-8"))
    qlx = json.dumps({k: v for k, v in text.items() if k.startswith("qlx")}
                     | {k: v for k, v in text["overrides"].items() if k.startswith("qlx")})
    assert "side run" not in qlx and "paired by type" not in sentences(HE4)
    # the two notes of common.yaml that call the run time an upper bound are replaced in this record
    record = (R.CLAIMS / HE4.slug / "estimates" / "reproduction-qlx-2026-12.yaml").read_text(encoding="utf-8")
    flat = re.sub(r"\s+", " ", record)
    assert "The summed run time is an upper bound." not in flat
    assert "Its run time is thus an upper bound on a schedule that reorders commuting gates." not in flat


def test_he4_bicycle_clifford_load():
    """The bicycle result of Ch. 3 is outside the spread of the other five records, and says so."""
    own, others = bicycle_load(HE4), [bicycle_load(i) for i in OTHERS]
    top = {key: max(o[key] for o in others) for key in own}
    low = {key: min(o[key] for o in others) for key in own}
    assert len(others) == 5
    has(HE4,
        f"{own['in_module']:.0f} measurements inside a module, {own['automorphisms']:.0f} automorphisms and "
        f"{own['inter_module']:.1f} measurements between modules per T injection. The other five records of this set "
        f"have at most {top['in_module']:.0f}, {top['automorphisms']:.1f} and {top['inter_module']:.1f}",
        f"The circuit has {own['injections_per_rotation']:.2f} T injections per Pauli rotation, and the other records have "
        f"{low['injections_per_rotation']:.1f} to {top['injections_per_rotation']:.0f}",
        f"Per Pauli rotation it has {own['in_module_per_rotation']:.0f} measurements inside a module, against "
        f"{low['in_module_per_rotation']:.0f} to {top['in_module_per_rotation']:.0f} in the other records",
        f"The compiled circuit has {own['in_module']:.0f} measurements inside a module per T injection, and the other "
        f"records have at most {top['in_module']:.0f}")
    slow = scenario(HE4, "tour-de-gross-2026-12", "bicycle-two-gross-p1e3")["runtime_seconds"]
    fast = scenario(HE4, "tour-de-gross-2026-12", "bicycle-two-gross-p1e4")["runtime_seconds"]
    speedups = [bicycle_speedup(i) for i in OTHERS]
    assert bicycle_speedup(HE4) < 1.03
    has(HE4, f"The run time is {slow:.1f} s at a physical error rate of one in a thousand and {fast:.1f} s at one in ten "
             f"thousand, where every other record is {min(speedups):.1f} to {max(speedups):.1f} times faster at the lower rate",
        f"where every other record of this set is {min(speedups):.1f} to {max(speedups):.1f} times faster at the lower one",
        "The presets of the tool shorten only the T injection at the lower rate")
    assert "was not traced" not in sentences(HE4)


def test_he4_bicycle_trace():
    """The trace of the compiled instructions, a side run, against the committed results and the text."""
    trace = SIDE["bicycle"]["trace"]
    records = trace["records"]
    assert set(records) >= {i.slug for i in I.INSTANCES}   # the side run also traced the retired 8x8 record
    for inst in I.INSTANCES:
        # the trace compiled the same list as the reproduction
        row = scenario(inst, "tour-de-gross-2026-12", "bicycle-two-gross-p1e3")
        assert records[inst.slug]["in_module_measurements"] == row["tool_counts"]["in_module_measurements"], inst.slug
    def per(slug):
        r = records[slug]
        return {"weight": r["sum_pauli_weight"] / r["lines"], "modules": r["sum_modules_touched"] / r["lines"],
                "per_touched": r["in_module_on_touched"] / r["sum_modules_touched"]}
    own, others = per(HE4.slug), [per(i.slug) for i in OTHERS]
    low = {k: min(o[k] for o in others) for k in own}
    top = {k: max(o[k] for o in others) for k in own}
    he = trace[HE4.slug]
    row = scenario(HE4, "tour-de-gross-2026-12", "bicycle-two-gross-p1e3")
    fast = scenario(HE4, "tour-de-gross-2026-12", "bicycle-two-gross-p1e4")
    assert he["timesteps_1e-3"] == row["tool_counts"]["timesteps"] and he["timesteps_1e-4"] == fast["tool_counts"]["timesteps"]
    lines = records[HE4.slug]["lines"]
    quarter, synthesized = map(int, re.search(r"(\d+) rotations by pi/4 and (\d+) rotations synthesized", row["synthesis"]).groups())
    touching = he["lines_touching_module"]
    busiest = he["busiest_module"]
    assert touching[busiest] == max(touching) and len(touching) == row["tool_counts"]["modules"] == 10
    erase = he["erase_block"]
    counts = json.loads((I.REPO / HE4.counts_json).read_text())["without_prepare_dagger"]["circuit"]["D600_measured"]
    assert erase["toffoli"] == 2 * counts["groups"]["load_step5_index_erasure"]["toffoli"]
    orders = trace["qubit_orders"]
    changes = [o["in_module_measurements"] / records[HE4.slug]["in_module_measurements"] - 1 for k, o in orders.items() if k != "what"]
    assert len(changes) == 9 and orders["searchbest"] == orders["searchfile"]       # eight distinct orders
    faster = [k for k, o in orders.items() if k != "what"
              and o["timesteps_1e-3"] < he["timesteps_1e-3"] and o["timesteps_1e-4"] < he["timesteps_1e-4"]]
    assert faster == []
    has(HE4,
        f"the rotations of this circuit act on {own['weight']:.1f} qubits on average, against {low['weight']:.1f} to "
        f"{top['weight']:.1f} in the other records, and touch {own['modules']:.1f} of the 10 modules, against "
        f"{low['modules']:.1f} to {top['modules']:.1f}",
        f"The {erase['toffoli']:,} Toffoli gates that erase the index after the lookup give "
        f"{100 * erase['rotations'] / lines:.0f} percent of the rotations and "
        f"{100 * erase['share_of_in_module_measurements']:.0f} percent of the measurements inside a module",
        f"That is {own['per_touched']:.1f} per touched module here and {low['per_touched']:.1f} to {top['per_touched']:.1f}",
        f"{100 * touching[0] / lines:.0f} percent of the rotations touch the first module of the line",
        f"which {touching[-1]:,} of the {quarter + synthesized:,} rotations touch",
        f"With an injection of zero duration the tool gives {he['timesteps_zero_injection'] * he['timestep_ns'] * 1e-9:.1f} s",
        f"is in {100 * touching[busiest] / lines:.0f} percent of the rotations. Its instructions alone take "
        f"{100 * he['busiest_module_busy_timesteps'] / he['timesteps_1e-4']:.0f} percent of the run time at the lower rate",
        f"They gave between {-100 * min(changes):.1f} percent fewer and {100 * max(changes):.0f} percent more measurements",
        "Eight other orders of the qubits were compiled in side runs", "and none was faster at both error rates",
        f"They act on {own['weight']:.0f} qubits on average and touch {own['modules']:.1f} of the 10 modules",
        f"with {own['per_touched']:.0f} measurements per module here",
        f"is in {100 * touching[busiest] / lines:.0f} percent of the rotations, and its instructions take "
        f"{100 * he['busiest_module_busy_timesteps'] / he['timesteps_1e-4']:.0f} percent of the run time")


# ------------------------------------------------------------------ Ch. 8

def trotter_table(readme):
    """The rows of the toy Trotter table in section 10 of the README beside the Ch. 8 circuit."""
    rows = re.findall(r"\| (first order[^|]*|second order and headline form) \| ([0-9.]+) \| [0-9.]+ \| [0-9.]+ \(\+([0-9.]+)%\) \|", readme)
    return [(name.split(" (")[0], float(infidelity), float(slope)) for name, infidelity, slope in rows]


@pytest.mark.parametrize("inst", [B6], ids=lambda i: i.slug)
def test_bubble_circuit_and_qdk(inst):
    counts = I.circuit_counts(inst)
    entry = I.manifest_entry(inst)
    assert inst.assembly[1] == "headline"
    spec = entry["full_circuits"]["headline"]
    changed = len(spec["first_step_replace"])
    assert spec["prologue"] == [] and spec["epilogue"] == []
    assert round(I.circuit_fold(inst)) == I.reported_figures(inst)["hard_operations"]["value"]
    pieces = {B6.slug: 740}[inst.slug]
    readme = source_readme(inst)
    assert "That is 740 pieces for the 6^2 headline and 780 for each 8^2 headline" in readme
    assert "7.3e-15" in readme and "Second independent review (2026-12-20)" in readme
    # the toy Trotter table: 2x2 at N_phi = 16, then 3x2 at N_phi = 8
    (first2, inf1, s1), (second2, inf2, s2), (first3, _, s3), (second3, _, s4) = trotter_table(readme)
    assert (first2, second2, first3, second3) == ("first order", "second order and headline form") * 2
    has(inst, "and it equals the model on every line item",
        f"differs from the other steps in the angles of {changed:,} rotations",
        f"in {pieces} contiguous pieces that exhaust the gate list",
        "with errors at or below 7.3e-15",
        f"the second-order product has a state infidelity of {inf2:.3f} against the exact evolution and the first-order product {inf1:.3f}",
        f"is {s2:.0f} percent too high in that form and {s1:.0f} percent at first order",
        f"the same slope is {s4:.0f} percent too high in that form and {s3:.0f} percent at first order",
        "the form was then reviewed independently, with a third parser, simulator and Hamiltonian")
    qdk = results(inst, "qdk-2026-12")["logical"]
    ours = L.logical_counts(I.circuit_text(inst), inst.walk_steps)["rotation_depth"]
    share = qdk["measurement_count"] / qdk_logical_steps(inst)
    assert 0.045 < share < 0.055 and qdk["rotation_depth"] < ours
    has(inst, f"{qdk['rotation_depth']:,} layers by the counter of the QDK, where our own walk of the same file gives {ours:,}",
        f"is below the {ours:,} of our own", "about five percent of its logical steps")
    diag = SIDE["qdk"]["rotation_depth_diagnostic"][inst.slug]
    has(inst, f"A diagnostic run with our depth gave a run time {100 * (diag['with_our_depth'] / diag['as_read'] - 1):.1f} percent longer")
    # the code distances of the QDK beside the d = 13 of the PBC headline scenario
    first = scenario(inst, "qdk-2026-12", "litinski19-t-factories")["code"]["distance"]
    ten = scenario(inst, "qdk-2026-12", "fnal-ten-factories")["code"]["distance"]
    has(inst, f"For this circuit the QDK selects a code distance of {first} in its first scenario and "
              f"{ten} with at most ten factories")
    pbc = (R.CLAIMS / inst.slug / "estimates" / "reproduction-pbc-2026-12.yaml").read_text(encoding="utf-8")
    assert "13 to 15" not in pbc and first > 15
    # what the README beside the circuit lists as not verified
    assert "whether the stand-in couplings give a decay in the window" in readme
    assert "No periodic 2D lattice with four distinct neighbours per site was run as a statevector at N_phi = 16" in readme
    assert "The smallest, 3x3, has 36 qubits" in readme and "a second-order product at the same step 0.016" in readme
    assert "Minimality. The counts are upper bounds for these constructions." in readme
    has(inst, f"give a decay of the false vacuum within the {inst.walk_steps} steps was not tested",
        f"give a decay within the {inst.walk_steps} steps was not tested",
        "No periodic lattice with four distinct neighbours per site was run as a statevector at 16 field points per site",
        "The smallest such lattice, 3x3, has 36 qubits",
        "The counts are upper bounds for these constructions and were not minimized")
    # with at most ten factories: the logical steps of the run over those of the circuit
    slow = scenario(inst, "qdk-2026-12", "fnal-ten-factories")
    step_seconds = slow["code"]["distance"] * slow["code"]["cycle_time_ns"] * 1e-9
    assert 3.8 < slow["runtime_seconds"] / step_seconds / qdk_logical_steps(inst) < 4.2
    has(inst, "stretches the circuit fourfold")
    # the QLX run that stopped: the T states of the circuit with a ladder of whole T gates
    states = ladder(inst) * counts["rotations"] + counts["fixed_t"]
    piece = SIDE["qlx"]["t_state_failure"]
    per_state = float(f"{piece['p_factory'] / piece['t_states']:.1e}")
    assert per_state == 3.5e-8
    hours = SIDE["qlx"]["stopped_runs"]["seconds"][inst.slug] / 3600
    has(inst, f"With a ladder of {ladder(inst)} T gates on each of its {counts['rotations']:,} rotations and its "
              f"{counts['fixed_t']:,} T gates, the circuit needs {states:,} T states",
        "a failure of 3.5e-8",
        f"the factories alone give {states * per_state:.3f} against the budget of 0.01",
        f"so the factories give {states * per_state:.3f} against a budget of 0.01",
        f"The run stopped after about {hours:.1f} hours on one core",
        f"The run took about {hours:.1f} hours on one core of a 32-core workstation, from start to stop",
        # the scheduling part of the script, on a side: the same factory term, and thus the same stop
        f"the script gave a factory term of {SIDE['qlx']['corrected_script_up_to_the_stop'][inst.slug]['corrected']['p_factory']:.3f} "
        "for the whole circuit at the first listed distance, as shipped and corrected alike",
        "The run used the corrected script",
        "The directory holds the script of today. Since the run the script folds the counts at four T gates per Toffoli",
        "None of this enters the factory term, on which the run stopped",
        SIDE["qlx"]["stopped_runs"]["message"])


def test_bubble_6x6_qubits():
    readme = source_readme(B6)
    assert "the 6^2 circuit needs 145 and would use 180 with one ancilla per site" in readme
    has(B6, "The circuit needs 145 qubits and would use 180 with one ancilla per site",
        "The circuit needs 145 and would use 180 with one ancilla per site")


@pytest.mark.parametrize("inst", [B6], ids=lambda i: i.slug)
def test_bubble_bicycle(inst):
    unitary = round(I.circuit_fold(inst, "unitary"))
    first = scenario(inst, "tour-de-gross-2026-12", "bicycle-two-gross-p1e3")
    injections = first["tool_counts"]["t_injections"]
    assert first["achieved_error"] > first["error_budget"] == 0.01
    has(inst, f"{injections:,} T injections, {injections / unitary:.1f} times that fold",
        f"about {first['t_states_per_rotation']} T gates on each of the {I.circuit_counts(inst)['rotations']:,} rotations",
        f"A failure probability of {first['achieved_error']:.3f} for the first scenario, above the budget of 0.01")
    per_injection = SIDE["bicycle"]["preset_two_gross"]["two-gross_1e-3"]["t_injection_error"]
    assert injections * per_injection < first["achieved_error"]
    has(inst, f"The T injections alone give {injections * per_injection:.3f} at {per_injection:.1e} per injection".replace("e-08", "e-8"),
        f"alone give about {injections * per_injection:.3f}. The row is kept")
    second = scenario(inst, "tour-de-gross-2026-12", "bicycle-two-gross-p1e4")
    assert second["achieved_error"] < second["error_budget"]


@pytest.mark.parametrize("inst", [B6], ids=lambda i: i.slug)
def test_bubble_pbc(inst):
    unitary = round(I.circuit_fold(inst, "unitary"))
    d13 = scenario(inst, "pbc-2026-12", "pbc-f10-p10-d13")
    f30 = scenario(inst, "pbc-2026-12", "pbc-f30-p10-d13")
    counts = d13["tool_counts"]
    qdk = results(inst, "qdk-2026-12")["physical"][0]["runtime_seconds"]
    per_rotation = d13["t_states_per_rotation"]
    steps = inst.walk_steps
    off = counts["t_like"] - counts["t_like_whole_circuit"]
    step_off = counts["t_like_first_step"] - counts["t_like_generic_step"]
    # the headline assembly has no epilogue: the schedule is the generic step, steps times
    assert counts["t_like_epilogue"] == 0 and counts["pieces_compiled"] == counts["pieces_per_step"]
    assert off == -step_off and counts["pieces"] == steps * counts["pieces_per_step"]
    assert counts["t_like"] == steps * counts["t_like_generic_step"]
    changed = len(I.manifest_entry(inst)["full_circuits"]["headline"]["first_step_replace"])
    way = "above" if off > 0 else "below"
    has(inst, f"{counts['t_like']:,} T-like rotations after the tool's gridsynth step, {counts['t_like'] / unitary:.1f} times that fold",
        f"spends {per_rotation} T gates per rotation",
        f"This circuit is {steps} steps and no epilogue, and step 1 differs from the other steps in the angles of {changed:,} rotations",
        f"The circuit is {steps} steps and no epilogue",
        f"compiles the generic step once, in {WORDS[counts['pieces_per_step']]} pieces, and counts it {steps} times",
        f"It has {abs(step_off)} {'fewer' if step_off < 0 else 'more'} T-like rotations than the generic step, "
        f"so the compiled total is {abs(off)} {way} that of the whole circuit",
        f"T-like rotations, {abs(off)} {way} the whole circuit",
        f"The makespan is {d13['runtime_seconds'] / qdk:.1f} times the QDK's run time",
        f"The compiler schedules {counts['t_like'] / unitary:.1f} times the T gates of the source's fold",
        f"{100 * counts['batches_tier3'] / counts['batches']:.0f} percent are in the highest surgery tier",
        f"Thirty factories shorten the makespan by {100 * (1 - f30['runtime_seconds'] / d13['runtime_seconds']):.0f} percent",
        f"where the source's rule spends about {ladder(inst)}")
    stages = SIDE["pbc"]["stage_seconds"][inst.slug]
    if stages["workers"] == 1:
        has(inst, "compiled one piece at a time, so its duration is the serial time on one machine. The stage times of "
                  f"that run add up to {pbc_serial_time(inst)}",
            "compiled one piece at a time and took", "which is the\n  serial time on one machine".replace("\n  ", " "))
    else:
        has(inst, f"compiled {WORDS[stages['workers']]} pieces at a time. The stage times of that run add up to "
                  f"{pbc_serial_time(inst)}",
            f"compiled {WORDS[stages['workers']]} pieces at a time and took",
            f"that run add up to {pbc_serial_time(inst)}, which is the serial time on one machine. The sum is from")


def test_information_cutoff_is_not_before_the_runs():
    """The cutoff of every record is the day of its last run, 2026-12-22, when the PBC and QLX
    reproductions of all six records were run with the scripts of that day."""
    yaml = pytest.importorskip("yaml")
    for inst in I.INSTANCES:
        claim = yaml.safe_load((R.CLAIMS / inst.slug / "claim.yaml").read_text(encoding="utf-8"))
        cutoff = claim["review"]["information_cutoff"]
        assert cutoff == inst.information_cutoff
        runs = {run.parent.name: json.loads(run.read_text())["executed_at"][:10]
                for run in (R.CLAIMS / inst.slug / "reproductions").glob("*/run.json")}
        assert max(runs.values()) == cutoff == "2026-12-22", inst.slug


def test_bubble_cost_table():
    row = scenario(B6, "vendor-tables-2026-12", "walking-cat-q70-ch2")
    assert row["achieved_error"] > row["error_budget"] == 0.01 and row["logical_qubits"] == 204
    has(B6, f"A failure estimate of {row['achieved_error']:.3f}, which is {row['achieved_error'] / 0.01:.1f} times the budget of 0.01",
        f"reach the budget at 115,109 T gates, and this circuit has {round(I.circuit_fold(B6)):,}",
        "The machine holds 204 logical qubits and the circuit has 174")
    # 115,109 is the T count at which the script's failure sum reaches the budget. It is pinned
    # against the script in test_tables_host.py (LARGEST_T_COUNT_IN_BUDGET).



# Checked against qac/side_runs.json, which was copied by hand from logs that are not in the
# repository:
#   3.5e-8, the failure QLX assigns one T state of its stock 15-to-1 factory at distance 15, from
#       a side run of the QLX reproduction on the last centering layer of the 6x6 circuit of
#       before the ruling of 2026-12-19.
#   0.031 and 0.033, the factory term of the two Ch. 8 circuits from the scheduling part of the
#       corrected QLX script, which is no reproduction and was run without the first part of the script.
#   0.058 and 0.063, the T injections of the bicycle runs at 2.1e-8 per injection, the preset
#       of the tool in its public source.
#   The hours of the runs that stopped, the serial sums of the PBC stage times, the depth
#       diagnostic of the QDK and the trace of the bicycle compiler's instructions.
# Not checked here:
#   28 and 25 qubits, the largest statevectors of complete Ch. 8 circuits, from section 4 of the
#       README beside the circuit.
#   That the presets of the bicycle compiler shorten only the T injection at the lower error
#       rate is checked against qac/side_runs.json only, not against the source of the tool.


SU2 = I.BY_SLUG["su2-bt-2p1d-transport-lamm-2026"]


def test_su2_counts_and_depths():
    """The Ch. 5 record on the second-order circuit: counts of the files, the reaction depth of the
    model and of our walk, and the walks with 16 more workspace qubits, a side computation."""
    counts = json.loads((I.REPO / SU2.counts_json).read_text(encoding="utf-8"))
    unitary, measured = counts["circuit"]["full"], counts["measured"]["full"]
    in_place, erased = measured["rewritten"]["in_place"], measured["rewritten"]["erase"]
    assert in_place + erased == measured["n_toffoli"] == I.circuit_counts(SU2)["toffoli"]
    side = SIDE["su2_workspace"]
    qdk = results(SU2, "qdk-2026-12")["logical"]
    bicycle = results(SU2, "tour-de-gross-2026-12")
    fold = round(I.circuit_fold(SU2))
    has(SU2,
        f"Of them {in_place:,} act on a link through the workspace qubit and a CNOT",
        f"reported: {unitary['reaction_depth']:,.0f} layers of non-Clifford gates and measurements on the longest path, "
        f"{unitary['reaction_depth'] / 100:.0f} ms at ten microseconds each. The T gates take {fold / 1000:.0f} ms",
        f"Our walk of the record's circuit gives {measured['reaction_depth']:,.0f} layers, "
        f"{measured['reaction_depth'] / unitary['reaction_depth']:.2f} times the model's",
        f"With 16 more workspace qubits the walk gives {side['reaction_walk']:,.0f} layers",
        f"Each of the {qdk['measurement_count']:,} measurements of the file as one logical step",
        f"{qdk['rotation_depth']:,} layers by the counter of the QDK, where the unitary variant has "
        f"{bicycle['logical']['rotation_depth']}",
        f"our walk under the QDK's rule gives {side['rotation_depth']} layers",
        f"the {in_place:,} AND gates that act in place stay Toffoli gates on a link qubit, and a second Toffoli gate "
        f"erases each of the other {erased} ancillas",
        f"for the {measured['n_measure_feed_forward']:,} measurements with feed-forward and the "
        f"{measured['n_conditioned']:,} classically controlled gates")
    assert side["workspace_qubits"] == SU2.parameters["workspace_qubits"] + 16
    assert unitary["reaction_depth"] < side["reaction_walk"] < measured["reaction_depth"]
    assert bicycle["logical"]["rotation_depth"] < side["rotation_depth"] < qdk["rotation_depth"]


def test_su2_compilers():
    """The bicycle and PBC sentences of the Ch. 5 record against the committed results."""
    unitary_fold = I.circuit_fold(SU2, "unitary")
    bicycle = results(SU2, "tour-de-gross-2026-12")
    lo = bicycle["logical"]
    injections = bicycle["physical"][0]["tool_counts"]["t_injections"]
    per_rotation = (injections - 7 * lo["toffoli_count"] - lo["t_count"]) / lo["rotation_count"]
    pbc = scenario(SU2, "pbc-2026-12", "pbc-f10-p10-d13")
    c = pbc["tool_counts"]
    qdk = results(SU2, "qdk-2026-12")
    has(SU2,
        f"used: {injections:,} T injections, {injections / unitary_fold:.2f} times that fold",
        f"spends about {per_rotation:.0f} T gates on each rotation",
        f"used: {c['t_like']:,} T-like rotations after the tool's gridsynth step, {c['t_like'] / unitary_fold:.2f} times that fold",
        f"spends {pbc['t_states_per_rotation']} T gates per rotation",
        f"in the angles of its {SU2.unitary_layout[2]} magnetic rotations",
        f"The makespan of the unitary variant is {pbc['runtime_seconds'] / qdk['physical'][0]['runtime_seconds']:.2f} times the QDK's run time",
        f"schedules {c['t_like'] / unitary_fold:.2f} times as many T gates as the fold of that variant",
        f"which is {qdk['logical']['rotation_depth'] / lo['rotation_depth']:.1f} times that of the unitary variant",
        f"Of the compiler's batches, {100 * c['batches_tier3'] / c['batches']:.0f} percent are in the highest surgery tier")
    # one piece per step and one for the half layer, and the pieces hold the T-like count of the file
    assert (c["pieces"], c["pieces_per_step"], c["pieces_compiled"]) == (SU2.walk_steps + 1, 1, 2)
    assert c["t_like"] == c["t_like_whole_circuit"] == SU2.walk_steps * c["t_like_generic_step"] + c["t_like_epilogue"]



def test_pbc_cut_note():
    """The note of the PBC reproductions on the cut (card QAC-1222-10) against the cut runs of
    qac/side_runs.json and the committed results. A cut run is the circuit file of the record
    compiled in other pieces, so its T-like count is that of the record."""
    note = re.sub(r"\s+", " ", (R.HERE / "text" / "common.yaml").read_text(encoding="utf-8"))
    cuts = SIDE["pbc"]["cut_runs"]
    ds, he4 = I.BY_SLUG["scalar-de-sitter-step-lamm-2026"], HE4

    def record(inst):
        rows = results(inst, "pbc-2026-12")["physical"]
        return rows[0]["tool_counts"], {p["scenario_id"]: p["tool_counts"]["makespan_cycles"] for p in rows}

    def shorter(inst, run):
        """Percent by which the makespans of the cut run are below those of the record, least and most."""
        _, makespans = record(inst)
        assert set(run["makespan_cycles"]) == set(makespans)
        change = [100 * (1 - run["makespan_cycles"][s] / makespans[s]) for s in makespans]
        return min(change), max(change)

    c_ds, _ = record(ds)
    run = cuts[ds.slug]
    assert run["t_like"] == c_ds["t_like"] and run["mean_pauli_weight"] > c_ds["mean_pauli_weight"]
    lo, hi = shorter(ds, run)
    assert f"{WORDS[run['pieces']].capitalize()} pieces in place of {WORDS[c_ds['pieces']]} give the scalar de Sitter step " \
           f"a depth of {run['depth']:,} against {c_ds['depth']:,} and makespans {lo:.0f} to {hi:.0f} percent shorter." in note

    c_he, _ = record(he4)
    run = cuts[he4.slug]
    assert run["t_like"] == c_he["t_like"] and run["mean_pauli_weight"] > c_he["mean_pauli_weight"]
    lo, hi = shorter(he4, run)
    assert max(abs(lo), abs(hi)) < 4 and lo < 0 < hi          # either way, as the note says of the frame
    assert f"{WORDS[run['pieces']].capitalize()} pieces in place of {WORDS[c_he['pieces']]} change the depth of the He4 circuit " \
           f"by {c_he['depth'] - run['depth']} in {c_he['depth']:,} and its makespans by less than 4 percent." in note

    c_su2, m_su2 = record(SU2)
    ten, two = cuts[SU2.slug]["ten_equal_pieces"], cuts[SU2.slug]["two_pieces_per_step"]
    assert ten["t_like"] == two["t_like"] == c_su2["t_like"]
    assert (ten["pieces"], two["pieces"], c_su2["pieces"]) == (10, 2 * SU2.walk_steps + 1, SU2.walk_steps + 1)
    s = "pbc-f10-p10-d13"
    cycle_s = scenario(SU2, "pbc-2026-12", s)["code"]["cycle_time_ns"] * 1e-9
    assert f"The second-order SU(2) circuit has a depth of {ten['depth']:,} in ten pieces of equal T count, {two['depth']:,} with " \
           f"each step in two pieces and {c_su2['depth']:,} with each step whole. Its makespans in the scenario {s} are " \
           f"{ten['makespan_cycles'][s] * cycle_s:.2f}, {two['makespan_cycles'][s] * cycle_s:.2f} and {m_su2[s] * cycle_s:.2f} s." in note
    # the summed depth of the pieces bounds the depth of fewer pieces, in each pair of runs of one circuit
    assert cuts[ds.slug]["depth"] <= c_ds["depth"] and cuts[he4.slug]["depth"] <= c_he["depth"]
    # the records cut inside the circuit or the step are those the note names
    inside = sorted(i.chapter for i in I.INSTANCES
                    if results(i, "pbc-2026-12")["physical"][0]["tool_counts"]["pieces"] > 1 and i.slug != SU2.slug)
    assert inside == [3, 7, 8] and "The figures of the records of Chs. 3, 7 and 8 hold for the cut of each record." in note
