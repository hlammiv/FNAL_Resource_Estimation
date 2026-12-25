# 12C on 8^3: the step of the product formula with the frozen Hamiltonian

Note of 2026-12-25, after this study: the model adopted the step 0.004 (0.003 to 0.005) at three units of lattice momentum (332 MeV), following `../c12_momentum_study`. There exact 3H is outside the allowance at 0.005, and every exact case is inside at 0.004. The numbers below are this study's own, at one unit of momentum. `rerun_counts.py check` now reproduces the count of the adopted step, not the 2.56e7 T, 2.71 d and 0.175 yr quoted in section 7. The Monte Carlo errors quoted here are low by a factor of 1.2 to 1.6 (see section 2 of the README of `../c12_momentum_study`). Second note of 2026-12-25 (card R7-ch02-03): the model and `../c12_momentum_study` now allow a third of the tolerance, 0.02/3 = 0.0067. This study keeps its 0.0073 (`ALLOWANCE` in `model.py`, `step_result.json`) as a stored record. At 0.0067 exact 3H on 6^3 is outside at 0.005 (bias 0.0073), so the central step of this study would be 0.004, the step the model uses, and every exact case stays inside there (largest 0.0060).

## Answer

The step can be 0.005 MeV^-1 in place of 0.003. Every exact case computed here with the frozen couplings (A = 3 to 10) stays inside
the 0.0073 allowance at 0.005 for all times up to 0.2 MeV^-1, and the estimate for 12C on 8^3 is below the exact values of the triton.
The 12C number is an estimate. It is not a bound. All of this is for the filtered definition, which is what the circuit measures.
With the exact state and the exact E0 in the phase (the chapter definition) the same step gives 0.011 to 0.028 for 3H and 4He.
The 12C estimate alone would allow 0.0082 (unfavorable) to 0.0138 (central). Steps above 0.00625 were not run.

| step, MeV^-1 | value | basis |
|---|---|---|
| central | 0.005 | computed for A = 3 to 10 (largest exact bias 0.00728 at this step, 3H on 6^3). Estimated for 12C: bias 0.0010, and 0.0027 at the unfavorable end of the estimate |
| unfavorable | 0.004 | estimated. Allows a coefficient of 456 MeV^2, 1.6 times the largest exact one and 4.2 times the unfavorable 12C estimate |
| favorable | 0.00625 | estimated. The largest step at which the dt^2 law was computed. The central 12C estimate gives 0.0015 there and the unfavorable one 0.0042. 3H is outside (computed) |

The bias is |C_dt(tau) - C(tau)| for J = (1/Z) sum_p exp(i q x_p), so C(0) is the static strength S <= 1 and 0.0073 is an absolute
number, as in the chapter. Below c = bias/dt^2 in MeV^2 for the filtered definition, and c_max is its largest value for tau <= 0.2.
The largest step inside the allowance is sqrt(0.0073/c_max).

| exact case | E0, MeV | S | elastic part of S | c(0.05) | c(0.1) | c(0.2) | c_max | largest step | chapter c(0.2) | shifted c(0.2) |
|---|---|---|---|---|---|---|---|---|---|---|
| 3H 6^3 | -10.57 | 1 | 0.659 | 55 | 137 | 291 | 291 | 0.0050 | 459 | 205 |
| 3H 8^3 | -8.48 | 1 | 0.815 | 38 | 95 | 190 | 190 | 0.0062 | 633 | 83 |
| 4He 4^3 | -40.63 | 0.688 | 0.525 | 60 | 95 | 162 | 162 | 0.0067 | 597 | 135 |
| 4He 6^3 | -28.96 | 0.878 | 0.811 | 39 | 55 | 69 | 71 | 0.0102 | 1128 | 34 |
| 3H 3^3 | -37.81 | 1 | 0.481 | 36 | 95 | 227 | 227 | 0.0057 | 242 | 172 |
| 4He 3^3 | -69.81 | 0.616 | 0.416 | 44 | 62 | 113 | 113 | 0.0080 | 410 | 62 |
| A = 4 on 2^3 | -154.29 | 0.555 | 0.333 | 30 | 32 | 60 | 60 | 0.0110 | 73 | 6 |
| A = 6 on 2^3 | -167.72 | 0.227 | 0.032 | 21 | 43 | 125 | 125 | 0.0076 | 423 | 111 |
| A = 8 on 2^3 | -108.63 | 0.110 | 0.070 | 40 | 110 | 220 | 220 | 0.0058 | 902 | 231 |
| A = 10 on 2^3 | +175.11 | 0.084 | 0.023 | 89 | 152 | 131 | 160 | 0.0068 | 550 | 138 |

