# Ch. 3: Mu2e and neutrinoless double-beta-decay nuclear matrix elements

Model: [`estimates/ch03_mu2e_0nubb.py`](../../estimates/ch03_mu2e_0nubb.py). Tests: [`estimates/tests/test_ch03_mu2e_0nubb.py`](../../estimates/tests/test_ch03_mu2e_0nubb.py). Paper chapter: `applications/app11_mu2e_0nubb.tex` (not in this repository).

Every number below is printed by the model, read from `resources.json`, or asserted in the test file; the text says which. Numbers from the model are quoted to two or three figures; the code carries them unrounded.

## 1. What is estimated

The chapter asks what a fault-tolerant machine costs to compute nuclear matrix elements of beyond-Standard-Model operators. Two families are covered: the muon-to-electron conversion operators that Mu2e constrains on 27Al, and the 0νββ transition operators between parent and daughter ground states (48Ca/48Ti, 76Ge/76Se, 82Se/82Kr, 130Te/130Xe, 136Xe/136Ba, 100Mo/100Ru). Nuclei live in a harmonic-oscillator or valence shell-model single-particle basis of N_orb spatial orbitals, mapped to 4 N_orb qubits by Jordan-Wigner (spin times isospin). The ground state is prepared by a Trotterized projection whose length is set by the gap Δ. The operator is block-encoded as a sum of Pauli strings (an LCU) and read out by a Hadamard test, by projection onto the daughter, or by direct measurement.

The model has three eras (`model(a, era)`, lines 3394-3402):

- **2028 benchmark** (`_model_2028`): the 4He dipole operator, the proton charge monopole Σ_i ½(1+τ3,i) j0(q r_i) at q = m_μ, in the 10-orbital 0s-0p-1s0d space (40 qubits). The ground state is not prepared: it is loaded from D classically computed configurations, and the load is counted. The observable is ⟨Ψ0|O|Ψ0⟩ by a Hadamard test on one controlled query of the block encoding. Result: 91-106 LQ as built (120-170 with the allowance held until 2026-12-22), 6.9e3-5.1e4 T per shot over D = 100-600 at 4 T per AND (1.2e4-8.9e4 at 7 T per Toffoli, and 1.7e4-1.0e5 before the ruling of 2026-12-19).
- **2033 target** (`_model_2033`): the 27Al μ→e element in the sd valence space (6 orbitals, 24 qubits), state preparation by projection plus one controlled operator query per shot. Result: 63-77 LQ counted (74-174 with the allowance held until 2026-12-22), 9.55e8-1.95e9 T per shot at the USDB gap of 2.33 MeV (0.96-1.95x the 1e9 budget, a near miss. It was 1.12e9-4.66e9 at the generic 1-2 MeV band until 2026-11-18, and 1.05e8-4.40e8 before the Pauli-string Trotter step of 2026-11-13). The 2033 era also carries the 48Ca/48Ti pf pair (15-64x, co-design) and a 48Ca 0νββ validation ladder in truncated pf spaces.
- **Co-design** (`_model_codesign`): the converged 27Al calculation at e_max = 8-10 (165-286 orbitals, 660-1144 system qubits, 2.3e14-7.5e15 T per preparation), plus the jj44, jj55 and 100Mo/100Ru 0νββ pairs at 9.9-170x the 2033 budget.

**2026-11-13 change (author ruling).** Each Trotter step is one synthesized rotation per Pauli string of the two-body Hamiltonian (`hamiltonian_strings`, the structured count in `pauli/`, checked against explicit Jordan-Wigner algebra), not N_orb^4. Strings per step: sd 12900 (N_orb^4 = 1296), f7p3 9620, f7p3p1 18230, pf 82940, jj44 53854, 100Mo/Ru 114909, jj55 216072, e_max = 3 767264, 4 6183358, 8 1944122242, 10 14842974100 (`pauli/strings_*.json`; e_max = 8, 10 counted on a 32-core host in 97 s and 303 s). 100Mo/100Ru at the measured 0+ gaps (ENSDF 0.695 and 1.130 MeV, each projection at its own gap) is x51-100 (`multiple_mo_ru_measured_gaps`).

**2026-12-19 change (author ruling, after the explicit circuit).** A gate-level circuit of the 2028 shot ([`circuits/ch03_he4_dipole_hadamard`](../../circuits/ch03_he4_dipole_hadamard)) showed that the model counted more than the shot needs. The ruling changed five things. The insertion counts the dipole's own 24 strings, not a bound of 128. The plain Hadamard-test shot has no PREPARE†. The load is counted as it is built (`sos_load_counted`), not by the source's bound. Erasure of each AND by a mid-circuit measurement is the chapter's stated convention, with the Toffoli at 7 T. The T-depth headline stays the AND-tree depth, which was not built, and the depth of the built ladder is recorded next to it. The 2028 headline moved from 17020-100516 T to 11658-89498 T, and the largest D under the 1e5 reference count moved from 596 to 671. Every superseded value stays in the model as a named intermediate (`superseded_2026_12_19`, `ruling_2026_12_19_steps`). The LQ band, the shot count and the 2033 rows did not change. Sections 4.1, 4.2, 5, 6 and 7 carry the new 2028 values.

**2026-12-19, the same ruling on ⁷Li.** `li7_2028()` now counts the ⁷Li shot as the ⁴He one: 52 strings for all six responses (the widest operator), no PREPARE†, the load as built, measured AND erasure and the AND-tree depth. At D = 248-359 the shot is 3.1e4-5.0e4 T (was 3.6e4-5.6e4) and the largest D under the reference count is 666 (was 596). At ε = 0.3 the 3.1e5 shots take 2.7-4.2 h on one machine (was 3.1-4.8 h). With the ladder the circuit builds in place of the AND tree the run is 3.7-5.9 h (record `ladder`). The old values are kept in `li7_2028()['superseded_2026_12_19']`. The chapter prints 3--5 h, the 3.2-5.1 h of the ruling of 2026-12-20 below.

**2026-12-20 change (author ruling, after the same circuit).** Two items. (1) The 2028 register is the circuit's allocation, 91 LQ at D = 100 and 106 at D = 600 (`circuit_logical_qubits`, intermediate `peak_lq`). The layout 40 + 10 + 3b − 1 = 85-88 was described and not built. It is the record `peak_lq_layout_superseded`. MLAE's 123 and the band 120-170 do not move, and neither do Table 1.1 or `resources.json`. (2) Mid-circuit measurements take time. Each AND erasure is a measurement with Clifford feed-forward, 1,571-12,691 per shot. A layer of them waits one reaction time, 10 μs, as a non-Clifford layer does (`meas_layer_s`, `estimates.common.MEAS_LAYER_TIME_S`). Each AND layer on the longest path brings one such layer, so the walls take the reaction depth D_R = D_T + D_M (`depth_2028_hadamard(...)['compiled_reaction']`). On the built ladder the circuit's own walk (`circuit_ladder_reaction_depth`, 3111 and 25321) is within 1.6% of the model's ladder formula, and it equals the T-depth of the same circuit with every AND erased by a second Toffoli. The AND tree then gives D_R = 1574-9824 and N_T / D_R = 7.4-9.1, below 10, so the depth sets the shot: 0.0158-0.0983 s (was 0.0118-0.0896 s), 311-1933 s = 5-32 min for the run (was 3.9-29 min). MLAE at D = 100: 0.113 s per circuit, 45 s (was 0.086 s, 35 s). The built ladder: 0.0312-0.2533 s per shot, 10-83 min (was 5-42 min). ⁷Li at ε = 0.3: 3.2-5.1 h, printed 3--5 h (was 3--4 h). T counts, shots and ε_l do not change, nor does the 2033 shot (its SELECT erasures are 2e-4 to 3e-4 of its T-depth). The old values are `superseded_2026_12_20`.

**2026-12-20, 4-T AND and MLAE cap (author ruling R1, R3).** Every Toffoli of the 2028 shot is a temporary AND whose uncompute is already a measurement (R4 of 2026-12-19). It now costs 4 T, the sources' own count, with the measured uncompute at 0 T (arXiv:1709.06648; `insertion_t_per_toffoli`, `qrom_t_per_amplitude`). No qubit is added. The shot is 6945-51425 T (was 11658-89498), 0.514 of the reference count at D = 600 (was 0.895), and fits to D = 1075 (was 671). Insertion 591 T (660), load 5856-50192 T (10248-87836), angle additions 498-642 T (750-1002). F* = N_T / D_T is 8.7-10.5 and N_T / D_R 4.4-5.2, so the reaction depth still sets the shot and the walls do not move (0.016-0.098 s, 5-32 min). ε_l is 1.9e-6 to 1.4e-5. At 4 T the reference count admits m = 13 at D = 100, where the one-branch check of the estimator fails. It passes at 11, so the depth is capped (`mlae_m_max_cap` = 11, R3): 162 circuits of 82969 T, 0.175 s each, 28 s (was m = 7, 401 circuits of 86140 T, 0.113 s, 45 s). The check also fails at m = 9, which is m_max at D = 127-140. ⁷Li: 1.8e4-2.9e4 T per shot (was 3.1e4-5.0e4), largest D 1068 (666), run unchanged. The 2033 ²⁷Al insertion is 9.5e5-3.9e6 T (was 9.9e5-4.0e6), and no 2033 total moves at the printed precision. The records of earlier rulings are computed at 7 T (`at_7t`) and keep their values. The replaced values are `superseded_and4_2026_12_20`. Sections 4.2 and 5 carry the new values.

**2026-12-21, no PREPARE† in the 2033 ²⁷Al shot.** R2 of 2026-12-19 now holds for the 2033 shot, which reads one state's element: `insertion_in_circuit(..., unprepare=False)` for `al_sd`, and `depth_2033` drops the pipelined P† from its tail. The ²⁷Al insertion is 5.0e5-2.0e6 T (was 9.5e5-3.9e6), 0.05-0.1% of the preparation (was 0.1-0.2%). The shot is 9.554e8-1.952e9 T (was 9.559e8-1.954e9), still printed 9.6e8-2.0e9, and the walls, ε_l and multiples do not move at the printed precision. The 0νββ pairs project onto the daughter after the query and keep the pair. The 2028 box now prints the load and angle terms as 5.86e3 and 4.98e2 at the low end, so the three terms add to the printed 6.9e3. The chapter states the limits of the circuit check: the stand-in state only, no rotation synthesis, and 12 of the 29 rotations of the shot without PREPARE† within the synthesis tolerance of a multiple of π/4 counted as arbitrary.

