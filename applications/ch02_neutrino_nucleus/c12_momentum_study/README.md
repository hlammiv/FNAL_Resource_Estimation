# 12C on 8^3: the charge signal against the lattice momentum

Note of 2026-12-28, after this study: on 2026-12-25 (card MD1223-98-1) the model adopted the insertion at three units of lattice momentum (332 MeV) and the step 0.004 MeV^-1 (0.003 to 0.005) from this study, because exact 3H is outside the allowance at 0.005 and every exact case is inside at 0.004. The count at that step is 2.13e7 T per shot (`../c12_circuit/c12_circuit_counts_target.json`, `table.best.central.T_shot`). The statements below that 0.005 (0.004 to 0.00625) holds and that the step is not changed refer to the 12C estimate alone, and the 1.9e7 T per shot of section 6 is the count at 0.005.

## Answer

At q = 2 pi/(8a) = 111 MeV the 12C charge signal is the elastic line. The inelastic part is 0.017 (0.006 to 0.036), the size of the campaign
tolerance of 0.02. Higher lattice momenta change this. At 332 MeV (three units) no elastic line is seen, it is below 0.024, and the
inelastic strength is 0.173 (0.146 to 0.188), about 9 times the tolerance. At 443 MeV (four units, the edge of the zone) the inelastic strength is
0.159 (0.100 to 0.204), and an elastic line below 0.08 cannot be separated from the low inelastic states. At 221 MeV the elastic line still carries
two thirds of the signal. In exchange the signal is smaller: |C(tau)| is at most S, and S falls from 0.65 to about 0.2.

12C on 8^3, frozen Hamiltonian, J = (1/Z) sum_p exp(i q x_p). Computed with the fixed-node estimators of the step study
(S by forward walking, A_el from the Euclidean correlator, nodes of the reference state). Ranges in parentheses, see sections 2 and 3.

| q, units of 2 pi/8a | q, MeV | S | elastic A_el | inelastic S - A_el | 0.02/S | 0.02/S_inel | elastic line in the Euclidean fit |
|---|---|---|---|---|---|---|---|
| (1,0,0) | 111 | 0.640(2) (0.637 to 0.653) | 0.624 (0.617 to 0.631) | 0.017 (0.006 to 0.036) | 0.03 | 1.19 | clean, one exponential from beta = 0.15 |
| (2,0,0) | 221 | 0.241(2) (0.240 to 0.245) | 0.151 (0.143 to 0.159) | 0.090 (0.081 to 0.102) | 0.08 | 0.22 | clean from beta = 0.3 |
| (3,0,0) | 332 | 0.185(3) (0.170 to 0.188) | below 0.024 | 0.173 (0.146 to 0.188) | 0.11 | 0.12 | no line seen, limit only |
| (4,0,0) | 443 | 0.201(3) (0.184 to 0.204) | below 0.083 | 0.159 (0.100 to 0.204) | 0.10 | 0.13 | not separable from the low inelastic states, limit only |
| (1,1,0) | 157 | 0.432(2) (0.428 to 0.445) | 0.391 (0.383 to 0.397) | 0.041 (0.031 to 0.063) | 0.05 | 0.49 | clean from beta = 0.2 |
| (1,1,1) | 192 | 0.315(2) (0.312 to 0.324) | 0.249 (0.240 to 0.256) | 0.065 (0.056 to 0.084) | 0.06 | 0.31 | clean from beta = 0.2 |

The step at the two momenta where the inelastic part dominates (332 and 443 MeV), with 221 MeV for comparison. c_max is the largest
filtered bias per dt^2 for tau <= 0.2 MeV^-1, and the largest step inside the allowance is sqrt(allowance/c_max). The allowance is a third of the tolerance,
0.02/3 = 0.0067, since card R7-ch02-03 (2026-12-25). It was 0.0073, and the two tables with a largest step were redone.