| 12C on 8^3, estimated | central | unfavorable |
|---|---|---|
| c_max, MeV^2 | 38 | 108 |
| largest step inside the allowance | 0.0138 | 0.0082 |
| bias at 0.005, tau = 0.2 | 0.0010 | 0.0027 |
| bias at 0.00625, tau = 0.2 | 0.0015 | 0.0042 |

Combined count of `../c12_circuit` (best point, 600 LQ, one machine, serial shots) with the step changed and nothing else:

| case | step | T per shot | first result | campaign |
|---|---|---|---|---|
| central, committed | 0.003 | 2.56e7 | 2.7 d | 0.175 yr |
| central, this study | 0.005 | 1.88e7 | 2.1 d | 0.136 yr |
| central, unfavorable step only | 0.004 | 2.13e7 | 2.3 d | 0.150 yr |
| central, favorable step only | 0.00625 | 1.68e7 | 1.9 d | 0.125 yr |
| unfavorable ends together, committed | 0.002 | 6.24e7 | 7.5 d | 0.484 yr |
| unfavorable ends together, this study | 0.004 | 3.55e7 | 4.7 d | 0.305 yr |
| favorable ends together, committed | 0.005 | 1.54e7 | 1.5 d | 0.095 yr |
| favorable ends together, this study | 0.00625 | 1.40e7 | 1.4 d | 0.089 yr |

Changes against the suggested program:

- The connected first moment <J+ (W - <W>) J>/<J+ J> was derived, checked and evaluated. It is a poor predictor on 3H and 4He
  (section 4), so it is not used. The 12C estimate rests on a split of the bias into the elastic line and the rest (sections 5, 6).
- The filter is a two-sided Gaussian window in powers of the step. The step sizes are 0.05/k (0.00625 to 0.002) so that the time grid is hit exactly.
- Exact 4He on 8^3 and A = 12 on 2^3 were started and stopped (section 7). Open-shell boxes on 3^3 were not finished.

## 1. Definitions and the first-order theory

S(dt) = exp(-i V dt/2) exp(-i K dt) exp(-i V dt/2) = exp(-i H_eff dt), H_eff = H + dt^2 W + O(dt^4),
W = [V,[V,K]]/24 - [K,[K,V]]/12. Three biases against the exact correlator, as in `../first_quantized_scoping`:

- chapter: exact ground state, exact E0 in the phase.
- shifted: exact ground state, phase taken from the product formula on the ground state.
- filtered: eigenstate of S(dt) next to the ground state, and its own phase. This is what the circuit measures.

Facts used below, each checked numerically (`test_step.py`):

