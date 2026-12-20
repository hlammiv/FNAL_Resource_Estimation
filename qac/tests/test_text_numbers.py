"""Numbers written out in the sentences of the records of Chs. 3 and 8, against their sources.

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
B8 = I.BY_SLUG["scalar-bubble-8x8-lamm-2026"]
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
    """T gates of one rotation under the source's rule, rounded up."""
    c = I.circuit_counts(inst)
    return math.ceil((I.circuit_fold(inst) - 7 * c["toffoli"] - c["fixed_t"]) / c["rotations"])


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


def pbc_serial_hours(inst):
    return SIDE["pbc"]["stage_seconds"][inst.slug]["sum_seconds"] / 3600


def test_side_runs_file_is_consistent():
    """The arithmetic inside qac/side_runs.json, and what it shares with committed results."""
    piece = SIDE["qlx"]["t_state_failure"]
    epilogue = I.manifest_entry(B6)["epilogue"]
    assert piece["rotations"] == sum(line.startswith("rz") for line in epilogue)
    assert piece["t_gates"] == sum(line.startswith("t ") for line in epilogue)
    assert piece["ladder_t_per_rotation"] == ladder(B6)
    assert piece["t_states"] == piece["rotations"] * piece["ladder_t_per_rotation"] + piece["t_gates"] == 1620
    assert f"{piece['p_factory'] / piece['t_states']:.1e}" == "3.5e-08"
    for inst in (B6, B8):
        seen, ours = SIDE["qlx"]["counts_of_the_stopped_circuits"][inst.slug], I.circuit_counts(inst)
        assert (seen["t_count"], seen["rotation_count"], seen["ccz_count"]) == (ours["fixed_t"], ours["rotations"], ours["toffoli"])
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
    for inst in (HE4, B6, B8):
        # one machine, serial: the sum of the stages is above the wall time of the run with several workers
        run = json.loads((R.CLAIMS / inst.slug / "reproductions" / "pbc-2026-12" / "run.json").read_text())
        stages = SIDE["pbc"]["stage_seconds"][inst.slug]
        assert run["duration_seconds"] < stages["sum_seconds"] < stages["workers"] * run["duration_seconds"]
    slow, fast = (SIDE["bicycle"]["preset_two_gross"][k] for k in ("two-gross_1e-3", "two-gross_1e-4"))
    assert fast["t_injection"] < slow["t_injection"]
    assert all(slow[k] == fast[k] for k in ("in_module_measurement", "inter_module_measurement", "shift", "idle"))


# ------------------------------------------------------------------ Ch. 3

def test_he4_model_and_circuit():
    counts = json.loads((I.REPO / HE4.counts_json).read_text())
    model = counts["model"]["by_d"]["600"]["gamma128"]
    assert counts["model"]["gamma_bound"] == 128 and counts["model"]["gamma_dipole"] == 24
    registers = counts["circuit"]["D600_measured"]["registers"]
    without = counts["without_prepare_dagger"]["circuit"]["D600_measured"]["t_total"]
    fold, hard = I.circuit_fold(HE4), I.reported_figures(HE4)["hard_operations"]["value"]
    assert round(model["t_total"]) == hard
    has(HE4,
        f"an insertion bound of 128 strings, {model['n_toffoli']:,} Toffoli gates and {model['n_rot']} rotations",
        f"a bound of 128 Pauli strings, with {model['n_toffoli']:,} Toffoli gates and {model['n_rot']} rotations",
        f"Without it the shot has {round(without):,} T gates",
        f"It is {fold / hard:.2f} of the model's figure",
        f"T gates, {fold / hard:.2f} of the model's figure",
        f"{registers['sys']} mode qubits, {registers['enum']} index qubits, {registers['pool']} workspace qubits, "
        f"{registers['fou']} qubits for the phase-gradient state, one test qubit and five",
        "The shot is under the reference count of 100,000 T gates only if")
    assert registers["test"] == 1 and registers["addr"] == 5 and sum(registers.values()) == 106
    assert fold < counts["largest_d_under_reference_count"]["reference_count"] == 100000 < I.circuit_fold(HE4, "unitary")
    assert "4.7e-13" in source_readme(HE4)
    has(HE4, "to a deviation of 4.7e-13 or less")


