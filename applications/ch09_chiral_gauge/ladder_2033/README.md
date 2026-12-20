# Ch. 9, 2033 target: the gauged 3-4-5-0 ladder

Scripts and outputs behind the 2033 target (target2033, 2026-11-21), copied unchanged except for the repository path
in `count2033.py`. `SUMMARY.md` is the study's summary as written. `ed_out/` holds the exact-diagonalization runs
of the 4 x 2 ladder with six-fermion terms (3.5e7 states), made on a 32-core host; `ed_table.py` reads them.

| file | what it computes |
|---|---|
| `ladder.py` | single-particle hops of the ladder (arXiv:2202.12355, arXiv:2610.42103) with the link phase |
| `free_spec.py`, `free_spec.out` | edge velocity, static stiffness count, the copy rule on the slab |
| `ehrenfest.py`, `ehrenfest.out` | classical holonomy + Gaussian fermions: R at 16 x 4 and 32 x 4, edge slopes, far-row charge |
| `emu_free.py`, `emu_free.out` | exact quantum holonomy on 4 x 2 (624 s): Ehrenfest error 1.7% |
| `calib_mass.py`, `calib_mass.out` | solvable gapped mirror: R against the mirror gap at 16, 32, 48 columns |
| `calib_dyn.py`, `calib_dyn.out`, `calib_ramp*.py`, `calib_ramp.out` | dynamic count and the ramp surrogate |
| `ed_smg.py`, `ed_check*.py`, `single.py`, `ed_table.py`, `ed_table.out` | exact diagonalization with six-fermion terms |
| `trotter_test.py`, `trotter_test.out` | first- and second-order sweeps on 2 x 2 at g = 5.5 |
| `count2033.py`, `count_final.py`, `count_final.out` | register and T count in the repository conventions (4 T per Toffoli since the ruling of 2026-12-20, was 7; `count_final.out` is the rerun) |

The model (`_model_2033_ladder`) ports `count2033.py` and carries the emulated numbers as `LADDER_EMULATION`. The tests
rerun the 48 x 4 static calibration and the 32 x 4 Ehrenfest run (`estimates/ch09_emulation.py`) and parse the other
outputs here. Nothing is compiled and the mirror gap is not computed: the target is conditional on it.
