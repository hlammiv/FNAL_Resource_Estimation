# 12C as the 2033 target: retuned Hamiltonian, gap, overlap, and the counts

## Answer

With these inputs the campaign fits five years, at the unfavorable ends too. The step is still extrapolated.
Status: items 1 to 3 (retune, gap, overlap). Not done: step bias beyond A = 4, spin dependence, Coulomb, 16O.

Update, card MD1223-98-1 (2026-12-25). The step was computed afterwards in `../c12_step_study` and `../c12_momentum_study`, and
`c12_target_inputs.json` now holds 0.004 MeV^-1 (0.003, 0.005). It held 0.003 (0.002, 0.005). Every exact case with A = 3 to 10 at
111 to 443 MeV stays inside the allowance at 0.004 (a third of the tolerance 0.02 since card R7-ch02-03, 2026-12-25; it was 0.0073), and the value for 12C is an estimate. The tables of this file,
`c12_target_counts.json` and `c12_target_counts.txt` were made with the earlier step and were not rerun. The hand count at the new step
is in `../c12_circuit/c12_circuit_counts_target.json` (`hand_table`): central 1.6e8 T per shot, 2.3e8 per accepted shot, 117 d and 1.2 yr.
Unfavorable ends together 3.1e8, 5.4e8, 272 d and 2.8 yr. The first results were 19 d and 44 d until card R6-ch02-02 (2026-12-25), which
set the first result to the tolerance 0.02 (43,822 accepted shots) and reran that file. Note of 2026-12-28: the paper's count is the built
circuit of `../c12_circuit` (600 LQ, potential layer 4,160 ANDs and 397 rotations, 2.1e7 T per shot). The 842-LQ hand count of this file is
the earlier record.

The model has the form of `../c12_refit_study`. Only the parameters changed (`hamiltonian.json`):
s = 0.3, s3 = 0.44 (was 0.40), c2 = -35.56 MeV, c3 = 19.35 MeV, t = 10.5794 MeV, a = 1.4 fm.

| 8^3, MeV | model | method | nature |
|---|---|---|---|
| 3H | -8.48 | exact, fitted | -8.48 |
| 4He | -28.32 | exact, fitted | -28.30 |
| 8Be | -58.3(1) | fixed node, 4 determinants | -56.50 |
| 12C | -92.4(5) | fixed node, 12 determinants | -92.16 |
| 12C - 3 x 4He | -7.4(5) | | -7.27 |
| 12C - (8Be + 4He) | -5.7(5) | both fixed node, not a bound | -7.37 |

s3 was chosen to put 12C at its physical energy, so its binding is an input and not a prediction. 8Be is still bound by about
1.6 MeV against two 4He on this volume, where nature has it unbound by 0.09. The stored energies -58.29(13) and twice -28.320 give
1.65(13). The rounded -58.3 and -28.32 of the table gave the 1.7 printed here before.

| input | central (unfavorable, favorable) | status |
|---|---|---|
| overlap squared | 0.57 (0.35, 0.74) | extrapolated from computed values |
| gap | 7.5 MeV (4, 11) | estimate, not a bound |
| step | 0.004 (0.003, 0.005) MeV^-1 | computed for exact cases with A = 3 to 10, estimated for 12C (`../c12_step_study`, `../c12_momentum_study`). Until 2026-12-25: 0.003 (0.002, 0.005), extrapolated in the earlier study |
| symmetric weight of the reference | 8.68e-5, 84 rounds | computed |
| potential layer | 10,176 ANDs, 1,488 rotations | construction-level count, not compiled |

The next table is the hand count at the earlier step, 0.003 (0.002, 0.005).

| case | LQ | T per shot | expected T per accepted shot | first result | campaign |
|---|---|---|---|---|---|
| central | 842 | 1.9e8 | 2.7e8 | 21 d | 1.4 yr |
| unfavorable ends together | 842 | 4.3e8 | 6.9e8 | 56 d | 3.6 yr |
| favorable ends together | 842 | 1.2e8 | 1.5e8 | 12 d | 0.79 yr |
| step 0.001, others central | 842 | 4.0e8 | 5.1e8 | 41 d | 2.6 yr |
| step 0.001, unfavorable overlap and gap | 842 | 7.9e8 | 1.2e9 | 93 d | 6.0 yr |

The last row is the one tested case that exceeds five years. One input at a time, the five-year limit is reached at an overlap squared of
0.12, a gap of 1.1 MeV, or a step of 0.00045 MeV^-1. With overlap and step at their unfavorable ends the limit on the gap is 2.5 MeV.
Script `c12_target_counts.py`, input `c12_target_inputs.json`, output `c12_target_counts.json` and `.txt`.

## 1. Retune

At each (s, s3) the pair (c2, c3) is fitted to 3H = -8.48 on 8^3 and 4He = -28.96 on 6^3 (`fits_target.jsonl`, from
`../c12_refit_study/fit_smeared.py`). Rounded, this gives 4He = -28.956 on 6^3 and -28.320 on 8^3 (`he4_L6.json`, `he4_L8.json`), and
3H = -10.574 and -8.477 (`h3.txt`). Fixed-node energies of all points run on 8^3 (`fn_target.jsonl`, `explore.sh`):

