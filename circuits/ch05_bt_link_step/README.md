# Ch. 5, 2028 benchmark: one Trotter link-step on the binary tetrahedral group, as an explicit circuit

This directory holds a gate-level circuit for the 2028 benchmark of Chapter 5 (transport in the quark-gluon plasma): 2+1D pure-gauge SU(2) digitized on the binary tetrahedral group 2T (24 elements, 5 qubits per link), Kogut-Susskind Hamiltonian, 4x4 periodic lattice (32 links, 16 plaquettes). It builds the group primitives, one electric term per link and one magnetic term per plaquette, and from them one Trotter step. The counts are read off the circuit object by code and set next to the line items of the chapter model, `estimates/ch05_qgp_transport.py`.

Status 2026-11-20. Card CIRC1118-2: the chapter model now counts its 2028 benchmark from this circuit (`CIRCUIT_2028` in the model, checked against `counts.json` by `estimates/tests/test_ch05_qgp_transport.py`). The count from the papers' gate tables is the model's record (`counting_2028 = "tables"`), and `count.py` and `counts.json` compare against that record. Card CIRC1118-1 had already halved the U_mul multiplicity in the tables, so the record is 7.99e4 and 5.05e5 T and the ratio is 0.225 at one step and 0.221 at six. Card CIRC1118-3 added 8 synthesis ancillas to the model register (185-186). The model columns of section 6 and the text below are as written on 2026-11-18, before these three cards. `counts.json` has the current values.

Ruling of 2026-12-20 (H. Lamm): a Toffoli is counted as a temporary AND at 4 T, and an AND is uncomputed by measurement at 0 T, wherever a spare qubit exists (`estimates/common.py`, `T_PER_TOFFOLI["and"]`). Here every ccx qualifies. The flags of `u_fourier` and `u_phase` are ANDs into workspace qubits in zero, so the ccx that returns each to zero (4 of the 8 Toffolis of `electric_link`) becomes a measurement and a classically controlled CZ. The 36 in-place Toffolis of the magnetic term become an AND into one of the 16 workspace qubits, which the magnetic layer leaves idle, a CNOT onto the link qubit and a measured erase. The QASM files keep ccx. `count.py` classifies each ccx (`and_roles`) and walks the circuit twice: the T-depth with the measured uncomputes at no T layer, and the reaction depth with each measurement layer one more layer (`reaction_walk`). Totals of the first-order circuits: 1.326e4 T for the first result and 8.326e4 T for the full benchmark (were 1.799e4 and 1.117e5 at 7 T per Toffoli), 433.6 T per link-step (was 581.6). T-depth 929 and 5,916 (were 936 and 5,963), reaction depth 986 and 6,223. The tables in section 6 are as written before the ruling except where marked. `counts.json` has the current values.

Rebuild of 2026-12-22 (card R4-ch05-N06): the stored benchmark files are the second-order circuits, the step the chapter model counts. Six steps hold six electric layers and seven magnetic layers, the first and the last at half angle. Totals: 2.029e4 T for the first result and 9.047e4 T for the full benchmark, both equal to the model's headline, and 434.2 T per link-step. T-depth 1,293 and 6,302, reaction depth 1,401 and 6,660. `counts.json` holds these files under `circuit` and `measured` and the first-order circuits under `first_order`.

Headline (before the ruling of 2026-12-20): the circuit needs 1.80e4 T for the one-step first result and 1.12e5 T for the six-step full benchmark, against 9.47e4 and 5.94e5 in the model. The ratio is 0.19 in both. The reasons are listed in section 6. The circuits here are derived from the group law. They are not transcriptions of the published 2T circuits that the model quotes.

## 1. Files