**2026-12-22, counted workspace (card R4-ch03-N08-F, option (b)).** Both ancilla inputs are now the counted workspace of `workspace/workspace_count.json`. They were allowances with no count behind them. 2028: `n_anc_2028` is 51-66 (was 80-130) and the register is the built circuit's 91-106 LQ (was 120-170). Amplitude estimation stays 123 by formula. 2033: each counted row takes its own count (`counted_register_2033`): 27Al 63-77 LQ (was 74-174), pf 81-98 (90-190), jj44 85-102 (94-194), 100Mo/Ru 96-113 (104-204), jj55 107-124 (114-214), and the f7/2 p3/2 validation stage 62-74 (74-174). `n_anc` is the band of those counts, 38-60 (was 50-150). The low ends take one recycled phase qubit and the high ends a coherent phase register of 13-14 qubits. The 2033 count follows the construction the model costs, and no circuit is behind it. The two Rabi-readout rows and the oscillator ladder have no count and take the band: 66-88 (was 78-178), 78-100 (90-190), and 698-1204 with ancillae for the converged 27Al (710-1294). Only registers depend on these inputs. No T count, shot count, ε_l or wall time moved. The old values are `N_ANC_ALLOWANCE_BEFORE_N08F` and the intermediates `*_superseded_2026_12_22`. Table 1.1 and `resources.json` carry the counted registers.

## 2. How to run

From the repository root:

```
python -m estimates --chapter ch03                    # assumptions, resources.json rows, per-era exports
python -m estimates --chapter ch03 --intermediates    # also every intermediate the model records
python -m pytest estimates/tests/test_ch03_mu2e_0nubb.py -q
python applications/ch03_mu2e_0nubb/dump_assumptions.py   # the table in section 3 (--raw: notes verbatim)
```

The second 2028 instance, ⁷Li (3/2⁻, card RN-P1-01), and the light-nucleus survey behind it (²H, ³H, ³He, ⁴He, ⁶Li, ⁷Li, ⁹Be) come from `light/light_nuclei.py`, on the same 40-mode register and Minnesota + Lawson Hamiltonian as `gaps/he4D.py`. Each run writes `light/light_<nucleus>_b<beta>_n<nmax>.json`, which the model's `LI7_PROXIES` and `li7_2028()` reproduce:

```
python applications/ch03_mu2e_0nubb/light/light_nuclei.py 7Li 3 4 1 1 10    # Z N L 2S beta; ~2e5-dim Lanczos, a few minutes
python applications/ch03_mu2e_0nubb/light/light_nuclei.py 7Li 3 4 1 1 2
python applications/ch03_mu2e_0nubb/light/light_nuclei.py 4He 2 2 0 0 10    # reproduces the 4He D and dipole; non-dipole proxies vanish
```