| case | q, MeV | basis | c_max, MeV^2 | largest step | bias at 0.005 | inside at 0.004, 0.005, 0.00625 |
|---|---|---|---|---|---|---|
| 3H 8^3 | 221 | computed | 376 | 0.0042 | 0.0094 | yes, no, no |
| 4He 4^3 | 221 | computed | 162 | 0.0064 | 0.0040 | yes, yes, yes |
| 3H 6^3 | 295 | computed | 354 | 0.0043 | 0.0088 | yes, no, no |
| 4He 6^3 | 295 | computed | 125 | 0.0073 | 0.0031 | yes, yes, yes |
| 3H 8^3 | 332 | computed | 337 | 0.0044 | 0.0084 | yes, no, no |
| 3H 8^3 | 443 | computed | 316 | 0.0046 | 0.0079 | yes, no, no |
| 3H 6^3 | 443 | computed | 291 | 0.0048 | 0.0073 | yes, no, no |
| 4He 4^3 | 443 | computed | 134 | 0.0071 | 0.0034 | yes, yes, yes |
| 4He 6^3 | 443 | computed | 135 | 0.0070 | 0.0034 | yes, yes, yes |
| 12C 8^3, central | 221 | estimated | 79 | 0.0092 | 0.0020 | yes, yes, yes |
| 12C 8^3, unfavorable | 221 | estimated | 204 | 0.0057 | 0.0051 | yes, yes, no |
| 12C 8^3, central | 332 | estimated | 21 | 0.0178 | 0.0005 | yes, yes, yes |
| 12C 8^3, unfavorable | 332 | estimated | 80 | 0.0091 | 0.0020 | yes, yes, yes |
| 12C 8^3, central | 443 | estimated | 30 | 0.0150 | 0.0007 | yes, yes, yes |
| 12C 8^3, unfavorable | 443 | estimated | 104 | 0.0080 | 0.0026 | yes, yes, yes |

- The 12C estimate at 332 and 443 MeV stays inside the allowance at 0.005, and also at 0.00625, at its unfavorable end. Thus
  0.005 (range 0.004 to 0.00625) still holds for 12C. This is an estimate by the construction of section 6 of the step study.
- The computed support is weaker than at 111 MeV. Exact 3H is outside the allowance at 0.005 at every momentum on 6^3 and from
  221 MeV up on 8^3 (bias up to 0.0094 at 0.005). It is inside at 0.004. Exact 4He is inside up to 0.00625 at all momenta.
  3H has S = 1 from a single proton and the allowance is absolute. The 12C signal is five times smaller (section 5).
- The step is not changed, so the counts were not rerun. Nothing in the count depends on q (section 6):
  `ins = B(fix=16, dep=8)   # two controlled exp(i q x), each a controlled T, S and Z`
- Three points differ from the step study (section 2). The forward-walked strengths move with the projection time, by -0.010(3) at
  111 MeV and +0.010(4) at 332 MeV between beta < 1.2 and beta > 1.2 MeV^-1 (2 to 3 standard errors in each class). The Monte Carlo
  errors of the step study are low by a factor of 1.2 to 1.6. With both, n = 1 repeats: A_el 0.624 (0.617 to 0.631) here against 0.630 (0.621 to 0.637), inelastic 0.017 (0.006 to 0.036) against
  0.023 (0.014 to 0.033). The forward-walked S is 0.640(2) here against 0.6525(13).

## 1. Definitions

J_q = (1/Z) sum_p exp(i q x_p) with q = (2 pi/8a)(n_x, n_y, n_z), a = 1.4 fm, one unit = 110.7 MeV. C(tau) = <0|J+(tau) J|0>,
|C(tau)| <= C(0) = S. S = A_el + S_inel. A_el = |<0, q|J|0>|^2 is the weight of the line where the nucleus recoils in its ground
state (the squared form factor). For uncorrelated protons S goes to 1/Z = 0.167 at large q.
Momentum classes: n = 1 to 4 along an axis (mean over the three axes), (1,1,0) (six vectors) and (1,1,1) (four vectors).
The lattice kinetic energy of one nucleon at momentum q is 2t(1 - cos q) = 6.2, 21.2, 36.1 and 42.3 MeV for n = 1 to 4, against
q^2/2m = 6.5, 26, 59 and 104 MeV in the continuum. At three and four units the lattice quasi-elastic region lies well below the
physical one. The mean excitation energy of J|0> (first moment over S, mixed estimate) is 1.1, 10.2, 25.4, 27.4 MeV for n = 1 to 4.

## 2. Fixed-node runs (computed)

`wmcq.cpp` is `wmc.cpp` of the step study with all momentum classes measured in one walk and lags up to 1.5 MeV^-1. The walk and
the random numbers are unchanged. With the same seed the first class gives the sums of `wmc.cpp` line by line (test). On 2^3 the
estimators of every class agree with the exact trial-state values (test). The two-hop estimators were dropped.

Runs (c12ref nodes, 8^3): 4 runs at lam = 0 (two with 2000 and two with 1500 walkers, beta = 2.4 MeV^-1) and 4 pairs at lam = +-2e-4 (1000 walkers, beta = 1.6).
4He (no nodes): one run at lam = 0 and one pair at lam = +-4e-4 on 4^3 and on 6^3.

