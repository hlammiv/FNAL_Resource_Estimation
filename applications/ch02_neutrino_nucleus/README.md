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
| 2033 | 12C charge correlator | three nucleons of each spin-isospin species, periodic 8^3 lattice, a = 1.4 fm, first quantization. SU(4)-symmetric two- and three-body contacts smeared over nearest neighbors (t = 10.5794, c2 = -35.56, c3 = 19.35 MeV, s = 0.3, s3 = 0.44). τ = 0.05, 0.10, 0.20 MeV^-1 (17, 34, 67 steps of Δτ = 0.2/67) | 600 LQ: 108 position plus 492 workspace, synthesis and Hadamard |
| check of the 2033 method (record) | fully mobile three-nucleon (triton) charge response | one proton and two neutrons, periodic 6^3 lattice, occupation encoding, singlet/triplet two-body contacts plus a three-body contact fitted in the 6^3 box; τ = 0.05, 0.10, 0.20 MeV^-1 (25, 50, 100 steps of Δτ = 0.002) | 909 LQ: 864 occupation modes plus 45 workspace/measurement |
| codesign | converged-basis 12C evolution scaling | second-quantized chiral NN+3N in N_orb = 150-200 orbitals, two-body Pauli strings per step counted as in Ch. 3 (1.37e9 to 3.96e9), 200 steps | 800-1000 LQ |

Each benchmark headline is the deepest complete executed circuit: fresh preparation, current insertion,
controlled evolution and measurement. The 2028 preparation is deterministic. The 2033 preparation is heralded: a
reference determinant, 84 rounds of amplitude amplification onto zero momentum and cubic-scalar symmetry, and a filter
onto the ground state. Its shots are thus accepted shots, and the T totals and wall times hold the failed attempts.
The converged-basis 12C row is an evolution-only scaling comparison, not a complete response shot.

The 2033 target is 12C since cards MD1223-97-1 to -6 (2026-12-25). Until then it was the triton on 6^3. The triton
stays in the model as a record, `triton_check(a)`, because the chapter still prints its count and its exact biases as
the check of the product formula. `model(a, '2033')` carries it under keys that start with `triton_check_`.

The register descriptions are from the chapter text. The model carries the totals: 37 (the study register 36,
`REGISTER_STUDY`, plus one synthesis ancilla), 600 for 12C (`c12_register`, the largest of the four parts of the shot),
909 for the triton record, and 4 N_orb + 200 for converged-basis 12C.

Study folders of the 2033 target, each with its own README:

| folder | what it holds |
|---|---|
| `c12_target_study/` | the frozen Hamiltonian (`hamiltonian.json`), fixed-node energies, the gap, the overlap and the weight of the reference (`c12_target_inputs.json`) |
| `c12_circuit/` | the layers built as gate lists and tested, the shot counted from them (`c12_circuit_counts_target.json`), and the split of its layers into T layers and measurement layers (`c12_layer_split_target.json`) |
| `c12_step_study/` | the product-formula step with the frozen Hamiltonian: exact biases for A = 3 to 10, fixed-node inputs and the estimate for 12C, the static and elastic strength of 12C, and the count rerun at the proposed step (`step_result.json`, `counts_step.json`). Not yet adopted by the model |
| `c12_momentum_study/` | the 12C charge signal against the lattice momentum (static, elastic and inelastic strength at 111 to 443 MeV), and the step at the higher momenta (`momentum_result.json`). Not yet adopted by the model |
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

`--chapter ch02` prints three blocks. ASSUMPTIONS lists all 167 fields of `Assumptions` with value, provenance tag and
source. INSTANCES prints the three rows this chapter writes to `resources.json`. EXPORTS prints, per era, the model's
register and per-shot T against the value printed in the chapter's benchmark box and its tolerance (`[ok]` when they
agree). It then prints the shot count, ε_l (the per-operation hard-fault rate, section 4), the wall time and the depth/factory keys (`-` for 2028, see section 4), and the primitive breakdown whose sum is the
headline. Nothing is written to disk.

The test file has 27 test functions (29 cases). The five text tests compare the chapter text with the model and run only
from `sync_paper.sh`, which puts a paper checkout beside the package. They skip in this repository. The others all run
here: the study data they compare against (`neutrino_feasibility/`, `2033_model_study/`, `c12_circuit/`,
`c12_target_study/`) is in this folder. The register and per-shot T of each era are also pinned by
`test_model_reproduces_published[2]` in `test_common.py` (section 5).