The model needs numpy and scipy (oscillator integrals in `he4_dipole` and `al27_dipole_sd`) and sympy (Clebsch-Gordan coefficients in `_cg`, used by the 2033 operator string counts). The `--chapter ch03` report has three blocks. ASSUMPTIONS lists the 114 inputs with value, provenance and source. INSTANCES lists the seven rows the chapter writes to `resources.json`. EXPORTS gives, per era, the headline LQ and T against the published box (`[ok]` when inside its tolerance), shots, wall time, ε_l, T-depth, F* (= N_T/D_T, the number of factories the circuit can keep busy), the factory-limited floor (EXPORTS' `f_star` pairs the low-T end with the high-depth end and vice versa, so it is a wider band than the per-end F* quoted below, which the model keeps as `f_star_per_end`: 8.7-10.5 in 2028, 12.0 in 2033), and the primitive breakdown with its T sum. The run takes a few seconds.

The test file runs 74 tests and skips 16 in this repository (2026-12-28, one test added that day). The skips are the parts of tests that compare against the chapter's `.tex`, which is not shipped here; numeric assertions placed before the skip still run. Next to the paper source the 16 run as well. All 89 tests of 2026-12-24 passed there on that day, and the run next to the paper has not been repeated since the additions of 2026-12-28.

## 3. Assumptions

`Assumptions` (lines 354-896) is one frozen dataclass of 114 `Tagged` fields:

- 25 Cited: a published source gives the value, and the source column is its bibliography key.
- 53 Assumed: a working assumption the chapter declares.
- 36 Stated-not-derived: the chapter printed the value without derivation when the field was tagged. The source is `app11:NN`, a line of the chapter source at that time, and the line numbers have drifted; the tests match the printed strings by content, not by line. Since 2026-12-28 each note quotes the chapter as it prints now. Where the sentence a field was taken from has left the chapter, the note says so and gives the date ("before 2026-11-05" means the sentence is in no commit of the paper repository). A note that begins with "record" holds a value the chapter no longer prints.

Fields marked COMPUTED in the note are Assumed because they come from exact diagonalizations run outside this repository; the source names the output file. `insertion_t_per_toffoli` is 4 T per AND with measured uncompute since the ruling of 2026-12-20 (it was the report-wide 7 T per Toffoli); its source string names the ruling. The diagonalizations named by the COMPUTED fields are in `gaps/`: the 48Ca/48Ti gaps, the 27Al gaps and readout inputs, and the 4He data size, with their drivers, `gaps/reproduce.sh` to regenerate them, and `gaps/compare.py`, which checks each output against the model (all 20 match; see `gaps/README.md`). `kb3g/` holds the pinned interaction download and the lambda/|M| ladder. `__post_init__` (lines 877-896) rejects a non-positive value in any field, a range in any of the 70 fields listed in `_SCALAR_FIELDS`, a mis-ordered gap band, a Trotter step longer than the shortest τ_gs, an LCU of fewer than two terms, and a fault budget outside (0, 1].

The table below is the output of `dump_assumptions.py`, which reads the live dataclass. Field, value, provenance and source are printed exactly as the code holds them. The note column drops internal decision labels and previous values from the code's notes; `--raw` prints the notes verbatim. The script exits with an error if a field is missing from its grouping, so the table cannot fall behind the code.

#### DOE reference budgets

| field | value | provenance | source | note |
|---|---|---|---|---|
| `rfi_lq_2028` | (150, 250) | Cited | DOE_RFI_2026 | 2028 register envelope |
| `rfi_t_2028` | 100000.0 | Cited | DOE_RFI_2026 | 2028 hard-op cap |
| `rfi_lq_2033` | 1000 | Cited | DOE_RFI_2026 | 2033 '1000+ LQ' |
| `rfi_t_2033` | 1000000000.0 | Cited | DOE_RFI_2026 | 2033 hard-op envelope |

#### State preparation by projection, Eq. (Ngate11): 2033 and co-design cells

| field | value | provenance | source | note |
|---|---|---|---|---|
| `gap_mev` | (1.0, 2.0) | Cited | ENSDF | generic gap band of the survey. It stands for the measured first excited 0+ energies of the jj44 and jj55 parents and daughters, 1.12-1.96 MeV for seven of eight. 136Xe at 2.58 MeV lies above it (gaps/ensdf_first_excited_0plus.json) |
| `gap_large_mev` | 4.0 | Assumed | applications/ch03_mu2e_0nubb/gaps/ensdf_first_excited_0plus.json | bounding case. No measured first excited 0+ of a jj44 or jj55 pair reaches it, the largest is 2.58 MeV (136Xe). No derivation on record |
| `gap_small_mev` | 0.5 | Stated-not-derived | app11:156 | small-gap case for 100Mo/100Ru, a record. The draft sentence 'at a Delta = 0.5 MeV small-gap end, the regime Mo's shape-coexistence physics argues for' left the chapter before 2026-11-05. The chapter now prints the pair at its measured 0+ gaps, 0.70 and 1.13 MeV |
| `dt_gev_inv` | 0.5 | Assumed | applications/ch03_mu2e_0nubb/trotter/trotter_error_sd.json | Trotter step, chosen and not derived. Error check on the 27Al sd USDB Hamiltonian (trotter/trotter_error.py): ground-state infidelity 6.9e-6, gap shift 4.6e-6 of the gap, <O_SD> shift 1.7e-6 of itself at this step, growing as dt^2 |
| `n_trotter_quoted` | (3100.0, 13000.0) | Stated-not-derived | app11:88 | record: 'N_Trotter = 1000pi-4000pi ~ 3.1e3-1.3e4', a draft sentence that left the chapter before 2026-11-05; every product below carries the exact 1000pi-4000pi |
| `c_proj` | (3.141592653589793, 6.283185307179586) | Assumed | app11:87 | 'c_proj in [pi, 2pi] ... Heisenberg-limited phase estimation (pi) and the standard projection prescription (2pi)' |
| `ch2_response_horizon_gev_inv` | 100.0 | Stated-not-derived | app11:87 | record: implied by 'i.e. 5-10x the response horizon of Ch. 2', a draft sentence that left the chapter before 2026-11-05 |
| `eps_synth_total` | 0.01 | Stated-not-derived | app11:90 | total synthesis error of 1e-2 per shot, the synthesis convention of Ch. 1 that the chapter points to. Its own sentence 'a total synthesis error of 1e-2 per shot' left the chapter before 2026-11-05 |
| `prep_lever` | 10 | Stated-not-derived | app11:163 | 'A tenfold larger effective gap ... would bring the 27Al band to 0.09-0.18 times the 2033 target' (algorithm-development list) |

#### Registers, Eq. (Nq11)

| field | value | provenance | source | note |
|---|---|---|---|---|
| `qubits_per_orb` | 4 | Stated-not-derived | app11:79 | '4 N_orb + N_anc (JW second quantization, one register)', '4 N_orb spin-isospin modes' |
| `n_orb_he4` | 10 | Stated-not-derived | app11:122 | 'in an N_orb ~ 10 oscillator space' |
| `n_orb_sd` | 6 | Stated-not-derived | app11:90 | sd shell, 6 spatial orbitals, printed as 'sd space (24 modes)' |
| `n_orb_pf` | 10 | Stated-not-derived | app11:131 | pf shell, 10 spatial orbitals, printed as 40 modes in the survey table |
| `n_orb_jj44` | 11 | Stated-not-derived | app11:156 | jj44, 11 spatial orbitals, printed as 44 modes in the survey table |
| `n_orb_jj55` | 16 | Stated-not-derived | app11:156 | jj55, 16 spatial orbitals, printed as 64 modes in the survey table |
| `emax_first` | (3, 4) | Stated-not-derived | app11:152 | 'The first enlargement, e_max=3'; the e_max=4 step is not printed since 2026-12-29 |
| `emax_converged_al` | (8, 10) | Assumed | arxiv_2412_04545 | upper end 10 is the 11 major shells of the 27Al mu-e conversion calculation (arXiv:2412.04545, text checked). Lower end 8 has no source on record |
| `emax_converged_ge` | (10, 14) | Cited | arxiv_2308_15634 and arXiv:2008.06588 | lower end 10: 76Ge matrix element computed to e_Max = 10 and extrapolated (arXiv:2308.15634, Fig. 1b). Upper end 14: 'clear convergence by e_max = 14' (arXiv:2008.06588, not in the report bibliography yet) |
| `mass_number_ge` | 76 | Cited | LEGEND1000 | A = 76 for the first-quantized line of eq:Nq11 |
| `ho_orbitals_quoted` | (165, 286) | Stated-not-derived | app11:135 | record: 'carries 165 (286) spatial orbitals', a draft sentence that left the chapter before 2026-11-05. Until 2026-12-29 the chapter printed the register, 'approx 700-1100 system qubits' |
| `n_anc` | (38, 60) | Assumed | applications/ch03_mu2e_0nubb/workspace/workspace_count.json era_2033.rows.*.counted_workspace | COMPUTED: counted workspace of the 2033 registers, the smallest and the largest over the six counted rows. Per row: 27Al sd 39-53, pf 41-58, jj44 41-58, 100Mo/Ru 42-59, jj55 43-60, f7/2 p3/2 38-50. It follows the construction the model costs, with no circuit behind it. The Rabi-readout rows and the oscillator ladder have no count and take this band (an allowance of 50-150 until 2026-12-22) |
| `n_anc_2028` | (51, 66) | Assumed | applications/ch03_mu2e_0nubb/workspace/workspace_count.json era_2028.counted_workspace | COMPUTED: workspace of the Hadamard-test shot as built, above the 40 system qubits, at D = 100 and D = 600. The count by rule equals the built circuit register by register. With the system qubits it is circuit_logical_qubits, 91-106 (an allowance of 80-130 until 2026-12-22) |
| `qrom_and_deficit` | 1 | Cited | Babbush_PRX_2018 | 'only log L ancillae' (main_draft.tex:636) for controlled unary iteration; uncontrolled: log L - 1 |
| `test_qubits` | 1 | Stated-not-derived | app11:127 | the test qubit of the Hadamard test. The draft sentence '+ 1 test qubit at the insertion stage' left the chapter before 2026-11-05. The chapter prints the register as built, 91-106 LQ |

#### Precision, shots, fault budget and wall-time conventions

| field | value | provenance | source | note |
|---|---|---|---|---|
| `eps_2028` | (0.1, 0.3) | Stated-not-derived | app11:122 | 'at eps ~ 0.1-0.3' (2028 benchmark, Target observable) |
| `eps_mu2e` | 0.05 | Stated-not-derived | app11:92 | 'a ~10% target on CR means eps ~ 0.05' |
| `eps_0nubb` | 0.1 | Stated-not-derived | app11:92 | 'Beating the 0nubb spread needs eps ~ 0.1' |
| `n_op_mu2e` | 6 | Stated-not-derived | app11:8 | six nuclear responses (Haxton et al., arXiv:2208.07945: one charge, two spin, three velocity-dependent; card RF3-ch3-M1, 2026-11-12) |
| `n_op_0nubb` | 5 | Stated-not-derived | app11:233 | record: '5 0nubb operators' in the Campaign row of the 2033 box, printed until 2026-11-09 |
| `n_pairs_cross_check` | 3 | Stated-not-derived | app11:233 | record: 'x 3 pairs' in the same row, printed until 2026-11-09. Objective 2 of the chapter names the three pairs |
| `n_basis_scans` | (2, 3) | Stated-not-derived | app11:233 | 'the 2-3 VS-IMSRG Hamiltonians of the basis-cutoff scan' |
| `n_survey_elements` | 20 | Stated-not-derived | app11:225 | record: '~20 operator-isotope elements of the 2033 survey', a draft sentence that left the chapter before 2026-11-05; 6 + 5x3 = 21 |
| `t_gate_s` | 1e-06 | Assumed | app11:127,185 | 1 us per T-gate (hard operation), the report-wide wall-time convention |
| `shot_overhead_s` | 0.0001 | Assumed | Google_QEC_below_threshold | per-shot init + readout + decode, 0.1 ms, the report convention |
| `campaign_horizon_yr` | 5 | Stated-not-derived | app11:233 | the five-year window. The chapter prints the 2033 campaign as a share of it, 'at most 18% of the five-year window on one machine'. The requirements-table row 'Campaign horizon & 5 years' left the chapter before 2026-11-05 |
| `fault_budget` | 0.1 | Stated-not-derived | app11:93 | 0.1 faults per shot, eps_l = 0.1/N, the report-wide rule. The chapter's own sentence 'the quoted eps_l is 0.1/N_gate^shot: ... 0.1 faults are expected per shot' left it before 2026-11-05 |

#### 2028 benchmark: operator insertion, state load and amplitude estimation

| field | value | provenance | source | note |
|---|---|---|---|---|
| `t_be_topdown` | (1000.0, 10000.0) | Stated-not-derived | app11:122 | record: 'T_shot^2028 ~ T_BE ~ 1e3-1e4', a draft sentence that left the chapter before 2026-11-05 |
| `be_queries_2028` | 1 | Assumed | app11:122,124 | derived here: Hadamard test on one controlled BE query gives <Psi_0\|O\|Psi_0>/lambda exactly; O Hermitian, so no real-part step |
| `gamma_trunc` | 128 | Stated-not-derived | app11:124 | record: the insertion bound Gamma <= 128, printed until 2026-12-19 ('insertion LCU Gamma <~ 128'). The chapter now prints the dipole's Gamma = 24 and at most 52 strings for the other five |
| `gamma_256` | 256 | Stated-not-derived | app11:124 | record: '0.11x at Gamma = 256', a draft sentence that left the chapter before 2026-11-05 |
| `gamma_512` | 512 | Stated-not-derived | app11:124 | record: '0.23x at Gamma = 512', a draft sentence that left the chapter before 2026-11-05 |
| `select_and_deficit` | 1 | Cited | Babbush_PRX_2018 | 'always ends up with L-1 AND computations' (arXiv:1805.03662 main_draft.tex:716); the L-1 count includes the control input |
| `insertion_t_per_toffoli` | 4 | Assumed | ruling H. Lamm 2026-12-20 (R1) | 4 T per temporary AND, uncomputed by measurement at 0 T (arXiv:1709.06648). Every Toffoli of the shot is such an AND. The sources' own count (7 T until 2026-12-20) |
| `qrom_t_per_amplitude` | 4 | Cited | Babbush_PRX_2018 | 'D-1 Toffolis per QROM pass' from the source, at its own 4 T per AND (7 T until 2026-12-20); used only in the lookup-only comparison |
| `d_amplitudes` | 600 | Stated-not-derived | app11:126 | upper end of the counted D band, 'D = 1e2-600 classical amplitudes'. The shot 'fits to D = 1075'. The box row 'state preparation D <~ 600 configurations' left the chapter on 2026-12-23, and the draft sentence 'the total stays under the cap for D <~ 600' before 2026-11-05 |
| `d_plausible` | (100.0, 1000.0) | Stated-not-derived | app11:124 | lower end of the priced D band (1e2); D = 1e3 is kept only as a comparison point (composed_fraction_at_d_hi) |
| `he4_d_fid99` | (15, 17) | Assumed | applications/ch03_mu2e_0nubb/gaps/he4D_u1.0_s1.0_b{10.0,2.0}.json | COMPUTED: D for fidelity 0.99 (beta = 10, 2) |
| `he4_d_fid999` | (77, 103) | Assumed | applications/ch03_mu2e_0nubb/gaps/he4D_u1.0_s1.0_b{2.0,10.0}.json | COMPUTED: D for fidelity 0.999 (beta = 2, 10) |
| `he4_d_dipole_1pct` | 1 | Assumed | applications/ch03_mu2e_0nubb/gaps/he4D_u1.0_s1.0_b{2.0,10.0}.json | COMPUTED: the single largest configuration already gives the dipole <O> within 1% (0.1% needs D = 11), both beta |
| `li7_d_fid99` | (248, 359) | Assumed | applications/ch03_mu2e_0nubb/light/light_7Li_b{10.0,2.0}_n99.json | COMPUTED: 7Li D for fidelity 0.99 (beta = 10, 2) |
| `li7_d_fid999` | (1978, 2801) | Assumed | applications/ch03_mu2e_0nubb/light/light_7Li_b{10.0,2.0}_n99.json | COMPUTED: 7Li D for fidelity 0.999 (beta = 10, 2) |
| `li7_d_bias_fid99` | (0.0114, 0.0131) | Assumed | applications/ch03_mu2e_0nubb/light/light_7Li_b{10.0,2.0}_n99.json | COMPUTED: largest relative error of the six proton insertions on the truncated state at D_fid99 (Delta_1 at both beta) |
| `qrom_passes` | (2, 3) | Assumed | app11:126 | lookup-only accounting (load, uncompute, optional verification pass), kept for comparison; the priced shot makes one complete load (loads_per_shot) |
| `loads_per_shot` | 1 | Assumed | app11:126 | derived here: one complete load per shot; it erases its own index and the test measures, so nothing is uncomputed |
| `load_angle_error` | 0.01 | Assumed | arxiv_1709_06648 | angle-rounding error of the load, 2 pi L / 2^b (Low, Kliuchnikov and Schaeffer); set equal to the per-shot synthesis budget |
| `mlae_estimator_constant` | 1.0 | Cited | arxiv_1904_10246 | Cramer-Rao bound with every circuit at m_max (Fisher_final); the LIS schedule k = 0..K is a sensitivity (mlae_lis_*) |
| `mlae_m_max_cap` | 11 | Assumed | ruling H. Lamm 2026-12-20 (R3) | largest MLAE depth: the one-branch check that sets the estimator constant to 1 fails at m = 13 and passes at 11, so m_max <= 11 |
| `circuit_ladder_t_depth` | (1578.81, 12665.81) | Assumed | circuits/ch03_he4_dipole_hadamard/counts.json without_prepare_dagger.circuit.D{100,600}_measured.t_depth | COMPUTED: T-depth of the explicit circuit of the shot without PREPARE^dag at D = 100 and D = 600, measured AND erasure: 1563 and 12650 Toffoli layers plus one rotation layer at the circuit's c_T = 15.81. The index erasure is a Toffoli ladder. A record: the headline T-depth is the AND-tree input |
| `circuit_logical_qubits` | (91, 106) | Assumed | circuits/ch03_he4_dipole_hadamard/counts.json without_prepare_dagger.circuit.D{100,600}_measured.logical_qubits | COMPUTED: logical qubits the explicit circuit of the shot without PREPARE^dag allocates at D = 100 and D = 600, no synthesis ancilla. Replaces the unbuilt layout's 85 and 88 |
| `meas_layer_s` | 1e-05 | Assumed | arxiv_1905_09749; ruling H. Lamm 2026-12-20 | time of one layer of mid-circuit measurements with Clifford feed-forward: one reaction time (decode and feed forward), as for a non-Clifford layer. Independent measurements in one layer count once |
| `circuit_ladder_reaction_depth` | (3110.81, 25320.81) | Assumed | circuits/ch03_he4_dipole_hadamard/counts.json without_prepare_dagger.circuit.D{100,600}_measured.reaction_depth | COMPUTED: longest path of the explicit circuit of the shot without PREPARE^dag at D = 100 and 600 with each measured AND erasure one layer (meas_layer_s) on top of the T-depth circuit_ladder_t_depth: 1532 and 12655 measurement layers. The built ladder's reaction depth |

#### 2028 benchmark: the 4He dipole operator

| field | value | provenance | source | note |
|---|---|---|---|---|
| `he4_charge_radius_fm` | 1.67824 | Cited | Krauth_muonicHe_2021 | muonic-He Lamb shift, r_alpha = 1.67824(83) fm (Nature 589, 527) |
| `proton_radius_fm` | 0.8409 | Cited | CODATA2018 | r_p = 0.8409(4) fm |
| `hbarc_mev_fm` | 197.3269804 | Cited | CODATA2018 | hbar c |
| `m_mu_mev` | 105.6583755 | Cited | CODATA2018 | muon mass; q = m_mu for the dipole channel |
| `m_nucleon_mev` | 938.9187 | Cited | CODATA2018 | (m_p + m_n)/2, only for printing hbar omega |
| `z_he4` | 2 | Stated-not-derived | app11:122 | 4He: Z = 2 protons (A = 4) |
| `mass_number_he4` | 4 | Stated-not-derived | app11:122 | 4He |

#### 2033 deliverable: 27Al dipole factor, readout and T-depth

| field | value | provenance | source | note |
|---|---|---|---|---|
| `al27_charge_radius_fm` | 3.061 | Cited | Angeli_Marinova_2013 | 27Al rms charge radius 3.0610(31) fm (ADNDT 99, 69 (2013)) |
| `z_al27` | 13 | Stated-not-derived | app11:6 | 27Al: Z = 13 |
| `mass_number_al27` | 27 | Stated-not-derived | app11:6 | 27Al |
| `z_core_al27` | 8 | Stated-not-derived | app11:44 | sd valence space: 16O core, 8 core protons (0s^2 0p^6) |
| `trotter_concurrency` | 12 | Assumed | applications/ch03_mu2e_0nubb/trotter/commuting_schedule_sd.json | commuting Trotter rotations in flight at once. An explicit schedule of the 27Al sd step puts the 12900 strings in 1075 layers of 12 with no empty slot (trotter/commuting_schedule.py). 12 keeps F* >= 10 at both band ends |
| `sd_spin_expectation` | 0.3262 | Assumed | app11:151 | COMPUTED: <S_p> = <sum_p sigma_z>/2 in the USDB sd ground state; a record, the element below carries the shots |
| `sd_element_expectation` | 0.36681 | Assumed | app11:151 | COMPUTED: <O_SD> = <sum_p o_l(q) sigma_z> in the USDB sd ground state with o_0d, o_1s from al27_dipole_sd; 2 <S_p> o_0d = 0.3646 is 0.6% lower (0d3/2-0d5/2 mixing and the 1s modes) |
| `direct_readout_variance` | 0.45116 | Assumed | app11:151 | COMPUTED: Var(O_SD) = <O_SD^2> - <O_SD>^2 in the USDB sd ground state, the per-shot variance of the direct (basis-rotated Z) readout |
| `projection_success` | 0.27359 | Assumed | app11:151 | COMPUTED: heralded projection success p = \|<ref\|gs>\|^2 for the 0d5/2 filling (protons m = 5/2..-3/2, neutrons all six), which is the largest configuration of the USDB ground state; the ten largest configurations hold 0.38, the hundred largest 0.61 |
| `first_result_scans` | 1 | Stated-not-derived | app11:153 | the first result uses one Hamiltonian (one basis-cutoff scan) |
| `eps_first_generic` | 0.3 | Assumed | app11:151 | report-wide first-result statistical error, quoted for comparison only |
| `gap_al27_usdb_mev` | 2.327866 | Assumed | applications/ch03_mu2e_0nubb/gaps/gap_usdb_sd_27Al_J-1.0.json | COMPUTED: first excited state reachable from an M = 5/2 reference (J >= 5/2; the 7/2+), USDB in sd |
| `gap_al27_usdb_same_j_mev` | 2.698773 | Assumed | applications/ch03_mu2e_0nubb/gaps/gap_usdb_sd_27Al_J2.5.json | COMPUTED: 5/2+_2 - 5/2+_1, USDB in sd (comparison only) |

#### 2033 0nubb validation stage: 48Ca/48Ti truncation ladder and resonant-drive readout (the readout is a model record, not printed since 2026-11-06)

| field | value | provenance | source | note |
|---|---|---|---|---|
| `gap_0plus_f7p3_ca48_mev` | 6.100132 | Assumed | applications/ch03_mu2e_0nubb/gaps/gap_kb3g_f7p3_48Ca_J0.0.json | COMPUTED: 48Ca 0+_2 - 0+_1, KB3G in f7/2 p3/2 (M-dim 57) |
| `gap_0plus_f7p3_ti48_mev` | 3.68472 | Assumed | applications/ch03_mu2e_0nubb/gaps/gap_kb3g_f7p3_48Ti_J0.0.json | COMPUTED: 48Ti 0+_2 - 0+_1, KB3G in f7/2 p3/2 (M-dim 5296) |
| `gap_0plus_f7p3p1_ca48_mev` | 5.500798 | Assumed | applications/ch03_mu2e_0nubb/gaps/gap_kb3g_f7p3p1_48Ca_J0.0.json | COMPUTED: 48Ca, KB3G in f7/2 p3/2 p1/2 (M-dim 325) |
| `gap_0plus_f7p3p1_ti48_mev` | 3.603676 | Assumed | applications/ch03_mu2e_0nubb/gaps/gap_kb3g_f7p3p1_48Ti_J0.0.json | COMPUTED: 48Ti, KB3G in f7/2 p3/2 p1/2 (M-dim 24453) |
| `gap_0plus_pf_ca48_mev` | 5.174846 | Assumed | applications/ch03_mu2e_0nubb/gaps/gap_kb3g_pf_48Ca_J0.0.json | COMPUTED: 48Ca, KB3G in full pf (M-dim 12022) |
| `gap_0plus_pf_ti48_mev` | 4.264629 | Assumed | applications/ch03_mu2e_0nubb/gaps/gap_kb3g_pf_48Ti_J0.0.json | COMPUTED: 48Ti, KB3G in full pf (M-dim 634744) |
| `gap_0plus_ensdf_ca48_mev` | 4.283 | Cited | ENSDF | 48Ca first excited 0+ (4283 keV); comparison only, the priced gaps are KB3G |
| `gap_0plus_ensdf_ti48_mev` | 2.997 | Cited | ENSDF | 48Ti first excited 0+ (2997 keV); comparison only, the priced gaps are KB3G |
| `gap_0plus_ensdf_mo100_mev` | 0.695 | Cited | ENSDF | 100Mo first excited 0+ (695 keV), shape-coexisting prolate band |
| `gap_0plus_ensdf_ru100_mev` | 1.13 | Cited | ENSDF | 100Ru first excited 0+ (1130 keV), the 2nubb excited-state final level |
| `eps_simplified` | 0.3 | Assumed | app11:161 | 30% statistical error on \|M\| for the 0nubb first light |
| `lam_over_m_f7p3` | 197.0375 | Assumed | kb3g/lam_kb3g_f7p3.json | lambda/\|M\| in f7/2 p3/2, computed with KB3G ground states for the companion study's two-body operator (GXPF1A 145.7; the schematic toy gave 69.1) |
| `p_ref_f7p3` | 0.98249 | Assumed | kb3g/lam_kb3g_f7p3.json | closed-f7/2 reference overlap \|<ref\|48Ca gs>\|^2 in f7/2 p3/2, KB3G (GXPF1A 0.983; the toy gave 0.93) |
| `lam_over_m_f7p3p1` | 445.4389 | Assumed | kb3g/lam_kb3g_f7p3p1.json | lambda/\|M\| in f7/2 p3/2 p1/2, KB3G (GXPF1A 355.3; toy 164); enters the qDRIFT count |
| `lam_over_m_pf` | 1403.879 | Assumed | kb3g/lam_kb3g_pf.json | lambda/\|M\| in full pf, KB3G (lambda 208.36, \|M\| 0.148; GXPF1A 1650; the toy gave 600-720 from an extrapolated \|M\|) |
| `p_ref_f7p3p1_record` | 0.97093 | Assumed | kb3g/lam_kb3g_f7p3p1.json | COMPUTED record: closed-f7/2 overlap in f7/2 p3/2 p1/2, KB3G (GXPF1A 0.9773; toy 0.90). No model number uses it. It sets the middle bar of the survey figure, panel (b) (paper_tools/fig_ch03_survey.py). The source file holds 0.97087, 6e-5 below this literal, and the file is the record |
| `p_ref_pf_record` | 0.9022 | Assumed | kb3g/lam_kb3g_pf.json | COMPUTED record: closed-f7/2 overlap in full pf, KB3G (GXPF1A 0.9474); not used |
| `lam_over_m_toy_f7p3_record` | 69.1 | Assumed | kb3g/toyop.py run(['f7', 'p3']) reproduces it; the original output (simplobs adv/j0_big.out) is not in this repository | record: the schematic toy's lambda/\|M\| in f7/2 p3/2 (p_ref 0.93), printed until 2026-10-12 |
| `lam_over_m_toy_f7p3p1_record` | 164.0 | Assumed | simplobs adv/j0_big.out, a study output that is not in this repository; the toy is kb3g/toyop.py | record: the toy's lambda/\|M\| in f7/2 p3/2 p1/2 (p_ref 0.90), printed until 2026-10-12 |
| `lam_over_m_toy_pf_record` | (600.0, 720.0) | Assumed | simplobs, a study record that is not in this repository; the toy is kb3g/toyop.py | record: the toy's lambda/\|M\| in full pf (lambda 208.4 over an extrapolated \|M\| 0.29-0.35), printed until 2026-10-12 |
| `rabi_bias_kb3g_f7p3` | (0.074, 0.154) | Assumed | kb3g/rabi_kb3g_f7p3.log | COMPUTED record: 1 - \|M\|_fit/\|M\| at the ends of the drive band theta\|M\| = 0.3-0.5 MeV, KB3G in f7/2 p3/2 (0.009 at 0.1 MeV, 0.036 at 0.2 MeV); the toy gave <= 0.06 |
| `rabi_bias_kb3g_f7p3p1` | (0.039, 0.099) | Assumed | kb3g/rabi_kb3g_f7p3p1.log | COMPUTED record: the same check in f7/2 p3/2 p1/2 (the space of the row the chapter printed until 2026-11-06): 1 - \|M\|_fit/\|M\| at theta\|M\| = 0.3 and 0.5 MeV; resonance shifted by 0.60 and 2.00 MeV |
| `rabi_drive_mev` | (0.3, 0.5) | Assumed | app11:163 | theta\|M\|, the Rabi frequency of the resonant drive; across the 0.3-0.5 MeV band the KB3G fit bias is 7-15% (rabi_bias_kb3g_f7p3). A model record: the chapter printed the resonant-drive stage until 2026-11-06 |
| `qdrift_eps` | 0.1 | Assumed | Campbell_qDRIFT_2019 | qDRIFT error on the drive term; N_q = 2 (lambda/M)^2 (pi/2)^2 / eps_q |
| `rabi_shots` | (250, 1000) | Assumed | app11:163 | Rabi-readout shots including a 5-10-detuning resonance scan; 250 give ~5% on \|M\| at t_pi/2 (schematic interaction). A model record: the chapter printed the resonant-drive stage until 2026-11-06 |

#### External comparison points and the utility box (not used in any T-count)

| field | value | provenance | source | note |
|---|---|---|---|---|
| `fq_light_nucleus_t` | 10000000.0 | Cited | arxiv_2507_22814 | 'sits at the ~1e7-T scale' |
| `ext_qubitization_sd_toffoli` | 1000000000.0 | Cited | arxiv_2607_21563 | '~1e9 Toffoli gates in the sd shell' |
| `ext_qubitization_pb208_toffoli` | 30000000000.0 | Cited | arxiv_2607_21563 | '~3e10 ... 102-orbital 208Pb-core space' |
| `nme_spread` | 3 | Cited | arxiv_2308_15634 | 'factor-three spread across nuclear models' |

114 fields: Cited 25, Assumed 53, Stated-not-derived 36

## 4. How the numbers are built

Two conventions from `estimates/common.py` run through everything. A synthesized rotation costs c_T = 1.15 log2(1/ε_rot) + 9.2 T (`t_per_rotation`, line 125). Every circuit sets its own tolerance from the total synthesis budget of 1e-2 per shot: ε_rot = √(1e-2 / N_rot), N_rot the number of rotations in one shot of that circuit (`eps_rot_for`, line 172; Ch. 3 wraps it as `c_T`, lines 930-933). Each end of each band is therefore its own circuit with its own c_T. Every Toffoli of Ch. 3 is a temporary AND with measured uncompute and costs 4 T in both eras (ruling 2026-12-20). The report-wide convention keeps 7 T only where no spare qubit exists. The required logical error rate is ε_l = 0.1 / N_T (`eps_l`, lines 1006-1008).

### 4.1 Registers (Eq. Nq11)

`register` (lines 973-979) returns 4 N_orb system qubits for every cell. Parent and daughter of a 0νββ pair share one Fock register, since the operator only changes how many protons and neutrons fill the same orbitals. LQ = 4 N_orb + N_anc, with N_anc the counted workspace since 2026-12-22 (card R4-ch03-N08-F): 51-66 in 2028, the built circuit, and 38-60 over the counted 2033 rows, each of which takes its own count (`counted_register_2033`). N_anc was an allowance of 80-130 and 50-150. The cells: 4He 40, 27Al sd 24, pf 40, jj44 44, jj55 64. 100Mo/100Ru puts protons in jj44 and neutrons in jj55, 22 + 32 = 54 modes, so N_orb = 13.5 (`n_orb_mo_ru`, lines 982-986). The oscillator ladder has (e+1)(e+2)(e+3)/6 spatial orbitals (`ho_spatial_orbitals`, lines 989-991): 20, 35, 165, 286 at e_max = 3, 4, 8, 10. The co-design flagship LQ is the system register alone, 660-1144 (698-1204 with the band 38-60 of the counted rows. The oscillator ladder has no count of its own).

The 2028 register is counted stage by stage (`_model_2028`, pinned by `test_2028_register`). The insertion stage holds 40 system + 5 LCU address + 5 unary-iteration AND ancillae + 1 test qubit = 51. It was 55 with the 7 address qubits of the 128-string bound. The load needs 5L - 3 = 47 ancillae at L = ⌈log2 600⌉ = 10 (`sos_load_ancillae`), 87 in all. While the amplitude angles are applied it holds 40 + 10 + (3b - 1) = 88 with b = 13 (85 at D = 100). That layout was not built and is superseded (`peak_lq_layout_superseded`, ruling 2026-12-20). Under amplitude estimation the reflection about |0⟩ acts on 40 + 10 + 5 + 1 = 56 qubits with 54 AND ancillae, 110, plus the 13-qubit phase-gradient state: 123. All sit inside the 150-250 LQ reference. The explicit circuit allocates 91 qubits at D = 100 and 106 at D = 600, since it keeps the phase-gradient register through the shot. Since the ruling of 2026-12-20 these are the 2028 peak (`circuit_logical_qubits`), and since 2026-12-22 they are the 2028 register (it was 120-170 with an allowance of 80-130).

### 4.2 2028 benchmark: T per shot

The shot is one complete state load plus one controlled query of the block encoding (`_model_2028`, `hadamard_shot_2028`). The values are those of the ruling of 2026-12-19. The old ones are given at the end of each paragraph.

**Insertion** (`insertion_cost`). The LCU is the dipole's own Γ = 24 strings, thus the address has k = ⌈log2 Γ⌉ = 5 qubits. PREPARE is a rotation tree of 2^k - 1 = 31 R_y. The plain Hadamard-test shot has no PREPARE†: the block acts on the address register after the controlled SELECT and only the test qubit is measured. SELECT is unary iteration controlled on the test qubit, Γ - 1 = 23 Toffolis (Babbush et al. 2018). The Pauli targets are Clifford. A Hadamard test on the controlled query returns ⟨O⟩/λ exactly, thus there is one query and no signal-processing phases (`be_queries_2028` = 1). The shot has N_rot = 41 rotations, the 31 of PREPARE and the 10 of the load, and all are synthesized at one tolerance: ε_rot = 1.56e-2 and c_T = 16.10. T_ins = 31 × 16.10 + 23 × 4 = 499 + 92 = 591 T, 0.0059 of the 1e5 reference count (660 T at 7 T per Toffoli). The explicit circuit needs 19 rotations for PREPARE, because 12 angles vanish for this operator. The ruling does not adopt that saving. Before the ruling the insertion was a Γ = 128 bound with the PREPARE pair: 254 rotations at c_T = 17.61 and 127 Toffolis, 5363 T (`t_insertion_gamma128_bound`). The bound covered the one-body proxies of the other five responses, which have 12 to 52 strings (`LI7_PROXIES`) and whose expectation values vanish in ⁴He. With a 52-string insertion the shot is 7607-52087 T and the largest D is 1068 (`hard_ops_widest_proxy`), a record. The shot count and the wall time of the six insertions use the dipole's shot. The same bound at Γ = 256 and 512 gives 0.11 and 0.23 of the reference count, and the full one-body operator on 40 modes (Γ = 1600 real, 3160 complex) gives 0.93-1.9.

**Load** (`sos_load_counted`). The complete sparse-state load of Fomichev et al. (arXiv:2310.18410) writes D configurations and their amplitudes and erases the index. With L = ⌈log2 D⌉ the model counts it as the explicit circuit builds it. Step 1 looks up the angle of each level by unary iteration over the n prefixes that hold an index below D, n - 2 ANDs per lookup and two lookups per level: 178 Toffolis at D = 100 and 1168 at D = 600. Step 2 is unary iteration over the D configurations, D - 2. Step 5 erases the index with one (2L - 1)-controlled flip per index except index 0, (D - 1)(2L - 2). With one load per shot that is 1464 Toffolis (5856 T at 4 T per AND) at D = 100 and 12548 (50192 T) at D = 600. The source's bound (2L - 2)D + 2^(L+1) + D gives 1556 and 13448 Toffolis and stays in the model as a record (`sos_load_toffoli`, `load_t_range_source_bound`). The source does not count the amplitude-angle rotations of step 1. `load_angle_cost` adds them following Low, Kliuchnikov and Schaeffer. It uses L phase-gradient additions of b bits, b - 1 Toffolis each, with b = ⌈log2(2πL / 0.01)⌉ = 13, plus b - 3 = 10 synthesized rotations and one T for the phase-gradient state. At D = 100 (L = 7) that is 84 Toffolis + 10 rotations at c_T = 16.10 + 1 T = 498 T. At D = 600 (L = 10) it is 120 Toffolis and the same 10 rotations, 642 T.

**Total.** hard_ops = 591 + 5856 + 498 = 6945 T at D = 100 and 591 + 50192 + 642 = 51425 T at D = 600, 0.514 of the reference count. The largest D that fits is 1075 (`d_break`). At 7 T per Toffoli (before 2026-12-20) the total was 11658 and 89498 T, 0.895, with a largest D of 671. The shot has 1571 Toffolis at D = 100 and 12691 at D = 600, equal to the walked count of the explicit circuit, and as many mid-circuit measurements. Before the ruling the total was 17020 T and 100516 T, 1.005 of the reference count, with a largest D of 596. Rule by rule at 7 T (`ruling_2026_12_19_steps`): 12827-96323 T with the dipole's strings (largest D 627), 12295-95791 T without PREPARE† (631), 11658-89498 T with the load as built (671). The primitive breakdown at D = 100, as `--chapter ch03` prints it:

| primitive | count | T each | T |
|---|---|---|---|
| `sos_load_step1_lookups` | 178 | 4 | 712 |
| `sos_load_step2_lookup` | 98 | 4 | 392 |
| `sos_load_step5_erasure` | 1188 | 4 | 4752 |
| `load_angle_cadd` | 84 | 4 | 336 |
| `load_fourier_state` | 10 | 16.10 | 161.0 |
| `load_fourier_state_t` | 1 | 1 | 1 |
| `prepare_rotation_tree` | 31 | 16.10 | 499.1 |
| `select_unary_iteration` | 23 | 4 | 92 |
| `pauli_string_select_targets` | 24 | 0 | 0 |
| `hadamard_test_frame` | 1 | 0 | 0 |
| **sum** | | | **6945** |

Two records sit next to the headline. With the PREPARE pair, the block encoding as amplitude estimation reuses it, the shot is 7478-51958 T and the largest D is 1069 (`hard_ops_block_encoding`). With every AND erased by a second Toffoli, the rule of the circuit directories of Chs. 2, 4, 5 and 7, it is 13229-102189 T, 1.02 times the reference count at D = 600, and the largest D is 586 (`hard_ops_toffoli_erasure`). The explicit circuit without PREPARE† has 6744 T and 51224 T, 0.971 and 0.996 of the model.

D is the one physics input that moves this headline. The model carries an exact diagonalization of a schematic stand-in (Minnesota NN interaction plus a Lawson center-of-mass term, in the same 40 modes). It gives fidelity 0.99 at D = 15-17 and 0.999 at D = 77-103, and the largest single configuration already gives the dipole to 1% (`he4_d_*`, `d_he4_computed`). These sit at or below the priced band, so the band is conservative for that Hamiltonian; a chiral ground state is not checked.

**Shots** (`he4_dipole`, lines 1198-1254). The operator matrix o_pq on the 40 modes uses oscillator radial integrals of j0(qr) at q = m_μ. The oscillator length b = 1.369 fm is fit to the 4He charge radius after removing the proton size and the center-of-mass term (`he4_oscillator_length`, lines 1115-1123). Its Jordan-Wigner form is the identity plus 24 strings (`jw_one_body_paulis`, lines 1176-1195), λ = 15.39. The identity coefficient c_0 = Tr(o)/2 is a known constant, so the encoded operator is O - c_0 with λ' = 7.79. For any two-proton state ⟨O⟩ lies in 1.361-1.844 (Z times the extreme eigenvalues of the proton block), so the shot factor (λ'/|⟨O⟩|)² lies in 17.9-32.8; the model takes the upper end, 32.76. At ε = 0.1 that is 100 × 32.76 = 3276 shots per operator and 19656 over the six Mu2e operator categories, each assumed to carry the dipole's factor.