Errors. The error of the mean grows with the block length up to blocks of about 60 intervals (0.3 MeV^-1):

| block length, intervals of 0.005 MeV^-1 | 10 | 20 | 40 | 60 | 90 | 120 |
|---|---|---|---|---|---|---|
| error of E | 0.1 | 0.13 | 0.15 | 0.16 | 0.18 | 0.19 |
| error of S mixed, n = 1 | 0.00033 | 0.00044 | 0.00051 | 0.0005 | 0.00061 | 0.00056 |
| error of S forward-walked, n = 1 | 0.0013 | 0.0016 | 0.0019 | 0.0021 | 0.002 | 0.0026 |
| error of S forward-walked, n = 3 | 0.0015 | 0.0018 | 0.0023 | 0.0027 | 0.0026 | 0.0029 |

All errors here use blocks of at least 0.3 MeV^-1, pooled over the runs. The step study used 10 to 20 intervals. Its Monte Carlo
errors are thus low by a factor of 1.2 to 1.6. Here E_FN = -91.33(15) MeV against -90.80(13) there.

The check at n = 1.

| 12C, n = 1 | step study | here |
|---|---|---|
| S, mixed | 0.6541(5) | 0.6528(4) |
| S, forward-walked 40 intervals | 0.6525(13) | 0.640(2) |
| S, forward-walked, beta < 1.2 and beta > 1.2 | | 0.647(2) and 0.637(3) |
| A_el | 0.630 (0.621 to 0.637) | 0.624 (0.617 to 0.631) |
| S - A_el | 0.023 (0.014 to 0.033) | 0.017 (0.006 to 0.036) |
| omega_el, MeV | 0.30 | 0.34 |
| E_FN, MeV | -90.80(13) | -91.33(15) |
| <W_a>, extrapolated, MeV^3 | 14210 | 14291(51) |
| <W_a>, Hellmann-Feynman | 13745(475) | 12045(834) |
| rotation term | -9.6 | -9.5 |
| norm of j1 psi | 11.1 | 11.1 |
| dS/dlam at fixed current | 2(4) | -1(9) |

Drift. The forward-walked values move with the projection time beta. The mixed values do not, and the energy does not.
Each shift is 2 to 3 standard errors, except at 221 MeV where there is none. The signs follow one pattern: down at low momentum, up at high momentum.

| forward-walked S | (1,0,0) | (2,0,0) | (3,0,0) | (4,0,0) | (1,1,0) | (1,1,1) | E_FN, MeV | <r^2> forward, mixed (a^2) |
|---|---|---|---|---|---|---|---|---|
| beta < 1.2 | 0.647(2) | 0.244(2) | 0.178(2) | 0.195(3) | 0.439(2) | 0.3192(18) | -91.3(3) | 2.27(2), 2.228(8) |
| beta > 1.2 | 0.637(3) | 0.240(3) | 0.188(4) | 0.204(5) | 0.428(3) | 0.312(3) | -91.4(2) | 2.342(19), 2.233(4) |
| mixed S, beta < 1.2 | 0.6527 | 0.2448 | 0.1697 | 0.1833 | 0.4454 | 0.3239 | | |
| mixed S, beta > 1.2 | 0.6521 | 0.2442 | 0.1702 | 0.1847 | 0.4445 | 0.3231 | | |

The radius moves the same way: the forward-walked <r^2> grows by 3% between the two halves, the mixed one by 0.2%.
The nucleus spreads slowly under the fixed-node walk. The step study stopped at beta = 1.3, which fits its higher S at
n = 1. The numbers of this study use all beta > 0.5 and the ranges cover the mixed value and both halves. The walk has not
settled at beta = 2.4, so the converged forward-walked S may lie beyond the late value: lower at n = 1, higher at n = 3 and 4.
This goes in the direction of more inelastic strength at high momentum.

4He, Monte Carlo against exact (exact after the slash). No nodes, so these test the estimators at higher momenta.