## 3. Assumptions

`Assumptions` in `ch02_nu_nucleus.py` adds 26 fields to the 141 it inherits from `ch02_legacy.Assumptions`:
`coherent_synthesis_allowance` (Ross-Selinger comparison only), `fault_bias_tolerance` (card R4-ch02-N02, 2026-12-21,
read by the triton record only) and the 24 inputs of the 12C target (cards MD1223-97, 2026-12-25). The table below is
the output of `dump_assumptions.py`, pasted
unedited. It groups the fields by which code path reads them, measured by running `model(a, era)` for each era on an object
that records attribute reads. Values are the Python value of each field; source strings are the code's own, verbatim; the
code's notes are printed for group A and are otherwise in `ch02_legacy.py`. Six Assumed fields cite an internal
decision record rather than a publication (`R1`, `R2`, `R3`, `E27`, `TRACKED_CHANGES.md`); read them as working
assumptions. Provenance: Cited (key) means a published source gives the value; Assumed is a working assumption; Stated-not-derived
means the chapter asserts the number without derivation.

Things to know before reading it:

- The 30 fields of group A enter the 2028 and 2033 numbers. The 2028 step counts, gate counts per step and register are
  literals in `counts` and `REGISTER_STUDY`, as are those of the triton record.
- Every 12C field names a file and a key of this folder as its source, and
  `test_c12_inputs_are_the_target_study_files`, `test_c12_layer_counts_are_the_gate_list_file` and
  `test_c12_layer_split_file` compare each value with that file. Overlap, gap and step are tagged Assumed: they are
  estimates or extrapolations of the target study and not bounds. The counts of the gate lists are tagged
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

167 fields: Cited 43, Assumed 40, Stated-not-derived 84

#### A. Read by the 2028 and 2033 benchmarks (`model`, ch02_nu_nucleus.py): 30 fields

