"""Ch. 2 — Neutrino–nucleus response benchmarks.
Reproduces applications/app01_neutrino_nucleus.tex after cards MD1223-97-1 to -7 and MD1223-98-1 (2026-12-25): the
2033 target is 12C on a periodic 8^3 lattice in first quantization. Until then it was the fully mobile triton on 6^3
(909 LQ, 2.07e8 T), which stays here as a record (triton_check). The chapter printed it as the exact check of the
product formula until card R6-ch02-04 (2026-12-25). Card MD1223-98-1 moved the charge insertion from one unit of
lattice momentum to three (332 MeV) and the step from 0.003 to 0.004 MeV^-1. Card R6-ch02-02 (2026-12-25) set the
first result of the 12C target to the campaign tolerance 0.02: Re and Im at one time with 95% simultaneous
coverage over those two estimates, 43,822 accepted shots. It was 0.05 with 7,012 shots. Card R12-ch02-01 (2026-12-29)
moved that time from tau = 0.10 to 0.04 MeV^-1, where the data require |C| >= 0.07. The triton record keeps 0.05.

INPUTS AND SOURCES
2028: explicit 36-qubit circuits in applications/ch02_neutrino_nucleus/neutrino_feasibility. The exported register is
37 LQ, the study register plus one synthesis ancilla (REGISTER_STUDY below).
2033: the gate lists of applications/ch02_neutrino_nucleus/c12_circuit, design point "best" of
c12_circuit_counts_target.json (the layers, the register, 600 LQ) and c12_layer_split_target.json (T layers and
measurement layers of each part). Overlap, gap, step and the weight of the reference are those of
applications/ch02_neutrino_nucleus/c12_target_study (c12_target_inputs.json). The step is the result of
applications/ch02_neutrino_nucleus/c12_step_study and c12_momentum_study (card MD1223-98-1). Every such number is a
Tagged field of Assumptions whose source names the file and key, and the tests compare each with its file. c12_shot
composes the shot from the layers: reference determinant with amplitude amplification, rodeo filter, two current
insertions at three units of lattice momentum, evolution.
Triton record: 908-qubit construction in applications/ch02_neutrino_nucleus/2033_model_study/TRITON.md, 909 LQ with
the synthesis ancilla.
All counts include the preparation. Since the ruling of 2026-12-20 (R1) every Toffoli is a temporary AND at 4 T with
measured uncompute at 0 T where the register has the clean qubit (toffoli_T below). Since the 2026-10-12 ruling the
rotations use the report convention (randomized BRS fit at eps_syn = 1e-2 per circuit, E20 / R-TOL). The coherent
leading Ross-Selinger count, 3 log2(N_R/0.005) per rotation, is kept as a comparison (study_T_per_shot), with its
Toffolis at 4 T per AND (ruling R2, 2026-12-20). The study files' own 7-T totals of the 2028 circuit and of the
triton are reproduced by the tests through study_T_per_shot_at_7T.
Historical assumptions are retained only for the codesign scaling comparator.

WHAT IS NOT DERIVED HERE
Physical accuracy, exact synthesis and logical-noise behavior. For 12C: the layers are gate lists, tested by state
vector on small cases. The shot totals are counted from them. The two current insertions are estimated. The overlap
and the gap are estimates of the target study. The step is computed for exact cases with A = 3 to 10 and estimated
for 12C (fixed-node inputs). None of the three is a bound for 12C. The complete shot is not compiled as one circuit,
and Clifford gates, routing and fan-out are not counted. No exact 12C correlator exists on 8^3, so the model exports
no fault-bias error rate for the target. Its step bias, static strength and elastic limit are records of the two
study folders (the c12_step_, c12_static_, c12_elastic_ and c12_inelastic_ fields), not results of this model. The triton counts are constructive
allowances, not a compiled full-register circuit. The codesign row remains an evolution scaling estimate, not a
complete response shot.

WALL TIME AND FACTORIES
One machine, serial shots. A run takes max(N_T x 1 us, (D_T + D_M) x 10 us) + 0.1 ms, with D_M the layers of
measured AND erasures on the longest path (ruling 2026-12-20, common.MEAS_LAYER_TIME_S).
2028: the depth and factory exports are None (status serial_t_count_bound) and the wall is the serial T-count bound
(ruling 2026-10-12). The circuit's own walk (circuits/ch02_four_nucleon/counts.json) gives the depth-bound wall.
2033 (cards MD1223-97, 2026-12-25): the depth is a layer schedule of the gate lists (status layer_schedule).
circ.depth of the study gives the longest path of each part, where an AND, a T gate and a measured erasure take one
layer each and a rotation 25. Operations that only read a qubit may share a layer, and at most 12 rotations run at
once. The study stores the sum of both kinds of layer. c12_layer_split.py separates them, and the model exports
D_T = 1.3e6, D_M = 4.3e5 and F* = N_T / D_T = 17 for the deepest circuit. The sum D_T + D_M = 1.7e6 is what the
study calls layers (N_T over that sum is 13). Every run is limited by its T-count: 21.3 s against 17.0 s.
The 2033 preparation is heralded. An attempt fails with probability 1 - overlap squared and stops at the first
rejecting filter cycle, so an accepted shot costs 1 / overlap squared attempts on average. Shots are accepted shots,
and the T totals and walls include the failed attempts.
If each qubit enters only one non-Clifford gate per layer (wall_campaign_one_gate_per_qubit_s) every run is limited
by its depth and the campaign takes 0.52 yr.
Triton record (card MD1223-08-N, 2026-12-23): a layer schedule on the clean qubits of the 909-LQ register
(depth_triton). D_T = 4.4e6 and F* = 47 at 100 steps, so every shot is limited by its T-count. No circuit is
compiled. The schedule assumes:
  - the 2^20 - 1 loader rotations run as commuting parity rotations of a multiplexor (Moettoenen et al.,
    quant-ph/0407010, cited from memory), with the parities fanned out onto the idle occupation qubits;
  - idle clean qubits serve as parity and synthesis ancillas, 875 while loading and 44 in the evolution,
    where the coordinate and spin labels are back at zero (TRITON.md states this);
  - a Givens rotation is two layers of two rotations, and a rotation is t_rot sequential T layers;
  - the ANDs of the preparation run in series, with one measurement layer per erasure;
  - Clifford gates, fan-out and routing take no time.
"""
from dataclasses import dataclass
import math
from . import ch02_legacy as legacy
from .common import (Result, Published, Primitive, CircuitStatus, DEPTH_EXPORTS, Tagged, Assumed, Stated,
                     t_per_rotation, eps_per_rotation, RUS_ANCILLA, toffoli_t, T_PER_TOFFOLI,
                     depth_exports, REACTION_TIME_S, MEAS_LAYER_TIME_S,
                     FACTORY_BASELINE, SECONDS_PER_YEAR)

# Card CIRC1118-3 rev 2 (2026-11-18): the register adds one clean repeat-until-success ancilla to the study's. The
# 2028 circuit has no idle workspace at 104 of its rotations (circuits/ch02_four_nucleon counts.json rus_workspace:
# 37 qubits), so its rotations run one at a time. The triton register table (TRITON.md) itemizes no synthesis qubit.
# Its schedule (LAYERS_TRITON) keeps the one ancilla and borrows idle clean qubits for the other rotations in flight.
# Was 36 and 908. MD1223-97 (2026-12-25): the key '2033' became 'triton', since the 2033 target is 12C.
REGISTER_STUDY = {'2028': 36, 'triton': 908}   # the study files' registers, before the synthesis ancilla
SYNTHESIS_QUBITS = 1

A_FM, HBARC_MEV_FM = 1.4, 197.3269804          # lattice spacing of both instances, and hbar c
TAUS_2033 = (0.05, 0.10, 0.20)                 # time grid of the triton check, a stored record (MeV^-1)
# Time grid of the 12C target (card R7-ch02-02, 2026-12-25): whole steps of 0.004 MeV^-1, 10, 25 and 50. The first
# time was 0.05, 12.5 steps counted as 13.
TAUS_C12 = (0.04, 0.10, 0.20)

