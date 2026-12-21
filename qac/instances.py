"""The instances proposed to the QAC registry, and the figures the source reports for each.

The 2028 benchmarks that have an explicit gate-level circuit under circuits/. One record per
circuit. Every reported figure is read from the chapter model or from the circuit's counts.json
at build time, with a locator into this repository, so a record cannot drift from the model.

The circuits of Chs. 2, 3, 4, 5 and 8 exist in two variants. The record's circuit is the
measured one: it erases each AND or controlled-phase ancilla by a mid-circuit measurement and
classically controlled Clifford gates, which is what the chapter model counts. The unitary one
erases with a second Toffoli. A tool that cannot take feed-forward runs the unitary variant,
and its reproduction states that with the ratio of the two folds (`unitary_over_measured`). The
measured files of Chs. 2, 4 and 5 were added after the ruling of 2026-12-20. In the unitary
files of Chs. 4 and 5 a ccx onto a data qubit stays in place, and in the measured file it is an
AND into an idle ancilla, a CNOT onto the data qubit and a measured erasure.

The Ch. 3 record's circuit is the D = 600 shot without PREPARE-dagger, the model's Hadamard-test
shot since the ruling of 2026-12-19 (the `_noprepdag` files of its circuit directory).

The Ch. 8 directory commits one Trotter step and manifest.json. The record's circuit is the
`headline` assembly of that manifest, the text `circuits/ch08_scalar_bubble/build.py --full`
writes since the ruling of 2026-12-19: the second-order field-basis form with no last centering
layer. It is put together here from the committed files (`circuit_text`) and checked against
the checksum the manifest gives. No full file is committed under circuits/.

Until the white paper is posted, the source of a record is this public repository at a pinned
commit (QAC's `source.type: repository`). `SOURCE` is the one switch to move to the preprint.
"""

from __future__ import annotations

import json
import math
import hashlib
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
    qasm: str                     # repository-relative path of the circuit file (see `assembly`)
    qasm_sha256: str              # checksum of the record's circuit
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
    # A circuit that erases by mid-circuit measurement (Chs. 2, 3, 4, 5 and 8) also names its variants.
    variant: str | None = None                 # name of the record's circuit in its circuit directory
    unitary_qasm: str | None = None            # the unitary variant, as `qasm`
    unitary_sha256: str | None = None          # as `qasm_sha256`
    unitary_counts_path: tuple[str, ...] | None = None
    unitary_counts_keys: tuple[str, str, str] | None = None   # as counts_keys, if the unitary block names them otherwise
    unitary_variant: str | None = None         # its name in the circuit directory
    # (manifest.json, name under full_circuits): `qasm` and `unitary_qasm` are then one step, and
    # the record's circuit is that assembly of walk_steps steps.
    assembly: tuple[str, str] | None = None
    # Model intermediates holding (logical qubits, T gates per shot) when the instance is a row
    # of the model other than its 2028 headline.
    model_keys: tuple[str, str] | None = None
    # (aspect, sentence) pairs added to the note of a reported figure. `{lo}` and `{hi}` are
    # the ends of the model's hard_ops band.
    figure_notes: tuple[tuple[str, str], ...] = ()
    # Toffoli gates of the circuit file that the source counts as the erasure of an AND ancilla by
    # a measurement with feed-forward, at no T gate (ruling of 2026-12-20). A key of the counts
    # block, "half" for a file in which every AND is erased by a second, equal Toffoli, or None.
    # The measured files erase by a measurement and hold no such Toffoli.
    erased_toffolis: str | None = None
    # Where the model's reaction depth D_R of the shot is (T-depth plus the layers of mid-circuit
    # measurements on the longest path): ("model", intermediate), ("counts", key of the counts
    # block) or ("counts", key, keys down to another block of counts.json). The shot time is
    # max(N_T t_gate, D_R t_r) + t_0 (ruling of 2026-12-20).
    reaction_depth: tuple | None = None
    # A model intermediate (lo, hi) that replaces the model's lq as the register of this circuit.
    lq_key: str | None = None
    # QAC's `review.information_cutoff`: the day of the model rulings of 2026-12-20 that every
    # record follows, or the day of its last run in the time of run.json (UTC) if that is later.
    information_cutoff: str = "2026-12-20"

    @property
    def qasm_path(self) -> Path:
        """The committed file that is the record's circuit, byte for byte."""
        if self.assembly is not None:
            raise ValueError(f"{self.slug}: the record's circuit is assembled from {self.qasm}. "
                             "Use circuit_text(inst) or circuit_bytes(inst)")
        return REPO / self.qasm

    @property
    def model_name(self) -> str:
        from estimates import CHAPTERS
        return CHAPTERS[self.chapter]