| file | content |
|---|---|
| `build.py` | the generator. Group tables, the primitives, `plaquette`, `electric_link`, `trotter_circuit`, `single_plaquette_step`, `lattice_step(L, ...)`, `benchmark_circuit(tier)`, and the walkers `count_gates`, `count_by_block`, `weighted_depth`. Run as a script it writes the three QASM files. |
| `test_circuit.py` | pytest checks against numpy references (section 4). |
| `verify_independent.py` | a second checker that imports nothing from `build.py`. It builds 2T from quaternion arithmetic, reads the QASM text with its own parser and runs it with its own simulators (section 4). Added by the independent review. Run as a script it checks the three QASM files and recounts them. |
| `count.py` | walks the benchmark circuits, imports the model, writes `counts.json`, prints the tables. |
| `counts.json` | every count below, per block and total, with the model values and ratios. |
| `bt_4x4_first_result_1step.qasm` | OpenQASM 3, the 4x4 lattice, one second-order step (176 qubits, 13,472 gates, 0.23 MB). |
| `bt_4x4_full_benchmark_6steps.qasm` | OpenQASM 3, the 4x4 lattice, six second-order steps (63,872 gates, 1.04 MB). |
| `bt_single_plaquette_1step.qasm` | OpenQASM 3, one open plaquette, one first-order step (22 qubits, 1,048 gates). This is the instance the tests check against the exact unitary. |
| `*_measured.qasm` | the same three circuits with each AND erased by a measurement with feed-forward and each in-place Toffoli written as an AND into an idle workspace qubit (section 6a). The full benchmark one (8,832 mid-circuit measurements, 1.97 MB) is the circuit of the QAC record. |
| `measured_check.json` | the checks of the measured files against the unitary ones (`../measured_check.py`) |

Run from the repository root:

```
python circuits/ch05_bt_link_step/build.py        # writes the QASM files, unitary and measured
python circuits/ch05_bt_link_step/count.py        # writes counts.json, prints the tables
python -m pytest circuits/ch05_bt_link_step/test_circuit.py -q -p no:cacheprovider
python circuits/ch05_bt_link_step/verify_independent.py   # the exported files, block by block, and a recount
```

The tests take 35 to 50 s on one machine with 4 threads. The largest statevector has 22 qubits.

Other sizes: `build.lattice_step(L, theta_e, theta_b, steps, order, n_workspace, uncompute)` for any even L, and `build.trotter_circuit(n_links, plaquettes, ...)` for any list of plaquettes.

## 2. How the circuit maps to the chapter

The chapter's Eq. (Hks) without fermions is H = (g^2/2a) sum_links E^2 - (1/g^2 a) sum_plaq (Tr U_p + h.c.). A first-order step of the circuit is

  exp(-i theta_e sum_links E^2) exp(+i theta_b sum_plaq Re Tr U_p),  theta_e = g^2 dt / 2a,  theta_b = 2 dt / (g^2 a).

- Register: g = (-1)^m i^n j^o l^(p+2q) stored as |q p o n m>, the register of arXiv:2208.12309 Eq. (pres). A test checks the paper's worked example (the element stored as |23>).
- Lattice: link (x, y, mu) is register 2(x + L y) + mu. The plaquette at site s is U_x(s) U_y(s+x) U_x(s+y)^-1 U_y(s)^-1.
- Model instance: L = 4, d = 2, a_s = 0.2 fm, first result one step of 0.045 fm/c, full benchmark six steps of 0.025 fm/c, 16 workspace qubits. `count.py` asserts that the generator defaults equal these model values (`Assumptions.L_2028`, `dt_first_2028_fm`, `dt_over_at_2028`, `first_result_steps_2028`, `trotter_steps_2028`, `workspace_2028`).
- The stored benchmark files are second order (`order=2`, the default of `benchmark_circuit`): a magnetic layer at theta_b/2, an electric layer and a magnetic layer at theta_b/2, with the half layers of neighboring steps merged. Thus n steps hold n electric layers and n + 1 magnetic layers. This is the model's count since card R4-ch05-N06 (`Assumptions.trotter_order_2028 = 2`), and `count.py` asserts that the generator default equals it. A layer has the same gate count at either angle: 2 U_F and 1 U_phase per link (electric), 3 U_mul, 3 U_inv and 1/2 U_Tr per link (magnetic). `order=1` gives the first-order step, one electric and one magnetic layer. `count.py` walks those circuits under `first_order` and compares them with the model at `trotter_order_2028 = 1`.

Gate set: Clifford (x, z, s, sdg, h, cx, cz, swap), t and tdg, ccx, and rz with an angle that is not a multiple of pi/4. Rotations by multiples of pi/4 are written as Clifford or T gates. Every arbitrary rotation stays an explicit rz with its angle, so the circuit can be resynthesized. The walker raises an error on any other gate.

## 3. The blocks

All blocks are derived here. Write g = z l^c with z in Q8 and c in Z3. Conjugation by l acts on the exponents of z as (n, o) -> (o, n+o) with no sign, which is two CNOTs.