| 4He | n | q, MeV | S | A_el, windows 0.15-0.3 and 0.2-0.5 | omega_el, MeV | rotation term | norm of j1 psi | dS/dlam at fixed current |
|---|---|---|---|---|---|---|---|---|
| 4^3 | 1 | 221 | 0.6906(19) / 0.6877 | 0.60(3), 0.57(4) / 0.525 | 8.1(2), 7.7(3) / 8.02 | -22.52(16) / -21.2 | 41.97(6) / 35.7 | -19.2(36) / -26.2 |
| 4^3 | 2 | 443 | 0.6003(19) / 0.5980 | 0.34(3), 0.21(5) / 0.308 | 13.7(6), 11.6(12) / 14.53 | -29.3(4) / -27.6 | 64.39(12) / 55.0 | -18.1(21) / -19.5 |
| 6^3 | 1 | 148 | 0.878(2) / 0.8778 | 0.799(7), 0.798(8) / 0.811 | 1.81(5), 1.81(4) / 1.83 | -14.88(8) / -14.5 | 29.51(5) / 29.7 | -16.6(15) / -15.8 |
| 6^3 | 2 | 295 | 0.730(3) / 0.7282 | 0.511(16), 0.489(13) / 0.549 | 5.76(17), 5.57(10) / 5.97 | -34.1(3) / -32.8 | 56.34(9) / 56.8 | -20.2(26) / -19.7 |
| 6^3 | 3 | 443 | 0.679(2) / 0.6769 | 0.42(3), 0.41(5) / 0.457 | 8.4(4), 8.3(5) / 8.71 | -39.8(5) / -38.1 | 67.19(10) / 67.9 | -17.5(32) / -18.5 |

S agrees within errors at every momentum. The elastic fits of 4He are short of lags because its recoil energy is large (6 to 15 MeV).
12C has 0.3 to 6 MeV.

## 3. The elastic line at each momentum (computed)

The Euclidean correlator of J is G(beta) = sum_m A_m exp(-omega_m beta). A single exponential is fitted in windows of beta. Where
the line is seen, A_el is the mean over the adopted windows of the three forward rows (fits with errors above 2.5 times the smallest
are left out). At n = 1 this is the rule of the step study.

| q | q, MeV | windows | A_el per window (mixed row) | omega_el per window, MeV | boost estimate, MeV | A_el |
|---|---|---|---|---|---|---|
| (1,0,0) | 111 | 0.15-0.3, 0.2-0.5 | 0.628(3), 0.625(2) | 0.35(2), 0.330(13) | 0.37 | 0.624 (0.617 to 0.631) |
| (2,0,0) | 221 | 0.3-0.75, 0.5-1.0 | 0.152(5), 0.153(12) | 1.47(8), 1.48(14) | 1.49 | 0.151 (0.143 to 0.159) |
| (3,0,0) | 332 | 0.3-0.75, 0.5-1.0 | 0.06(3), 0.1(3) | 6.6(12), 7(6) | 3.34 | below 0.024 |
| (4,0,0) | 443 | 0.3-0.75, 0.5-1.0 | 0.037(13), 0.02(2) | 4.7(10), 3(3) | 5.92 | below 0.083 |
| (1,1,0) | 157 | 0.2-0.5, 0.3-0.75 | 0.394(3), 0.392(5) | 0.69(3), 0.68(3) | 0.74 | 0.391 (0.383 to 0.397) |
| (1,1,1) | 192 | 0.2-0.5, 0.3-0.75 | 0.252(3), 0.247(4) | 1.10(4), 1.05(5) | 1.12 | 0.249 (0.240 to 0.256) |

The boost column is an estimate of the recoil energy. The ground state with every nucleon boosted by q/A has the energy
E0 + (1 - cos(q/A)) Thop/3 per axis, with Thop the hop part of the kinetic energy (522 MeV). This is not a bound, because
the boosted state is single valued on the torus only for a nucleus that is small against the lattice. Exact 4He on 6^3 has
omega_el at 0.95 of it. 3H is above it at one unit and below it at large boosts (ratios 0.61 to 1.31). The four fitted 12C lines lie
at 0.92 to 1.01 of it. A nucleus on this lattice is heavier than A free nucleons by 2tA/(Thop/3) = 1.46.

How well the line separates:

- 111, 157 and 192 MeV: one exponential from beta = 0.15 to 0.2 on. The effective energy is flat out to beta = 1.
- 221 MeV: one exponential from beta = 0.3 on. The window 0.15 to 0.3 still holds inelastic strength and gives A_el = 0.169(3).
- 332 MeV: no line. Between beta = 0.15 and 0.4 the correlator falls with 7.5(5) MeV and a weight of about 0.08. The elastic line
  would lie near 3.3 MeV. The states seen are thus inelastic. The lowest breakup threshold is near 5 MeV (fixed-node energies
  of 8Be and 4He from the step study). From beta = 0.75 on the correlator is zero within 0.0008. With omega_el below 1.15 times the
  boost estimate, the points beta >= 0.3 limit A_el to 0.024 at two standard errors.
