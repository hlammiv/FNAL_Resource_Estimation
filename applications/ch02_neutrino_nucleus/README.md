# Chapter 2: neutrino-nucleus response for DUNE

Model: `estimates/ch02_nu_nucleus.py` (benchmarks) and `estimates/ch02_legacy.py` (the longer-term converged-basis 12C scaling row).
Tests: `estimates/tests/test_ch02_nu_nucleus.py`, plus the per-chapter contract tests in `estimates/tests/test_common.py`.
Chapter text: `applications/app01_neutrino_nucleus.tex` in the report.

## 1. What is estimated

The observable is the real-time charge correlator
C(τ, q) = ⟨Ψ0| J†(q) e^{-i(H-E0)τ} J(q) |Ψ0⟩, measured by Hadamard tests at three specified times, real and imaginary parts.
A sampled time series of C determines a smeared inclusive response; the two costed deliverables are finite-volume model
benchmarks that can be checked classically, not physical cross sections.

| era | instance | lattice / model | register (LQ = logical qubits) |
|---|---|---|---|
| 2028 | four-nucleon charge correlator | one nucleon of each spin-isospin species, periodic 3^3 lattice, a = 1.4 fm, SU(4)-symmetric hopping t and contact couplings C0, D0 of arXiv:1911.06368; τ = 0.01, 0.02, 0.03 MeV^-1 (2, 4, 6 steps) | 37 LQ: 24 position, 11 clean workspace, 1 synthesis, 1 Hadamard |
| 2033 | 12C charge correlator | three nucleons of each spin-isospin species, periodic 8^3 lattice, a = 1.4 fm, first quantization. SU(4)-symmetric two- and three-body contacts smeared over nearest neighbors (t = 10.5794, c2 = -35.56, c3 = 19.35 MeV, s = 0.3, s3 = 0.44). Charge insertion at three units of lattice momentum, q = 3π/(4a) = 332 MeV. τ = 0.04, 0.10, 0.20 MeV^-1 (10, 25, 50 steps of Δτ = 0.004; the first time was 0.05 until card R7-ch02-02, 2026-12-25) | 600 LQ: 108 position plus 492 workspace, synthesis and Hadamard |
| check of the 2033 method (record) | fully mobile three-nucleon (triton) charge response | one proton and two neutrons, periodic 6^3 lattice, occupation encoding, singlet/triplet two-body contacts plus a three-body contact fitted in the 6^3 box; τ = 0.05, 0.10, 0.20 MeV^-1 (25, 50, 100 steps of Δτ = 0.002) | 909 LQ: 864 occupation modes plus 45 workspace/measurement |
| codesign | converged-basis 12C evolution scaling | second-quantized chiral NN+3N in N_orb = 150-200 orbitals, two-body Pauli strings per step counted as in Ch. 3 (1.37e9 to 3.96e9), 200 steps | 800-1000 LQ |

Each benchmark headline is the deepest complete executed circuit: fresh preparation, current insertion,
controlled evolution and measurement. The 2028 preparation is deterministic. The 2033 preparation is heralded: a
reference determinant, 84 rounds of amplitude amplification onto zero momentum and cubic-scalar symmetry, and a filter
onto the ground state. Its shots are thus accepted shots, and the T totals and wall times hold the failed attempts.
The converged-basis 12C row is an evolution-only scaling comparison, not a complete response shot.

The 2033 target is 12C since cards MD1223-97-1 to -6 (2026-12-25). Until then it was the triton on 6^3. The triton
stays in the model as a record, `triton_check(a)`. The chapter printed its count and its exact biases as the check of
the product formula until card R6-ch02-04 (2026-12-25). `model(a, '2033')` carries it under keys that start with
`triton_check_`.

Card MD1223-98-1 (2026-12-25) changed two inputs of the 12C target. The charge insertion moved from one unit of lattice
momentum (111 MeV) to three (332 MeV), where the signal is inelastic. The step moved from 0.003 MeV^-1 (0.002 to 0.005)
to 0.004 (0.003 to 0.005). Both rest on `c12_step_study/` and `c12_momentum_study/`. The numbers below are those of
the new inputs: 2.13e7 T per shot (was 2.56e7), campaign 55 d (64 d). The first result was then 2.3 d (2.7 d).

Card R6-ch02-02 (2026-12-25) set the first result of the 12C target to the campaign tolerance 0.02, still Re and Im at
τ = 0.04 (0.10 until card R12-ch02-01, 2026-12-29) with 95% simultaneous coverage over those two estimates. It is 43,822 accepted shots, 1.2403e+12 T and 14.4 d.
It was 7,012 shots at 0.05, 2.0137e+11 T and 2.33 d. The campaign and the 2028 benchmark did not change, and the triton
record keeps its first result at 0.05.

The register descriptions are from the chapter text, the triton row from the text before cards MD1223-97
(2026-12-25). The model carries the totals: 37 (the study register 36,
`REGISTER_STUDY`, plus one synthesis ancilla), 600 for 12C (`c12_register`, the largest of the four parts of the shot),
909 for the triton record, and 4 N_orb + 200 for converged-basis 12C.

Study folders of the 2033 target, each with its own README:

| folder | what it holds |
|---|---|
| `c12_target_study/` | the frozen Hamiltonian (`hamiltonian.json`), fixed-node energies, the gap, the overlap and the weight of the reference (`c12_target_inputs.json`) |
| `c12_circuit/` | the layers built as gate lists and tested, the shot counted from them (`c12_circuit_counts_target.json`), and the split of its layers into T layers and measurement layers (`c12_layer_split_target.json`) |
| `c12_step_study/` | the product-formula step with the frozen Hamiltonian: exact biases for A = 3 to 10, fixed-node inputs and the estimate for 12C, the static and elastic strength of 12C, and the count rerun at the step it proposes (`step_result.json`, `counts_step.json`). Adopted by the model since card MD1223-98-1, at 0.004 MeV^-1, the unfavorable end of the study's range: its 0.005 does not hold for exact 3H at the higher momenta of the next folder |
| `c12_momentum_study/` | the 12C charge signal against the lattice momentum (static, elastic and inelastic strength at 111 to 443 MeV), and the step at the higher momenta (`momentum_result.json`). Adopted by the model since card MD1223-98-1: the insertion at 332 MeV, the step 0.004 MeV^-1, and the records of the bias and of the strength that the chapter prints |
| `c12_signal_study/` | the size of the 12C correlator at the measured real times from the imaginary-time data of the momentum study: a floor of 0.077 at the first time, 0.04, no floor at 0.10 and 0.20, checked on five exact cases. The model holds the floor and the fitted range as records since card R7-ch02-01 (2026-12-25) |
| `c12_filter_study/` | two-level model of the rodeo filter: shift of C with redrawn times (at most 0.003), acceptance against a missed energy, cost of the energy scan (2-4% of the campaign) |
| `c12_refit_study/`, `c12_2033_study/`, `first_quantized_scoping/` | the earlier steps: refit of the couplings, step extrapolation from A = 3 and 4, and the first-quantized scoping with the rodeo filter |
| `2033_model_study/` | the triton record: construction, exact correlators, layer schedule |

## 2. How to run

From the repository root:

```
python -m estimates --chapter ch02                  # assumptions, resources.json rows, per-era exports
python -m estimates --chapter ch02 --intermediates  # also every intermediate the model records
pytest estimates/tests/test_ch02_nu_nucleus.py -q
python applications/ch02_neutrino_nucleus/dump_assumptions.py   # the tables in section 3
```

`--chapter ch02` prints three blocks. ASSUMPTIONS lists all 180 fields of `Assumptions` with value, provenance tag and
source. INSTANCES prints the three rows this chapter writes to `resources.json`. EXPORTS prints, per era, the model's
register and per-shot T against the value printed in the chapter's benchmark box and its tolerance (`[ok]` when they
agree). It then prints the shot count, ε_l (the per-operation hard-fault rate, section 4), the wall time and the depth/factory keys (`-` for 2028, see section 4), and the primitive breakdown whose sum is the
headline. Nothing is written to disk.

The test file has 30 test functions (32 cases). The five text tests compare the chapter text with the model and run only
from `sync_paper.sh`, which puts a paper checkout beside the package. They skip in this repository. The others all run
here: the study data they compare against (`neutrino_feasibility/`, `2033_model_study/`, `c12_circuit/`,
`c12_target_study/`, `c12_step_study/`, `c12_momentum_study/`) is in this folder. The register and per-shot T of each era are also pinned by
`test_model_reproduces_published[2]` in `test_common.py` (section 5).

## 3. Assumptions

`Assumptions` in `ch02_nu_nucleus.py` adds 39 fields to the 141 it inherits from `ch02_legacy.Assumptions`:
`coherent_synthesis_allowance` (Ross-Selinger comparison only), `fault_bias_tolerance` (card R4-ch02-N02, 2026-12-21,
read by the triton record only), the 24 inputs of the 12C target (cards MD1223-97, 2026-12-25), 11 records of the
step and momentum studies (card MD1223-98-1, 2026-12-25) and 2 records of the signal study (card R7-ch02-01,
2026-12-25). The table below is
the output of `dump_assumptions.py`, pasted
unedited. It groups the fields by which code path reads them, measured by running `model(a, era)` for each era on an object
that records attribute reads. Values are the Python value of each field; source strings are the code's own, verbatim; the
code's notes are printed for group A and are otherwise in `ch02_legacy.py`. Six Assumed fields cite an internal
decision record rather than a publication (`R1`, `R2`, `R3`, `E27`, `TRACKED_CHANGES.md`); read them as working
assumptions. Provenance: Cited (key) means a published source gives the value; Assumed is a working assumption; Stated-not-derived
means the chapter asserts the number without derivation.

Things to know before reading it:

- The 43 fields of group A enter the 2028 and 2033 numbers. The 2028 step counts, gate counts per step and register are
  literals in `counts` and `REGISTER_STUDY`, as are those of the triton record.
