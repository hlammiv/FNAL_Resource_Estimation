# Hop squish circuits of arXiv:2612.19261, checked and layered

This directory checks the squish circuits that arXiv:2612.19261 (FP: Hidalgo, Murairi, Lamm, Gustafson) costs, and counts their layers under the report's rules. The circuits are the paper's own, from https://github.com/luisdh2/discrete_subgroups_with_fermions at commit b09644e. That repository has no license, so none of its files are copied here. The tools read a local clone whose root is in the environment variable `FP_CIRCUITS_DIR`. They parse its files as data and run nothing from it. Without the variable the tests of FP's circuits are skipped.

## Files

| file | what |
|---|---|
| `tables.py` | The group elements of FP Eqs. 6 and 26 and the eigen-class tables of FP Tabs. 8 and 9, built from the matrices. The SU(2) angles of FP App. A, each checked to diagonalize D(g). A reconstruction of the SU(3) Euler angles (FP prints none per element). |
| `verify.py` | Bit simulation of an OpenQASM 3 squish on every group element: outputs, the group register, clean ancillas, and the phase of every measured erasure. |
| `schedule.py` | ASAP layer counts: AND-depth, measurement layers, reaction depth, peak live qubits. |
| `fp_circuits.py` | Reads FP's Toffoli and Clifford+T files and their `spec.pla`, checks them, rewrites them in the measured-erasure form and counts them. |
| `test_hop_squish.py` | 46 tests (23 need the clone). `FP_FULL=1` adds the color squish of the three Sigma groups. |
| `counts.json` | Every number below. |

## Which files are FP's counts

- Hop squish U_Eig.Squish (FP Tab. 10): `squish_synthesis/circuits/<G>-eig-full/`.
- Color squish with base-angle codes (FP Tab. 5): one circuit per angle, listed in `truth_tables/final/basis_table.json`. Scheme `basis` is in `truth_tables/final/stage_basis/<dir>/`, scheme `value` in `circuits/<G>-<angle>-full/`.
- The flags (FP Tab. 5 "Toffoli", Tab. 11) have no circuit file. FP counts them by formula.

The FP file names use group orders: S108 = Sigma(36x3) (Ch. 10), S216 = Sigma(72x3) (Ch. 6), S648 = Sigma(216x3) (Ch. 5).

## Checks

- All 8 eigen-class circuits and all 38 color-squish angle circuits reproduce their `spec.pla` on every care row. The input register comes back and every ancilla returns to 0. The same holds for their measured form, with the erasure phases, in both layouts.
- The color squish T counts (Clifford+T files) add up to FP Tab. 5 for all 8 groups: 26, 86, 281, 199, 822, 3124, 5708 and 18778.
- Seven of the eight eigen-class T counts equal FP Tab. 10. The exception is `S216-eig-full` (Sigma(72x3)): the file at b09644e is an older 637-T circuit. The circuit Tab. 10's 343 came from is in the repository's pull request 3 (commit 07159e2): 83 Toffolis, 39 ancillas, 340 T after pyzx. It reproduces its `spec.pla` on all 512 rows, and the models cost it (340 T, n_s = 39, 29 AND layers, 17 measurement layers). With `FP_CIRCUITS_DIR` at b09644e the test of that one file is skipped. At 07159e2 it runs.
- Our eigen-class tables, built from the group matrices, equal FP's `spec.pla` for all 8 groups under two conventions of FP's files. First, in the SU(3) register t is bit 6 and s is bit 7, so the element is V^(s+2t) and not V^(2s+t) as FP Eq. 26 writes it. Second, the BO and Delta(54) codes carry the relabelings of FP Tab. 17.
- Also found while building the tables: FP Sec. IV.B gives u = 0 for Sigma(72x3), but only y = 0 gives a closed set of 216 elements. FP Tab. 16 lists the angles of each element under words that do not follow Eq. 6, so the SU(2) angles here come from the polynomials of FP Eqs. 58-60. They diagonalize D(g) with V^dag = e^(+i beta Z) e^(+i theta Y), the opposite sign of FP Eq. 19.

## Roles of the Toffolis and the measured form