def test_he4_depth_tie_and_minimality():
    from estimates.common import FACTORY_BASELINE, REACTION_TIME_S
    counts = json.loads((I.REPO / HE4.counts_json).read_text())
    depth = counts["circuit"]["D600_measured"]["t_depth"]
    model = counts["model"]["by_d"]["600"]["gamma128"]["t_depth"]
    reported = I.reported_figures(HE4)["runtime_seconds"]["value"]
    per_layer = I.circuit_fold(HE4) / depth
    assert per_layer < FACTORY_BASELINE == 10 and REACTION_TIME_S == 1e-5
    floor = f"{depth * REACTION_TIME_S:.3f}"
    readme = source_readme(HE4)
    assert floor == "0.129" and f"the shot would take {floor} s against {reported:.3f} s" in readme
    has(HE4,
        f"The circuit has a T depth of {round(depth):,} layers, where the model's compiled value is {round(model['compiled']):,}",
        f"For the circuit that is {floor} s, above the reported {reported:.3f} s",
        f"A wall time of {reported:.3f} s from the T count at one T gate per microsecond. "
        f"The model's compiled T depth at D = 600 is {round(model['compiled']):,} layers",
        f"a longest path of {round(depth):,} layers, {depth / model['compiled']:.2f} times the model's compiled value "
        f"and {depth / model['ladder']:.2f} of its ladder value of {round(model['ladder']):,}",
        f"It has {per_layer:.1f} T gates per layer, below the ten that ten factories supply",
        f"then gives {floor} s for the circuit's shot against the reported {reported:.3f} s",
        f"the T depth of the circuit would give {floor} s by the model's own floor",
        f"The circuit's T depth is {round(depth):,} layers against the model's compiled {round(model['compiled']):,}",
        f"would give {floor} s per shot")
    # the tie of the truncation and the rotations near a multiple of pi/4, from the README beside the circuit
    assert "24 tied at positions 590 to 613, of which 11 are kept at D = 600" in readme
    assert "14 of the 48 rz lie within eps_rot" in readme and "227 T in all" in readme
    assert "Minimality. The counts are upper bounds for these constructions." in readme
    has(HE4, "a group of 24 configurations of equal amplitude, of which 11 are kept",
        "Of the 48 rotations, 14 lie within the synthesis tolerance of a multiple of π/4",
        "227 T gates in all", "The counts are upper bounds for these constructions, and nothing was minimized")


def test_he4_tools():
    share = results(HE4, "qdk-2026-12")["logical"]["measurement_count"] / qdk_logical_steps(HE4)
    assert 0.22 < share < 0.28
    has(HE4, "about a quarter of its logical steps", "about a quarter of the steps of this circuit")
    counts = scenario(HE4, "qlx-2026-12", "qlx-surface-ten-factories")["tool_counts"]
    made, placed = counts["magic_state_count"], counts["as_shipped_scheduled_state_injections"]
    assert made == counts["scheduled_state_injections"] == counts["scheduled_state_productions"]
    has(HE4, f"leaves {made - placed} of the {made:,} state injections of this circuit without a task",
        "With the correction every injection has a task")
    unitary = round(I.circuit_fold(HE4, "unitary"))
    row = scenario(HE4, "tour-de-gross-2026-12", "bicycle-two-gross-p1e3")
    injections = row["tool_counts"]["t_injections"]
    has(HE4, f"{injections:,} T injections, {100 * (injections / unitary - 1):.1f} percent more",
        f"about {row['t_states_per_rotation']} T gates on each of the {I.circuit_counts(HE4)['rotations']} rotations")
    d13 = scenario(HE4, "pbc-2026-12", "pbc-f10-p10-d13")["tool_counts"]
    f30 = scenario(HE4, "pbc-2026-12", "pbc-f30-p10-d13")["tool_counts"]
    change = 100 * abs(1 - f30["makespan_cycles"] / d13["makespan_cycles"])
    has(HE4, f"{d13['t_like']:,} T-like rotations after the tool's lowering, {d13['t_like'] / unitary:.2f} of that fold",
        f"T-like rotations, {d13['t_like'] / unitary:.2f} of the source's fold of the same file",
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
             f"{pbc_serial_hours(HE4):.1f} hours",
        f"compiled {WORDS[stages['workers']]} pieces at a time and took",
        f"that run add up to {pbc_serial_hours(HE4):.1f} hours, which is the serial time on one machine. The sum is from")