- Every 12C field names a file and a key of this folder as its source, and
  `test_c12_inputs_are_the_target_study_files`, `test_c12_layer_counts_are_the_gate_list_file` and
  `test_c12_layer_split_file` compare each value with that file. Overlap, gap and step are tagged Assumed. Overlap and
  gap are estimates of the target study. The step is computed for exact cases with A = 3 to 10 and estimated for 12C.
  None is a bound for 12C. The 11 records of the step and momentum studies (the allowance, the exact cases, the 12C
  estimate, the static strength and the elastic limit) and the 2 of the signal study (the floor of the correlator at
  the first time and the range of the fitted spectra at the other two) enter the printed text only, and
  `test_c12_step_and_signal_records_are_the_study_files` compares each with `momentum_result.json`,
  `step_result.json` and `signal_result.json`. The counts of the gate lists are tagged
  Stated-not-derived, because the model takes them from the file and does not rebuild the gate lists. The tests of
  `c12_circuit/` do that.
- Fields listed in `Assumptions._RECORD_FIELDS` hold named records (counts by name, couplings, energies) and are exempt
  from the positive-number check of `ch02_legacy.Assumptions`.
- Group C describes 4He, 12C and 40Ar instances that the chapter does not cost. Nothing exported reads these
  fields; they remain because the 12C scaling row shares the dataclass. Their `app01:NNN` line references point at the
  chapter text the fields were written against and do not line up with the current `app01_neutrino_nucleus.tex`.
- Three inputs of the converged-basis 12C row, `n_orb_conv` (150-200), `n_trotter_codesign` (200) and `n_anc` (200), are tagged
  Assumed since card R4-ch02-N01 (2026-12-21). No file shows that 150-200 orbitals converge the A = 12 response, what
  error 200 steps give, or how the 200 workspace qubits are used. Their notes in `ch02_legacy.py` say so.

<!-- begin dump_assumptions.py output -->

180 fields: Cited 43, Assumed 53, Stated-not-derived 84

#### A. Read by the 2028 and 2033 benchmarks (`model`, ch02_nu_nucleus.py): 43 fields

| name | value | provenance | source | note |
|---|---|---|---|---|
| `eps_syn` | `0.01` | Assumed | TRACKED_CHANGES.md R-TOL (H. Lamm, 2026-09-29) | ruling R-TOL: total synthesis error per shot 1e-2, report-wide; eps_rot = sqrt(eps_syn/N_rot) per circuit (randomized synthesis) |
| `t_gate_s` | `1e-06` | Assumed | app01:2028,2033 boxes | 1 us per T-gate (hard operation), the report-wide wall-time convention of ruling R8 (H. Lamm, 2026-09-29; convention in Ch. 1); was 10e-6. R9 (2026-10-02) renamed it from logical_cycle_s. app01 2028 benchmark '~1.3 h at the T-count rate'; 2033 target '~29 s per accepted shot' |
| `shot_overhead_s` | `0.0001` | Assumed | E27; ch08_baryogenesis.py | per-shot overhead t0 ~ 0.1 ms (register initialization, final readout, decode), the report rule stated in Ch. 1; as Ch. 8 shot_overhead_s. 0.1% of the 2028 shot, < 2e-7 of a 2033 shot: no printed number moves (E27) |
| `fault_budget` | `0.1` | Stated-not-derived | app01:100,137 | 'expected number of logical faults per circuit to <~ 0.1'; '<= 0.1-expected-fault budget per shot' |
| `coherent_synthesis_allowance` | `0.005` | Assumed | app01:eq:nu_synthesis (pre-2026-10-12) | The chapter authors' study convention (sensitivity only since the 2026-10-12 ruling): coherent leading Ross-Selinger synthesis, delta_syn = 0.005 shared among N_R rotations; reproduces the study files' T_RS_leading_estimate / leading_T |
| `fault_bias_tolerance` | `0.02` | Assumed | app01 before 2026-12-25: 2033 target, 'to hold the fault bias below +-0.02' | RECORD since MD1223-97 (2026-12-25), read by triton_check only: the 12C target prints no fault-bias error rate. The triton target held the fault bias to the statistical tolerance of one estimate, eta = 0.02. The bias model assumes that a hard fault anywhere in a shot randomizes the Hadamard ancilla, so a faulty shot reads +1 or -1 with mean zero. No fault-propagation or noise simulation backs this. Card R4-ch02-N02, 2026-12-21 |
| `c12_overlap2` | `0.57` | Assumed | applications/ch02_neutrino_nucleus/c12_target_study/c12_target_inputs.json, gamma2[0] | overlap squared of the reference determinant with the ground state, after projection on zero momentum and cubic-scalar symmetry. Extrapolated: the linear trend of computed overlaps with the variational energy, read at -92 MeV. Not a bound |
| `c12_overlap2_ends` | `(0.35, 0.74)` | Assumed | applications/ch02_neutrino_nucleus/c12_target_study/c12_target_inputs.json, gamma2[1], gamma2[2] | (unfavorable, favorable). 0.74(3) is the fixed-node value with the nodes of the reference. 0.35 is set below a more cautious combination that gives 0.40. Judgments, not confidence limits |
| `c12_gap_mev` | `7.5` | Assumed | applications/ch02_neutrino_nucleus/c12_target_study/c12_target_inputs.json, gap[0] | gap to the next state of zero momentum and cubic-scalar symmetry, MeV. An estimate from four pieces of evidence (two variational roots 10.9, fixed node with the nodes of the excited root 7.6(1.0), breakup threshold 5.7(5), threshold plus scattering shift up to 9.3). Not a bound |
| `c12_gap_mev_ends` | `(4.0, 11.0)` | Assumed | applications/ch02_neutrino_nucleus/c12_target_study/c12_target_inputs.json, gap[1], gap[2] | (unfavorable, favorable), MeV. A state still lower is not excluded |
| `c12_step` | `0.004` | Assumed | applications/ch02_neutrino_nucleus/c12_target_study/c12_target_inputs.json, dt[0] | product-formula step, MeV^-1, for a bias of at most a third of the tolerance (card MD1223-98-1, 2026-12-25, was 0.003). From c12_step_study and c12_momentum_study, with the frozen couplings and the filtered definition. COMPUTED: 18 exact cases, A = 3 to 10 at 111 to 443 MeV, all stay inside the allowance at this step (largest bias 0.0060). ESTIMATED: the bias of 12C at 332 MeV, from fixed-node inputs, is 0.0003 (0.0013 unfavorable). The 12C value is not a bound |
| `c12_step_ends` | `(0.003, 0.005)` | Assumed | applications/ch02_neutrino_nucleus/c12_target_study/c12_target_inputs.json, dt[1], dt[2] | (unfavorable, favorable), MeV^-1 (was 0.002, 0.005). At 0.005 exact 3H is outside the allowance from 221 MeV up on 8^3 (computed, bias up to 0.0094), while exact 4He and the 12C estimate stay inside. 0.003 is the earlier central value |
| `c12_step_bias_allowance` | `0.006666666666666667` | Assumed | applications/ch02_neutrino_nucleus/c12_momentum_study/momentum_result.json, allowance | RECORD: largest absolute bias allowed for tau <= 0.2 MeV^-1, a third of the campaign tolerance (card R7-ch02-03, 2026-12-25). Was 0.0073, the bias of the triton check, which c12_step_study keeps as its own record |
| `c12_step_exact_cases` | `18` | Assumed | applications/ch02_neutrino_nucleus/c12_momentum_study/momentum_result.json, few_body (12 entries), and applications/ch02_neutrino_nucleus/c12_step_study/step_result.json, cases with group box (6 entries) | COMPUTED record: number of exact cases with the frozen couplings, each one nucleus, lattice and momentum: 3H and 4He on 4^3, 6^3 and 8^3 at one to four units of momentum (12) and the dense lattices 2^3 and 3^3 with A = 3 to 10 (6) |
| `c12_step_exact_nucleons` | `(3, 10)` | Assumed | applications/ch02_neutrino_nucleus/c12_momentum_study/momentum_result.json, few_body[].A and step_study.boxes[].A | COMPUTED record: smallest and largest number of nucleons among the exact cases. No case above A = 3 has a larger bias than the triton |
| `c12_step_exact_coefficient` | `375.83429646455113` | Assumed | applications/ch02_neutrino_nucleus/c12_momentum_study/momentum_result.json, few_body[name 3H 8^3, n 2].c_max | COMPUTED record: largest bias per step squared among the exact cases for tau <= 0.2 MeV^-1, MeV^2: 3H on 8^3 at two units of momentum (221 MeV) |
| `c12_step_coefficient` | `20.942190685649734` | Assumed | applications/ch02_neutrino_nucleus/c12_momentum_study/momentum_result.json, c12_step.300.central.c_max | ESTIMATED record: bias per step squared of 12C at three units of momentum, MeV^2. Built from fixed-node Monte Carlo inputs and three ratios of the exact 3H and 4He cases. Not a bound: on 4He the same estimate is 0.9 to 1.8 times the exact value |
| `c12_step_coefficient_unfavorable` | `80.31744014866712` | Assumed | applications/ch02_neutrino_nucleus/c12_momentum_study/momentum_result.json, c12_step.300.unfavorable.c_max | ESTIMATED record: the same with the Monte Carlo responses moved by two standard errors and the least favorable few-body ratios, MeV^2 |
| `c12_static_strength` | `0.1847837143283888` | Assumed | applications/ch02_neutrino_nucleus/c12_momentum_study/momentum_result.json, c12.momenta[vector (3, 0, 0)].S | COMPUTED record: static strength S = C(0) of the 12C charge insertion at three units of momentum, fixed node, forward walking. The correlator is at most S in size. The forward-walked value drifts with the projection time, range 0.170 to 0.188 |
| `c12_static_strength_error` | `0.0026634603224375444` | Assumed | applications/ch02_neutrino_nucleus/c12_momentum_study/momentum_result.json, c12.momenta[vector (3, 0, 0)].S_err | COMPUTED record: its statistical error, pooled blocks of at least 0.3 MeV^-1 |
| `c12_elastic_limit` | `0.02406042289050473` | Assumed | applications/ch02_neutrino_nucleus/c12_momentum_study/momentum_result.json, c12.momenta[vector (3, 0, 0)].A_el_upper | COMPUTED record: upper limit of the elastic strength at three units of momentum, two standard errors. No elastic line is seen in the Euclidean correlator |
| `c12_inelastic_strength` | `0.17275350288313643` | Assumed | applications/ch02_neutrino_nucleus/c12_momentum_study/momentum_result.json, c12.momenta[vector (3, 0, 0)].S_inel | COMPUTED record: S minus half the elastic limit, the study's value for the inelastic strength |
| `c12_inelastic_strength_ends` | `(0.1456453877567081, 0.18847025847329468)` | Assumed | applications/ch02_neutrino_nucleus/c12_momentum_study/momentum_result.json, c12.momenta[vector (3, 0, 0)].S_inel_range | COMPUTED record: its range, from the drift of S and the elastic limit |
| `c12_signal_floor` | `0.07665973437508511` | Assumed | applications/ch02_neutrino_nucleus/c12_signal_study/signal_result.json, c12.G_forward_40.band['0.04'][0] | COMPUTED record: smallest \|C\| at the first time, 0.04 MeV^-1, over all nonnegative spectra that reproduce the forward-walked imaginary-time correlator at twelve points within two standard errors (0.109 with the mixed estimate). Printed as 'at least 0.07' since 2026-12-25 (was 0.05). At three standard errors the floor is 0.055. At 0.10 and 0.20 the same band reaches zero |
| `c12_signal_fitted_range` | `(0.028693780467411268, 0.12011850896786569)` | Assumed | applications/ch02_neutrino_nucleus/c12_signal_study/signal_result.json, c12.G_forward_40.models[].C and c12.G_forward_0.models[].C at '0.1' and '0.2' | ESTIMATED record: smallest and largest \|C\| at 0.10 and 0.20 MeV^-1 among four families of smooth spectra fitted to the same data, both estimators (0.04 to 0.11 at 0.10, 0.03 to 0.12 at 0.20). Not a bound: the data allow zero to 0.19 there |
| `c12_reference_weight` | `8.68e-05` | Assumed | applications/ch02_neutrino_nucleus/c12_target_study/c12_target_inputs.json, w | COMPUTED record: weight of the reference determinant in the sector of zero momentum and cubic-scalar symmetry (c12_target_study/ov_ref.json best_overlap.w = 8.682e-5). It sets the amplification rounds, 84 |
| `c12_filter_residual` | `0.001` | Assumed | applications/ch02_neutrino_nucleus/first_quantized_scoping/scoping.py INFID | residual excited-state weight after the filter. It sets the number of filter cycles |
| `c12_potential_layer` | `(('ands', 4160), ('rotations', 397), ('fixed_T', 0))` | Stated-not-derived | applications/ch02_neutrino_nucleus/c12_circuit/c12_circuit_counts_target.json, points.best.V | one controlled potential layer: compares the positions of all pairs, counts the neighbors of each nucleon, applies the phases from the counters. 458 ancillas held |
| `c12_kinetic_layer` | `(('ands', 194), ('rotations', 22), ('fixed_T', 504))` | Stated-not-derived | applications/ch02_neutrino_nucleus/c12_circuit/c12_circuit_counts_target.json, points.best.K | one kinetic layer: exact Fourier transform on each three-bit coordinate (11 T), momentum phases through Hamming weights |
| `c12_orbital_step` | `(('ands', 2948), ('rotations', 10), ('fixed_T', 2))` | Stated-not-derived | applications/ch02_neutrino_nucleus/c12_circuit/c12_circuit_counts_target.json, points.best.orbital_step | loader and antisymmetrization of one species (three nucleons) by table lookup. Four species per preparation. 108 lookup ancillas per species |
| `c12_symmetric_reflection` | `(('ands', 517), ('rotations', 4), ('fixed_T', 8))` | Stated-not-derived | applications/ch02_neutrino_nucleus/c12_circuit/c12_circuit_counts_target.json, points.best.symmetric_reflection | reflection about the symmetric sector: 512 translations and 48 cubic operations |
| `c12_zero_reflection` | `(('ands', 114), ('rotations', 0), ('fixed_T', 0))` | Stated-not-derived | applications/ch02_neutrino_nucleus/c12_circuit/c12_circuit_counts_target.json, points.best.zero_reflection | reflection about zero on 116 qubits |
| `c12_insertion_t` | `16` | Assumed | applications/ch02_neutrino_nucleus/c12_circuit/c12_circuit_counts.py, main: ins = B(fix=16, dep=8) | ESTIMATED, not built: the two controlled current insertions exp(i q x), each a controlled phase on the three bits of one coordinate. One unit of momentum: T, S and Z. Three units: T cubed, S cubed and Z, the same count. 16 T in 8 layers |
| `c12_insertion_t_layers` | `8` | Assumed | applications/ch02_neutrino_nucleus/c12_circuit/c12_layer_split_target.json, insertion_t_layers | T layers of the two insertions, estimated with them |
| `c12_rotation_t_layers` | `25` | Assumed | applications/ch02_neutrino_nucleus/c12_circuit/c12_layer_split_target.json, rotation_t_layers | T layers of one rotation in the schedule. Its T gates are serial. The count per rotation is 23 to 25 here, rounded up |
| `c12_layers` | `(('potential', 1922, 370), ('step', 2154, 455), ('orbital_step', 1240, 1062), ('symmetric_reflection', 579, 477), ('zero_reflection', 6, 6))` | Stated-not-derived | applications/ch02_neutrino_nucleus/c12_circuit/c12_layer_split_target.json, layers.sharing | operations that only read a qubit may share a layer (Clifford fan-out at no time), at most 12 rotations at once. The sums are the layers of applications/ch02_neutrino_nucleus/c12_circuit/c12_circuit_counts_target.json, points.best |
| `c12_layers_one_gate_per_qubit` | `(('potential', 12307, 2525), ('step', 13053, 2647), ('orbital_step', 3028, 2853), ('symmetric_reflection', 579, 477), ('zero_reflection', 6, 6))` | Stated-not-derived | applications/ch02_neutrino_nucleus/c12_circuit/c12_layer_split_target.json, layers.exclusive | a qubit takes part in one non-Clifford operation per layer. The sums are the layers of applications/ch02_neutrino_nucleus/c12_circuit/c12_circuit_counts_target.json, points['best, one gate per qubit and layer'] |
| `c12_register` | `(('potential', 579), ('kinetic', 185), ('preparation', 600), ('reflection', 290))` | Stated-not-derived | applications/ch02_neutrino_nucleus/c12_circuit/c12_circuit_counts_target.json, points.best.LQ | qubits live in each part of the shot, the 108 position qubits included. The register is the largest. Potential: 108 + control + 458 held + 12 synthesis. Preparation: 108 + 8 + four species x (12 gradient + 108 lookup + 1) |
| `c12_couplings` | `(('t', 10.5794), ('s', 0.3), ('s3', 0.44), ('c2', -35.56), ('c3', 19.35))` | Stated-not-derived | applications/ch02_neutrino_nucleus/c12_target_study/hamiltonian.json, parameters | MeV. c2 and c3 fitted to 3H = -8.48 on 8^3 and 4He = -28.96 on 6^3, s3 chosen to put 12C at its measured energy |
| `c12_energy_fixed_node` | `-92.35172` | Assumed | applications/ch02_neutrino_nucleus/c12_target_study/fn_target.jsonl, tag c12_t44_K12, E_FN | COMPUTED record: fixed-node energy of 12C on 8^3 with 12 determinants, MeV. An upper bound up to statistics and population bias |
| `c12_energy_error` | `0.51` | Assumed | applications/ch02_neutrino_nucleus/c12_target_study/traces.json, c12_t44_K12, E['0.3'][1] | COMPUTED record: block error of that energy, MeV |
| `be8_energy_fixed_node` | `-58.28776` | Assumed | applications/ch02_neutrino_nucleus/c12_target_study/fn_target.jsonl, tag be8_t44_K4, E_FN | COMPUTED record: fixed-node energy of 8Be on 8^3 with 4 determinants, MeV. Block error 0.13 (traces.json, be8_t44_K4). With twice the exact 4He energy, 8Be is bound by 1.65(13), printed 1.6 (card MD1223-97-7) |
| `he4_energy_exact` | `-28.32019081` | Assumed | applications/ch02_neutrino_nucleus/c12_target_study/he4_L8.json, E0 | COMPUTED record: exact 4He energy on 8^3 with the frozen couplings, MeV |

