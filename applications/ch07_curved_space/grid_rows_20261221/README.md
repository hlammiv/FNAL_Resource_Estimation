# Ch. 7: stored runs for two 2033 rows of the field-grid table (card R4-ch07-N04, 2026-12-21)

Table 7.1 of the chapter printed two 2033 rows with no stored run: "2033 fixed, K = 32, m_phi t = 100, fails" and
"2033 chi register, K = 16, m_phi t <= 1e3, 1e-6". Both come from `exact_reduced_step` in the model, the exact
evolution of the reduced instance (ring of three sites, one Wilson fermion, the chapter's a(t), Phi0 and m_psi,
m_phi dt = 0.05, coupling sets (lambda, g) = (1, 1), (3, 0.5), (1, 2)). The row "2033 fixed, K = 16" is in
`../calibration_20261004`.

| file | what it is |
|---|---|
| `grid_rows.py` | one job per call: `squeeze <lam> <g> <chi or shear>` or `fixed32 <lam> <g>` |
| `run.sh` | the nine commands of the stored run, three at a time, one thread each, then `analyze.py` |
| `squeeze_*.json`, `fixed32_*.json`, `log_*.txt` | the stored output of each job and its run time |
| `analyze.py`, `analyze.txt`, `summary.json` | the comparison and its stored result |

Run of 2026-12-21 on one shared host, single thread per job: 914 to 1647 s per squeeze job and 2345 to 2511 s
per K = 32 job, about 4.2 core-hours in all. One job alone:

```
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 nice -n 19 python3 grid_rows.py fixed32 1 1
```

## chi row: reproduced for the fermion n_k

The row compares two circuits for the squeeze of the comoving register at K = 16: the squeeze as its own block
(enc = chi) and as phases merged into rotations the step already has (enc = shear, the counted circuit). Over
the eight read times m_phi t = 12.5 to 1000 and the three coupling sets they differ by at most

- 6.2e-7 in the fermion n_k at k1 (7.1e-7 relative) and 6.1e-7 at k = 0,
- 7.1e-6 in the scalar n_k (4.6e-4 relative, on values of 0.01 to 0.13).

The printed 1e-6 holds for the fermion n_k, which is the observable the caption names for the 2033 rows. The
scalar shell differs by 7e-6. The enc = chi runs equal the 2026-10-04 calibration runs to 6.4e-11.

## K = 32 row: reproduced

On a grid fixed at a = 1 with K = 32, at m_phi t = 100:

| (lambda, g) | scalar n_k, fixed K = 32 | scalar n_k, comoving K = 16 | fermion n_k(k1), fixed and comoving | fermion difference |
|---|---|---|---|---|
| (1, 1) | 0.959 | 0.0156 | 0.8990 and 0.9113 | 1.3% |
| (3, 0.5) | 1.245 | 0.0649 | 0.3266 and 0.3186 | 2.5% |
| (1, 2) | 1.036 | 0.0218 | 0.8104 and 0.8725 | 7.1% |

The scalar shell is wrong by a factor of 19 to 61, so the row's "fails" stands. The model note had "scalar
1.0-1.2 vs 0.02-0.06" and the stored values are 0.96 to 1.25 against 0.016 to 0.065. At m_phi t = 50 the fixed
K = 32 grid still has the fermion n_k within 0.1% and the scalar is already 25 to 42% high.