- In an eigenstate <W> = <W_a>, W_a = -[V,[V,K]]/24. W_a has only one-hop matrix elements, +t (V' - V)^2/24.
- H_eff = U (H + dt^2 W_a) U^+ + O(dt^4) with U = exp(dt^2 [K,V]/12). The remainder falls by 16 when the step is halved (dense A = 3).
- Thus the filtered correlator is the exact correlator of H' = H + dt^2 W_a with the current J' = J - dt^2 [[K,V],J]/12.
  Without the change of the current only part of the bias is reproduced (less than 80% in the dense test).
- With C(tau) = sum_m A_m exp(-i omega_m tau), the bias per dt^2 is D(tau) = sum_m (a_m - i tau A_m dw_m) exp(-i omega_m tau),
  where a_m and dw_m are the changes of the strengths and of the excitation energies per dt^2.

## 2. Exact few-body biases (computed)

`fewbody_exact.py` (relative coordinates, FFT kinetic term, output `fewbody_exact.jsonl`): 3H on 6^3 and 8^3, 4He on 4^3 and 6^3,
six step sizes (four for 4He on 6^3), nine times from 0 to 0.2. The eigenstate of the step has a residual below 1e-6 in every case.

- dt^2 law: c changes by less than 0.3% between 0.00625 and 0.002 for 3H on 6^3 and 4He on 4^3, by 1.0% for 4He on 6^3 and by 1.3% for 3H on 8^3.
  The energy shift of the eigenstate is dt^2 <W> to 0.3%.
- The bias grows with tau and is largest at 0.2, except for 4He on 6^3 where it levels off at 0.175.
- The filtered bias is below the chapter one in every case, by 1.6 to 16 at tau = 0.2. The common energy shift is the larger part of the chapter bias.
- The largest steps inside the allowance are 0.0050 (3H, 6^3), 0.0062 (3H, 8^3), 0.0067 (4He, 4^3) and 0.0102 (4He, 6^3).
  The triton is the binding case because all of its strength moves when the proton is struck (S = 1, a third of it inelastic on 6^3).

## 3. A scaling with exact states (computed)

`boxes_exact.py` (species tensor, zero-momentum projection, or one nucleon at the origin, output `boxes_exact.jsonl`).
The three codes agree on E0, S, <W> and the biases for the cases they share.

- 2^3: A = 4, 6, 8, 10 give c_max = 60, 125, 220, 160. There is no steady growth with A. The largest step inside the allowance stays between 0.0058 and 0.0110.
  These boxes are far denser than a nucleus (<W_a> = 7.1e4 MeV^2 at A = 8 against 1.4e4 for 12C on 8^3), and A = 10 is at +175 MeV.
  The dt^2 law holds to 8% (A = 6) and 14% (A = 8) between 0.00625 and 0.003. A = 10 was run at 0.005 only, with an eigenstate residual of 1e-4, good to about 10%.
- 3^3: 3H and 4He give 0.0057 and 0.0080.
- Volume at fixed A: for 4He c_max falls from 162 (4^3) to 71 (6^3), for 3H from 291 (6^3) to 190 (8^3). The inelastic strength falls with q.
- The factor 1.6 of the earlier estimate is not supported and not needed: no exact case from A = 3 to 10 has a coefficient above the triton's.

## 4. The first-moment estimator (derived, validated, not used)

The suggested estimator is M = <J+ (W - <W>) J>/<J+ J>, the first moment of W in phi = J psi. The eigenstate identity does not hold in phi.
Writing W = W_a + W_b with W_b = -[H,[H,V]]/12 gives <J+ W_b J> = Re <J+ [K,V] [K,J]>/6, a two-hop local estimator. The operator form
and the local form agree to 1e-10 (exact states), and `wmc.cpp` reproduces every local estimator of a trial state within errors.

| case | M S, MeV^2 | mean growth of c per unit tau, (c(0.2) - c(0))/0.2 |
|---|---|---|
| 3H 6^3 | -93 | 1457 |
| 3H 8^3 | -30 | 951 |
| 4He 4^3 | +41 | 572 |
| 4He 6^3 | +241 | 193 |

M is a poor predictor: it is 14 to 32 times too small for 3H and for 4He on 4^3, and it has no fixed sign. V commutes with J, so J psi carries nearly
the ground-state <W>. The shift of the excited states enters M together with off-diagonal terms that cancel it at tau = 0 and dephase later.
The Monte Carlo value of M is also unreliable: on 4He 4^3 the variational, mixed and extrapolated values are +152, +59 and -33 against the exact +60.
For 12C the W_a part of M is -130(1) (mixed) and the two-hop part has a variance too large to give a number.

## 5. What the bias is made of (computed for 3H and 4He)

`elastic_shift.py` computes the elastic term of D(tau) exactly from the ground states at total momentum 0 and q (output `elastic_shift.jsonl`):
A_el and omega_el, the change a_el of the elastic strength (a part at fixed current and a part from the change of the current), and the
change dw_el of the recoil energy. The rest of the exact bias is the inelastic part.

| per dt^2, MeV^2 | a_el, fixed current | a_el, current | dw_el | elastic part at 0.2 | inelastic part at 0 and 0.2 | total at 0.2 |
|---|---|---|---|---|---|---|
| 3H 6^3 | -91 | -14 | +845 | 153 | 105, 165 | 291 |
| 3H 8^3 | -80 | -10 | +328 | 105 | 90, 117 | 189 |
| 4He 4^3 | -39 | -34 | +802 | 111 | 25, 55 | 162 |
| 4He 6^3 | -23 | -23 | +125 | 51 | 16, 22 | 69 |

- The elastic line carries half or more of the bias. The product formula makes the nucleus slightly larger (the elastic strength falls)
  and changes its recoil energy. dw_el is the change of the mass of the nucleus on the lattice per dt^2.
- dw_el = c_w (1 - cos(q/A)) <W_a> with c_w = 0.5 to 4.7. The boost per nucleon is q/A, which is why the term is small for 12C.
  c_w is largest where the nucleus feels the volume (3H, and 4He on 4^3) and smallest for 4He on 6^3.
- The current part of a_el is bounded by 2 sqrt(A_el) |j1 psi|, j1 = -[[K,V],J]/12. It uses 0.23 to 0.65 of the bound.
- The inelastic part grows from its static value by k_in tau S_inel w1 with k_in = 0.24 to 0.87, where S_inel = S - A_el and w1 = <W_a>/A.
- Adding the magnitudes of the elastic and inelastic parts overstates the exact bias at 0.2 by 3 to 17% and by up to a factor 5.0 at earlier times.

## 6. 12C on 8^3 (fixed-node Monte Carlo inputs, estimate)

`wmc.cpp` is a variational and fixed-node Green's function Monte Carlo in continuous time with the potential, trial state and Jastrow factor of
`../c12_refit_study/fn.cpp`. The trial state is the reference determinant of `../c12_target_study` with its 48 cubic images (`make_trials.py`).
Runs: `run_mc.py`, raw lines in `mc_runs/`, combined by `collect_mc.py` into `mc_summary.json`. 1,000 to 2,000 walkers, projection time 1.0 to 2.0 MeV^-1.
Estimators: <W_a> by the extrapolated estimator and by Hellmann-Feynman from runs with H + lam W_a at lam = +-2e-4 MeV^-2, the static strength by
forward walking, the elastic strength from a single exponential through the Euclidean correlator of J at 0.15 to 0.5 MeV^-1, and the responses
of all of these to lam.

Against exact 4He (no nodes, so the projection is exact):

| 4He | E0 | <W_a> extrapolated, Hellmann-Feynman | S | elastic strength | recoil energy | dS/dlam, fixed current | current part of dS/d dt^2 |
|---|---|---|---|---|---|---|---|
| 4^3 exact | -40.63 | 5492 | 0.688 | 0.525 | 8.02 | -26.2 | -21.2 |
| 4^3 Monte Carlo | -40.62(6) | 5748(29), 5370(106) | 0.6841(20) | 0.44(5) | 7.2(5) | -25.6(41) | -22.4(2) |
| 6^3 exact | -28.96 | 6804 | 0.878 | 0.811 | 1.83 | -15.8 | -14.5 |
| 6^3 Monte Carlo | -28.87(5) | 6978(29), 6967(77) | 0.8794(9) | 0.798(7) | 1.70(3) | -16.6(16) | -14.8(1) |
| 8^3 Monte Carlo | -28.39(5) | 7236(29), 6916(87) | 0.9322(6) | 0.888(6) | 0.90(2) | -6.9(10) | -9.5(1) |

The energy, S, the elastic line and the static responses validate. <W_a> is 2.5% to 5% high in the extrapolated form. The responses of the elastic line
(a_el, dw_el) agree with the exact values within errors that are as large as the values (4He on 6^3: a_el -12(9) against -23, dw_el 141(60) against 125. On 4^3: 18(42) against -39, 1420(377) against 802).
The Monte Carlo code handles four equal species only, so 3H is covered by the exact evaluations of sections 4 and 5 and not by Monte Carlo.
The 8^3 row replaces the exact 4He run on 8^3 (section 7). The energy agrees with the -28.32 of `../c12_target_study`.

The estimate of the next table, made for 4He from its Monte Carlo inputs, is above the exact value: 212 against 162 on 4^3, 132 against 71 on 6^3, 85 on 8^3, where there is no exact value (central values). Thus it leans high, as built.

12C inputs (computed, fixed node, statistical errors):

| quantity | value |
|---|---|
| fixed-node energy | -90.80(13) MeV (`../c12_target_study`: -92.4(5) with 12 determinants) |
| <W_a> | 14210(66) MeV^2 extrapolated, 13745(475) Hellmann-Feynman, thus w1 = 1184 per nucleon (4He on 6^3: 1701, 8Be: 1476) |
| static strength S | 0.6525(13) |
| elastic strength A_el | 0.630 (range of the fits 0.621 to 0.637), thus S_inel = 0.023 (0.014 to 0.033) |
| dS/dlam at fixed current | 2(4) MeV^2 |
| current part of dS/d dt^2 | -9.6 (variational -10.2, mixed -9.9) MeV^2 |
| a_el at fixed current | 9(7) MeV^2 |
| response of the fixed-node recoil energy | 109(55) MeV^2 |
| norm of j1 psi | 11.1 MeV^2 |

The estimate adds magnitudes: c(tau) = sqrt(E_static^2 + (tau A_el dw_el)^2) + I_static + tau S_inel k_in w1.

| term at tau = 0.2, MeV^2 | central | unfavorable | basis |
|---|---|---|---|
| E_static, change of the elastic strength | 16 | 41 | fixed-current part computed (value, and value plus two errors). Current part: computed bound 18, central 7 |
| tau A_el dw_el, change of the recoil energy | 9 | 28 | central: scaled from 3H and 4He with q/A. Unfavorable: fixed-node response at two errors |
| elastic part | 18 | 49 | quadrature of the two rows above |
| I_static, change of the inelastic strength | 17 | 51 | computed responses. Unfavorable adds two errors and the current bound |
| inelastic growth | 3 | 7 | S_inel and w1 computed, k_in from 3H and 4He |
| c_max | 38 | 108 | estimated |

- The central estimate is 0.13 of the triton's coefficient on 6^3. The reason is the small inelastic strength (0.023 out of S = 0.65), the small boost
  per nucleon, and the weak response of the static strength to W_a.
- The three 12C responses (dS/dlam, a_el, recoil energy) are within two errors of zero. The unfavorable value is set by these errors, not by a known effect.
- Implied bias (central, unfavorable): 0.0006 and 0.0017 at 0.004, 0.0010 and 0.0027 at 0.005, 0.0014 and 0.0039 at 0.006 for tau = 0.2.
- The nodes come from a localized reference, so the recoil response of the fixed-node walk need not be that of the nucleus. It is used only at the unfavorable end.
- A second set of nodes (lowest determinant of `B12.npz`) gives E = -90.6(2) MeV, <W_a> = 14023(103), S = 0.6531(17), A_el = 0.642, current part -9.5, norm of j1 psi 11.1.
- A Cauchy-Schwarz size for the static change, 2 sqrt(S) |(W_a - <W_a>) psi|/gap with the variational rms 3135 MeV^2 and a gap of 7.5 MeV, is 675 MeV^2
  and would give a step of 0.0033. It is not used. The same expression is 3.8 times the exact static change of 4He on 4^3.

## 7. Counts with the new step, and what was out of reach

`rerun_counts.py` copies `../c12_target_study/c12_target_inputs.json` to `inputs/` with the dt entry replaced by `step_result.json`, runs
`../c12_circuit/c12_circuit_counts.py` on it with the output folder redirected here, and checks that the committed files of `../c12_circuit` did not change.
`rerun_counts.py check` reproduces the committed 2.56e7 T, 2.71 d and 0.175 yr from the unchanged inputs.
Outputs: `c12_circuit_counts_target.json` (full table), `counts_step.json` (the rows of the table above).
`inputs_step_unfavorable/` and `inputs_step_favorable/` hold the inputs for the two rows with only the step moved.
The count script rounds the step to 0.2/n. All three steps here are of that form.

Out of reach in the time used:

- Exact 4He on 8^3 (1.3e8 states, 25 GB): stopped after 57 minutes, before the first output. It needs about 2.5 hours on two cores for one step size.
- A = 12 on 2^3 (9.8e6 states): stopped after 70 minutes. It needs about 3 hours on one core. A = 10 is already unbound, so the 2^3 boxes are not nuclei there.
- Open shells on 3^3: A = 5 is unbound with a gap of 6 MeV and was stopped. A = 6 (3.3e6 states) needs about an hour per step size. A = 8 (5.6e8 states) about 10 hours.
- A = 6 on 4^3 and anything exact at A >= 6 on 6^3 or 8^3.
- The recoil-energy response of 12C with translation-invariant nodes, and the current part of a_el for 12C beyond its bound.

## 8. Tests and open points

`OPENBLAS_NUM_THREADS=1 python3 -m pytest -q test_step.py` under `ulimit -v 2000000`: 12 tests, 11 to 33 s. They cover the frozen couplings, the dt^2 law on 3H 4^3,
filtered below chapter, the eigenstate identity, agreement of the three exact codes, the first-order theory with dense matrices (H_eff, the current,
and the elastic line), the local estimators on an exact state, the first moment as a poor predictor, `wmc.cpp` against enumeration of a trial state,
the elastic fit, and the result files.

Order of the scripts: `fewbody_exact.py`, `boxes_exact.py`, `elastic_shift.py`, `make_trials.py`, `run_mc.py`, `collect_mc.py`, `analyze.py` (writes `step_result.json`), `rerun_counts.py`.
Build: `g++ -O3 -march=native -fopenmp -o wmc wmc.cpp`.

Open points:

- The 12C number is an estimate from fixed-node inputs and a few-body calibration. An exact check beyond A = 4 at nuclear density does not exist here.
- The allowance is the chapter's absolute 0.0073. The 12C correlator has |C| near 0.6, so the relative bias at the central step is about 0.2% (central estimate).
- Nuclei are heavier on this lattice than A free nucleons. The recoil energy of 4He is 0.69 of the free value on 6^3 (computed, 1.83 against 2.65 MeV),
  and the fixed-node values for 8Be and 12C are 0.6 and 0.54 to 0.67 of it. This moves the elastic line of the response. It is a property of the Hamiltonian, not of the step.
- Steps above 0.00625 were not run. The 12C estimate would allow more, but the dt^2 law is not checked there.
- Spin dependence and Coulomb are absent, as in `../c12_target_study`.