CH03 = "circuits/ch03_he4_dipole_hadamard"
CH08 = "circuits/ch08_scalar_bubble"
CH08_STAND_INS = {"alpha": 0.5, "lambda_over_m_phi": 0.194}
# Ruling of 2026-12-19 (estimates/ch08_baryogenesis.py, trotter_form_2028): the step U_K U_V with the
# angles of the first diagonal layer halved, the second-order product without its last half diagonal layer.
CH08_FORM = "(K V)^(n-1) K V^(1/2)"
CH08_STEPS = "Trotter steps of (K V)^(n-1) K V^(1/2), the second-order product without its last half diagonal layer"

INSTANCES: tuple[Instance, ...] = (
    Instance(
        slug="su2-bt-2p1d-transport-lamm-2026",
        information_cutoff="2026-12-21",      # the reruns on the measured file ended after midnight UTC
        chapter=5,
        qasm="circuits/ch05_bt_link_step/bt_4x4_full_benchmark_6steps_measured.qasm",
        qasm_sha256="27e94b36730a5624a1615a9093556c478e06b2465c970296981ea32d1c9c3a31",
        walk_steps=6,
        walk_steps_meaning="Trotter steps",
        counts_json="circuits/ch05_bt_link_step/counts.json",
        counts_path=("measured", "full"),
        counts_keys=("n_toffoli", "n_rot", "n_t_fixed"),
        hard_ops_end=1,
        eps_syn_key=None,
        precision=0.1,
        precision_locator="estimates/ch05_qgp_transport.py, Assumptions.trotter_eps",
        classical_status="unknown",
        parameters={"gauge_group": "binary tetrahedral 2T", "lattice": "4x4 periodic, 2+1D",
                    "hamiltonian": "Kogut-Susskind, pure gauge", "trotter_steps": 6,
                    "qubits_per_link": 5, "workspace_qubits": 16},
        variant="measured",
        unitary_qasm="circuits/ch05_bt_link_step/bt_4x4_full_benchmark_6steps.qasm",
        unitary_sha256="48b3e9bbd296f2e5c8f196f4a2cbbb6b3b54b12aa62d6f37acab4653488aef4e",
        unitary_counts_path=("circuit", "full"),
        unitary_variant="toffoli",
        # The source's D_R is the walk of count.py on the unitary file, with each in-place AND and each
        # erasure on its own qubits. The measured file's own walk is longer (counts.json, measured/full).
        reaction_depth=("counts", "reaction_depth", ("circuit", "full")),
    ),
    Instance(
        slug="four-nucleon-correlator-lamm-2026",
        information_cutoff="2026-12-21",      # the reruns on the measured file ended after midnight UTC
        chapter=2,
        qasm="circuits/ch02_four_nucleon/ch02_3x3x3_steps6_re_p0p0_measured.qasm3",
        qasm_sha256="6b784d2c495a09e4689e0996ed33a92a8ea0f3870bc9eb030e0a32e1b207261d",
        walk_steps=6,
        walk_steps_meaning="second-order evolution steps",
        counts_json="circuits/ch02_four_nucleon/counts.json",
        counts_path=("measured", "counts"),
        counts_keys=("n_toffoli", "n_rot", "n_t_fixed"),
        hard_ops_end=1,
        eps_syn_key=None,
        precision=0.02,
        precision_locator="estimates/ch02_nu_nucleus.py, model(): repetitions",
        classical_status="solved_classically",
        parameters={"nucleons": 4, "lattice": "3x3x3 periodic", "evolution_steps": 6,
                    "current_pair": "(p0, p0), real part", "preparation_layers": 8},
        variant="measured",
        unitary_qasm="circuits/ch02_four_nucleon/ch02_3x3x3_steps6_re_p0p0.qasm3",
        unitary_sha256="2e0543465c3936e1b38b57297f059a76493b6b07f46999616783b7a4f2755894",
        unitary_counts_path=("benchmark", "counts"),
        unitary_counts_keys=("toffoli", "rotations", "fixed_T"),
        unitary_variant="toffoli",
        reaction_depth=("model", "reaction_depth_2028"),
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
        reaction_depth=("model", "t_depth_per_shot"),
    ),
    Instance(
        slug="logdet-staggered-lamm-2026",
        information_cutoff="2026-12-21",      # the reruns on the measured file ended after midnight UTC
        chapter=4,
        qasm="circuits/ch04_logdet_staggered/logdet_4x4x4x4_d84_literal_measured.qasm",
        qasm_sha256="5df9263b643ef53a4e591b882747f2c3e54cf20c4958a5d4948ee41c5df06b13",
        walk_steps=84,
        walk_steps_meaning="degree of the eigenvalue-transformation polynomial",
        counts_json="circuits/ch04_logdet_staggered/counts.json",
        counts_path=("measured", "literal"),
        counts_keys=("n_toffoli", "n_rot", "n_t_fixed"),
        hard_ops_end=1,
        eps_syn_key="eps_syn",
        precision=0.01,
        precision_locator="estimates/ch04_hybrid_lqcd.py, Assumptions.target_rel_2028",
        classical_status="solved_classically",
        parameters={"operator": "free staggered fermions", "lattice": "4x4x4x4 periodic",
                    "bare_mass": 0.4, "polynomial_degree": 84, "circuit_variant": "literal, measured"},
        variant="literal, measured",
        unitary_qasm="circuits/ch04_logdet_staggered/logdet_4x4x4x4_d84_literal.qasm",
        unitary_sha256="4425627d09a950d8cd01258f7239bb5e1bbe69a049b23707558ec1633571baa8",
        unitary_counts_path=("variants", "literal"),
        unitary_variant="literal",
        reaction_depth=("model", "reaction_depth_per_shot"),
    ),
    Instance(
        slug="he4-dipole-hadamard-lamm-2026",
        chapter=3,
        qasm=f"{CH03}/he4_dipole_D600_measured_noprepdag.qasm",
        qasm_sha256="569338b4b9a37180a4cf4bab4ccd4f76e7c2c2aff57b97aa1b484292f9107f21",
        walk_steps=1,
        walk_steps_meaning="controlled queries of the block encoding",
        counts_json=f"{CH03}/counts.json",
        counts_path=("without_prepare_dagger", "circuit", "D600_measured"),
        counts_keys=("n_toffoli", "n_rot", "n_t_fixed"),
        hard_ops_end=1,
        eps_syn_key=None,
        precision=0.1,
        precision_locator="estimates/ch03_mu2e_0nubb.py, Assumptions.eps_2028",
        classical_status="solved_classically",
        parameters={"nucleus": "4He", "single_particle_space": "0s-0p-1s0d, 40 modes",
                    "configurations_D": 600, "operator": "proton charge monopole at q = m_mu, 24 Pauli strings",
                    "angle_bits": 13, "block_encoding_queries": 1, "prepare_dagger": "left out"},
        variant="measured, without PREPARE-dagger",
        unitary_qasm=f"{CH03}/he4_dipole_D600_toffoli_noprepdag.qasm",
        unitary_sha256="113e208a0f03b67127de3cc5ed83126aa2a72ee289c2b1bd64617bd5c3b83db9",
        unitary_counts_path=("without_prepare_dagger", "circuit", "D600_toffoli"),
        unitary_variant="toffoli, without PREPARE-dagger",
        figure_notes=(
            ("logical_qubits", "The register of the shot as built. The model provisions 120 to 170"),
            ("hard_operations", "The model gives {lo} to {hi} for D = 100 to 600 configurations. This is the D = 600 end"),
            ("runtime_seconds", "At the D = 600 end of the model's range"),
        ),
        reaction_depth=("model", "reaction_depth_hadamard"),
        lq_key="peak_lq",
    ),
    Instance(
        slug="scalar-bubble-6x6-lamm-2026",
        chapter=8,
        qasm=f"{CH08}/bubble_6x6_nphi16_step.qasm",
        qasm_sha256="6c494084d756084348097c157369456b1490f46cc1a0c3b6495674de7b036ad7",
        walk_steps=20,
        walk_steps_meaning=CH08_STEPS,
        counts_json=f"{CH08}/counts.json",
        counts_path=("instances", "bubble_6x6_nphi16", "variants", "measure_second_order_readout_dropped"),
        counts_keys=("n_toffoli", "n_rot", "n_t_fixed"),
        hard_ops_end=1,
        eps_syn_key=None,
        precision=0.2,
        precision_locator="estimates/ch08_baryogenesis.py, Assumptions.accuracy",
        classical_status="unknown",
        parameters={"field": "real scalar, biased double well", "lattice": "6x6 periodic, 2+1D",
                    "field_points_per_site": 16, "qubits_per_site": 4, "trotter_steps": 20, "trotter_order": 2, "trotter_form": CH08_FORM,
                    "dt_m_phi": 0.1, "a_m_phi": 0.5, "workspace_qubits": 30,
                    "readout": "field basis, assumed", "stand_in_couplings": CH08_STAND_INS},
        variant="measure, second order, readout dropped",
        unitary_qasm=f"{CH08}/bubble_6x6_nphi16_step_toffoli.qasm",
        unitary_sha256="946509b5a042a2c8b7fa0644821e8058218a2d44b8a1419fe1cc98f2aadf47f2",
        unitary_counts_path=("instances", "bubble_6x6_nphi16", "variants", "toffoli_second_order_readout_dropped"),
        unitary_variant="toffoli, second order, readout dropped",
        assembly=(f"{CH08}/manifest.json", "headline"),
        reaction_depth=("model", "reaction_depth_per_shot"),
    ),
    Instance(
        slug="scalar-bubble-8x8-lamm-2026",
        chapter=8,
        qasm=f"{CH08}/family_8x8_nphi16_step.qasm",
        qasm_sha256="33dd2f6717dcbd5772f5cab2cf5e366051c99a6aacd5011dbeb7977a587dd7e5",
        walk_steps=12,
        walk_steps_meaning=CH08_STEPS,
        counts_json=f"{CH08}/counts.json",
        counts_path=("instances", "family_8x8_nphi16", "variants", "measure_second_order_readout_dropped"),
        counts_keys=("n_toffoli", "n_rot", "n_t_fixed"),
        hard_ops_end=1,
        eps_syn_key=None,
        precision=0.2,
        precision_locator="estimates/ch08_baryogenesis.py, Assumptions.accuracy",
        classical_status="unknown",
        parameters={"field": "real scalar, biased double well", "lattice": "8x8 periodic, 2+1D",
                    "field_points_per_site": 16, "qubits_per_site": 4, "trotter_steps": 12, "trotter_order": 2, "trotter_form": CH08_FORM,
                    "dt_m_phi": 0.1, "a_m_phi": 0.5, "workspace_qubits": 30,
                    "readout": "field basis, assumed", "stand_in_couplings": CH08_STAND_INS},
        variant="measure, second order, readout dropped",
        unitary_qasm=f"{CH08}/family_8x8_nphi16_step_toffoli.qasm",
        unitary_sha256="16657888360554fb1e98e8f65cead04bb9546d70c94a3e7b668da0251dfb7b55",
        unitary_counts_path=("instances", "family_8x8_nphi16", "variants", "toffoli_second_order_readout_dropped"),
        unitary_variant="toffoli, second order, readout dropped",
        assembly=(f"{CH08}/manifest.json", "headline"),
        model_keys=("family_8x8_nphi16_lq", "family_8x8_nphi16_t_raw"),
        figure_notes=(
            ("logical_qubits", "A family row of the model. The model marks it as not printed in the chapter"),
            ("hard_operations", "A family row of the model. The model marks it as not printed in the chapter"),
            # The model has a shot time for its 2028 benchmark only (intermediate `shot_s`).
            ("runtime_seconds", "The model states no wall time for this family row. The value is the model's "
                                "wall rule applied to the T count of the row and the reaction depth of the circuit"),
        ),
        reaction_depth=("counts", "reaction_depth"),
    ),
)