- 443 MeV: not separable. The boost estimate (5.9 MeV) is next to the threshold of the inelastic states, and the correlator falls
  with 6 to 7 MeV. An elastic line of 0.06 at 5.9 MeV would fit the points beta = 0.3 to 0.5 alone. The limit is 0.08.

For the two momenta without a line the tables use half the limit as the value of A_el and the limit as its range.

## 4. Exact 3H and 4He at higher momenta (computed)

`fewbody_q.py` runs the few-body code of the step study in the sector with n units of momentum. Filtered definition, steps 0.005
and 0.003125 (4He on 6^3 at n = 2 and 3: 0.005 only). The two steps agree to 0.6% in bias/dt^2. The n = 1 rows repeat the step
study (4He on 6^3 at n = 1 is taken from there).

| exact case | n | q, MeV | S | A_el | omega_el, MeV | c(0) | c_max | at tau | largest step | bias at 0.005 | inside at 0.004, 0.005, 0.00625 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3H 6^3 | 1 | 148 | 1.000 | 0.659 | 4.29 | 0 | 291 | 0.2 | 0.0048 | 0.0073 | yes, no, no |
| 3H 6^3 | 2 | 295 | 1.000 | 0.346 | 11.63 | 0 | 354 | 0.15 | 0.0043 | 0.0088 | yes, no, no |
| 3H 6^3 | 3 | 443 | 1.000 | 0.288 | 16.89 | 0 | 291 | 0.125 | 0.0048 | 0.0073 | yes, no, no |
| 3H 8^3 | 1 | 111 | 1.000 | 0.815 | 1.84 | 0 | 190 | 0.2 | 0.0059 | 0.0048 | yes, yes, no |
| 3H 8^3 | 2 | 221 | 1.000 | 0.544 | 6.25 | 0 | 376 | 0.175 | 0.0042 | 0.0094 | yes, no, no |
| 3H 8^3 | 3 | 332 | 1.000 | 0.398 | 11.94 | 0 | 337 | 0.125 | 0.0044 | 0.0084 | yes, no, no |
| 3H 8^3 | 4 | 443 | 1.000 | 0.372 | 15.15 | 0 | 316 | 0.125 | 0.0046 | 0.0079 | yes, no, no |
| 4He 4^3 | 1 | 221 | 0.688 | 0.525 | 8.02 | 47 | 162 | 0.2 | 0.0064 | 0.0040 | yes, yes, yes |
| 4He 4^3 | 2 | 443 | 0.598 | 0.308 | 14.53 | 47 | 134 | 0.1 | 0.0071 | 0.0034 | yes, yes, yes |
| 4He 6^3 | 1 | 148 | 0.878 | 0.811 | 1.83 | 30 | 71 | 0.175 | 0.0097 | 0.0018 | yes, yes, yes |
| 4He 6^3 | 2 | 295 | 0.728 | 0.549 | 5.97 | 53 | 125 | 0.1 | 0.0073 | 0.0031 | yes, yes, yes |
| 4He 6^3 | 3 | 443 | 0.677 | 0.457 | 8.71 | 57 | 135 | 0.1 | 0.0070 | 0.0034 | yes, yes, yes |

The bias of 3H grows from 111 to 221 MeV and then stays. Its largest value is 0.0094 at 0.005 (3H on 8^3 at 221 MeV). 4He does not
grow. At high momentum the largest bias sits at tau = 0.1 to 0.175, not at the end of the grid. The exact boxes of the step study are
at high momentum already: 2^3 is at 443 MeV (A = 4, 6, 8, 10: c_max = 60, 125, 220, 160) and 3^3 at 295 MeV (3H 227, 4He 113).

The split of the bias into the elastic line and the rest (section 5 of the step study), at each momentum:

