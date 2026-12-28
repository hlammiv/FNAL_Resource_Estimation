# Ch. 4 2028 benchmark as an explicit circuit: log det W, free staggered, V = 4^4

This directory holds a gate-level circuit for the 2028 benchmark of Chapter 4 (hybrid lattice QCD), with tests against the exact matrix and counts obtained by walking the circuit. The model it is compared with is `estimates/ch04_hybrid_lqcd.py` (`_model_2028`). Nothing outside this directory was changed.

## 1. What the circuit is

One shot of the benchmark, 18 qubits, built by `build.benchmark_circuit(variant)`:

1. **Block encoding** `U = D_s O_c O_A D_s` of `W/s` (arXiv:2407.13080 Sec. II.2, Figs. 1-3), with `W = M^dag M` the free staggered operator on a periodic 4^4 lattice, `m0 = 0.4`, `K = 1`, `s = 4.32`.
   - `D_s`: Hadamards on the 4-qubit column register.
   - `O_c` (shift oracle): controlled shifts by two sites on the coordinate registers, as Toffoli ladders with clean ancillas.
   - `O_A` (entry oracle): y-rotations on the flag qubit controlled on the top column bit, written as `rz` between Cliffords plus CNOTs.
2. **QET** of degree `d = 84`: 84 queries alternating `U` and `U^dag`, and after each query a projector-controlled phase `exp(i phi (2 Pi - 1))`, `Pi` the projector on flag and column register all zero. The AND of those 5 qubits is written onto the signal qubit by 4 Toffolis on 3 workspace qubits, the phase is an `rz` on the signal qubit, and 4 more Toffolis undo the AND.
3. **Hadamard test**: only the phases are controlled on the Hadamard-test ancilla (2 `rz` and 2 CNOT each). With the phases off the queries cancel in pairs, so no query needs a control. `<Z>` on the ancilla is `<n| f(W/s) |n>` for the site basis state `|n>` of the shot, with `f` the degree-84 polynomial.

The polynomial is the one the model assumes: the LP-minimal even polynomial for `log|x|/log(s/lambda_min) + 1/2` on `[lambda_min/s, 1]`, computed here by the repository's own script `estimates/apply_log/ch04_roundB_lp_degree.py` (`min_err`, loaded read-only). Its 84 phases are solved in `qsp.py` and stored in `polynomial_d84.json`.

Gate set of every circuit: `h, x, s, sdg, cx, ccx, rz`. Every arbitrary rotation is an explicit `rz` with its angle. No rotation in the benchmark is a multiple of pi/4, so `N_T_fixed = 0`.

Three variants are built. The first two are the two ends of the model's band. The third is not in the model.

| variant | `O_c` per query | `O_A` per query | phases |
|---|---|---|---|
| `literal` | 8 shifts, each a 4-control X (5 Toffolis), as Fig. 1 draws it | two singly-controlled `R_y` as Fig. 2 draws it | 84 projector phases |
| `merged` | 4 shifts, each a 3-control X (3 Toffolis). On L = 4 the +2 and -2 shifts are the same | one multiplexed rotation | 84 projector phases |
| `compact` | 6 Toffolis, controls shared between directions | one multiplexed rotation | 83 projector phases and one `rz` on the Hadamard-test ancilla |

## 2. How it maps to the chapter

| chapter (app12, 2028 benchmark) | here |
|---|---|
| free staggered, V = 4^4 periodic, m0 = 0.4, K = 1 | `build.BENCHMARK`, `build.Instance` |
| block encoding of W/s, s = 4.32 | `append_block_encoding`. `Instance.s_min` gives 4.32 and theta_0 = 0, theta_1 = 5.5086, as the model's `be_subnormalization` and `oa_angles` |
| "shift oracle O_c ... into Toffoli ladders" | `append_shift_oracle`, `mcx_ladder` |
| "entry oracle O_A and the projector-controlled phase shifts into synthesized rotations" | `append_entry_oracle`, `append_projector_phase`. The rotations stay as `rz` |
| QET of the normalized log shifted by 1/2, d = 84 | `append_qet`, `polynomial_d84.json` |
| trace by the Hadamard test | `hadamard_test_circuit` |
| 19 logical qubits (18 before card CIRC1118-3, 2026-11-18: 8 site, 4 column, 1 flag, 1 signal, 3 workspace, 1 Hadamard. The 19th is the repeat-until-success ancilla) | `registers`, the six registers of the 18 in that order. The circuit allocates no synthesis ancilla (Section 7) |

