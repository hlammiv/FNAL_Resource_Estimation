# 12C on 8^3: the potential layer built as gates, and the shot recounted

## Answer
The hand count of `../c12_refit_study` is right and slightly high. Built as it was described, the potential layer has 9,816 ANDs
(counted by hand: 10,176), 1,488 controlled rotations (1,488) and 686 held ancillas (716).

A better circuit needs 4,160 ANDs and 397 rotations with 458 held ancillas. With the other parts of the shot rebuilt too, the central
shot falls from 1.9e8 to 2.7e7 T and the register from 842 to 600 LQ. The campaign falls from 1.7 yr to 0.22 yr. Of the factor 6.9,
the potential layer alone gives 1.5. The rest comes from the kinetic layer, the control, the filter and the reference (section 3).

| central case | hand count | best | compact | smallest |
|---|---|---|---|---|
| LQ | 842 | 600 | 289 | 175 |
| ANDs, rotations per potential layer | 10,176, 1,488 | 4,160, 397 | 7,382, 654 | 7,740, 654 |
| T per step | 9.3e4 | 2.8e4 | 4.7e4 | 4.9e4 |
| T per shot | 1.89e8 | 2.73e7 | 4.24e7 | 5.58e7 |
| of which reference, filter, evolution | 5.5e7, 1.3e8, 6.3e6 | 5.6e6, 2.0e7, 1.9e6 | 5.6e6, 3.4e7, 3.2e6 | 1.8e7, 3.5e7, 3.3e6 |
| time from T-count, from depth | 189 s, not scheduled | 27 s, 24 s | 42 s, 55 s | 56 s, 184 s |
| first result, campaign | 166 d, 1.7 yr | 22 d, 0.22 yr | 44 d, 0.45 yr | 189 d, 1.9 yr |

Status of the numbers: ANDs, rotations and ancillas of the layers are computed from gate lists. Shot totals are counted from them. The
overlap, gap, step and symmetric weight are inputs of the refit study, extrapolated or assumed there. They are not tested here.

Since card R6-ch02-02 (2026-12-25) the first result holds the campaign tolerance 0.02: both components at tau = 0.10 MeV^-1 with 95%
simultaneous coverage, 43,822 accepted shots (`SHOTS_FIRST` in `c12_circuit_counts.py`). It was 0.05 with 7,012 shots, so every first
result here is 6.25 times longer than before (3.5 d became 22 d for the best point). The three `.json` files were rerun and nothing else
in them moved. `../c12_refit_study` keeps 0.05, so its first results are 6.25 times shorter than the hand count column here.

At the best point the T-count limits the shot, by only 15%. The compact and smallest points are limited by depth. This rests on the
fan-out convention of `../2033_model_study/layer_schedule.py`. If a qubit may enter one non-Clifford gate per layer, the best point
is limited by depth: 130 s per shot, 88 d and 0.91 yr.

The counts do not depend on s, s3, c2, c3 or dt. These enter only the rotation angles. The frozen values of
`../c12_target_study/hamiltonian.json` (s3 = 0.44, c2 = -35.56, c3 = 19.35 MeV) give identical counts and pass the same tests.
The gap, overlap, step and weight used here are still those of the refit study, not of the retuned model.

## 1. The potential circuit
For each nucleon i, m_i and w_i count the others at distance 0 and 1, and W_ie counts nucleons j > i
at distance one from the site r_i + e.

    V = c2 sum_i [ m_i/2 + s w_i + s^2 sum_e W_ie ] + c3 sum_i [ C(m_i,2)/3 + s3 w_i m_i/2 + s3^2 C(w_i,2) + s3^3 sum_e C(W_ie,2) ]

- Each pair is processed once for the six W flags. A triple around a center is met once, at its smallest label.
- The two-body terms at d^2 = 2 and at (2,0,0) follow from the W counters. The counters p and a of the hand count are not needed.
- Coordinates are compared in Gray code without a subtraction: 2 ANDs per axis for |d| <= 1, 3 when |d| = 2 is also needed (exhaustive search).
- The eight flags of a pair j > i take 29 ANDs. The two flags for j < i take 11. The hand count has 61 for every ordered pair.
- Equal terms are added before the rotation, so one nucleon needs about 33 rotations (hand count: 62, then doubled by the control).
- A control qubit flips the sign of the phase. One rotation per term is then enough, not two.
- m_i is kept in two bits. This is exact on states that obey the exclusion principle, and the hand count assumes it too.
- Adding a phase into a 16-bit gradient register costs 60 T per bit against 24 T for a rotation (counted). It was not used here.