# The 12C files (cards MD1223-97, 2026-12-25). Paths are relative to the repository root.
C12_DIR = 'applications/ch02_neutrino_nucleus/'
C12_COUNTS = C12_DIR + 'c12_circuit/c12_circuit_counts_target.json'
C12_SPLIT = C12_DIR + 'c12_circuit/c12_layer_split_target.json'
C12_INPUTS = C12_DIR + 'c12_target_study/c12_target_inputs.json'
C12_HAMILTONIAN = C12_DIR + 'c12_target_study/hamiltonian.json'
C12_STEP_RESULT = C12_DIR + 'c12_step_study/step_result.json'
C12_MOMENTUM_RESULT = C12_DIR + 'c12_momentum_study/momentum_result.json'
C12_SIGNAL_RESULT = C12_DIR + 'c12_signal_study/signal_result.json'
C12_NUCLEONS, C12_SPECIES, C12_SIDE = 12, 4, 8
# Card MD1223-98-1 (2026-12-25): the charge insertion carries three units of lattice momentum along one axis,
# q = 3 x 2 pi / (8 a) = 3 pi / (4 a) = 332 MeV. Was one unit, 111 MeV, where the 12C signal is the elastic line.
C12_MOMENTUM_UNITS = 3
# The gate lists of the count file were built with the rotation angles of this step (its key parameters.dt, from
# c12_circuit/potential.py PARAMS). The angles do not enter the counts or the layers, which the tests show by building
# the potential and kinetic layers again at the step of the shot. The shot is composed at c12_step.
C12_GATE_LIST_STEP = 0.003
CAMPAIGN_TOLERANCE = 0.02                      # statistical tolerance of one campaign estimate, both instances
C12_POSITION_QUBITS = 9 * C12_NUCLEONS         # three bits per coordinate: 108
C12_GRADIENT_ROTATIONS = 4 * 12                # the 12-bit phase gradient states, counted as 12 rotations each
                                               # (c12_circuit_counts.py layout: B(rot=4 * 12))
# Rodeo filter of the study (first_quantized_scoping/scoping.py rodeo, arXiv:2009.04092): Gaussian times of rms
# 3 / gap. An excited state survives one cycle with probability RODEO_SURVIVAL, and a cycle evolves for 0.8 x 3 / gap
# on average.
RODEO_SURVIVAL = (1 + math.exp(-4.5)) / 2