| exact case | n | q, MeV | a_el fixed current | a_el current | fraction of its bound | dw_el | c_w | inelastic at tau = 0 | inelastic, largest | k_in | sum | c_max |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3H 6^3 | 1 | 148 | -91 | -14 | 0.31 | +845 | 4.68 | 105 | 165 | 0.87 | 318 | 291 |
| 3H 6^3 | 2 | 295 | -116 | -29 | 0.50 | +1355 | 1.93 | 145 | 195 | 0.38 | 368 | 354 |
| 3H 6^3 | 3 | 443 | -101 | -36 | 0.59 | +1948 | 1.30 | 137 | 145 | 0.06 | 322 | 291 |
| 3H 8^3 | 1 | 111 | -80 | -10 | 0.23 | +328 | 2.61 | 90 | 117 | 0.60 | 222 | 190 |
| 3H 8^3 | 2 | 221 | -129 | -28 | 0.41 | +582 | 1.18 | 157 | 208 | 0.45 | 378 | 376 |
| 3H 8^3 | 3 | 332 | -120 | -41 | 0.53 | +980 | 0.91 | 161 | 174 | 0.09 | 353 | 337 |
| 3H 8^3 | 4 | 443 | -108 | -48 | 0.59 | +1354 | 0.74 | 156 | 161 | 0.03 | 346 | 316 |
| 4He 4^3 | 1 | 221 | -39 | -34 | 0.65 | +802 | 1.92 | 25 | 55 | 0.67 | 167 | 162 |
| 4He 4^3 | 2 | 443 | -41 | -45 | 0.73 | +1283 | 0.80 | 39 | 40 | 0.02 | 157 | 134 |
| 4He 6^3 | 1 | 148 | -23 | -23 | 0.44 | +125 | 0.54 | 16 | 22 | 0.24 | 72 | 71 |
| 4He 6^3 | 2 | 295 | -36 | -55 | 0.65 | +300 | 0.33 | 38 | 38 | 0.00 | 134 | 125 |
| 4He 6^3 | 3 | 443 | -35 | -66 | 0.71 | +480 | 0.24 | 44 | 44 | 0.00 | 153 | 135 |

"sum" is |elastic part at tau = 0.2| + largest inelastic part. It is what the 12C construction gives with exact inputs. It is above
c_max by 0% to 17%. At high momentum the inelastic part is static: it is there at tau = 0 and hardly grows (k_in near zero).

## 5. The 12C step at 332 and 443 MeV (estimated)

Same construction as section 6 of the step study, with its code (`analyze.c12_estimate`):

    c(tau) = sqrt(E_static^2 + (tau A_el dw_el)^2) + I_static + tau S_inel k_in w1

The three few-body numbers (fraction of the current bound, c_w, k_in) come from the exact cases at the same |q|, or from the two
neighbours where a lattice has no such momentum. The Monte Carlo inputs are those of the step study, per momentum class:
dS/dlam at fixed current from the runs at lam = +-2e-4 (forward walking, 20 intervals), the rotation term, the norm of j1 psi and <W_a>.
Without an elastic fit (332 and 443 MeV) the fixed-current part of a_el is set by the few-body ratio |a_el|/A_el: its mean times
A_el for the central value, its largest value times the limit on A_el at the unfavorable end.

| 12C input | 111 MeV | 221 MeV | 332 MeV | 443 MeV |
|---|---|---|---|---|
| S | 0.640 | 0.241 | 0.185 | 0.201 |
| A_el (range) | 0.624 (0.617 to 0.631) | 0.151 (0.143 to 0.159) | 0.012 (0 to 0.024) | 0.042 (0 to 0.083) |
| S_inel (range) | 0.017 (0.006 to 0.036) | 0.090 (0.081 to 0.102) | 0.173 (0.146 to 0.188) | 0.159 (0.100 to 0.204) |
| dS/dlam, fixed current, forward 20 | -1(9) | 8(7) | -6(11) | -14(14) |
| dS/dlam, mixed | -2(2) | 0(1) | 3(2) | 0(1) |
| a_el, fixed current | 4(21) (fit) | -22(15) (few-body ratio) | -2(3) (few-body ratio) | -9(10) (few-body ratio) |
| dw_el of the fixed-node fit | 52(103) | 206(895) | none | none |
| rotation term | -9.5 | -8.3 | -4.6 | -6.8 |
| norm of j1 psi | 11.1 | 21.1 | 25.2 | 28.5 |
| 1 - cos(q/A) | 0.00214 | 0.00856 | 0.01921 | 0.03407 |
| few-body cases | 3H 6^3 n = 1 (148), 3H 8^3 n = 1 (111), 4He 4^3 n = 1 (221), 4He 6^3 n = 1 (148) | 3H 6^3 n = 1 (148), 3H 6^3 n = 2 (295), 3H 8^3 n = 2 (221), 4He 4^3 n = 1 (221), 4He 6^3 n = 1 (148), 4He 6^3 n = 2 (295) | 3H 6^3 n = 2 (295), 3H 6^3 n = 3 (443), 3H 8^3 n = 3 (332), 4He 4^3 n = 1 (221), 4He 4^3 n = 2 (443), 4He 6^3 n = 2 (295), 4He 6^3 n = 3 (443) | 3H 6^3 n = 3 (443), 3H 8^3 n = 4 (443), 4He 4^3 n = 2 (443), 4He 6^3 n = 3 (443) |
| fraction of the current bound | 0.23 to 0.65 | 0.31 to 0.65 | 0.50 to 0.73 | 0.59 to 0.73 |
| c_w | 0.54 to 4.68 | 0.33 to 4.68 | 0.24 to 1.93 | 0.24 to 1.30 |
| k_in | 0.24 to 0.87 | 0.00 to 0.87 | 0.00 to 0.67 | 0.00 to 0.06 |