| block | action | construction | cost per call |
|---|---|---|---|
| `u_inv` | g -> g^-1 | sign of z^-1 (1 Toffoli), controlled power of the conjugation (3 Toffoli), swap of p and q | 4 Toffoli |
| `u_mul` | (g, h) -> (g, gh) | gh = z_g phi^c_g(z_h) l^(c_g + c_h): controlled conjugation (3 Toffoli), Q8 product (2 Toffoli), controlled mod-3 shift, which is affine on (p, q) (3 Toffoli) | 8 Toffoli, no ancilla |
| `u_tr` | phase exp(i theta Re Tr g) | Z-string (Walsh) expansion of Re Tr g with the 8 unused states left free. An exhaustive search over supports finds 8 strings as the minimum | 8 rotations |
| `u_fourier` | sends each isotypic component of the regular representation onto a set of basis states | H on m, a Clifford Bell-basis change on (n, o), one doubly controlled order-3 Clifford (exact in Clifford+T), H on n and o, a Z3 Fourier transform on (p, q) up to output phases | 2 Toffoli + 10 T + 2 rotations, 1 ancilla |
| `u_phase` | phase exp(-i theta_e f(irrep)) in that basis | one flag (2 Toffoli to compute, 2 to uncompute) and 5 Z-string rotations | 4 Toffoli + 5 rotations, 2 ancillas |
| `electric_link` | exp(-i theta_e E^2) | `u_fourier`, `u_phase`, `u_fourier` inverse | 8 Toffoli + 20 T + 9 rotations |
| `plaquette` | exp(i theta_b Re Tr U_p) | product built in place on one link, `u_tr`, uncompute. Gate sequence of arXiv:1903.08807 Fig. 1 | 6 `u_mul` + 6 `u_inv` + 1 `u_tr` = 72 Toffoli + 8 rotations |

The electric term depends on the irrep only. So the circuit does not need the group Fourier transform with a fixed basis inside every irrep block. It needs a unitary that sorts the irreps. `u_fourier` is that unitary and nothing more. It is not the transform of arXiv:2408.00075 and cannot replace it where matrix elements inside an irrep matter.

## 4. What was verified

Reference objects are built with numpy from the definitions: the 24 elements as 2x2 matrices, their products, inverses and traces, and the link electric term as the Cayley-graph Laplacian sum over gamma of (1 - L_gamma) built from matrix products and exponentiated with `scipy.linalg.expm`. None of them uses the gate constructions. The 2x2 matrices do come from the class `BinaryTetrahedral` in `build.py`, and the angles of `u_tr` and `u_phase` are fitted to tables from the same class. The last three rows of the table remove that shared piece. Tolerance: 1e-9 on every amplitude after removing one global phase. Observed errors are at or below 1e-14.

| check | size | reference | observed max error |
|---|---|---|---|
| `u_inv` on all 24 elements | 5 qubits, full unitary | matrix inverse | exact |
| `u_mul` and its inverse on all 576 pairs | 10 qubits, full unitary | matrix product | exact |
| `u_tr` at two angles | 5 qubits, full unitary | exp(i theta Re Tr g) | 7e-16 |
| `electric_link` at three angles | 5 + 2 ancilla, full unitary | expm of the Laplacian. The 24x24 block is unitary, so nothing leaves the register and both ancillas return to zero | 6e-15 |
| `u_fourier` | 5 + 1 ancilla | the Laplacian becomes diagonal | below 1e-9 |
| electric eigenvalues | 24x24 | spectrum of the Laplacian with multiplicities 1, 4, 9, 8, 2 | exact |
| `plaquette`, both uncompute variants | 20 qubits, statevector on a random state of the gauge register | exp(i theta_b Re Tr(g1 g2 g3^-1 g4^-1)) on all 24^4 configurations | 4e-18 (amplitudes of order 2e-3) |
| one-plaquette Trotter step, order 1 and order 2, and two steps | 22 qubits (20 + 2 ancilla), statevector | expm on each link, then the plaquette phase | 4e-17, norm outside the subspace 5e-16 |
| magnetic layer of the full 4x4 benchmark lattice, both variants, and of 2x2 | 160 qubits (40 for 2x2), bit-level simulation of 6 random group configurations each | sum over sites of Re Tr of the plaquette from the lattice definition. All registers restored | below 1e-9 |
| benchmark structure | 176 qubits | each link has one electric block per step, each of the 16 plaquettes appears once per magnetic layer, each link sits in two plaquettes | exact |
| QASM | single plaquette | reload with `qiskit.qasm3.loads`, same gate names in order and same counts | exact |
| the 176-qubit benchmark circuit, one step and six steps, block by block (`verify_independent.py`) | a fresh QASM export is cut into contiguous blocks that exhaust the gate list: 64 blocks for one step, 304 for six (48 and 288 in the first-order circuits, which are checked the same way). Each electric block is run as a dense unitary on 5 + 2 qubits. Each plaquette block is run on all 24^4 configurations of its four links | quaternion group table. exp(-i theta_e Laplacian) by eigendecomposition, exp(i theta Re Tr) of the torus plaquette at the angle of its layer (theta_b/2 in the first and the last magnetic layer, theta_b between), with theta_e and theta_b computed in the checker from H_KS. Every link has one electric block per step and every plaquette of the torus appears once per magnetic layer | electric 6e-15, norm outside the register 6e-16, plaquette 4e-16 |
| single-plaquette step, same checker | 22 qubits, numpy statevector from the QASM text | same references | 2e-16 |
| files on disk | the three QASM files | text equal to a fresh export of the generator | exact |

