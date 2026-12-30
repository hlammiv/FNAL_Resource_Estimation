# Ch. 9, 2033 target: the gauged 3-4-5-0 ladder

Scripts and outputs behind the 2033 target (target2033, 2026-11-21), copied unchanged except for the repository path
in `count2033.py`. `SUMMARY.md` is the study's summary as written, at 7 T per Toffoli and serial T-count walls
(9.3e8 T, eps_l 1.1e-10, 10.3 h, 20.4 d, R to 11%). As of 2026-12-28 the model and the chapter give 7.7e8 T per shot,
1.10e5 T per sweep, eps_l 1.3e-10, 11-16 h, 22-32 d and R to 12%. `ed_out/` holds the exact-diagonalization runs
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
| `fit_search.py`, `fit_search.out` | the 40-shot fit with a blind search in omega, same grid for R = 50 and 100 (card R13-ch09-01, 2026-12-29) |
| `shots_omega.py`, `shots_omega.out` | omega fitted to sampled shots of E_w at 40, 240 and 220 shots (card R4-ch09-N06, 2026-12-21) |
| `ed_state_count.py`, `ed_state_count.out` | dimension of the ground-state sector at 4 x 2, 6 x 2, 8 x 2 and 4 x 4 (card R4-ch09-N07, 2026-12-21) |
| `layer_schedule.py`, `layer_schedule.json` | T-depth and measurement layers of one sweep on the 833-LQ register (card MD1223-08-N, 2026-12-23) |
| `count2033.py`, `count_final.py`, `count_final.out` | register and T count in the repository conventions (4 T per Toffoli since the ruling of 2026-12-20, was 7; `count_final.out` is the rerun) |

The model (`_model_2033_ladder`) ports `count2033.py` and carries the emulated numbers as `LADDER_EMULATION`. The tests
rerun the 48 x 4 static calibration and the 32 x 4 Ehrenfest run (`estimates/ch09_emulation.py`) and parse the other
outputs here. Nothing is compiled and the mirror gap is not computed: the target is conditional on it.

Card MD1223-08-N (2026-12-23), layer schedule. `layer_schedule.py` finds the commuting classes of one sweep from
`ladder.bonds` (8 hop classes) and `ed_smg.Model.build_int` (4 classes of 24 six-fermion terms), lays them out on the
clean qubits of the 833-LQ register and agrees with `ladder_depth` in the model on every piece.

| piece | rotation layers | Toffoli or T layers | measurement layers |
|---|---|---|---|
| hops, 156 phasing groups in series | 156 | 1560-4836 | 1560-4836 |
| hop phases | 0 | 8 | 0 |
| six-fermion terms | 14 | 42-56 | 42-56 |
| Coulomb prefix sum, 48 columns in series | 96 | 1824 | 1824 |
| wrap phase, twice | 0 | 188 | 188 |
| two Fourier transforms | 0 | 98 | 98 |
| one sweep | 266 | 3720-7010 | 3712-7002 |

A rotation layer is 27 T layers. The range is the adder depth of a 32-string group, 10 to 31 layers. The register holds
one phasing group, so its 6 weight-bit rotations borrow 5 idle arithmetic qubits. On the 32 ancillas alone the campaign
is 55-65 d. Every hop class at once would need 888 ancillas. The six-fermion rotation, the Coulomb prefix sum and the
wrap phase follow the constructions sketched in `count2033.py`, and Clifford gates and routing take no time.

Records added 2026-12-21.

Card R4-ch09-N06. `SUMMARY.md` states 40 shots for omega to 6% and 1900 for the campaign with no variance behind
them. `shots_omega.py` samples shots of E_w around the mean signal with the zero-point spread of the holonomy,
Var(E_w) = omega / (2 e^2 Lx), which is 0.83 at 48 x 4 for R = 50. The exact 4 x 2 ground state of `emu_free.out` is
8% above this harmonic value. With 40 shots spread over the 47.5 / t1 of evolution the fit gives omega to 1.9% when
omega is the only parameter and 4.1% when amplitude, phase and offset are also fitted. The stated 6% is thus not
reproduced. It is the looser number, so 40 shots are enough for it. One campaign run of 240 shots gives omega to 1.6%.
Faults, Trotter error and excitations left by the ramp are not in the noise. The model keeps 40, 1900 and 6%.

Card R4-ch09-N07. `ed_state_count.py` counts the basis that `ed_smg.py` uses. The 4 x 2 ladder (32 modes) has
3.465e7 states and was diagonalized here. The next ring length, 6 x 2 (48 modes), has 1.47e12 states, 24 TB per
vector. That is 4.6 times the 50-spin run of Wietek and Lauchli (arXiv:1804.05028: 3.2e11 states after symmetry
reduction, 15.5 TB on 3456 cores, read in the paper's table of benchmark runs). The limit of exact diagonalization
for this model thus lies between 32 and 48 modes.
