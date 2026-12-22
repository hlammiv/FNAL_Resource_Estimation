# Ch. 3, 2028 benchmark: the 4He dipole Hadamard test, as an explicit circuit

This directory holds a gate-level circuit for the 2028 benchmark of Chapter 3 (muon conversion and 0νββ nuclear matrix elements): one shot of the Hadamard test for ⟨Ψ0|O|Ψ0⟩ on 4He in the 40-mode 0s-0p-1s0d space. The shot loads the ground state from D classical configurations, then applies one controlled query of the block encoding of the dipole operator. The generator builds it at both ends of the model's range, D = 100 and D = 600. The counts are read off the gate list by code and set next to the line items of the chapter model, `estimates/ch03_mu2e_0nubb.py`.

Status 2026-12-19. Built by one author, then reviewed in a second pass by a reviewer who did not write `build.py` (`independent_check.py`). Verdict of the review, 2026-12-18: sound with caveats. Its should-fix findings inside this directory are resolved (section 4, "The second review"). On 2026-12-19 the chapter model was changed by a ruling of the chapter's author, after this circuit. `count.py`, `counts.json`, section 6 of this README, the tests that hold model values, and the list of README numbers in the reviewer's checker were rewritten for the new model by the author of the model change. `build.py`, the QASM files and the two verification runs did not change. No circuit count changed. On 2026-12-20 a second ruling (H. Lamm, R1) priced every AND at 4 T with its measured uncompute at 0 T (arXiv:1709.06648), in place of 7 T per Toffoli. `count.py` now takes `toffoli_t(n, "and")`. Gate counts and depths did not change. The T totals below are at 4 T. The 7-T values are in the history of section 6.

Headline: the Hadamard-test shot, without PREPARE† and with measured AND erasure, needs 6.74e3 T at D = 100 and 5.12e4 T at D = 600. The model has 6.95e3 and 5.14e4. The ratios are 0.971 and 0.996. Every Toffoli line item is equal. What remains is 12 rotation angles of PREPARE that vanish for the dipole and that the model keeps. At 7 T per Toffoli the shot was 1.15e4 and 8.93e4 T against the model's 1.17e4 and 8.95e4, and before the ruling of 2026-12-19 the model had 1.70e4 and 1.005e5 T. The exported files keep the PREPARE pair, the unit that amplitude estimation repeats: 7.06e3 and 5.15e4 T, 0.945 and 0.992 of the model's shot with the pair. With every AND erased by a second Toffoli, the rule of the Ch. 2, 4, 5 and 7 circuit directories, the shot without PREPARE† needs 1.30e4 and 1.02e5 T. Section 6 has the line items.

## 1. Files

| file | content |
|---|---|
| `build.py` | the generator. `benchmark_circuit(D, variant)`, `build_shot(instance, variant)` for any instance, the primitives, the walkers `count_gates`, `count_by_block`, `weighted_depth`, and `to_qasm`. `unprepare=False` builds the shot without PREPARE†. Run as a script it writes the six QASM files. |
| `ci_data.py`, `he4_ci_b10_top600.json` | the classical input of the load: the 600 largest configurations of the stand-in 4He ground state and their amplitudes. `ci_data.py` regenerates the file by running the study script `applications/ch03_mu2e_0nubb/gaps/he4D.py` unchanged. |
| `count.py`, `counts.json` | walked counts per block and in total, for the exported files and for the shot without PREPARE†. The model's line items since the ruling of 2026-12-19, ratios, and the comparison with the model of before the ruling. |
| `test_circuit.py` | pytest checks against numpy references (section 4). |
| `verify_independent.py`, `verification.json` | a second checker by the builder that imports nothing from `build.py` or `estimates/`. It reads the QASM text with its own parser and runs the whole file as a sparse statevector. `verification.json` is its record for the four files. |
| `independent_check.py`, `independent_check.json` | the reviewer's checker and its record. It imports nothing from `build.py`, `count.py`, `test_circuit.py` or `verify_independent.py`. It has its own parser, count and depth walkers, sparse statevector and references, and it recomputes the numbers of this README from the text and the model's functions. Its list of README numbers was rewritten on 2026-12-19 (section 4). |
| `mutations/` | the scripts and the record (`mutations.json`) of the reviewer's single-fault mutants of `build.py` and `count.py` (`independent_check.json`, `mutation_testing`). |
| `he4_dipole_D100_measured.qasm` | OpenQASM 3, D = 100, 91 qubits, 0.27 MB. |
| `he4_dipole_D600_measured.qasm` | OpenQASM 3, D = 600, 106 qubits, 1.96 MB. |
| `he4_dipole_D100_toffoli.qasm`, `he4_dipole_D600_toffoli.qasm` | the same two shots with no mid-circuit measurement, 0.19 and 1.37 MB. |
| `he4_dipole_D600_measured_noprepdag.qasm`, `he4_dipole_D600_toffoli_noprepdag.qasm` | the D = 600 shot without PREPARE† in both variants, the model's Hadamard-test shot since the ruling of 2026-12-19 (counts.json, `without_prepare_dagger`), 1.95 and 1.37 MB. Each is the file above with the block `insertion.unprepare` removed. |