BY_SLUG = {i.slug: i for i in INSTANCES}
VARIANTS = ("measured", "unitary")


def has_unitary_variant(inst: Instance) -> bool:
    return inst.unitary_qasm is not None


def _of_variant(inst: Instance, variant: str) -> tuple[str, str, tuple[str, ...], str | None]:
    """(committed file, checksum of the circuit, counts block, name in the circuit directory)."""
    if variant == "measured":
        return inst.qasm, inst.qasm_sha256, inst.counts_path, inst.variant
    if variant == "unitary" and has_unitary_variant(inst):
        return inst.unitary_qasm, inst.unitary_sha256, inst.unitary_counts_path, inst.unitary_variant
    raise ValueError(f"{inst.slug} has no {variant!r} variant")


def source_path(inst: Instance, variant: str = "measured") -> str:
    """The committed file a variant comes from: the circuit itself, or its one-step file."""
    return _of_variant(inst, variant)[0]


def circuit_sha256(inst: Instance, variant: str = "measured") -> str:
    return _of_variant(inst, variant)[1]


def variant_name(inst: Instance, variant: str = "measured") -> str | None:
    return _of_variant(inst, variant)[3]


def manifest_entry(inst: Instance, variant: str = "measured") -> dict:
    """The entry of the circuit directory's manifest.json for the one-step file of a variant."""
    manifest = json.loads((REPO / inst.assembly[0]).read_text(encoding="utf-8"))
    unit = Path(source_path(inst, variant)).name
    (entry,) = [e for e in manifest["files"] if e["unit_file"] == unit]
    return entry