Register order in the circuit and in the QASM files: `site[8]`, `col[4]`, `flag`, `sig`, `work[3]`, `had`. Coordinate mu holds `site[2 mu]` (low bit) and `site[2 mu + 1]`. The column register is direction bits `col[0..1]`, sign bit `col[2]`, top bit `col[3]` (0 for a hop, 1 for the diagonal), which is the paper's l = 0..7 for hops and 8..15 for the diagonal.

## 3. Files

| file | content |
|---|---|
| `build.py` | circuit generator. `Instance(L, D, m0, K, s, variant)`, the block builders, `hadamard_test_circuit`, `benchmark_circuit` |
| `qsp.py` | QSP phase solver for a real polynomial of definite parity, and the two phase conventions |
| `polynomial_d84.json` | LP coefficients and phases of the benchmark polynomial (`python build.py --regenerate` recomputes them) |
| `count.py`, `counts.json` | counts walked from the circuit, per block and total, next to the model's line items |
| `test_circuit.py` | pytest suite, 95 tests |
| `sim.py` | statevector helper (qiskit-aer, 4 threads) |
| `synthesis_sensitivity.py`, `synthesis_sensitivity.json` | response of the result to rotation-angle errors (Section 7) |
| `logdet_4x4x4x4_d84_{literal,merged,compact}.qasm` | OpenQASM 3 of the full benchmark shot, site 0, with the final measurement. 173 kB, 96 kB, 81 kB |
| `logdet_4x4x4x4_d84_{literal,merged}_measured.qasm` | the same shot with every AND erased by a measurement with feed-forward (Section 5a). 358 kB, 178 kB. The literal one is the circuit of the QAC record |
| `measured_check.json` | the checks of the measured files against the unitary ones (`../measured_check.py`) |

Run from the repository root:

```
OMP_NUM_THREADS=4 python -m pytest circuits/ch04_logdet_staggered/test_circuit.py -q
python circuits/ch04_logdet_staggered/count.py --qasm     # tables, counts.json, the five QASM files
```

Run this test file by itself. The sibling directories under `circuits/` use the same module names (`build`, `count`, `test_circuit`), and pytest stops at collection when two of them are given in one session.

Other sizes: `build.hadamard_test_circuit(build.Instance(L=8, D=4, variant="literal"), phases)` with any even-length list of reflection-convention phases (`qsp.wx_to_reflection(qsp.solve_symmetric_phases(cheb)[0])`). `L` is a power of two from 4 up and `D` is a power of two. `merged` and `compact` need L = 4, and `compact` needs D = 2 or 4.

## 4. What was verified, and at what size

All references are numpy objects built from the definitions in the test file, not from `build.py`: the matrix `M` of Eq. 16 on the periodic lattice, `W = M^T M`, the index map `c(n, l)` of Eqs. 4-8 with add2 and sub2, and `f(W/s)` by eigendecomposition of the dense `W`. Tolerance on every compared amplitude: `1e-9`. The worst deviation observed on the full circuit is `1e-13`.