| s, s3 | determinants | 8Be | 12C |
|---|---|---|---|
| 0.1, 0.13 | 1 | -54.4 | -86.2 |
| 0.1, 0.16 | 1 | -49.7 | not run |
| 0.2, 0.24 / 0.27 / 0.29 | 1 | -60.3 / -60.3 / -55.7 | -101.6 / -88.8 / -76.8 |
| 0.25, 0.35 | 1 | -57.4 | -88.4 |
| 0.3, 0.42 | 1 / 3 / 8 | -60.2 / -59.9 / -59.3 | -95.7 / -96.3 / -94.8 |
| 0.3, 0.44 (frozen) | 1 / 4 / 12 | -59.4(5) / -58.3(1) / not run | -91.6(5) / -91.4(2) / -92.4(5) |
| 0.3, 0.44, overlap reference | 1 | not run | -91.0(1) |
| 0.3, 0.445 | 1 | -57.1 | -89.5 |

- The scan points use 600 walkers and short projections. Their errors are 0.5 to 2 MeV, larger than the `err` printed in the file.
  Errors quoted at the frozen point come from blocks of 0.1 MeV^-1 (`traces.py`, `traces.json`).
- s = 0.3 was kept because smaller s gives a smaller nucleus: the 12C point radius is 1.8 fm at s = 0.2 and 2.09 fm at
  s = 0.3 (mixed estimates). Nature has about 2.3 fm.
- Each fixed-node energy is an upper bound up to statistics and population bias. In sign-free neighbors the one-determinant 12C energy was high by
  0.5(2) and 1.9(3) MeV (`../c12_refit_study/calibrate_fn.jsonl`), so the true 12C may lie 1 to 2 MeV deeper.
- (0.3, 0.41) to (0.3, 0.45) were also compared at fixed determinants (`scan_s3.jsonl`): 12C moves by 1.8 MeV and 8Be by 0.5 MeV per 0.01 in s3.

## 2. Gap in the zero-momentum, cubic-scalar sector

`mix.py` and `mix.cpp` mix determinants projected on this sector. `basis.py` optimizes one determinant at a time and `cluster.py` adds
260 configurations of 8Be + 4He at different separations, a random subset of 1,021. Four pieces of evidence:

| evidence | gap (MeV) | nature |
|---|---|---|
| two lowest roots with 298 determinants, -89.0 and -78.2 (`logs/all12.log`) | 10.9 | difference of two upper bounds |
| fixed node with the nodes of the excited root, -84.8(9) with 8 determinants | 7.6(1.0) | estimate |
| breakup into 8Be + 4He, fixed-node energies | 5.7(5) | estimate of the threshold |
| the same plus the shift of the first scattering state, up to 3.6 | 5.7 to 9.3 | estimate |

The shift is the excited root minus the 8Be and 4He energies at the same level (-54.15 and -27.68, `logs/cl12.log`). None of these is a
bound on the gap. The excited fixed-node energy drifts from -85.1 to -82.9 with the start of averaging. The low end, 4 MeV, covers the
lower one-determinant 8Be energies and a scalar state below the breakup threshold by about 2 MeV. A state still lower is not excluded.

## 3. Overlap squared

The new reference is one determinant of three orbitals per species, optimized for the overlap (`overlap.py`,
`reference_orbitals_A12.npy`). Values are after projection on the sector (`ov_ref.json`, `ov_a.json`, `traces.json`):

| ground state from | its energy | new reference | committed reference |
|---|---|---|---|
| 4 determinants | -83.5 | 0.83 | 0.38 |
| 12 | -86.5 | 0.78 | 0.37 |
| 30 | -88.5 | 0.73 | 0.33 |
| 298 | -89.0 | 0.67 | 0.30 |
| linear trend to -92 | | 0.57 | 0.24 |
| fixed node, nodes of the new reference | -91.0(1) | 0.74(3) | not run |

- The committed reference was made for the old couplings and kept 0.35 as an estimate. The new one doubles the overlap.
- The node dependence is the spread between 0.57 and 0.74. The loss per MeV grows along the table, so the linear trend is not a lower limit.
  A more cautious route combines the 12-determinant state (0.78) with its overlap of 0.97(8) with the state of its own nodes. Taking 0.85 for the latter
  and adding the angles gives 0.40. The unfavorable end is set below that, at 0.35.
- The 20% precision asked for is not reached. The range is -39% and +30% around 0.57.
- Cost of the reference: its weight in the sector is 8.68e-5 (1.95e-4 before), thus 84 rounds and 8.2e7 T, 44% of the central shot.

## 4. Tests and open points

- `mix.py` reproduces the projected energy of one determinant from the earlier independent code (-79.4412 against -79.44, old couplings), and
  its gradient agrees with finite differences to 5e-6 relative. These two checks were run by hand and have no output file here.
- The step was extrapolated for the previous couplings from exact A = 3 and 4, and its A scaling was the least tested input left.
  `../c12_step_study` and `../c12_momentum_study` have since computed it with the frozen couplings for A = 3 to 10 and found no growth with A.
- The unfavorable ends are judgments from the evidence above and not confidence limits.
- Run order: fit, `basis.py`, `cluster.py`, `merge.py`, `overlap.py`, `overlap_ref.py`, `fnrun.py`, `traces.py`, `c12_target_counts.py`. `fnrun.py` and
  `explore.sh` need the compiled `fn.cpp` and `ed4t.cpp` of the earlier study. `B12.npz` and `B8.npz` hold the bases of 31 and 22 determinants.
