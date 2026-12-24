# 12C on 8^3 as a 2033 target: first stage

2026-12-23. This folder replaces assumed inputs of `../first_quantized_scoping/` with calculations. Nothing in the paper,
`estimates/` or the tests was changed. No circuit was compiled.

## Result

1. The counts fit. With the computed inputs the A = 12 ground state on 8^3 needs 160 LQ and 6.2e7 T per shot. The first
   result takes 9 d and the campaign 0.6 yr. With every input at its unfavorable end the campaign is 1.9 yr.
2. The state is not 12C. With the chapter couplings our best A = 12 energy on 8^3 is -34.68(2) MeV and three separate 4He
   have -37.37 MeV. We find three alphas that repel each other in a periodic volume. The same holds on 4^3 and 6^3.
3. The assumed determinant reference fails. Its squared overlap is about 4e-5, or 7e-3 after momentum projection, against
   the assumed 0.1. A cluster reference at zero momentum has 0.21 and makes the counts above possible.
4. A 12C target thus needs a different Hamiltonian first. The counts do not carry over to it unchanged.

## Model

H = sum_i 6t - t (hops) + C (pairs on a site) + D (triples on a site), with t = 10.5794, D = 126.95409 MeV and
C = (C_t + C_s)/2 = -87.91096 MeV. This is the chapter model with its spin-dependent part dC sum SWAP, dC = -5.715 MeV,
averaged over spin and isospin (SU(4)). For 3H, 4He and any A = 4n SU(4) singlet the first-order spin term is zero.
The second-order part is computed for A = 3 and 4 and is missing for A = 8 and 12.

| nucleus, lattice | SU(4) average E0 (MeV) | full model E0 (MeV) | spin shift |
|---|---|---|---|
| 3H 4^3, 6^3, 8^3 | -14.790, -8.041, -5.945 | -15.123, -8.482, -6.448 | -0.33, -0.44, -0.50 |
| 4He 4^3, 6^3, 8^3 | -25.697, -14.982, -12.457 | -26.245, -15.645, not computed | -0.55, -0.66 |

Physical 4He has -28.3 MeV, so the chapter couplings underbind it on 8^3.

## a. Binding

Why no auxiliary-field projection. A positive on-site field decomposition needs moments m_n = exp(-dt V(n)) that satisfy
the Hankel condition. For small dt that requires a four-body on-site term of at most -D^2/|C| = -183 MeV. The model has
none. The repulsive three-body term thus breaks positivity even for A = 4n. The dropped spin term is not the cause.
We used coordinate-space Green's-function Monte Carlo instead (`gfmc.cpp`). It is free of a sign problem for A = 3 and 4.
For A = 8 and 12 it uses the fixed-node approximation, which gives an upper bound for the SU(4) model.

Hartree-Fock binds nothing. The best energies on 8^3 are -1.03 (4He, uniform), +18.8 (A = 8) and +35.5 MeV (A = 12).

| lattice | A = 8, fixed node | two 4He | A = 12, fixed node | three 4He | A = 12 minus three 4He |
|---|---|---|---|---|---|
| 4^3 | -29.2(2) | -51.39 | -28.28(7) | -77.09 | +48.8 |
| 6^3 | -24.91(3) | -29.96 | -32.90(5) | -44.95 | +12.0 |
| 8^3 | -23.921(5) | -24.91 | -34.684(14) | -37.37 | +2.69 |

- Fixed-node error on 8^3. Releasing the nodes for 0.3 MeV^-1 changes the A = 12 energy by less than about 0.3 MeV
  (one standard error, average sign 0.49). For A = 8 and 0.2 MeV^-1 the change is below about 0.1 MeV. Binding would need 2.7 MeV.
- Limit of this statement. A compact state with little overlap with the cluster trial state would not show up in such a
  short release. On 2^3, where exact energies exist, the fixed-node energy is 2.9 MeV high for A = 8 and 16 MeV high for
  A = 12, so the method is poor for dense states. The dense 4^3 row can be off by tens of MeV for the same reason.
  Unbound is thus strong evidence and not a proof.
- The spin term lowers three alphas and A = 12 by similar amounts. We expect it to cancel in the difference. Not computed.

## b. Overlap with the ground state on 8^3

w_T, the weight of the trial state in the fixed-node ground state, comes from the decay of the projection amplitude against
Euclidean time. It is 0.99(1) for A = 8 and 0.95(2) for A = 12. The other overlaps are ratios on the same walkers.

| reference | 4He | A = 8 | A = 12 | zero-momentum weight (A = 12) | A = 12 after projection |
|---|---|---|---|---|---|
| Hartree-Fock determinant | 0.057 (exact) | 9(4)e-4 | 4(3)e-5 | 5.3e-3 | 7(5)e-3 |
| three localized Gaussians per species, b^2 = 1.2 | 0.0095(5) | 3(1)e-4 | 8(5)e-6 | 3.1e-3 | 3(2)e-3 |
| plane waves | 0.057 (exact) | 7(6)e-4 | below 1e-6 | 1 | below 1e-6 |
| hub clusters | 0.632 (exact) | 0.34(2) | 0.208(9) | 1 | 0.208(9) |