Tests that fail for a wrong circuit: the opposite sign of theta_b (error 1.2e-2 against amplitudes of 2e-3), a plaquette with one inversion left out, `u_mul` with one Toffoli removed, and an electric phase with the three-dimensional irrep's eigenvalue set to zero. Each is asserted to miss the reference.

The block-by-block rows were added by the independent review. Before them, a generator fault that changed the electric angle only on links 4 and up of the lattice passed all 26 tests, because the lattice electric layer was checked by block count only. With them it fails. Since every block is checked on the whole physical domain of the qubits it touches, with ancillas in zero before and after, and the blocks are contiguous and exhaust the gate list, the 176-qubit circuit is the ordered product of the block operators on the physical subspace, up to a global phase. The same review ran eleven single-fault mutations of `build.py` (a flipped sign, a dropped Z-string, a changed angle, a wrong Toffoli control, a dropped CNOT, a wrong link in a plaquette, a skipped block, a dropped uncompute). Each fails at least one test.

Result of the last run: 37 passed.

## 5. What was not verified

- The full 4x4 step was not run as one 176-qubit statevector. It is checked as a product of blocks, each exact on its whole physical domain (section 4). That check covers the stored circuits (order 2, Fig. 1 uncompute, 16 workspace) and their first-order counterparts. The other variants of section 6 on the lattice rest on the single-block tests, and for `uncompute="dagger"` on 6 random basis configurations of the magnetic layer.
- No periodic lattice was checked as a statevector. The smallest, 2x2, has 40 qubits.
- Rotation synthesis. The rz gates stay symbolic and c_T is the model formula `common.t_per_rotation`. No synthesizer (gridsynth) is installed.
- The T-depth is a schedule on the circuit's own qubits with no limit on magic states and no routing. It is not a compiled lattice-surgery depth.
- The Trotter error, the value of g^2, and the physical choice of the electric term (section 7, items 3 and 7).
- The Hadamard test, the initial state and the observable A_k. They are not part of the link-step and are not built.
- The published circuits of arXiv:2208.12309 and arXiv:2408.00075 were not rebuilt. The model's per-primitive numbers were compared with those papers' tables, which they match, not with a rerun of their figures.
- Minimality. The counts are upper bounds for these constructions.
- The action on the 8 unused states of each link register (p = q = 1) is not specified. The tests check that states of the gauge register stay in it.

## 6. Counts

From `python circuits/ch05_bt_link_step/count.py` (`counts.json`). Convention from `estimates/common.py`: 7 T per Toffoli (`toffoli_t`) until the ruling of 2026-12-20, 4 T per AND and 0 T per measured uncompute since (the rows marked "4 T"), rotations at c_T = `t_per_rotation(eps_rot_for(N_rot))` with eps_syn = 1e-2 per shot. The chapter model states no departure. T-depth: the model's convention (comment above `SCHED_2028`): a Toffoli is one layer, a T gate one layer, a rotation c_T layers. Model values are from `evolution_2028(a, steps)`, `step_depth_2028(a, t_rot)`, `model(a, "2028").intermediates` and `groups.GROUPS["2T"].primitives`. The model reports T counts, not Toffoli counts. The model N_Toffoli in the tables is derived in `count.py` as the model's calls per link-step times its Toffolis per primitive, 172 per link-step. The tables hold the first-order circuits (`counts.json`, `first_order`). The rows marked second order hold the stored files.