def assemble(unit_text: str, entry: dict, name: str) -> str:
    """A full circuit from a one-step file, as the manifest's `full_circuits` states it.

    Every assembly is the header of the step file, the assembly's own prologue, the step with
    the lines of the assembly's first_step_replace exchanged, repetitions - 1 further copies of
    the step, and the assembly's own epilogue. Each of the three may be empty (the `headline`
    assembly has no prologue and no epilogue).
    """
    lines = unit_text.split("\n")
    if lines[-1] != "":
        raise ValueError("the step file does not end with a newline")
    lines = lines[:-1]
    n_head = next(i for i, line in enumerate(lines) if not line.startswith(("OPENQASM", "include", "qubit", "bit")))
    head, body = lines[:n_head], lines[n_head:]
    if len(body) != entry["unit_gates"]:
        raise ValueError(f"{entry['unit_file']}: {len(body)} gate lines, the manifest has {entry['unit_gates']}")
    if name not in entry["full_circuits"]:
        raise ValueError(f"unknown assembly {name!r}")
    spec = entry["full_circuits"][name]
    first = list(body)
    for index, old, new in spec["first_step_replace"]:
        if first[index] != old:
            raise ValueError(f"{entry['unit_file']}: gate line {index} is not the one the manifest replaces")
        first[index] = new
    full = head + spec["prologue"] + first + body * (entry["repetitions"] - 1) + spec["epilogue"]
    return "\n".join(full) + "\n"