@dataclass(frozen=True)
class Assumptions(legacy.Assumptions):
    # named records, exempt from the positive-number check of ch02_legacy.Assumptions
    _RECORD_FIELDS = frozenset({'c12_potential_layer', 'c12_kinetic_layer', 'c12_orbital_step', 'c12_symmetric_reflection',
                                'c12_zero_reflection', 'c12_layers', 'c12_layers_one_gate_per_qubit', 'c12_register',
                                'c12_couplings', 'c12_energy_fixed_node', 'be8_energy_fixed_node', 'he4_energy_exact'})
    coherent_synthesis_allowance: Tagged = Assumed(.005, "The chapter authors' study convention (sensitivity only since the "
        "2026-10-12 ruling): coherent leading Ross-Selinger synthesis, delta_syn = 0.005 shared among N_R rotations; "
        "reproduces the study files' T_RS_leading_estimate / leading_T", "app01:eq:nu_synthesis (pre-2026-10-12)")
    fault_bias_tolerance: Tagged = Assumed(.02, "RECORD since MD1223-97 (2026-12-25), read by triton_check only: the 12C "
        "target prints no fault-bias error rate. The triton target held the fault bias to the statistical tolerance of "
        "one estimate, eta = 0.02. The bias model assumes that a hard fault anywhere in a shot randomizes the Hadamard "
        "ancilla, so a faulty shot reads +1 or -1 with mean zero. No fault-propagation or noise simulation backs this. "
        "Card R4-ch02-N02, 2026-12-21", "app01 before 2026-12-25: 2033 target, 'to hold the fault bias below +-0.02'")
    # ---- 12C on 8^3, the 2033 target (cards MD1223-97-1 to -6, 2026-12-25) ----------------------------------------
    # Estimates of the target study, and the step of the step and momentum studies. The ends are (unfavorable, favorable).
    c12_overlap2: Tagged = Assumed(0.57, "overlap squared of the reference determinant with the ground state, after "
        "projection on zero momentum and cubic-scalar symmetry. Extrapolated: the linear trend of computed overlaps "
        "with the variational energy, read at -92 MeV. Not a bound", C12_INPUTS + ", gamma2[0]")
    c12_overlap2_ends: Tagged = Assumed((0.35, 0.74), "(unfavorable, favorable). 0.74(3) is the fixed-node value with the "
        "nodes of the reference. 0.35 is set below a more cautious combination that gives 0.40. Judgments, not "
        "confidence limits", C12_INPUTS + ", gamma2[1], gamma2[2]")
    c12_gap_mev: Tagged = Assumed(7.5, "gap to the next state of zero momentum and cubic-scalar symmetry, MeV. An "
        "estimate from four pieces of evidence (two variational roots 10.9, fixed node with the nodes of the excited "
        "root 7.6(1.0), breakup threshold 5.7(5), threshold plus scattering shift up to 9.3). Not a bound",
        C12_INPUTS + ", gap[0]")
    c12_gap_mev_ends: Tagged = Assumed((4.0, 11.0), "(unfavorable, favorable), MeV. A state still lower is not excluded",
                                       C12_INPUTS + ", gap[1], gap[2]")
    c12_step: Tagged = Assumed(0.004, "product-formula step, MeV^-1, for a bias of at most a third of the tolerance (card "
        "MD1223-98-1, 2026-12-25, was 0.003). From c12_step_study and c12_momentum_study, with the frozen couplings and "
        "the filtered definition. COMPUTED: 18 exact cases, A = 3 to 10 at 111 to 443 MeV, all stay inside the allowance "
        "at this step (largest bias 0.0060). ESTIMATED: the bias of 12C at 332 MeV, from fixed-node inputs, is 0.0003 "
        "(0.0013 unfavorable). The 12C value is not a bound", C12_INPUTS + ", dt[0]")
    c12_step_ends: Tagged = Assumed((0.003, 0.005), "(unfavorable, favorable), MeV^-1 (was 0.002, 0.005). At 0.005 "
        "exact 3H is outside the allowance from 221 MeV up on 8^3 (computed, bias up to 0.0094), while exact 4He and the "
        "12C estimate stay inside. 0.003 is the earlier central value", C12_INPUTS + ", dt[1], dt[2]")
    # Records of the step and momentum studies (card MD1223-98-1). They enter the printed text only, not the count.
    c12_step_bias_allowance: Tagged = Assumed(CAMPAIGN_TOLERANCE/3, "RECORD: largest absolute bias allowed for "
        "tau <= 0.2 MeV^-1, a third of the campaign tolerance (card R7-ch02-03, 2026-12-25). Was 0.0073, the bias of the "
        "triton check, which c12_step_study keeps as its own record", C12_MOMENTUM_RESULT + ", allowance")
    c12_step_exact_cases: Tagged = Assumed(18, "COMPUTED record: number of exact cases with the frozen couplings, each "
        "one nucleus, lattice and momentum: 3H and 4He on 4^3, 6^3 and 8^3 at one to four units of momentum (12) and "
        "the dense lattices 2^3 and 3^3 with A = 3 to 10 (6)",
        C12_MOMENTUM_RESULT + ", few_body (12 entries), and " + C12_STEP_RESULT + ", cases with group box (6 entries)")
    c12_step_exact_nucleons: Tagged = Assumed((3, 10), "COMPUTED record: smallest and largest number of nucleons among "
        "the exact cases. No case above A = 3 has a larger bias than the triton", C12_MOMENTUM_RESULT + ", few_body[].A "
        "and step_study.boxes[].A")
    c12_step_exact_coefficient: Tagged = Assumed(375.83429646455113, "COMPUTED record: largest bias per step squared "
        "among the exact cases for tau <= 0.2 MeV^-1, MeV^2: 3H on 8^3 at two units of momentum (221 MeV)",
        C12_MOMENTUM_RESULT + ", few_body[name 3H 8^3, n 2].c_max")
    c12_step_coefficient: Tagged = Assumed(20.942190685649734, "ESTIMATED record: bias per step squared of 12C at three "
        "units of momentum, MeV^2. Built from fixed-node Monte Carlo inputs and three ratios of the exact 3H and 4He "
        "cases. Not a bound: on 4He the same estimate is 0.9 to 1.8 times the exact value",
        C12_MOMENTUM_RESULT + ", c12_step.300.central.c_max")
    c12_step_coefficient_unfavorable: Tagged = Assumed(80.31744014866712, "ESTIMATED record: the same with the Monte "
        "Carlo responses moved by two standard errors and the least favorable few-body ratios, MeV^2",
        C12_MOMENTUM_RESULT + ", c12_step.300.unfavorable.c_max")
    c12_static_strength: Tagged = Assumed(0.1847837143283888, "COMPUTED record: static strength S = C(0) of the 12C "
        "charge insertion at three units of momentum, fixed node, forward walking. The correlator is at most S in size. "
        "The forward-walked value drifts with the projection time, range 0.170 to 0.188",
        C12_MOMENTUM_RESULT + ", c12.momenta[vector (3, 0, 0)].S")
    c12_static_strength_error: Tagged = Assumed(0.0026634603224375444, "COMPUTED record: its statistical error, pooled "
        "blocks of at least 0.3 MeV^-1", C12_MOMENTUM_RESULT + ", c12.momenta[vector (3, 0, 0)].S_err")
    c12_elastic_limit: Tagged = Assumed(0.02406042289050473, "COMPUTED record: upper limit of the elastic strength at "
        "three units of momentum, two standard errors. No elastic line is seen in the Euclidean correlator",
        C12_MOMENTUM_RESULT + ", c12.momenta[vector (3, 0, 0)].A_el_upper")
    c12_inelastic_strength: Tagged = Assumed(0.17275350288313643, "COMPUTED record: S minus half the elastic limit, the "
        "study's value for the inelastic strength", C12_MOMENTUM_RESULT + ", c12.momenta[vector (3, 0, 0)].S_inel")
    c12_inelastic_strength_ends: Tagged = Assumed((0.1456453877567081, 0.18847025847329468), "COMPUTED record: its "
        "range, from the drift of S and the elastic limit",
        C12_MOMENTUM_RESULT + ", c12.momenta[vector (3, 0, 0)].S_inel_range")
    # Records of c12_signal_study (card R7-ch02-01, 2026-12-25): the size of the correlator at the measured times.
    c12_signal_floor: Tagged = Assumed(0.07665973437508511, "COMPUTED record: smallest |C| at the first time, "
        "0.04 MeV^-1, over all nonnegative spectra that reproduce the forward-walked imaginary-time correlator at "
        "twelve points within two standard errors (0.109 with the mixed estimate). Printed as 'at least 0.07' since "
        "2026-12-25 (was 0.05). At three standard errors the floor is 0.055. At 0.10 and 0.20 the same band reaches zero",
        C12_SIGNAL_RESULT + ", c12.G_forward_40.band['0.04'][0]")
    c12_signal_fitted_range: Tagged = Assumed((0.028693780467411268, 0.12011850896786569), "ESTIMATED record: smallest and "
        "largest |C| at 0.10 and 0.20 MeV^-1 among four families of smooth spectra fitted to the same data, both "
        "estimators (0.04 to 0.11 at 0.10, 0.03 to 0.12 at 0.20). Not a bound: the data allow zero to 0.19 there",
        C12_SIGNAL_RESULT + ", c12.G_forward_40.models[].C and c12.G_forward_0.models[].C at '0.1' and '0.2'")
    c12_reference_weight: Tagged = Assumed(8.68e-05, "COMPUTED record: weight of the reference determinant in the sector "
        "of zero momentum and cubic-scalar symmetry (c12_target_study/ov_ref.json best_overlap.w = 8.682e-5). It sets "
        "the amplification rounds, 84", C12_INPUTS + ", w")
    c12_filter_residual: Tagged = Assumed(1e-3, "residual excited-state weight after the filter. It sets the number of "
        "filter cycles", "applications/ch02_neutrino_nucleus/first_quantized_scoping/scoping.py INFID")
    # Counts of the gate lists, design point 'best'. Each layer is built gate by gate and tested (c12_circuit README
    # section 6). Stated: the model takes the counts from the file and does not rebuild the gate lists.
    c12_potential_layer: Tagged = Stated((('ands', 4160), ('rotations', 397), ('fixed_T', 0)), C12_COUNTS + ", points.best.V",
        "one controlled potential layer: compares the positions of all pairs, counts the neighbors of each nucleon, "
        "applies the phases from the counters. 458 ancillas held")
    c12_kinetic_layer: Tagged = Stated((('ands', 194), ('rotations', 22), ('fixed_T', 504)), C12_COUNTS + ", points.best.K",
        "one kinetic layer: exact Fourier transform on each three-bit coordinate (11 T), momentum phases through "
        "Hamming weights")
    c12_orbital_step: Tagged = Stated((('ands', 2948), ('rotations', 10), ('fixed_T', 2)),
        C12_COUNTS + ", points.best.orbital_step", "loader and antisymmetrization of one species (three nucleons) by "
        "table lookup. Four species per preparation. 108 lookup ancillas per species")
    c12_symmetric_reflection: Tagged = Stated((('ands', 517), ('rotations', 4), ('fixed_T', 8)),
        C12_COUNTS + ", points.best.symmetric_reflection", "reflection about the symmetric sector: 512 translations "
        "and 48 cubic operations")
    c12_zero_reflection: Tagged = Stated((('ands', 114), ('rotations', 0), ('fixed_T', 0)),
        C12_COUNTS + ", points.best.zero_reflection", "reflection about zero on 116 qubits")
    c12_insertion_t: Tagged = Assumed(16, "ESTIMATED, not built: the two controlled current insertions exp(i q x), each a "
        "controlled phase on the three bits of one coordinate. One unit of momentum: T, S and Z. Three units: T cubed, "
        "S cubed and Z, the same count. 16 T in 8 layers", "applications/ch02_neutrino_nucleus/c12_circuit/c12_circuit_counts.py, "
        "main: ins = B(fix=16, dep=8)")
    c12_insertion_t_layers: Tagged = Assumed(8, "T layers of the two insertions, estimated with them",
                                             C12_SPLIT + ", insertion_t_layers")
    c12_rotation_t_layers: Tagged = Assumed(25, "T layers of one rotation in the schedule. Its T gates are serial. The "
        "count per rotation is 23 to 25 here, rounded up", C12_SPLIT + ", rotation_t_layers")
    # Longest paths, as (part, T layers, measurement layers). 'step' is one more step in a product of steps.
    c12_layers: Tagged = Stated((('potential', 1922, 370), ('step', 2154, 455), ('orbital_step', 1240, 1062),
                                 ('symmetric_reflection', 579, 477), ('zero_reflection', 6, 6)),
        C12_SPLIT + ", layers.sharing", "operations that only read a qubit may share a layer (Clifford fan-out at no "
        "time), at most 12 rotations at once. The sums are the layers of " + C12_COUNTS + ", points.best")
    c12_layers_one_gate_per_qubit: Tagged = Stated((('potential', 12307, 2525), ('step', 13053, 2647),
        ('orbital_step', 3028, 2853), ('symmetric_reflection', 579, 477), ('zero_reflection', 6, 6)),
        C12_SPLIT + ", layers.exclusive", "a qubit takes part in one non-Clifford operation per layer. The sums are the "
        "layers of " + C12_COUNTS + ", points['best, one gate per qubit and layer']")
    c12_register: Tagged = Stated((('potential', 579), ('kinetic', 185), ('preparation', 600), ('reflection', 290)),
        C12_COUNTS + ", points.best.LQ", "qubits live in each part of the shot, the 108 position qubits included. The "
        "register is the largest. Potential: 108 + control + 458 held + 12 synthesis. Preparation: 108 + 8 + four "
        "species x (12 gradient + 108 lookup + 1)")
    # Model and energies of the target study. They enter only the rotation angles and the printed text.
    c12_couplings: Tagged = Stated((('t', 10.5794), ('s', 0.3), ('s3', 0.44), ('c2', -35.56), ('c3', 19.35)),
        C12_HAMILTONIAN + ", parameters", "MeV. c2 and c3 fitted to 3H = -8.48 on 8^3 and 4He = -28.96 on 6^3, s3 "
        "chosen to put 12C at its measured energy")
    c12_energy_fixed_node: Tagged = Assumed(-92.35172, "COMPUTED record: fixed-node energy of 12C on 8^3 with 12 "
        "determinants, MeV. An upper bound up to statistics and population bias",
        C12_DIR + "c12_target_study/fn_target.jsonl, tag c12_t44_K12, E_FN")
    c12_energy_error: Tagged = Assumed(0.51, "COMPUTED record: block error of that energy, MeV",
                                       C12_DIR + "c12_target_study/traces.json, c12_t44_K12, E['0.3'][1]")
    be8_energy_fixed_node: Tagged = Assumed(-58.28776, "COMPUTED record: fixed-node energy of 8Be on 8^3 with 4 "
        "determinants, MeV. Block error 0.13 (traces.json, be8_t44_K4). With twice the exact 4He energy, 8Be is bound "
        "by 1.65(13), printed 1.6 (card MD1223-97-7)",
        C12_DIR + "c12_target_study/fn_target.jsonl, tag be8_t44_K4, E_FN")
    he4_energy_exact: Tagged = Assumed(-28.32019081, "COMPUTED record: exact 4He energy on 8^3 with the frozen couplings, "
                                       "MeV", C12_DIR + "c12_target_study/he4_L8.json, E0")


