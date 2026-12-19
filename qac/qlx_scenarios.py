"""Physical scenarios of the QLX reproduction, as data.

Each QLX reproduction directory gets a copy of this table as scenarios.json, and reproduce.py
(qac/reproduce_qlx.py) builds a surface-code QLX device from it. The scenario mirrors the
first one of the QDK reproduction (qac/scenarios.py) so that the two tools can be read side by
side: the same error rate, code cycle and failure budget. QLX does not choose the number of
factories, so the report's convention of about ten is imposed.

The second and third scenarios move the same surface-code compute region to a neutral-atom
array and replace the catalysed CCZ factories by tricycle-code blocks, whose checks are not
local in two dimensions. Their error rate, cycle and reaction time are those of Zhou et al.,
arXiv:2505.15907 (Table 1 and Sec. on the error model: p = 0.1%, 1 ms QEC cycle, 1 ms reaction
time, 1 us gates, 500 us measurement). The third adds erasure conversion as a raised threshold:
Wu et al., arXiv:2201.03540, find 4.15% for the surface code when 98% of the errors are
erasures, against 0.937% without.

Fields
    p_phys, cycle_time_ns, reaction_time_ns   device attributes that QLX's estimator reads
    gate_time_ns, measurement_time_ns         recorded for QAC's architecture block. QLX takes
                                              the code cycle and does not use them
    platform                                  label recorded in results.json
    compute_tiles_per_qubit                   surface-code tiles per logical qubit (data and routing)
    factories                                 CCZ and T factories together, split by the states each delivers
    ccz_factory                               Gidney-Fowler catalysed CCZ factory: distances d1 and d2,
                                              pipeline depth and tiles, as in QLX's reference device.
                                              Or kind "tricycle": the code and its published figures
    scaling                                   optional. kind "threshold": logical error per round
                                              A (p / p_threshold)^ceil(d/2). Absent: QLX's default,
                                              which is this form with A = 0.03 and a threshold of 1%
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

# Which file of a circuit with a measured and a unitary variant this reproduction is given
# (qac/instances.py, qac/stage.py): "measured", the record's circuit, or "unitary" for a tool
# that cannot take mid-circuit measurement with feed-forward. QLX takes it: a `@qlx.logical`
# kernel holds a non-destructive measurement (`mpp`) and a block on its outcome (`m.if_`),
# and Tier 0, the lowering and the Tier 3 scheduler all accept it (see qac/reproduce_qlx.py).
CIRCUIT_VARIANT = "measured"

# The container the reproduction runs in. NVIDIA's package: the image is not in this
# repository. The tag names a locally loaded alpha image and the id pins its content.
IMAGE = "cudaq-qlx-alpha:latest"
IMAGE_ID = "sha256:8e545a9292d41cb23e147dbb4bae0384d11dc4937fda917a258922776e6126bc"
# A machine without docker runs the files of the image outside the container (qac/bin/qlx-python).
# IMAGE_FILES_SHA256 pins them: the sha256 of the sorted `sha256sum` lines of every file under
# /opt/qlx/python in the image, without __pycache__. results.json then records IMAGE_OUTSIDE as
# the image name. The Python is then that machine's 3.10 and not the image's.
IMAGE_FILES_SHA256 = "41f5f4d42bc0517d476ea02d11f0c88209024307930d98bd1bb49288e8dd2097"
IMAGE_OUTSIDE = IMAGE + ", files copied out and run without the container"

_CCZ = {"d1": 15, "d2": 27, "pipeline_depth": 4, "tiles": 8}
_T = {"distance": 15}

# The [[84,6,(12,5)]] tricycle code of Menon et al., arXiv:2508.10714. Table 1: block length,
# logical qubits, distances and a transversal CCZ circuit of depth 8. Table 2: the group
# Z_2 x Z_2 x Z_7 and the polynomials a = y + z + xz + xyz^2, b = z^3 + xz^4, c = y + yz^4,
# written below as exponent triples. Sec. 2.2: at least two disjoint CCZ gates per block.
# Sec. 2.4: with full error detection about 8.5% of the samples are kept, at a logical error
# rate below 7e-14 per round and per logical qubit. That figure does not include the error of
# the CCZ circuit itself. Appendix G: single-shot error correction decoded in windows of three
# rounds. The paper simulates two-qubit depolarizing noise, and the scenario is tied to p = 1e-3.
_TRICYCLE_84_6 = {
    "kind": "tricycle",
    "name": "84-6",
    "n": 84, "k": 6, "distance_x": 12, "distance_z": 5,
    "group_orders": [2, 2, 7],
    "polynomials": {
        "a": [[0, 1, 0], [0, 0, 1], [1, 0, 1], [1, 1, 2]],
        "b": [[0, 0, 3], [1, 0, 4]],
        "c": [[0, 1, 0], [0, 1, 4]],
    },
    "states_per_block": 2,
    "ccz_circuit_depth": 8,
    "window_rounds": 3,
    "acceptance": 0.085,
    "error_per_round_per_logical": 7e-14,
    "valid_at_p_phys": 1e-3,
}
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

_ATOMS = {
    **SCENARIOS[0],
    "platform": "neutral atoms, one millisecond code cycle",
    "gate_time_ns": 1_000,
    "measurement_time_ns": 500_000,
    "cycle_time_ns": 1_000_000,
    "reaction_time_ns": 1_000_000,
    "ccz_factory": _TRICYCLE_84_6,
}
SCENARIOS += (
    {**_ATOMS, "id": "qlx-atoms-tricycle-ccz"},
    {**_ATOMS, "id": "qlx-atoms-erasure-tricycle-ccz",
     "platform": "neutral atoms with erasure conversion, one millisecond code cycle",
     "scaling": {"kind": "threshold", "A": 0.03, "p_threshold": 0.0415}},
)

IDS = tuple(s["id"] for s in SCENARIOS)
assert HEADLINE in IDS and len(set(IDS)) == len(IDS)
