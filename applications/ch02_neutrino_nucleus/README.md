# Chapter 2: neutrino-nucleus response for DUNE

Model: `estimates/ch02_nu_nucleus.py` (benchmarks) and `estimates/ch02_legacy.py` (the longer-term 12C scaling row).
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
| 2033 | fully mobile three-nucleon (triton) charge response | one proton and two neutrons, periodic 6^3 lattice, singlet/triplet two-body contacts plus a three-body contact fitted in the 6^3 box; τ = 0.05, 0.10, 0.20 MeV^-1 (25, 50, 100 steps of Δτ = 0.002) | 909 LQ: 864 occupation modes plus 45 workspace/measurement |
| codesign | converged-basis 12C evolution scaling | second-quantized chiral NN+3N in N_orb = 150-200 orbitals, two-body Pauli strings per step counted as in Ch. 3 (1.37e9 to 3.96e9), 200 steps | 800-1000 LQ |

Each benchmark headline is the deepest complete executed circuit: fresh deterministic preparation, current insertion,
controlled evolution and measurement. The 12C row is an evolution-only scaling comparison, not a complete response shot.
The register descriptions are from the chapter text. The model carries the totals: 37 and 909, each the study
register (36 and 908, `REGISTER_STUDY`) plus one synthesis ancilla, and 4 N_orb + 200 for 12C.

## 2. How to run

From the repository root:

```
python -m estimates --chapter ch02                  # assumptions, resources.json rows, per-era exports
python -m estimates --chapter ch02 --intermediates  # also every intermediate the model records
pytest estimates/tests/test_ch02_nu_nucleus.py -q
python applications/ch02_neutrino_nucleus/dump_assumptions.py   # the tables in section 3
```

`--chapter ch02` prints three blocks. ASSUMPTIONS lists all 143 fields of `Assumptions` with value, provenance tag and
source. INSTANCES prints the three rows this chapter writes to `resources.json`. EXPORTS prints, per era, the model's
register and per-shot T against the value printed in the chapter's benchmark box and its tolerance (`[ok]` when they
agree). It then prints the shot count, ε_l (the per-operation hard-fault rate, section 4), the wall time and the depth/factory keys (`-` for 2028, see section 4), and the primitive breakdown whose sum is the
headline. Nothing is written to disk.

The test file has eleven test functions (thirteen cases), and all run here: the study data they compare against (`neutrino_feasibility/`,
`2033_model_study/`) is mirrored in this folder since 2026-10-12, so the tests read it from either the report tree or here. The register and per-shot T of each era are also pinned by `test_model_reproduces_published[2]` in
`test_common.py` (section 5).

## 3. Assumptions

`Assumptions` in `ch02_nu_nucleus.py` adds two fields, `coherent_synthesis_allowance` (study convention only) and
`fault_bias_tolerance` (card R4-ch02-N02, 2026-12-21), to the 141 fields it inherits from `ch02_legacy.Assumptions`. The table below is the output of `dump_assumptions.py`, pasted
unedited. It groups the fields by which code path reads them, measured by running `model(a, era)` for each era on an object
that records attribute reads. Values are the Python value of each field; source strings are the code's own, verbatim; the
code's notes are printed for group A and are otherwise in `ch02_legacy.py`. Six Assumed fields cite an internal
decision record rather than a publication (`R1`, `R2`, `R3`, `E27`, `TRACKED_CHANGES.md`); read them as working
assumptions. Provenance: Cited (key) means a published source gives the value; Assumed is a working assumption; Stated-not-derived
means the chapter asserts the number without derivation.

Two things to know before reading it:

- Only the six fields of group A enter the 2028 and 2033 numbers. Everything else those benchmarks use (step counts, gate counts per
  step, the register sizes, the shot tolerances) is written as literals in `counts` and `model`; they are listed after the
  generated table.