def test_he4_qlx_notes():
    """With every task scheduled, what is left for this circuit is the wait for a measured outcome."""
    synthesis = scenario(HE4, "qlx-2026-12", "qlx-surface-ten-factories")["synthesis"]
    pieces = int(re.search(r"scheduled in (\d+) consecutive pieces", synthesis).group(1))
    has(HE4, "One effect of the tool works the other way for this circuit. The schedule does not wait for a measured outcome",
        "The run time of this record is thus not an upper bound for a machine that must wait",
        f"This circuit is scheduled in {WORDS[pieces]} consecutive pieces")
    assert "side run" not in sentences(HE4) and "paired by type" not in sentences(HE4)
    # the two notes of common.yaml that call the run time an upper bound are replaced in this record
    record = (R.CLAIMS / HE4.slug / "estimates" / "reproduction-qlx-2026-12.yaml").read_text(encoding="utf-8")
    flat = re.sub(r"\s+", " ", record)
    assert "The summed run time is an upper bound." not in flat
    assert "Its run time is thus an upper bound on a schedule that reorders commuting gates." not in flat


def test_he4_bicycle_clifford_load():
    """The bicycle result of Ch. 3 is outside the spread of the other six records, and says so."""
    own, others = bicycle_load(HE4), [bicycle_load(i) for i in OTHERS]
    top = {key: max(o[key] for o in others) for key in own}
    low = {key: min(o[key] for o in others) for key in own}
    assert len(others) == 6
    has(HE4,
        f"{own['in_module']:.0f} measurements inside a module, {own['automorphisms']:.0f} automorphisms and "
        f"{own['inter_module']:.1f} measurements between modules per T injection. The other six records of this set "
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
        "The presets of the tool shorten only the T injection at the lower rate",
        "was not traced in the compiled circuit", "was not traced.")


# ------------------------------------------------------------------ Ch. 8

def above_model(inst):
    return 100 * (I.circuit_fold(inst) / I.reported_figures(inst)["hard_operations"]["value"] - 1)


@pytest.mark.parametrize("inst", [B6, B8], ids=lambda i: i.slug)
def test_bubble_circuit_and_qdk(inst):
    counts = I.circuit_counts(inst)
    entry = I.manifest_entry(inst)
    changed = len(entry["full_circuits"]["exact"]["first_step_replace"])
    pieces = {B6.slug: 741, B8.slug: 781}[inst.slug]
    readme = source_readme(inst)
    assert f"{pieces} pieces for the 6^2 circuit" in readme or f"{pieces} for each 8^2 circuit" in readme
    assert "7.3e-15" in readme and "0.189" in readme
    has(inst, f"T gates, {above_model(inst):.2f} percent above the model",
        f"differs from the other steps in the angles of {changed} rotations",
        f"in {pieces} contiguous pieces that exhaust the gate list",
        "with errors at or below 7.3e-15", "an infidelity of 0.189", "30 percent too high")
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
        "The smallest such lattice, 3x3, has 36 qubits", "has an infidelity of 0.016",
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
    seen = SIDE["qlx"]["counts_of_the_stopped_circuits"][inst.slug]
    hours = SIDE["qlx"]["stopped_runs"]["seconds"][inst.slug] / 3600
    has(inst, f"With a ladder of {ladder(inst)} T gates on each of its {counts['rotations']:,} rotations and its "
              f"{counts['fixed_t']:,} T gates, the circuit needs {states:,} T states",
        "a failure of 3.5e-8",
        f"the factories alone give {states * per_state:.3f} against the budget of 0.01",
        f"so the factories give {states * per_state:.3f} against a budget of 0.01",
        f"The run stopped after about {hours:.1f} hours on one core",
        f"The run that stopped took about {hours:.1f} hours on one core of a 32-core",
        f"takes most of the {hours:.1f} hours and was not repeated",
        # the scheduling part of the corrected script, on a side: the same factory term, and thus the same stop
        f"gave a factory term of {SIDE['qlx']['corrected_script_up_to_the_stop'][inst.slug]['corrected']['p_factory']:.3f} "
        "for the whole circuit at the first listed distance, as shipped and corrected alike",
        "The run that stopped used the script before its correction of the qubits that QLX loses",
        "The directory holds the corrected script. It was not run on this circuit from start to stop",
        f"QLX counted {seen['num_qubits']} qubits, {seen['t_count']:,} T gates, {seen['rotation_count']:,} rotations, "
        f"{seen['ccz_count']:,} Toffoli gates and {seen['measurement_count']:,} measurements for the whole circuit",
        SIDE["qlx"]["stopped_runs"]["message"])


