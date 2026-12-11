"""Physical scenarios of the QLX reproduction, as data.

Each QLX reproduction directory gets a copy of this table as scenarios.json, and reproduce.py
(qac/reproduce_qlx.py) builds a surface-code QLX device from it. The scenario mirrors the
first one of the QDK reproduction (qac/scenarios.py) so that the two tools can be read side by
side: the same error rate, code cycle and failure budget. QLX does not choose the number of
factories, so the report's convention of about ten is imposed.

There is no slow-clock scenario. A QLX schedule is a number of code cycles, so the run time at
another cycle time is that number times the cycle, with the same qubits and distance.

Fields
    p_phys, cycle_time_ns, reaction_time_ns   device attributes that QLX's estimator reads
    gate_time_ns, measurement_time_ns         recorded for QAC's architecture block. QLX takes
                                              the code cycle and does not use them
    platform                                  label recorded in results.json
    compute_tiles_per_qubit                   surface-code tiles per logical qubit (data and routing)
    factories                                 CCZ and T factories together, split by the states each delivers
    ccz_factory                               Gidney-Fowler catalysed CCZ factory: distances d1 and d2,
                                              pipeline depth and tiles, as in QLX's reference device
    t_factory                                 QLX's stock 15-to-1 spec at this surface-code distance
    max_error                                 failure budget of one shot (gadgets, idling, factories, transfers).
                                              The synthesis error enters through the length of the T ladders
    distances                                 compute distances considered. The smallest that meets the budget is recorded
    max_tasks_per_piece                       size at which a circuit is cut for QLX's scheduler, which
                                              truncates at 100,000 tasks
"""

from __future__ import annotations

from .scenarios import QAC_BUDGET
from estimates.common import FACTORY_BASELINE, REACTION_TIME_S

HEADLINE = "qlx-surface-ten-factories"
REPRODUCTION_ID = "qlx-2026-12"

# The container the reproduction runs in. NVIDIA's package: the image is not in this
# repository. The tag names a locally loaded alpha image and the id pins its content.
IMAGE = "cudaq-qlx-alpha:latest"
IMAGE_ID = "sha256:8e545a9292d41cb23e147dbb4bae0384d11dc4937fda917a258922776e6126bc"

_CCZ = {"d1": 15, "d2": 27, "pipeline_depth": 4, "tiles": 8}
_T = {"distance": 15}
_DISTANCES = [7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31]

SCENARIOS: tuple[dict, ...] = (
    {
        "id": "qlx-surface-ten-factories",
        "platform": "gate-based, one microsecond code cycle",
        "p_phys": 1e-3,
        "gate_time_ns": 100,
        "measurement_time_ns": 500,
        "cycle_time_ns": 1000,
        "reaction_time_ns": round(REACTION_TIME_S * 1e9),
        "compute_tiles_per_qubit": 2,
        "factories": FACTORY_BASELINE,
        "ccz_factory": _CCZ,
        "t_factory": _T,
        "max_error": QAC_BUDGET,
        "distances": _DISTANCES,
        "max_tasks_per_piece": 30_000,
    },
)

IDS = tuple(s["id"] for s in SCENARIOS)
assert HEADLINE in IDS and len(set(IDS)) == len(IDS)