**Depth-capped amplitude estimation** (`mlae_2028`). Each application of A is one load with its angle additions plus one query with the PREPARE pair. The reflection S_0 on 56 qubits is 54 Toffolis. The circuit of m = 2k+1 applications has T(m) = m T_A + (m-1)/2 × 216 + (phase-gradient state, once), with the query rotations synthesized to the budget of the deepest circuit, m × 62. The model solves for the largest odd m whose circuit fits under 1e5 at its own budget and caps it at 11 (`mlae_m_max_cap`, ruling 2026-12-20): m_max = 11 up to D = 126 (13 without the cap), 9 up to D = 140, 7 up to D = 187, 5 up to D = 256, 3 up to D = 418, 1 up to D = 1069. At D = 100 the deepest circuit is 82969 T, and the Cramér-Rao bound with every circuit at m_max gives 3276 / 121 = 27 circuits per operator, 162 in all. The state-independent band on ⟨O⟩ keeps m_max θ inside one monotone branch of sin²(mθ) at m = 11, 0.39 rad from its edge, thus no shallow disambiguation circuits are needed. It does not at m = 13, hence the cap, nor at m = 9. No amplitude-estimation circuit was built. At 7 T per Toffoli: m_max = 7 up to D = 118, 86140 T, 401 circuits. Before the ruling of 2026-12-19: m_max = 5 up to D = 128, a deepest circuit of 86893 T and 786 circuits.

