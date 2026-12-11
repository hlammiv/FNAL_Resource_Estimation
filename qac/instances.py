"""The instances proposed to the QAC registry, and the figures the source reports for each.

Tier A only: the four 2028 benchmarks that have an explicit gate-level circuit under circuits/.
One record per circuit file. Every reported figure is read from the chapter model or from the
circuit's counts.json at build time, with a locator into this repository, so a record cannot
drift from the model.

Until the white paper is posted, the source of a record is this public repository at a pinned
commit (QAC's `source.type: repository`). `SOURCE` is the one switch to move to the preprint.
"""

from __future__ import annotations

import json
import math
from dataclasses import dataclass
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
REPO_URL = "https://github.com/hlammiv/FNAL_Resource_Estimation"

# The pinned QAC commit the records and the schema proposal are written against.
QAC_REPO_URL = "https://github.com/QuantumApplicationsCenter/qac-claims"
QAC_COMMIT = "62513b37223d786654421e74c0111d2f0daac301"

SOURCE = {
    "type": "repository",
    "title": "FNAL_Resource_Estimation: resource models and explicit circuits for the report "
             "A Program for Scientific Quantum Utility at Fermilab",
    "authors": ["Henry Lamm"],
    "author_list_complete": False,
    "year": 2026,
    "url": REPO_URL,
}


@dataclass(frozen=True)
class Instance:
    slug: str
    chapter: int
    qasm: str                     # repository-relative path of the circuit file
    qasm_sha256: str
    walk_steps: int
    walk_steps_meaning: str
    counts_json: str              # repository-relative path of the circuit's counts.json
    counts_path: tuple[str, ...]  # keys down to the block that holds this circuit's counts
    counts_keys: tuple[str, str, str]   # names of (Toffoli, rotation, fixed T) in that block
    hard_ops_end: int             # which end of the model's hard_ops band this circuit is (0 lo, 1 hi)
    eps_syn_key: str | None       # model intermediate holding the chapter's own eps_syn, if it departs
    precision: float              # target precision the chapter states for the observable
    precision_locator: str
    classical_status: str         # QAC enum
    parameters: dict              # instance parameters recorded in results.json inputs

    @property
    def qasm_path(self) -> Path:
        return REPO / self.qasm

    @property
    def model_name(self) -> str:
        from estimates import CHAPTERS
        return CHAPTERS[self.chapter]


INSTANCES: tuple[Instance, ...] = (
    Instance(
        slug="su2-bt-2p1d-transport-lamm-2026",
        chapter=5,
        qasm="circuits/ch05_bt_link_step/bt_4x4_full_benchmark_6steps.qasm",
        qasm_sha256="48b3e9bbd296f2e5c8f196f4a2cbbb6b3b54b12aa62d6f37acab4653488aef4e",
        walk_steps=6,
        walk_steps_meaning="Trotter steps",
        counts_json="circuits/ch05_bt_link_step/counts.json",
        counts_path=("circuit", "full"),
        counts_keys=("n_toffoli", "n_rot", "n_t_fixed"),
        hard_ops_end=1,
        eps_syn_key=None,
        precision=0.1,
        precision_locator="estimates/ch05_qgp_transport.py, Assumptions.trotter_eps",
        classical_status="unknown",
        parameters={"gauge_group": "binary tetrahedral 2T", "lattice": "4x4 periodic, 2+1D",
                    "hamiltonian": "Kogut-Susskind, pure gauge", "trotter_steps": 6,
                    "qubits_per_link": 5, "workspace_qubits": 16},
    ),
    Instance(
        slug="four-nucleon-correlator-lamm-2026",
        chapter=2,
        qasm="circuits/ch02_four_nucleon/ch02_3x3x3_steps6_re_p0p0.qasm3",
        qasm_sha256="2e0543465c3936e1b38b57297f059a76493b6b07f46999616783b7a4f2755894",
        walk_steps=6,
        walk_steps_meaning="second-order evolution steps",
        counts_json="circuits/ch02_four_nucleon/counts.json",
        counts_path=("benchmark", "counts"),
        counts_keys=("toffoli", "rotations", "fixed_T"),
        hard_ops_end=1,
        eps_syn_key=None,
        precision=0.02,
        precision_locator="estimates/ch02_nu_nucleus.py, model(): repetitions",
        classical_status="solved_classically",
        parameters={"nucleons": 4, "lattice": "3x3x3 periodic", "evolution_steps": 6,
                    "current_pair": "(p0, p0), real part", "preparation_layers": 8},
    ),
    Instance(
        slug="scalar-de-sitter-step-lamm-2026",
        chapter=7,
        qasm="circuits/ch07_scalar_ds_step/ch07_scalar_ds_step_4x4x4_K8.qasm",
        qasm_sha256="7c22b00b994f661f62644358bf1415fbcd43e83e9d1dd9b5877bacf78203aa24",
        walk_steps=1,
        walk_steps_meaning="second-order time steps",
        counts_json="circuits/ch07_scalar_ds_step/counts.json",
        counts_path=("variants", "full"),
        counts_keys=("n_toffoli", "n_rot", "n_t_fixed"),
        hard_ops_end=1,
        eps_syn_key=None,
        precision=0.05,
        precision_locator="estimates/ch07_curved_space.py, Assumptions.precision_2028",
        classical_status="solved_classically",
        parameters={"field": "free real scalar on de Sitter", "lattice": "4x4x4 periodic",
                    "field_grid_K": 8, "qubits_per_site": 3, "time_steps": 1,
                    "step_over_hubble_time": 0.5},
    ),
    Instance(
        slug="logdet-staggered-lamm-2026",
        chapter=4,
        qasm="circuits/ch04_logdet_staggered/logdet_4x4x4x4_d84_literal.qasm",
        qasm_sha256="4425627d09a950d8cd01258f7239bb5e1bbe69a049b23707558ec1633571baa8",
        walk_steps=84,
        walk_steps_meaning="degree of the eigenvalue-transformation polynomial",
        counts_json="circuits/ch04_logdet_staggered/counts.json",
        counts_path=("variants", "literal"),
        counts_keys=("n_toffoli", "n_rot", "n_t_fixed"),
        hard_ops_end=1,
        eps_syn_key="eps_syn",
        precision=0.01,
        precision_locator="estimates/ch04_hybrid_lqcd.py, Assumptions.target_rel_2028",
        classical_status="solved_classically",
        parameters={"operator": "free staggered fermions", "lattice": "4x4x4x4 periodic",
                    "bare_mass": 0.4, "polynomial_degree": 84, "circuit_variant": "literal"},
    ),
)