#### B. Read by the 12C co-design scaling row (`_model_codesign`, ch02_legacy.py): 33 fields

| name | value | provenance | source |
|---|---|---|---|
| `pauli_fraction` | `0.5` | Cited (arxiv_2312_05344) |  |
| `eps_target` | `0.05` | Stated-not-derived | app01:57,289 |
| `n_comp` | `5` | Stated-not-derived | app01:90 |
| `rfi_2033_t` | `1000000000.0` | Cited (DOE_RFI_2026) |  |
| `eps_l_2028_floor` | `1e-08` | Cited (DOE_RFI_2026) |  |
| `fault_budget_unit` | `1.0` | Assumed | R3 |
| `sigma_dune_MeV` | `10` | Stated-not-derived | app01:90,145 |
| `n_orb_explore` | `20` | Stated-not-derived | app01:166 |
| `n_orb_conv` | `(150, 200)` | Assumed | app01:12C scaling paragraph |
| `n_orb_16o` | `(200, 300)` | Stated-not-derived | app01:94 |
| `n_orb_ar_route_i` | `(250, 500)` | Stated-not-derived | app01:96,119 |
| `t_ar_route_i` | `(10000000000000.0, 500000000000000.0)` | Stated-not-derived | app01:119 |
| `tau_max_GeVinv` | `100` | Stated-not-derived | app01:90,166 |
| `n_trotter_codesign` | `200` | Assumed | app01:12C scaling paragraph |
| `window_trunc_factor` | `2` | Stated-not-derived | app01:90,168 |
| `n_anc` | `200` | Assumed | app01:12C scaling paragraph |
| `n_anc_bracket` | `(100, 300)` | Stated-not-derived | app01:90 |
| `A_c` | `12` | Stated-not-derived | app01:58 |
| `shots_codesign` | `(300000.0, 600000.0)` | Stated-not-derived | app01:172,253 |
| `q0_max_GeV` | `1.0` | Stated-not-derived | app01:166,172 |
| `horizon_yr` | `5` | Stated-not-derived | app01:139,185,273 |
| `codesign_serial_yr` | `(17000.0, 110000.0)` | Stated-not-derived | app01:185 |
| `codesign_shots_in_horizon` | `(28, 93)` | Stated-not-derived | app01:185,249 |
| `codesign_reduction` | `(3000.0, 20000.0)` | Stated-not-derived | app01:185,249 |
| `qubitized_toffoli` | `(400000000000000.0, 7000000000000000.0)` | Cited (arxiv_2607_21563) |  |
| `qubitized_precision_MeV` | `0.01` | Cited (arxiv_2607_21563) |  |
| `rescale_bin_MeV` | `30` | Stated-not-derived | app01:171 |
| `eps_l_codesign` | `(2e-14, 6e-14)` | Stated-not-derived | app01:185 |
| `eps_l_codesign_shorthand` | `1e-13` | Stated-not-derived | app01:185 |
| `configs_momentum_transfers` | `(5, 10)` | Stated-not-derived | app01:277 |
| `n_nuclei` | `3` | Stated-not-derived | app01:277 |
| `configs_stated` | `100.0` | Stated-not-derived | app01:277 |
| `shots_per_config_stated` | `13000.0` | Stated-not-derived | app01:280 |