| layout, ANDs held at once | ANDs | rotations | held | T per layer | layers (12, 8, 4 rotations at once) |
|---|---|---|---|---|---|
| one pair, counters | 7,740 | 654 | 62 | 4.7e4 | -, 10,036, 11,657 |
| four pairs, counters | 7,382 | 654 | 172 | 4.6e4 | -, 5,206, 6,797 |
| one nucleon | 4,160 | 397 | 458 | 2.7e4 | 2,292, 2,583, 3,530 |
| batches of 1, 2, 2, 3, 4 nucleons | 4,229 | 264 | 851 | 2.4e4 | 1,722, 1,799, 2,323 |

T per layer uses 25 T per rotation. Two more layouts are in the `.json` file.
The batches point gives 972 LQ, 2.5e7 T per shot and 0.21 yr, a small gain for 372 more qubits.

## 2. The other parts
- Kinetic layer: 194 ANDs, 22 rotations, 504 T gates, 1.8e3 T (hand count 1.3e4). The Fourier transform on three bits is exact with 11 T.
  The 144 momentum rotations have three angles and are applied through Hamming weights (arXiv:1709.06648).
- Filter: with the sign control one branch runs forward and the other backward. Their relative evolution is the same product formula, so
  half the steps suffice. One extra step and one extra potential layer per filter cycle are included.
- Evolution: the Hadamard test needs control on the two current insertions only. The evolution is then not controlled. The T-count is the same.
- Orbital loader: 9 qubits, table lookup with a select-swap split (arXiv:1812.00954) and 12-bit angles added into a gradient register.
  One species step has 2,933 ANDs and 10 rotations (hand count: 4,599 rotations and 51 ANDs). Angle rounding costs less than 1e-5
  in overlap squared per species.
- Antisymmetrization: Algorithm 1 of arXiv:2509.07279, six U and three inverse U for three nucleons, as in the hand count. The rotation for
  the two-ancilla state is missing in the hand count, one per species. This is negligible.
- Amplification: 56 rounds, success 0.99995. The symmetric reflection averages over 512 translations and 48 cubic operations, 517 ANDs.
  The reflection about zero has 114 ANDs on 116 qubits.
- The hand count's loader in series would take about 105 s of depth per shot against 55 s of T-count (counted).

## 3. Where the factor comes from (central case)
| change, applied in order | T per shot |
|---|---|
| hand count | 1.89e8 |
| potential layer built, two rotations per controlled phase | 1.27e8 |
| kinetic layer built | 1.11e8 |
| one rotation per controlled phase | 9.5e7 |
| half the filter steps | 7.6e7 |
| reference by table lookup | 2.7e7 |

## 4. The table of the refit study, side by side (hand count / best point)
| case | T per step | T per shot | expected T per accepted shot | first result | campaign |
|---|---|---|---|---|---|
| central | 9.3e4 / 2.8e4 | 1.9e8 / 2.7e7 | 3.3e8 / 4.4e7 | 166 d / 22 d | 1.7 yr / 0.22 yr |
| unfavorable ends together | 9.4e4 / 2.8e4 | 4.3e8 / 6.4e7 | 8.8e8 / 1.2e8 | 445 d / 61 d | 4.6 yr / 0.62 yr |
| favorable ends together | 9.2e4 / 2.8e4 | 1.0e8 / 1.4e7 | 1.4e8 / 1.9e7 | 72 d / 9.1 d | 0.74 yr / 0.09 yr |
| step 0.001 | 9.4e4 / 2.8e4 | 4.6e8 / 7.0e7 | 6.9e8 / 9.9e7 | 343 d / 49 d | 3.5 yr / 0.50 yr |
| overlap ten times smaller | 9.3e4 / 2.8e4 | 2.2e8 / 3.2e7 | 2.3e9 / 2.8e8 | 1,179 d / 140 d | 12 yr / 1.4 yr |
| gap 1.1 MeV | 9.5e4 / 2.8e4 | 9.0e8 / 1.3e8 | 1.3e9 / 1.8e8 | 638 d / 92 d | 6.6 yr / 0.95 yr |

