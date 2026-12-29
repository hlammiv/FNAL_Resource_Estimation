# Open items

What is open as of 2026-12-20, after the rulings of 2026-12-19 and 2026-12-20. A model item is a
judgment the model carries as an input (tagged `Assumed` or `Stated` in the chapter's
`Assumptions`) or a part of a benchmark that is bounded, estimated or left out. Names in backticks
are model fields, and the current values are there. No item changes a printed number until an
author decides it.

Chapters 11 and 12 have no model in this package and are not listed.

## Shared across chapters

- The fault budget of 0.1 expected faults per shot counts T gates only (`eps_l = 0.1 / N_T`). Clifford, idle, measurement and injection faults are not counted. Only Chs. 7 and 8 estimate the bias on their observables.
- The staggered and Wilson hops of Chs. 5, 6, 9 and 10 use the gate counts of arXiv:2612.19261 (`groups.FERMION_PRIMITIVES`, `groups.hop_link_cost`; ruling 2026-12-21). The frame undo, 4 T per flag AND and the Hamming-weight phasing are this package's additions. The paper counts the SU(2) diagonalizers as n_cls N for BT and Q8 but 2 n_cls N for BO and SU(3), and the model follows it. The register takes the larger of the chapter's ancilla allowance and the hop workspace peak, and the squish adds T/7 layers to the depth; both readings are open. Ch. 6 keeps a strict xfail on the color-frame count.
- Rotation synthesis is the `common.py` fit applied to the rotation count. The fit was not checked against compiled sequences at the same tolerance, and the synthesis error budget was not simulated.

## Explicit circuits (`circuits/`)