- Group C describes 4He, 12C and 40Ar instances that the chapter does not cost. Nothing exported reads these
  fields; they remain because the 12C scaling row shares the dataclass. Their `app01:NNN` line references point at the
  chapter text the fields were written against and do not line up with the current `app01_neutrino_nucleus.tex`.
- Three inputs of the 12C row, `n_orb_conv` (150-200), `n_trotter_codesign` (200) and `n_anc` (200), are tagged
  Assumed since card R4-ch02-N01 (2026-12-21). No file shows that 150-200 orbitals converge the A = 12 response, what
  error 200 steps give, or how the 200 workspace qubits are used. Their notes in `ch02_legacy.py` say so.

<!-- begin dump_assumptions.py output -->

143 fields: Cited 43, Assumed 25, Stated-not-derived 75

#### A. Read by the 2028 and 2033 benchmarks (`model`, ch02_nu_nucleus.py): 6 fields

| name | value | provenance | source | note |
|---|---|---|---|---|
| `eps_syn` | `0.01` | Assumed | TRACKED_CHANGES.md R-TOL (H. Lamm, 2026-09-29) | ruling R-TOL: total synthesis error per shot 1e-2, report-wide; eps_rot = sqrt(eps_syn/N_rot) per circuit (randomized synthesis) |
| `t_gate_s` | `1e-06` | Assumed | app01:2028,2033 boxes | 1 us per T-gate (hard operation), the report-wide wall-time convention of ruling R8 (H. Lamm, 2026-09-29; convention in Ch. 1); was 10e-6. R9 (2026-10-02) renamed it from logical_cycle_s. app01 2028 box campaign '~1.8 h'; 2033 box '~3.4 min per shot' |
| `shot_overhead_s` | `0.0001` | Assumed | E27; ch08_baryogenesis.py | per-shot overhead t0 ~ 0.1 ms (register initialization, final readout, decode), the report rule stated in Ch. 1; as Ch. 8 shot_overhead_s. 0.1% of the 2028 shot, < 2e-7 of a 2033 shot: no printed number moves (E27) |
| `fault_budget` | `0.1` | Stated-not-derived | app01:100,137 | 'expected number of logical faults per circuit to <~ 0.1'; '<= 0.1-expected-fault budget per shot' |
| `coherent_synthesis_allowance` | `0.005` | Assumed | app01:eq:nu_synthesis (pre-2026-10-12) | The chapter authors' study convention (sensitivity only since the 2026-10-12 ruling): coherent leading Ross-Selinger synthesis, delta_syn = 0.005 shared among N_R rotations; reproduces the study files' T_RS_leading_estimate / leading_T |
| `fault_bias_tolerance` | `0.02` | Assumed | app01:2033 target, 'to hold the fault bias below +-0.02' | The 2033 target holds the fault bias to the statistical tolerance of one estimate, eta = 0.02. The bias model assumes that a hard fault anywhere in a shot randomizes the Hadamard ancilla, so a faulty shot reads +1 or -1 with mean zero. No fault-propagation or noise simulation backs this. Card R4-ch02-N02, 2026-12-21 |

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

**Gate counts.** `counts(era, n)` returns the number of arbitrary rotations N_R, Toffolis N_Toff and
other exact T gates N_T^fixed of the complete circuit with n evolution steps, from the literals above. For the headline
circuits:

| era | n | N_R | N_Toff | N_T^fixed |
|---|---|---|---|---|
| 2028 | 6 | 1,192 | 2,240 | 744 |
| 2033 | 100 | 7,884,133 | 60,066 | 0 |

**T per shot.** `circuit(a, era, n, convention='report')` counts each circuit with the chapter's Eq. (nu_synthesis)
in the report convention (ruling 2026-10-12):

  N_T = N_R [1.15 log2(1/ε_R) + 9.2] + T_Toff + N_T^fixed,  ε_R = sqrt(ε_syn / N_R),  ε_syn = `eps_syn` = 0.01,