LQ is 842 / 600 in every row. The best point needs a logical error of 3.7e-9 per T in the central case (hand count 5.3e-10).
Walls take the larger of T-count and depth for each part of the shot, plus 0.1 ms per attempt.
## 5. Depth of one step (best point)
2,609 layers for 2.8e4 T, about 11 T per layer, with 12 rotations at once. The potential layer has 2,292 and the kinetic layer 317. An AND,
a T gate and a measured erasure take one layer each. A rotation takes 25, because its T gates are serial. Clifford gates take none.
The reaction layers inside a rotation synthesis are not added, as in the existing record.
## 6. Tests
`test_c12_circuit.py`, run with memory limited to 2 GB and one thread. 48 tests pass in 81 s with 0.16 GB.
- Phase of the 12-nucleon layer against the direct site sum: 4,000 configurations, 800 of them with four nucleons on each of three sites,
  2,400 more in boxes of side 2 to 4. Seven layouts, the hand count's included, three parameter sets. Largest difference below 1e-12.
  Every AND target starts at zero, every erased qubit equals its AND, and every ancilla ends at zero. A broken circuit fails.
- Pair flags on all 2^18 pairs of sites. All table entries of the three orbitals. All 24,576 group elements on 12 nucleons.
- State vector, gate by gate, with four-T ANDs, random measurement outcomes and the control in |+>: one symmetric step against the exact
  one, forward and backward. Three nucleons on a line and two in a plane. Also the loader, one species on 3-qubit orbitals and the cubic reflection.
- `C12_SLOW=1` adds larger state vectors: four nucleons on a line (12 s, 0.06 GB), two in three dimensions (255 s, 0.26 GB), the
  translation reflection (50 s, 0.35 GB) and three nucleons in a plane (296 s, 0.25 GB).
- Not done: three nucleons in a plane with the stored flags of the best point, which need 87 qubits (the simulator holds 62). That layout
  was run with three and four nucleons on a line and two in three dimensions.
- Not done, above 2 GB: a state vector with three nucleons in three dimensions, and the reflection with both group factors.
## 7. Not compiled, and open
- Rotations are counted by the synthesis fit and not turned into T sequences. Phase gradient states are counted as 48 rotations.
- Clifford gates, routing and fan-out are free here. One potential layer has 5.6e4 CNOTs. The depth verdict depends on this.
- The complete shot was never run as one circuit. The current insertions are counted. The 9-qubit loader was tested by its tables and
  angles, and gate by gate only on 3 and 4 qubits. The reflection was tested for each group factor, not for the product as a state vector.
- Overlap, gap, step and weight are not improved. They now dominate the uncertainty.
- A Hamiltonian of another form (spin dependence, Coulomb, longer range) needs new flags and a new count.

## 8. With the inputs of the target study (added 2026-12-24)
`python3 c12_circuit_counts.py ../c12_target_study/hamiltonian.json ../c12_target_study` writes `c12_circuit_counts_target.json`. It takes the overlap,
gap, step, the weight of the new reference (8.68e-5, thus 84 rounds, not 56) and its orbitals from `../c12_target_study`. The circuits are
the same. The two older `.json` files are reproduced unchanged.

Since card MD1223-98-1 (2026-12-25) the step of the target inputs is 0.004 MeV^-1 (0.003 to 0.005). It was 0.003 (0.002 to 0.005), and
the table below is the rerun. The rows at step 0.001 and at the favorable ends did not move. The gate lists keep the rotation angles of
step 0.003 (`parameters.dt` in the `.json` file, from `potential.py`). Only the number of steps follows the inputs. The counts and the
layers do not depend on the angles, and the model test builds both layers again at 0.004 to show it.

Since card R7-ch02-02 (2026-12-25) the three times of the target are 0.04, 0.10 and 0.20 MeV^-1, 10, 25 and 50 whole steps of 0.004
(`TAUS_TARGET` in `c12_circuit_counts.py`). The first was 0.05, 12.5 steps counted as 13. Only the campaign of the target file moved, by
0.1% (central 54.88 d to 54.83 d). In the table below one entry changes at two digits, 0.29 yr to 0.28 yr. The two older `.json` files
keep 0.05, 0.10, 0.20 and are unchanged.