| name | value | provenance | source | note |
|---|---|---|---|---|
| `eps_syn` | `0.01` | Assumed | TRACKED_CHANGES.md R-TOL (H. Lamm, 2026-09-29) | ruling R-TOL: total synthesis error per shot 1e-2, report-wide; eps_rot = sqrt(eps_syn/N_rot) per circuit (randomized synthesis) |
| `t_gate_s` | `1e-06` | Assumed | app01:2028,2033 boxes | 1 us per T-gate (hard operation), the report-wide wall-time convention of ruling R8 (H. Lamm, 2026-09-29; convention in Ch. 1); was 10e-6. R9 (2026-10-02) renamed it from logical_cycle_s. app01 2028 box campaign '~1.8 h'; 2033 box '~3.4 min per shot' |
| `shot_overhead_s` | `0.0001` | Assumed | E27; ch08_baryogenesis.py | per-shot overhead t0 ~ 0.1 ms (register initialization, final readout, decode), the report rule stated in Ch. 1; as Ch. 8 shot_overhead_s. 0.1% of the 2028 shot, < 2e-7 of a 2033 shot: no printed number moves (E27) |
| `fault_budget` | `0.1` | Stated-not-derived | app01:100,137 | 'expected number of logical faults per circuit to <~ 0.1'; '<= 0.1-expected-fault budget per shot' |
| `coherent_synthesis_allowance` | `0.005` | Assumed | app01:eq:nu_synthesis (pre-2026-10-12) | The chapter authors' study convention (sensitivity only since the 2026-10-12 ruling): coherent leading Ross-Selinger synthesis, delta_syn = 0.005 shared among N_R rotations; reproduces the study files' T_RS_leading_estimate / leading_T |
| `fault_bias_tolerance` | `0.02` | Assumed | app01 before 2026-12-25: 2033 target, 'to hold the fault bias below +-0.02' | RECORD since MD1223-97 (2026-12-25), read by triton_check only: the 12C target prints no fault-bias error rate. The triton target held the fault bias to the statistical tolerance of one estimate, eta = 0.02. The bias model assumes that a hard fault anywhere in a shot randomizes the Hadamard ancilla, so a faulty shot reads +1 or -1 with mean zero. No fault-propagation or noise simulation backs this. Card R4-ch02-N02, 2026-12-21 |
| `c12_overlap2` | `0.57` | Assumed | applications/ch02_neutrino_nucleus/c12_target_study/c12_target_inputs.json, gamma2[0] | overlap squared of the reference determinant with the ground state, after projection on zero momentum and cubic-scalar symmetry. Extrapolated: the linear trend of computed overlaps with the variational energy, read at -92 MeV. Not a bound |
| `c12_overlap2_ends` | `(0.35, 0.74)` | Assumed | applications/ch02_neutrino_nucleus/c12_target_study/c12_target_inputs.json, gamma2[1], gamma2[2] | (unfavorable, favorable). 0.74(3) is the fixed-node value with the nodes of the reference. 0.35 is set below a more cautious combination that gives 0.40. Judgments, not confidence limits |
| `c12_gap_mev` | `7.5` | Assumed | applications/ch02_neutrino_nucleus/c12_target_study/c12_target_inputs.json, gap[0] | gap to the next state of zero momentum and cubic-scalar symmetry, MeV. An estimate from four pieces of evidence (two variational roots 10.9, fixed node with the nodes of the excited root 7.6(1.0), breakup threshold 5.7(5), threshold plus scattering shift up to 9.3). Not a bound |
| `c12_gap_mev_ends` | `(4.0, 11.0)` | Assumed | applications/ch02_neutrino_nucleus/c12_target_study/c12_target_inputs.json, gap[1], gap[2] | (unfavorable, favorable), MeV. A state still lower is not excluded |
| `c12_step` | `0.003` | Assumed | applications/ch02_neutrino_nucleus/c12_target_study/c12_target_inputs.json, dt[0] | product-formula step, MeV^-1, for the triton's endpoint bias. Extrapolated in c12_refit_study from exact A = 3 and 4 biases for the earlier couplings, and not recomputed for the frozen ones. The least tested input |
| `c12_step_ends` | `(0.002, 0.005)` | Assumed | applications/ch02_neutrino_nucleus/c12_target_study/c12_target_inputs.json, dt[1], dt[2] | (unfavorable, favorable), MeV^-1 |
| `c12_reference_weight` | `8.68e-05` | Assumed | applications/ch02_neutrino_nucleus/c12_target_study/c12_target_inputs.json, w | COMPUTED record: weight of the reference determinant in the sector of zero momentum and cubic-scalar symmetry (c12_target_study/ov_ref.json best_overlap.w = 8.682e-5). It sets the amplification rounds, 84 |
| `c12_filter_residual` | `0.001` | Assumed | applications/ch02_neutrino_nucleus/first_quantized_scoping/scoping.py INFID | residual excited-state weight after the filter. It sets the number of filter cycles |
| `c12_potential_layer` | `(('ands', 4160), ('rotations', 397), ('fixed_T', 0))` | Stated-not-derived | applications/ch02_neutrino_nucleus/c12_circuit/c12_circuit_counts_target.json, points.best.V | one controlled potential layer: compares the positions of all pairs, counts the neighbors of each nucleon, applies the phases from the counters. 458 ancillas held |
| `c12_kinetic_layer` | `(('ands', 194), ('rotations', 22), ('fixed_T', 504))` | Stated-not-derived | applications/ch02_neutrino_nucleus/c12_circuit/c12_circuit_counts_target.json, points.best.K | one kinetic layer: exact Fourier transform on each three-bit coordinate (11 T), momentum phases through Hamming weights |
| `c12_orbital_step` | `(('ands', 2948), ('rotations', 10), ('fixed_T', 2))` | Stated-not-derived | applications/ch02_neutrino_nucleus/c12_circuit/c12_circuit_counts_target.json, points.best.orbital_step | loader and antisymmetrization of one species (three nucleons) by table lookup. Four species per preparation. 108 lookup ancillas per species |
| `c12_symmetric_reflection` | `(('ands', 517), ('rotations', 4), ('fixed_T', 8))` | Stated-not-derived | applications/ch02_neutrino_nucleus/c12_circuit/c12_circuit_counts_target.json, points.best.symmetric_reflection | reflection about the symmetric sector: 512 translations and 48 cubic operations |
| `c12_zero_reflection` | `(('ands', 114), ('rotations', 0), ('fixed_T', 0))` | Stated-not-derived | applications/ch02_neutrino_nucleus/c12_circuit/c12_circuit_counts_target.json, points.best.zero_reflection | reflection about zero on 116 qubits |
| `c12_insertion_t` | `16` | Assumed | applications/ch02_neutrino_nucleus/c12_circuit/c12_circuit_counts.py, main: ins = B(fix=16, dep=8) | ESTIMATED, not built: the two controlled current insertions exp(i q x), each a controlled T, S and Z, 16 T in 8 layers |
| `c12_insertion_t_layers` | `8` | Assumed | applications/ch02_neutrino_nucleus/c12_circuit/c12_layer_split_target.json, insertion_t_layers | T layers of the two insertions, estimated with them |
| `c12_rotation_t_layers` | `25` | Assumed | applications/ch02_neutrino_nucleus/c12_circuit/c12_layer_split_target.json, rotation_t_layers | T layers of one rotation in the schedule. Its T gates are serial. The count per rotation is 23 to 25 here, rounded up |
| `c12_layers` | `(('potential', 1922, 370), ('step', 2154, 455), ('orbital_step', 1240, 1062), ('symmetric_reflection', 579, 477), ('zero_reflection', 6, 6))` | Stated-not-derived | applications/ch02_neutrino_nucleus/c12_circuit/c12_layer_split_target.json, layers.sharing | operations that only read a qubit may share a layer (Clifford fan-out at no time), at most 12 rotations at once. The sums are the layers of applications/ch02_neutrino_nucleus/c12_circuit/c12_circuit_counts_target.json, points.best |
| `c12_layers_one_gate_per_qubit` | `(('potential', 12307, 2525), ('step', 13053, 2647), ('orbital_step', 3028, 2853), ('symmetric_reflection', 579, 477), ('zero_reflection', 6, 6))` | Stated-not-derived | applications/ch02_neutrino_nucleus/c12_circuit/c12_layer_split_target.json, layers.exclusive | a qubit takes part in one non-Clifford operation per layer. The sums are the layers of applications/ch02_neutrino_nucleus/c12_circuit/c12_circuit_counts_target.json, points['best, one gate per qubit and layer'] |
| `c12_register` | `(('potential', 579), ('kinetic', 185), ('preparation', 600), ('reflection', 290))` | Stated-not-derived | applications/ch02_neutrino_nucleus/c12_circuit/c12_circuit_counts_target.json, points.best.LQ | qubits live in each part of the shot, the 108 position qubits included. The register is the largest. Potential: 108 + control + 458 held + 12 synthesis. Preparation: 108 + 8 + four species x (12 gradient + 108 lookup + 1) |
| `c12_couplings` | `(('t', 10.5794), ('s', 0.3), ('s3', 0.44), ('c2', -35.56), ('c3', 19.35))` | Stated-not-derived | applications/ch02_neutrino_nucleus/c12_target_study/hamiltonian.json, parameters | MeV. c2 and c3 fitted to 3H = -8.48 on 8^3 and 4He = -28.96 on 6^3, s3 chosen to put 12C at its measured energy |
| `c12_energy_fixed_node` | `-92.35172` | Assumed | applications/ch02_neutrino_nucleus/c12_target_study/fn_target.jsonl, tag c12_t44_K12, E_FN | COMPUTED record: fixed-node energy of 12C on 8^3 with 12 determinants, MeV. An upper bound up to statistics and population bias |
| `c12_energy_error` | `0.51` | Assumed | applications/ch02_neutrino_nucleus/c12_target_study/traces.json, c12_t44_K12, E['0.3'][1] | COMPUTED record: block error of that energy, MeV |
| `be8_energy_fixed_node` | `-58.28776` | Assumed | applications/ch02_neutrino_nucleus/c12_target_study/fn_target.jsonl, tag be8_t44_K4, E_FN | COMPUTED record: fixed-node energy of 8Be on 8^3 with 4 determinants, MeV. Block error 0.13 (traces.json, be8_t44_K4). The study README rounds it to -58.3(1) |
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

