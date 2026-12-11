"""Physical scenarios of the QDK reproduction, as data.

Each reproduction directory gets a copy of this table as scenarios.json, and reproduce.py
(qac/reproduce_qdk.py) builds the QDK resource-estimator objects from it. The first two are
the scenarios of QAC's FeMoCo record (claims/femoco-low-2025, reproduction qdk-sossa-2026-11)
with one change: QAC imposed the paper's code distance, and here the estimator selects it,
because the report states no distance.

Fields
    architecture            qdk.qre.models.GateBased(error_rate, gate_time, measurement_time), times in ns
    code_cycle_override_ns  SurfaceCode(code_cycle_override=...); None lets the gate times set the cycle
    factory                 "litinski19": Litinski19Factory
                            "gsj24_ccx":  RoundBasedFactory feeding GSJ24CCXFactory
    ccx_magic_states        PSSPC(ccx_magic_states=...)
    max_error               total failure budget of one shot handed to qdk.qre.estimate
    select                  which point of the returned frontier is recorded:
                            "fewest_qubits", or "fastest" among the points that pass `max_t_factories`
    max_t_factories         upper limit on the number of T factories, or None
    slow_down_factors       LatticeSurgery(slow_down_factor=...) values that are tried. The estimator
                            sizes the factories to the circuit's depth and does not stretch a
                            circuit to fit fewer factories, so a factory limit needs this sweep
"""

from __future__ import annotations

HEADLINE = "litinski19-t-factories"

# The report's failure convention (estimates/common.py, main-overview): 0.1 expected logical
# faults per shot plus a synthesis error of 1e-2 per shot.
FNAL_FAULTS_PER_SHOT = 0.1
FNAL_BUDGET = FNAL_FAULTS_PER_SHOT + 0.01
QAC_BUDGET = 0.01

_SC_E3 = {"error_rate": 1e-3, "gate_time_ns": 100, "measurement_time_ns": 500}

SCENARIOS: tuple[dict, ...] = (
    {
        "id": "litinski19-t-factories",
        "architecture": _SC_E3,
        "code_cycle_override_ns": 1000,
        "factory": "litinski19",
        "ccx_magic_states": False,
        "max_error": QAC_BUDGET,
        "select": "fewest_qubits",
        "max_t_factories": None,
        "slow_down_factors": [1.0],
    },
    {
        "id": "gsj24-ccx-factories",
        "architecture": _SC_E3,
        "code_cycle_override_ns": 1000,
        "factory": "gsj24_ccx",
        "ccx_magic_states": True,
        "max_error": QAC_BUDGET,
        "select": "fewest_qubits",
        "max_t_factories": None,
        "slow_down_factors": [1.0],
    },
    {
        "id": "litinski19-t-factories-p1e4",
        "architecture": {**_SC_E3, "error_rate": 1e-4},
        "code_cycle_override_ns": 1000,
        "factory": "litinski19",
        "ccx_magic_states": False,
        "max_error": QAC_BUDGET,
        "select": "fewest_qubits",
        "max_t_factories": None,
        "slow_down_factors": [1.0],
    },
    {
        # The microsecond gate-based qubit of Beverland et al., arXiv:2211.07629: 100 us gates
        # and measurements at error 1e-3. The cycle follows from the gate times (600 us).
        "id": "slow-clock-p1e3",
        "architecture": {"error_rate": 1e-3, "gate_time_ns": 100_000, "measurement_time_ns": 100_000},
        "code_cycle_override_ns": None,
        "factory": "litinski19",
        "ccx_magic_states": False,
        "max_error": QAC_BUDGET,
        "select": "fewest_qubits",
        "max_t_factories": None,
        "slow_down_factors": [1.0],
    },
    {
        # The report's convention: about ten factories and its own failure budget.
        "id": "fnal-ten-factories",
        "architecture": _SC_E3,
        "code_cycle_override_ns": 1000,
        "factory": "litinski19",
        "ccx_magic_states": False,
        "max_error": FNAL_BUDGET,
        "select": "fastest",
        "max_t_factories": 10,
        "slow_down_factors": [1.0, 2.0, 4.0, 8.0, 16.0],
    },
)

IDS = tuple(s["id"] for s in SCENARIOS)
assert HEADLINE in IDS and len(set(IDS)) == len(IDS)