def test_bubble_6x6_qubits():
    readme = source_readme(B6)
    assert "the 6^2 circuit needs 145 and would use 180 with one ancilla per site" in readme
    has(B6, "The circuit needs 145 qubits and would use 180 with one ancilla per site",
        "The circuit needs 145 and would use 180 with one ancilla per site")


@pytest.mark.parametrize("inst", [B6, B8], ids=lambda i: i.slug)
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


@pytest.mark.parametrize("inst", [B6, B8], ids=lambda i: i.slug)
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
    assert off == -step_off and counts["pieces"] == steps * counts["pieces_per_step"] + 1
    assert counts["t_like"] == steps * counts["t_like_generic_step"] + counts["t_like_epilogue"]
    way = "above" if off > 0 else "below"
    has(inst, f"{counts['t_like']:,} T-like rotations after the tool's gridsynth step, {counts['t_like'] / unitary:.1f} times that fold",
        f"spends {per_rotation} T gates per rotation",
        f"compiles the generic step once, in {WORDS[counts['pieces_per_step']]} pieces, counts it {steps} times",
        f"It has {abs(step_off)} {'fewer' if step_off < 0 else 'more'} T-like rotations than the generic step, "
        f"so the compiled total is {abs(off)} {way} that of the whole circuit",
        f"T-like rotations, {abs(off)} {way} the whole circuit",
        f"The makespan is {d13['runtime_seconds'] / qdk:.1f} times the QDK's run time",
        f"The compiler schedules {counts['t_like'] / unitary:.1f} times the T gates of the source's fold",
        f"{100 * counts['batches_tier3'] / counts['batches']:.0f} percent are in the highest surgery tier",
        f"Thirty factories shorten the makespan by {100 * (1 - f30['runtime_seconds'] / d13['runtime_seconds']):.0f} percent",
        f"where the source's rule spends about {ladder(inst)}")
    stages = SIDE["pbc"]["stage_seconds"][inst.slug]
    has(inst, f"compiled {WORDS[stages['workers']]} pieces at a time. The stage times of that run add up to "
              f"{pbc_serial_hours(inst):.1f} hours",
        f"compiled {WORDS[stages['workers']]} pieces at a time and took",
        f"that run add up to {pbc_serial_hours(inst):.1f} hours, which is the serial time on one machine. The sum is from")