Composition of the central shot (overlap squared 0.57, gap 7.5 MeV, step 0.003 MeV^-1):

- Preparation: 2 × 84 + 1 = 169 loaders of the four species, 84 pairs of reflections and 48 rotations for the phase
  gradient states. The 84 rounds follow from the weight of the reference, 8.68e-5 (`c12_amplification`). They reach a
  weight of 0.99999.
- Filter: a rodeo filter of 10 cycles (`c12_filter`, residual excited weight `c12_filter_residual` = 1e-3) with a total
  evolution time of 10 × 0.8 × 3 / gap = 3.2 MeV^-1, which is 1,072 steps of 0.2/67 MeV^-1. The two branches of the
  control run forward and backward, so half the steps suffice: 536 + 10 = 546 steps, 10 more potential layers and 20
  phase rotations.
- Insertions: two controlled exp(i q x), estimated at 16 T in 8 layers (`c12_insertion_t`). They are not built.
- Evolution to τ = 0.05, 0.10, 0.20: 17, 34, 67 steps and one more potential layer.

The deepest circuit has 268,378 rotations, 4,760,614 ANDs and 310,992 other exact T. One rate serves the shot,
ε_R = sqrt(0.01 / 268,378) = 1.93e-4 and 23.39 T per rotation.

| part | T | share |
|---|---|---|
| reference determinant and 84 amplification rounds | 8.3525e+06 | 32.6% |
| filter, 1,072 steps | 1.5395e+07 | 60.1% |
| evolution to τ = 0.20 in 67 steps, with the insertions | 1.8832e+06 | 7.3% |
| shot (`hard_ops`) | 2.5631e+07 | |