All six files are whole shots. None is a repeated unit.

Run from the repository root:

```
python circuits/ch03_he4_dipole_hadamard/build.py                  # the four QASM files
python circuits/ch03_he4_dipole_hadamard/count.py                  # counts.json and the tables
python -m pytest circuits/ch03_he4_dipole_hadamard/test_circuit.py -q -p no:cacheprovider
python circuits/ch03_he4_dipole_hadamard/verify_independent.py --write    # all four files, verification.json
python circuits/ch03_he4_dipole_hadamard/independent_check.py --all        # the reviewer's checker
```

The tests take 4 to 6 minutes on one machine with 2 threads and peak at 1.3 GB, in the D = 600 run. The largest dense statevector has 21 qubits. `verify_independent.py` on all four files took about 13 minutes on a 32-core workstation with 2 threads and peaked at 1.4 GB, on the D = 600 `measured` file. `independent_check.py` with `--count --blocks --run --ci` took 7 minutes there with one thread and peaked at 1.4 GB.

## 2. How the circuit maps to the chapter

- Operator: the proton charge monopole O = Σ_i ½(1 + τ3,i) j0(q r_i) at q = m_μ, with the oscillator length fit to the 4He charge radius. The 40 x 40 one-body matrix comes from the model (`he4_dipole_one_body`). Its Jordan-Wigner form is the identity plus 24 strings: 20 single Z and the two X Z..Z X, Y Z..Z Y pairs that couple 0s to 1s. The identity coefficient c_0 = 7.5991 is subtracted and the encoded operator has λ' = 7.7910.
- State: the model fixes only the number of configurations D. The circuit needs the configurations and amplitudes. They are the D largest of the chapter's stand-in ground state (Minnesota potential plus a Lawson term, β = 10), renormalized. The first 100 hold a weight of 0.99896 and the first 600 hold 0.9999973.
- Mode order: p = 4 x orbital + 2 x isospin + spin, the model's order. A configuration is the basis state with its four mode qubits set, with the sign convention of the study script.
- Output: the test qubit has ⟨Z⟩ = (⟨Ψ|O|Ψ⟩ − c_0)/λ'. The circuits give −0.749338 at D = 100 and −0.749372 at D = 600, which is ⟨O⟩ = 1.76104 and 1.76078. The untruncated stand-in state has 1.76083.
- Registers: `sys` (40), `enum` (⌈log2 D⌉ = 7 or 10), `pool` (workspace, 25 or 37), `fou` (13, the phase-gradient state), `test` (1), `addr` (5). `enum[0]` and `addr[0]` are the most significant index bits. `fou[j]` carries weight 2^j.
- Angle register: b = 13 bits, the model's rule 2πL/2^b ≤ 0.01.

Gate set: Clifford (x, z, s, sdg, h, cx, cz, cy), t and tdg, ccx, rz with an angle that is not a multiple of π/4, and measurement. The `measured` files erase each AND with three statements, `h t; m = measure t; if (m) { cz a, b; x t; }`. The `toffoli` files erase it with a second ccx and measure only the test qubit. The exports carry comment lines `// block <label>` at block boundaries.

## 3. The blocks