with T_Toff = `toffoli_T(era, n)` (ruling R1, H. Lamm, 2026-12-20): 2028, the N_Toff ccx are N_Toff/2 temporary
ANDs into clean workspace at 4 T and as many measured erasures at 0 T; 2033, each C^nX ladder of 2n - 3 Toffolis is
n - 1 ANDs (the last into a spare scratch qubit) at 4 T with measured erasure, and the label erase, sort and spin
decode count 4 T per Toffoli (`TOFFOLI_ITEMS_2033`). Before the ruling every Toffoli was 7 T.

i.e. randomized synthesis, errors adding incoherently, at the Bocharov-Roetteler-Svore fit (`t_per_rotation`,
`eps_per_rotation` in `common.py`). The tolerance is set per circuit, so the deeper circuits pay slightly more per
rotation. `model` evaluates all three times and returns the deepest as the headline. Per-time costs
(`intermediates['costs_by_time']`):

| era | steps | T per rotation | N_T |
|---|---|---|---|
| 2028 | 2, 4, 6 | 18.59, 18.76, 18.90 | 19,052; 23,386; 27,748 |
| 2033 | 25, 50, 100 | 25.32, 25.72, 26.19 | 7.0170e+07; 1.1517e+08; 2.0666e+08 |

The headline breakdown (`Result.breakdown`, three `Primitive` rows that sum exactly to the headline; the test checks this):

| era | rotations | Toffoli | fixed T | total |
|---|---|---|---|---|
| 2028 | 1,192 × 18.896 = 22,524 | 1,120 ANDs × 4 = 4,480 | 744 | 27,748.32 |
| 2033 | 7,884,133 × 26.194 = 2.0652e+08 | 37,224 ANDs × 4 = 148,896 | 0 | 2.06664e+08 |

At 2033 the rotations are 99.8% of the T count. Of the 7,884,133 rotations, 6,835,104 (87%) are in the evolution term
58,752n + 9,504(n+1) and 1,048,596 (13%) in the loader.

Two sensitivities are exported next to the headline. `convention='study'` (`study_T_per_shot`, `costs_by_time_study`,
`study_T_per_rotation`) is the chapter authors' own count, the coherent leading Ross-Selinger term 3 log2(N_R/δ) at
δ = 0.005, with the Toffolis rescaled to 4 T per AND (ruling R2, 2026-12-20): 46,722; 57,841; 69,102 T (2028) and
2.4105e+08; 3.9903e+08; 7.2283e+08 T (2033), 2.49x and 3.50x the headline. The study files under this folder record
the same convention at 7 T per Toffoli, 80,302 and 7.2310e+08 T (`study_T_per_shot_at_7T`, checked by the tests). The
chapter quotes the rescaled counts. `convention='coherent'` (`coherent_T_per_shot`) is the BRS fit with coherently
adding errors, ε_R = ε_syn/N_R: 3.931e+04 and 3.407e+08 T. Neither enters a headline.

**Shots.** Eq. (Nshot) gives ⌈(2/η²) ln(2m/α)⌉ repetitions per bounded estimate, for m estimates at absolute
tolerance η and simultaneous failure probability α. With m = 6, η = 0.02 and α = 0.05 that is 27,404 per estimate
(`shots_per_estimate`) and 164,424 for the six (`campaign_shots`, `Result.shots`) in both eras. The 2033 first result (Re and Im
at τ = 0.10, η = 0.05) is 2 × 3,506 = 7,012 shots (`first_result_shots`).

**Campaign gate volume.** 2028: every shot is counted at the deepest circuit, 164,424 × 27,748 = 4.5625e+09 T
(`campaign_T`, scope "deepest-shot upper estimate"). 2033: each time gets 2 × 27,404 shots at its own cost,
2 × 27,404 × (7.0170e+07 + 1.1517e+08 + 2.0666e+08) = 2.1485e+13 T ("sum of time-specific costs"). First result:
7,012 × 1.1517e+08 = 8.0755e+11 T (`first_result_T`).

