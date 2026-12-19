"""Schedule regimes of the Pauli-based-computation reproduction, as data.

Each reproduction directory gets a copy of this table as scenarios.json, and reproduce.py
(qac/reproduce_pbc.py) runs the open compiler of Anand et al., arXiv:2612.14103, on the circuit
once and schedules the result once per regime. The compiler turns a Clifford+T circuit into
Pauli product measurements for a QLDPC memory with generalized code surgery and schedules them
against a periodic supply of magic states.

What comes from where
    factories, period    the supply model of the tool: F factories deliver F magic states
                         every p error-correction (EC) cycles. (10, 10) is the source's
                         rate at one cycle per microsecond and (30, 10) three times that.
                         (10, 50), (10, 100) and (4, 100) are regimes of the paper's benchmarks
    distance             the parameter d of the tool's surgery cost model. A batch of
                         commuting measurements takes 1, 1, 2 or 4 times d EC cycles by its
                         surgery tier. d = 8 is one of the paper's two values. d = 13 is near
                         the distances of 13 to 15 that the QDK selects for the circuits of
                         Chs. 2 to 5 and 7. For the two circuits of Ch. 8 the QDK selects 19
                         and 17 in its first scenario, and their records say so
    cycle_ns             OUR ASSUMPTION. The tool counts EC cycles and gives no duration. We take
                         one cycle per microsecond, as in the other reproductions

The tool's Stage 6 (canonicalization of the code-surgery space) is not run, so no scenario
reports physical qubits, a code or a failure probability. A scenario is a logical schedule:
T-like measurements, their depth, and the makespan in EC cycles.
"""

from __future__ import annotations

HEADLINE = "pbc-f10-p10-d13"
REPRODUCTION_ID = "pbc-2026-12"

# Which file of a circuit with a measured and a unitary variant this reproduction is given
# (qac/instances.py, qac/stage.py): "measured", the record's circuit, or "unitary" for a tool
# that cannot take mid-circuit measurement with feed-forward. The compiler takes a unitary
# circuit, and reproduce_pbc.py drops even the final readout. Checked at the pinned commit: its
# lowering rejects a circuit with a classically controlled gate
# (qasmbench_tools/grid_trans.py, load_and_validate_unitary_qasm).
CIRCUIT_VARIANT = "unitary"

# The tool. Run from its public source at this commit; the source is not in this repository.
COMPILER_URL = "https://github.com/panand2257/ionq-qldpc-compiler"
COMPILER_COMMIT = "b88d53ff0a264fb4a90957c96b184c0d88f924bc"
COMPILER_PAPER = "https://arxiv.org/abs/2612.14103"

# Pipeline settings, mirrored in reproduce_pbc.py.
GRIDSYNTH_BUDGET = 0.1       # the tool's default total synthesis budget, worst-case mode
SEED = 42                    # transpiler seed of the paper's benchmarks
CANDIDATES = 1               # Kahn candidates K
MAX_WHOLE_T = 70_000         # above this T-like count after lowering the circuit is cut
PIECE_T = 21_000             # target T-like count of an equal-T piece
CYCLE_NS = 1000              # our assumption, see above

REGIMES = ((10, 10), (10, 50), (10, 100), (4, 100), (30, 10))
DISTANCES = (8, 13)


def _scenario(factories: int, period: int, distance: int) -> dict:
    return {
        "id": f"pbc-f{factories}-p{period}-d{distance}",
        "label": f"{factories} factories, one batch every {period} cycles, d = {distance}",
        "factories": factories,
        "period_cycles": period,
        "distance": distance,
        "cycle_ns": CYCLE_NS,
    }


SCENARIOS = tuple(_scenario(f, p, d) for f, p in REGIMES for d in DISTANCES)
IDS = [s["id"] for s in SCENARIOS]
assert HEADLINE in IDS and len(set(IDS)) == len(IDS)