Primitives, per call, and calls per link-step:

| primitive | model Toffoli | model rotations | model ancilla | model calls | circuit Toffoli | circuit rotations | circuit T | circuit ancilla | circuit calls |
|---|---|---|---|---|---|---|---|---|---|
| U_mul | 22 | 0 | 1 | 6 | 8 | 0 | 0 | 0 | 3 |
| U_inv | 4 | 0 | 0 | 3 | 4 | 0 | 0 | 0 | 3 |
| U_Tr | 0 | 11 | 0 | 0.5 | 0 | 8 | 0 | 0 | 0.5 |
| U_F (model: U_FFT) | 14 | 42 | 2 | 2 | 2 | 2 | 10 | 1 | 2 |
| U_phase | not in the model | | | | 4 | 5 | 0 | 2 | 1 |

First result, one step on 32 links:

| item | circuit | model | circuit / model |
|---|---|---|---|
| logical qubits | 176 (160 + 16 workspace) | 185-186 (160 + 16 + 1-2 Hadamard-test + 8 RUS ancillas, CIRC1118-3) | 0.95 |
| N_Toffoli | 1,408 | 5,504 | 0.26 |
| N_rot | 416 | 2,864 | 0.15 |
| N_T_fixed | 640 | 0 | |
| eps_rot | 4.90e-3 | 1.87e-3 | |
| c_T | 18.02 | 19.62 | 0.92 |
| T total | 1.799e4 | 9.473e4 | 0.19 |
| T total, 4 T per AND (2026-12-20) | 1.326e4 | 7.995e4 (tables at 7 T) | 0.17 |
| T total at the model's c_T | 1.866e4 | 9.473e4 | 0.20 |
| T-depth | 936 | 1,626 (low) to 8,721 (high) | 0.58 to 0.11 |
| T-depth, reaction depth, 4 T per AND | 929, 986 | | |
| second order (stored file), 4 T per AND: Toffoli, rotations, T total | 2,560, 544, 2.029e4 | 5,888, 3,040, 1.010e5 (tables at 7 T) | 0.43, 0.18, 0.20 |
| second order: T-depth, reaction depth | 1,293, 1,401 | | |

Full benchmark, six steps:

| item | circuit | model | circuit / model |
|---|---|---|---|
| N_Toffoli | 8,448 | 33,024 | 0.26 |
| N_rot | 2,496 | 17,184 | 0.15 |
| N_T_fixed | 3,840 | 0 | |
| eps_rot | 2.00e-3 | 7.63e-4 | |
| c_T | 19.51 | 21.11 | 0.92 |
| T per link-step, magnetic | 330.0 | 1,124.1 | 0.29 |
| T per link-step, electric | 251.6 | 1,969.2 | 0.13 |
| T per link-step | 581.6 | 3,093.3 | 0.19 |
| T total | 1.117e5 | 5.939e5 | 0.19 |
| T per link-step, 4 T per AND (magnetic, electric) | 433.6 (222.0, 211.6) | 2,631.3 (tables at 7 T) | 0.16 |
| T total, 4 T per AND | 8.326e4 | 5.052e5 (tables at 7 T) | 0.16 |
| T-depth | 5,963 | 10,407 (low) to 55,714 (high) | 0.57 to 0.11 |
| T-depth, reaction depth, 4 T per AND | 5,916, 6,223 | | |
| second order (stored file), 4 T per AND: Toffoli, rotations, T total | 9,600, 2,624, 9.047e4 | 22,848, 17,360, 5.265e5 (tables at 7 T) | 0.42, 0.15, 0.17 |
| second order: T per link-step (magnetic, electric) | 434.2 (222.2, 212.0) | 2,632.1 (tables at 7 T) | 0.16 |
| second order: T-depth, reaction depth | 6,302, 6,660 | | |

Per block, full benchmark (T at c_T = 19.51):