**Logical error rate.** `epsilon_l` = `fault_budget` / N_T = 0.1 / N_T, the rate at which the deepest shot expects 0.1
hard faults: 3.6038e-06 (2028) and 4.8388e-10 (2033). This is a fault allowance, not a total observable-error estimate.

**Fault bias (2033, card R4-ch02-N02, 2026-12-21).** The 2033 target also prints ε_l ≲ 1.5e-10 "to hold the fault
bias below ±0.02". The model derives it as `eps_l_fault_bias`. The assumption is that a hard fault anywhere in a shot
randomizes the Hadamard ancilla, so a faulty shot reads +1 or -1 with mean zero. A shot has a fault with probability
N_T ε_l to first order, the measured mean is (1 - N_T ε_l) C, and the complex bias is N_T ε_l |C|. Holding it below
η = `fault_bias_tolerance` = 0.02 needs ε_l ≤ η / (|C| N_T). With the exact |C| of
`2033_model_study/triton_results.json` (rows at Δτ = 0.002) and the model's N_T at each time:

| τ (MeV^-1) | steps | \|C\| exact | N_T | η / (\|C\| N_T) |
|---|---|---|---|---|
| 0.05 | 25 | 0.93974 | 7.0170e+07 | 3.033e-10 |
| 0.10 | 50 | 0.85148 | 1.1517e+08 | 2.040e-10 |
| 0.20 | 100 | 0.64899 | 2.0666e+08 | 1.491e-10 |

The deepest circuit binds, 1.4912e-10, which the chapter prints as 1.5e-10. At the 0.1-fault rate 4.8388e-10 the same
model gives a bias of 0.1 × 0.64899 = 0.065 (`fault_bias_at_fault_budget`), 3.2 times the tolerance. No
fault-propagation or noise simulation backs the assumption, and the tag of `fault_bias_tolerance` is Assumed.

**Wall time.** The report's 1 µs per T plus 0.1 ms per shot on one machine, with no Clifford depth, routing or factory
schedule for either benchmark.

2028: the exports are the serial T-count bound (`depth_status = "serial_t_count_bound"`), so `t_depth_per_shot`, `f_star`,
`floor_wall_s` and `factories_for_1yr` are `None`. `wall_per_shot_s` = 0.0278 s and `wall_campaign_s` = 4579 s = 1.3 h. The
explicit circuit (`circuits/ch02_four_nucleon`) gives the depth-bound campaign, 4.6-4.7 h, with one reaction time per
measured AND erasure (ruling 2026-12-20, `wall_campaign_depth_s`). `test_common.py::test_model_exports_depth` allows this
status for this benchmark alone.

2033 (card MD1223-08-N, 2026-12-23): `depth_2033` lays the circuit out in layers on the clean qubits of the 909-LQ register
(`depth_status = "layer_schedule"`). A shot takes the longer of N_T × 1 µs and (D_T + D_M) × 10 µs, plus 0.1 ms.

| part | rotation layers (`LAYERS_2033`) | from |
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