**Wall time** (`depth_2028_hadamard`, `wall_one_machine`). Per shot the time is max(N_T × 1 μs, D_R × 10 μs) + 0.1 ms: the T supply of the ten-factory baseline, or the reaction depth at one reaction time per layer, whichever is longer. Since the ruling of 2026-12-20 the reaction depth D_R is the T-depth plus the layers of erasure measurements on the same path (one per AND layer). The rest of this paragraph gives the T-depth values. With the measurement layers: D_R = 1574 and 9824, N_T / D_R = 4.4 and 5.2 (7.4 and 9.1 at 7 T), 0.0158 s and 0.0983 s per shot, 311-1933 s (5.2-32 min) for the run, MLAE 0.175 s per circuit and 28 s (0.113 s and 45 s at 7 T), the built ladder 3111 and 25321 (its own walk), 0.0312 s and 0.2533 s, 613-4979 s. The compiled T-depth runs PREPARE alongside the load, pipelines the rotation tree to 2^(k-1) c_T = 258 layers, and erases the load index with an AND tree: D_T = 795 at D = 100 and 4920 at D = 600. F* = N_T / D_T is 8.7 at D = 100 and 10.5 at D = 600 (14.7 and 18.2 at 7 T). Without the measurement layers the shot would take 0.0081 s and 0.0515 s (0.0118 s and 0.0896 s at 7 T, set by the T supply). The Hadamard-test run is 19656 shots. The AND tree was not built. The explicit circuit erases the index with a Toffoli ladder on one shared workspace, and its T-depth is 1579 at D = 100 and 12666 at D = 600 (`circuit_ladder_t_depth`). With that depth F* is 4.4 and 4.1 (7.4 and 7.1 at 7 T), the depth sets the shot, and the shot takes 0.0159 s and 0.1268 s, 312-2492 s for the run (`built_ladder`). These are records, not the headline. The MLAE route at D = 100 has D_T = 8912 at m = 11, F* = 9.3. ε_l = 0.1 / N_T = 1.9e-6 to 1.4e-5 (1.1e-6 to 8.6e-6 at 7 T). Before the ruling: D_T = 2382 and 7040, 0.0239 s and 0.1006 s per shot, 470-1978 s for the run, 68 s for MLAE, ε_l = 9.9e-7 to 5.9e-6.