- Layout, routing, the lattice-surgery schedule, factories and logical noise. The circuits assume all-to-all connectivity.
- Sampling. No shots were drawn, and the shot counts, estimator statistics and wall times of the models are not tested against the circuits.
- Whole-register simulation. The Ch. 5, 7 and 8 circuits are verified as products of blocks or as an exact factorization, not as one statevector.
- Independent counts by another tool. Qualtran and pyLIQTR are not installed, and no automated T-count optimization was run.
- Ch. 2. The exact 36-qubit check is outside the pytest suite. The generator supports only L = 3 per axis.
- Ch. 3. The other five response categories and their one-body proxies of up to 52 strings (`hard_ops_widest_proxy`), the 7Li instance (counted at the widest operator's 52 strings since 2026-12-19), the chiral ground state and the amplitude-estimation circuit (`mlae_2028`) are not built. The model keeps 31 rotation angles in the PREPARE tree where the circuit has 19. The model's T-depth headline assumes a tree of AND gates that is not built. The load is checked on one input state only, and the loaded state at a cut inside a tie is not unique.
- Ch. 4. The QET at L > 4 is checked only at d = 2 and 8. Nothing covers the gauged circuits of the 2033 and later rows.
- Ch. 5. The Hadamard test, the initial state and the observable are not built. g^2 = 1 is a stand-in in the angles, and the Trotter error was not examined.
- Ch. 7. The in-vacuum preparation and the three readout settings are not built. The first frame shear is counted until the preparation can carry its site phase. The accuracy of the K = 8 grid on 4^3 is not checked.
- Ch. 8. The ramp to the false vacuum, the false-vacuum projector and the readout are not built and are carried at 0 T. The headline assumes a readout in the field basis. The benchmark has no Trotter-error or digitization-error estimate on its own lattice, and the 30 workspace qubits are the chapter's count, not derived by a circuit. The toy Trotter comparison was not run on 3x2 at N_phi = 16.

## QAC records (`qac/`)

- Benchmarks without an explicit circuit, the one-step Ch. 5 circuit, the Ch. 3 circuit at 100 configurations and the 8x8 Ch. 8 circuit at N_phi = 4 have no record.
- The QLX, bicycle and PBC reproductions of Chs. 3, 7 and 8 were run before the 4-T convention. Their folds at 7 T per Toffoli are kept and not mapped onto the reported T count. The Ch. 7 record also keeps older bicycle and PBC scripts. A rerun with today's scripts is open.
- No tool of the records charges ten microseconds per layer of measurements, so no reproduced run time includes the measurement time of the model.
- The two Ch. 8 circuits have no QLX result. A scenario with a T factory of lower output error would be a new scenario for all seven records.
- The 8x8 circuit has no cost-table row, since the tabulated machine holds 204 logical qubits.
- The measured files of Chs. 2, 3, 4, 5 and 8 were not run on the bicycle and PBC compilers, which take no classically controlled gate.
- The serial PBC stage times and the stopped QLX runs are in `side_runs.json` and in the record text, not in a `run.json`.
- A QLX release with the scheduling defect fixed, the S-gate round and injection times that the QLX device declares, a lighter Ch. 3 rewriting for the bicycle architecture, the lifted-product architecture for neutral atoms and a compiled schedule on the walking cat architecture are not done.

## Ch. 2, neutrino-nucleus response (`ch02_nu_nucleus.py`)

- The 2033 target is 12C on 8^3 (cards MD1223-97, 2026-12-25). The potential, kinetic, loader and reflection layers are gate lists, tested by state vector on small cases (`c12_circuit/`). The complete 600-qubit shot is not compiled as one circuit. The two current insertions are estimated at 16 T, and the phase gradient states are counted as 48 rotations.
- The overlap (0.57, 0.35 to 0.74) and the gap (7.5 MeV, 4 to 11) are estimates of `c12_target_study/`. The step (0.004 MeV^-1, 0.003 to 0.005, card MD1223-98-1, 2026-12-25) is computed for 18 exact cases with A = 3 to 10 at 111 to 443 MeV, which all stay inside the allowance, a third of the tolerance 0.02 (card R7-ch02-03, 2026-12-25; was 0.0073) (`c12_step_study/`, `c12_momentum_study/`). For 12C it is an estimate from fixed-node inputs, 0.0003 (0.0013 unfavorable). None of the three is a bound for 12C. With all three at their unfavorable ends the campaign takes 133 d.
- No exact case was run at 0.004 itself. Each bias there is the coefficient at 0.005 times the step squared. Between the steps that were run (0.002 to 0.00625) this law holds to 1.6% for 3H and 4He, to 8% and 14% for A = 6 and 8 on 2^3, and three cases have one step only (A = 10, and 4He on 6^3 at 295 and 443 MeV). The largest bias, 0.0060, is a case where it holds to 0.5%. At 0.005 exact 3H is outside the allowance from 221 MeV up.
- The size of the 12C correlator at the measured times is known at the first only: at least 0.07 at 0.04 MeV^-1 (two standard errors, 0.055 at three) from the imaginary-time data (`c12_signal_study/`, card R7-ch02-01, 2026-12-25). At 0.10 and 0.20 the data allow zero to 0.19, and fitted spectra give 0.03 to 0.12, so the tolerance is a sixth to two thirds of the signal there. Fitted, not a bound.
- No exact 12C correlator exists on 8^3, so the model exports no fault-bias error rate for the target. Its strength at the momentum of the insertion (332 MeV) is a fixed-node estimate: static strength 0.185(3), no elastic line seen, limit 0.024. The forward-walked strength drifts with the projection time (range 0.170 to 0.188), and one set of nodes was run.
- The two current insertions are a constant of the count, 16 T in 8 layers, and are not built. At three units of momentum the gates are a controlled T cubed, S cubed and Z, the same 16 T. Built gate by gate they take 6 layers with fan-out and 10 without, against the 8 of the constant.
- The gate lists of the count file carry the rotation angles of step 0.003. The counts and layers do not depend on the angles (tested), but no gate list with the angles of 0.004 is stored.
- The 2033 depth is a layer schedule of the gate lists (`c12_layers`, `c12_circuit/c12_layer_split_target.json`): D_T = 1.3e6, D_M = 4.3e5, F* = 17. Clifford gates, routing and fan-out take no time in it. If each qubit enters only one non-Clifford gate per layer the campaign takes 0.52 yr instead of 55 d (`wall_campaign_one_gate_per_qubit_s`).
- The loader was tested gate by gate on 3 and 4 qubits only, and its angle rounding was not rechecked for the orbitals of the target study. The reflection was tested for each group factor, not for the product.
- 8Be is bound by 1.65(13) MeV against two 4He in the model (`be8_bound_against_two_he4_mev`), where nature has it unbound. Spin dependence, the Coulomb force and two-body currents are omitted.
- Triton record (`triton_check`): the T-depth is a layer schedule on the register (`depth_triton`), not a compiled circuit. It assumes that the loader rotations fan out onto the idle occupation qubits. With a Gray-code chain the campaign is 391 to 562 d instead of 249 d (`2033_model_study/layer_schedule.json`). The counts (`counts("triton", steps)`) are constructive allowances, not a compiled full-register circuit.
- The chapter authors' study files count the rotations coherently at the leading Ross-Selinger term (`circuit(..., convention="study")`, `study_T_per_shot`). Coherent accumulation under the report's fit is in `coherent_T_per_shot` for the 2028 circuit and the triton record.
- The physical accuracy of the finite-volume correlators and the logical-noise behavior of the circuits are not derived.
- The converged-basis 12C row is an evolution-scaling estimate on the legacy assumptions, with no step-error check.

## Ch. 3, Mu2e and neutrinoless double beta decay (`ch03_mu2e_0nubb.py`)

- The 4He load dimension spans 100 to 600 (`d_range`). A chiral ground state could need more than the Minnesota value (`d_he4_computed`).
- The 2033 campaign reads only the spin-dependent element (`si_pinned_fraction`). The two-body parts of VS-IMSRG-evolved operators are not counted.
- <S_p>(27Al), the per-shot variance and the projection success are computed by exact Lanczos in the USDB ground state (`sd_spin_expectation`, `projection_success`, `o_sd`, `sd_shots_per_hamiltonian`). USDB stands in for the evolved Hamiltonian.
- The survey pairs and the oscillator-ladder 27Al cells use a generic 1-2 MeV gap band (`gap_mev`). The 27Al sd target uses the USDB gap, 2.33 MeV (`gap_al27_usdb_mev`), since 2026-11-18. The daughter projection uses the parent's gap.
- The Rabi readout is checked only in f7/2 p3/2 with the companion study's proxy operator (`lam_over_m_*`, `rabi_bias_kb3g_f7p3`). Resonance identification and Trotter and qDRIFT errors are not simulated.
- The Rabi walls are depth-limited (`f_star_per_end`). The 2033 walls assume concurrent Trotter rotations (`trotter_concurrency`, `floor_wall_gate_by_gate_s`).
- A second target to separate operator classes is not counted. No Mu2e-specific spread of the matrix element is quoted.

## Ch. 4, hybrid lattice QCD (`ch04_hybrid_lqcd.py`)

- The polynomial degrees come from a linear program and are carried `Assumed`. At kappa = 1e3 the degree is the fitted law extrapolated.
- The gauged-circuit prefactor is uncited (`scaling_prefactor`).
- The interacting condensate lies between `condensate_free` and `condensate_interacting` and sets the 2033 band.
- Calling the result Tr M^-1 needs a higher d_inv than the classical check of the same polynomial.
- The 2033 walls are depth-bound (`wall_per_shot_s`). Since 2026-12-28 the link load is three parallel unary-iteration subtrees in the register, with their measured erasures counted as measurement layers (`link_subtrees_2033`, `reaction_depth_per_shot`). The depths are the counts of an explicit gate list carried to a unit-prefactor count as ratios, since no link-loading circuit is compiled. The 34 LQ per subtree is not derived (`subtree_lq`. The gate list has 33, or 35 with a copy of the control).
- The Banks-Casher inputs come from a simplified-observable pass (`bc_p_uncertainty`, `bc_wall_band_yr`).
- The post-2033 rung uses the 2033 block encoding. Its link load stays a single unary-iteration tree with its erasures counted (`parallelism_codesign`, `tree_reaction_over_t_depth`). Parallel subtrees are not counted there.
- The disconnected-HVP plan has no coherent variance-reducing estimator (`hvp_site_variance_band`).
- A phase estimator for finite-density reweighting is not counted.

## Ch. 5, quark-gluon-plasma transport (`ch05_qgp_transport.py`)

- The crossover temperature of the simulated theory is unknown (`Tc_lat_2033_MeV`, `T_corners_MeV`). The chapter takes it and the energy-to-temperature map from Euclidean simulation of the same action, an input that is not counted. The in-situ scan (`tc_diag_*`), which gives energy and not temperature, is a record since 2026-11-12 (card RF3-ch5-M2).
- Thermal preparation by a quench assumes eigenstate thermalization (`quench_c`, `quench_ramp_a_s`), checked only on small solvable lattices. A coarser preparation step is not counted.
- The non-freezing H_I trajectory for Sigma(216x3) is assumed by analogy. The hop row is the Sigma(216x3) row of arXiv:2612.19261 (`hop_group_2033`).
- The electric term uses the compiled group Fourier transform (`U_FFT`, `fft_compiled_2033`), which the source states as an upper bound.
- The fit design (`design_A_over_B`, `design_C_over_B`), the normalized correlator Cbar and the decay band (`tau_band_fm`) are inputs.
- The campaign is above the five-year window (`campaign_two_spacings_yr_own`, `campaign_reduction_needed_own`), and the options that would shorten it are not counted.
- The systematics row is scaled from Euclidean results, not extrapolated. The second spacing is on the same lattice, so the two spacings give no continuum limit at fixed physics (`fixed_volume_4cubed_*`).
- A third fit time (`test_time_*`) and a set precision for the 2028 shots (`shots_first_result_2028_at_30pct`) are open.
- The average sign on the 0.4 fm box is not computed.

## Ch. 6, collider physics (`ch06_collider.py`)

- The species readout uses strong-coupling labels and the ramp run backwards (`readout_ramps_2033`). The label-to-hadron map, the adiabaticity far above the vacuum and the misidentification rate are open.
- A per-meson V/PS readout and momentum-resolved N_h(P_h) need a transform that is not built.
- The pair recollides in the 0.8 fm box (`recollision_time_fm`), and box effects on the trend are not established.
- The fragmentation shots are lower bounds (`ff_nh_shot_factor`). The dipole rows rest on a Markovian color model and assumed inputs (`floor_slope_ratio`, `qhat_GeV2_fm`).
- The quench-prepared dipole media assume eigenstate thermalization. The dipole circuits' T-depth is not analysed.
- The species row runs Sigma(72x3) with H_KS, where the freezing point is unchecked.
- The qubitized block encoding behind the 10x cut is assumed.
- n_s and n_M are working assumptions (`pair_clustering`). The vacuum-baseline subtraction (`baseline_subtraction_factor`) and the calibration circuits are in no printed number.
- The Sigma(72x3) transforms run on every link at once, beyond the 115 ancillas. The 6-round schedule that fits is recorded, not used (`applications/ch06_collider/depth_outside_hop.json`).
- The 2033 hop runs one link at a time (`f_star_per_circuit_2033`). A streamed-flag schedule is not adopted.

## Ch. 7, quantum fields in curved space (`ch07_curved_space.py`)

- The 2033 step comes from a mean-field proxy (`verlet_proxy`), checked on a 3-site ring (`exact_reduced_step`). The 3D case is not tested.
- The condensate amplitude is set by the K = 16 register (`condensate_quanta_per_site`), and the scalar shells are read poorly.
- A Gaussian truncation reaches the late fermion n_k closely (`twopi_lo`), so the 5^3 instance is a cross-check.
- The 2028 one-step map is checked against exact de Sitter only coarsely (`ds2028_grid_check`).
- The lattice spacing, the prescribed background a(t) and the choice between fermion spectrum and scalar precision as the target are open.
- Idle storage faults (`idle_qubit_cycles`) are not in the budget, and early faults are not bounded (`fermion_fault_shift`).
- The scanned parameters of the campaign (`profiles_campaign`) are not fixed. The 2028 preparation (`t_prep_2028`) is stated, not derived.

## Ch. 8, electroweak baryogenesis (`ch08_baryogenesis.py`)

- The interacting dressing ramp of the Delta-n preparation is not counted (`free_prep`, `prep_sensitivity`), so the 2033 count and walls are lower bounds.
- Every circuit runs at one MLAE depth, which needs a bound on |p0 A_R| that is not derived (`mlae_branch_bound_needed`, `mlae_derived_bound_ok`).
- The flag contrast (`flag_contrast`) and a m_f (`am_f`) are assumed.
- The bath for the nucleation circuits is estimated, not counted (`filtered_jump_t`, `bath_sweep_t`, `bath_mixing_sweeps`). The Gibbs preparation, the dissipator and the basin projector are carried at 0 T.
- The 2028 decay window and the decrement at the late time are assumed. Exponential decay in that window is unverified.
- The integrated asymmetry is the free-fermion comparator's (`s_int`, `s_int_band`). The interacting, plasma-dressed wall is what the calculation determines.
- The nucleation decrement is the tree-level critical-bubble saddle on the periodic 12x10 lattice at a m_phi = 1 (`bubble_saddle`, `nucl_lambda_over_mphi`), and the second point's factor 2 is assumed (`nucl_second_point_decrement_ratio`). The 10 scan temperatures are a ruling that nothing derives (`n_scan_points`).
- The deepest circuit's fault probability shifts A_R above the per-bin precision (`fault_prob_per_circuit`, `fault_bias_worst_A_R`).
- The tensor-network cost of the 2+1D problem is not estimated.

## Ch. 9, chiral lattice fermions (`ch09_chiral_gauge.py`)

- The 2033 target needs a mirror gap that nobody has computed (`mirror_gap_needed`, `R_vs_mirror_gap`).
- The ramp through the gapping transition is assumed (`ladder_ramp_per_column`) and not emulated.
- The gauged Hamiltonian is this package's construction.
- Nothing at 2033 is compiled. The T-depth is a layer schedule on the 833-LQ register (`ladder_depth`), and the adder depth of the phasing groups sets its range. On the 32 ancillas alone, without the idle arithmetic qubits, the campaign is 55 to 65 d instead of 22 to 32 d (`ladder_2033/layer_schedule.json`).
- The Trotter step is tested on 2 x 2 only (`trotter_gap_shift_2x2`), and the six-fermion terms are emulated at 4 x 2 only (`R_ed_4x2`).
- The 2028 quantization budget is stated (`INFLOW_STATED`), and the shot split is not optimal (`shots_split`).
- The chapter says that in our emulation a vector-like chain gives the same response to the theta ramp as the clock chain. The repository has no script or output for that emulation (`applications/ch09_chiral_gauge/alternatives_edge250/README.md`). Needs the author (added 2026-12-28).
- The printed 1.4-3.2e4 logical qubits of the 3+1D slab hold gauge additions of 1182 and 3897 qubits that have no derivation in the repository, and "begins near 10^4" has no count of its own. The fermion registers alone give 1.3-2.8e4 (`applications/ch09_chiral_gauge/registers_3p1d/README.md`). Needs the author (added 2026-12-28).

## Ch. 10, QCD at finite baryon density (`ch10_finite_density.py`)

- The 2033 QSVT/TPQ count is conditional on a reference with filtered amplitude about 0.1 (`qsvt_amplitude`). No candidate reference meets it.
- The polynomial degree is set in ||H|| (`d_beta`), and a fixed-point sequence needs more filter calls (`qsvt_filter_calls`).
- N_B comes from the strong-coupling site model (`nb_model`, `m_q_mev`). The O(1/g^2) corrections and the coupling are not fixed.
- Whether the chi4/chi2 target should be on the deviation from the baryon baseline is open (`delta_chi4_chi2_abs`).
- The 2028 benchmark counts one ramp step as a lower bound (`hard_ops_is_lower_bound`). The ramp length, the readout grouping and the term variances are open.
- The pressure target needs a classical mu_B = 0 pressure of this Hamiltonian.
- Both T-depths are a rebuilt schedule that assumes the packing widths of Ch. 5 inside the hop (`t_depth_2028`, `t_depth_2033`, `f_star_matched`).
- The digitized path integral has its own sign problem at mu_B = 0, so the classical-comparator verdict is not established.
- The Gibbs-sampler record assumes a mixing time (`c_mix`).