One step is 27,720 T (`T_step`): potential layer 25,926, kinetic layer 1,795. `costs_by_time` holds the complete
circuit at each time: 2.4245e+07, 2.4716e+07, 2.5631e+07 T.

Headline breakdown (`Result.breakdown`, seven rows that sum to the headline):

| primitive | count | T each | T total | status |
|---|---|---|---|---|
| potential layer | 624 | 25,926 | 1.6178e+07 | COMPILED (gate list) |
| kinetic layer | 613 | 1,795 | 1.1001e+06 | COMPILED (gate list) |
| reference loader, four species | 169 | 48,112 | 8.1309e+06 | COMPILED (gate list) |
| reflections of one amplification round | 84 | 2,626 | 2.2055e+05 | COMPILED (gate lists) |
| phase gradient states | 48 | 23.39 | 1,123 | SCALING (counted) |
| filter phase rotations | 20 | 23.39 | 468 | SCALING (counted) |
| current insertions | 1 | 16 | 16 | SCALING (estimated) |

**Accepted shots.** An attempt that starts in an excited state is rejected at its first failing filter cycle, after
2.02 of the 10 cycles on average (`c12_cycles_before_abort`). An accepted shot thus costs 1/0.57 = 1.754 attempts: the
complete circuit once and the average failed attempt, 1.1463e+07 T, 0.754 times. Expected T per accepted shot
(`T_expected_by_time`): 3.2892e+07, 3.3363e+07, 3.4278e+07 at the three times. The chapter prints 2.6e7 T per shot and
3.4e7 per accepted shot.

**Shots and totals.** 27,404 accepted shots per estimate and 164,424 for the six, 7,012 for the first result (Re and Im
at τ = 0.10, η = 0.05). First result: 7,012 × 3.3363e+07 = 2.3394e+11 T (`first_result_T`). Campaign:
2 × 27,404 × (3.2892e+07 + 3.3363e+07 + 3.4278e+07) = 5.5100e+12 T (`campaign_T`).

**Logical error rate.** `epsilon_l` = 0.1 / 2.5631e+07 = 3.9016e-09, the rate at which the deepest circuit expects 0.1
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
| filter | 1,195,554 | 252,130 |
| insertions | 8 | 0 |
| evolution | 146,240 | 30,855 |
| shot | 1,600,502 | 503,035 |

Exports: `t_depth_per_shot` = D_T = 1.6005e+06, `meas_layers_per_shot` = D_M = 5.0304e+05, `f_star` = N_T / D_T = 16.0.
The sum D_T + D_M = 2,103,537 is what the study calls layers (`reaction_layers_per_shot`), and N_T over that sum is 12.2
(`t_per_reaction_layer`). A run takes the longer of N_T × 1 µs and (D_T + D_M) × 10 µs: 25.6 s against 21.0 s, so every
run is limited by its T-count. Each attempt adds 0.1 ms.