### 4.3 2033 and co-design: state preparation (Eq. Ngate11)

`prep_t` (lines 955-960) is the chapter's formula for every survey cell:

N_T(shot) = N_rot × c_T(N_rot), N_rot = N_proj × N_Trotter × N_str, N_Trotter = c_proj τ_gs / δt, τ_gs = 1/Δ.

With Δ = 1-2 MeV (τ_gs = 500-1000 GeV^-1), c_proj = π to 2π and δt = 0.5 GeV^-1, N_Trotter = 1000π to 4000π (3142-12566), the low end pairing c_proj = π with Δ = 2 MeV (`n_trotter`, lines 923-927). The 27Al shot of the 2033 target is the exception: it takes the USDB gap of 2.33 MeV, N_Trotter = 2699-5398. Each Trotter step applies one rotation per Pauli string of the Hamiltonian, N_str (was N_orb^4 until 2026-11-13). N_proj = 1 for 27Al (one preparation) and 2 for a 0νββ pair (parent preparation plus projection onto the daughter, priced at the parent's gap). `survey` (lines 1887-1961) evaluates every cell at the generic band, at Δ = 4 MeV, at Δ = 0.5 MeV, and with the preparation depth divided by 10 (`prep_lever`):

| cell | N_proj | N_str | system qubits | N_rot | c_T | T per shot | x 1e9 |
|---|---|---|---|---|---|---|---|
| 27Al sd (generic band; the headline at 2.33 MeV is 0.96-1.95) | 1 | 12900 | 24 | 4.05e7-1.62e8 | 27.6-28.7 | 1.12e9-4.65e9 | 1.12-4.65 |
| 48Ca/Ti pf | 2 | 82940 | 40 | 5.21e8-2.08e9 | 29.7-30.8 | 1.55e10-6.42e10 | 15.5-64.2 |
| jj44 pairs | 2 | 53854 | 44 | 3.38e8-1.35e9 | 29.3-30.5 | 9.92e9-4.12e10 | 9.92-41.2 |
| 100Mo/Ru | 2 | 114909 | 54 | 7.22e8-2.89e9 | 29.9-31.1 | 2.16e10-8.98e10 | 21.6-89.8 |
| jj55 pairs | 2 | 216072 | 64 | 1.36e9-5.43e9 | 30.5-31.6 | 4.14e10-1.72e11 | 41.4-172 |
| 27Al e_max = 3 | 1 | 767264 | 80 | 2.41e9-9.64e9 | 30.9-32.1 | 7.46e10-3.09e11 | 74.6-309 |
| 27Al e_max = 4 | 1 | 6183358 | 140 | 1.94e10-7.77e10 | 32.7-33.8 | 6.35e11-2.63e12 | 635-2630 |
| 27Al e_max = 8 | 1 | 1944122242 | 660 | 6.11e12-2.44e13 | 37.4-38.6 | 2.29e14-9.43e14 | 2.3e5-9.4e5 |
| 27Al e_max = 10 | 1 | 14842974100 | 1144 | 4.66e13-1.87e14 | 39.1-40.3 | 1.82e15-7.51e15 | 1.8e6-7.5e6 |

The co-design flagship takes the low end of e_max = 8 and the high end of e_max = 10: 2.29e14-7.51e15 T, ε_l = 1.3e-17 to 4.4e-16. Gap variants (`multiple_*_large_gap`, `multiple_mo_ru_small_gap`): jj55 20.3-41.4 at Δ = 4 MeV; 100Mo/Ru 10.6-21.6 at 4 MeV, 89.8-183 at 0.5 MeV and 51.4-105 at the measured 0+ gaps. With the preparation depth cut tenfold, 27Al falls to 0.09-0.18 of the budget (0.10-0.43 at the generic band), pf to 1.4-6.0, jj44 to 0.93-3.86, 100Mo/Ru to 0.99-17 across the gap variants (2.0-8.4 at the generic band).

### 4.4 2033: the operator insertion

The insertion is one controlled query of a Γ-string LCU inside the preparation circuit, so its rotations share the circuit's tolerance (`insertion_in_circuit`, lines 1852-1860). Γ is counted by explicit Jordan-Wigner algebra. For 0νββ (`gamma_0nubb`, lines 1638-1665) every piece of the operator is a scalar, so a proton pair and a neutron pair connect only if they share 2M, parity and an allowed pair J. Each surviving term a†a†aa on four distinct modes is 16 strings. In jj44 this keeps 2501 of 53361 terms, Γ = 40016 (853776 dense), and costs 4.00e6-4.15e6 T (6.49e7-6.73e7 dense), 0.01-0.04% of the pair's preparation. For 27Al (`gamma_mu2e_two_body`, lines 1669-1709) the operator is a general charge-conserving scalar one- plus two-body operator on the 24 sd modes, the conservative cover for the six Mu2e categories with two-body currents: Γ = 12900 with the selection rules, 49140 dense. The 2033 headline uses the selection-rule count at its low end and the dense count at its high end: 5.01e5-2.03e6 T, without PREPARE† (ruling 2026-12-21).

The 27Al shot is then the whole circuit at the shared tolerance: N_T = (N_rot,prep + N_rot,ins) × c_T + 4 × (Γ - 1) = 9.554e8-1.952e9 (`_model_2033`, lines 3054-3323), 0.955-1.95 of the 1e9 budget, ε_l = 5.1e-11 to 1.0e-10. At the low end:

| primitive | count | T each | T |
|---|---|---|---|
| `trotter_rotations_prep_al_sd` | 3.482e7 | 27.43 | 9.549e8 |
| `operator_insertion_sd_rotations` | 16383 | 27.43 | 4.49e5 |
| `operator_insertion_sd_select` | 12899 | 4 | 5.16e4 |
| **sum** | | | **9.554e8** |

### 4.5 2033: shots, T-depth and wall time for 27Al

**What is measured** (`al27_dipole_sd`, lines 1524-1557; `_model_2033`, lines 3054-3323). The sd dipole is diagonal on the 12 valence proton modes, λ' = 3.37, and any state of five valence protons has ⟨O⟩ in 2.794-2.829, ±0.61% (`si_pinned_fraction`). The bare spin-independent elements are therefore fixed classically and serve as validation. The shots go to the spin-dependent element, ⟨O_SD⟩ = 0.367, computed with the USDB ground state (2⟨S_p⟩ o_0d = 0.365 at ⟨S_p⟩ = 0.326 and o_0d = 0.559). A Hadamard test would need (λ'/⟨O_SD⟩)² = 84 times ε^-2. The model instead reads it directly after a single-particle basis rotation: var / (ε ⟨O_SD⟩)² = 1341 shots at ε = 0.05 and the computed variance 0.451, divided by the heralded projection success p = 0.274, giving 4902 shots per Hamiltonian. The first result is one Hamiltonian; the campaign is 2-3 basis-cutoff scans, 9805-14707 shots. The Hadamard test at the same p would need λ'²/var = 25.2 times those shots (`sd_hadamard_over_direct_shots`, a record added 2026-12-28 for the chapter's "about 25 times the shots"), and its campaign would take 1.5-4.6 times the five-year window (`campaign_sd_hadamard_fraction_of_horizon`).

**T-depth** (`depth_2033`, lines 2054-2063). Commuting Trotter rotations share one diagonalizing Clifford, so G = 12 run at once: D_T = N_rot,prep c_T / 12 + (Γ - 1) + 2^(k-1) c_T = 7.96e7-1.63e8, F* = 12.0 at both ends. The ten-factory T supply binds, and a shot takes 955-1952 s (16-33 min).

**Wall time.** First result 4.68e6-9.57e6 s (54-111 days); campaign 9.37e6-2.87e7 s (108-332 days), at most 18% of the 5-year window (2026-10-09: the readout inputs are computed in USDB, so the p sensitivity band is retired). Gate by gate (G = 1), no number of factories brings it below 3.0-9.1 years. A 30% target on the spin-dependent element would cut the first result to 136 shots, 36-74 hours, without separating the operator categories.