### 12C scaling row (codesign): `ch02_legacy._model_codesign`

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
| 2033 | Mobile triton charge response, 6^3, complete | [909, 909] | [206664036.44923684, 206664036.44923684] | false |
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
| 2033: 909 LQ; 2.07e8 T | `lq` 909; `hard_ops` 2.0666e+08 | `test_model_reproduces_published[2]` against `PUBLISHED['2033']` = (909, 2.07e8) at rel_tol 0.005; the ruling test (2.0666e8); `test_table.py` in the report tree |
| 2033: 7.23e8 in the study's coherent synthesis convention, rescaled to 4 T per AND; 3.4 min per shot | `study_T_per_shot` 7.2283e8; `wall_per_shot_s` 206.7 s | the ruling test (3.5x) and `test_2033_matches_construction_and_loader_checks` against the study files |
| 2033: first result 7,012 shots, 8.08e11 T, ≈ 9.3 d | `first_result_shots`, `first_result_T` 8.0755e+11, `wall_first_result_s` 8.075e+05 s | `test_complete_counts_shots_and_depth_status` and the ruling test |
| 2033: campaign 164,424 shots, 2.15e13 T, ≈ 250 d | `Result.shots`, `campaign_T` 2.1485e+13, `wall_campaign_s` 2.148e+07 s | same tests |
| 2033: D_T = 4.4e6 and F* = 47 at the deepest circuit | `t_depth_per_shot` 4.3708e+06, `f_star` 47.28 | `test_2033_depth_and_walls`, `test_2033_layer_schedule_record` (the model's layers against the record script) |
| 2033: ε_l ≲ 4.8e-10 | `epsilon_l` 4.8388e-10 | the ruling test |
| 2033: ε_l ≲ 1.5e-10 to hold the fault bias below ±0.02 | `eps_l_fault_bias` 1.4912e-10 | `test_2033_fault_bias_threshold` (formula, the stored exact correlator, the three times) |
| 2033 table: 7.02e7, 1.15e8, 2.07e8 T; 1,048,596 rotations; 60,066 Toffolis (37,224 ANDs) | `costs_by_time`, `counts` | the ruling test; `test_2033_matches_construction_and_loader_checks` (counts and study-convention T against the study files) |
| 12C: 800-1000 LQ; 9.5e12-2.8e13 T | `lq` (800, 1000); `hard_ops` (9.5320e12, 2.8298e13) | `test_model_reproduces_published[2]` against `PUBLISHED['codesign']` at rel_tol 0.1; the second-instance check in `test_table.py` |

Other tests. `test_fermionic_reference_and_observable_checks` checks the 2033 study's classical
cross-checks: energy and correlator agreement below 1e-9, second-order step convergence, and an 8^3 ground energy that
differs from the 6^3 one by more than 2 MeV, so the volume limitation stays visible.
`test_tighter_synthesis_budget_increases_count` checks that a tighter `eps_syn` raises the 2033 count and that
`coherent_synthesis_allowance` moves only the study-convention sensitivity. `test_complete_counts_shots_and_depth_status`
checks that `t_depth_per_shot` and `f_star` stay `None` at 2028 and that `Result.wall_time_s` is the exported campaign.

## 6. Circuit status

From `docs/CIRCUIT_STATUS.md` (generated by `python -m estimates --status`):

| era | primitive | count | T each | T total | status | source |
|---|---|---|---|---|---|---|
| 2028 | rotations | 1.19e+03 | 18.9 | 2.25e+04 | COMPILED | applications/ch02_neutrino_nucleus/neutrino_feasibility/LARGER_BOX.md |
| 2028 | Toffoli | 2.24e+03 | 2 | 4.48e+03 | COMPILED | same |
| 2028 | fixed_T | 744 | 1 | 744 | COMPILED | same |
| 2033 | rotations | 7.88e+06 | 26.2 | 2.07e+08 | SCALING | applications/ch02_neutrino_nucleus/2033_model_study/TRITON.md |
| 2033 | Toffoli | 6.01e+04 | 2.48 | 1.49e+05 | SCALING | same |
| 2033 | fixed_T | 0 | 1 | 0 | SCALING | same |
| codesign | rot_synth | 2.73e+11 | 34.9 | 9.53e+12 | SCALING | arxiv_2312_05344; bocharovRoettelerSvore2015, campbell2017 |

COMPILED 3, SCALING 4, CONJECTURE 0, UNSOURCED 0. COMPILED for 2028 means explicit unsynthesized circuits and an
independent gate recount exist. The rotations are still counted by the synthesis fit, not synthesized. The
2033 counts are a constructive allowance for the study's 908-qubit circuit (909 LQ with the synthesis ancilla), which
has not been exported as a full-register circuit. The benchmark statuses are set in `model`. The 12C status is set in
`ch02_legacy._model_codesign`, and its row is the N_orb = 150 end.

## 7. Open items and limitations

From `docs/OPEN_ITEMS.md`:

- The 2033 T-depth is a layer schedule on the register, not a compiled circuit, and it assumes the loader layout of
  section 4. The 2028 exports are the serial T-count bound, 1.3 h, beside the explicit circuit's 4.6-4.7 h.
- The 2033 primitive counts are constructive allowances, not a compiled full-register circuit.
- Rotation synthesis follows the report convention since 2026-10-12 (randomized BRS fit at ε_syn = 1e-2,
  `exact_synthesis = False`); the chapter authors' study files price the same rotations coherently at the leading
  Ross-Selinger term (`convention='study'`, 2.5x and 3.5x the headline at 4 T per AND), and coherent accumulation
  under the BRS fit would give 3.9e4 and 3.4e8 T (`coherent_T_per_shot`).
- Physical accuracy of the finite-volume correlators and the logical-noise behavior of the circuits are not derived.
  The 2033 fault-bias rate 1.5e-10 rests on the assumption that a fault randomizes the Hadamard ancilla (card
  R4-ch02-N02, 2026-12-21).
- The 12C row is an evolution-scaling estimate on the legacy assumptions, not a complete response shot, with no
  step-error validation. Its orbital range, step count and workspace are Assumed with no derivation on record (card
  R4-ch02-N01, 2026-12-21).

From the chapter text (physics limits of the benchmarks as defined):

- The 12C estimate's step accuracy, three-body implementation, preparation and current/readout costs need their own
  audit.

- 2028: the couplings are not refitted to the 4.2 fm box or to physical helium; q a = 2π/3 gives large dispersion
  artifacts and q ≈ 295 MeV is beyond controlled pionless EFT. Validation is against the finite-volume Hamiltonian, not
  (e,e') data.
- 2033: the three-body coupling is fitted to the 6^3 ground energy, and the same couplings give -15.12, -8.48 and -6.45 MeV
  on 4^3, 6^3 and 8^3, so the model is not volume converged; q ≈ 148 MeV is near the pionless breakdown scale; effective-range
  terms, tensor forces and two-body currents are omitted. The elastic pole is subtracted using a classical calculation whose
  quantum determination is not costed, and the inclusive correlator does not separate breakup channels.
- Neither benchmark establishes quantum advantage, a physical cross section, or a reduction of DUNE's systematic error.

Code-level points a reader should know:

- Only `eps_syn`, `fault_budget`, `t_gate_s`, `shot_overhead_s`, `fault_bias_tolerance` (the 2033 fault-bias rate only) and `coherent_synthesis_allowance` (study convention only) are adjustable inputs to the benchmarks. Step counts, gate counts
  and shot tolerances are literals, so sensitivity studies on them mean editing `counts` and `model`.
- `Assumptions` carries 104 fields (group C) that no exported number reads, with source line numbers that refer to a
  different version of the chapter text.
- The study data the tests compare against is mirrored in this folder (`neutrino_feasibility/`, `2033_model_study/`).

## 8. Conventions used

The report-wide conventions are described in the top-level `README.md`:

- the per-circuit rotation tolerance rule (ε_R = sqrt(10^-2 / N_R), randomized synthesis);
- 4 T per AND with measured uncompute where the register has the clean qubit (ruling R1, 2026-12-20; was 7 T per Toffoli);
- the logical-qubit count as the algorithmic register, excluding magic-state factories;
- the wall-time model (1 µs per T gate plus 0.1 ms per shot, serial on one machine).

Chapter 2 uses all four since the 2026-10-12 ruling (before it the two benchmarks counted rotations with coherent
Ross-Selinger synthesis at δ = 0.005 per circuit and quoted no wall time). The 2028 export is the
serial T-count form of the wall-time model, and the 2033 walls apply the depth correction with a layer schedule.