| export | value |
|---|---|
| `wall_per_accepted_shot_s` (τ = 0.20, failed attempts included) | 34.28 s |
| `wall_first_result_s` | 2.3394e+05 s = 2.71 d |
| `wall_campaign_s` | 5.5101e+06 s = 63.8 d = 0.175 yr |
| `floor_wall_s`, the depth bound of the campaign with D_T + D_M | 4.2966e+06 s = 49.7 d |
| `wall_campaign_unfavorable_s`, overlap 0.35, gap 4 MeV, step 0.002 together | 1.5263e+07 s = 176.7 d |
| `wall_campaign_favorable_s`, overlap 0.74, gap 11 MeV, step 0.005 together | 3.0073e+06 s = 34.8 d |
| `wall_campaign_one_gate_per_qubit_s` | 2.0690e+07 s = 0.656 yr |

The last row uses `c12_layers_one_gate_per_qubit`: if each qubit enters only one non-Clifford gate per layer, the
deepest circuit has 10,871,111 layers, every run is limited by its depth (108.7 s against 25.6 s) and the campaign
takes 0.66 yr.

The model applies the wall rule to each run (the complete circuit and the average failed attempt). The study applies it
to each part of the shot. The two differ by the insertions only, 64 µs per accepted shot, so the walls agree with the
stored table to 4e-6.

**Ross-Selinger comparison.** `study_T_per_shot` replaces the rotation cost by the coherent leading Ross-Selinger term,
3 log2(N_R/0.005) = 77.03 T per rotation, with the same ANDs and exact T: 4.0027e+07 T, 1.56 times the headline
(`study_over_report`). For the 2028 circuit it is 69,102 T, 2.49 times. The chapter prints 6.91e4 and 4.0e7, 2.5 and 1.6
times.

**Model and energies.** `c12_couplings` is `c12_target_study/hamiltonian.json`. The fixed-node energy of 12C is
-92.35(51) MeV (`c12_energy_fixed_node`), 7.39 MeV below three exact 4He at -28.3202 each (`c12_below_three_he4_mev`).
8Be at -58.29(13) is bound by 1.65 MeV against two 4He (`be8_bound_against_two_he4_mev`). The chapter prints 1.7 MeV,
which is the difference of the rounded -58.3 and -28.32 of the study README. q = 2π/(8a) = 110.7 MeV.

#### Triton record (`triton_check`)

`counts('triton', n)` and `circuit(a, 'triton', n)` give the complete triton circuit in the occupation encoding:
7,884,133 rotations and 60,066 Toffolis at n = 100. Each C^nX ladder of 2n - 3 Toffolis is n - 1 ANDs (the last into a
spare scratch qubit) at 4 T with measured erasure, and the label erase, sort and spin decode count 4 T per Toffoli
(`TOFFOLI_ITEMS_TRITON`): 37,224 ANDs.

| steps | T per rotation | N_T |
|---|---|---|
| 25, 50, 100 | 25.32, 25.72, 26.19 | 7.0170e+07; 1.1517e+08; 2.0666e+08 |

The rotations are 99.8% of the T count. Of the 7,884,133 rotations, 6,835,104 (87%) are in the evolution term
58,752n + 9,504(n+1) and 1,048,596 (13%) in the loader. The chapter prints 909 LQ and 2.07e8 T for this shot.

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
quotes the study's coherent counts in the sentence after Eq. (nu_synthesis).

## 5. What the paper prints

Rows in `resources.json` (`ch: 2`), with the values as stored:

