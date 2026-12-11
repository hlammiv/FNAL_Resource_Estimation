"""The scenario table: QAC's ids and FeMoCo's inputs for the first two, and the source's convention."""

import re

from estimates import common
from qac import scenarios as S

ID = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")      # QAC's scenario_id pattern
FIELDS = {"id", "architecture", "code_cycle_override_ns", "factory", "ccx_magic_states", "max_error",
          "select", "max_t_factories", "slow_down_factors"}


def by_id(sid):
    return next(s for s in S.SCENARIOS if s["id"] == sid)


def test_table_shape():
    assert S.IDS[0] == S.HEADLINE == "litinski19-t-factories"
    for s in S.SCENARIOS:
        assert set(s) == FIELDS and ID.match(s["id"])
        assert s["factory"] in ("litinski19", "gsj24_ccx") and s["select"] in ("fewest_qubits", "fastest")
        assert s["slow_down_factors"][0] == 1.0 and 0 < s["max_error"] < 1
        assert set(s["architecture"]) == {"error_rate", "gate_time_ns", "measurement_time_ns"}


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