# Card R4-ch02-N02 (2026-12-21), a RECORD since MD1223-97 (2026-12-25): the second error rate of the triton target,
# "<~ 1.5e-10 to hold the fault bias below +-0.02". The 12C target prints no such rate, because no exact 12C
# correlator exists. Assumption (fault_bias_tolerance above): a hard fault randomizes the Hadamard ancilla. A shot
# has a fault with probability p = N_T eps_l to first order, so the measured mean is (1 - p) C and the complex fault
# bias is p |C|. Holding it below eta needs eps_l <= eta / (|C| N_T) at each time. |C| is the exact finite-volume
# correlator of the study, applications/ch02_neutrino_nucleus/2033_model_study/triton_results.json (rows at
# dt = 0.002, key 'exact', by step count). The test compares these constants with that file. Using |C| for one
# component is conservative, since |Re C| and |Im C| are at most |C|.
TRITON_EXACT_CORRELATOR = {25: (0.8770216686677054, -0.33754379946385143),     # tau = 0.05 MeV^-1
                           50: (0.666322244710466, -0.5301204101711212),       # tau = 0.10
                           100: (0.26461165649797885, -0.5925906468155218)}    # tau = 0.20


def fault_bias_eps_l(eta, c_abs, n_t):
    """Largest eps_l that keeps the fault bias N_T eps_l |C| below eta (card R4-ch02-N02, 2026-12-21)."""
    return eta / (c_abs * n_t)


def shots_for(eta, m, alpha=.05):
    """Repetitions per estimate for m bounded estimates at absolute tolerance eta and simultaneous failure
    probability alpha (app01 Eq. Nshot)."""
    return math.ceil(2*math.log(2*m/alpha)/eta**2)


def counts(era, steps):
    """(rotations, ccx, other exact T) of the complete 2028 circuit or of the triton record with `steps` steps.
    MD1223-97 (2026-12-25): the triton key was '2033'. The 12C target is composed in c12_shot."""
    if era == '2028':
        # Independent gate recount: initial + 8 preparation layers + insertion/evolution.
        return 646+91*steps, 1208+172*steps, 456+48*steps
    if era == 'triton':
        return (2**20-1+21+432+58752*steps+9504*(steps+1)+1,
                6*63*11*7+3*216*2*17+432*20+256+32, 0)
    raise ValueError(era)


# Toffoli items of the triton allowance (triton_resources.py): (ccx in the allowance, controls of the C^nX or None).
# A C^nX clean ladder is 2n - 3 ccx: n - 2 ANDs into scratch, one in-place Toffoli, n - 2 unitary uncomputes. Under
# R1 (2026-12-20) it is n - 1 ANDs (the last into a spare, copied out by CNOT) with every AND erased by measurement:
# (n - 1) x 4 T. C^5X needs 4 and C^10X 9 of the 10 clean scratch qubits, one ladder at a time: no extra qubit.
# The label erase, sort and spin decode have no ladder split in the study: each ccx at 4 T.
TOFFOLI_ITEMS_TRITON = (('translations', 6*63*11*7, 5), ('occupation_write', 3*216*2*17, 10),
                        ('neutron_label_erase', 432*20, None), ('neutron_sort', 256, None), ('spin_decode', 32, None))