BY_SLUG = {i.slug: i for i in INSTANCES}


def circuit_counts(inst: Instance) -> dict[str, int]:
    """(Toffoli, rotations, fixed T) of this circuit as its counts.json records them."""
    node = json.loads((REPO / inst.counts_json).read_text(encoding="utf-8"))
    for key in inst.counts_path:
        node = node[key]
    tof, rot, fixed = (int(node[k]) for k in inst.counts_keys)
    return {"toffoli": tof, "rotations": rot, "fixed_t": fixed}


def model_result(inst: Instance):
    import estimates
    module = estimates.load(inst.chapter)
    assumptions = module.Assumptions()
    return module, assumptions, module.model(assumptions, "2028")


def eps_syn(inst: Instance) -> float:
    """Synthesis error per shot the chapter uses: the report-wide 1e-2 unless the model departs."""
    from estimates.common import EPS_SYN
    if inst.eps_syn_key is None:
        return EPS_SYN
    value = model_result(inst)[2].intermediates[inst.eps_syn_key]
    return float(value[0] if isinstance(value, tuple) else value)


def hard_operations(toffoli: int, fixed_t: int, rotations: int, eps: float) -> float:
    """The report's fold of a circuit into T gates (estimates/common.py): 7 T per Toffoli, the
    explicit T gates, and 1.15 log2(1/eps_rot) + 9.2 T per rotation at eps_rot = sqrt(eps/N_rot)."""
    from estimates.common import eps_rot_for, t_per_rotation, toffoli_t
    per_rotation = t_per_rotation(eps_rot_for(rotations, eps)) if rotations else 0.0
    return toffoli_t(toffoli, "textbook") + fixed_t + rotations * per_rotation


def reported_figures(inst: Instance) -> dict[str, dict]:
    """Figures the source reports for this instance, in QAC's `numericFigure` shape.

    Keys are QAC aspects. `rotation_count` and `hard_operations` are aspects of the schema
    proposal (qac/schema_proposal/), not of QAC's schema v1.0.
    """
    _, a, r = model_result(inst)
    counts = circuit_counts(inst)
    hard = float(r.hard_ops[inst.hard_ops_end])
    model_file = f"estimates/{inst.model_name}.py"
    counts_at = f"{inst.counts_json}, {'/'.join(inst.counts_path)}"
    lq_lo, lq_hi = int(r.lq[0]), int(r.lq[1])
    figures: dict[str, dict] = {
        "logical_qubits": {
            "value": lq_hi, "unit": "count",
            "locator": f"{model_file}, model(Assumptions(), '2028').lq",
            **({"note": f"Stated as {lq_lo} to {lq_hi}"} if lq_lo != lq_hi else {}),
        },
        "t_count": {
            "value": counts["fixed_t"], "unit": "count",
            "locator": f"{counts_at}/{inst.counts_keys[2]}",
            "note": "T and T-dagger gates written in the circuit. The source's folded total is the hard_operations figure",
        },
        "rotation_count": {
            "value": counts["rotations"], "unit": "count",
            "locator": f"{counts_at}/{inst.counts_keys[1]}",
        },
        "hard_operations": {
            "value": round(hard), "unit": "count", "qualifier": "rounded",
            "locator": f"{model_file}, model(Assumptions(), '2028').hard_ops",
            "note": "Expected T gates per shot: 7 per Toffoli, the explicit T gates, and the repeat-until-success fit per rotation",
        },
        "runtime_seconds": {
            "value": float(f"{hard * float(a.t_gate_s.lo) + float(a.shot_overhead_s.lo):.6g}"),
            "unit": "seconds", "qualifier": "lower_bound",
            "locator": f"{model_file}, Assumptions.t_gate_s and Assumptions.shot_overhead_s",
            "note": "One shot, serial on one machine: one microsecond per T gate plus 0.1 ms per shot",
        },
    }
    if counts["toffoli"]:
        figures["toffoli_count"] = {
            "value": counts["toffoli"], "unit": "count",
            "locator": f"{counts_at}/{inst.counts_keys[0]}",
        }
    return figures


def check_counts_match_model(inst: Instance, rel_tol: float = 1e-9) -> tuple[float, float]:
    """(fold of the circuit's counts, model hard_ops at this circuit's end)."""
    counts = circuit_counts(inst)
    fold = hard_operations(counts["toffoli"], counts["fixed_t"], counts["rotations"], eps_syn(inst))
    model = float(model_result(inst)[2].hard_ops[inst.hard_ops_end])
    return fold, model


assert all(math.isfinite(i.precision) for i in INSTANCES)