| case | hand count, 842 LQ | best, 600 LQ | best, one non-Clifford gate per qubit and layer | compact, 289 LQ |
|---|---|---|---|---|
| central (overlap 0.57, gap 7.5 MeV, step 0.004) | 1.6e8 T, 1.2 yr | 2.1e7 T, 14.6 d (first result at 0.10, the chapter takes 0.04 and 14.4 d since 2026-12-29), 0.15 yr | 0.52 yr | 3.0e7 T, 0.30 yr |
| unfavorable ends together (0.35, 4 MeV, 0.003) | 3.1e8 T, 2.8 yr | 4.5e7 T, 36 d, 0.37 yr | 1.5 yr | 7.0e7 T, 0.73 yr |
| favorable ends together (0.74, 11 MeV, 0.005) | 1.2e8 T, 0.79 yr | 1.5e7 T, 9.2 d, 0.10 yr | 0.28 yr | 2.0e7 T, 0.19 yr |
| step 0.001 | 4.0e8 T, 2.6 yr | 6.0e7 T, 35 d, 0.37 yr | 1.7 yr | 9.5e7 T, 0.73 yr |
| step 0.001, unfavorable overlap and gap | 7.9e8 T, 6.0 yr | 1.2e8 T, 82 d, 0.84 yr | 4.1 yr | 1.9e8 T, 1.7 yr |
| gap 1.1 MeV | 6.0e8 T, 3.9 yr | 8.7e7 T, 53 d, 0.55 yr | 2.7 yr | 1.4e8 T, 1.1 yr |
| overlap ten times smaller | 2.0e8 T, 9.4 yr | 2.7e7 T, 103 d, 1.1 yr | 2.7 yr | 4.0e7 T, 2.1 yr |

T is per shot, then first result where given, then the campaign. Every case of the best and compact points fits five years, the two that
the hand count misses included. The loader was tested on the older orbitals. With the new ones only its table changes, and its angle rounding was
not rechecked.

## T layers and measurement layers of the best point (2026-12-25, card MD1223-97)

The layers above are the total of the schedule: an AND takes one T layer, its measured erasure takes one measurement layer, and a rotation
takes 25 T layers. The report keeps the two apart (D_T and D_M) and prints F* = N_T / D_T. `python3 c12_layer_split.py` reruns the schedule
of each part of the best point, checks the totals against `c12_circuit_counts_target.json` and writes `c12_layer_split_target.json`.

| part, fan-out allowed | T layers | measurement layers | total |
|---|---|---|---|
| potential layer | 1,922 | 370 | 2,292 |
| kinetic layer | 232 | 85 | 317 |
| step (one potential and one kinetic layer) | 2,154 | 455 | 2,609 |
| one species of the reference | 1,240 | 1,062 | 2,302 |
| symmetric reflection | 579 | 477 | 1,056 |
| zero reflection | 6 | 6 | 12 |

The deepest shot of the central case has D_T = 1,270,940 and D_M = 433,420, which sum to the 1,704,360 layers of the count file. Its
2.134e7 T give F* = 16.8. Over all layers the ratio is 12.5. At step 0.003 these were 1,600,502, 503,035, 2.563e7 T, 16.0 and 12.2. The
layers of the parts in the table do not depend on the step. The model `estimates/ch02_nu_nucleus.py` reads the split file.

The two insertions are the constant `ins = B(fix=16, dep=8)` of `c12_circuit_counts.py`. It holds at three units of lattice momentum
(332 MeV, card MD1223-98-1): the phases on the three bits of the coordinate are a controlled T cubed, S cubed and Z, which cost the same
8 T as the controlled T, S and Z of one unit. The constant is an estimate and the insertions are not part of the built gate lists.

Files: `circ.py` (builder, classical run, schedule), `potential.py`, `hand_layer.py`, `kinetic.py`, `prep.py`, `statevector.py`,
`c12_circuit_counts.py` with its three `.json` files, `c12_layer_split.py` with `c12_layer_split_target.json`, `test_c12_circuit.py`.