| what | reference | size |
|---|---|---|
| **full benchmark circuit**, all three variants, sites 0, 37, 173 and 222 | on the Hadamard ancilla = 1 branch, the real part of the 256 amplitudes with every other ancilla zero equals the column `f(W/s)|n>`. On the ancilla = 0 branch the state is exactly the input. `<Z>` equals `Tr f(W/s)/V` | 18 qubits, d = 84, the full instance |
| log det from the noiseless `<Z>` | exact dense `log det W = 150.5528` (also the model's `logdet_W`) | circuit gives 150.1774, 0.25% low, inside the chapter's 1% polynomial guarantee |
| `O_c` | permutation `c(n, l)` on a random state of site and column registers, ancillas back in 0 | L=4 D=4 (three variants), L=4 D=2, L=8 D=2, L=16 D=1, L=8 D=4 (22 qubits) |
| `O_A` | flag amplitudes from the matrix entries, per column value | same instances, and s = 6.5 where theta_0 is not 0 |
| block encoding `U` and `U^dag` | `<0|U|0> = W/s` applied to 4 basis and 3 random site vectors. `U^dag U = 1` on a random state of all qubits | same instances |
| projector phase, controlled and not | diagonal `exp(i phi (2 Pi - 1))` on a random state, ancillas back in 0 | 18, 12 and 11 qubits |
| QET and Hadamard test with random even polynomials, d = 2 and 8 | `f(W/s)` column | L=4 D=2, L=4 D=4 at s = 6.5, L=8 D=2, L=16 D=1 |
| polynomial | within the model's tolerance 1.784e-3 of the shifted normalized log on a 200001-point grid (error 1.70e-3), bounded by 0.674, reproduced by the stored phases to 1e-12 | d = 84 |
| ladders and AND tree | exact permutation matrices, 2n - 3 Toffolis as `common.mcx_toffoli_count` | up to 6 controls |
| QASM export | parses back to the same gate sequence, angles to 1e-12 | all three files |

Tests that fail if a block is wrong. Each builds a faulty circuit and asserts that the same check that passes on the correct circuit sees the fault:

- hopping entry with the wrong sign (theta_1 replaced by 2 pi - theta_1): block check error above 1e-2.
- one hopping term dropped (one Toffoli onto the site register removed), all three variants: `O_c` and block checks fail.
- full d = 84 circuit with one QET phase sign flipped, and with one Toffoli of one `O_c` removed: column check error above 1e-3.

Result of the last run on this machine: `86 passed`, 30 to 60 s with 4 threads, depending on the load of the machine.

## 5. Counts

Counted by `count.py` from the circuit object (`walk_counts`, `t_depth`). Model values come from a live call of `estimates.ch04_hybrid_lqcd.model(Assumptions(), '2028')`: `.lq`, `.hard_ops`, and the intermediates `be_queries`, `oc_toffolis_per_query`, `oa_rotations_per_query`, `projector_phases`, `projector_toffolis_each`, `projector_rotations_each`, `rotations_per_shot`, `t_per_rotation`, `t_depth_per_shot`, `eps_syn`.

The totals of each variant (4032, 1680 and 1168 Toffolis, 336, 336 and 335 rotations, no exact T) are also asserted by formula in `test_gate_set_and_counts_are_walked_from_the_circuit`, with no Toffoli allowed outside `O_c` and `proj_and`. A regenerated `counts.json` thus cannot hide a change of the circuit.

T convention (ruling R1, H. Lamm, 2026-12-20): every ccx is read by its role (`count.toffoli_roles`). A ccx onto a clean work or signal qubit is a temporary AND, 4 T (`common.toffoli_t(n, "and")`, arXiv:1709.06648). A ccx onto a qubit holding an AND is its erasure by measurement and a CZ on the controls, 0 T. The last Toffoli of each C^nX ladder, onto a site bit, is an AND into a spare work qubit, a CNOT onto the site bit and a measured erasure, 4 T: the merged C^3X needs 2 of the 3 work qubits and the literal C^4X all 3, so no qubit is added. The QASM files keep the ccx gates. Rotations: `common.t_per_rotation(common.eps_rot_for(N_rot, eps_syn))` with `N_rot` from the circuit. The chapter model departs from the report default: `eps_syn = 0.1 x` the polynomial tolerance `= 1.784e-4` per shot. That value is used for the comparison. The total at the default `EPS_SYN = 1e-2` is listed too.

| line item | circuit, literal | model, literal | ratio | circuit, merged | model, merged | ratio |
|---|---|---|---|---|---|---|
| logical qubits (register) | 18 | 19 (with the RUS ancilla) | 0.947 | 18 | 19 | 0.947 |
| qubits touched by a gate | 14 | not a model item | | 14 | | |
| `O_c` Toffolis | 3360 | 3360 | 1.000 | 1008 | 1008 | 1.000 |
| `O_A` rotations | 168 | 168 | 1.000 | 168 | 168 | 1.000 |
| projector Toffolis | 672 | 672 | 1.000 | 672 | 672 | 1.000 |
| projector rotations | 168 | 168 | 1.000 | 168 | 168 | 1.000 |
| N_Toff | 4032 | 4032 | 1.000 | 1680 | 1680 | 1.000 |
| N_rot | 336 | 336 | 1.000 | 336 | 336 | 1.000 |
| N_T_fixed | 0 | 0 | | 0 | 0 | |
| T per rotation | 21.186 | 21.186 | 1.000 | 21.186 | 21.186 | 1.000 |
| ANDs (R1) | 2352 | 2352 | 1.000 | 1008 | 1008 | 1.000 |
| **T per shot** (eps_syn = 1.784e-4) | **16526.4** | 16526.4 | 1.000 | **11150.4** | 11150.4 | 1.000 |
| T per shot (eps_syn = 1e-2) | 15404.2 | not used by the model | | 10028.2 | | |
| T-depth, commuting order | 7286.4 | 7370.4 | 0.989 | 7286.4 | 7370.4 | 0.989 |
| T-depth, as written | 9344.4 | | 1.268 | 7286.4 | | 0.989 |
| reaction depth, commuting order | 8095.2 | 8095.2 (carried) | 1.000 | 7455.4 | 7455.4 (carried) | 1.000 |
| reaction depth, as written | 11571.4 | | | 7455.4 | | |

The numbers are those of `counts.json` (model after CIRC1118-5, 84 phases). Before ruling R1 the T per shot was 35342.4 / 18878.4 at 7 T per
Toffoli. The reaction depth adds one layer per measured erasure on the path (ruling 2026-12-20, independent erasures
in one layer once). The model carries it as `circuit_reaction_depth_2028` and takes the wall from it: 75-81 ms per
shot, 6.5-7.1 h for one configuration. The literal end rises more because its `O_c` path (8 ladders of 3 ANDs and 3
erasures, 48 layers per query) now runs past the two `O_A` rotations (42.4 layers).

Per block, per shot (literal / merged / compact):

| block | Toffoli | arbitrary rz | CNOT | 1-qubit Clifford |
|---|---|---|---|---|
| `D_s` | 0 | 0 | 0 | 840 |
| `O_A` | 0 | 168 | 168 | 672 |
| `O_c` | 3360 / 1008 / 504 | 0 | 0 / 0 / 168 | 1176 / 504 / 168 |
| `proj_and` | 672 / 672 / 664 | 0 | 0 | 840 / 840 / 830 |
| `proj_rot` | 0 | 168 / 168 / 166 | 168 / 168 / 166 | 0 |
| `had` | 0 | 0 / 0 / 1 | 0 | 2 |

The `compact` variant has 1168 Toffolis (752 ANDs), 335 rotations, 10104.4 T per shot, T-depth 7241.2 and reaction depth 7407.2. That is 0.91 of the model's lower end. It is a different compile, not a correction to the model.

**T-depth convention.** The model's: one layer per AND (erasures 0), `t_per_rotation` layers per synthesized rotation, and gates that commute may overlap, so `O_c` runs under the `O_A` rotations. `count.t_depth(qc, t_rot, "commuting")` is the weighted longest path under that rule. Two gates are taken to commute when on every shared qubit both are diagonal or both are X-type. `"as_written"` orders every pair of gates that share a qubit.

**Verdict on the comparison.** No T or rotation line item differs. The model's count is confirmed for both ends of its band. The model's structural T-depth is 1.2% above the walk.

One line item differs by more than 20%: **qubits touched by a gate, 14 against the 18-qubit register**. Both numbers are right and they answer different questions. The circuit register is 18, the model's 19 less the repeat-until-success ancilla, and the circuit and QASM files allocate 18. But free `W` only couples sites two hops apart, so the low bit of each of the four coordinates is never the target or control of any gate. At V = 4^4 the matrix is 16 identical blocks, each `(m0^2 + 2K^2) - (K^2/2) sum_mu X_mu` on the four high coordinate bits (test `test_low_coordinate_bits_are_never_acted_on`). The benchmark as specified can run on 14 logical qubits with the same T-count. This holds for free `W` at any even L, and stops holding once links are loaded.

## 5a. Measured files

The unitary files keep the ccx gates, so a tool that folds `logdet_4x4x4x4_d84_literal.qasm` at 4 T per ccx gets 23,246.4 T, 1.41 times the model's 16,526.4. Since 2026-12-20 `count.py --qasm` also writes the shot as the model counts it (`build.measured_text`, `../measured_erasure.py`). Each erasing ccx becomes

    h t;  c[k] = measure t;  if (c[k]) { cz a, b; }  if (c[k]) { x t; }

and each last ccx of a C^nX ladder, onto a site bit, becomes an AND into an idle work or signal qubit, a CNOT onto the site bit and the same erasure:

    ccx a, b, s;  cx s, d;  h s;  c[k] = measure s;  if (c[k]) { cz a, b; }  if (c[k]) { x s; }

This is the construction and the text of the Ch. 8 file. The register `c` has one bit per work or signal qubit. Every other line is the line of the unitary file, and the unitary files did not change. The idle qubit is picked by a schedule of the text written so far (see `../measured_erasure.py`). In the literal shot it is `work[2]` 664 times and `sig` 8 times. No qubit is added.

Counted from the text with `qac/logical.py` (`counts.json` key `measured`), against the model's line items (`model(Assumptions(), '2028')`):

| item | literal measured | model, literal end | merged measured | model, merged end |
|---|---|---|---|---|
| ccx, each an AND into a clean qubit | 2,352 | 2,352 | 1,008 | 1,008 |
| measurements with feed-forward | 2,352 | 2,352 | 1,008 | 1,008 |
| conditioned gates | 4,704 | | 2,016 | |
| rotations / exact T | 336 / 0 | 336 / 0 | 336 / 0 | 336 / 0 |
| T per shot at 4 T per ccx | 16,526.4 | 16,526.4 | 11,150.4 | 11,150.4 |
| reaction depth, commuting walk | 8,095.2 | 8,095.2 | 7,455.4 | 7,455.4 |
| T-depth, commuting walk | 7,286.4 | 7,370.4 | 7,286.4 | 7,370.4 |

The ANDs are the model's `be_queries x oc_ands_per_query + projector_phases x projector_ands_each`. The walks of the measured files (`../measured_erasure.walk`, a measurement one layer, a conditioned gate waiting for its bit) give the same depths as the walk of the unitary files in `count.py`. The T-depth gap to the model is the one of Section 5. The final readout is one more measurement, which no condition reads.

What was checked (`python ../measured_check.py ch04`, `measured_check.json`, and the tests named `measured`):

- Structure. Read back with a parser that shares no code with the generator, each measured file turns into its unitary file byte for byte when each measurement block is replaced by a ccx (a block with a CNOT by the ccx onto the CNOT's target).
- Statevector, at full size. Both measured files (18 qubits, d = 84) were run from the site-0 input of the shot next to their unitary files. The final states agree on every amplitude to 6e-14 or better, with sampled outcomes, every outcome 0 and every outcome 1, and every one of the 2,352 or 1,008 mid-circuit outcomes has probability 1/2. With four QET phases the same holds from a random state of the site, column, flag and Hadamard-test qubits (1.3e-16).
- Fault injection (`../measured_mutations/`): 17 edits of the shared rewrite and of the build and count code, run on 2026-12-20. The 14 that touch this circuit are each caught by its tests. The other 3 leave its files byte-identical.

## 6. Choices the circuit forced that the model leaves open

1. **Number of phases.** The model counts d + 1 = 85 projector phases (the QSP convention with a signal rotation at both ends). A QSVT circuit of even degree d applies d = 84. In a Hadamard test the last of them acts on a state that is projected onto `Pi` by the overlap, so it can be one `rz` on the ancilla: 83 projector phases. `literal` and `merged` use 84. `compact` uses 83.
2. **Which convention the phases are in.** The solver works in the Wx convention (85 symmetric phases). The circuit needs the reflection convention (84 phases). `qsp.wx_to_reflection` converts, and the full-circuit test checks the chain.
3. **Controlling `U_Phi`.** Only the phases are controlled, each as `rz(phi) cx rz(-phi) cx` on the signal qubit. This is the model's assumption (2 rotations per phase) and it works because d is even and the queries alternate `U`, `U^dag`.
4. **Uncomputing the AND.** The circuit uncomputes with 4 Toffolis, so it is unitary and can be simulated. Since ruling R1 (2026-12-20) `count.py` reads those Toffolis as measured erasures: 0 T, one measurement layer each in the reaction depth. The model charges 4 ANDs per phase and takes the walked reaction depth for its wall.
5. **Polarity of the top column bit.** `O_A` and `O_c` both test the top column bit for 0. With X gates around each negative control the two oracles do not commute gate by gate, and a schedule that keeps the gate order runs `O_c` after `O_A`. The "as written" row shows the size of that effect, 10899 for the literal variant. The circuit complements the top bit once per query, next to the Hadamards, and both oracles use it as a positive control. Then they commute and the model's "`O_c` runs underneath" holds. `O_c` literal is 40 Toffoli layers and the two `O_A` rotations are 42.4 layers, so the margin is thin at this synthesis tolerance.
6. **`O_A` at theta_0 = 0.** At `s = 4.32` the diagonal rotation is the identity and is not emitted. The two remaining rotations are `R_y(+-theta_1/2)`, `theta_1/2 = 2.7543`. At generic `s` the literal form emits 4 rotations and the multiplexed form 2 (tested at s = 6.5), which is the model's `oa_rotations_2028 = (2, 4)`.
7. **`R_y` as `rz`.** `R_y(theta) = S H R_z(theta) H S^dag`.
8. **Adder for the shift.** On L = 4, add2 is one multi-controlled X on the high coordinate bit. For larger L the builder uses the cascade of multi-controlled X that the model's `shift2_toffolis` assumes, and the Toffoli counts agree with that function at L = 8 and 16 (test `test_shift_oracle_toffolis_follow_the_models_formula`).
9. **Workspace.** 3 clean qubits. The projector AND uses all 3, the literal shifts use 2 of them.
10. **Input state.** A site basis state per shot, drawn at random classically to estimate the trace. For the free operator every site gives the same value, so the exported QASM uses site 0.
11. **Polynomial normalization.** The LP polynomial is bounded by 0.674 on [-1, 1], so the phases exist without rescaling and the solver reaches a residual of 6e-15.
12. **Column register for other D.** The builder needs D a power of two, so that the column register splits into direction bits, a sign bit and a top bit.

## 7. What was not verified

- **Rotation synthesis.** The `rz` gates are not synthesized into Clifford+T. `1.15 log2(1/eps) + 9.2` is the model's formula applied to the circuit's `N_rot`. No gridsynth or repeat-until-success circuit was built or counted.
- **The synthesis ancilla.** The formula above is the repeat-until-success fit, and `estimates/common.py` records one ancilla held while such a rotation is in flight (`RUS_ANCILLA = 1`). The circuit keeps `rz` gates and allocates none. The model's 19 includes it since card CIRC1118-3 (2026-11-18. The model's register was 18 before). With that synthesis the register is 19 while a rotation runs.
- **Phases close to a Clifford angle.** In the reflection convention most QET phases sit near -pi/2. Of the 84, 12 are within `eps_rot = 7.29e-4` rad of a multiple of pi/4 and 24 are within `2 eps_rot`, the angle shift used in the sensitivity study below. The closest is 2.7e-4 rad away. All of them are counted as arbitrary rotations here. A synthesizer run at this tolerance should be checked on these angles.
- **The synthesis error budget**, only partly. `synthesis_sensitivity.py` shifts every `rz` angle of the `merged` benchmark circuit by `+-2 eps_rot` with random signs (an operator-norm error of `eps_rot = 7.29e-4` each), 24 sign patterns. For one fixed pattern `<Z>` moves by 4.6e-3 rms, which is 2.6 times the polynomial tolerance. Averaged over patterns the shift is -3.9e-5 (standard error 0.5e-5), 0.22 of the model's `eps_syn = 1.78e-4`. So the chapter's 0.1% synthesis error holds if the rotation errors are redrawn from shot to shot (randomized synthesis, as the chapter states). It does not hold for one fixed deterministic synthesis: 4.6e-3 on the normalized trace is 2.6% of log det W. This is an angle-error model with independent signs, not a simulation of synthesized gate sequences. A fixed synthesis repeats the same error on the 84 copies of each `O_A` angle, which this model does not capture.
- **Minimality of d = 84.** The LP was rerun at d = 84 only (error 1.6993e-3, the model's `d_log_err`). The repository test `test_2028_lp_degree_is_minimal` covers d = 82.
- **Sampling.** No shots were drawn. The tests compare exact expectation values. The 3.1e5 shots, the wall time and the logical error rate of the model are not touched here.
- **Layout, routing, factories.** The circuit is logical-level with all-to-all connectivity. The T-depth is a longest-path count under the stated weights, not a schedule.
- **The full QET at L > 4.** `O_c`, `O_A` and the block encoding are checked at L = 8 (D = 2 and D = 4) and L = 16 (D = 1). The QET is checked at L = 8, D = 2 and L = 16, D = 1 with d = 2 and 8 only.
- **The gauged circuit.** Nothing here applies to the 2033 or post-2033 rows, which have no compiled link oracle.

Tools that would help and are not installed: gridsynth (to replace each `rz` by a Clifford+T sequence and count T directly), Qualtran or pyLIQTR (an independent count of the same block encoding). pyzx and stim are installed and were not needed.