| block | calls | Toffoli | rotations | T gates | T total |
|---|---|---|---|---|---|
| U_mul | 576 | 4,608 | 0 | 0 | 32,256 |
| U_inv | 576 | 2,304 | 0 | 0 | 16,128 |
| U_Tr | 96 | 0 | 768 | 0 | 14,983 |
| U_F | 384 | 768 | 768 | 3,840 | 24,199 |
| U_phase | 192 | 768 | 960 | 0 | 24,105 |

At 4 T per AND (2026-12-20) the T totals of the same blocks are 18,432, 9,216, 14,983, 20,359 (384 of the 768 Toffolis are measured uncomputes) and 20,265 (384 of 768). In the stored second-order file the magnetic blocks have 672, 672 and 112 calls, and the five totals are 21,504, 10,752, 17,518, 20,391 and 20,305 at c_T = 19.55.

Variants of the first result (same walker, 4 T per AND):

| variant | logical qubits | Toffoli | rotations | T gates | T total | T-depth |
|---|---|---|---|---|---|---|
| stored file (order 2, Fig. 1 uncompute, 16 workspace) | 176 | 2,560 | 544 | 640 | 2.029e4 | 1,293 |
| uncompute with U_mul run backwards (4 U_inv per plaquette) | 176 | 2,304 | 544 | 640 | 1.927e4 | 1,286 |
| first-order step (one magnetic layer) | 176 | 1,408 | 416 | 640 | 1.326e4 | 929 |
| 2 workspace qubits | 162 | 2,560 | 544 | 640 | 2.029e4 | 5,359 |
| 64 workspace qubits | 224 | 2,560 | 544 | 640 | 2.029e4 | 852 |

With 16 workspace qubits the one-step circuit has N_T / D_T = 16, above the ten-factory baseline.

### Where the circuit and the model differ by more than 20 percent

Every T line item differs by more than 20 percent. Which side I believe, item by item:

1. **U_mul calls per link-step, 3 against 6.** I believe the circuit. The model takes 6(d-1) from the multiplicity table that the 2T, 2O and Sigma papers reprint from arXiv:2203.02823. That paper's own plaquette figure has six multiplications per plaquette, and so do Fig. 1 and Table I (6 N_P) of arXiv:1903.08807. With (d-1)/2 plaquettes per link, six per plaquette is 3(d-1) per link. The same table has 3(d-1) for U_inv and (d-1)/2 for U_Tr, which do agree with six inversions and one trace per plaquette. The U_mul row is twice the figure in both of its columns (the rectangle figure has 10 multiplications, the table 20(d-1)). I found no construction in those papers that needs twelve. The independent review read the gate labels of both figures of arXiv:2203.02823 from the PDF text: the plaquette figure has 6 U_x, 6 U_-1 and 1 U_Tr, the rectangle figure 10 U_x and 8 U_-1. The published closed forms do use the table value. For 2O, the 2863(d-1) of arXiv:2312.10285 is 6 x 392 + 3 x 112 + 350/2. If this reading is right it also applies to every model that uses `PRIMCOST`. In the Ch. 5 model it alone moves the magnetic term from 1,124 to 662 T per link-step.
2. **U_mul per call, 8 Toffoli against 22.** I believe both numbers as descriptions of different circuits. The model's 154 T is the table value of arXiv:2208.12309. As I read its figure, the published circuit conjugates the control's Q8 part by the target's Z3 exponent, which needs four triply controlled gates. Writing the product as z_g phi^c_g(z_h) l^(c_g + c_h) puts the control on the Z3 exponent of the control register and needs only Toffolis. The 8-Toffoli circuit is checked on all 576 pairs.
3. **U_Tr, 8 rotations against 11.** I believe the circuit. It is a property of the function Re Tr g on this register, found by exhaustive search and checked on the full unitary. The formula for H_Tr as typeset in arXiv:2208.12309 did not reproduce Re Tr g on the register of Eq. (pres) in my check, so I did not use it. I did not look for a relabeling that repairs it.
4. **Electric term, 252 against 1,969 T per link-step.** I believe the circuit for this Hamiltonian. The model counts two full fast Fourier transforms of arXiv:2408.00075 at 14 Toffoli and 42 rotations each. The 42 is consistent with three Z3 transforms at 14 transpiler rotations each. That is my inference from the paper's text, I did not transcribe its figure. The circuit here uses one Z3 transform per `u_fourier` with 2 rotations and 4 T, and replaces the rest by exact Clifford+T gates, because only the irrep label is needed. The count would not carry over to a term that needs the full transform.
5. **U_phase.** The model has no electric phase gate for 2T (`groups.GROUPS["2T"]` has no `U_phi`). The circuit needs one per link-step: 4 Toffoli and 5 rotations, 126 T at c_T = 19.5. Here the model is low, by 4 percent of its own link-step. The multiplicity tables of arXiv:1903.08807 and arXiv:2203.02823 both list one U_phase per link-step.
6. **Rotation count and tolerance.** With 13 rotations per link-step in place of 89.5, eps_rot is 2.6 times larger and c_T drops from 21.1 to 19.5. This is a consequence, not a separate difference.
7. **T-depth.** The circuit's 936 layers for one step lie below the model's low schedule (1,626). The model's schedule uses the published Toffoli and rotation counts, so this follows from items 1 to 4.

