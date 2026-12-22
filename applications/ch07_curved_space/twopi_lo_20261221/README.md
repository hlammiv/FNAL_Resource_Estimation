# Ch. 7: stored run of the Gaussian-truncation comparator (card R4-ch07-N05, 2026-12-21)

The chapter prints four errors of the comparator `twopi_lo` on the reduced instance: the fermion n_k to 5% late
and 18% early, and the scalar shell missed by up to 66% late and 96% earlier. The model held them as the inputs
`twopi_lo_*` with no stored run. This folder stores one.

Command, from this folder, serial, about half a minute:

```
OMP_NUM_THREADS=1 python3 run_twopi.py > run_twopi.txt
```

It runs `estimates.ch07_curved_space.twopi_lo` for (lambda, g) = (1, 1), (3, 0.5), (1, 2) at the eight read
times m_phi t = 12.5 to 1000 and compares with the exact K = 16 runs at m_phi dt = 0.0125 in
`../calibration_20261004/exact_chi_*.json`. `twopi_lo.json` holds every value and `summary.json` the four
numbers of the model.

| model input | stored value | printed | where it occurs |
|---|---|---|---|
| `twopi_lo_fermion_err_late` | 0.0533 | 5% | set (1, 1) at m_phi t = 400 and 700. Per set 0.0533, 0.0289, 0.0354. At t = 1000: 0.0517, 0.0289, 0.0124 |
| `twopi_lo_fermion_err_early` | 0.1798 | 18% | set (1, 2) at t = 12.5 (0.514 against 0.626) |
| `twopi_lo_scalar_err_late` | 0.6562 | 66% | set (3, 0.5) at t = 700 (0.0144 against 0.0418). Two late entries are high: +6.5% for set (1, 1) and +2.5% for set (1, 2), both at t = 200 |
| `twopi_lo_scalar_err_early` | 0.9597 | 96% | set (1, 2) at t = 25 (0.0014 against 0.0339) |

"Late" is m_phi t >= 200. "Early" is every read time for the fermion and m_phi t <= 100 for the scalar. A second
integration at relative tolerance 1e-11 changes no value by more than 3e-9. The stored run reproduces the four
model values. `test_record_twopi_lo_stored_run` checks the rounding and recomputes one entry.