def test_family_row_states_no_wall_time():
    """The model has a shot time for its 2028 benchmark only. The 8x8 record says where its figure is from."""
    _, a, r = I.model_result(B8)
    assert "shot_s" in r.intermediates and not [k for k in r.intermediates if k.startswith("family_8x8") and "shot" in k]
    assert r.intermediates["shot_s"] == pytest.approx(I.reported_figures(B6)["runtime_seconds"]["value"], rel=1e-6)
    note = I.reported_figures(B8)["runtime_seconds"]["note"]
    assert "The model states no wall time for this family row" in note
    assert "family row" not in I.reported_figures(B6)["runtime_seconds"]["note"]
    has(B8, "The source states no physical model and no wall time for this row",
        "The source states no wall time for this family row")
    narrative = (R.CLAIMS / B8.slug / "narrative.md").read_text(encoding="utf-8")
    assert "Its only physical figure is a wall time" not in narrative
    for inst in I.INSTANCES:
        if inst is not B8:
            assert "Its only physical figure is a wall time" in (R.CLAIMS / inst.slug / "narrative.md").read_text(encoding="utf-8")


def test_information_cutoff_is_not_before_the_runs():
    """The cutoff of a record of Chs. 3 and 8 is the day of its last run. The four first records
    keep the cutoff of their first four reproductions. Their PBC runs are a week later, and their
    QLX runs with the corrected scheduler later still."""
    yaml = pytest.importorskip("yaml")
    for inst in I.INSTANCES:
        claim = yaml.safe_load((R.CLAIMS / inst.slug / "claim.yaml").read_text(encoding="utf-8"))
        cutoff = claim["review"]["information_cutoff"]
        assert cutoff == inst.information_cutoff
        runs = {run.parent.name: json.loads(run.read_text())["executed_at"][:10]
                for run in (R.CLAIMS / inst.slug / "reproductions").glob("*/run.json")}
        if I.has_unitary_variant(inst):
            assert max(runs.values()) <= cutoff == "2026-12-19", inst.slug
        else:
            assert cutoff == "2026-12-11" and sorted(rid for rid, day in runs.items() if day > cutoff) == ["pbc-2026-12", "qlx-2026-12"]


def test_bubble_cost_table():
    row = scenario(B6, "vendor-tables-2026-12", "walking-cat-q70-ch2")
    assert row["achieved_error"] > row["error_budget"] == 0.01 and row["logical_qubits"] == 204
    has(B6, f"A failure estimate of {row['achieved_error']:.3f}, which is {row['achieved_error'] / 0.01:.1f} times the budget of 0.01",
        f"reach the budget at 115,109 T gates, and this circuit has {round(I.circuit_fold(B6)):,}",
        "The machine holds 204 logical qubits and the circuit has 174")
    # 115,109 is the T count at which the script's failure sum reaches the budget. It is pinned
    # against the script in test_tables_host.py (LARGEST_T_COUNT_IN_BUDGET).
    assert not (R.CLAIMS / B8.slug / "reproductions" / "vendor-tables-2026-12" / "results.json").exists()
    has(B8, "286 qubits do not fit the 204 of 34xQ70 + 9xCH2",
        f"{round(I.circuit_fold(B8)):,} T gates under the source's fold, {I.circuit_fold(B8) / 115109:.1f} times the 115,109",
        f"is also {I.circuit_fold(B8) / 115109:.1f} times the 115,109 T gates")


# Checked against qac/side_runs.json, which was copied by hand from logs that are not in the
# repository:
#   3.5e-8, the failure QLX assigns one T state of its stock 15-to-1 factory at distance 15, from
#       a side run of the QLX reproduction on the last part of the 6x6 circuit.
#   0.031 and 0.033, the factory term of the two Ch. 8 circuits from the scheduling part of the
#       corrected QLX script, which is no reproduction and was run without the first part of the script.
#   0.058 and 0.063, the T injections of the bicycle runs at 2.1e-8 per injection, the preset
#       of the tool in its public source.
#   The hours of the runs that stopped, the serial sums of the PBC stage times and the depth
#       diagnostic of the QDK.
# Not checked here:
#   28 qubits, the largest statevector of a complete Ch. 8 circuit, and "30 percent", from
#       sections 4 and 10 of the README beside the circuit.
#   That the presets of the bicycle compiler shorten only the T injection at the lower error
#       rate is checked against qac/side_runs.json only, not against the source of the tool.