def circuit_bytes(inst: Instance, variant: str = "measured") -> bytes:
    """The circuit of a variant, byte for byte what a reproduction directory holds.

    Read from the committed file, or assembled from the committed one-step file. Raises if
    the result does not have the pinned checksum, or the one the manifest gives.
    """
    path, pinned, _, _ = _of_variant(inst, variant)
    data = (REPO / path).read_bytes()
    if inst.assembly is not None:
        entry = manifest_entry(inst, variant)
        if entry["repetitions"] != inst.walk_steps:
            raise ValueError(f"{inst.slug}: the manifest repeats the step {entry['repetitions']} times")
        data = assemble(data.decode("utf-8"), entry, inst.assembly[1]).encode("utf-8")
        if entry["full_circuits"][inst.assembly[1]]["sha256"] != pinned:
            raise ValueError(f"{inst.slug}: the manifest's checksum of the {variant} circuit is not the pinned one")
    if hashlib.sha256(data).hexdigest() != pinned:
        raise ValueError(f"{inst.slug}: the {variant} circuit does not have the pinned checksum")
    return data


def circuit_text(inst: Instance, variant: str = "measured") -> str:
    return circuit_bytes(inst, variant).decode("utf-8")


def assembly_statement(inst: Instance, variant: str = "measured") -> str | None:
    """Two sentences on how an assembled circuit relates to the headline circuit of its directory."""
    if inst.assembly is None:
        return None
    manifest, name = inst.assembly
    erased = "" if variant == "measured" else " with each controlled-phase ancilla erased by a second Toffoli"
    return (f"The circuit is the `{name}` assembly of {inst.walk_steps} steps that {manifest} states for "
            f"{Path(source_path(inst, variant)).name}. It is the headline circuit of that directory{erased}.")