| era | label | lq | t | codesign |
|---|---|---|---|---|
| 2028 | Four-nucleon charge correlator, 3^3, complete | [37, 37] | [27748.317136396356, 27748.317136396356] | false |
| 2033 | 12C charge correlator, 8^3, first quantization | [600, 600] | [25630732.602003053, 25630732.602003053] | false |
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
| 2033: 600 LQ, 108 position plus 492 workspace; 2.6e7 T | `lq` 600, `position_qubits`, `workspace_qubits`; `hard_ops` 2.5631e+07 | `test_model_reproduces_published[2]` against `PUBLISHED['2033']` = (600, 2.6e7) at rel_tol 0.02; `test_c12_headline_and_register`; `test_table.py` in the report tree |
| 2033: 3.4e7 T per accepted shot; ≈ 34 s per accepted shot | `T_per_accepted_shot` 3.4278e+07; `wall_per_accepted_shot_s` 34.28 s | `test_c12_accepted_shots_and_walls` |
| 2033: first result 7,012 accepted shots, 2.3e11 T, ≈ 2.7 d | `first_result_shots`, `first_result_T` 2.3394e+11, `wall_first_result_s` 2.3394e+05 s | same test |
| 2033: campaign 164,424 accepted shots, 5.5e12 T, ≈ 64 d; 177 d at the unfavorable ends | `Result.shots`, `campaign_T` 5.5100e+12, `wall_campaign_s` 5.5101e+06 s, `wall_campaign_unfavorable_s` 1.5263e+07 s | same test |
| 2033: ε_l ≲ 3.9e-9 at the deepest circuit | `epsilon_l` 3.9016e-09 | `test_c12_headline_and_register` |
| 2033 tally table: 8.4e6 (33%), 1.5e7 (60%), 1.9e6 (7%); 84 rounds, 1,072 filter steps, 67 steps; one step 2.8e4 T | `T_preparation`, `T_filter`, `T_evolution_with_insertions`, the three `share_` keys, `amplification_rounds`, `filter_steps`, `steps`, `T_step` | `test_c12_tally_table`; `test_c12_shot_reproduces_the_study_table` (every part against `c12_circuit_counts_target.json`) |
| 2033: the campaign takes 0.66 yr if each qubit enters only one non-Clifford gate per layer | `wall_campaign_one_gate_per_qubit_s` 2.0690e+07 s | `test_c12_depth` |
| 2033: "D_T = 2.1e6 and F* = 12" (accepted text) | `t_depth_per_shot` 1.6005e+06, `meas_layers_per_shot` 5.0304e+05, `f_star` 16.0. The text's 2.1e6 is D_T + D_M and its 12 is N_T over that sum | `test_c12_depth`, `test_c12_layer_split_file`. No text pin: the sentence should read D_T = 1.6e6 and F* = 16 |
| 4.0e7 T with the coherent Ross-Selinger term, 1.6 times the count | `study_T_per_shot` 4.0027e+07, `study_over_report` 1.56 | `test_c12_ross_selinger_comparison` |
| 12C model: couplings, -92.4(5) MeV, 7.4(5) MeV below three 4He, q ≈ 111 MeV, weight 8.7e-5, overlap 0.57 (0.35-0.74), gap 7.5 MeV (4-11), step 0.003 (0.002-0.005) | `couplings`, `c12_energy_mev`, `c12_below_three_he4_mev`, `momentum_transfer_mev`, `reference_weight`, `overlap2`, `gap_mev`, `step_input` | `test_c12_model_and_energies`, `test_c12_inputs_are_the_target_study_files` |
| 12C model: 8Be bound by 1.7 MeV | `be8_bound_against_two_he4_mev` 1.647 | `test_c12_model_and_energies` (1.65 from the stored energies, 1.7 from the rounded ones). No text pin |
| triton check: 909 LQ, 2.07e8 T; biases 0.00205, 0.00395, 0.00731, 1.13%, 0.00183; 0.706545, 0.293455, 9%; -8.48180, -6.44750 MeV | `triton_check_lq`, `triton_check_T_per_shot`; `2033_model_study/triton_results.json` | `test_triton_check_numbers_the_chapter_prints`, `test_triton_record_matches_construction_and_loader_checks` |
| Table 1.1: 600 LQ, 3e7 T, 2.7 d, 64 d | `lq`, `hard_ops`, `wall_first_result_s`, `wall_campaign_s` | `test_text_overview`, `test_table.py`, `test_results_table.py` in the report tree |
| converged-basis 12C: 800-1000 LQ; 9.5e12-2.8e13 T | `lq` (800, 1000); `hard_ops` (9.5320e12, 2.8298e13) | `test_model_reproduces_published[2]` against `PUBLISHED['codesign']` at rel_tol 0.1; the second-instance check in `test_table.py` |

Other tests. `test_fermionic_reference_and_observable_checks` checks the triton study's classical
cross-checks: energy and correlator agreement below 1e-9, second-order step convergence, and an 8^3 ground energy that
differs from the 6^3 one by more than 2 MeV, so the volume limitation stays visible.
`test_tighter_synthesis_budget_increases_count` checks that a tighter `eps_syn` raises the 12C and the triton count and that
`coherent_synthesis_allowance` moves only the Ross-Selinger comparison. `test_complete_counts_shots_and_depth_status`
checks that `t_depth_per_shot` and `f_star` stay `None` at 2028 and that `Result.wall_time_s` is the exported campaign.
The triton record keeps its tests: `test_triton_layer_schedule_record`, `test_triton_depth_and_walls`,
`test_triton_fault_bias_threshold` and the triton half of the ruling test. The five `test_text_` functions pin the
sentences, the tally table and the target rows of the chapter text and the Ch. 2 row of Table 1.1.