The A = 8 column was run with w_T = 0.95. Its values should be multiplied by 1.04.

Hub clusters. In each alpha nucleon 4 is uniform over the lattice and nucleons 1 to 3 sit at offsets drawn from one real
orbital phi (`hub_orbital_L8.npy`). The product of three such alphas is antisymmetrized in each species. We use 0.20 with
0.10 as the unfavorable end, for the missing spin term (3H: 0.965, 4He on 6^3: about 0.99 per nucleus) and the nodes.

## c. Gap

The filter acts at total momentum zero. The first excited states there are two alphas moving against each other. The exact
4He dispersion on 8^3 is 1.249 MeV at one momentum unit, so free alphas give 2.50 MeV. An effective three-boson model
(`alpha_gas.py`) with the repulsion fixed by the A = 8 energy gives 3.2 to 3.8 MeV for two repulsion shapes. It predicts
+3.1 to +3.3 MeV for A = 12 against three alphas, where the projection gives +2.69. We use 3.5 MeV, with 2.5 MeV
as the unfavorable end. This is a model value and not a direct projection result. Without momentum projection
the gap falls to about 1.2 MeV or less.

E0 is known to about 1 MeV here (nodes and spin term), and the filter needs about 0.35 MeV. A coarse energy scan with the
filter itself is needed. About 2e4 attempts should do, against 8e5 in the campaign. That is an estimate and is not in the counts.

## d. Momentum projection

- Determinants: a momentum measurement costs 216 rotations, 72 ANDs and 432 T, about 6e3 T (`momentum_measurement`). The
  Slater step is repeated 1/(zero-momentum weight) = 190 times, 1.8e8 T per filter attempt.
- Hub clusters: total momentum is zero by construction, at no cost. One application takes nine loaders of 511 rotations,
  27 modular coordinate additions (54 ANDs) and controlled permutations (81 ANDs). The antisymmetric component has weight
  1.89(4)e-3, so amplitude amplification needs 18 rounds. Total 1.7e5 rotations, 7.9e3 ANDs, 4.2e6 T, all in the 160 LQ.

## e. Product-formula step

H_eff = H + dt^2 W. In the ground state <W> = -<[V,[V,K]]>/24, which has a simple Monte Carlo estimator. Biases below are at
tau = 0.20 MeV^-1. "Shifted" uses the ground-state energy of the same product formula as reference phase. "Filtered"
also starts from the state that a filter built from the same steps prepares, which is the case that applies here.

| case | \|C\| | chapter definition, dt 0.002 | shifted, dt 0.002 | filtered, dt 0.005 | <W> (MeV^3) |
|---|---|---|---|---|---|
| 3H 4^3 | 0.346 | 0.00482 | 0.00121 | 0.00971 | 1.30e4 |
| 3H 6^3 | 0.649 | 0.00731 | 0.00192 | 0.01717 | 1.14e4 |
| 3H 8^3 | 0.815 | 0.00847 | 0.00105 | 0.01585 | 1.21e4 |
| 4He 4^3 | 0.326 | 0.00574 | 0.00056 | 0.00430 | 1.99e4 |
| 4He 6^3 | 0.544 | 0.00858 | 0.00082 | not run | 1.80e4 |

- Most of the chapter-style bias is a common energy shift. It grows with A. <W> on 8^3 is 1.84e4 (4He), 3.8e4 (A = 8) and
  5.8e4 (A = 12), all SU(4). A filtered state carries the same shift, so it cancels when E0 is taken from the filter.
- A scaling with exact states exists only on 2^3. The shifted bias divided by |C| at dt = 0.005 is 0.033, 0.031 and 0.052
  for A = 4, 8 and 12. No A = 6 value was obtained.
- Extrapolation to A = 12 on 8^3. The static strength is S(q) = 0.192, so |C| is at most 0.192. The filtered relative bias of
  3H is 0.019 to 0.028 at dt = 0.005. Times 1.6 for the growth from A = 4 to 12 this gives at most 0.0055 at dt = 0.004,
  inside the 0.0073 allowance. We use 0.004, with 0.0025 as the unfavorable end. This is an extrapolation.
- The rigorous bound still needs dt = 1.8e-5, and with it the count is 1.4e10 T per shot and does not fit.

## f. Counts (4 T per AND, 1 us per T, one machine, 164,424 accepted shots)

| input | assumed before | now (unfavorable end) | T per shot | campaign with this change alone |
|---|---|---|---|---|
| all assumed | | | 2.0e8 | 2.4 yr |
| overlap squared, determinant with momentum measured | 0.1 | 7e-3 | 2.6e8 | 88 yr |
| overlap squared, hub clusters | 0.1 | 0.20 (0.10) | 1.9e8 | 1.7 yr |
| gap (MeV) | 4.44 | 3.5 (2.5) | 2.5e8 | 3.0 yr |
| step (MeV^-1) | 0.001 | 0.004 (0.0025) | 4.9e7 | 0.6 yr |

