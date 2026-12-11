"""Cost tables of published architectures, as data.

Each reproduction directory gets a copy of this table as scenarios.json, and reproduce.py
(qac/reproduce_tables.py) applies it to the gate counts of the circuit. No estimator is run:
these architectures are published as papers with tables, and we found no public tool that takes
a circuit. A row of this kind is weaker than a tool run and is labelled as a cost table
wherever it appears.

Walking cat (trapped ions)
    Tripier et al., "Fault-Tolerant Quantum Computing with Trapped Ions: The Walking Cat
    Architecture", arXiv:2604.19481v1. Ions on a two-dimensional grid, qubits moved between
    zones, blocks of the bicycle-type code Q70 [[70,6,9]] and factories of T-type states (CH2).
    All numbers are for p = 1e-4, p_leak = 1e-5, p_loss = 1e-7 and 200 us per parallel
    operation cycle (Sec. IV.5). The paper gives nothing of this kind at p = 1e-3.

    From the paper
        configuration, logical_qubits, qubits   Table 1 and Table 5, the row 34xQ70 + 9xCH2.
                                                The parts sum to 13,264 physical qubits
        sec_poc                                 Table 11: a syndrome extraction cycle (SEC) of
                                                Q70 takes 27.70 operation cycles
        memory_error_per_sec                    Table 12: Q70 with loss and leakage, per block
        factory_block_error_per_sec             Table 12: Q54, the code of the CH2 factory
        pair_error                              Table 19: error estimate of a CH2 output pair
        measurement_error                       Sec. XV.1: logical measurements are run to 1e-10
        measurements_per_t                      Sec. VIII.5: two inter-block measurements per T gate
        calibration                             Table 29: the paper's compiled circuit for
                                                40-bit factoring on this machine, T gates and SEC
    Added by us
        Applying the SEC per T gate of that compiled circuit to our circuits. Ours are not
        arithmetic circuits, and nothing was compiled.
        The number of T gates: the source's fold of the circuit (seven per Toffoli, the
        repeat-until-success rule per rotation).
        The whole failure estimate. The paper states none for an algorithm. We add one term
        per pair of T gates, one per SEC and block, and one per logical measurement.

Not included: the lifted-product architecture of Cain et al., arXiv:2603.28627 (neutral atoms).
That paper covers circuits of Clifford and Toffoli gates. For T gates it offers cultivated
states at an error near 1e-6 and nothing below, which is too high for three of our four
circuits, and it has no rule for rotations.
"""

from __future__ import annotations

from .scenarios import QAC_BUDGET

HEADLINE = "walking-cat-q70-ch2"
REPRODUCTION_ID = "vendor-tables-2026-12"

_POC_NS = 200_000

SCENARIOS = (
    {
        "id": "walking-cat-q70-ch2",
        "label": "Trapped ions, walking cat architecture",
        "model": "walking_cat",
        "sources": ["https://arxiv.org/abs/2604.19481v1"],
        "platform": "trapped ions on a two-dimensional grid with moving qubits",
        "p_phys": 1e-4,
        "poc_ns": _POC_NS,
        "gate_time_ns": _POC_NS,
        "measurement_time_ns": _POC_NS,
        "configuration": "34xQ70 + 9xCH2",
        "logical_qubits": 204,
        "memory_blocks": 34,
        "factories": 9,
        "qubits": {"memory": 7480, "magic": 1557, "cat": 2196, "bell": 180, "reservoir": 200,
                   "cat_transport": 1516, "bell_transport": 135},
        "code_family": "bivariate_bicycle",
        "code_parameters": "Q70 [[70,6,9]]",
        "distance": 9,
        "sec_poc": 27.70,
        "memory_error_per_sec": 9.71e-11,
        "factory_block_error_per_sec": 3.03e-10,
        "pair_error": 7.2e-8,
        "measurement_error": 1e-10,
        "measurements_per_t": 2,
        "calibration": {"circuit": "40-bit factoring", "t_gates": 4_132_048, "sec": 34_733_136},
        "added": ["time per T gate of the paper's compiled circuit applied to this circuit",
                  "T gates from the source's fold", "failure estimate"],
        "max_error": QAC_BUDGET,
    },
)
IDS = [s["id"] for s in SCENARIOS]
assert HEADLINE in IDS and len(set(IDS)) == len(IDS)