#### C. Inherited from ch02_legacy.Assumptions, read by no exported number: 104 fields

| name | value | provenance | source |
|---|---|---|---|
| `n_orb_2028` | `10` | Stated-not-derived | app01:125,196 |
| `n_trotter_2028` | `1` | Stated-not-derived | app01:126 |
| `pionless_gain` | `5` | Cited (arxiv_2312_05344) |  |
| `n_trotter_pionless` | `3` | Stated-not-derived | app01:126,207 |
| `anc_qpe_window` | `80` | Stated-not-derived | app01:203 |
| `anc_lcu_be` | `50` | Stated-not-derived | app01:204 |
| `anc_hadamard` | `(1, 2)` | Stated-not-derived | app01:204 |
| `lq_2028_prose` | `170` | Stated-not-derived | app01:94 |
| `n_bin_2028` | `1` | Stated-not-derived | app01:208 |
| `alpha_2028` | `10` | Assumed | shot_audit Ch. 2 |
| `jpsi_norm_sq_2028` | `1.5` | Assumed | shot_audit Ch. 2 |
| `n_comp_2028_full` | `2` | Assumed | shot_audit Ch. 2 |
| `n_parts_2028` | `2` | Assumed | shot_audit Ch. 2 |
| `eps_first` | `0.3` | Assumed | R1 |
| `strings_per_excitation_2028` | `8` | Assumed | factory.json |
| `sigma_2028_MeV` | `50` | Stated-not-derived | app01:128,197 |
| `rfi_2028_t` | `100000.0` | Cited (DOE_RFI_2026) |  |
| `rfi_2028_lq` | `(150, 250)` | Cited (DOE_RFI_2026) |  |
| `rfi_2033_lq` | `1000` | Cited (DOE_RFI_2026) |  |
| `eps_l_2028` | `1e-06` | Stated-not-derived | app01:2028 box |
| `t_4he` | `(670000000.0, 960000000.0)` | Stated-not-derived | app01:137,224 |
| `lq_4he` | `141` | Cited (arxiv_1911_06368) |  |
| `lattice_4he` | `3` | Stated-not-derived | app01:137,221 |
| `box_4he_fm` | `4.2` | Stated-not-derived | app01:137 |
| `hbar_c_MeV_fm` | `197.327` | Cited (PDG) |  |
| `q_coverage_3cube_GeV` | `(0.3, 0.51)` | Stated-not-derived | app01:246 |
| `q_coverage_4cube_GeV` | `(0.22, 0.77)` | Stated-not-derived | app01:246 |
| `w_q` | `12` | Stated-not-derived | app01:137,222 |
| `hop_t_MeV` | `10.5794` | Cited (arxiv_1911_06368) |  |
| `c0_abs_MeV` | `98.2265511` | Cited (arxiv_1911_06368) |  |
| `d0_MeV` | `127.839693` | Cited (arxiv_1911_06368) |  |
| `lambda_GeV` | `19.1` | Cited (arxiv_1911_06368) |  |
| `bin_4he_MeV` | `29.3` | Stated-not-derived | app01:144,223 |
| `bin_target_MeV` | `5` | Stated-not-derived | app01:145 |
| `eps_l_4he` | `1e-10` | Stated-not-derived | app01:137,226 |
| `block_frac` | `(0.68, 0.7)` | Stated-not-derived | app01:137 |
| `gs_prep_frac_block` | `0.015` | Stated-not-derived | app01:139 |
| `gs_prep_frac_ci` | `(0.156, 0.285)` | Stated-not-derived | app01:139 |
| `walk_frac` | `0.35` | Stated-not-derived | app01:141 |
| `walk_terms_per_site` | `38` | Cited (arxiv_1911_06368) |  |
| `walk_rot_per_u2` | `1` | Assumed | arxiv_1911_06368 |
| `p_bin_min` | `0.1` | Assumed | R2 |
| `n_comp_first` | `1` | Assumed | R1 |
| `eps_norm_campaign` | `0.02` | Assumed | shot_audit Ch. 2 |
| `eps_norm_first` | `0.1` | Assumed | r25 |
| `norm_grouped_factor` | `(1, 3)` | Assumed | shot_audit Ch. 2 |
| `norm_snapshot_var` | `0.6666666666666666` | Assumed | shot_audit Ch. 2 |
| `prepare_ancilla_4he` | `21` | Assumed | factory.json |
| `select_depth_per_index` | `(1, 3)` | Assumed | factory.json |
| `plus_bit_factor` | `(1.34, 1.38)` | Stated-not-derived | app01:141 |
| `block_plus_bit_frac` | `(0.91, 0.97)` | Stated-not-derived | app01:141 |
| `plus_cube_factor` | `(5.4, 5.6)` | Stated-not-derived | app01:141 |
| `tau_grid_frac` | `(0.63, 0.65)` | Stated-not-derived | app01:142 |
| `tau_grid_lq` | `130` | Cited (arxiv_1911_06368) |  |
| `modes_per_site` | `4` | Assumed | app01:148 |
| `spin_isospin_bits` | `2` | Cited (arxiv_2507_22814) |  |
| `lattice_12c` | `4` | Stated-not-derived | app01:150,233 |
| `box_12c_fm` | `5.6` | Stated-not-derived | app01:150 |
| `box_5cube_fm` | `7.0` | Stated-not-derived | app01:150 |
| `t_12c` | `(2700000000.0, 2800000000.0)` | Stated-not-derived | app01:152,234 |
| `lq_12c` | `292` | Cited (arxiv_1911_06368) |  |
| `bin_12c_MeV` | `34.7` | Stated-not-derived | app01:152,234 |
| `w_q_12c` | `13` | Stated-not-derived | app01:152,234 |
| `eps_l_12c` | `3.6e-11` | Stated-not-derived | app01:152,235 |
| `five_cube_factor` | `(10, 11)` | Stated-not-derived | app01:150 |
| `w_q_5cube` | `14` | Stated-not-derived | app01:150 |
| `te_pe_gain` | `8` | Cited (arxiv_1911_06368) |  |
| `t_onramp` | `(20000000.0, 50000000.0)` | Stated-not-derived | app01:154,239 |
| `lq_onramp` | `280` | Cited (arxiv_1911_06368) |  |
| `t_onramp_eps_ref` | `30000000.0` | Stated-not-derived | app01:154,240,288 |
| `eps_l_onramp` | `3e-09` | Stated-not-derived | app01:154,240,288 |
| `euclid_factor` | `(1.5, 3.1)` | Stated-not-derived | app01:154 |
| `A_ar` | `40` | Stated-not-derived | app01:44 |
| `lattice_ar` | `8` | Cited (arxiv_2507_22814) |  |
| `fq_dim` | `3` | Cited (arxiv_2507_22814) |  |
| `fq_eps` | `0.1` | Cited (arxiv_2507_22814) |  |
| `fq_kin_MeV` | `10.58` | Cited (arxiv_2507_22814) |  |
| `fq_c_abs_MeV` | `98.23` | Cited (arxiv_2507_22814) |  |
| `fq_g_MeV` | `127.84` | Cited (arxiv_2507_22814) |  |
| `fq_spacing_fm` | `1.4` | Cited (arxiv_2507_22814) |  |
| `fq_mass_MeV` | `939` | Cited (arxiv_2507_22814) |  |
| `fq_cross_E_MeV` | `10` | Cited (arxiv_2507_22814) |  |
| `fq_heavy_H_per_nucleon_MeV` | `18` | Cited (arxiv_2507_22814) |  |
| `fq_dw_MeV` | `100` | Cited (arxiv_2507_22814) |  |
| `fq_dw_extrap_MeV` | `10` | Stated-not-derived | app01:156,249 |
| `fq_t_src_per_toffoli` | `4` | Cited (arxiv_2507_22814) |  |
| `tab5_gqsp_t_dw` | `33800000.0` | Cited (arxiv_2507_22814) |  |
| `tab5_gqsp_q_dw` | `498` | Cited (arxiv_2507_22814) |  |
| `tab5_gqsp_t_cross` | `211000000.0` | Cited (arxiv_2507_22814) |  |
| `tab5_gqsp_q_cross` | `500` | Cited (arxiv_2507_22814) |  |
| `tab5_gqsp16_t_dw` | `5990000.0` | Cited (arxiv_2507_22814) |  |
| `tab5_gqsp16_t_cross` | `37500000.0` | Cited (arxiv_2507_22814) |  |
| `tab5_gqsp16_q` | `(234, 235)` | Cited (arxiv_2507_22814) |  |
| `tab5_trotter2q_t_dw` | `347000000.0` | Cited (arxiv_2507_22814) |  |
| `tab5_trotter2q_t_cross` | `5890000000.0` | Cited (arxiv_2507_22814) |  |
| `tab5_trotter2q_q` | `3072` | Cited (arxiv_2507_22814) |  |
| `lq_ar` | `(580, 601)` | Stated-not-derived | app01:156,159,243 |
| `lq_ar_requirements` | `(580, 601)` | Stated-not-derived | app01:286 |
| `ar_amplified_factor` | `(0.15, 9.3)` | Stated-not-derived | app01:158,244 |
| `ar_postselected_factor` | `1.6` | Stated-not-derived | app01:159,244 |
| `ar_repeats` | `1000.0` | Stated-not-derived | app01:159 |
| `eps_l_ar` | `(1.1e-11, 6.7e-10)` | Stated-not-derived | app01:159,245,288 |
| `eps_l_ar_postselected` | `6.3e-11` | Stated-not-derived | app01:159 |
| `ar_window_MeV` | `(10, 100)` | Stated-not-derived | app01:156,247 |

## 4. How the numbers are built

### Benchmarks (2028, 2033): `ch02_nu_nucleus.py`

