# 12C on 8^3: how large is the charge correlator at the measured times?

## Answer

The chapter measures C(tau) of 12C at 332 MeV at three real times to +-0.02. Its static value is 0.185 (`../c12_momentum_study/`). The stored
imaginary-time data fix the size of the signal only at early times:

| tau, MeV^-1 | smallest and largest \|C\| allowed by the data, no model | smooth spectra fitted to the data |
|---|---|---|
| 0.04 | 0.077 to 0.19 | 0.13 to 0.16 |
| 0.05 | 0.059 to 0.19 | 0.12 to 0.16 |
| 0.052 (13 steps of 0.004) | 0.056 to 0.19 | 0.11 to 0.15 |
| 0.06 | 0.041 to 0.19 | 0.10 to 0.15 |
| 0.08 | 0.003 to 0.19 | 0.07 to 0.13 |
| 0.10 | 0 to 0.19 | 0.04 to 0.11 |
| 0.20 | 0 to 0.19 | 0.03 to 0.12 |

- At the first time the signal is at least 0.05, more than twice the tolerance, whatever the spectrum. This holds for the forward-walked and
  for the mixed estimate, at two standard errors, for a first time of 0.04, 0.05 or 0.052. At the first time of the target, 0.04, the floor is
  0.077. At three standard errors it is 0.055 at 0.04 and 0.03 at 0.052.
- At 0.10 and 0.20 the data allow any value between zero and 0.19. Smooth spectra give 0.04 to 0.11 and 0.03 to 0.12, so the tolerance is
  between 0.17 and 0.70 of the signal there (0.19 to 0.45 at 0.10, 0.17 to 0.70 at 0.20). The static bound alone (0.02/0.19, about 0.1) is the best case and not an estimate.
- This is the chapter's own argument for a real-time measurement: the imaginary-time data do not fix the real-time correlator past
  tau of about 0.06 MeV^-1.

No Monte Carlo was run for this. The input is the imaginary-time correlator G(beta) of the momentum study at twelve values of beta
(`momentum_result.json`, momentum (3,0,0), `G_forward_40`, and `G_forward_0` for the mixed estimate).

## Method

G(beta) = sum_n S_n exp(-beta w_n) and C(tau) = sum_n S_n exp(-i w_n tau) share the spectrum S_n >= 0 of J|0>.

**Band, no model.** Over all nonnegative spectra on a grid of w (0 to 1500 MeV in steps of 0.25) that reproduce G(beta) within two standard
errors at every beta, the largest \|C(tau)\| is max over directions phi of the linear program max Re(e^{i phi} C), and the smallest is the max
over phi of min Re(e^{i phi} C). 24 directions, and the largest value is divided by cos(pi/24). The band moves by less than 0.002 if the
spectrum starts at the recoil energy or ends at 300 MeV. The upper end is always the static strength, since one line would never dephase.
The errors of the twelve points are treated as independent bounds. Their correlation is not used.

**Smooth spectra.** Four families fitted to G(beta): a gamma distribution, one above a threshold, one with a line, and two of them. They are
illustrations, and their spread is not an error.

## Check on exact cases

The same two answers from the exact G(beta) of five few-body cases with the same Hamiltonian (Lanczos spectrum of J|0>, with the relative
errors of the 12C data), against their exact \|C(tau)\|: 3H on 8^3 at 221, 332 and 443 MeV, 4He on 4^3 at 221 and 443 MeV.

- The exact value lies inside the band at every time in all five cases.
- The family with a line follows the exact \|C\| within 0.09 everywhere. The single gamma distribution misses the revivals of these
  few-body cases, which have a strong elastic line. 12C at 332 MeV has none above 0.024.
- Exact 3H on 8^3 at 332 MeV, the lattice and momentum of the target, falls from 1 to 0.21 at tau = 0.10 and to 0.005 at 0.12.

## Time grid

The first time was 0.05, 12.5 steps of 0.004 counted as 13. Since card R7-ch02-02 (2026-12-25) it is 0.04, 10 whole steps (`TAUS_C12` in
`estimates/ch02_nu_nucleus.py`). The printed totals did not move: 2.1e7 T per shot, 29 s per accepted shot, first result 14.6 d (it is at
tau = 0.10), campaign 54.8 d against 54.9 d.

## In the model and the chapter

Since card R7-ch02-01 (2026-12-25) the model holds two records of this study, `c12_signal_floor` (0.077 at tau = 0.04, forward walking, two
standard errors) and `c12_signal_fitted_range` (0.029 to 0.120, all fits at 0.10 and 0.20, both estimators). The chapter prints "at least
0.07" at the first time (0.05 until the first time moved to 0.04), 0.03 to 0.12 at the other two, and a tolerance of a sixth to two thirds of the signal there (0.02/0.120 = 0.17,
0.02/0.029 = 0.70). `test_c12_step_and_signal_records_are_the_study_files` of the model tests compares them with `signal_result.json`.

## Files

| file | content |
|---|---|
| `signal_bounds.py` | band, fits and the exact-case check. `python3 signal_bounds.py` rewrites `signal_result.json` (4 minutes on one core, under 1 GB) |
| `signal_result.json` | the result: for 12C the band (also at one and three standard errors, above the recoil energy, below 300 MeV) and the fits, for both estimators; the five exact cases |
| `test_signal.py` | quick checks (under 30 s) |

## Limits

- The forward-walked strength still drifts with the projection time (`../c12_momentum_study/README.md`, section 2). Both estimators give the same floor.
- Fixed-node data. The nodes are those of the reference state.
- The band uses the errors as hard limits at two standard errors. A fit with the covariance of the twelve points would be tighter.
