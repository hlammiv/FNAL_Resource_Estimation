"""Physical scenarios of the QDK reproduction, as data.

Each reproduction directory gets a copy of this table as scenarios.json, and reproduce.py
(qac/reproduce_qdk.py) builds the QDK resource-estimator objects from it. The first two are
the scenarios of QAC's FeMoCo record (claims/femoco-low-2025, reproduction qdk-sossa-2026-11)
with one change: QAC imposed the paper's code distance, and here the estimator selects it,
because the report states no distance.

The scenarios after the first five change the hardware model, the code or the factory, one at a
time where the estimator allows it. Each uses a model that ships with qdk.qre and the parameter
values written here, so that no number depends on a default that a later release could change.

Fields
    architecture            the qubit model, times in ns. "model" (default "gate_based") is one of
                            "gate_based":   GateBased(error_rate, gate_time, measurement_time)
                            "neutral_atom": NeutralAtom(rydberg_error, rydberg_time, one_qubit_error,
                                            one_qubit_time, measurement_error, measurement_time,
                                            and the transport values listed in the entry)
                            "majorana":     Majorana(error_rate, time)
    code                    "surface" (default): SurfaceCode
                            "surface_low_move":  SurfaceCodeLowMove, one mobile ancilla per plaquette
                            "three_aux":         ThreeAux, the pairwise-measurement surface code
    code_cycle_override_ns  SurfaceCode(code_cycle_override=...); None lets the gate times set the cycle
    factory                 "litinski19":  Litinski19Factory
                            "gsj24_ccx":   RoundBasedFactory feeding GSJ24CCXFactory
                            "round_based": RoundBasedFactory on the scenario's own code
                            "cultivation": GSJ24Factory, magic state cultivation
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

# Which file of a circuit with a measured and a unitary variant this reproduction is given
# (qac/instances.py, qac/stage.py): "measured", the record's circuit, or "unitary" for a tool
# that cannot take mid-circuit measurement with feed-forward. The QDK (qdk 1.33.1) reads the
# three measured benchmark files as they are, with both forms of the conditioned gates and
# `cy`. It counts every measurement and hands the count to the estimator, where a measurement
# is one logical step. Its counts equal those of qac/logical.py with one exception: on the two
# Ch. 8 files its rotation depth is lower, because its layering does not make a conditioned
# gate wait for the measured bit (qac/tests/test_records.py).
CIRCUIT_VARIANT = "measured"

# The report's failure convention (estimates/common.py, main-overview): 0.1 expected logical
# faults per shot plus a synthesis error of 1e-2 per shot.
FNAL_FAULTS_PER_SHOT = 0.1
FNAL_BUDGET = FNAL_FAULTS_PER_SHOT + 0.01
QAC_BUDGET = 0.01

_SC_E3 = {"error_rate": 1e-3, "gate_time_ns": 100, "measurement_time_ns": 500}
_FEWEST = {"ccx_magic_states": False, "max_error": QAC_BUDGET, "select": "fewest_qubits",
           "max_t_factories": None, "slow_down_factors": [1.0]}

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
    {
        # The headline scenario with T states grown by magic state cultivation
        # (Gidney, Shutty and Jones, arXiv:2409.17595) in place of distillation.
        "id": "cultivation-t-states",
        "architecture": _SC_E3,
        "code_cycle_override_ns": 1000,
        "factory": "cultivation",
        **_FEWEST,
    },
    {
        # A reconfigurable neutral-atom array. The values are those of qdk.qre's NeutralAtom
        # model at qdk 1.33.1, which its documentation calls optimistic representative values
        # and not those of a specific machine. The code is the rotated surface code with one
        # mobile ancilla per plaquette, and atom transport sets the code cycle.
        "id": "neutral-atom-low-move",
        "architecture": {
            "model": "neutral_atom",
            "error_rate": 1e-3, "gate_time_ns": 500, "measurement_time_ns": 10_000,
            "one_qubit_error": 1e-4, "one_qubit_time_ns": 1000, "measurement_error": 1e-4,
            "handoff_time_ns": 0, "atom_spacing_um": 3.0, "data_qubit_spacing_um": 12.0,
            "max_velocity_m_per_s": 0.25, "max_acceleration_m_per_s2": 5000.0,
        },
        "code": "surface_low_move",
        "code_cycle_override_ns": None,
        "factory": "litinski19",
        **_FEWEST,
    },
    {
        # Majorana qubits with measurement-only Clifford operations at error 1e-5 and a physical
        # T gate at error 1.5e-2 (the middle case of qdk.qre's Majorana model), on the
        # pairwise-measurement surface code of Grans-Samuelsson et al., arXiv:2310.12981.
        "id": "majorana-three-aux-p1e5",
        "architecture": {"model": "majorana", "error_rate": 1e-5, "t_error_rate": 0.015,
                         "gate_time_ns": 1000, "measurement_time_ns": 1000},
        "code": "three_aux",
        "code_cycle_override_ns": None,
        "factory": "round_based",
        **_FEWEST,
    },
    {
        # The slow clock at a tenfold lower error rate: the optimistic microsecond gate-based
        # qubit of Beverland et al., arXiv:2211.07629, which that paper relates to trapped ions.
        "id": "slow-clock-p1e4",
        "architecture": {"error_rate": 1e-4, "gate_time_ns": 100_000, "measurement_time_ns": 100_000},
        "code_cycle_override_ns": None,
        "factory": "litinski19",
        **_FEWEST,
    },
)

IDS = tuple(s["id"] for s in SCENARIOS)
assert HEADLINE in IDS and len(set(IDS)) == len(IDS)