| 12C estimate, MeV^2 | 111 MeV central | unfavorable | 221 MeV central | unfavorable | 332 MeV central | unfavorable | 443 MeV central | unfavorable |
|---|---|---|---|---|---|---|---|---|
| E_static | 11 | 64 | 30 | 69 | 6 | 14 | 16 | 41 |
| of which current part | 7 | 18 | 8 | 17 | 3 | 6 | 8 | 12 |
| dw_el | 75 | 258 | 216 | 1995 | 291 | 531 | 374 | 633 |
| elastic shift at 0.2 | 9 | 33 | 7 | 63 | 1 | 3 | 3 | 11 |
| I_static | 15 | 78 | 39 | 89 | 8 | 36 | 12 | 59 |
| k_in | 0.60 | 0.87 | 0.44 | 0.87 | 0.17 | 0.67 | 0.03 | 0.06 |
| inelastic growth at 0.2 | 2 | 8 | 9 | 21 | 7 | 30 | 1 | 3 |
| c_max | 32 | 157 | 79 | 204 | 21 | 80 | 30 | 104 |
| largest step | 0.0145 | 0.0065 | 0.0092 | 0.0057 | 0.0178 | 0.0091 | 0.0150 | 0.0080 |
| bias at 0.005 | 0.0008 | 0.0039 | 0.0020 | 0.0051 | 0.0005 | 0.0020 | 0.0007 | 0.0026 |
| bias at 0.00625 | 0.0012 | 0.0061 | 0.0031 | 0.0080 | 0.0008 | 0.0031 | 0.0012 | 0.0041 |

At 332 and 443 MeV the estimate is made of I_static, the static change of the inelastic strength. Its Monte Carlo error sets the
unfavorable end. The elastic terms are small because A_el is small, and the growth term is small because k_in is small.
Per unit of strength the 12C estimate is c_max/S = 113 (central) to 435 (unfavorable) MeV^2 at 332 MeV and 148 to 519 at 443 MeV,
against 291 to 337 for exact 3H and 199 to 224 for exact 4He at these momenta. The allowance is absolute, and the 12C signal is five times
smaller than that of 3H. At 221 MeV the fit response is too noisy to use, and the few-body ratio sets a_el and with it the central value.
<W_a> is the extrapolated value throughout. The Hellmann-Feynman value of these runs is lower (12045(834) against 14291(51)), which would lower the estimate.

The same estimate from Monte Carlo inputs for 4He against its exact c_max:

| 4He, c_max in MeV^2 | q, MeV | estimate, central | estimate, unfavorable | exact |
|---|---|---|---|---|
| 4^3 | 221 | 152 | 614 | 162 |
| 4^3 | 443 | 134 | 848 | 134 |
| 6^3 | 148 | 127 | 333 | 71 |
| 6^3 | 295 | 186 | 497 | 125 |
| 6^3 | 443 | 202 | 614 | 135 |

The central estimate is between 0.9 and 1.8 times the exact value.

At 111 MeV the new runs give c_max = 32 (central) and 157 (unfavorable) against 38 and 108 in the step study.
The central values agree. The unfavorable end is made of two standard errors of the Monte Carlo responses, and these are larger here:
dS/dlam = -1(9) against 2(4), a_el at fixed current 4(21) against 9(7). 
The step study combined per-run errors from short blocks. Here the blocks are longer and pooled over the runs.

Steps. At 332 MeV the bias at 0.005 is 0.0005 (central) and 0.0020 (unfavorable), at 443 MeV 0.0007 and 0.0026. At 0.00625 the
unfavorable values are 0.0031 and 0.0041. All are inside the allowance, 0.0067. The central step of 0.005 and the range 0.004 to 0.00625 hold
on the 12C estimate. The statement of the step study that every exact case is inside at 0.005 does not hold at these momenta
(section 4). At 0.004 every exact case is inside (largest bias 0.0060).

## 6. The count does not depend on q

The two insertions enter the count as a constant, `c12_circuit/c12_circuit_counts.py` line 145:

    ins = B(fix=16, dep=8)   # two controlled exp(i q x), each a controlled T, S and Z