| block | action | construction | Toffolis, `measured` variant |
|---|---|---|---|
| `fourier_state` | the b-qubit phase-gradient state | b Hadamards and b phases, of which Z, S† and T† are exact | 0 (10 rz, 1 T) |
| `load.s1.level*.lookup`, `.unlookup` | write and erase the b-bit angle of the level's rotation, addressed by the index bits already prepared | unary iteration without a control, arXiv:1805.03662 | n − 2 per lookup over n prefixes |
| `load.s1.level*.rotate` | \|0⟩ → cos α\|0⟩ + sin α\|1⟩ on the next index bit, α = 2πx/2^b | addition of the angle into the phase-gradient state, arXiv:1812.00954. The subtraction on the \|1⟩ branch is the same adder between two layers of CNOTs onto the Fourier register. Adder of arXiv:1709.06648 | b − 1 = 12 |
| `load.s2.lookup` | \|i⟩ → \|ν_i⟩\|i⟩ with the sign of α_i | unary iteration over D items, a Z on the item's flag for a negative amplitude | D − 2 |
| `load.s34.identifier`, `load.s6.unidentifier` | compute and erase the identifier b_i = U ν_i, 2L − 1 bits | CNOTs. U from a greedy search that realizes Lemma III.1 of arXiv:2310.18410 | 0 |
| `load.s5.erase` | \|i⟩ → \|0⟩ conditioned on b_i | one (2L − 1)-controlled flip per index, as a ladder of 2L − 2 ANDs | (D − 1)(2L − 2) |
| `insertion.prepare`, `.unprepare` | Σ_j √(\|c_j\|/λ') \|j⟩ on the address, and the inverse | rotation tree, each level a uniformly controlled R_y in Gray-code order | 0 (19 rz each) |
| `insertion.select` | sign_j P_j on the modes when the test qubit is 1 and the address is j | unary iteration controlled on the test qubit, controlled Paulis | Γ − 1 = 23 |
| `test.h_in`, `test.readout` | H, and H with the measurement | | 0 |

The load is steps 1 to 6 of the algorithm of arXiv:2310.18410. In the `toffoli` variant every Toffoli count in the last column doubles.

## 4. What was verified

Reference objects are computed with numpy from the definitions and use none of the gate constructions: integer addition, the phase-gradient state, cos and sin of the b-bit angles, the amplitudes of the rotation tree with rounded angles, the one-body operator on Fock space from occupation lists with fermionic signs, and ⟨O⟩ by the Slater-Condon rules. The second checker also builds the dipole matrix itself, from closed-form oscillator integrals, and agrees with the model's quadrature to 1e-10. Tolerance 1e-9 on every amplitude after removing one global phase.

| check | size | reference | observed max error |
|---|---|---|---|
| each of the four exported files, whole, from the QASM text (`verify_independent.py`) | 91 qubits (D = 100) and 106 qubits (D = 600), all registers, sparse statevector with up to 9.8e6 basis states | after step 1 the index amplitudes of the rounded tree. After step 2 the state Σ a_i \|ν_i⟩\|i⟩. After step 6 the loaded state with every other qubit in \|0⟩ and the Fourier register in its initial state. At the end ⟨Z⟩ of the test qubit | 1.7e-14 and 1.4e-14 (`measured`), 4.7e-13 and 3.4e-13 (`toffoli`). Norm outside the reference states 0 |
| the mid-circuit measurements in those runs | 1,571 per shot at D = 100 and 12,691 at D = 600. Four runs per file: two random outcome records, all outcomes 0, all outcomes 1 | each outcome has probability 1/2, and the final state does not depend on the record | 2e-15 on the probabilities |
| PREPARE of the exported files | 5 qubits, dense unitary | first column √(\|c_j\|/λ'), and PREPARE† PREPARE = 1 | 2.5e-16, 9e-15 |
| SELECT of the exported files | 40 modes + 5 address + 1 test + workspace, all 24 address values and both test values, by tracking the Pauli operator applied to the modes | the signed string of the address when the test qubit is 1, the identity when it is 0. Address, test and workspace restored | exact |
| gate recount of the exported files | text | equal to the walked counts | exact |
| adder | 1 to 5 bits on all inputs, 13 bits on 40,006 input pairs, 3 bits as a statevector with measured erasure | integer addition | exact, below 1e-9 |
| rotation with the phase gradient | b = 5, 15 qubits, every grid angle from 0 to π/2. Two angles in superposition at b = 4 | cos and sin of the angle, no branch-dependent phase | below 1e-9 |
| unary iteration | 1 to 11 items, with and without a control, every address | one flag per item | exact |
| uniformly controlled R_y | 0 to 4 controls, full unitary | block-diagonal rotation | below 1e-9 |
| block encoding | 4 modes, 11 to 13 qubits, three random operators | (O − c_0)/λ' with the control on, the identity with it off | below 1e-9 |
| the load alone, random instances | 14 to 18 qubits, one dense statevector over all registers | loaded state, Fourier state, zeros elsewhere | below 1e-9 |
| the whole shot, random instances | 18 to 21 qubits, one dense statevector | ⟨Z⟩ of the test qubit | below 1e-9 |
| the whole shot, random instances with 20 to 64 configurations | 44 to 54 qubits, from the QASM text. One has 16 modes and 9 identifier bits | the same checkpoints as the benchmark files | below 1e-9 |
| identifier map | both benchmark instances and six random sets | all identifiers distinct, at most 2L − 1 bits | exact |
| LCU strings | 24 strings | the model's `he4_dipole` strings, coefficients, c_0 and λ' | 1e-14 |
| the D = 600 `toffoli` file, whole, inside pytest | 106 qubits, 4.9e6 basis states | the same checkpoints | 6e-15 |
| steps 2 to 6 of the four benchmark circuits as a reversible classical map with signs | every index value, 100 and 600, all registers | from the data file: the modes hold ν_i, index, identifier and workspace are 0, the sign is that of α_i | exact |
| step 1 angle lookups of the four benchmark circuits | every prefix of every level, 7 and 10 levels | the rounded angle integer from the definition. The second lookup clears the register | exact |
| the shot without PREPARE† | 18 and 21 qubits dense, and the 91-qubit text with the block removed | the same ⟨Z⟩ | below 1e-9, and 1e-12 against the full file |
| T totals, c_T and T-depth of the four files | | literal values, by the `common.py` functions, by the rule written out, and by the reviewer's walkers. One depth example worked by hand | 0.05 T |
| files on disk, `counts.json` | | equal to a fresh export and a fresh count. Floats are compared to 1e-9 relative | exact |
| QASM | small instance, both variants | loads with `qiskit.qasm3.loads` with the same gate counts | exact |

How the 91 and 106 qubit runs stay small: the state has few nonzero amplitudes in the computational basis except on the Fourier register. When a block does not touch that register, the checker tests that the state is a product with it, sets the factor aside, and restores it unchanged before the next block that does. The largest residual of these factorizations is 2e-13. Since the Fourier register is a uniform superposition, each addition is run on all 2^13 values of that register for every angle that occurs.

Tests that fail for a wrong circuit: eleven single-gate faults in a 32-qubit random instance (a dropped Toffoli in step 5 and in SELECT, a negated rotation in PREPARE and in the Fourier state, a retargeted configuration CNOT, a dropped sign, S for S† in the rotation, a dropped X in a lookup, a dropped identifier CNOT, X for Y in a string, a dropped CNOT in the adder), and three single-line faults in the 91-qubit text (a dropped Toffoli in step 5, one wrong angle bit, one wrong configuration bit). Each fails the whole-circuit check. A missing classically controlled CZ fails only when that outcome is 1, which is why the record has a run with all outcomes 1.

Result of the last run, 2026-12-19: 123 passed in 194 s. The run of 2026-12-18, before the test of the model values was added: 122 passed in 357 s, and on a second machine with other numpy and scipy versions and no qiskit 120 passed, 2 deselected. `verification.json` is from the run of `verify_independent.py --write` on the four files in this directory.

### The second review

`independent_check.py` repeats the checks by its own route. Its record is `independent_check.json`.

| check of the review | size | observed |
|---|---|---|
| recount of the four files, T totals, c_T and T-depth | text | 0 of 164 items differ from `counts.json` |
| each file whole, checkpoints after every level of step 1, after steps 2, 5 and 6, on both branches of the test, and at the readout | 91 and 106 qubits | 2.9e-13. Workspace and Fourier register restored |
| mid-circuit measurements, four outcome records per `measured` file | 1,571 and 12,691 | probability 1/2 to 7e-16, result independent of the record |
| each 13-bit addition with its CNOT layers | all 2^27 inputs | exact |
| PREPARE with its inverse, SELECT, and the encoded operator against (O − c_0)/λ' | 5 qubits dense, 32 address values times both test values, the Pauli basis and 400 and 900 Fock states | 9e-15, exact, 4e-16 and 7e-15 |
| the configuration file against a fresh run of the study script | 600 amplitudes | 4e-16, and they are the 600 largest |
| the numbers of this README as of 2026-12-18 | 139 | 138 agree. See below |
| qiskit's OpenQASM 3 importer on the four files | whole | the same counts |

The review ran 29 single-fault mutants of `build.py` and `count.py` against this test suite, with the exports and `counts.json` regenerated from the mutated code. 23 failed a test and six passed. Tests were added, the six mutants were rebuilt and rerun, and each now fails:

| mutant that passed | tests that now fail |
|---|---|
| sign Z of configuration 455 dropped (D = 600 only) | `test_benchmark_d600_whole_file_toffoli`, `test_load_steps_2_to_6_every_index_full_size` |
| index erasure flips only the first 7 index bits (D = 600 only) | the same two |
| one wrong angle bit at level 9 (D = 600 only) | `test_benchmark_d600_whole_file_toffoli`, `test_step1_angle_lookups_full_size` |
| min for max in `weighted_depth` | `test_weighted_depth_hand_example`, `test_t_totals_c_t_and_depths_are_pinned`, `test_reviewer_recount_equals_counts_json` |
| 7 T per Toffoli in `count.py` (the fault since the ruling of 2026-12-20; the mutant of 2026-12-18 was 4 T, then the fault) | `test_t_totals_c_t_and_depths_are_pinned`, `test_reviewer_recount_equals_counts_json` |
| c_T from N_rot + 1 in `count.py` | the same two |

The three D = 600 faults are also injected into the gate list inside pytest (`test_d600_load_faults_are_caught`, `test_d600_angle_bit_fault_is_caught`).

The other findings of the review:

- PREPARE† does not affect the measured quantity (section 6, "What the ruling resolved", item 2). A fault in `insertion.unprepare` thus cannot move ⟨Z⟩. It is caught by the block tests and by the PREPARE† PREPARE = 1 check of the whole-file runs, not by ⟨Z⟩.
- `test_counts_json_is_current` compared floats exactly and failed on a second machine in the ninth digit of `load_infidelity_from_angle_rounding`. It now compares floats to 1e-9 relative and passes there.
- The README of 2026-12-18 said "less than 2%" for steps 2 and 5, where step 2 at D = 100 was 98 against 100 in the model of that date. That was the one of 139 numbers that differed. The model now counts D − 2 and (D − 1)(2L − 2), and the two sides are equal. The row that tested the old sentence is no longer in the checker.

`independent_check.json` is the reviewer's record. After the fixes of 2026-12-18 the checker was rerun with `--count --blocks --run --ci` on a 32-core workstation and with `--count --qiskit --ci` on the build machine. The results equal the record.

On 2026-12-19 the list of README numbers in the checker was rewritten for the new model and the new section 6, by the author of the model change and not by the reviewer. The count of each file without the block `insertion.unprepare` was added, with the reviewer's parser and walkers. The sections `recount` and `model_and_readme` of the record were then refreshed with `--count --write`: 0 of 164 recount items differ and 288 of 288 README numbers agree. The other sections of the record are of 2026-12-18. In its section `prepare_dagger_redundancy` the entries `model_rotations_in_prepare_dagger` = 127 and `model_t_in_prepare_dagger` = 2,237 are the Γ = 128 bound of the model before the ruling.

## 5. What was not verified

- Rotation synthesis. The 48 rz gates of the exported files stay symbolic and c_T is the fit `common.t_per_rotation`. The synthesis error was not simulated.
- 14 of the 48 rz lie within eps_rot = 0.0144 of a multiple of π/4 in operator norm, which is half the angle difference: the 6 smallest rotations of the Fourier state (angles up to 0.0245) and 8 in the PREPARE pair. They are counted as arbitrary rotations, 227 T in all, which is 3.2% of the D = 100 shot and 0.44% at D = 600 (1.9% and 0.25% at 7 T per Toffoli).
- The executed shot, without PREPARE†, has 29 rz and eps_rot = 0.0186. 12 of the 29 lie within it of a multiple of π/4: the same 6 of the Fourier state and 6 in PREPARE (`without_prepare_dagger.circuit.*.n_rot_within_eps_rot_of_quarter_pi` in `counts.json`). This is the 12 in the paper's circuit-check sentence. It is a different quantity from the 12 PREPARE angles that vanish (item 1 of the differences from the model, below).
- Limits of the second review. Its checker takes the register conventions from this README (`enum[0]` most significant, `sys[p]` = mode p). Its mutants ran without qiskit, so the two qiskit tests were deselected. Its checker was run on 17 of the 29 mutants.
- The D = 600 `measured` file is not run whole inside pytest. The two checkers run it, with four outcome records each.
- The exported files were run on the one input state they are built for. The action of the load on other inputs, and of SELECT on the 8 unused address values, is not specified and not checked.
- The stand-in ground state is not the chiral one. A different state changes the angles and the configuration list, and the counts only through D.
- Other angle widths. At b = 13 the rounding moves ⟨O⟩ by 5e-5, and the fidelity of the loaded state to the target amplitudes is 1 − 4.0e-7 at D = 100 and 1 − 6.7e-7 at D = 600. No other b was run.
- Shots, estimator statistics and wall times of the model.
- Amplitude estimation. No such circuit was built, and the model's amplitude-estimation figures have no counterpart here.
- Layout, routing, a lattice-surgery schedule, factories and logical noise. The T-depth is a longest path on the circuit's own qubits.
- Minimality. The counts are upper bounds for these constructions.

## 6. Counts

From `python circuits/ch03_he4_dipole_hadamard/count.py` (`counts.json`). Convention from `estimates/common.py`: 4 T per AND with measured uncompute at 0 T (ruling 2026-12-20, `toffoli_t(n, "and")`. It was 7 T per Toffoli), rotations at c_T = `t_per_rotation(eps_rot_for(N_rot))` with eps_syn = 1e-2 per shot and N_rot from the circuit. Counts are per shot, serial, on one machine.

The model changed on 2026-12-19, after this circuit (ruling 2026-12-19, see "What the ruling resolved" below). Model values are from `model(Assumptions(), "2028")` and from the model's function `hadamard_shot_2028`, which returns the shot under the line-item names of `count.py`. The model's Hadamard-test shot has the dipole's 24 strings, no PREPARE†, the load counted as it is built here, and measured AND erasure. The circuit set beside it is the shot without PREPARE†, walked from `build_shot(..., unprepare=False)` (`counts.json`, section `without_prepare_dagger`). Its text is the exported file with the block `insertion.unprepare` deleted. At D = 600 that text is exported in both variants as `he4_dipole_D600_measured_noprepdag.qasm` and `he4_dipole_D600_toffoli_noprepdag.qasm` (section 1). They were recounted and compared with the generator, and were not run whole as a statevector.

The Hadamard-test shot, `measured` variant, without PREPARE†:

| item | D = 100, circuit | model | D = 600, circuit | model |
|---|---|---|---|---|
| logical qubits | 91 | 91 | 106 | 106 |
| N_Toffoli | 1,571 | 1,571 | 12,691 | 12,691 |
| N_rot | 29 | 41 | 29 | 41 |
| N_T fixed | 1 | 1 | 1 | 1 |
| c_T | 15.81 | 16.10 | 15.81 | 16.10 |
| T total | 6,744 | 6,945 | 51,224 | 51,425 |
| circuit / model | 0.971 | | 0.996 | |
| mid-circuit measurements | 1,571 | 1,571 | 12,691 | 12,691 |
| T-depth | 1,579 | 795 (AND tree, the model's headline), 1,587 (ladder), 2,086 (serial) | 12,666 | 4,920, 12,707, 13,206 |

Line items (Toffolis unless marked):

| line item | D = 100, circuit | model | D = 600, circuit | model |
|---|---|---|---|---|
| Fourier state | 10 rz + 1 T | 10 rz + 1 T | 10 rz + 1 T | 10 rz + 1 T |
| step 1, angle lookups | 178 | 178 | 1,168 | 1,168 |
| step 1, additions | 84 | 84 | 120 | 120 |
| step 2, configuration lookup | 98 | 98 | 598 | 598 |
| steps 3, 4, 6, identifier | 0 | 0 | 0 | 0 |
| step 5, index erasure | 1,188 | 1,188 | 10,782 | 10,782 |
| PREPARE | 19 rz | 31 rz | 19 rz | 31 rz |
| SELECT | 23 | 23 | 23 | 23 |

Every Toffoli line item is equal. The model is higher by 201.5 T at both sizes, all of it rotations: 29 at c_T = 15.81 against 41 at 16.10. At D = 600 step 5 is 43,128 T, 84% of the shot. The D = 600 shot is 0.512 of the 1e5 reference count in the circuit and 0.514 in the model (0.893 and 0.895 at 7 T).

The exported files keep the PREPARE pair. That is the block encoding as a unit, which amplitude estimation repeats, and the model's amplitude-estimation count (`mlae_2028`) keeps the pair in every application. The model's shot with the pair is `hadamard_shot_2028(..., unprepare=True)`, held as the intermediate `block_encoding_shot`. No amplitude-estimation circuit was built.

| item | D = 100, exported file | model with the pair | D = 600, exported file | model with the pair |
|---|---|---|---|---|
| N_rot | 48 | 72 | 48 | 72 |
| PREPARE and PREPARE† | 38 rz | 62 rz | 38 rz | 62 rz |
| c_T | 16.23 | 16.57 | 16.23 | 16.57 |
| T total | 7,064 | 7,478 | 51,544 | 51,958 |
| file / model | 0.945 | | 0.992 | |
| T-depth | 1,823 | 1,061 (AND tree), 1,853 (ladder) | 12,910 | 5,186, 12,973 |

In the circuit PREPARE† is 19 of the 48 rz and 320.5 T, 4.5% of the exported file at D = 100 and 0.62% at D = 600. In the model it is 31 rotations and 532.8 T between its two shots, 7.1% and 1.03% of the shot with the pair.

Variants. "T / model" divides by the model's shot of the same convention. "T / headline" divides by the model's Hadamard-test shot, 6,945 and 51,425 T.

| variant | D | logical qubits | Toffoli | rz | T total | T / model | T / headline | T-depth |
|---|---|---|---|---|---|---|---|---|
| `measured`, no PREPARE† | 100 | 91 | 1,571 | 29 | 6,744 | 0.971 | 0.971 | 1,579 |
| `measured`, no PREPARE† | 600 | 106 | 12,691 | 29 | 51,224 | 0.996 | 0.996 | 12,666 |
| `toffoli`, no PREPARE† | 100 | 91 | 3,142 | 29 | 13,028 | 0.985 | 1.876 | 3,111 |
| `toffoli`, no PREPARE† | 600 | 106 | 25,382 | 29 | 101,988 | 0.998 | 1.983 | 25,321 |
| `measured`, exported | 100 | 91 | 1,571 | 48 | 7,064 | 0.945 | 1.017 | 1,823 |
| `measured`, exported | 600 | 106 | 12,691 | 48 | 51,544 | 0.992 | 1.002 | 12,910 |
| `toffoli`, exported | 100 | 91 | 3,142 | 48 | 13,348 | 0.970 | 1.922 | 3,355 |
| `toffoli`, exported | 600 | 106 | 25,382 | 48 | 102,308 | 0.996 | 1.989 | 25,565 |

The model's shots of the four conventions, at D = 100 and D = 600: 6,945 and 51,425 T (the headline), 13,229 and 102,189 T (every AND erased by a second Toffoli, the intermediate `hard_ops_toffoli_erasure`), 7,478 and 51,958 T (with the pair, `hard_ops_block_encoding`), 13,762 and 102,722 T (with the pair and Toffoli erasure). At 7 T per Toffoli they were 11,658 and 89,498, 22,655 and 178,335, 12,191 and 90,031, 23,188 and 178,868 T.

Largest D under the 1e5 reference count, from the closed form of the Toffoli count (`build.toffoli_closed_form`, equal to the walked count at both sizes and at 12 other D in the tests):

| | `measured` | `toffoli` |
|---|---|---|
| circuit without PREPARE† | 1,077 | 588 |
| circuit as exported | 1,073 | 586 |
| model | 1,075 | 586 |

The model with the pair has 1,069. At 7 T per Toffoli these were 672, 369, 670, 368, 671, 368 and 667. Before the ruling of 2026-12-19 the model had 596. No circuit was built above D = 600.

### What the ruling of 2026-12-19 resolved

When this circuit was built the model counted a bound of 128 strings on the insertion with the PREPARE pair, and the source's bounds on the load. The exported files against that model, both at 7 T per Toffoli as then (the T values in this subsection are at 7 T):

| | D = 100 | D = 600 |
|---|---|---|
| model before the ruling, T | 17,020 | 100,516 |
| exported file / that model | 0.692 | 0.892 |
| the same functions called at Γ = 24, T | 12,827 | 96,323 |
| exported file / that value | 0.918 | 0.930 |

The ruling of the chapter's author changed the model in these items. The model holds the old values as named intermediates (`superseded_2026_12_19`, `ruling_2026_12_19_steps`) and `counts.json` holds the old comparison (`before_ruling_2026_12_19`).

1. **Insertion, Γ.** The model counted a Γ = 128 bound: 254 rotations and 127 Toffolis, 5,363 T. No 128-string operator is defined. The bound covers one-body proxies of the other five responses of the chapter, which have at most 52 strings and are not built here. It now counts the dipole's 24 strings on 5 address qubits with its generic functions, 23 Toffolis. The bound stays in the model as a record. After this step the model has 12,827 and 96,323 T and the largest D is 627.
2. **PREPARE†.** The block acts on the address register after the controlled SELECT, and only the test qubit is measured. Thus ⟨Z⟩ does not depend on it and the plain Hadamard-test shot does not need it. Found by the second review. The model's Hadamard-test shot no longer counts it. After this step the model has 12,295 and 95,791 T and the largest D is 631. The model's amplitude-estimation count keeps the pair.
3. **Step 1 lookups.** The model took the source's bound 2^(L+1), 256 and 2,048. It now counts unary iteration over the prefixes that hold an index below D, 178 and 1,168. A level with n such prefixes needs n − 2 ANDs per lookup without a control, and D < 2^L leaves the upper subtrees empty.
4. **Steps 2 and 5.** The model took D and D(2L − 2): 100 and 1,200 at D = 100, 600 and 10,800 at D = 600. It now counts D − 2 and (D − 1)(2L − 2), since index 0 needs no erasure: 98 and 1,188, 598 and 10,782. After items 3 and 4 the model has 11,658 and 89,498 T and the largest D is 671.
5. **AND erasure.** Erasure by a mid-circuit measurement with feed-forward is now the chapter's stated convention: one measurement per Toffoli. A Toffoli stayed at 7 T until the ruling of 2026-12-20, which prices the AND at 4 T. The model records the count with every AND erased by a second Toffoli as an intermediate, 22,655 and 178,335 T with a largest D of 368. The `toffoli` variant without PREPARE† is 0.991 and 0.999 of it. With that rule the D = 600 shot is 1.78 times the 1e5 reference count in the circuit and in the model.
6. **T-depth.** The model's headline stays the AND-tree depth. It now states that the tree was not built, and it records the depth of the ladder built here and the shot time that depth gives (item 4 of the next list).
7. **Angle addition.** The docstring of `load_angle_cost` put the subtraction CNOTs on the angle register. They go onto the Fourier register (section 7, item 3). Corrected.

A model test, `test_ruling_1219_model_equals_the_circuit_counts` in `estimates/tests/test_ch03_mu2e_0nubb.py`, holds the model's Toffoli line items equal to `counts.json` at D = 100 and D = 600.

### What remains

1. **PREPARE rotations.** 19 against 31. In the string order used here (Z strings by mode, then the 0s-1s pairs), 12 of the 31 Gray-code angles of the tree vanish, because the coefficients repeat over spin and m. The count depends on the order of the strings and on the angles given to prefixes of zero weight, which are set to zero here. It was not minimized. The ruling keeps the generic 31 in the model. In T, PREPARE is 300.5 against 499.1 and the insertion is 392 against 591 (461 against 660 at 7 T).
2. **c_T.** 15.81 against 16.10, a consequence of 29 rotations in place of 41. Items 1 and 2 are the whole difference in T.
3. **Logical qubits.** 91 and 106 allocated. Since card R4-ch03-N08-F, 2026-12-22, the model's register is these two counts. Before it the model had 120 to 170, which is 40 plus a stated allowance of 80 to 130, and the ruling of 2026-12-19 did not change that band. The model's own stage count is 88 at D = 600, its formula gives 85 at D = 100, and its insertion stage is 51. The circuit keeps the Fourier register through the shot and gives the test and address qubits their own registers. A layout that resets the 13 Fourier qubits after step 1 and puts test and address on cleared workspace needs 85 and 88. It was not built. Neither side includes a synthesis ancilla. Since the ruling of 2026-12-20 the model's peak is the circuit's 91 and 106 (`circuit_logical_qubits`), and the 85 and 88 are its record of a superseded layout.
4. **T-depth.** The circuit's longest path is 1,579 layers at D = 100 and 12,666 at D = 600, of which 1,563 and 12,650 are Toffoli layers. That is 1.99 and 2.57 times the model's headline and 0.995 and 0.997 of the model's ladder formula. The model's headline takes each (2L − 1)-controlled flip as an AND tree of depth ⌈log2(2L − 1)⌉. The circuit uses the ladder of the source's count on one shared workspace. Thus N_T/D_T is 4.3 and 4.0 in the circuit, below the ten-factory baseline, where the model has 8.7 and 10.5 (7.3, 7.1, 14.7 and 18.2 at 7 T). Under the model's wall-time rule without the measurement layers the circuit's depth sets the shot time, 0.0159 s and 0.1268 s. The model's T supply alone gives 0.0070 s and 0.0515 s (0.0118 s and 0.0896 s at 7 T). The model holds both pairs (`t_shot_s`, `t_shot_built_ladder_s`) and the built depth (`t_depth_built_ladder`). Since the ruling of 2026-12-20 each measured AND erasure is one more layer at one reaction time. The walk with that weight (`reaction_depth` in `counts.json`, `build.weighted_depth(..., w_measure=1.0)`) gives 3,111 and 25,321 without PREPARE-dagger, equal to the T-depth of the `toffoli` variant, so measured erasure saves T but not depth. The model's walls use this reaction depth: 0.0312 s and 0.2533 s per shot on the built ladder, 0.0158 s and 0.0983 s on its AND-tree headline.
5. **Largest D that fits.** 1,077 against 1,075 with measured erasure, from items 1 and 2 (672 against 671 at 7 T).

Taken together: with measured AND erasure and without PREPARE† the circuit is 0.971 and 0.996 of the model in T (0.983 and 0.998 at 7 T), with every Toffoli line item equal. The circuit was not adjusted toward the model at any point. The model was changed toward the circuit by the ruling, and the QASM files are those of 2026-12-18.

## 7. Choices the circuit forced

1. **Γ.** The dipole's 24 strings, 5 address qubits. The other five response categories and a 128-string operator are not built.
2. **The state.** The stand-in ground state at β = 10, truncated to the D largest configurations and renormalized, indexed in order of decreasing |amplitude|. Both cuts fall inside groups of configurations with equal |amplitude|: 16 tied at positions 91 to 106, of which 10 are kept at D = 100, and 24 tied at positions 590 to 613, of which 11 are kept at D = 600. Rounding in the sort decides which members are kept. Thus the loaded state is not unique, and a data file regenerated on another machine can give different QASM text. The counts do not change.
3. **Subtraction in the rotation.** The CNOTs from the rotated qubit go onto the Fourier register, which gives the exact subtraction y − x. Putting them on the angle register adds −x − 1, a grid without zero, and the empty subtrees of a D that is not a power of two would then receive amplitude.
4. **Signs.** A Z on the unary flag in step 2. The rotation tree prepares |α_i|.
5. **Identifier map.** A greedy quotient search, low-weight vectors first. It is not the inductive algorithm of the source's proof. It gives the source's 2L − 1 bits, 13 at D = 100 and 19 at D = 600. Of these, 9 and 13 are single mode qubits and the rest are parities of 2 to 7 modes.
6. **Multi-controlled flips.** A ladder on 2L − 2 workspace qubits, compute and erase for each index. Consecutive indices share no ANDs.
7. **Erasure of the angle lookup.** A second lookup, as in the source's 2^(L+1).
8. **Workspace.** One pool: the angle register and adder carries in step 1 (25 qubits, the lookup ANDs sit on idle carries), the identifier and ladder in steps 2 to 6 (4L − 3), the SELECT ANDs in the insertion.
9. **PREPARE.** Uncontrolled. Only SELECT carries the control. The exported files have its inverse, as the model stated when they were built. The Hadamard-test shot does not need the inverse, and since the ruling the model does not count it there (section 6).

## 8. Caveats

- gridsynth, Qualtran and pyLIQTR are not installed and were not used.
- The `measured` files need mid-circuit measurement and classical feed-forward. qiskit loads them as `if_else` operations. The circuit directories of Chs. 2, 4, 5 and 7 do not use this erasure, and the D = 600 shot is under the 1e5 reference count only with it. Since the ruling of 2026-12-19 it is the stated convention of Chapter 3.
- All counts are for one machine, serial, one shot.