Taken together: the model's 2028 line items quote the published tables correctly as far as I could check, with the U_mul multiplicity as the one place where the published table and the published figures disagree. An explicit circuit built for this Hamiltonian is about five times smaller. The six-step full benchmark is then 1.12 times the 1e5 T reference count, not 5.9 times, 0.83 times at 4 T per AND (2026-12-20) and 0.90 times as the stored second-order file (2026-12-22). The circuit was not adjusted toward the model at any point.

## 6a. Measured files

The unitary files keep the ccx gates. A tool that folds `bt_4x4_full_benchmark_6steps.qasm` at 4 T per ccx gets 93,541.3 T, 1.03 times the model's 90,469.3, because 768 of its 9,600 ccx are the erasures of electric flags. Since 2026-12-20 `build.py` also writes each circuit as the model counts it (`build.measured_qasm`, `../measured_erasure.py`). Each erasing ccx becomes

    h t;  c[k] = measure t;  if (c[k]) { cz a, b; }  if (c[k]) { x t; }

and each in-place ccx onto a link qubit becomes an AND into an idle workspace qubit, a CNOT onto the link qubit and the same erasure:

    ccx a, b, s;  cx s, d;  h s;  c[k] = measure s;  if (c[k]) { cz a, b; }  if (c[k]) { x s; }

This is the construction and the text of the Ch. 8 file. The register `c` has one bit per workspace qubit. Every other line is the line of the unitary file. No qubit is added. The idle workspace qubit is picked by an as-soon-as-possible schedule of the text written so far: among the idle qubits that are free by the time the two controls are, the one free latest, else the one free first.

Counted from the text with `qac/logical.py` (`counts.json` key `measured`), against the headline model (`model(Assumptions(), '2028').intermediates`):

| item | full, measured | model | first result, measured | model |
|---|---|---|---|---|
| ccx, each an AND into a clean workspace qubit | 8,832 | 8,832 (40 per link-step, 36 per link in the extra magnetic layer) | 2,432 | 2,432 |
| of which in place on a link qubit | 8,064 | | 2,304 | |
| measurements with feed-forward | 8,832 | 8,832 | 2,432 | 2,432 |
| conditioned gates | 17,664 | | 4,864 | |
| rotations / T | 2,624 / 3,840 | 2,624 / 3,840 | 544 / 640 | 544 / 640 |
| T at 4 T per ccx | 90,469.3 | 90,469.3 | 20,293.6 | 20,293.6 |
| T-depth | 6,535.2 | 6,302.2 | 1,401.7 | 1,292.7 |
| reaction depth | 7,134.7 | 6,660.2 | 1,614.2 | 1,400.7 |

Every count equals the model's line item. The depths do not. The model's depth is the walk of `count.py` on the unitary file, which runs each in-place AND on the two controls and the link qubit with no workspace qubit. In the measured file each in-place AND holds a workspace qubit until its erasure, and the 16 workspace qubits are shared by all 32 links. When the file was rewritten with 16 more workspace qubits, the reaction depth of the full circuit fell to 6,700.2, so 434 of the 474 extra layers come from that sharing. The other 40 come from the erasure, which in the file waits for the link qubit through the CNOT. The shot time does not change: at one microsecond per T gate the T count gives 90.5 ms, and 7,135 layers at ten microseconds give 71.3 ms. The QAC record keeps the model's reaction depth.