and `c12_layer_split.py` has `INSERTION_T_LAYERS = 8`. No momentum appears in either file. exp(i q x) on a three-bit coordinate
is one phase per bit. For n = 1 and 3 these are a controlled T (or its cube), S and Z, the gates that were counted. For n = 2 and 4
there are fewer. For (1,1,0) and (1,1,1) there is one such insertion per axis, two or three times 16 T gates, against 1.9e7 T gates per shot.
The number of steps, the filter and the preparation do not involve q. What depends on q is the size of the signal (section 7).

## 7. The signal against the tolerance

The Hadamard test returns C(tau) with |C(tau)| <= S. The tolerance is +-0.02 on C(tau).

| q | q, MeV | S, the largest size of C(tau) | 0.02/S | A_el | 0.02/A_el | S_inel | 0.02/S_inel (range) |
|---|---|---|---|---|---|---|---|
| (1,0,0) | 111 | 0.640 | 0.031 | 0.624 | 0.03 | 0.017 | 1.19 (0.55 to 3.33) |
| (2,0,0) | 221 | 0.241 | 0.083 | 0.151 | 0.13 | 0.090 | 0.22 (0.20 to 0.25) |
| (3,0,0) | 332 | 0.185 | 0.108 | below 0.024 | above 0.83 | 0.173 | 0.12 (0.11 to 0.14) |
| (4,0,0) | 443 | 0.201 | 0.100 | below 0.083 | above 0.24 | 0.159 | 0.13 (0.10 to 0.20) |
| (1,1,0) | 157 | 0.432 | 0.046 | 0.391 | 0.05 | 0.041 | 0.49 (0.32 to 0.64) |
| (1,1,1) | 192 | 0.315 | 0.064 | 0.249 | 0.08 | 0.065 | 0.31 (0.24 to 0.36) |

At tau = 0 the signal is S. Later the elastic part keeps its size and turns slowly (omega_el <= 6 MeV), and the inelastic part
spreads over its spectrum. In the exact few-body cases at 221 to 443 MeV |C(tau)| falls from S to between 0.05 and 0.61
of S inside tau <= 0.2. The grid tau <= 0.2 resolves energies of about pi/0.2 = 16 MeV. The low inelastic states at 332 MeV (near 7 MeV)
and an elastic line at 443 MeV (near 6 MeV) are thus not resolved from each other by the campaign either.

## 8. Tests and open points

`test_momentum.py` (10 tests, 5 s): frozen couplings and momenta, n = 1 is the model of the step study, mirror momenta and the
dt^2 law, the elastic line two ways, the boost estimate, `wmcq.cpp` against enumeration for every class, `wmcq.cpp` against
`wmc.cpp`, the fit and the pooled errors, the rule for the few-body cases, the result files.

    ulimit -v 2000000; PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 python3 -m pytest -q -p no:cacheprovider test_momentum.py

Open points:

- The drift of the forward-walked strengths with beta (section 2). Longer runs, or a trial state with a larger radius, would settle
  where S ends. It also applies to the n = 1 numbers of the step study, which are for beta < 1.3.
- The Monte Carlo errors of the step study are low by a factor of 1.2 to 1.6 (block length). Its 12C estimate has an unfavorable end made of
  two standard errors, so that end moves up when the errors are redone. The 111 MeV row of section 5 shows the size.
- At 443 MeV the elastic line is not separated. Its limit, not its value, enters the tables.
- One set of nodes (c12ref). The second set of the step study was not run at higher momenta.
- At high momentum the mixed and the forward-walked S differ by 10% (0.17 against 0.19 at 332 MeV). The ranges cover both.
- 4He on 6^3 at n = 2 and 3 was run at one step only. 4He on 8^3 was not run (as in the step study).
- The 12C estimate is not a bound. On 4He it is between 0.9 and 1.8 times the exact value.

## Files

- `wmcq.cpp`, `run_q.py`, `qmc.py`, `collect_q.py`: fixed-node runs for all momentum classes, raw lines in `mc_runs/` (gzip), summary in `mc_q_summary.json`.
- `fewbody_q.py`: exact 3H and 4He at momentum n, results in `fewbody_q.jsonl`.
- `analyze_q.py`: everything in the tables, written to `momentum_result.json`.
- `test_momentum.py`: the tests.

Build and rerun: `g++ -O3 -march=native -fopenmp -o wmcq wmcq.cpp`, trial files from `../c12_step_study/make_trials.py`, then
`run_q.py`, `collect_q.py`, `analyze_q.py`. The exact runs: `fewbody_q.py A L n [dt ...]`.