def circuit_counts(inst: Instance, variant: str = "measured") -> dict[str, int]:
    """(Toffoli, rotations, fixed T) of this circuit as its counts.json records them."""
    node = json.loads((REPO / inst.counts_json).read_text(encoding="utf-8"))
    for key in _of_variant(inst, variant)[2]:
        node = node[key]
    keys = inst.unitary_counts_keys if variant == "unitary" and inst.unitary_counts_keys else inst.counts_keys
    tof, rot, fixed = (int(node[k]) for k in keys)
    return {"toffoli": tof, "rotations": rot, "fixed_t": fixed}


def model_result(inst: Instance):
    import estimates
    module = estimates.load(inst.chapter)
    assumptions = module.Assumptions()
    return module, assumptions, module.model(assumptions, "2028")


def model_figures(inst: Instance) -> dict:
    """What the chapter model states for this instance, with locators.

    `lq` is (low, high), `hard_ops` the T gates per shot at this instance's end of the band,
    `hard_ops_band` both ends.
    """
    _, _, r = model_result(inst)
    call = f"estimates/{inst.model_name}.py, model(Assumptions(), '2028')"
    if inst.model_keys is None:
        band = (float(r.hard_ops[0]), float(r.hard_ops[1]))
        lq, lq_locator = (r.lq, f"{call}.lq") if inst.lq_key is None else \
            (r.intermediates[inst.lq_key], f"{call}.intermediates['{inst.lq_key}']")
        return {"lq": (int(lq[0]), int(lq[1])), "hard_ops": band[inst.hard_ops_end], "hard_ops_band": band,
                "lq_locator": lq_locator, "hard_ops_locator": f"{call}.hard_ops"}
    lq_key, hard_key = inst.model_keys
    lq, hard = int(r.intermediates[lq_key]), float(r.intermediates[hard_key])
    return {"lq": (lq, lq), "hard_ops": hard, "hard_ops_band": (hard, hard),
            "lq_locator": f"{call}.intermediates['{lq_key}']",
            "hard_ops_locator": f"{call}.intermediates['{hard_key}']"}


def reaction_depth(inst: Instance) -> tuple[float, str]:
    """(D_R of one shot at this instance's end, locator): the T-depth and the layers of
    mid-circuit measurements on the longest path, as the model or the circuit's walk gives it."""
    where, key = inst.reaction_depth[:2]
    if where == "model":
        value = model_result(inst)[2].intermediates[key]
        value = value[inst.hard_ops_end] if isinstance(value, tuple) else value
        return float(value), f"estimates/{inst.model_name}.py, model(Assumptions(), '2028').intermediates['{key}']"
    path = inst.reaction_depth[2] if len(inst.reaction_depth) > 2 else inst.counts_path
    node = json.loads((REPO / inst.counts_json).read_text(encoding="utf-8"))
    for k in path:
        node = node[k]
    return float(node[key]), f"{inst.counts_json}, {'/'.join(path)}/{key}"


def shot_seconds(inst: Instance) -> float:
    """The source's wall rule for one shot: max(N_T t_gate, D_R t_r) + t_0 (estimates/common.py)."""
    from estimates.common import MEAS_LAYER_TIME_S, REACTION_TIME_S
    assert MEAS_LAYER_TIME_S == REACTION_TIME_S
    _, a, _ = model_result(inst)
    hard = model_figures(inst)["hard_ops"]
    return max(hard * float(a.t_gate_s.lo), reaction_depth(inst)[0] * REACTION_TIME_S) + float(a.shot_overhead_s.lo)


def eps_syn(inst: Instance) -> float:
    """Synthesis error per shot the chapter uses: the report-wide 1e-2 unless the model departs."""
    from estimates.common import EPS_SYN
    if inst.eps_syn_key is None:
        return EPS_SYN
    value = model_result(inst)[2].intermediates[inst.eps_syn_key]
    return float(value[0] if isinstance(value, tuple) else value)


def hard_operations(toffoli: int, fixed_t: int, rotations: int, eps: float, t_per_toffoli: int | None = None) -> float:
    """The report's fold of a circuit file into T gates (estimates/common.py), as a tool that
    reads the file applies it: 4 T per Toffoli, a temporary AND into a fresh ancilla
    (T_PER_TOFFOLI["and"]), the explicit T gates, and 1.15 log2(1/eps_rot) + 9.2 T per rotation
    at eps_rot = sqrt(eps/N_rot). `t_per_toffoli` = 7 gives the fold of before the ruling of
    2026-12-20, which the results of the runs made before it hold."""
    from estimates.common import T_PER_TOFFOLI, eps_rot_for, t_per_rotation
    per_rotation = t_per_rotation(eps_rot_for(rotations, eps)) if rotations else 0.0
    per_toffoli = T_PER_TOFFOLI["and"] if t_per_toffoli is None else t_per_toffoli
    return per_toffoli * toffoli + fixed_t + rotations * per_rotation