## 6. Circuit status

From `docs/CIRCUIT_STATUS.md` (generated by `python -m estimates --status`):

| era | primitive | count | T each | T total | status | source |
|---|---|---|---|---|---|---|
| 2028 | rotations | 1.19e+03 | 18.9 | 2.25e+04 | COMPILED | applications/ch02_neutrino_nucleus/neutrino_feasibility/LARGER_BOX.md |
| 2028 | Toffoli | 2.24e+03 | 2 | 4.48e+03 | COMPILED | same |
| 2028 | fixed_T | 744 | 1 | 744 | COMPILED | same |
| 2033 | potential layer | 624 | 2.59e+04 | 1.62e+07 | COMPILED | applications/ch02_neutrino_nucleus/c12_circuit/c12_circuit_counts_target.json |
| 2033 | kinetic layer | 613 | 1.79e+03 | 1.1e+06 | COMPILED | same |
| 2033 | reference loader, four species | 169 | 4.81e+04 | 8.13e+06 | COMPILED | same |
| 2033 | reflections of one amplification round | 84 | 2.63e+03 | 2.21e+05 | COMPILED | same |
| 2033 | phase gradient states | 48 | 23.4 | 1.12e+03 | SCALING | same |
| 2033 | filter phase rotations | 20 | 23.4 | 468 | SCALING | same |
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
- Estimated: the two current insertions, 16 T. The overlap, the gap and the step, which set the numbers of layers, are
  estimates or extrapolations of `c12_target_study/` and not bounds.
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
- Overlap, gap and step are estimates or extrapolations and none is a bound. The step was extrapolated from exact A = 3
  and 4 for earlier couplings and is the least tested input. With all three at their unfavorable ends the campaign takes
  177 d.
- No exact 12C correlator exists on 8^3 and its elastic part is not computed. The model thus exports no bias and no
  fault-bias rate for the target.
- The 2033 depth is a layer schedule of the gate lists with Clifford fan-out at no time: D_T = 1.6e6, D_M = 5.0e5,
  F* = 16. With one non-Clifford gate per qubit and layer the campaign takes 0.66 yr.
- The 2028 exports are the serial T-count bound, 1.3 h, beside the explicit circuit's 4.6-4.7 h.
- The triton record's T-depth is a layer schedule on its register, not a compiled circuit, and it assumes the loader
  layout of section 4. Its counts are constructive allowances.
- Rotation synthesis follows the report convention since 2026-10-12 (randomized BRS fit at ε_syn = 1e-2,
  `exact_synthesis = False`). The coherent leading Ross-Selinger term gives 2.5 and 1.6 times the headlines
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
  nature has it unbound. Spin dependence, the Coulomb force and two-body currents are omitted. The elastic form factor
  of 12C is not computed, so the size of the inelastic signal against the ±0.02 tolerance is not known.
- Triton check: the three-body coupling is fitted to the 6^3 ground energy, and the same couplings give -15.12, -8.48 and -6.45 MeV
  on 4^3, 6^3 and 8^3, so the check is not volume converged.
- Neither benchmark establishes quantum advantage, a physical cross section, or a reduction of DUNE's systematic error.

Code-level points a reader should know:

- The adjustable inputs of the 2028 benchmark are `eps_syn`, `fault_budget`, `t_gate_s`, `shot_overhead_s` and
  `coherent_synthesis_allowance` (Ross-Selinger comparison only). Its step counts and gate counts are literals in
  `counts`. The 12C target adds its 24 fields: `Assumptions(c12_overlap2=Assumed(0.35))` reruns the shot with another
  overlap, and likewise for the gap, the step, the weight and the layer counts. `fault_bias_tolerance` moves the triton
  record only. The shot tolerances are literals in `shots_for` calls.
- `Assumptions` carries 104 fields (group C) that no exported number reads, with source line numbers that refer to a
  different version of the chapter text.
- The study data the tests compare against is in this folder (`neutrino_feasibility/`, `2033_model_study/`, `c12_circuit/`, `c12_target_study/`).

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
