"""The scenario table: QAC's ids and FeMoCo's inputs for the first two, and the source's convention."""

import re

from estimates import common
from qac import scenarios as S

ID = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")      # QAC's scenario_id pattern
FIELDS = {"id", "architecture", "code_cycle_override_ns", "factory", "ccx_magic_states", "max_error",
          "select", "max_t_factories", "slow_down_factors"}
GATE_BASED = {"error_rate", "gate_time_ns", "measurement_time_ns"}
ARCHITECTURE = {
    "gate_based": GATE_BASED,
    "neutral_atom": GATE_BASED | {"model", "one_qubit_error", "one_qubit_time_ns", "measurement_error",
                                  "handoff_time_ns", "atom_spacing_um", "data_qubit_spacing_um",
                                  "max_velocity_m_per_s", "max_acceleration_m_per_s2"},
    "majorana": GATE_BASED | {"model", "t_error_rate"},
}


def by_id(sid):
    return next(s for s in S.SCENARIOS if s["id"] == sid)


def test_table_shape():
    assert S.IDS[0] == S.HEADLINE == "litinski19-t-factories"
    for s in S.SCENARIOS:
        assert set(s) - {"code"} == FIELDS and ID.match(s["id"])
        assert s["factory"] in ("litinski19", "gsj24_ccx", "round_based", "cultivation")
        assert s["select"] in ("fewest_qubits", "fastest")
        assert s["slow_down_factors"][0] == 1.0 and 0 < s["max_error"] < 1
        assert set(s["architecture"]) == ARCHITECTURE[s["architecture"].get("model", "gate_based")]
        assert s.get("code", "surface") in ("surface", "surface_low_move", "three_aux")


def test_first_two_are_the_femoco_scenarios():
    """claims/femoco-low-2025/reproductions/qdk-sossa-2026-11 of QAC: ARCHITECTURE_PARAMS, the
    1 us cycle and ERROR_BUDGET of its notebook. The distance is not imposed here."""
    for sid, factory, ccx in (("litinski19-t-factories", "litinski19", False), ("gsj24-ccx-factories", "gsj24_ccx", True)):
        s = by_id(sid)
        assert s["architecture"] == {"error_rate": 1e-3, "gate_time_ns": 100, "measurement_time_ns": 500}
        assert s["code_cycle_override_ns"] == 1000 and s["max_error"] == 0.01
        assert (s["factory"], s["ccx_magic_states"]) == (factory, ccx)
        assert s["select"] == "fewest_qubits" and s["max_t_factories"] is None and s["slow_down_factors"] == [1.0]


def test_source_convention_scenario():
    s = by_id("fnal-ten-factories")
    assert s["max_t_factories"] == common.FACTORY_BASELINE == 10
    assert s["max_error"] == S.FNAL_FAULTS_PER_SHOT + common.EPS_SYN == 0.11
    assert s["select"] == "fastest" and len(s["slow_down_factors"]) > 1


def test_variants_differ_from_the_headline_in_one_input():
    head = by_id(S.HEADLINE)
    low = by_id("litinski19-t-factories-p1e4")
    assert low["architecture"]["error_rate"] == 1e-4
    assert {k: v for k, v in low.items() if k not in ("id", "architecture")} == \
           {k: v for k, v in head.items() if k not in ("id", "architecture")}
    slow = by_id("slow-clock-p1e3")
    assert slow["architecture"] == {"error_rate": 1e-3, "gate_time_ns": 100_000, "measurement_time_ns": 100_000}
    assert slow["code_cycle_override_ns"] is None


def test_hardware_scenarios_keep_the_headline_budget_and_selection():
    """The scenarios after the first five change the hardware model, the code or the factory.
    Each keeps the failure budget and the selection rule of the headline scenario."""
    head = by_id(S.HEADLINE)
    later = S.SCENARIOS[5:]
    assert [s["id"] for s in later] == ["cultivation-t-states", "neutral-atom-low-move", "majorana-three-aux-p1e5",
                                        "slow-clock-p1e4"]
    for s in later:
        for key in ("ccx_magic_states", "max_error", "select", "max_t_factories", "slow_down_factors"):
            assert s[key] == head[key], (s["id"], key)
    cultivation = by_id("cultivation-t-states")
    assert {k: v for k, v in cultivation.items() if k not in ("id", "factory")} == \
           {k: v for k, v in head.items() if k not in ("id", "factory")}
    assert by_id("neutral-atom-low-move")["code"] == "surface_low_move"
    majorana = by_id("majorana-three-aux-p1e5")
    assert majorana["code"] == "three_aux" and majorana["architecture"]["error_rate"] == 1e-5
    slow, slower = by_id("slow-clock-p1e3"), by_id("slow-clock-p1e4")
    assert slower["architecture"] == {**slow["architecture"], "error_rate": 1e-4}
    assert {k: v for k, v in slower.items() if k not in ("id", "architecture")} == \
           {k: v for k, v in slow.items() if k not in ("id", "architecture")}