def toffoli_T(era, steps, convention='and'):
    """T of the Toffolis of one circuit. 'and' (report, ruling R1 2026-12-20): 2028, every ccx of the circuit is
    an AND into a clean workspace qubit or its erasure (counts.json), so ccx / 2 ANDs at 4 T and the erasures at 0 T;
    triton, TOFFOLI_ITEMS_TRITON. 'textbook': every ccx at 7 T (the study files' convention)."""
    nt = counts(era, steps)[1]
    if convention == 'textbook':
        return toffoli_t(nt, 'textbook')
    if convention != 'and':
        raise ValueError(convention)
    if era == '2028':
        return toffoli_t(nt / 2, 'and')
    tot = 0
    for _, ccx, n in TOFFOLI_ITEMS_TRITON:
        tot += toffoli_t(ccx // (2*n - 3) * (n - 1), 'and') if n else toffoli_t(ccx, 'and')
    return tot


def circuit(a, era, steps, convention='report', toffoli_convention='and'):
    """T count of the complete 2028 circuit or of the triton record with `steps` evolution steps.

    convention='report'  (headline since the 2026-10-12 ruling) randomized synthesis at the report's R-TOL budget
                         eps_syn = 1e-2 per circuit, eps_R = sqrt(eps_syn/N_R), 1.15 log2(1/eps_R) + 9.2 T per rotation (E20)
    convention='coherent' the same BRS fit with coherently adding errors, eps_R = eps_syn/N_R (sensitivity)
    convention='study'   the chapter authors' leading Ross-Selinger count, 3 log2(N_R/delta) at delta = 0.005
                         (what the study files applications/ch02_neutrino_nucleus/{neutrino_feasibility,2033_model_study} record)
    toffoli_convention 'and' (report, R1/R2 2026-12-20) or 'textbook' (7 T per ccx, the study files' own totals).
    Returns (total T, T per rotation)."""
    nr,nt,nfixed=counts(era,steps)
    if convention=='study':
        if not 0<a.coherent_synthesis_allowance.lo<1:
            raise ValueError('coherent synthesis allowance must be between zero and one')
        rate=3*math.log2(nr/a.coherent_synthesis_allowance.lo)
    elif convention in ('report','coherent'):
        eps_r=eps_per_rotation(a.eps_syn.lo,nr,'incoherent' if convention=='report' else 'coherent')
        rate=t_per_rotation(eps_r,'rus')
    else:
        raise ValueError(convention)
    return nr*rate+toffoli_T(era,steps,toffoli_convention)+nfixed, rate


# Rotation layers of the triton circuit (card MD1223-08-N, 2026-12-23), re-derived from the term structure in
# applications/ch02_neutrino_nucleus/2033_model_study/layer_schedule.py and compared with its json by the tests. A
# layer of w commuting rotations takes ceil(w / m) rounds, with m = 437 in flight while loading (875 clean qubits,
# one parity and one synthesis qubit each) and m = 44 in the evolution. MD1223-97 (2026-12-25): was LAYERS_2033.
LAYERS_TRITON = {'loader': 2411,     # sum over k < 20 of ceil(2^k / 437); the 21 centre-of-mass rotations run beside it
                 'current': 11,      # ceil(432 / 44) mode phases, then the reference-energy phase
                 'transform': 684,   # one way: 3 directions x 228, 144 six-mode blocks each of 15 Givens in 9 layers
                 'momentum': 40,     # 2 rotations on each of 864 modes
                 'potential': 220}   # 11 in-place layers of 4 rotations per site on 216 sites


def depth_triton(a, steps):
    """T-depth and measurement layers of the triton circuit with `steps` steps on its register, by the layer
    schedule of the module docstring. A step holds two transforms, the momentum phases and one potential layer, and
    the merged half-layers leave steps + 1 potential layers. The preparation's ANDs run in series and are erased by
    measurement, one layer each. reaction_time_s is the shot's reaction-limited time (common.REACTION_TIME_S per T
    layer, common.MEAS_LAYER_TIME_S per measurement layer). MD1223-97 (2026-12-25): was depth_2033."""
    x=LAYERS_TRITON
    rot=x['loader']+x['current']+steps*(2*x['transform']+x['momentum'])+(steps+1)*x['potential']
    ands=round(toffoli_T('triton',steps)/T_PER_TOFFOLI['and'])
    t_depth=rot*circuit(a,'triton',steps)[1]+ands
    return {'rotation_layers':rot,'and_layers':ands,'t_depth':t_depth,'meas_layers':ands,
            'reaction_time_s':t_depth*REACTION_TIME_S+ands*MEAS_LAYER_TIME_S}


def _circuit_record(a, era, steps):
    """Counts of the 2028 circuit or of the triton record at each of `steps`, with the comparison conventions."""
    costs=[circuit(a,era,n)[0] for n in steps]
    cost,rate=circuit(a,era,steps[-1]);nr,nt,nfixed=counts(era,steps[-1])
    study_cost=circuit(a,era,steps[-1],'study')[0]                       # rescaled to 4 T per AND (R2)
    return dict(rotations=nr,toffolis=nt,fixed_T=nfixed,
                eps_rotation=eps_per_rotation(a.eps_syn.lo,nr,'incoherent'),t_per_rotation=rate,
                synthesis_convention='randomized BRS fit at eps_syn = 1e-2 per circuit (E20, R-TOL; ruling 2026-10-12)',
                study_T_per_shot=study_cost,
                study_T_per_shot_at_7T=circuit(a,era,steps[-1],'study','textbook')[0],   # the study files' own total
                toffoli_T=toffoli_T(era,steps[-1]),study_T_per_rotation=circuit(a,era,steps[-1],'study')[1],
                coherent_T_per_shot=circuit(a,era,steps[-1],'coherent')[0],study_over_report=study_cost/cost,
                steps=steps,costs_by_time=costs,costs_by_time_study=[circuit(a,era,n,'study')[0] for n in steps],
                register_study=REGISTER_STUDY[era],rus_ancilla=SYNTHESIS_QUBITS*RUS_ANCILLA)


def triton_check(a):
    """RECORD (MD1223-97, 2026-12-25): the fully mobile triton on 6^3 in the occupation encoding, the 2033 target
    until that date. The chapter printed its register and count (909 LQ, 2.07e8 T) and its exact biases as the check
    of the product formula until card R6-ch02-04 (2026-12-25). The numbers are those the model exported for '2033'
    before: counts, the layer schedule of card MD1223-08-N, the serial walls and the fault-bias error rate of card
    R4-ch02-N02. Returns a dict, which model(a, '2033') carries with every key prefixed by triton_check_."""
    steps=(25,50,100)
    out=_circuit_record(a,'triton',steps)
    costs=out['costs_by_time'];cost=costs[-1]
    lq=REGISTER_STUDY['triton']+SYNTHESIS_QUBITS*RUS_ANCILLA            # 909 (CIRC1118-3)
    repetitions=shots_for(.02,6);campaign=6*repetitions
    volume=2*repetitions*sum(costs)
    tg=a.t_gate_s.lo; t0=a.shot_overhead_s.lo
    # MD1223-08-N (2026-12-23): the layer schedule. Each shot is charged at its own step count.
    depth=[depth_triton(a,n) for n in steps]
    shot=[max(c*tg,d['reaction_time_s'])+t0 for c,d in zip(costs,depth)]
    wall_campaign=2*repetitions*sum(shot)
    floor=2*repetitions*sum(d['reaction_time_s'] for d in depth)       # D_T + D_M, as in Chs. 5, 6 and 10
    dx=depth_exports(cost,depth[-1]['t_depth'],campaign,a.t_gate_s,a.shot_overhead_s)
    out.update({k:dx[k] for k in ('t_per_shot','t_depth_per_shot','f_star')})
    out.update(lq=lq,T_per_shot=cost,epsilon_l=a.fault_budget.lo/cost,
               shots_per_estimate=repetitions,campaign_shots=campaign,campaign_T=volume,
               depth_status='layer_schedule',floor_wall_s=(floor,floor),
               factories_for_1yr=(FACTORY_BASELINE*volume*tg/SECONDS_PER_YEAR,)*2,
               wall_campaign_s=(wall_campaign,)*2,wall_per_shot_s=shot[-1],wall_per_shot_by_time_s=shot,
               meas_layers_per_shot=depth[-1]['meas_layers'],rotation_layers=depth[-1]['rotation_layers'],
               t_depth_by_time=[d['t_depth'] for d in depth],
               f_star_by_time=[c/d['t_depth'] for c,d in zip(costs,depth)])
    # R4-ch02-N02 (2026-12-21): eps_l that holds the fault bias below eta at each time. The deepest circuit binds.
    eta=a.fault_bias_tolerance.lo
    c_abs=[math.hypot(*TRITON_EXACT_CORRELATOR[n]) for n in steps]                 # 0.9397, 0.8515, 0.6490
    eps_bias=[fault_bias_eps_l(eta,c,t) for c,t in zip(c_abs,costs)]               # 3.03e-10, 2.04e-10, 1.49e-10
    out.update(fault_bias_tolerance=eta,correlator_abs_by_time=c_abs,eps_l_fault_bias_by_time=eps_bias,
               eps_l_fault_bias=min(eps_bias),
               fault_bias_at_fault_budget=a.fault_budget.lo*c_abs[-1],          # 0.065 at eps_l = 0.1/N_T
               fault_bias_model='a hard fault randomizes the Hadamard ancilla: bias = N_T eps_l |C| '
                                '(first order, exact |C| of triton_results.json). Card R4-ch02-N02, 2026-12-21')
    nfirst=2*shots_for(.05,2)
    out.update(first_result_shots=nfirst,first_result_T=nfirst*costs[1],wall_first_result_s=(nfirst*shot[1],)*2)
    return out


# ---- 12C on 8^3 ----------------------------------------------------------------------------------------------------
# A bundle of gates is (rotations, ANDs, other exact T, T layers, measurement layers).

def _bundle(counted, layers=(0, 0), times=1):
    c = dict(counted)
    return (times*c['rotations'], times*c['ands'], times*c['fixed_T'], layers[0], layers[1])


def _mix(*terms):
    """Sum of k x bundle over the (k, bundle) terms."""
    return tuple(sum(k*g[i] for k, g in terms) for i in range(5))


def c12_amplification(w):
    """Rounds of amplitude amplification that raise a component of weight w to one, and the weight they reach
    (c12_circuit/prep.py rounds)."""
    theta = math.asin(math.sqrt(w))
    m = max(0, math.ceil(math.pi/(4*theta) - 0.5))
    return m, math.sin((2*m + 1)*theta)**2


def c12_filter(overlap2, gap, residual):
    """Cycles of the rodeo filter that leave an excited weight of at most `residual`, and their total evolution time
    in MeV^-1 (scoping.py rodeo)."""
    n = max(1, math.ceil(math.log(overlap2*residual/(1 - overlap2))/math.log(RODEO_SURVIVAL)))
    return n, n*0.8*3/gap


def c12_cycles_before_abort(n):
    """Expected cycles run by an attempt that starts in an excited state. It is rejected at the first outcome 1
    (scoping.py rodeo_cycles_before_abort)."""
    s = RODEO_SURVIVAL
    return sum(k*s**(k - 1)*(1 - s) for k in range(1, n + 1)) + n*s**n


def c12_shot(a, case='central', layers='fan_out'):
    """The 12C shot composed from the layers of the gate lists, as c12_circuit_counts.py shot composes it.

    case    'central', or 'unfavorable' / 'favorable' with overlap, gap and step together at that end.
    layers  'fan_out': operations that only read a qubit share a layer (c12_layers). 'one_gate_per_qubit': a qubit
            enters one non-Clifford gate per layer (c12_layers_one_gate_per_qubit). The counts are the same.

    Preparation: 2m + 1 loaders of the four species, m reflections about the symmetric sector and about zero, and the
    phase gradient states, with m the amplification rounds. Filter: the two branches of the control run forward and
    backward, so half the filter steps suffice, with one more step and one more potential layer per cycle and two
    phase rotations per cycle. Evolution to tau: ceil(tau / step) steps and one potential layer, with the step
    shortened to a whole number of steps in 0.20 MeV^-1.

    An attempt that starts in an excited state is rejected at its first failing filter cycle. An accepted shot thus
    costs 1 / overlap squared attempts on average: the complete circuit once and the average failed attempt
    (preparation and the cycles before the abort) 1 / overlap squared - 1 times.

    A run takes max(N_T t_gate, D_T t_r + D_M t_r), and every attempt adds the shot overhead. The study takes the
    larger for each part of the shot. The two agree here except for the insertions (64 us per accepted shot),
    because the same side binds in every other part."""
    k = {'central': None, 'unfavorable': 0, 'favorable': 1}[case]
    overlap2, gap, step_in = (mid.lo if k is None else ends.value[k] for mid, ends in (
        (a.c12_overlap2, a.c12_overlap2_ends), (a.c12_gap_mev, a.c12_gap_mev_ends), (a.c12_step, a.c12_step_ends)))
    lay = {name: (t, m) for name, t, m in
           {'fan_out': a.c12_layers, 'one_gate_per_qubit': a.c12_layers_one_gate_per_qubit}[layers].value}
    V = _bundle(a.c12_potential_layer.value, lay['potential'])
    K = _bundle(a.c12_kinetic_layer.value)
    step = _mix((1, V), (1, K))[:3] + lay['step']
    loader = _bundle(a.c12_orbital_step.value, lay['orbital_step'], times=C12_SPECIES)   # four species at once
    refl = _mix((1, _bundle(a.c12_symmetric_reflection.value, lay['symmetric_reflection'])),
                (1, _bundle(a.c12_zero_reflection.value, lay['zero_reflection'])))
    rounds, reached = c12_amplification(a.c12_reference_weight.lo)
    prep = _mix((2*rounds + 1, loader), (rounds, refl), (1, (C12_GRADIENT_ROTATIONS, 0, 0, 0, 0)))
    dt = TAUS_C12[-1]/math.ceil(TAUS_C12[-1]/step_in - 1e-9)        # a whole number of steps in the longest time
    cycles, t_filter = c12_filter(overlap2, gap, a.c12_filter_residual.lo)
    filter_steps = math.ceil(t_filter/dt - 1e-9)
    steps_run = math.ceil(filter_steps/2) + cycles
    filt = _mix((steps_run, step), (cycles, V), (1, (2*cycles, 0, 0, a.c12_rotation_t_layers.lo*cycles, 0)))
    ins = (0, 0, a.c12_insertion_t.lo, a.c12_insertion_t_layers.lo, 0)
    ev_steps = [math.ceil(t/dt - 1e-9) for t in TAUS_C12]
    ev = [_mix((n, step), (1, V)) for n in ev_steps]
    complete = [_mix((1, prep), (1, filt), (1, ins), (1, e)) for e in ev]
    deep = complete[-1]
    eps_r = eps_per_rotation(a.eps_syn.lo, deep[0], 'incoherent')
    c_t = t_per_rotation(eps_r, 'rus')                                # one rate per shot, set by the deepest circuit
    tg, t0 = a.t_gate_s.lo, a.shot_overhead_s.lo

    def T(g):
        return g[0]*c_t + toffoli_t(g[1], 'and') + g[2]

    def depth_s(g):
        return g[3]*REACTION_TIME_S + g[4]*MEAS_LAYER_TIME_S

    def run_s(g):
        return max(T(g)*tg, depth_s(g))

    attempts = 1/overlap2
    failed = _mix((1, prep), (c12_cycles_before_abort(cycles)/cycles, filt))
    expected_T = [(attempts - 1)*T(failed) + T(c) for c in complete]
    wall_accepted = [(attempts - 1)*run_s(failed) + run_s(c) + attempts*t0 for c in complete]
    depth_accepted = [(attempts - 1)*depth_s(failed) + depth_s(c) for c in complete]
    # Card R6-ch02-02 (2026-12-25): the first result holds the campaign tolerance, both components at one time with
    # 95% simultaneous coverage over those two estimates. Was 2*shots_for(.05, 2) = 7,012 accepted shots.
    # Card R12-ch02-01 (2026-12-29): that time is the first, tau = 0.04 (was 0.10, index 1).
    per_estimate = shots_for(CAMPAIGN_TOLERANCE, 6); first = 2*shots_for(CAMPAIGN_TOLERANCE, 2)
    study_rate = 3*math.log2(deep[0]/a.coherent_synthesis_allowance.lo)
    return dict(
        case=case, layers=layers, overlap2=overlap2, gap_mev=gap, step_input=step_in, step=dt,
        amplification_rounds=rounds, amplification_reached=reached, filter_cycles=cycles, filter_time=t_filter,
        filter_steps=filter_steps, filter_steps_run=steps_run, evolution_steps=ev_steps,
        potential_layers=steps_run + cycles + ev_steps[-1] + 1, kinetic_layers=steps_run + ev_steps[-1],
        rotations=deep[0], ands=deep[1], fixed_T=deep[2], eps_rotation=eps_r, t_per_rotation=c_t,
        T_potential_layer=T(V), T_kinetic_layer=T(K), T_step=T(step), T_loader=T(loader), T_reflections=T(refl),
        T_preparation=T(prep), T_filter=T(filt), T_insertions=T(ins), T_evolution=T(ev[-1]), T_shot=T(deep),
        T_by_time=[T(c) for c in complete], T_failed_attempt=T(failed), attempts_per_accepted_shot=attempts,
        T_expected_by_time=expected_T, t_layers=deep[3], meas_layers=deep[4],
        t_layers_by_part=dict(preparation=prep[3], filter=filt[3], insertions=ins[3], evolution=ev[-1][3]),
        meas_layers_by_part=dict(preparation=prep[4], filter=filt[4], insertions=ins[4], evolution=ev[-1][4]),
        run_T_count_s=T(deep)*tg, run_depth_s=depth_s(deep), t_count_limited=T(deep)*tg >= depth_s(deep),
        wall_accepted_by_time_s=wall_accepted, depth_accepted_by_time_s=depth_accepted,
        shots_per_estimate=per_estimate, campaign_shots=6*per_estimate, first_result_shots=first,
        first_result_T=first*expected_T[0], wall_first_result_s=first*wall_accepted[0],
        campaign_T=2*per_estimate*sum(expected_T), wall_campaign_s=2*per_estimate*sum(wall_accepted),
        floor_campaign_s=2*per_estimate*sum(depth_accepted),
        study_T_per_rotation=study_rate, study_T_per_shot=deep[0]*study_rate + toffoli_t(deep[1], 'and') + deep[2])


def _model_2028(a):
    era='2028';steps=(2,4,6)
    lq=REGISTER_STUDY[era]+SYNTHESIS_QUBITS*RUS_ANCILLA     # 37 (CIRC1118-3)
    rec=_circuit_record(a,era,steps)
    cost=rec['costs_by_time'][-1];rate=rec['t_per_rotation'];nr,nt,nfixed=counts(era,steps[-1])
    repetitions=shots_for(.02,6)
    campaign=6*repetitions
    # The 2028 box quotes a conservative deepest-shot bound for the campaign volume.
    volume=campaign*cost
    tg=a.t_gate_s.lo; t0=a.shot_overhead_s.lo
    # Ruling 2026-10-12 (2): serial T-count walls on one machine (1 us per T + 0.1 ms per shot).
    wall_campaign=volume*tg+campaign*t0
    inter={key:None for key in DEPTH_EXPORTS}
    inter.update(rec)
    inter.update(t_per_shot=(cost,cost),depth_status='serial_t_count_bound',
                 wall_campaign_s=(wall_campaign,wall_campaign),wall_per_shot_s=cost*tg+t0,
                 shots_per_estimate=repetitions,campaign_shots=campaign,campaign_T=volume,
                 campaign_T_scope='deepest-shot upper estimate',
                 complete_circuit=True,exact_synthesis=False)
    # CIRC1118-4 / AUD1121-1 (2026-11-21), ruling 2026-12-20: the explicit circuit's depth-bound campaign wall
    # (circuits/ch02_four_nucleon/counts.json depth_exports wall_s: shots x (max(N_T t_gate, D_R t_r) + t_0), D_R the
    # reaction depth with each AND as one layer or as Gidney's gadget, each measured erasure one layer). Constants,
    # since the paper test tree has no circuits/. Was 4.6-7.2 h at 7 T per Toffoli without measurement layers.
    inter.update(wall_campaign_depth_s=CIRCUIT_DEPTH_WALL_2028_S,reaction_depth_2028=CIRCUIT_REACTION_DEPTH_2028,
                 wall_campaign_depth_s_superseded_2026_12_20=(16570.20965245071,25908.872258314903))
    status=CircuitStatus.COMPILED
    src='applications/ch02_neutrino_nucleus/neutrino_feasibility/LARGER_BOX.md'
    breakdown=(Primitive('rotations',nr,rate,status,src,'randomized BRS synthesis at eps_R = sqrt(1e-2/N_R) (ruling 2026-10-12); '
                         'the study files price the same rotations coherently at 3 log2(N_R/0.005)'),
               Primitive('Toffoli',nt,toffoli_T(era,steps[-1])/nt,status,src,
                         'per ccx: temporary ANDs at 4 T, measured erasures at 0 T (ruling R1 2026-12-20)'),Primitive('fixed_T',nfixed,1,status,src))
    return Result(era=era,lq=(lq,lq),hard_ops=(cost,cost),breakdown=breakdown,
                  intermediates=inter,shots=(campaign,campaign),wall_time_s=(wall_campaign,wall_campaign),
                  epsilon_l=(a.fault_budget.lo/cost,)*2,
                  notes=('Complete correlator; classically checkable finite-volume model. '+WALL_NOTE[era],))


def _model_2033(a):
    """12C on 8^3 (cards MD1223-97-1 to -7 and MD1223-98-1, 2026-12-25). Was the triton, now triton_check."""
    c=c12_shot(a);unfav=c12_shot(a,'unfavorable');fav=c12_shot(a,'favorable')
    serial=c12_shot(a,layers='one_gate_per_qubit')
    register=dict(a.c12_register.value)
    lq=max(register.values())                                            # 600: the preparation holds the most qubits
    cost=c['T_shot'];tg=a.t_gate_s.lo
    campaign=c['campaign_shots']
    dx=depth_exports(cost,c['t_layers'],campaign,a.t_gate_s,a.shot_overhead_s)
    couplings=dict(a.c12_couplings.value)
    e12,e8,e4=a.c12_energy_fixed_node.lo,a.be8_energy_fixed_node.lo,a.he4_energy_exact.lo
    inter={k:dx[k] for k in ('t_per_shot','t_depth_per_shot','f_star')}
    inter.update(
        depth_status='layer_schedule',instance='12C on a periodic 8^3 lattice, first quantization',
        # register
        register_by_part=register,position_qubits=C12_POSITION_QUBITS,workspace_qubits=lq-C12_POSITION_QUBITS,
        occupation_encoding_qubits=C12_SPECIES*C12_SIDE**3,
        # the deepest circuit and its parts
        rotations=c['rotations'],ands=c['ands'],fixed_T=c['fixed_T'],eps_rotation=c['eps_rotation'],
        t_per_rotation=c['t_per_rotation'],
        synthesis_convention='randomized BRS fit at eps_syn = 1e-2 per circuit (E20, R-TOL; ruling 2026-10-12)',
        amplification_rounds=c['amplification_rounds'],amplification_reached=c['amplification_reached'],
        filter_cycles=c['filter_cycles'],filter_steps=c['filter_steps'],filter_steps_run=c['filter_steps_run'],
        steps=tuple(c['evolution_steps']),step=c['step'],potential_layers=c['potential_layers'],
        kinetic_layers=c['kinetic_layers'],
        T_potential_layer=c['T_potential_layer'],T_kinetic_layer=c['T_kinetic_layer'],T_step=c['T_step'],
        T_preparation=c['T_preparation'],T_filter=c['T_filter'],T_insertions=c['T_insertions'],
        T_evolution=c['T_evolution'],T_evolution_with_insertions=c['T_evolution']+c['T_insertions'],
        share_preparation=c['T_preparation']/cost,share_filter=c['T_filter']/cost,
        share_evolution_with_insertions=(c['T_evolution']+c['T_insertions'])/cost,
        costs_by_time=c['T_by_time'],
        # the coherent leading Ross-Selinger count of app01 Eq. nu_synthesis, with the same ANDs and exact T
        study_T_per_rotation=c['study_T_per_rotation'],study_T_per_shot=c['study_T_per_shot'],
        study_over_report=c['study_T_per_shot']/cost,
        # heralded preparation: accepted shots
        attempts_per_accepted_shot=c['attempts_per_accepted_shot'],T_failed_attempt=c['T_failed_attempt'],
        T_expected_by_time=c['T_expected_by_time'],T_per_accepted_shot=c['T_expected_by_time'][-1],
        wall_accepted_by_time_s=c['wall_accepted_by_time_s'],wall_per_accepted_shot_s=c['wall_accepted_by_time_s'][-1],
        wall_per_shot_s=max(c['run_T_count_s'],c['run_depth_s'])+a.shot_overhead_s.lo,
        shots_per_estimate=c['shots_per_estimate'],campaign_shots=campaign,campaign_T=c['campaign_T'],
        campaign_T_scope='expected T of the accepted shots at their own times, failed attempts included',
        first_result_shots=c['first_result_shots'],first_result_T=c['first_result_T'],
        wall_first_result_s=(c['wall_first_result_s'],)*2,wall_campaign_s=(c['wall_campaign_s'],)*2,
        # depth: T layers and measurement layers of the deepest circuit, and the depth bound of the campaign
        meas_layers_per_shot=c['meas_layers'],reaction_layers_per_shot=c['t_layers']+c['meas_layers'],
        t_layers_by_part=c['t_layers_by_part'],meas_layers_by_part=c['meas_layers_by_part'],
        t_per_reaction_layer=cost/(c['t_layers']+c['meas_layers']),
        run_T_count_s=c['run_T_count_s'],run_depth_s=c['run_depth_s'],t_count_limited=c['t_count_limited'],
        floor_wall_s=(c['floor_campaign_s'],)*2,
        factories_for_1yr=(FACTORY_BASELINE*c['campaign_T']*tg/SECONDS_PER_YEAR,)*2,
        # sensitivities the chapter prints
        wall_campaign_unfavorable_s=unfav['wall_campaign_s'],wall_campaign_favorable_s=fav['wall_campaign_s'],
        T_per_shot_unfavorable=unfav['T_shot'],T_per_shot_favorable=fav['T_shot'],
        t_count_limited_unfavorable=unfav['t_count_limited'],
        wall_campaign_one_gate_per_qubit_s=serial['wall_campaign_s'],
        wall_first_result_one_gate_per_qubit_s=serial['wall_first_result_s'],
        reaction_layers_one_gate_per_qubit=serial['t_layers']+serial['meas_layers'],
        # inputs and their status
        overlap2=(a.c12_overlap2.lo,)+a.c12_overlap2_ends.value,gap_mev=(a.c12_gap_mev.lo,)+a.c12_gap_mev_ends.value,
        step_input=(a.c12_step.lo,)+a.c12_step_ends.value,reference_weight=a.c12_reference_weight.lo,
        input_status='overlap extrapolated from computed values, gap estimated, step computed for exact cases with '
                     'A = 3 to 10 and estimated for 12C, weight computed. None is a bound for 12C',
        couplings=couplings,momentum_units=C12_MOMENTUM_UNITS,
        momentum_transfer_mev=C12_MOMENTUM_UNITS*2*math.pi*HBARC_MEV_FM/(C12_SIDE*A_FM),
        # records of c12_step_study and c12_momentum_study (card MD1223-98-1): the bias of the product formula at the
        # step of the shot, and the size of the signal at the momentum of the insertion
        step_bias_allowance=a.c12_step_bias_allowance.lo,step_exact_cases=a.c12_step_exact_cases.lo,
        step_exact_nucleons=a.c12_step_exact_nucleons.value,
        step_bias_largest_exact=a.c12_step_exact_coefficient.lo*c['step']**2,
        step_bias_c12_estimate=(a.c12_step_coefficient.lo*c['step']**2,
                                a.c12_step_coefficient_unfavorable.lo*c['step']**2),
        step_status='computed for exact cases with A = 3 to 10, estimated for 12C from fixed-node inputs. Not a bound',
        static_strength=a.c12_static_strength.lo,static_strength_error=a.c12_static_strength_error.lo,
        elastic_strength_limit=a.c12_elastic_limit.lo,inelastic_strength=a.c12_inelastic_strength.lo,
        inelastic_strength_range=a.c12_inelastic_strength_ends.value,
        tolerance_over_inelastic_strength=CAMPAIGN_TOLERANCE/a.c12_inelastic_strength.lo,
        # card R9-ch02-03 (2026-12-28): a fault that randomizes the Hadamard qubit shrinks C by the expected faults
        # per shot, fault_budget = 0.1. With |C| at most the upper end of the strength this is the printed 0.019
        fault_shrink_at_budget=a.fault_budget.lo*a.c12_inelastic_strength_ends.value[1],
        # records of c12_signal_study (card R7-ch02-01): the signal at the measured times
        signal_floor_first_time=a.c12_signal_floor.lo,signal_fitted_range=a.c12_signal_fitted_range.value,
        tolerance_over_fitted_signal=tuple(CAMPAIGN_TOLERANCE/x for x in reversed(a.c12_signal_fitted_range.value)),
        box_fm=C12_SIDE*A_FM,times_fm_per_c=[t*HBARC_MEV_FM for t in TAUS_C12],
        c12_energy_mev=e12,c12_energy_error_mev=a.c12_energy_error.lo,c12_below_three_he4_mev=3*e4-e12,
        be8_bound_against_two_he4_mev=2*e4-e8,
        complete_shot_counted=True,compiled_as_one_circuit=False,exact_synthesis=False,
        clifford_routing_counted=False,fault_bias_error_rate=None)
    inter.update({'triton_check_'+k:v for k,v in triton_check(a).items()})
    n_rounds=c['amplification_rounds'];n_cyc=c['filter_cycles']
    done=CircuitStatus.COMPILED;est=CircuitStatus.SCALING
    layers_of='The number of layers follows from the estimated gap and overlap and from the step'
    breakdown=(
        Primitive('potential layer',c['potential_layers'],c['T_potential_layer'],done,C12_COUNTS,
                  'gate list of one layer, 4,160 ANDs and 397 rotations. Phase checked against the site sum on 4,000 '
                  'configurations, and one step by state vector on small cases. '+layers_of),
        Primitive('kinetic layer',c['kinetic_layers'],c['T_kinetic_layer'],done,C12_COUNTS,
                  'gate list of one layer, 194 ANDs, 22 rotations and 504 T. '+layers_of),
        Primitive('reference loader, four species',2*n_rounds+1,c['T_loader'],done,C12_COUNTS,
                  'gate list by table lookup, tested by its tables and angles, gate by gate on 3 and 4 qubits only. '
                  'The loader was tested on the older orbitals'),
        Primitive('reflections of one amplification round',n_rounds,c['T_reflections'],done,C12_COUNTS,
                  'gate lists, tested for each group factor and not for the product as a state vector'),
        Primitive('phase gradient states',C12_GRADIENT_ROTATIONS,c['t_per_rotation'],est,C12_COUNTS,
                  'counted as 48 rotations, not built'),
        Primitive('filter phase rotations',2*n_cyc,c['t_per_rotation'],est,C12_COUNTS,'counted, two per filter cycle'),
        Primitive('current insertions',1,c['T_insertions'],est,C12_COUNTS,
                  'estimated: two controlled exp(i q x) at three units of momentum, each a controlled T cubed, S cubed '
                  'and Z. Not built'))
    return Result(era='2033',lq=(lq,lq),hard_ops=(cost,cost),breakdown=breakdown,
                  intermediates=inter,shots=(campaign,campaign),wall_time_s=inter['wall_campaign_s'],
                  epsilon_l=(a.fault_budget.lo/cost,)*2,
                  notes=('12C charge correlator on 8^3 in first quantization. Shots are accepted shots of a heralded '
                         'preparation, and the T totals and walls include the failed attempts. '+WALL_NOTE['2033'],
                         'The layers are gate lists tested by state vector on small cases, and the shot totals are '
                         'counted from them. The insertions are estimated. Overlap and gap are estimates. The step is '
                         'computed for exact cases with A = 3 to 10 and estimated for 12C. None is a bound for 12C. '
                         'The complete shot is not compiled as one circuit, and Clifford gates, routing and fan-out '
                         'are not counted.',
                         'No exact 12C correlator exists on 8^3, and its strength is a fixed-node estimate. The step '
                         'is checked on exact cases with A = 3 to 10 and the circuits on 3H and 4He. The triton on '
                         '6^3 is kept as a record (triton_check_ keys).'))


def model(a,era):
    if era=='codesign':
        return legacy.model(a,era)
    if era=='2028':
        return _model_2028(a)
    if era=='2033':
        return _model_2033(a)
    raise ValueError(era)

CIRCUIT_DEPTH_WALL_2028_S=(16586.65205245071,16928.65397245072)   # 4.61 h, 4.70 h (counts.json depth_exports wall_s)
CIRCUIT_REACTION_DEPTH_2028=(10077.73174989704,10285.731749897046) # D_R: AND one layer / Gidney gadget, + 1,120 erasures

WALL_NOTE={'2028':'Walls are serial T-count bounds; no depth schedule.',
           '2033':'Walls follow a layer schedule of the gate lists of the layers. Every run is limited by its T-count.'}

# MD1223-97-4 (2026-12-25): 2033 was Published((909,909),(2.07e8,2.07e8),'app01:2033 complete mobile-triton correlator
# box ...',rel_tol=.005). The box prints two digits, 2.1e7, for the model's 2.134e7. MD1223-98-1 (2026-12-25): was
# 2.6e7 for 2.563e7 at step 0.003.
PUBLISHED={
    '2028':Published((37,37),(2.77e4,2.77e4),'app01:2028 complete four-nucleon correlator box (report synthesis convention, ruling 2026-10-12; 4 T per AND, 2026-12-20)',rel_tol=.005),
    '2033':Published((600,600),(2.1e7,2.1e7),'app01:2033 target box, 12C charge correlator on 8^3, first quantization (cards MD1223-97 and MD1223-98-1, 2026-12-25, report synthesis convention, 4 T per AND)',rel_tol=.02),
    'codesign':Published((800,1000),(9.5e12,2.8e13),'app01:longer-term carbon EVOLUTION scaling comparison (Ch. 3 string count, RV1118-2b)',rel_tol=.1),
}

def INSTANCE_ROWS(a,era,r):
    if era=='codesign':
        return [('12C converged-basis evolution scaling (incomplete circuit)',r.lq,r.hard_ops,
                 {'route':'chiral scaling','nucleus':'12C','t_note':'Evolution scaling, not complete response; no step-error validation'})]
    if era=='2028':
        return [('Four-nucleon charge correlator, 3^3, complete',r.lq,r.hard_ops,
                 {'nucleus':'4N','t_note':'Randomized BRS synthesis at eps_syn 1e-2 (report convention); complete circuit; '
                                          'walls are serial T-count bounds, no depth schedule'})]
    # MD1223-97 (2026-12-25): was 'Mobile triton charge response, 6^3, complete', nucleus '3H'
    extra={k:r.intermediates[k] for k in ('t_depth_per_shot','f_star','wall_first_result_s','wall_campaign_s')}
    return [('12C charge correlator, 8^3, first quantization',r.lq,r.hard_ops,
             {'nucleus':'12C','t_note':'Randomized BRS synthesis at eps_syn 1e-2 (report convention). Layers are gate lists, '
              'the shot totals are counted from them, and the complete shot is not compiled as one circuit. Heralded '
              'preparation with estimated overlap and gap. Walls from a layer schedule, limited by the T-count',**extra})]