What was checked (`python ../measured_check.py ch05`, `measured_check.json`, `verify_independent.py`, and the tests named `measured`):

- Structure. Read back with a parser that shares no code with the generator, each measured file turns into its unitary file byte for byte when each measurement block is replaced by a ccx (a block with a CNOT by the ccx onto the CNOT's target).
- Statevector. The measured single-plaquette file (22 qubits, 88 mid-circuit measurements) was run from the random gauge state of check B of `verify_independent.py`, with sampled outcomes, every outcome 0 and every outcome 1. Each final state matches that check's reference to 1.8e-17 (amplitudes of order 2e-3) and the unitary file's final state to 1.4e-16, with no weight outside the gauge register or on the workspace, and every outcome has probability 1/2. A 12-qubit circuit of `u_mul`, `u_inv`, an electric step and `u_mul_dagger` on two links is checked the same way in the tests. The 176-qubit files were not run with their measurements.
- Fault injection (`../measured_mutations/`): 17 edits of the shared rewrite and of the build and count code, run on 2026-12-20 on the first-order files and not rerun since. The 13 that touch this circuit are each caught by its tests. One of them picks another valid workspace qubit and is caught by the pinned depths. The other 4 leave its files byte-identical.

## 7. Choices the circuit forced

1. **Plaquette circuit.** The model gives multiplicities only. The circuit builds g3^-1 g4^-1 g1 g2 in place on link 2 and follows arXiv:1903.08807 Fig. 1 (forward multiplications only, 6 U_inv). `uncompute="dagger"` runs U_mul backwards and saves two inversions per plaquette.
2. **U_mul multiplicity.** Six per plaquette, see item 1 above.
3. **Electric term for a discrete group.** The model does not fix it for 2T. Following the chapter text, E^2 is the Cayley-graph Laplacian. The generating set is taken as the 8 elements with Re Tr = 1, the nearest neighbors of the identity, and the result is scaled so that the faithful irrep carries the SU(2) Casimir 3/4. Eigenvalues: 0 (trivial), 0.75 (2), 1.5 (3), 1.875 (the two complex doublets), 2.25 (the two complex singlets). `electric_link` accepts any other eigenvalues that are equal on conjugate irreps, at the same gate count.
4. **Fourier transform.** An irrep-sorting unitary, not the full transform (section 3).
5. **Trotter order.** Until card R4-ch05-N06 (2026-12-21) the model counted a step as one electric and one magnetic layer and called the steps second order. The model now counts the second-order step (`Assumptions.trotter_order_2028 = 2`), and since 2026-12-22 the generator default and the stored QASM files are that step. For six steps the merged sequence has seven magnetic layers, 9.047e4 T at 4 T per AND. For the one-step first result it has two magnetic half layers, 2.029e4 T (2.85e4 at 7 T per Toffoli). Both equal the model's counts. Splitting the electric layer instead, two electric half layers around one magnetic layer, has fewer Toffolis and was not built. `order=1` gives the first-order circuits (1.326e4 and 8.326e4 T).
6. **Workspace.** Each electric block uses 2 ancillas. With the model's 16 workspace qubits, 8 links run at once. The circuit holds no Hadamard-test ancilla, so it has 176 qubits where the model has 177-178. The magnetic term uses no ancilla.
7. **Angles.** The chapter does not fix g^2 for the 2028 benchmark and the model reads no anisotropy for the couplings. The exported QASM uses g^2 = 1 as a stand-in (`G2_PLACEHOLDER`) with a = a_s. Counts do not depend on the angles unless one is a multiple of pi/4.
8. **Uncomputation.** All ancilla uncomputation is written with explicit Toffolis. Since the ruling of 2026-12-20 the count takes each of them as a measured uncompute of an AND at 0 T, 4 of the 8 Toffolis of `electric_link`.
9. **Diagonal phases.** U_Tr and U_phase are Z-string rotations. A flag-based U_Tr (Toffolis in place of rotations) was not built.

## 8. Caveats

- gridsynth, Qualtran and pyLIQTR are not installed and were not used. Installing gridsynth would let the rz gates be synthesized and c_T checked against the formula.
- pyzx and stim are installed but were not used. No automated T-count optimization was run on the circuit.
- All counts are for one machine, serial, one shot.
