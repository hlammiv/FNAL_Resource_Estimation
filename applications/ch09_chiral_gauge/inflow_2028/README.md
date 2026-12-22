# Ch. 9, 2028 benchmark: anomaly inflow on the 4 x 16 Wilson slab

Scripts and outputs of the independent check of the 2028 benchmark (verifyS, 2026-11-21), copied unchanged except
for the repository path in `v6_count.py` and the ruling of 2026-12-20: `v6_count.py` counts 4 T per Toffoli (an AND
erased by measurement, was 7) and adds the measurement layers D_M to the T-depth (`meas_layers`), and `v7_walls.py`
takes the walls at D_R = D_T + D_M. `v6.out` and `v7.out` are the reruns. `SUMMARY.md` is the check's summary as
written, at 7 T (9.4e4 T, 94.5 ms).

| file | what it computes |
|---|---|
| `slabv.py` | the free Wilson Hamiltonian of arXiv:2312.04012 eq. (e1), the counted Trotter circuit, exact references |
| `v1_spectrum_arms.py`, `v1.out` | edge spectrum, construction cross-check, the arms at 16 sweeps |
| `v2_sens.py`, `v2.out` | sweeps, step and ramp-shape sensitivity; slow-ramp exact values |
| `v3_var.py`, `v3.out` | Wick variances and shot counts at 16, 20, 24 sweeps |
| `v4_algebra.py`, `v4.out` | frame changes (2 T per site), string structure, momentum-space preparation |
| `v5_stab.py`, `v5.out` | schedule spread over 18 schedules; Trotter error on the wall row |
| `v6_count.py`, `v6.out` | T count, register and T-depth in the repository conventions (reads `estimates/common.py`) |
| `v7_walls.py`, `v7.out` | wall times of the first result and the campaign |
| `v8_n20.py`, `v8.out` | every printed row change at 20 sweeps |
| `v9_null.py`, `v9.out` | the ramp-off run: every row 16 to 4e-13 |
| `v10_level_spacing.py`, `v10.out` | ramp time times the edge level spacing (card R4-ch09-N05, 2026-12-21) |

The model (`estimates/ch09_chiral_gauge.py`, `_model_2028_inflow`) ports the counting of `v6_count.py` (variant R1:
merged boundary layers, Ch. 8 frame rule, 2-rotation Givens) and the shot rule of `v3_var.py`, and carries the
emulated numbers as `INFLOW_EMULATION`. `estimates/ch09_emulation.py` is a port of `slabv.py` that the tests rerun.
Run from this folder: `python3 v8_n20.py` (seconds), `python3 v6_count.py`.

Record added 2026-12-21 (card R4-ch09-N05). Caveat 7 of `SUMMARY.md` gives ramp time times level spacing as 1.6 and
no script printed it. `v10_level_spacing.py` prints the half-filling gap of the slab, 0.3902. With the 16-sweep ramp
(ramp time 4) the product is 1.56, which is the 1.6. With the 20-sweep ramp that the chapter counts (ramp time 5) it
is 1.95, or 1.80 with the two lowest edge levels of one wall (0.3605 apart). The ramp is not adiabatic at either
value. Since the follow-up card R4-ch09-N05-F (2026-12-22) the model holds the 20-sweep product, 1.95, in
`INFLOW_STATED` and the chapter prints 2.0. The 16-sweep 1.56 and the other products are in `CH09_RECORD_CHECKS`.
