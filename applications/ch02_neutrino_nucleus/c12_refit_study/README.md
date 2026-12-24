# A contact-type Hamiltonian that binds 12C on 8^3, and what one 2033 shot then costs

## Answer

Yes. At the chapter spacing a = 1.4 fm the on-site interaction must be given a range of one lattice spacing.
With rt(n) = rho(n) + s sum_nn rho(n') the model is

    H = K + sum_n [ (c2/2) :rt(n)^2: + (c3/6) :rt3(n)^3: ],   s = 0.3, s3 = 0.4, c2 = -35.52 MeV, c3 = 21.59 MeV, t = 10.5794 MeV.

It is SU(4) symmetric, diagonal in position, attractive in pairs and repulsive in triples. (c2, c3) are fitted to 3H and 4He.
s and s3 were selected by scanning A = 12, so the binding of 12C is an input and not a prediction. The refit of C, D and the
spacing alone gave no bound 12C at any of four spacings from 1.4 to 2.3 fm.

| 8^3, a = 1.4 fm, MeV | energy | method | nature |
|---|---|---|---|
| 3H | -8.48 (10^3: -8.10) | exact | -8.48 |
| 4He | -28.38 (10^3: -28.29(3)) | exact (10^3: Monte Carlo without nodes) | -28.30 |
| 8Be | <= -59.39(13) | fixed node, upper bound | -56.50 |
| 12C | <= -97.86(20) | fixed node, upper bound | -92.16 |
| 12C - 3 x 4He | <= -12.7(2) | 4He exact, thus a bound on the margin | -7.27 |
| 12C - (8Be + 4He) | -10.1(2) | both fixed node, not a bound | -7.37 |

- The first margin holds up to statistics and population bias. The second needs the true 8Be energy. In sign-free neighbors
  the A = 8 fixed-node error with one determinant is 2.3 and 4.4 MeV (section 3), below 10.1 MeV. Thus 12C is bound against
  both channels.
- The model overbinds. 8Be is bound by at least 2.6 MeV (nature: unbound by 0.09) and 12C is at least 5.7 MeV too deep. A
  slightly larger s3 would lower both. The point radii are also small: 1.06 fm for 4He and 1.97 fm for 12C (mixed estimates).
- One shot: 842 LQ, 1.9e8 T (unfavorable ends 4.3e8). First result 27 d (71 d). Campaign 1.7 yr (4.6 yr).
  Stage 1 had 160 LQ, 6.2e7 T, 9.2 d and 0.59 yr for a model in which 12C is not bound.

## 1. Why the on-site model fails, and what the literature did

Four nucleons fill a site, so an on-site attraction gives two 4He nothing to gain from contact except by nucleon exchange,
which Pauli blocking makes repulsive. Stage 1 found the same from the energies. Titles and journals below were checked on INSPIRE.
- Elhatisari et al., "Nuclear binding near a quantum phase transition", PRL 117, 132501 (2016), arXiv:1602.04539. Two actions
  with similar phase shifts give an alpha gas or a nuclear liquid. The strength and locality of the force decide.
- Lu et al., "Essential elements for nuclear binding", PLB 797, 134863 (2019), arXiv:1812.10928. SU(4) action at a = 1.32 fm
  with local smearing 0.061, nonlocal smearing 0.5 and two- and three-body terms. 3H is fitted, 4He comes out at -28.9 MeV.
- Shen et al., "Wigner SU(4) symmetry, clustering, and the spectrum of 12C", EPJA 57, 276 (2021), arXiv:2106.04834. A
  two-body force at a = 1.97 and 1.64 fm, with C0 and the local smearing fitted to 4He and 12C at nonlocal smearing 0.2.
- Contessi et al., PLB 772, 839 (2017), arXiv:1701.06516. Leading-order pionless theory, no evidence of a stable 16O.

Nonlocal smearing is not diagonal in position and would need another potential circuit. It was not tried here.

## 2. Families and every point tried

All couplings are fitted to 3H = -8.48 (8^3) and 4He = -28.30 (6^3) unless noted. Files: `fits.jsonl`, `fits_smeared.jsonl`,
`scan_fits.jsonl`, `vap_scan.jsonl`, `vap_smeared.jsonl`, `energies.jsonl`, `fn_scan.jsonl`, `fn_candidate.json`.

A. On-site C, D and the spacing. a = 1.4, 1.64, 1.97, 2.3 fm, with Q = 0 and with a four-body term Q = -D^2/|C| (sign free).
   No bound A = 8 or 12. With Q, the auxiliary-field A = 12 energies are 8.4(7), 4.0(5) and 2.8(1) MeV above three 4He at 1.4, 1.64 and
   1.97 fm, and 1.2 above at 2.3 fm. With Q = 0 only variational energies exist, 1.3 to 15 MeV above.
   These projections could be metastable, so this is strong evidence and not a proof. D = 0 at 1.97 fm puts 4He at -67 MeV.
B. Nearest-neighbor pairs C1 added to A, with Q = -D^2/|C + 6|C1||, sign free. Auxiliary-field energies on 8^3 at a = 1.97 fm:

| C1/t | A = 8 | A = 12 | 12C - 3 x 4He | 12C - (8Be + 4He) |
|---|---|---|---|---|
| -0.05 | -54.99(10) | -82.22(7) | +2.7 | +1.1 |
| -0.10 | -56.90(1) | -87.35(4) | -2.47(4) | -2.16(4) |
| -0.125 | -58.68(2) | -90.99(2) | -6.1 | -4.0 |
| -0.15 | -60.40(1) | -94.70(5) | -9.8 | -6.0 |
| -0.20 | -64.09(7) | -102.03(2) | -17.1 | -9.6 |

   At C1/t = -0.10 the 6^3 values agree (12C -87.29(1), 4He -28.291(3)), and so does dt = 0.002 (-87.40(4)). This is an exact
   demonstration of binding, but not a nucleus. Four nucleons sit on each of three adjacent sites with 95% occupation, the point
   radius is 1.42 fm, and twelve orientations lie within 0.7 MeV. At 1.64 fm (-0.15, -0.20) and 1.4 fm (-0.20) it is worse, with
   radii 1.22 and 1.04 fm. Fits at 1.97 (-0.4) and 1.4 (-0.3) did not converge. For these reasons family B is not used for the counts.
C. Smeared pairs and triples, a = 1.4 fm, no four-body term. Fixed-node energies on 8^3 with one determinant:

| s, s3 | 4He | A = 8 | A = 12 | 12C - 3 x 4He |
|---|---|---|---|---|
| 0.05, 0.05 | -27.9 | -50.2 | -80.0 | +3.8 |
| 0.1, 0.1 | -27.7 | -55.5 | -102.7 | -20 |
| 0.2, 0.2 / 0.3 / 0.4 | -27.6 / -27.8 / -27.8 | -59.1 / -48.5 / -45.5 | -113.3 / -72.5 / -63.6 | -30 / +11 / +20 |
| 0.3, 0.3 / 0.33 / 0.4 | -27.4 / -27.4 / -27.6 | -64.1 / -59.2 / -54.2 | -117.7 / -106.4 / -88.5 | -36 / -24 / -5.8(4) |
| 0.4, 0.4 and 0.6, 0.6 | -27.4, -27.3 | -62.1, -64.5 | -115.6, -119.2 | -33, -37 |

   (0.3, 0.4) was refitted with 4He = -29.04 on 6^3, which puts 8^3 at the physical value, and rounded. That is the candidate.
   (0.3, 0.38) was refitted too and not run. At a = 1.97 fm, s = s3 = 0.1 to 0.4 give variational A = 12 energies of -110 to
   -138, and (0.1, 0.3) gives -81.5. Eleven further fits at 1.64 and 1.97 fm have no A = 12 run. Smeared pairs with on-site
   triples collapse (-257 MeV at 1.97 fm, s = 0.1, and -218 at 1.4 fm, s = 0.05). A sign-free version with all k-body terms c2 (c3/c2)^(k-2)
   overbinds at s = 0.1, 0.2, 0.3: A = 12 is at -122, at most -133, and at -149 MeV (0.4 and 0.6 were fitted only).

The binding depends strongly on s3: from 0.33 to 0.4 the A = 12 energy moves by 18 MeV. This is the fine tuning the literature reports.

## 3. Methods, and how far to trust them

- `vap.cpp`: variational energy of determinants projected on zero momentum, optimized from up to 40 starts. An upper bound.
- `afmc.cpp`: auxiliary-field projection with real fields and det^4 weights, no sign. Families A with Q, B, and the sign-free C.
- `fn.cpp`: fixed-node projection in continuous time. An upper bound for its model. Needed for the candidate, which has a sign problem.
- Stage 1's weakness for dense states came from cluster nodes. The nodes here come from the optimized determinants. For the
  candidate, more determinants lower 12C from -93.4(3) (1) to -95.2(2) (3) and -97.9(2) (192), and 8Be from -58.0(2) to -58.0(2) and
  -59.4(1). 12C has not converged in the nodes. More would lower it further.
- Fixed node against exact auxiliary field in sign-free neighbors on 8^3: A = 8 is high by 4.4(3) and 2.3(3), A = 12 by 0.5(2) and 1.9(3)
  (`calibrate_fn.jsonl`).
- A lesson: from a poor start the auxiliary-field code gave A = 8 at C1/t = -0.2 as -54.82(1), 9 MeV too high with a tiny
  error, because the start was metastable (`energies_metastable_starts.jsonl`). Many variational starts are needed.
- Volume, one determinant: 12C - 3 x 4He is -10.3(3) on 6^3, -8.3(3) on 8^3 and -8.6(5) on 10^3.

## 4. Inputs for the counts

| input | central (unfavorable, favorable) | status |
|---|---|---|
| overlap squared | 0.35 (0.2, 0.6) | extrapolated |
| gap in the cubic-scalar, zero-momentum sector | 7 MeV (4, 10) | assumed |
| step | 0.003 (0.002, 0.005) MeV^-1 | extrapolated |
| symmetric weight of the determinant | 1.95e-4 | computed |
| potential layer | 10,176 ANDs, 1,488 rotations | construction-level count |

- Reference: one Slater determinant of three orbitals per species (`reference_orbitals_A12.npy`), three 4He in a triangle with sides of 2.4,
  2.4 and 2.8 fm. The zero-momentum, cubic-scalar component is amplified in 56 rounds, 5.5e7 T.
- Overlap squared: 0.65(8) with the fixed-node state of its own nodes. 0.67 with the 16-determinant state, which has 0.51(5) with
  its fixed-node state, thus about 0.34. The exact state is not known, so 0.35 is an estimate.
- Gap: configuration mixing gives the next scalar state 11 MeV up, and breakup starts at about 10 MeV. Neither excludes a lower
  scalar state. The orientation multiplet at 1.1 to 1.7 MeV (one determinant, variational) has other symmetry. It is removed by the symmetric reference.
- Step: exact 3H (6^3, 8^3) and 4He (4^3) give relative filtered biases of 0.6% to 1.3% at dt = 0.005 and tau = 0.2. Times 1.6
  for A (stage 1) and a static strength of at most 0.77, dt = 0.003 gives at most 0.006, inside the 0.0073 allowance.

## 5. Counts (4 T per AND, 1 us per T, one machine, 164,424 accepted shots)

| case | LQ | T per step | T per shot | expected T per accepted shot | first result | campaign |
|---|---|---|---|---|---|---|
| central | 842 | 9.3e4 | 1.9e8 | 3.3e8 | 27 d | 1.7 yr |
| unfavorable ends together | 842 | 9.4e4 | 4.3e8 | 8.8e8 | 71 d | 4.6 yr |
| favorable ends together | 842 | 9.2e4 | 1.0e8 | 1.4e8 | 12 d | 0.74 yr |
| step 0.001 | 842 | 9.4e4 | 4.6e8 | 6.9e8 | 55 d | 3.5 yr |
| overlap ten times smaller | 842 | 9.3e4 | 2.2e8 | 2.3e9 | 189 d | 12 yr |
| gap 1.1 MeV (symmetry not used) | 842 | 9.5e4 | 9.0e8 | 1.3e9 | 102 d | 6.6 yr |

The range costs a factor 4.7 in ANDs per potential layer (2,178 on site) and most of the extra qubits, 716 flags and counters
held while one nucleon is processed. Recomputing flags would trade qubits for ANDs. The potential identity behind the count agrees with
the site sum to 1e-14 on 200 random configurations.

## 6. Tests and open points

`tests.txt`: `afmc.cpp` agrees with exact A = 4 (2^3, 4^3) and A = 8, 12 (2^3), where A = 12 in the nn model stays high by 0.9(3).
The smeared A = 12 case needs beta = 8. One A = 4 run of family B on 6^3 from a Hartree-Fock start is noisy and off. `fn.cpp`
agrees with exact A = 4 (2^3, 4^3, 8^3) and lies above exact for A = 8 and 12. Overlap from ln Z for 4He on 6^3: 1.00(1), exact 0.992.
Not done: an exact A = 8 or 12 energy of the candidate, a direct gap, spin-dependent couplings (C_t, C_s) and Coulomb in the refit,
scattering lengths and phase shifts, 16O, the step bias for A > 4 or for 4He beyond 4^3, and a compiled potential circuit.