### 4.6 2033: the 0νββ validation stage

`simplified_0nubb` (lines 2119-2175) prices 48Ca → 48Ti in truncated pf spaces at the 0+ gaps of the KB3G interaction restricted to the kept orbits, which the model carries as computed inputs (section 3). For a scalar operator each projection only has to resolve the next 0+ state, so the pair cost is Σ_i c_proj (1/Δ_i)/δt Trotter steps over parent and daughter (`_pair_prep_two_gaps`, lines 2074-2088). The chapter prints the first and the last row below. The two resonant-drive rows are model records: the chapter cut that stage on 2026-11-06 (card C3-6).

- f7/2 p3/2 (24 modes, 62-74 LQ counted), projection readout: 7.16e8-1.46e9 T per shot; (λ/|M|)²/(4ε²p_ref) = 197.0² / (4 × 0.09 × 0.982) = 109766 shots at 30% on |M|; 2.5-5.1 years, F* 12.0. λ/|M| and p_ref are computed with KB3G ground states since 2026-10-12 (`kb3g/`; the schematic toy gave 69.1 and 0.93, 14262 shots, 15-31 days). The daughter ground state holds s = 1.3% of ‖O|0+_i⟩‖² (`kb3g/lam_kb3g_f7p3.json`, `gs_share`), so a filter leakage ℓ = 2ε s/(1 − s) = 8.1e-3 keeps the bias from excited daughter states within the 30%, and the uncounted filter factor is log(1/ℓ) = 4.8, 3.4-7.0 times the budget with it (`f7p3_leakage_for_bias`, `f7p3_log_inverse_leakage`, `f7p3_multiple_with_filter_factor`, records added 2026-12-28).
- Model record, not printed since 2026-11-06: f7/2 p3/2 p1/2 (28 modes, 66-88 LQ at the band of the counted rows), resonant-drive readout (`_rabi_cost`, lines 2091-2109): evolve under H + μN_p + θ(O + O†) for a quarter Rabi period and measure proton number. Steps (π/2)/(θ|M|)/δt at one rotation per Pauli string (18230) each, plus the qDRIFT-sampled drive, 2(λ/|M|)²(π/2)²/ε_qD = 9.79e6 single-Pauli rotations at λ/|M| = 445.4 (KB3G; toy 164, 1.33e6). 3.54e9-5.80e9 T (3.5-5.8x the budget), 250-1000 shots, 16-86 days. The qDRIFT samples run one at a time, so D_T = N_Trotter-rot c_T/12 + N_qD c_T and F* = 6.4-7.8.
- Model record, not printed since 2026-11-06: full pf by the same readout at λ/|M| = 1404 (KB3G; toy 600-720): 1.84e10-2.92e10 T (18-29x the budget), F* 4.4-5.7, 121-593 days.
- Full pf by projection at its 0+ gaps: 6.46e9-1.32e10 T (6.5-13x the budget), and at λ/|M| = 1404 at least 5.47e6 shots, 1120-2290 years.

### 4.7 What goes where

`PUBLISHED` (lines 3405-3437) holds the box values with their tolerances; `INSTANCE_ROWS` (lines 3612-3651) writes the `resources.json` rows; `printed` (lines 3440-3526, with its 2033 and 2028 wall-time companion at lines 3529-3609) builds every number the chapter prints from the model, each carried at full precision and cut to two figures only at print.

## 5. What the paper prints