The module has three parts: the 2028 circuit (`counts`, `circuit`), the 12C shot of the 2033 target (`c12_shot`) and
the triton record (`triton_check`). All use Eq. (nu_synthesis) of the chapter in the report convention (ruling
2026-10-12):

  N_T = N_R [1.15 log2(1/ε_R) + 9.2] + 4 N_AND + N_T^fixed,  ε_R = sqrt(ε_syn / N_R),  ε_syn = `eps_syn` = 0.01,

i.e. randomized synthesis, errors adding incoherently, at the Bocharov-Roetteler-Svore fit (`t_per_rotation`,
`eps_per_rotation` in `common.py`). The tolerance is set per circuit from that circuit's rotation count. Every Toffoli
is a temporary AND at 4 T with measured erasure at 0 T (ruling R1, H. Lamm, 2026-12-20). Before that ruling every
Toffoli was 7 T.

#### 2028: 4He on 3^3

`counts('2028', n)` returns the rotations, Toffolis and other exact T gates of the complete circuit with n evolution
steps: 1,192, 2,240 and 744 at n = 6. The 2,240 ccx are 1,120 ANDs into clean workspace and as many measured erasures
(`toffoli_T`).

| steps | T per rotation | N_T |
|---|---|---|
| 2, 4, 6 | 18.59, 18.76, 18.90 | 19,052; 23,386; 27,748 |

Headline breakdown (`Result.breakdown`): 1,192 × 18.896 = 22,524, 1,120 ANDs × 4 = 4,480, 744 exact T, total 27,748.32.