Each ccx of FP's Toffoli files gets a role from the bit run: compute (into a clean ancilla or a clean output qubit), erase (it returns its ancilla to 0), or in place (any other target). Under the report's rule a compute is an AND at 4 T. An erase is a measurement with a CZ fix-up at 0 T (arXiv:1709.06648). An in-place ccx is an AND into an idle clean ancilla, a CNOT and a measured erase, at 4 T. Most of FP's XAG circuits accumulate in place, so most ANDs are of the last kind.

Two layouts are counted. "fp" keeps FP's qubits, n_s ancillas reused. "fresh" gives every ancilla lifetime its own qubit. The gate list is the same.

## Results per squish (one group, one application)

AND-depth D_T and measurement layers D_M are ASAP counts in which gates on disjoint qubits share a layer. The angle circuits of one color squish act on the same group register. "serial" runs them one after another in FP's workspace. "parallel" runs them side by side on CNOT copies of g, and the deepest one sets the path. The ancillas are the largest at any one time. T/7 is the layer count the models use now.

| group, squish | FP T | ANDs (T at 4 T) | T/7 | ZX file T-depth | fp serial D_T / D_M (anc) | fp parallel D_T / D_M (anc) | fresh parallel D_T / D_M (anc) |
|---|---|---|---|---|---|---|---|
| Sigma(216x3) color | 18778 | 5210 (20840) | 2683 | 9490 serial, 1967 parallel | 4586 / 4148 (251) | 1295 / 1256 (1204) | 916 / 876 (6433) |
| Sigma(216x3) eig | 2252 | 570 (2280) | 322 | 1035 | 470 / 425 (150) | same | 208 / 137 (716) |
| Sigma(72x3) color | 5708 | 1563 (6252) | 815 | 2686 serial, 621 parallel | 1367 / 1239 (69) | 383 / 353 (406) | 236 / 197 (1960) |
| Sigma(72x3) eig | 637 in the file, 343 in Tab. 10 | 143 (572) | 49 | 270 | 99 / 88 (51) | same | 38 / 31 (186) |
| Sigma(36x3) color | 3124 | 751 (3004) | 446 | 1569 serial, 361 parallel | 648 / 562 (47) | 194 / 179 (283) | 109 / 93 (1033) |
| Sigma(36x3) eig | 214 | 29 (116) | 31 | 102 | 25 / 13 (23) | same | 25 / 13 (50) |

The smaller groups are in `counts.json`.

Three findings follow:

- At 4 T per AND with measured erasure these circuits are not cheaper than FP's printed T. The color squish of Sigma(216x3) is 20840 T against 18778. The ZX reduction already removes more than the measured erasure would, so the "x 2/7" bound on the saving does not apply to them.
- T/7 is not an upper bound on their depth. In FP's own workspace the color squish of Sigma(216x3) is 4586 AND layers plus 4148 measurement layers, against T/7 = 2683. Its Clifford+T form is 9490 T layers. The in-place XAG ANDs form long chains.
- Running the six angle circuits side by side brings the color squish to 0.5x of T/7 (1295 layers) with about 1200 ancillas, or to 0.34x (916) with about 6400. Both are far beyond the 100-200 ancillas of the Ch. 5 hop workspace.

## What the models would give

The projection is a scratch run. No model was edited. It substitutes the measured squish layers for T/7 in `ch05_qgp_transport.step_depth_2033` / `step_meas_layers_2033` and `ch06_collider.hop_layers_2033`. The model's six color squishes and six eigen-class squishes per link stay (3 fields x compute and inverse), and so do the flags.

| scenario | Ch. 5 campaign (yr) | Ch. 6 trend wall (yr) | Ch. 6 first result (days) |
|---|---|---|---|
| model now (T/7) | 206-640 | 1.88-27.3 | 13.2-192 |
| FP's workspace, measured form, angles serial | 262-809 | 2.59-34.7 | 18.2-245 |
| FP's Clifford+T as is, angles serial | 269-832 | 2.65-35.4 | 18.7-249 |
| angles in parallel, FP's qubits (about 1200 ancillas at Sigma(216x3)) | 209-651 | 1.90-27.5 | 13.4-194 |
| angles in parallel, fresh qubits (about 6400 ancillas) | 198-617 | 1.74-25.9 | 12.3-183 |

The squish is not what makes these campaigns long. Even the best case moves them by 4-7%, because the hop's controlled rotations and diagonalizers set its depth. Ch. 10 takes its T-depth from a factory.json schedule scaled by T count, and the hop's share of it cannot be split out, so it has no projection here. Its per-link squish layers are in the table above.