| all inputs together | LQ | T per shot | first result | campaign |
|---|---|---|---|---|
| product formula, central | 160 | 6.2e7 | 9.2 d | 0.59 yr |
| product formula, unfavorable ends | 160 | 1.4e8 | 29 d | 1.9 yr |
| product formula, step kept at 0.001 | 160 | 2.4e8 | 32 d | 2.1 yr |
| GQSP, central | 224 | 1.3e8 | 48 d | 3.1 yr |
| GQSP, unfavorable ends | 224 | 1.9e8 | 144 d | 9.3 yr |

Five years allow, one at a time, an overlap squared down to 0.015, a gap down to 0.36 MeV or a step down to 4.1e-4 MeV^-1.

Signal. The chapter tolerance of 0.02 is at least 10% of the A = 12 correlator, because S(q) = 0.192. The elastic part is
not computed. Holding the chapter's 9% of the inelastic part needs at least 1.35 times the shots, and more if part of S(q) is elastic.

## Files and rerun

`gfmc.cpp`, `ed4.cpp` and `ed4q.cpp` build with `g++ -O3 -march=native -ffast-math -fopenmp`. Put the binaries and the
`psi4_L{L}.bin` files in one scratch folder DATA. The L = 8 file is 0.5 GB and is not stored here.

    ./ed4 8 -87.91095963 126.95408872 90 psi4_L8.bin          # also L = 2, 4, 6
    ./ed4q 8 -87.91095963 126.95408872 80 1 0 0
    ./gfmc L=8 n=3 psi4=psi4_L8.bin pars=pars_A12_L8.txt walkers=2000 eq=1000 vmc=100 beta=3 eqbeta=1.5 ET=-35.3 reps=6 \
           release=0.2 nrel=10 drel=0.02 seed=12 dumpv=v12.bin dumpm=m12.bin      # n=2, pars_A8_L8, tag 8 and n=1, tag 4
    ./gfmc L=8 n=3 psi4=psi4_L8.bin pars=pars_A12_L8.txt walkers=2000 eq=1000 vmc=60 beta=1.2 eqbeta=0.8 ET=-34.7 reps=4 \
           release=0.3 nrel=40 drel=0.03 seed=77
    bash run_boxes.sh DATA
    python3 overlaps.py DATA 3 pars_A12_L8.txt 12 0.95 0.02 ; python3 structure.py DATA
    python3 hub_reference.py DATA 4 6 8 ; python3 alpha_reference.py DATA 4 6 8 ; python3 hartree_fock.py
    python3 alpha_gas.py 8 1.24856 0.992 0.005 ; python3 triton_su4_check.py ; python3 ed2cubed.py ; python3 trotter_2cubed.py
    python3 trotter_fewbody.py 3 8 0.01 0.005 0.004 0.002 ; python3 trotter_filtered.py 3 8 0.01 0.005     # and the other A, L
    python3 c12_counts.py                                     # reads c12_inputs.json, a few seconds

`gfmc_runs.json` holds every Monte Carlo run quoted, with its seed. The longest run took about 20 minutes on five threads.

## Checks

- `ed4` gives -36.9723 MeV for 4He on 4^3 at the 2028 couplings, the value of the earlier scoping run.
- `trotter_fewbody.py` reproduces the chapter's 3H energies and its biases 0.00205, 0.00395 and 0.00731.
- GFMC against exact values. 3H 6^3: -8.061(14) against -8.041. 4He 4^3: -25.61(3) against -25.697. 4He 6^3 from a perturbed
  trial state: -15.04(2) against -14.982. The last two are off by 2.4 and 3 standard errors.
- Population size. For 4He on 6^3 from a poor trial state (local-energy spread 40 MeV) the energy is high by 0.50 at 400
  walkers and 0.16(9) at 2,000. For A = 12 on 8^3 (spread 8 MeV) 250, 1,000 and 2,000 walkers give -34.66(3), -34.65(2) and -34.68(1).
- <W>: 1.911e4 by Monte Carlo against 1.905e4 exact (4He 4^3, SU(4)). dt^2 <W> gives the measured 3H energy shift to 0.1%.
- Overlap estimator on 4He 8^3: hub 0.642(5) against 0.632 exact, uniform 0.064(8) against 0.057.

## Not checked, and what the rest needs

- A Hamiltonian that binds 12C at A = 12 on 8^3. This comes first. Overlap, gap, step and counts must then be redone.
- The spin-dependent term for A = 8 and 12, 4He on 8^3 in the full model, and any compact trial state.
- A direct gap from projection, with excited trial states, and E0 to 0.3 MeV.
- The elastic form factor and inelastic strength for A = 12. No exact reference for the correlator exists.
- A compiled circuit for the hub preparation, its antisymmetrization and the momentum measurement, and a T-depth. All
  walls are serial T-counts. The filter schedule is the one of the scoping study and its cycle factor is still quoted from memory.