Shots: Eq. (Nshot) gives ⌈(2/η²) ln(2m/α)⌉ repetitions per bounded estimate (`shots_for`). With m = 6, η = 0.02 and
α = 0.05 that is 27,404 per estimate (`shots_per_estimate`) and 164,424 for the six (`campaign_shots`, `Result.shots`).
Every shot is counted at the deepest circuit, 164,424 × 27,748 = 4.5625e+09 T (`campaign_T`, scope "deepest-shot upper
estimate"). `epsilon_l` = `fault_budget` / N_T = 3.6038e-06.

Wall time: the exports are the serial T-count bound (`depth_status = "serial_t_count_bound"`), so `t_depth_per_shot`,
`f_star`, `floor_wall_s` and `factories_for_1yr` are `None`. `wall_per_shot_s` = 0.0278 s and `wall_campaign_s` = 4579 s
= 1.3 h. The explicit circuit (`circuits/ch02_four_nucleon`) gives the depth-bound campaign, 4.6-4.7 h, with one
reaction time per measured AND erasure (ruling 2026-12-20, `wall_campaign_depth_s`).
`test_common.py::test_model_exports_depth` allows this status for this benchmark alone.

#### 2033: 12C on 8^3 (`c12_shot`, cards MD1223-97, 2026-12-25)

The model does not rebuild the gate lists. It takes the counts of each layer from `c12_circuit/c12_circuit_counts_target.json`
(design point "best") and composes the shot as `c12_circuit_counts.py` does. The tests compare every part with the
stored table.

| layer (gate list) | ANDs | rotations | other exact T | T layers, measurement layers |
|---|---|---|---|---|
| potential layer (`c12_potential_layer`) | 4,160 | 397 | 0 | 1,922, 370 |
| kinetic layer (`c12_kinetic_layer`) | 194 | 22 | 504 | 232, 85 |
| one more step in a product of steps | 4,354 | 419 | 504 | 2,154, 455 |
| loader of one species (`c12_orbital_step`), four per preparation | 2,948 | 10 | 2 | 1,240, 1,062 |
| reflection about the symmetric sector (`c12_symmetric_reflection`) | 517 | 4 | 8 | 579, 477 |
| reflection about zero (`c12_zero_reflection`) | 114 | 0 | 0 | 6, 6 |

Composition of the central shot (overlap squared 0.57, gap 7.5 MeV, step 0.004 MeV^-1):

- Preparation: 2 × 84 + 1 = 169 loaders of the four species, 84 pairs of reflections and 48 rotations for the phase
  gradient states. The 84 rounds follow from the weight of the reference, 8.68e-5 (`c12_amplification`). They reach a
  weight of 0.99999.
- Filter: a rodeo filter of 10 cycles (`c12_filter`, residual excited weight `c12_filter_residual` = 1e-3) with a total
  evolution time of 10 × 0.8 × 3 / gap = 3.2 MeV^-1, which is 800 steps of 0.004 MeV^-1. The two branches of the
  control run forward and backward, so half the steps suffice: 400 + 10 = 410 steps, 10 more potential layers and 20
  phase rotations.
- Insertions: two controlled exp(i q x) at three units of lattice momentum, estimated at 16 T in 8 layers
  (`c12_insertion_t`). They are not built. With x = b0 + 2 b1 + 4 b2 the phases on the three bits of the coordinate
  are a controlled T cubed, S cubed and Z. They cost what the controlled T, S and Z of one unit cost: one AND and one
  T gate, three T gates, and none (`test_c12_insertion_at_three_units_of_momentum`).
- Evolution to τ = 0.04, 0.10, 0.20 (`TAUS_C12`): 10, 25, 50 whole steps and one more potential layer. Until card
  R7-ch02-02 (2026-12-25) the first time was 0.05, 12.5 steps counted as 13. The triton record keeps that grid
  (`TAUS_2033`).

The deepest circuit has 204,271 rotations, 4,094,452 ANDs and 233,880 other exact T. One rate serves the shot,
ε_R = sqrt(0.01 / 204,271) = 2.21e-4 and 23.16 T per rotation.

The gate lists of the count file carry the rotation angles of step 0.003 (`parameters.dt`, `C12_GATE_LIST_STEP`), and
the shot is composed at 0.004. The angles do not enter the counts or the layers:
`test_c12_gate_lists_do_not_depend_on_the_step` builds the potential and kinetic layers at 0.004 and finds the same
ANDs, rotations, exact T, held ancillas and layers.

| part | T | share |
|---|---|---|
| reference determinant and 84 amplification rounds | 8.3509e+06 | 39.1% |
| filter, 410 steps run (window of 800) | 1.1585e+07 | 54.3% |
| evolution to τ = 0.20 in 50 steps, with the insertions | 1.4071e+06 | 6.6% |
| shot (`hard_ops`) | 2.1343e+07 | |

One step is 27,625 T (`T_step`): potential layer 25,836, kinetic layer 1,790. `costs_by_time` holds the complete
circuit at each time: 2.0321e+07, 2.0653e+07, 2.1343e+07 T.

Headline breakdown (`Result.breakdown`, seven rows that sum to the headline):

| primitive | count | T each | T total | status |
|---|---|---|---|---|
| potential layer | 471 | 25,836 | 1.2169e+07 | COMPILED (gate list) |
| kinetic layer | 460 | 1,790 | 8.2321e+05 | COMPILED (gate list) |
| reference loader, four species | 169 | 48,103 | 8.1293e+06 | COMPILED (gate list) |
| reflections of one amplification round | 84 | 2,625 | 2.2047e+05 | COMPILED (gate lists) |
| phase gradient states | 48 | 23.16 | 1,112 | SCALING (counted) |
| filter phase rotations | 20 | 23.16 | 463 | SCALING (counted) |
| current insertions | 1 | 16 | 16 | SCALING (estimated) |

**Accepted shots.** An attempt that starts in an excited state is rejected at its first failing filter cycle, after
2.02 of the 10 cycles on average (`c12_cycles_before_abort`). An accepted shot thus costs 1/0.57 = 1.754 attempts: the
complete circuit once and the average failed attempt, 1.0691e+07 T, 0.754 times. Expected T per accepted shot
(`T_expected_by_time`): 2.8304e+07, 2.8718e+07, 2.9409e+07 at the three times. The chapter prints 2.1e7 T per shot and
2.9e7 per accepted shot.

**Shots and totals.** 27,404 accepted shots per estimate and 164,424 for the six, 43,822 for the first result (Re and Im
at τ = 0.10, m = 2, η = 0.02). First result: 43,822 × 2.8718e+07 = 1.2585e+12 T (`first_result_T`). Campaign:
2 × 27,404 × (2.8304e+07 + 2.8718e+07 + 2.9409e+07) = 4.7371e+12 T (`campaign_T`).

**Logical error rate.** `epsilon_l` = 0.1 / 2.1343e+07 = 4.6853e-09, the rate at which the deepest circuit expects 0.1
hard faults. No fault-bias rate is exported for 12C (`fault_bias_error_rate` is `None`), because no exact 12C
correlator exists on 8^3.

**Depth and wall time.** `depth_status = "layer_schedule"`. `circ.depth` of the study gives the longest path of each
gate list, where an AND, a T gate and a measured erasure take one layer each and a rotation 25. Operations that only
read a qubit may share a layer, and at most 12 rotations run at once. The study stores the sum of both kinds of layer.
`c12_circuit/c12_layer_split.py` separates T layers from measurement layers (last column of the table above), and the
model composes them as it composes the counts:

| deepest circuit | T layers D_T | measurement layers D_M |
|---|---|---|
| preparation | 258,700 | 220,050 |
| filter | 902,610 | 190,250 |
| insertions | 8 | 0 |
| evolution | 109,622 | 23,120 |
| shot | 1,270,940 | 433,420 |

Exports: `t_depth_per_shot` = D_T = 1.2709e+06, `meas_layers_per_shot` = D_M = 4.3342e+05, `f_star` = N_T / D_T = 16.8.
The sum D_T + D_M = 1,704,360 is what the study calls layers (`reaction_layers_per_shot`), and N_T over that sum is 12.5
(`t_per_reaction_layer`). A run takes the longer of N_T × 1 µs and (D_T + D_M) × 10 µs: 21.3 s against 17.0 s, so every
run is limited by its T-count. Each attempt adds 0.1 ms.

| export | value |
|---|---|
| `wall_per_accepted_shot_s` (τ = 0.20, failed attempts included) | 29.41 s |
| `wall_first_result_s` | 1.2585e+06 s = 14.57 d |
| `wall_campaign_s` | 4.7371e+06 s = 54.8 d = 0.150 yr |
| `floor_wall_s`, the depth bound of the campaign with D_T + D_M | 3.5771e+06 s = 41.4 d |
| `wall_campaign_unfavorable_s`, overlap 0.35, gap 4 MeV, step 0.003 together | 1.1529e+07 s = 133.4 d = 0.365 yr |
| `wall_campaign_favorable_s`, overlap 0.74, gap 11 MeV, step 0.005 together | 3.0043e+06 s = 34.8 d |
| `wall_campaign_one_gate_per_qubit_s` | 1.6360e+07 s = 0.518 yr |

The last row uses `c12_layers_one_gate_per_qubit`: if each qubit enters only one non-Clifford gate per layer, the
deepest circuit has 8,469,011 layers, every run is limited by its depth (84.7 s against 21.3 s) and the campaign
takes 0.52 yr.

The model applies the wall rule to each run (the complete circuit and the average failed attempt). The study applies it
to each part of the shot. The two differ by the insertions only, 64 µs per accepted shot, so the walls agree with the
stored table to 4e-6.

**Ross-Selinger comparison.** `study_T_per_shot` replaces the rotation cost by the coherent leading Ross-Selinger term,
3 log2(N_R/0.005) = 75.85 T per rotation, with the same ANDs and exact T: 3.2106e+07 T, 1.50 times the headline
(`study_over_report`). For the 2028 circuit it is 69,102 T, 2.49 times. The chapter prints 6.91e4 and 3.2e7, 2.5 and 1.5
times.

**Model and energies.** `c12_couplings` is `c12_target_study/hamiltonian.json`. The fixed-node energy of 12C is
-92.35(51) MeV (`c12_energy_fixed_node`), 7.39 MeV below three exact 4He at -28.3202 each (`c12_below_three_he4_mev`).
8Be at -58.29(13) is bound by 1.65 MeV against two 4He at -28.320 (`be8_bound_against_two_he4_mev`). The chapter prints
1.6 MeV since card MD1223-97-7 (it printed 1.7, the difference of the rounded -58.3 and -28.32). The insertion carries
three units of lattice momentum (`C12_MOMENTUM_UNITS`): q = 3 × 2π/(8a) = 3π/(4a) = 332.1 MeV (`momentum_transfer_mev`).
One unit is 110.7 MeV.

**Step and signal (records).** The step and the momentum come from `c12_step_study/` and `c12_momentum_study/`, and the
model holds their results as records with file and key (section 3). What is computed and what is estimated:

| printed | value | status | source |
|---|---|---|---|
| allowance, a third of the tolerance 0.02 (card R7-ch02-03, 2026-12-25; was 0.0073, the triton's endpoint bias) | 0.0067 | set | `momentum_result.json`, `allowance` |
| exact cases inside the allowance at 0.004 | 18, A = 3 to 10, 111 to 443 MeV | computed at 0.005 and read at 0.004 with the step-squared law, which the runs at other steps confirm to 1.6% for 3H and 4He | `few_body` (12) and the dense lattices of `step_result.json` (6) |
| largest exact bias at 0.004 | 0.0060, 3H on 8^3 at 221 MeV | computed | `few_body`, `c_max` = 375.8 MeV^2 |
| 12C bias at 0.004, 332 MeV | 0.0003 (0.0013 unfavorable) | estimated from fixed-node inputs, not a bound | `c12_step.300`, `c_max` = 20.9 and 80.3 MeV^2 |
| 12C static strength at 332 MeV | 0.185(3) | computed, fixed node | `c12.momenta`, vector (3, 0, 0), `S` |
| 12C elastic strength at 332 MeV | below 0.024, no line seen | computed limit | `A_el_upper` |
| 12C inelastic strength | 0.173 (0.146 to 0.188) | computed | `S_inel`, `S_inel_range` |
| tolerance 0.02 over the inelastic strength | 0.116, about 12% | computed | `tolerance_over_S_inel` |
| smallest \|C\| at the first time, 0.04 | 0.077, printed as at least 0.07 (0.055 at three standard errors) | computed: positivity of the spectrum and the imaginary-time data at two standard errors, no model | `signal_result.json`, `c12.G_forward_40.band` |
| \|C\| at 0.10 and 0.20 | 0.03 to 0.12 | estimated: four families of smooth spectra fitted to the same data. The data alone allow zero to 0.19 | `signal_result.json`, `models` |
| tolerance 0.02 over that signal | 0.17 to 0.70, a sixth to two thirds | estimated | the row above |

At the favorable end, 0.005, exact 3H is outside the allowance from 221 MeV up (bias up to 0.0094), while exact 4He and
the 12C estimate stay inside. No exact case above A = 3 has a larger bias than the triton. The exports are
`step_bias_largest_exact`, `step_bias_c12_estimate`, `static_strength`, `elastic_strength_limit`,
`inelastic_strength`, `tolerance_over_inelastic_strength`, `signal_floor_first_time`, `signal_fitted_range` and
`tolerance_over_fitted_signal`.

#### Triton record (`triton_check`)

`counts('triton', n)` and `circuit(a, 'triton', n)` give the complete triton circuit in the occupation encoding:
7,884,133 rotations and 60,066 Toffolis at n = 100. Each C^nX ladder of 2n - 3 Toffolis is n - 1 ANDs (the last into a
spare scratch qubit) at 4 T with measured erasure, and the label erase, sort and spin decode count 4 T per Toffoli
(`TOFFOLI_ITEMS_TRITON`): 37,224 ANDs.

| steps | T per rotation | N_T |
|---|---|---|
| 25, 50, 100 | 25.32, 25.72, 26.19 | 7.0170e+07; 1.1517e+08; 2.0666e+08 |

The rotations are 99.8% of the T count. Of the 7,884,133 rotations, 6,835,104 (87%) are in the evolution term
58,752n + 9,504(n+1) and 1,048,596 (13%) in the loader. The chapter printed 909 LQ and 2.07e8 T for this shot until
card R6-ch02-04 (2026-12-25).

The study's own convention (`convention='study'`, coherent leading Ross-Selinger term at δ = 0.005, Toffolis rescaled to
4 T per AND) gives 2.4105e+08, 3.9903e+08 and 7.2283e+08 T, 3.50 times the record's count. The study files record the same
convention at 7 T per Toffoli, 7.2310e+08 T (`study_T_per_shot_at_7T`, checked by the tests).
`convention='coherent'` (`coherent_T_per_shot`) is the BRS fit with coherently adding errors: 3.931e+04 T for the 2028
circuit and 3.407e+08 T for the triton.

Its shots were 27,404 per estimate and 7,012 for the first result, each time at its own cost:
2 × 27,404 × (7.0170e+07 + 1.1517e+08 + 2.0666e+08) = 2.1485e+13 T, and 7,012 × 1.1517e+08 = 8.0755e+11 T for the first
result. ε_l = 0.1 / N_T = 4.8388e-10.

Fault bias (card R4-ch02-N02, 2026-12-21). The triton target also printed ε_l ≲ 1.5e-10 "to hold the fault bias below
±0.02". The record keeps it as `eps_l_fault_bias`. The assumption is that a hard fault anywhere in a shot randomizes the
Hadamard ancilla, so a faulty shot reads +1 or -1 with mean zero. A shot has a fault with probability N_T ε_l to first
order, the measured mean is (1 - N_T ε_l) C, and the complex bias is N_T ε_l |C|. Holding it below
η = `fault_bias_tolerance` = 0.02 needs ε_l ≤ η / (|C| N_T). With the exact |C| of
`2033_model_study/triton_results.json` (rows at Δτ = 0.002) and the record's N_T at each time:

| τ (MeV^-1) | steps | \|C\| exact | N_T | η / (\|C\| N_T) |
|---|---|---|---|---|
| 0.05 | 25 | 0.93974 | 7.0170e+07 | 3.033e-10 |
| 0.10 | 50 | 0.85148 | 1.1517e+08 | 2.040e-10 |
| 0.20 | 100 | 0.64899 | 2.0666e+08 | 1.491e-10 |

The deepest circuit binds, 1.4912e-10. At the 0.1-fault rate 4.8388e-10 the same model gives a bias of
0.1 × 0.64899 = 0.065 (`fault_bias_at_fault_budget`), 3.2 times the tolerance. No fault-propagation or noise simulation
backs the assumption, and the tag of `fault_bias_tolerance` is Assumed. The 12C target prints no such rate.

Depth (card MD1223-08-N, 2026-12-23): `depth_triton` lays the circuit out in layers on the clean qubits of the 909-LQ
register.

| part | rotation layers (`LAYERS_TRITON`) | from |
|---|---|---|
| loader | 2,411 | 2^20 - 1 commuting parity rotations, 437 in flight on 875 clean qubits |
| current | 11 | 432 mode phases, 44 in flight, and the reference-energy phase |
| Fourier transform, one way | 684 | 3 directions of 144 six-mode blocks, 15 Givens in 9 layers each |
| momentum phases | 40 | 2 rotations per mode |
| potential layer | 220 | 11 in-place layers of 4 rotations per site |

A step holds two transforms, the momentum phases and one potential layer. The 37,224 ANDs of the preparation run in
series, with one measurement layer per erasure. At 100 steps this gives D_T = 4.37e6, D_M = 3.7e4 and F* = 47 (62 at 25
steps, 52 at 50). Every shot is thus limited by its T-count, and the walls equal the serial ones: `wall_per_shot_s` =
206.7 s = 3.4 min, `wall_first_result_s` = 8.0755e+05 s = 9.3 d and `wall_campaign_s` = 2.1485e+07 s = 249 d = 0.68 yr. The
depth bound alone (`floor_wall_s`) is 49.6 d.

`2033_model_study/layer_schedule.py` re-derives the table from the Givens network and the on-site strings and stores it in
`layer_schedule.json`. The schedule assumes the fan-out of the loader parities onto the idle occupation qubits, idle label
and scratch qubits as synthesis ancillas, and Clifford gates and routing at no time. The loader layout decides the result.
As a Gray-code chain it would give a first result of 16 to 24 d and a campaign of 391 to 562 d.

Record of the triton check that the chapter printed until card R6-ch02-04 (2026-12-25): 909 LQ, 2.07e8 T; biases
0.00205, 0.00395, 0.00731, 0.00183; 0.706545, 0.293455, 9%; -8.48180, -6.44750 MeV (the 1.13% of the correlator
magnitude left the text with card MD1223-98-1 and stays in the test as a record). The values are `triton_check_lq`,
`triton_check_T_per_shot` and `2033_model_study/triton_results.json`, pinned by
`test_triton_check_numbers_are_the_study_record` and `test_triton_record_matches_construction_and_loader_checks`.
The three-body coupling is fitted to the 6^3 ground energy, and the same couplings give -15.12, -8.48 and -6.45 MeV
on 4^3, 6^3 and 8^3, so the record is not volume converged.

### Converged-basis 12C scaling row (codesign): `ch02_legacy._model_codesign`

`model(a, 'codesign')` hands off to `ch02_legacy.model`, which calls `_model_codesign`. The cost chain uses
`converged_strings`, `_route_i` and the report-wide helpers `eps_rot_for` and `t_per_rotation` in `common.py`. Every
number below is the model's output on 2026-12-21 (card R4-ch02-N06), at N_orb = 150 and N_orb = 200:

- Pauli strings per step = `converged_strings(N_orb)`. This is the Ch. 3 structured two-body count, 1,944,122,242 at
  165 orbitals (e_max = 8) and 14,842,974,100 at 286 orbitals (e_max = 10)
  (`applications/ch03_mu2e_0nubb/pauli/strings_emax{8,10}.json`, key `gamma`), interpolated as N_orb^3.696: 1.367e9 and
  3.958e9. N_orb = 150 is below the 165-orbital anchor, so that end is an extrapolation. The earlier count
  `pauli_fraction` × N_orb^4 = 0.5 N_orb^4 gave 2.531e8 and 8.0e8, 5.4 and 4.9 times fewer (card RV1118-2b,
  2026-11-18).
- Rotations per shot N_R = strings × `n_trotter_codesign` (200): 2.734e11 and 7.916e11.
- Per-rotation tolerance, randomized synthesis: ε_R = sqrt(`eps_syn` / N_R) with `eps_syn` = 0.01: 1.913e-7 and 1.124e-7.
- T per rotation, Bocharov-Roetteler-Svore fit: 1.15 log2(1/ε_R) + 9.2 = 34.866 and 35.748.
- T per shot = N_R × T per rotation = 9.532e12 and 2.830e13 (one `rot_synth` primitive, status SCALING). The chapter
  prints 9.5e12 to 2.8e13.
- Logical qubits = 4 N_orb + `n_anc` (200) = 800 and 1000.

`n_orb_conv`, `n_trotter_codesign` and `n_anc` are Assumed (card R4-ch02-N01, 2026-12-21, section 3).

The function also exports quantities the chapter does not print:

- shots 3.2e5-6.4e5 (ε_target^-2 × N_bin × N_comp with ε_target = 0.05, N_comp = 5, N_bin = (5-10) × 32 Nyquist τ
  points out to τ_max = 1/σ = 100 GeV^-1).
- per-shot wall time T × 1 µs + 0.1 ms = 9.532e6-2.830e7 s (110.3-327.5 days on one machine).
- the serial campaign, shots × per-shot wall = 9.67e4-5.74e5 years on one machine, which is 5 to 16 whole shots in
  five years.
- ε_l = 0.1/T = 3.53e-15 to 1.05e-14.
- the remaining intermediate keys (`--intermediates` lists them). The keys ending in `_stated` hold figures an earlier
  chapter text printed from the N_orb^4/2 count (1.7e4-1.1e5 years, 28-93 shots, ε_l 2-6e-14). They are kept for
  comparison only. The exploratory N_orb = 20 space and the route-(i) 40Ar comparison still use N_orb^4/2.

None of these enter `resources.json` beyond the register and T band.

Since the 2026-10-12 ruling the benchmarks and the 12C row use the same report-wide randomized convention. The chapter
no longer quotes the study's coherent counts (cut 2026-12-29). They stay in the model exports.

## 5. What the paper prints

Rows in `resources.json` (`ch: 2`), with the values as stored:

| era | label | lq | t | codesign |
|---|---|---|---|---|
| 2028 | Four-nucleon charge correlator, 3^3, complete | [37, 37] | [27748.317136396356, 27748.317136396356] | false |
| 2033 | 12C charge correlator, 8^3, first quantization | [600, 600] | [21343276.230380174, 21343276.230380174] | false |
| codesign | 12C converged-basis evolution scaling (incomplete circuit) | [800, 1000] | [9532000258526.762, 28297525975891.152] | true |

How each printed number is backed:

| printed (chapter box / Table 1.1) | model value | pinned by |
|---|---|---|
| 2028: 37 LQ; 2.77e4 T | `lq` 37; `hard_ops` 27,748.32 | `test_common.py::test_model_reproduces_published[2]` against `PUBLISHED['2028']` = (37, 2.77e4) at rel_tol 0.005; `test_ruling_2026_10_12_report_synthesis_convention_and_serial_walls` (2.7748e4); in the report tree also `test_table.py` (box at its printed precision, both copies of Table 1.1) |
| 2028: 6.91e4 in the study's coherent synthesis convention, rescaled to 4 T per AND | `study_T_per_shot` 69,102.18 | the ruling test (6.9102e4, 2.5x; 8.0302e4 at 7 T) and `test_2028_matches_independent_circuit_recount` against the study files |
| 2028: 27,404 shots per estimate; 164,424 shots | `shots_per_estimate`, `Result.shots` | `test_complete_counts_shots_and_depth_status` (exact) |
| 2028: at most 4.56e9 T; ≈ 1.3 h; 4.6-4.7 h with the circuit's depth | `campaign_T` 4.5625e+09; `wall_campaign_s` 4579 s; `wall_campaign_depth_s` | the ruling test; `test_2028_depth_wall_matches_the_circuit` |
| 2028: ε_l ≲ 3.6e-6 | `epsilon_l` 3.6038e-06 | the ruling test |
| 2028 table: 1.91e4, 2.34e4, 2.77e4 T | `costs_by_time` | the ruling test; `test_2028_matches_independent_circuit_recount` (n = 2, 6) compares the counts and the study-convention T with the study's recount files |
| 2033: 600 LQ, 108 position plus 492 workspace; 2.1e7 T | `lq` 600, `position_qubits`, `workspace_qubits`; `hard_ops` 2.1343e+07 | `test_model_reproduces_published[2]` against `PUBLISHED['2033']` = (600, 2.1e7) at rel_tol 0.02; `test_c12_headline_and_register`; `test_table.py` in the report tree |
| 2033: 2.9e7 T per accepted shot; ≈ 29 s per accepted shot | `T_per_accepted_shot` 2.9409e+07; `wall_per_accepted_shot_s` 29.41 s | `test_c12_accepted_shots_and_walls` |
| 2033: first result 43,822 accepted shots, 1.2e12 T, ≈ 14.4 d | `first_result_shots`, `first_result_T` 1.2403e+12, `wall_first_result_s` 1.2403e+06 s | same test |
| 2033: campaign 164,424 accepted shots, 4.7e12 T, ≈ 55 d; 133 d at the unfavorable ends | `Result.shots`, `campaign_T` 4.7371e+12, `wall_campaign_s` 4.7371e+06 s, `wall_campaign_unfavorable_s` 1.1529e+07 s | same test |
| 2033: ε_l ≲ 4.7e-9 at the deepest circuit | `epsilon_l` 4.6853e-09 | `test_c12_headline_and_register` |
| 2033 tally table: 8.4e6 (39%), 1.2e7 (54%), 1.4e6 (7%); 84 rounds, 410 filter steps run forward and backward (800, the filter window, until card R6-ch02-07, 2026-12-25), 50 steps; one step 2.8e4 T | `T_preparation`, `T_filter`, `T_evolution_with_insertions`, the three `share_` keys, `amplification_rounds`, `filter_steps_run`, `steps`, `T_step` | `test_c12_tally_table`; `test_c12_shot_reproduces_the_study_table` (every part against `c12_circuit_counts_target.json`) |
| 2033: the campaign takes 0.52 yr if each qubit enters only one non-Clifford gate per layer | `wall_campaign_one_gate_per_qubit_s` 1.6360e+07 s | `test_c12_depth` |
| 2033: D_T = 1.3e6 and F* = 17 | `t_depth_per_shot` 1.2709e+06, `meas_layers_per_shot` 4.3342e+05, `f_star` 16.8 | `test_c12_depth`, `test_c12_layer_split_file`, and the text pin in `test_text_model_and_comparison`. Until card MD1223-98-1 the text printed 2.1e6 and 12, which were D_T + D_M and N_T over that sum, and had no pin |
| 3.2e7 T with the coherent Ross-Selinger term, 1.5 times the count | `study_T_per_shot` 3.2106e+07, `study_over_report` 1.50 | `test_c12_ross_selinger_comparison` |
| 12C model: couplings, -92.4(5) MeV, 7.4(5) MeV below three 4He, q = 3π/(4a) ≈ 332 MeV, weight 8.7e-5, overlap 0.57 (0.35-0.74), gap 7.5 MeV (4-11), step 0.004 (0.003-0.005) | `couplings`, `c12_energy_mev`, `c12_below_three_he4_mev`, `momentum_transfer_mev`, `reference_weight`, `overlap2`, `gap_mev`, `step_input` | `test_c12_model_and_energies`, `test_c12_inputs_are_the_target_study_files` |
| 12C model: 8Be bound by 1.6 MeV | `be8_bound_against_two_he4_mev` 1.647 | `test_c12_model_and_energies` (1.65 from the stored energies -58.29 and twice -28.320) and the text pin in `test_text_model_and_comparison`. The text printed 1.7 until card MD1223-97-7 |
| 12C step: a third of the tolerance allowed (card R7-ch02-03), inside the allowance at 0.004 in eighteen exact cases with A = 3 to 10, and a fixed-node estimate of 0.0003 (0.0013 unfavorable) | `step_exact_cases` 18, `step_exact_nucleons` (3, 10), `step_bias_largest_exact` 0.0060, `step_bias_c12_estimate` (3.35e-4, 1.29e-3) | `test_c12_step_and_signal_records_are_the_study_files` against `momentum_result.json` and `step_result.json`; text pin in `test_text_tally_table_and_step` |
| 12C signal: static strength 0.185 (0.170 to 0.188), no elastic line above 0.024, correlator at most about 0.19, at least 0.07 at the first time, 0.03 to 0.12 at the other two from fitted spectra, tolerance a sixth to two thirds of it there (card R7-ch02-01) | `static_strength` 0.1848, `static_strength_error` 0.0027, `elastic_strength_limit` 0.0241, `signal_floor_first_time` 0.077, `signal_fitted_range` (0.029, 0.120), `tolerance_over_fitted_signal` (0.17, 0.70) | same two tests, against `momentum_result.json` and `signal_result.json` |
| Table 1.1: 600 LQ, 2e7 T, 14.4 d, 55 d | `lq`, `hard_ops`, `wall_first_result_s`, `wall_campaign_s` | `test_text_overview`, `test_table.py`, `test_results_table.py` in the report tree |
| converged-basis 12C: 800-1000 LQ; 9.5e12-2.8e13 T | `lq` (800, 1000); `hard_ops` (9.5320e12, 2.8298e13) | `test_model_reproduces_published[2]` against `PUBLISHED['codesign']` at rel_tol 0.1; the second-instance check in `test_table.py` |

Other tests. `test_fermionic_reference_and_observable_checks` checks the triton study's classical
cross-checks: energy and correlator agreement below 1e-9, second-order step convergence, and an 8^3 ground energy that
differs from the 6^3 one by more than 2 MeV, so the volume limitation stays visible.
`test_tighter_synthesis_budget_increases_count` checks that a tighter `eps_syn` raises the 12C and the triton count and that
`coherent_synthesis_allowance` moves only the Ross-Selinger comparison. `test_complete_counts_shots_and_depth_status`
checks that `t_depth_per_shot` and `f_star` stay `None` at 2028 and that `Result.wall_time_s` is the exported campaign.
The triton record keeps its tests: `test_triton_layer_schedule_record`, `test_triton_depth_and_walls`,
`test_triton_fault_bias_threshold` and the triton half of the ruling test. Three tests came with card MD1223-98-1:
`test_c12_step_and_signal_records_are_the_study_files`, `test_c12_insertion_at_three_units_of_momentum` (the insertion
built gate by gate at one to four units of momentum) and `test_c12_gate_lists_do_not_depend_on_the_step`. The five
`test_text_` functions pin the sentences, the tally table and the target rows of the chapter text, the Ch. 2 row of
Table 1.1 and the two Overview sentences that name Ch. 2 (the Trotter step and the logical-noise bias).

## 6. Circuit status

From `docs/CIRCUIT_STATUS.md` (generated by `python -m estimates --status`):

| era | primitive | count | T each | T total | status | source |
|---|---|---|---|---|---|---|
| 2028 | rotations | 1.19e+03 | 18.9 | 2.25e+04 | COMPILED | applications/ch02_neutrino_nucleus/neutrino_feasibility/LARGER_BOX.md |
| 2028 | Toffoli | 2.24e+03 | 2 | 4.48e+03 | COMPILED | same |
| 2028 | fixed_T | 744 | 1 | 744 | COMPILED | same |
| 2033 | potential layer | 471 | 2.58e+04 | 1.22e+07 | COMPILED | applications/ch02_neutrino_nucleus/c12_circuit/c12_circuit_counts_target.json |
| 2033 | kinetic layer | 460 | 1.79e+03 | 8.23e+05 | COMPILED | same |
| 2033 | reference loader, four species | 169 | 4.81e+04 | 8.13e+06 | COMPILED | same |
| 2033 | reflections of one amplification round | 84 | 2.62e+03 | 2.2e+05 | COMPILED | same |
| 2033 | phase gradient states | 48 | 23.2 | 1.11e+03 | SCALING | same |
| 2033 | filter phase rotations | 20 | 23.2 | 463 | SCALING | same |
| 2033 | current insertions | 1 | 16 | 16 | SCALING | same |
| codesign | rot_synth | 2.73e+11 | 34.9 | 9.53e+12 | SCALING | arxiv_2312_05344; bocharovRoettelerSvore2015, campbell2017 |

COMPILED 7, SCALING 4, CONJECTURE 0, UNSOURCED 0. COMPILED for 2028 means explicit unsynthesized circuits and an
independent gate recount exist. The rotations are still counted by the synthesis fit, not synthesized.

For the 2033 target the status is by part:

- Compiled as gate lists: one potential layer, one kinetic layer, the loader of one species, the two reflections. Each
  is tested in `c12_circuit/test_c12_circuit.py`: the phase of the potential layer against the direct site sum on 4,000
  configurations, and one symmetric step by state vector on small cases. The loader was tested gate by gate on 3 and 4
  qubits only, and the reflection for each group factor and not for the product.
- Counted: the shot totals, from the gate lists and the numbers of layers. The phase gradient states are counted as 48
  rotations and the filter phases as two rotations per cycle.
- Estimated: the two current insertions, 16 T. The overlap and the gap, which set the numbers of layers with the step,
  are estimates of `c12_target_study/` and not bounds. The step is computed for exact cases with A = 3 to 10 and
  estimated for 12C (`c12_step_study/`, `c12_momentum_study/`).
- Not done: the complete 600-qubit shot is not compiled as one circuit. Clifford gates, routing and fan-out are not
  counted, and the depth depends on that.

The triton record is a constructive allowance for the study's 908-qubit circuit (909 LQ with the synthesis ancilla),
which has not been exported as a full-register circuit. It has no rows in the status table since it left the headline.
The benchmark statuses are set in `_model_2028` and `_model_2033`. The converged-basis 12C status is set in
`ch02_legacy._model_codesign`, and its row is the N_orb = 150 end.

## 7. Open items and limitations

From `docs/OPEN_ITEMS.md`:

- The 2033 target is 12C on 8^3. Its layers are gate lists, and the complete shot is not compiled as one circuit
  (section 6). The insertions are estimated and the phase gradient states are counted as rotations.
- Overlap and gap are estimates. The step, 0.004 MeV^-1 (0.003 to 0.005), is computed for 18 exact cases with A = 3 to
  10 at 111 to 443 MeV and estimated for 12C from fixed-node inputs. None of the three is a bound for 12C. With all
  three at their unfavorable ends the campaign takes 133 d.
- No exact case was run at 0.004 itself. Each bias there is the coefficient at 0.005 times the step squared, a law
  that the other steps confirm to 1.6% for 3H and 4He and to 8% and 14% for A = 6 and 8 on 2^3. The three times are 10, 25 and 50 whole
  steps of 0.004.
- No exact 12C correlator exists on 8^3, so the model exports no fault-bias rate for the target. Its strength at
  332 MeV is a fixed-node estimate: 0.185(3), with no elastic line seen and a limit of 0.024. The forward-walked
  strength drifts with the projection time, and one set of nodes was run.
- The insertions are a constant of the count and are not built. The gate lists of the count file carry the angles of
  step 0.003, which do not enter the counts.
- The 2033 depth is a layer schedule of the gate lists with Clifford fan-out at no time: D_T = 1.3e6, D_M = 4.3e5,
  F* = 17. With one non-Clifford gate per qubit and layer the campaign takes 0.52 yr.
- The 2028 exports are the serial T-count bound, 1.3 h, beside the explicit circuit's 4.6-4.7 h.
- The triton record's T-depth is a layer schedule on its register, not a compiled circuit, and it assumes the loader
  layout of section 4. Its counts are constructive allowances.
- Rotation synthesis follows the report convention since 2026-10-12 (randomized BRS fit at ε_syn = 1e-2,
  `exact_synthesis = False`). The coherent leading Ross-Selinger term gives 2.5 and 1.5 times the headlines
  (`study_T_per_shot`), and coherent accumulation under the BRS fit would give 3.9e4 T for the 2028 circuit
  (`coherent_T_per_shot`).
- Physical accuracy of the finite-volume correlators and the logical-noise behavior of the circuits are not derived.
- The converged-basis 12C row is an evolution-scaling estimate on the legacy assumptions, not a complete response shot,
  with no step-error validation. Its orbital range, step count and workspace are Assumed with no derivation on record
  (card R4-ch02-N01, 2026-12-21).

From the chapter text (physics limits of the benchmarks as defined):

- The 12C estimate's step accuracy, three-body implementation, preparation and current/readout costs need their own
  audit.

- 2028: the couplings are not refitted to the 4.2 fm box or to physical helium; q a = 2π/3 gives large dispersion
  artifacts and q ≈ 295 MeV is beyond controlled pionless EFT. Validation is against the finite-volume Hamiltonian, not
  (e,e') data.
- 2033: s3 is chosen to put 12C at its measured energy, so its binding is an input. 8Be is bound in the model, where
  nature has it unbound. Spin dependence, the Coulomb force and two-body currents are omitted. At 332 MeV the lattice
  kinetic energy of a struck nucleon is 36 MeV against 59 MeV in the continuum, so the quasi-elastic region of the
  lattice lies below the physical one (`c12_momentum_study/README.md`, section 1).
- Neither benchmark establishes quantum advantage, a physical cross section, or a reduction of DUNE's systematic error.

Code-level points a reader should know:

- The adjustable inputs of the 2028 benchmark are `eps_syn`, `fault_budget`, `t_gate_s`, `shot_overhead_s` and
  `coherent_synthesis_allowance` (Ross-Selinger comparison only). Its step counts and gate counts are literals in
  `counts`. The 12C target adds its 37 fields: `Assumptions(c12_overlap2=Assumed(0.35))` reruns the shot with another
  overlap, and likewise for the gap, the step, the weight and the layer counts. `fault_bias_tolerance` moves the triton
  record only. The shot tolerances are literals in `shots_for` calls.
- `Assumptions` carries 104 fields (group C) that no exported number reads, with source line numbers that refer to a
  different version of the chapter text.
- The study data the tests compare against is in this folder (`neutrino_feasibility/`, `2033_model_study/`, `c12_circuit/`, `c12_target_study/`, `c12_step_study/`, `c12_momentum_study/`).

## 8. Conventions used

The report-wide conventions are described in the top-level `README.md`:

- the per-circuit rotation tolerance rule (ε_R = sqrt(10^-2 / N_R), randomized synthesis);
- 4 T per AND with measured uncompute where the register has the clean qubit (ruling R1, 2026-12-20; was 7 T per Toffoli);
- the logical-qubit count as the algorithmic register, excluding magic-state factories;
- the wall-time model (1 µs per T gate plus 0.1 ms per shot, serial on one machine).

Chapter 2 uses all four since the 2026-10-12 ruling (before it the two benchmarks counted rotations with coherent
Ross-Selinger synthesis at δ = 0.005 per circuit and quoted no wall time). The 2028 export is the
serial T-count form of the wall-time model, and the 2033 walls apply the depth correction with a layer schedule of the
12C gate lists.