`resources.json` rows for Ch. 3 (written by `INSTANCE_ROWS`; they feed the paper's resource-landscape figure and Table 1.1):

| era | label | LQ | T per shot | x budget | role |
|---|---|---|---|---|---|
| 2028 | 4He dipole Hadamard | 91-106 | 6945.1-51425.1 | | conditional on D (100-600) |
| 2033 | 27Al sd (prep+insertion) | 63-77 | 9.5545e8-1.9520e9 | 0.955-1.95 | near miss at the USDB gap |
| 2033 | 48Ca/Ti (pf) | 81-98 | 1.5462e10-6.4246e10 | 15.5-64.2 | co-design; state prep only |
| codesign | 76Ge/Se, 82Se/Kr (jj44) | 85-102 | 9.9185e9-4.1231e10 | 9.92-41.2 | co-design; state prep only |
| codesign | 130Te/Xe, 136Xe/Ba (jj55) | 107-124 | 4.1360e10-1.7168e11 | 41.4-172 | co-design; state prep only |
| codesign | 100Mo/Ru (jj44 x jj55) | 96-113 | 2.1617e10-8.9790e10 | 21.6-89.8 | reach target |
| codesign | flagship 27Al (e_max 8-10) | 660-1144 | 2.2869e14-7.5129e15 | 2.3e5-7.5e6 | system qubits only, per preparation |

Table 1.1's Ch. 3 row prints 91-106 LQ and 5e4 T for 2028, 63-77 LQ and 2e9 T for 2033, a first result of 54-110 d and a campaign of 110-330 d. The check of the table text lives with the paper.

The boxes, as `PUBLISHED` holds them and as the model computes them. The 2028 rows give the values of the rulings of 2026-12-19 and 2026-12-20 (4 T per AND, MLAE cap), which the chapter prints since 2026-12-20. The chapter's text of before the ruling of 2026-12-19 is given below the table.

| box | printed | model | tests that pin it |
|---|---|---|---|
| 2028 LQ | 91-106 as built, 123 under MLAE | 91-106 (the circuit's allocation, 123 under MLAE by formula) | `test_published_is_the_box_as_printed`, `test_2028_register` |
| 2028 T per shot | 6.9e3-5.1e4 | 6945-51425 | `test_2028_bottom_up_costing_is_the_box`, `test_2028_oracle_load_is_printed_separately`, `test_complete_load_counts`, `test_ruling_1219_model_equals_the_circuit_counts` |
| 2028 shots | 2.0e4 (or 1.6e2 MLAE circuits) | 19656 (162) | `test_2028_shots_and_wall_time`, `test_mlae_circuits_and_wall`, `test_mlae_depth_is_self_consistent` |
| 2028 wall | 5-32 min (or 28 s MLAE) | 311-1933 s (28.5 s) | `test_2028_shots_and_wall_time`, `test_mlae_circuits_and_wall` |
| 2028 time per shot | 0.016-0.098 s | 0.0158-0.0983 s | `test_2028_shots_and_wall_time` |
| 2028 ε_l | <~1.9e-6 at D = 600 | 1.94e-6 (1.9e-6 to 1.4e-5 over D = 100-600) | `test_2028_shots_and_wall_time` |
| 2033 LQ | 63-77 | 63-77 | `test_2033_registers`, `test_r4_n08_counted_workspace_beside_the_model_registers` |
| 2033 T per shot | 9.6e8-2.0e9 | 9.554e8-1.952e9 | `test_2033_al_sd_cell` |
| 2033 ε_l | 5.1e-11-1.0e-10 | 5.12e-11-1.05e-10 | `test_2033_al_sd_cell`, `test_fault_budget_is_applied_everywhere` |
| 2033 shots | 4.9e3 per Hamiltonian; 9.8e3-1.5e4 campaign | 4902; 9805-14707 | `test_2033_shots_as_printed` |
| 2033 Hadamard-test alternative | about 25 times the shots, past the five-year window | 25.2 times; campaign 1.5-4.6 times the window | `test_2033_shots_as_printed` |
| 2033 wall | 54-110 days first result; 110-330 days campaign | 4.68e6-9.57e6 s; 9.37e6-2.87e7 s | `test_2033_tiers_depth_and_walls` |
| 2033 time per shot | 16-33 min | 955-1952 s | `test_2033_shots_wall_time_campaign` |
| 0νββ pf pair | x15-64 | 15.5-64.2 | `test_2033_valence_pairs` |
| co-design pairs | x9.9-41 (jj44), x41-170 (jj55), x22-90 (Mo/Ru) | as in section 4.3 | `test_2033_valence_pairs`, `test_2033_jj55_codesign_pairs`, `test_2033_mo_ru_generic_gap` |
| validation ladder | f7p3 62-74 LQ, 0.72-1.5e9 T, 1.1e5 shots, 2.5-5.1 yr, leakage 8e-3 and log(1/ℓ) 5; full pf by projection x6.5-13, 5.5e6 shots, 1100-2300 yr | as in section 4.6 | `test_simplified_0nubb_rows` |
| co-design LQ | ~700-1100 | 660-1144 | `test_codesign_flagship`, `test_codesign_flagship_fits_1000_lq_as_printed` |
| co-design T | 2.3e14-7.5e15 | 2.287e14-7.513e15 | `test_codesign_flagship` |

`test_instance_rows` pins the `resources.json` rows and their roles, and `test_printed_strings_are_in_the_tex` checks every string `printed(a)` returns against a fixed expected list (and, next to the paper, against the chapter text). The load-angle add-on (L, b, 498-642 T, the D = 1075 fit) is pinned by `test_referee_g2_m3_load_angle_rotations`. The seven tests named `test_ruling_1219_*` pin the ruling item by item.

The chapter text of before the ruling, for the 2028 rows above: T per shot 1.7e4-1.0e5, 7.9e2 MLAE circuits, 8-33 min (68 s MLAE), 0.024-0.10 s per shot, 127 qubits under MLAE.

## 6. Circuit status

From `docs/CIRCUIT_STATUS.md` (generated from the breakdowns by `python -m estimates --status`): 12 COMPILED, 2 SCALING, 0 CONJECTURE, 0 UNSOURCED, once that file is regenerated for the ruling of 2026-12-19. It had 10 COMPILED when the load was one primitive, `sos_load_complete`. COMPILED here means the count follows from an explicit gate-level construction written out in the model; no circuit file is emitted. For the 2028 shot a circuit exists in `circuits/ch03_he4_dipole_hadamard`, and its Toffoli count equals the model's.

| era | primitive | status | source |
|---|---|---|---|
| 2028 | `sos_load_step1_lookups` | COMPILED | arXiv:2310.18410, arXiv:1805.03662 |
| 2028 | `sos_load_step2_lookup` | COMPILED | arXiv:2310.18410, arXiv:1805.03662 |
| 2028 | `sos_load_step5_erasure` | COMPILED | arXiv:2310.18410 |
| 2028 | `load_angle_cadd` | COMPILED | arXiv:1812.00954 (adder: arXiv:1709.06648) |
| 2028 | `load_fourier_state` | COMPILED | arXiv:1812.00954 |
| 2028 | `load_fourier_state_t` | COMPILED | arXiv:1812.00954 |
| 2028 | `prepare_rotation_tree` | COMPILED | derived in the model |
| 2028 | `select_unary_iteration` | COMPILED | Babbush et al. 2018 |
| 2028 | `pauli_string_select_targets` | COMPILED (Clifford) | derived in the model |
| 2028 | `hadamard_test_frame` | COMPILED (Clifford) | derived in the model |
| 2033 | `trotter_rotations_prep_al_sd` | SCALING | chapter, Eq. Ngate11 |
| 2033 | `operator_insertion_sd_rotations` | COMPILED | derived in the model |
| 2033 | `operator_insertion_sd_select` | COMPILED | Babbush et al. 2018 |
| codesign | `trotter_rotations_prep_al_emax8` | SCALING | chapter, Eq. Ngate11 |

The two SCALING rows carry essentially all of the 2033 and co-design T: the preparation is a counting argument (counted Pauli strings per step, a projection length c_proj/Δ), not a constructed circuit. `test_no_breakdown_primitive_claims_compiled` checks that the state-preparation rows stay SCALING and the insertion rows are the ones marked COMPILED.

## 7. Open items and limitations

From `docs/OPEN_ITEMS.md` and the model's own notes:

- **The 2028 headline depends on D.** It is counted over D = 100-600. A schematic Minnesota ground state reaches fidelity 0.999 at D = 77-103, but a chiral (SRG-evolved) ground state could need more. A narrower band would move the headline toward the insertion alone (591 T since the ruling of 2026-12-20).
- **The other five Mu2e categories** are assumed to carry the 4He dipole's shot factor. Since the ruling of 2026-12-19 the 2028 count is the dipole's 24 strings alone, and the six-insertion shot count and wall time use that shot. The one-body proxies of the other five have 12 to 52 strings. A 52-string insertion adds 662 T per shot, 9.5% at D = 100 and 1.3% at D = 600 (`hard_ops_widest_proxy`).
- **The 2033 readout covers only the spin-dependent element.** If the deliverable is the VS-IMSRG-evolved operators, the readout of their two-body parts is not priced. ⟨O_SD⟩ = 0.367 and the per-shot variance 0.451 are shell-model values computed with USDB, which stands in for the evolved Hamiltonian.
- **Projection success p = 0.274 for 27Al** is the overlap of the 0d5/2 filling with the USDB ground state (computed 2026-10-09); a reference of the ten largest configurations would reach 0.38.
- **Gaps.** The survey cells use a generic 1-2 MeV band, which stands for the measured first excited 0+ energies of the jj44 and jj55 parents and daughters (`gaps/ensdf_first_excited_0plus.json`, card R4-ch03-N02, 2026-12-21), while the 48Ca/48Ti ladder uses the KB3G 0+ gaps of each truncated space. The USDB gap that an M = 5/2 reference can reach in 27Al is 2.33 MeV. The 2033 target uses it since 2026-11-18, with a preparation of 9.5e8-1.9e9 T (`al27_prep_t_at_usdb_gap`). The daughter projection is priced at the parent's gap; a daughter with a smaller gap raises the cost in proportion to 1/Δ.
- **The resonant-drive readout is checked only in f7/2 p3/2, and the operator is a proxy.** The chapter cut the resonant-drive stage on 2026-11-06 (card C3-6), so this readout is a model record and not an open item of the printed chapter. The proxy operator still sets the printed projection rows. λ/|M| = 197, 445 and 1404 and p_ref = 0.98 are computed with KB3G ground states (GXPF1A: -26% / -20% / +18%), but for the schematic two-body operator of the companion study, not the light-neutrino exchange operator. With KB3G the resonant-drive fit recovers |M| to 7% (4% with p1/2) at θ|M| = 0.3 MeV and 15% (10%) at 0.5 MeV (the toy's 6% at <= 0.5 MeV had a 2.9 times weaker drive at the same θ|M|); resonance identification and the Trotter and qDRIFT errors are not simulated, so its shot counts and walls are conditional.
- **The 2028 T-depth is not that of the built circuit.** The headline takes the index erasure as an AND tree, 795-4920 layers. The explicit circuit uses a ladder, 1579-12666 layers, and under the wall-time rule its shot takes 0.031-0.253 s, not 0.016-0.098 s. The tree was not built.
- **The 2028 shot needs mid-circuit measurement.** Each AND is erased by a measurement with Clifford feed-forward, 1571-12691 per shot. With a second Toffoli per AND the D = 600 shot is 1.02 times the reference count.
- **The ⁷Li instance** counts every response at the widest operator's 52 strings. Only the two spin responses Σ′ and Σ″ have 52. The other four have 12 to 24 strings, thus their shots come in under this count. Its depth is the AND tree as for ⁴He, and with the ladder the run is 7.4-11.8 h, not 3.2-5.1 h.
- **Depth.** The resonant-drive walls, model records since 2026-11-06, are depth-limited (qDRIFT samples run one at a time, F* 4.4-7.8). The 2033 27Al walls assume 12 commuting rotations in flight; gate by gate the campaign floor is 3.0 to 9.1 years.
- **Cancellations not taken.** Since the ruling of 2026-12-19 the 2028 Hadamard-test shot has no PREPARE†. The PREPARE tree keeps its generic 31 angles where the explicit circuit needs 19, thus the insertion count is an upper bound for its construction. Amplitude estimation keeps the PREPARE pair in every application. The 2033 27Al shot also keeps the operator query (0.05-0.1% of its T), which the direct readout does not use.
- **Category separation** needs targets with different Z, N/Z and spin; a second target such as 48Ti in pf is not priced.
- **Fault model.** ε_l = 0.1/N_T counts T gates only; Clifford, idle, measurement and injection faults are not modeled.
- **Utility.** No Mu2e-specific spread of the nuclear matrix elements is quoted; the box carries no dollar figure (author ruling 2026-10-09).
- **Beyond 2033.** 76Ge (jj44 and converged bases) has no simplification that keeps its physics inside the 2033 budget, and the converged 27Al flagship is 2.3e5-7.5e6 times over it.

## 7a. Records of 2026-12-21 (cards R4-ch03-N01 to N08 and L01)

Each record is a script with a stored output and a test in `estimates/tests/test_ch03_mu2e_0nubb.py` (`test_r4_*`). No exported number moved on 2026-12-21. On 2026-12-22 the registers took the counts of the N08 record (card R4-ch03-N08-F). The scripts run from the repository root. Those marked (snt) need the interaction files of `kb3g/fetch_snt.sh`.

| card | folder | script and output | what the record says |
|---|---|---|---|
| R4-ch03-N01 | `trotter/` | `trotter_error.py` (snt), `trotter_error_sd.json` | Product-formula error of the Trotter step on the 27Al sd USDB Hamiltonian, exact in the M = 5/2 sector (dimension 64299). First order over the 12900 strings in 1505 commuting classes. At the model step 0.5 GeV^-1 the ground energy moves 3.7e-5 MeV, the gap 4.6e-6 of itself, the ground-state infidelity is 6.9e-6 and <O_SD> moves 1.7e-6 of itself. The errors grow as dt^2 up to 16 GeV^-1, where <O_SD> moves 1.8e-3 of itself. The step is not changed. |
| R4-ch03-N02 | `gaps/` | `ensdf_first_excited_0plus.json` | Measured first excited 0+ energies of the survey parents and daughters (ENSDF adopted levels). Seven of the eight jj44 and jj55 levels lie in 1.12-1.96 MeV, which the band 1-2 MeV stands for. 136Xe lies above at 2.58 MeV. No jj44 or jj55 level supports the 4 MeV case. |
| R4-ch03-N04 | model tags | `emax_converged_al`, `emax_converged_ge` | e_max = 10 for 27Al from arXiv:2412.04545 (11 major shells). e_max = 10 and 14 for 76Ge from arXiv:2308.15634 (Fig. 1b) and arXiv:2008.06588. The lower end e_max = 8 for 27Al has no source on record. |
| R4-ch03-N05 | `gaps/` | `gxpf1a_vs_kb3g_pf.py`, `gxpf1a_vs_kb3g_pf.json` | Full pf, GXPF1A against KB3G: 2% more T per shot (1/Delta sum 0.4366 against 0.4277) and 1.4 times the projection shots (lambda/\|M\| 1650 against 1404). `gaps/reproduce.sh` runs the GXPF1A 48Ti gap and the script. |
| R4-ch03-N07 | `trotter/` | `commuting_schedule.py` (snt), `commuting_schedule_sd.json` | An explicit schedule of one sd Trotter step with 12 rotations in flight: 1075 layers, each of 12 mutually commuting strings, no empty slot. The model T-depth follows exactly. With 8, 10, 16 and 24 in flight the schedule has 1613, 1290, 807 and 539 layers. |
| R4-ch03-L01 | `load_recount/` | `recount.py`, `load_recount_rw.json` | The batched isometry of arXiv:2601.09388 (Quantum 10, 2208) bounds steps 2 to 6 of the sparse load by 255 Toffoli at D = 100 and 1228 at D = 600. The 2028 shot would be 2821-10817 T and fit to D = 6024. This is a published bound, not a count of the built circuit, so the headline 6945-51425 T stays. Model functions `rw_isometry_bound` and `load_recount_rw`. |
| R4-ch03-N08 | `workspace/` | `count_workspace.py`, `workspace_count.json` | Counted workspace of the registers. 2028: 91-106 logical qubits as built, equal to 40 + L + max(2b-1, 4L-3, k) + b + 1 + k, against the allowance register 120-170. 2033 27Al: 63-77 against 74-174. Survey rows: pf 81-98, jj44 85-102, Mo/Ru 96-113, jj55 107-124. Validation stage 62-74. The model takes these counts since 2026-12-22 (card R4-ch03-N08-F, option (b)), and the output stores the allowances under `*_before_2026_12_22`. |

`trotter/sd_classes.py` holds the commuting classes of the sd Hamiltonian that both `trotter/` scripts use. Its string counts equal the model count (24 Z, 276 ZZ, 16 hop classes with 696 strings, 1488 four-mode supports with 8 strings each, 12900 in all).

```
python applications/ch03_mu2e_0nubb/trotter/commuting_schedule.py        # about 20 s
python applications/ch03_mu2e_0nubb/trotter/trotter_error.py 10          # 10 worker processes, the stored run took 353 s
python applications/ch03_mu2e_0nubb/trotter/trotter_error.py 1 quick     # the model step only, writes trotter_error_sd_quick.json
python applications/ch03_mu2e_0nubb/gaps/gxpf1a_vs_kb3g_pf.py
python applications/ch03_mu2e_0nubb/load_recount/recount.py
python applications/ch03_mu2e_0nubb/workspace/count_workspace.py
```

## 8. Conventions used

The report-wide conventions are logical-qubit counts, 4 T per AND with measured uncompute (7 T per Toffoli where no spare qubit exists, which Ch. 3 does not need), the per-circuit rotation-synthesis rule (1.15 log2(1/ε_rot) + 9.2 T at ε_rot = √(1e-2/N_rot)), the fault budget of 0.1 per shot and the single-machine wall-time model (1 μs per T from about ten factories, 10 μs per sequential T layer (`REACTION_TIME_S`, `estimates/common.py` line 302), 0.1 ms per shot, nothing run in parallel across machines). These are shared by every chapter and described in the [top-level README](../../README.md) and `estimates/common.py`. Two Ch. 3 specifics: the 2033 first result is quoted at 5% on the spin-dependent element, because 30% would not separate the operator categories (the 30% figure is computed for comparison), and the 2028 benchmark has a single tier.