def erased_toffolis(inst: Instance, variant: str = "measured") -> int:
    """Toffoli gates of a variant's file that the source counts as a measured erasure, at no T."""
    if inst.erased_toffolis is None or variant != "measured":
        return 0
    if inst.erased_toffolis == "half":
        return circuit_counts(inst, variant)["toffoli"] // 2
    node = json.loads((REPO / inst.counts_json).read_text(encoding="utf-8"))
    for key in _of_variant(inst, variant)[2]:
        node = node[key]
    return int(node[inst.erased_toffolis])


def circuit_fold(inst: Instance, variant: str = "measured") -> float:
    """The source's fold of a variant's counts.json counts into T gates. The Toffoli gates that
    the source counts as a measured erasure (`erased_toffolis`) cost no T."""
    counts = circuit_counts(inst, variant)
    return hard_operations(counts["toffoli"] - erased_toffolis(inst, variant), counts["fixed_t"],
                           counts["rotations"], eps_syn(inst))


def tool_fold(inst: Instance, variant: str = "measured") -> float:
    """The fold of a variant's file by a tool that reads it: 4 T for every Toffoli of the file."""
    counts = circuit_counts(inst, variant)
    return hard_operations(counts["toffoli"], counts["fixed_t"], counts["rotations"], eps_syn(inst))


def unitary_over_measured(inst: Instance) -> float:
    """Fold of the unitary variant over fold of the record's circuit."""
    return circuit_fold(inst, "unitary") / circuit_fold(inst, "measured")


def reported_figures(inst: Instance) -> dict[str, dict]:
    """Figures the source reports for this instance, in QAC's `numericFigure` shape.

    Keys are QAC aspects. `rotation_count` and `hard_operations` are aspects of the schema
    proposal (qac/schema_proposal/), not of QAC's schema v1.0.
    """
    _, a, _ = model_result(inst)
    model = model_figures(inst)
    counts = circuit_counts(inst)
    hard = model["hard_ops"]
    model_file = f"estimates/{inst.model_name}.py"
    counts_at = f"{inst.counts_json}, {'/'.join(inst.counts_path)}"
    lq_lo, lq_hi = model["lq"]
    figures: dict[str, dict] = {
        "logical_qubits": {
            "value": lq_hi, "unit": "count",
            "locator": model["lq_locator"],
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
            "locator": model["hard_ops_locator"],
            "note": "Expected T gates per shot: 4 per AND gate, none for an AND erased by a measurement, the explicit "
                    "T gates, and the repeat-until-success fit per rotation",
        },
        "runtime_seconds": {
            "value": float(f"{shot_seconds(inst):.6g}"),
            "unit": "seconds", "qualifier": "lower_bound",
            "locator": f"{model_file}, Assumptions.t_gate_s and Assumptions.shot_overhead_s, "
                       f"estimates/common.py, REACTION_TIME_S, and {reaction_depth(inst)[1]}",
            "note": "One shot, serial on one machine: the larger of one microsecond per T gate and ten microseconds per "
                    "layer of the reaction depth, which is the T depth and the layers of mid-circuit measurements on "
                    "the longest path, plus 0.1 ms per shot",
        },
    }
    if counts["toffoli"]:
        figures["toffoli_count"] = {
            "value": counts["toffoli"], "unit": "count",
            "locator": f"{counts_at}/{inst.counts_keys[0]}",
        }
    lo, hi = (f"{round(end):,}" for end in model["hard_ops_band"])
    for aspect, sentence in inst.figure_notes:
        figure = figures[aspect]
        figure["note"] = ". ".join(part for part in (figure.get("note"), sentence.format(lo=lo, hi=hi)) if part)
    return figures


def check_counts_match_model(inst: Instance, rel_tol: float = 1e-9) -> tuple[float, float]:
    """(fold of the circuit's counts, what the model states for this instance)."""
    return circuit_fold(inst), model_figures(inst)["hard_ops"]


assert all(math.isfinite(i.precision) for i in INSTANCES)
