# Chapter 10: QCD at finite baryon density

Model: `estimates/ch10_finite_density.py`. Tests: `estimates/tests/test_ch10_finite_density.py`. Paper chapter: `applications/app07_finite_density.tex` (not part of this repository). Line numbers below refer to the model file unless another file is named.

## 1. What is estimated

The chapter targets the Kogut-Susskind Hamiltonian of lattice QCD with staggered quarks at nonzero baryon chemical potential, H(mu_B) = H_QCD - mu_B N_B. Gauge links are digitized on the discrete subgroup Sigma(36x3) of SU(3) (108 elements, 8 qubits per link in the compiled encoding of arXiv:2405.05973) and the quarks are mapped to qubits by Jordan-Wigner. The physics goal is the equation of state on a 5 x 5 grid, T in [100, 200] MeV and mu_B in [0, 600] MeV: the pressure p, the baryon density n_B, the susceptibilities chi_2 to chi_4 and the ratio chi_4/chi_2, the lattice counterpart of the net-proton kappa sigma^2 measured in the RHIC Beam Energy Scan.

The model prices three instances, one `resources.json` row each.

- **2028 benchmark.** 2+1D SU(3), V = 2^2, one staggered field (two degenerate light tastes). The validation observable is the ground-state energy E_0(N_B) in two or three baryon-number sectors at T -> 0, and from it the onset chemical potential mu_c = E_0(N_B+1) - E_0(N_B). The state is prepared by an adiabatic ramp; every Trotter term conserves N_B, so the ramp stays in its sector. The model prices one second-order Trotter step, which is a lower bound on the executed ramp.
- **2033 target.** 3D SU(3), V = 2^3, three staggered fields (N_f = 4+2 tastes, since a Hamiltonian has no fourth root). The thermal state proportional to exp(-(H - mu_B N_B)/T) is prepared by a QSVT imaginary-time filter applied to a reference state and boosted by amplitude amplification, the same construction as the thermal route of Chapter 9 (`ch09_chiral_gauge.py`). Each shot reads N_B; its moments give n_B, chi_2, chi_3, chi_4. Two tiers are costed: a first result (one temperature row, 30% on n_B and +-0.3 absolute on chi_4/chi_2) and the campaign (the full grid at an absolute 0.1 on chi_4/chi_2).
- **Post-2033 stretch (co-design row).** Sigma(72x3) (9 qubits per link) on V = 4^3 with three staggered fields. Only the register is computed; no gate count is made for this row (a Sigma(72x3) fast Fourier transform exists, section 7).

## 2. How to run

From the repository root:

```
python -m estimates --chapter ch10                     # this chapter only
python -m estimates --chapter ch10 --intermediates     # also every named intermediate of each era
python -m pytest estimates/tests/test_ch10_finite_density.py -q
python applications/ch10_finite_density/dump_assumptions.py   # the table of section 3, as Markdown
python applications/ch10_finite_density/average_phase.py exact # section 9.1: self-test and exact limits, about three minutes
python applications/ch10_finite_density/depth_schedule.py      # section 9.3: T-depth from the step structure, seconds
```

The Monte Carlo chains of section 9.1 are listed in `run_average_phase.sh` (run it inside this folder, about five minutes per chain on one core).

`--chapter ch10` recomputes the model and writes nothing. It prints (i) the 87 assumptions with value, provenance tag and source (7 Cited, 44 Assumed, 36 Stated-not-derived); (ii) the three rows the chapter writes to `resources.json`; (iii) for each era, the model's logical qubits and per-shot T beside the numbers the chapter box prints, with `[ok]` when they agree within the 10% tolerance, then shots, wall time, required logical error rate, the depth and factory exports, and the primitive-by-primitive T breakdown with each primitive's circuit status. The test file runs in about one minute, most of it in the self-test of `average_phase.py` and in `depth_schedule.py`. On 2026-12-21 52 tests pass and 3 skip (the skipped tests check that the chapter text quotes the model's numbers).

## 3. Assumptions

Every input of the model is a field of the `Assumptions` dataclass (lines 263-641) and carries a provenance tag:

- **Cited**: a published source gives the value; the source column holds its bibliography key.
- **Assumed**: a working assumption of this package or of the chapter, with its reasoning in the note.
- **Stated-not-derived**: the chapter states the number and the model uses it without deriving it; the source column gives the chapter location as the field records it (`app07:line`). Those line numbers may not match the current chapter file line for line; the quoted phrase in the note is the stable anchor. This holds for the rows that feed the headline. The comparison-route records and `n_trotter_2028_original` and `c_mix` quote wording the current chapter no longer contains; they are kept as records and do not enter the boxes.

The table below is the output of `dump_assumptions.py`, which reads the live dataclass; only the grouping is added by the script. Values, sources and notes are the code's own strings, printed unedited; some sources point to internal change-log files and some notes carry internal labels, which are not needed to follow the numbers. The last group holds inputs of comparison routes that the model computes and reports but that do not enter the headline numbers (section 4.9).

87 fields: Assumed 44, Cited 7, Stated-not-derived 36

#### Shared: lattice theory and encoding

| name | value | provenance | source | note |
|---|---|---|---|---|
| `nc` | 3 | Stated-not-derived | app07:91 | N_c=3 is the color count |
| `group` | S36x3 | Stated-not-derived | app07:138,162 | Sigma(36x3), 8 qubits/link (compiled encoding, R1); both boxes |
| `ham` | KS | Cited | arxiv_2405_05973 tab:primcost | Kogut-Susskind: plaquette + E^2 are the chapter's families (a), (b) at app07:96 |

#### Shared: synthesis, Toffoli and hop readings

| name | value | provenance | source | note |
|---|---|---|---|---|
| `eps_syn` | 0.01 | Assumed | TRACKED_CHANGES.md R-TOL (H. Lamm, 2026-09-29) | R-TOL: total synthesis error per shot, report-wide; each circuit sets eps_rot = sqrt(eps_syn / N_rot) from its own rotation count (replaces the Stated fixed 1e-4 of app07:96) |
| `rot_synthesis_paper` | rus | Cited | arxiv_2405_05973,arxiv_2612_19261; apply_log/r18_core.md | E20 ruling (2026-10-01, supersedes R2's papers' convention): every gauge rotation at the full fit '1.15 log2(1/eps) + 9.2', n_rot = the paper's log coefficient / 1.15, the papers' Toffoli constants kept; eps from the R-TOL incoherent (randomized) split. groups.PrimitiveCost.t() prices in it; t_papers() is the slope-only legacy record |
| `toffoli_convention` | and | Cited | arxiv_1709_06648; ruling H. Lamm 2026-12-20 | 4 T per AND, measured uncompute 0 T, wherever a spare qubit exists (was 'textbook', 7 T, as in the papers' tables): the Sigma(36x3) magnetic primitives (in-place Toffolis through the idle hop workspace, t_report), the hop's flags (ANDs into scratch, measured uncompute; FP's squish T taken as printed) and the Hamming-weight adders of hop and mass |
| `hold_convention` | textbook | Cited | arxiv_2612_19261,arxiv_2611_08161; app06 | 7 T per Toffoli kept for the Sigma(36x3) U_FFT, as in Ch. 6. Since card MD1223-92 (2026-12-24) the transform is the truncation of the recursive Sigma(216x3) transform: 669 T + 48 rotations, 92 Toffolis + 25 T. The source prints T counts only and the Toffoli split is inferred from its level circuits (groups.py). Also kept for the QSVT reflections C^{n+1}Z (their ~1000 clean ancillas are not in the register) |
| `hop_synthesis` | rus | Assumed | apply_log/r17_core.md; arxiv_2612_19261 Sec. III | every hop and mass rotation at the full fit 1.15 log2(1/eps) + 9.2 (r17 rule 7; FP prices 9.2 + 1.15 L too) |
| `hop_undo` | True | Assumed | groups.fermion_hop_counts; E21 (1), apply_log/r19_core.md | V_C^dag on both sites after the diagonal hop (the model's addition: FP's 2 C_G counts the two forward applications) |
| `hop_share` | field | Assumed | groups.fermion_hop_counts; arxiv_2612_19261 Sec. IX | FP's N_f copies: color squish and flags per field (ruling H. Lamm 2026-12-21 'full alignment with the citation'; supersedes E21 (1)); 'link' (squish held once per link) is the sensitivity, reported beside it |
| `hop_phasing` | hwp | Assumed | groups.fermion_hop_counts; arxiv_1709_06648 | the 2 N_c N_stag equal-angle Rz of the diagonal hop as one HWP group (derived here) |

#### Shared: wall time and logical error

| name | value | provenance | source | note |
|---|---|---|---|---|
| `t_gate_s` | 1e-06 | Stated-not-derived | app07:151,175 | 1 us per T-gate |
| `shot_overhead_s` | 0.0001 | Assumed | R17 g_rate; ch08_baryogenesis.py | per-shot overhead ~0.1 ms (register init, final readout, decode), report rule; as Ch. 8 shot_overhead_s |
| `meas_layer_s` | 1e-05 | Assumed | arxiv_1905_09749; ruling H. Lamm 2026-12-20 | one layer of mid-circuit measurements with feed-forward (AND uncompute, erase of an in-place AND) is one reaction time. Reaction depth D_R = D_T + D_M. The factory.json schedules give D_T only, so D_M = D_T x (Toffoli layers / fully serial depth of the step), the Toffoli share of the serial step (each Toffoli one layer, each rotation t_rot) carried into the schedule, with the held U_FFT Toffolis left out (no measured uncomputes); toffoli_layer_share. Shot time max(N_T t_gate, D_R t_r) + t0; F* stays N_T / D_T |
| `faults_per_shot` | 0.1 | Assumed | TRACKED_CHANGES.md RULINGS round A | R3 ruling: required eps_l = 0.1 expected faults per shot, report-wide |
| `eps_l_floor` | 1e-08 | Cited | DOE_RFI_2026 | RFI floor, app07:171 |

#### 2028 benchmark: 2+1D SU(3), V = 2^2, ground state at mu_B > 0

| name | value | provenance | source | note |
|---|---|---|---|---|
| `d_2028` | 2 | Stated-not-derived | app07:134,138 | 2+1D SU(3) ground state |
| `L_2028` | 2 | Stated-not-derived | app07:139 | V=2^2 |
| `n_stag_2028` | 1 | Stated-not-derived | app07:139 | 1 staggered field (2 degenerate light tastes) |
| `n_anc_2028` | 100 | Stated-not-derived | app07:93,146 | ~100 ancilla as a sized budget (ruling ch10-ancilla-contents A): primitive workspace 76-132 (groups.py S36x3 + the arXiv:2612.19261 hop registers, groups.hop_workspace, and the mass; phasing groups at k - w(k) ancilla, E26) + 1 Hadamard-test qubit accounted, rest margin |
| `t_cap_2028` | 100000.0 | Cited | DOE_RFI_2026 | 2028 per-shot hard-op cap; app07:134,147 |
| `n_trotter_2028` | 1 | Stated-not-derived | app07:103,143 | one second-order Trotter step is priced; it is 2.3x the 1e5 cap (card MD1223-92, 2026-12-24; was 4.0x at r19), so floor(cap / c_BE) = 0 and no step fits |
| `n_trotter_2028_original` | 10 | Stated-not-derived | app07:103,148 | 'the ten-step adiabatic ramp originally scoped ... does not' fit; re-scoping the validation target is the authors' call |
| `shots_2028` | 2000.0 | Stated-not-derived | app07:150 | ~2e3 shots, single (T,mu_B) point; no eps given |
| `sigma2_2028` | 1.0 | Assumed | r25 task rulings; app07:145 | per-shot variance bound sigma^2 <= 1 of the normalized E_0 estimator; 2e3 shots -> 2.2% rms per sector (author approved 2026-10-02) |
| `n_sectors_2028` | (2, 3) | Stated-not-derived | app07:141 | 'ground-state energies E_0(N_B) in 2--3 sectors' |
| `t_depth_2028` | (52642.84446369492, 109677.10500238946) | Assumed | applications/ch10_finite_density/depth_schedule_output.json, 2028 ends.shot.schedules (depth_schedule.py, README section 9.3) | T-depth of the one-step 2028 shot, rebuilt from the step structure with one hop at a time in the ~100 ancillas (8 hop rounds at the 76-qubit hop workspace): low = the hop's rotations packed inside at the widths of the Ch. 5 schedule (schedule link_parallel_packed_hop, F* 4.33), high = each hop serial inside (link_parallel, F* 2.08). Card R4-ch10-N03-F, option (a), 2026-12-22. Rerun 2026-12-24 with the Fourier transform of card MD1223-92 (was (54947.84446732348, 112245.79205707368), F* 2.17-4.44). Assumed because the packing widths are not shown for this register. Was (26719.289742577264, 40488.90205167576) at 399956.82855117304 T, F* 9.9-15, from a schedule script and factory.json that are lost (card R4-ch10-N03, 2026-12-21). That band needs two hops at once, 152 clean qubits |
| `t_depth_2028_ref_t` | 227745.42840488852 | Assumed | applications/ch10_finite_density/depth_schedule_output.json, 2028 ends.shot.t_per_shot | T count of the one-step 2028 shot that t_depth_2028 was built for (F* 2.08-4.33). Card R4-ch10-N03-F, 2026-12-22. Rerun 2026-12-24 for card MD1223-92 (was 243917.43013178126). Was 399956.82855117304, the r25 step behind the lost schedule |

#### 2033 target: 3D SU(3), V = 2^3, register and step count

| name | value | provenance | source | note |
|---|---|---|---|---|
| `d_2033` | 3 | Stated-not-derived | app07:158,162 | 3D SU(3) |
| `L_2033` | 2 | Stated-not-derived | app07:162 | V=2^3 |
| `n_stag_2033` | 3 | Stated-not-derived | app07:163 | 3 staggered fields (N_f=4+2 tastes) |
| `n_anc_2033` | (250, 750) | Stated-not-derived | app07:97,179 | 250-750 for the 2033 route: BE workspace and the parity ancilla of parallel hops (was the Gibbs route's BE/bath register; relabelled 2026-10-05) |
| `t_ref_2033` | 1000000000.0 | Cited | DOE_RFI_2026 | 2033 per-shot hard-op reference; app07:105,158,169 |
| `beta_h_2033` | 100.0 | Stated-not-derived | app07:87 | beta\|\|H\|\| = 1e2: an assumption carried over from the KMS Gibbs route, never derived. The coupling-independent mass term alone spans V N_c N_stag a m_q = 72 x 0.317 = 22.8/a, so beta\|\|H\|\| >= 225 at T = 100 MeV (beta = 9.87 a; hop, electric and magnetic terms add more, but g^2 is not fixed): d_beta >= 46 and the shot >= 4.3e9 T (referee ch9-ch10-01, 2026-11-09). The chapter now calls it assumed and the shot a lower bound |
| `beta_h_rule_2033` | mass_bound | Assumed |  | RV1118-10c (H. Lamm 2026-11-18, 'use the correct bounds'): the 2033 filter degree at each grid temperature from the spectral width of the mass term, V N_c N_stag m_q / T (a cancels), rounded up since d_beta >= sqrt(beta W ln 1/delta_beta): 46, 41, 38, 35, 33 at T = 100-200 MeV. A rigorous lower bound on the width in the N_B = 0 Gauss-law sector: the two staggered-filled Fock states (even sites full and odd empty, and the reverse) with links in the trivial irrep are colour singlets with N_B = 0 and equal hop, electric and magnetic expectations, and differ in mass energy by 72 m_q. The electric and magnetic widths scale as g^2 and 1/g^2 and g^2 is not fixed; the hop has only the triangle upper bound 24 links x 6 N_stag / (2a) = 216/a, 9.5x the mass width. 'assumed' restores beta\|\|H\|\| = beta_h_2033 at every T (record) |
| `c_mix` | 20 | Stated-not-derived | app07:105 | t_mix = c beta\|\|H\|\| with c ~ 20; 'least controlled constant in the 2033 costing'. Referee F2 (2026-10-04): read as c sweeps of the jump set (t_mix ~ c at per-jump rate 1) |
| `t_depth_2033` | (70804898.90622535, 362134157.4755386) | Assumed | applications/ch10_finite_density/depth_schedule_output.json, 2033 ends.low and ends.high schedules (depth_schedule.py, README section 9.3) | T-depth of the 2033 QSVT shot, rebuilt from the step structure with the hop's rotations packed inside at the widths of the Ch. 5 schedule (schedule link_parallel_packed_hop): low = the lower end of the shot at 750 ancillas (12 hop rounds, F* 31.1), high = the upper end at 250 ancillas (24 rounds, F* 17.3). Card R4-ch10-N03-F, option (a), 2026-12-22. Rerun 2026-12-24 with the Fourier transform of card MD1223-92 (was (74155817.26871, 371912865.2239841), F* 17.4-30.7). Assumed because the packing widths are not shown for this register. With each hop serial inside F* is 3.2-6.3 and the shot would be depth-limited (option (b), not taken). Was (98454105.32846098, 315713175.1043646) at 5520918805.389598 T, F* 17.5-56, from a schedule script and factory.json that are lost (card R4-ch10-N03, 2026-12-21) |
| `t_depth_2033_ref_t` | (2202410283.515969, 6264168413.984868) | Assumed | applications/ch10_finite_density/depth_schedule_output.json, 2033 ends.low.t_per_shot and ends.high.t_per_shot | T counts of the two 2033 shots that t_depth_2033 was built for: the lower end of the shot (1,122 step equivalents, 750 ancillas, F* 31.1) and the upper end (3,128, 250 ancillas, F* 17.3). Card R4-ch10-N03-F, 2026-12-22. Rerun 2026-12-24 for card MD1223-92 (was (2278261378.0825343, 6482527513.535422)). Was the single count 5520918805.389598 of the 2e3-step circuit behind the lost schedule |

#### 2033 target: QSVT/TPQ thermal state (the priced route)

| name | value | provenance | source | note |
|---|---|---|---|---|
| `delta_beta` | 0.0001 | Assumed | ch09_chiral_gauge.py delta_beta; author ruling 2026-10-05 | QSVT filter tolerance delta_beta, as Ch. 9 (app06 delta_beta = 1e-4): d_beta = round(sqrt(1e2 ln 1e4)) = round(30.35) = 30 |
| `filter_success_prob` | 0.01 | Assumed | app07:107,193 ('overlap >~1e-2'); app06 route (iv) | success probability \|\|e^{-beta H/2}\|psi>\|\|^2 of the filter on the reference (amplitude 0.1, the value Ch. 9 presumes); a typical (Haar) reference gives Z e^{beta E_0}/D instead, exponentially small (referee C1) |
| `aa_call_rule` | 2k+1 | Assumed | ch09_chiral_gauge.py aa_call_rule | k rounds of amplitude amplification call the filter 2k + 1 times (as Ch. 9, verifier 2026-10-04); k = ceil(pi / (4 arcsin a)) = 8 at a = 0.1 |
| `ref_rot_per_qubit` | 1 | Assumed | derived here; app06 route (iv) | reference preparation: a product state, one synthesized rotation per system qubit (one-link / one-site marginals), applied with each filter call |
| `qsvt_query_cost` | (2, 4) | Stated-not-derived | app07:107 | each block-encoding query at 2-4x the Trotter-step cost c_step |

#### 2033 target: grid, accuracy targets and shots

| name | value | provenance | source | note |
|---|---|---|---|---|
| `grid_T_mev` | (100, 125, 150, 175, 200) | Assumed | app07:objectives, fig:phase_diagram | 5 evenly spaced temperatures in [100,200] MeV |
| `grid_mu_mev` | (0, 150, 300, 450, 600) | Assumed | app07:objectives, fig:phase_diagram | 5 evenly spaced mu_B in [0,600] MeV |
| `n_T` | 5 | Stated-not-derived | app07:56,165 | 5 temperatures, T in [100,200] MeV |
| `n_mu` | 5 | Stated-not-derived | app07:56,165 | 5 chemical potentials, mu_B in [0,600] MeV |
| `eps_stat` | 0.1 | Assumed | app07:Nshot_fd | absolute target \|delta(chi4/chi2)\| <= 0.1 per grid point, 10% at the hadron-gas value 1 and well defined near zeros of chi4 (referee F1) |
| `eps_chi4_chi2_target` | 0.1 | Stated-not-derived | app07:167 | '10% on chi4/chi2' |
| `eps_pressure_target` | 0.05 | Stated-not-derived | app07 (RECORD; the '5% on p' print retired 2026-11-09, SR-ch10-2) | RECORD: never separately costed (ruling ch10-pressure-5pct a); chi4 at eps=0.1 sets the shots and the chapter now prints 'precision not estimated' for p. A 400-replica MBAR Monte Carlo of the campaign rows (verifier 2026-11-09) gave Delta p 5-9% at mu_B = 150 MeV for T <= 175 MeV and 1-4.5% at mu_B >= 300 MeV |
| `eps_first_result` | 0.3 | Assumed | ruling R1, H. Lamm 2026-10-02 | R1: the minimal first result at 30% statistical error |
| `nb_toy_k2_priced` | 0.01 | Assumed | referee F1; scratchpad referee/ch10_f1.py | kappa_2(N_B) at mu_B = 0 of the priced toy: Skellam in baryons, the same at every T (the true kappa_2 at V = 2^3 is open) |
| `nb_toy_k2_band` | (0.01, 0.1) | Assumed | referee F1 | baryon-Skellam kappa_2(0) band carried beside the priced value |
| `nb_toy_k2_mid` | 0.05 | Assumed | referee F1 | middle of the band |
| `nb_toy_quark_k2` | 0.05 | Assumed | referee F1 | quark-Skellam toy, kappa_2(N_B) at mu_B = 0 (chi4/chi2 = 1/9) |
| `nb_model` | strong_coupling | Assumed |  | author ruling 2026-10-10 ('For 10, do a'): N_B of the 2^3 box from the Hamiltonian strong-coupling site model (nb_sc_logpmf) at m_q_mev; 'skellam' restores the referee-F1 toy at nb_toy_k2_priced (record) |
| `m_q_mev` | 313.0 | Assumed |  | constituent-quark mass, so the strong-coupling baryon m_B = 3 m_q = 940 MeV is the nucleon mass; a m_q = 0.32 at a = 0.2 fm (inside the 0.3-0.7 of the ruling). Lighter quarks (the a m_q = 0.1 of the G6 phase check) give kappa_2 ~ 2 and no campaign; heavier ones starve the T = 100 MeV points of baryon events (m_q_mev_sensitivity) |
| `lattice_spacing_fm` | 0.2 | Stated-not-derived | app07:2033 box | 'a = 0.2 fm (box 0.4 fm)'; converts a m_q to MeV |
| `am_q_light` | 0.1 | Assumed |  | the light-quark mass of the G6 phase check, in lattice units: m_q = 0.1 / a = 98.7 MeV at a = 0.2 fm (RV1118-10d) |
| `m_q_mev_sensitivity` | (400.0, 500.0) | Assumed |  | the grid total is also quoted at m_q = 400 and 500 MeV (m_B = 1.2 and 1.5 GeV; a m_q = 0.41, 0.51 at a = 0.2 fm) |
| `sc_site_degeneracy` | (1, 10, 10, 1) | Assumed |  | DERIVED (Hamiltonian strong coupling, Banks-Susskind-Kogut 1976 / Smit 1980 at leading order): colour-singlet states of a site with 3 staggered fields x 3 colours hold 0, 3, 6 or 9 quarks (flavour decuplets at 3 and 6), n_B = 0..3 on an even site and 0..-3 on an odd site relative to the staggered vacuum, at energy m_B \|n_B\| with m_B = 3 m_q and no flux |
| `sc_min_events` | 30 | Assumed |  | the delta-method variance of k4/k2 presumes non-zero N_B samples; Monte Carlo of the estimator reproduces it at 36 events (the Skellam check at kappa_2 = 0.01, 3.7e3 shots), so every point takes at least 30 events: N >= 30 / P(N_B != 0) |
| `fr_chi_target_abs` | 0.3 | Assumed |  | first result: chi4/chi2 to +-0.3 absolute (3x the campaign's 0.1), because the ratio crosses zero along the T = 150 MeV row at m_B = 940 MeV and a relative target is undefined there; n_B stays at eps_first_result relative |
| `fr_rw_pairs` | (('baryon', 0.01, (125, 600)), ('baryon', 0.05, (175, 600)), ('baryon', 0.1, (175, 600)), ('quark', 0.05, (200, 600))) | Assumed | referee F1 | best two-ensemble pair (mu_B in MeV) for the T = 150 MeV first-result row, found on a 25-MeV grid (scratchpad referee/run2.py); each toy takes min(direct, reweighted) |
| `grid_rw_pairs_k2lo` | ((100, (150, 600)), (125, (125, 600)), (150, (125, 600)), (175, (125, 600)), (200, (150, 600))) | Assumed | referee F1; scratchpad referee/run2.py | best two-ensemble pair per T for the grid at kappa_2(0) = 0.01 (record) |
| `grid_rw_pairs_k2mid` | ((100, (200, 600)), (125, (175, 600)), (150, (175, 600)), (175, (175, 600)), (200, (175, 600))) | Assumed | referee F1; scratchpad referee/run2.py | best two-ensemble pair per T for the grid at kappa_2(0) = 0.05 (record) |
| `campaign_horizon_yr` | 5 | Stated-not-derived | app07:201 | the five-year window: 'Five years hold the first result and the low end of the >~3.8-7.8 yr campaign', 0.77-1.6x the window (2026-12-24). Record of 2026-10-04 (Skellam toy): 'Campaign horizon 5 years', 45.1 yr serial, 2.86e4 shots in 5 years, a 9.0x algorithmic cost reduction |

#### 2033 target: systematics recorded outside the cost model

| name | value | provenance | source | note |
|---|---|---|---|---|
| `sys_subgroup_truncation` | (0.05, 0.1) | Assumed | arxiv_1906_11213, arxiv_2112_08482, arxiv_2405_12204, arxiv_1811_03629 (analogy only). app07 2033 target, Systematics row | RECORD: the 5-10% truncation systematic of the 2033 target for Sigma(36x3). No calculation exists for this group or for Sigma(72x3), so the number is an assumption by analogy (card R4-ch10-N02, 2026-12-21). The analogy is to the two measured cases, both checked against the sources on 2026-12-21. Sigma(360x3) with a modified action reaches a = 0.08 fm and its continuum T_c sqrt(t_0) = 0.2489(11) agrees with the SU(3) values 0.2489(14) and 0.2473(7) (arXiv:1906.11213), with glueball masses at the percent level (arXiv:2112.08482) and Casimir scaling within a few percent (arXiv:2405.12204). SU(2) digitized at about 7 qubits per link has errors of about 10% in short-distance and 2% in long-distance observables (arXiv:1811.03629). The first group has ten times the elements of Sigma(36x3) and the second is another gauge group, so neither bounds the truncation here. Ch. 5 carries the same 5-10% for Sigma(216x3) |

#### Post-2033 stretch: Sigma(72x3), V = 4^3 (register only)

| name | value | provenance | source | note |
|---|---|---|---|---|
| `group_stretch` | S72x3 | Stated-not-derived | app07:197 | Sigma(72x3), 9 qubits/link (compiled encoding, R1) |
| `d_stretch` | 3 | Stated-not-derived | app07:197 | production 3D |
| `L_stretch` | 4 | Stated-not-derived | app07:197 | V=4^3 |
| `n_stag_stretch` | 3 | Stated-not-derived | app07:197 | 3 staggered fields |
| `n_anc_stretch` | (250, 750) | Stated-not-derived | app07:93,197 | the 250-750 BE/bath ancilla of the 2033 route, carried V-independently (ruling ch10-stretch-ancilla a) |

#### Comparison routes (computed, not in the headline numbers)

| name | value | provenance | source | note |
|---|---|---|---|---|
| `c_be_2033_superseded` | 500000.0 | Stated-not-derived | app07:96,105,169 (before R-HOP) | ~5e5 T/step as printed before R-HOP (gauge 3.1e5 + an unsourced hop allowance); superseded by the derived c_BE, kept as a record only |
| `gibbs_2x2_min_steps` | 14 | Stated-not-derived | app07:103 | 'Gibbs sampling on V=2^2 needs >~14 sampler steps': the earlier '>~1e6 T per shot' read at the then 7.25e4 T/step (1e6 / 72,515.5 = 13.8); lower bound, no beta\|\|H\|\| given (item 10) |
| `gibbs_2x2_t_per_shot_superseded` | 1000000.0 | Stated-not-derived | app07:103 (before r17) | '>~1e6 T-gates per shot' as printed before r17; record only |
| `gibbs_beta_h_2028` | 100.0 | Assumed | referee F2; app07:105 | beta\|\|H\|\| for a Gibbs sample at V=2^2: the 2033 value, none is stated for the 2028 instance |
| `gibbs_sweeps` | (10, 40) | Assumed | referee F2; app07:105 | sweeps of the jump set per Gibbs sample, low/high; central = c_mix (20, Stated). One sweep = \|A\| sampler steps |
| `gibbs_eps_channel` | 0.01 | Assumed | referee F2; same budget as common.EPS_SYN | channel-approximation error per Gibbs sample, split evenly over its sampler steps; sets the OFT and B time truncations |
| `gibbs_ctrl_toffoli_per_rot` | 1 | Assumed | referee F2, derived here | controlled Trotter step: each synthesized rotation is controlled by one Toffoli onto an AND ancilla (7 T, MBU uncompute), the control qubit's own phase aggregated into one extra rotation per step; Toffoli/Clifford compute-uncompute pairs need no control |
| `gibbs_structure` | ('one OFT, no inverse, no coherent term', 'OFT and its inverse + coherent term B and its inverse', 'central x K, the per-unit-time segment order of black-box Lindbladian simulation, K = ln(t/eps)/lnln(t/eps)') | Assumed | arxiv_2311_09207 eqs. OpOFT, mainBDef, b1, b2; Thm. I.2 | controlled evolution per sampler step, low/central/high (Gaussian weight, sigma_E = 1/beta; OFT window e^{-t^2/beta^2}, \|t\| <= beta sqrt(ln 1/eps_u); B: \|t\| <= ln(1/eps_u)/(2 pi), \|t'\| <= sqrt(ln(1/eps_u)/4)). Time register in sign-magnitude form: the palindromic second-order step has S(-dt) = S(dt) with negated angles, so the sign is CNOT conjugation (Clifford) and a window [-T, T] costs controlled evolution T per side (offset binary: 2T, central +40%). Low drops B, so it is a floor without exact KMS detailed balance. Central = one query per unit time: not given by Thm. I.2 (which gives x K); supported up to an unpriced O~(1) constant by the discrete-time channel of arXiv:2405.20322 |
| `chain_reuse_gain` | (3, 30) | Assumed | shot audit Ch. 10 (readout_levers 4) | continuing one Gibbs chain with a non-demolition N_B readout: cost per sample ~ tau_int ~ 2 t_rel instead of t_mix; ~10x central, 3-30x (conditional on fault dissipation and mid-circuit Gauss checks) |
| `chain_reuse_steps_per_tau` | 200 | Assumed | shot audit Ch. 10 (readout_levers 4) | Gibbs steps per N_B autocorrelation time at the 10x central gain (2e3 / 10); 0.1 faults in that window sets eps_l |
| `eps_qsp` | 0.001 | Stated-not-derived | app07:107 (before 2026-10-05) | record: d_QSP was evaluated at eps=1e-3 |
| `R_warm_stated` | 10 | Stated-not-derived | app07:107,192 (before 2026-10-05) | record: 'R ~ 10' rounds with 2 queries per degree (20 filter-equivalents; now 2k + 1 = 17) |
| `qsvt_rail_stated` | (3000000000.0, 6000000000.0) | Stated-not-derived | app07:107 (before 2026-10-05) | record: '~3-6e9 T' (2.86e9-5.81e9 derived at R = 10, 2 queries, d = 26.3) |
| `d_qsp_stated` | 26 | Stated-not-derived | app07:106 (before 2026-10-05) | record: 'd_QSP ~= 26' (26.3 at eps = 1e-3) |

## 4. How the numbers are built

The chain is register, then rotation tolerance, then the cost of one Trotter step, then the cost of one shot, then shots, then wall time. Every number quoted here is a key of `model(a, era).intermediates` (shown in backticks) or a line of the primitive breakdown, and, where a test pins it, the test is named.

### 4.1 Logical qubits (`_geometry`, lines 648-661)

N_q = d L^d q_G + N_stag N_c L^d + N_anc: links times qubits per link, plus one qubit per color per field per site, plus an ancilla budget.

| instance | gauge | fermion | ancilla | total (`lq_total`) | test |
|---|---|---|---|---|---|
| 2028 | 8 links x 8 = 64 | 1 x 3 x 4 = 12 | 100 | 176 | `test_2028_register_components` |
| 2033 | 24 links x 8 = 192 | 3 x 3 x 8 = 72 | 250-750 | 514-1014 | `test_2033_register_components` |
| stretch | 192 links x 9 = 1728 | 3 x 3 x 64 = 576 | 250-750 | 2554-3054 | `test_codesign_register` |

The 2028 budget of 100 ancillas is itemized (`ancilla_workspace` in `_model_2028`): U_FFT 9 (an upper bound, was 8 before card MD1223-92), U_Tr 7, U_inv 4, U_mul 2, the hop's Hamming-weight-phasing group HWP(6) 4, the hop registers of arXiv:2612.19261 (angle register 29, color-squish scratch 47, eigenclass register 5, squish scratch 23), the mass HWP(3) 1 and the repeat-until-success synthesis ancilla 1 (itemized 2026-10-09, as in Chs. 6 and 9). With serial reuse the workspace is 76; without reuse it is 132. With one Hadamard-test qubit the algorithmic register is 153-209 (`algorithmic_register`; `test_2028_ancilla_budget_accounting`), so the 176 hold it with reuse and not without. The 2033 band of 250-750 (block-encoding workspace and the parity ancillas of hops run in parallel) is Stated and not itemized.

### 4.2 Rotation tolerance (`_rot_per_step`, lines 740-756; `_eps`, lines 893-895)

Synthesized rotations are counted from the gate tables, independent of the tolerance. Each circuit then sets its own tolerance eps_rot = sqrt(0.01 / N_rot) (`common.eps_rot_for`), so the total synthesis error per shot is 0.01, and every rotation costs 1.15 log2(1/eps_rot) + 9.2 T (`common.t_per_rotation`). No iteration is needed because N_rot does not depend on eps.

Rotations per Trotter step (`n_rot_per_step`): 7,100 at 2028 (2,844 gauge + 4,248 hop + 8 mass) and 46,784 at 2033 (8,616 + 38,136 + 32). The gauge part per link is U_Tr (d-1)/2 x 7 + 2 U_FFT x 48 + U_phi x 256: 355.5 at d = 2 and 359 at d = 3. Before card MD1223-92 (2026-12-24) the transform had 102 rotations and the counts were 7,964 and 49,376.

| circuit | N_rot per shot | eps_rot | T per rotation | test |
|---|---|---|---|---|
| 2028, one step | 7,100 | 1.187e-3 | 20.377 | `test_rtol_rotation_count_and_tolerance` |
| 2033, 2e3 plain steps (step price quoted in the chapter) | 9.357e7 | 1.034e-5 | 28.246 | same |
| 2033 QSVT shot, low end | 52,496,722 | 1.380e-5 | 27.767 | `test_2033_hard_ops_product`, `test_2033_qsvt_matches_ch09_construction` |
| 2033 QSVT shot, high end | 146,345,647 | 8.266e-6 | 28.617 | same |

`test_rtol_rotation_count_matches_the_breakdown` checks that no synthesized rotation is missed: the change of the T-count between two tolerances equals 1.15 N_rot log2(eps_1/eps_2) to 1e-9.

### 4.3 One Trotter step: c_step = gauge + hop + mass (`_t_per_step`, lines 734-737)

**Gauge terms** (`_per_link`, lines 664-677; `groups.magnetic_per_link` and `groups.electric_per_link`, `groups.py` lines 466-487). Per link per step the Kogut-Susskind multiplicities of arXiv:2405.05973 (tab:primcost; `groups.PRIMCOST`, `groups.py` lines 145-148) are U_inv 3(d-1), U_mul 3(d-1), U_Tr (d-1)/2 for the plaquette, and two Fourier transforms plus one diagonal phase U_phi for the electric term. Since 2026-12-24 (card MD1223-92, option (a)) the transform is the recursive Sigma(216x3) transform truncated to Sigma(36x3) (arXiv:2612.19261 Table XIII, level costs arXiv:2611.08161 Table 9). It replaces the FFT of arXiv:2408.00075 (532 + 102), which `groups.py` keeps as `U_FFT_2408_00075` for that paper's closed form. One transform is 1,647 T at the 2028 tolerance (was 2,620) and 2,002-2,043 T inside the 2033 shot (was 3,369-3,455). Each primitive costs t_const + n_rot (1.15 log2(1/eps) + 9.2) (`groups.PrimitiveCost.t`), with the papers' Sigma(36x3) values U_inv 119 + 0, U_mul 308 + 0, U_Tr 378 + 7, U_FFT 669 + 48, U_phi 0 + 256 (Toffolis at 7 T in t_const. Since 2026-12-20 the magnetic terms count them at 4 T: U_inv 68, U_mul 176, U_Tr 216 + 7 rotations. U_FFT keeps 7 T for its 92 Toffolis, plus 25 T; n_rot read as the papers' log coefficient over 1.15).

| | magnetic T/link | electric T/link | gauge T/step | test |
|---|---|---|---|---|
| 2028 (eps 1.187e-3) | 911.3 | 8,510.5 | 8 x 9,421.9 = 75,374.9 | `test_per_link_costs_are_the_papers_numbers`, `test_2028_per_step_cost_derived_from_the_papers` |
| 2033 (eps 1.034e-5) | 1,877.7 | 11,280.6 | 24 x 13,158.3 = 315,799.0 | `test_2033_c_be_consistent_with_compiled_floor` |

The electric term is 90% of the 2028 gauge cost (`electric_share`). Without the FFT it would be 775 (2028) to 810 (2033) times larger (`naive_over_fft`).

**Staggered hop** (`_hop_link`; `groups.fermion_hop_counts` and `groups.hop_link_cost`). The gate counts come from arXiv:2612.19261 (bibliography key `arxiv_2612_19261`, `groups.FERMION_PRIMITIVES["S36x3"]`; ruling 2026-12-21, "full alignment with the citation"). A hop on a link applies a color frame V on both sites, a diagonal hop, and V^dag on both sites. Per link per step, at the chapter's readings (`hop_undo` True, `hop_share` "field", `hop_phasing` "hwp"; 4 T per AND with measured uncompute):

| piece | 2028 (N_stag = 1) | 2033 (N_stag = 3) | how it is counted |
|---|---|---|---|
| color squish and flags | 7,240 T | 21,720 T | per field: 2 x 3,124 squish T + 4 x 62 flag ANDs (V and V^dag on both sites) |
| color rotations | 288 rotations = 5,868.4 T | 864 = 24,404.5 T | 72 per frame application x 4 applications x N_stag |
| hop squish and flags | 828 T | 2,484 T | per field: 2 x 214 squish T + 100 flag ANDs |
| diagonalizers | 60 x (2 T + 4 rot) = 5,010.4 T | 180 x (2 T + 4 rot) = 20,697.1 T | 2 x 10 classes x 3 colors x N_stag |
| phasing | HWP(6): 3 rot + 4 AND = 77.1 T | HWP(18): 5 rot + 16 AND = 205.2 T | the 2 N_c N_stag equal-angle Rz as one Hamming-weight-phasing group |
| **per link** (`hop_t_per_link`) | 352 AND + 6,796 T + 531 rot = **19,023.9** | 1,060 + 20,388 + 1,589 = **69,510.8** | |
| per step (`hop_t_per_step`) | x 8 = 152,191.5 | x 24 = 1,668,259.0 | |

The color frame (first two rows) is 69% of the 2028 hop and 66% of the 2033 hop (`hop_colour_frame_share`). The model also carries the alternative readings: the squish shared by the fields (`hop_t_per_link_share_link`, 55,358.8 T/link at 2033; the same at 2028), dropping the frame undo (`hop_t_per_link_no_undo`, 15,593.7 at 2028), and the paper's printed N_f C^S (`hop_t_per_link_fp_printed`, 17,756.6 at 2028). The hop's gate counts did not change on 2026-12-24. Its T moved because the rotation tolerance did. These are pinned in `test_2028_per_step_cost_derived_from_the_papers`, `test_2033_c_be_consistent_with_compiled_floor` and `test_hop_reading_is_the_paper`.

**Staggered mass** (`_mass_site`, lines 728-731; `groups.staggered_mass_site`, `groups.py` lines 989-1003). One Rz per color and field on each site, the N_c N_stag equal angles grouped as one HWP group. Because N_B commutes with H, the mu_B N_B term adds the same angle to every copy on a site and folds in at no cost. HWP(3) is 2 rotations + 1 Toffoli = 44.75 T per site (x 4 sites = 179.0 T); HWP(9) is 4 rotations + 7 Toffolis = 141.0 T per site (x 8 = 1,127.9 T).

**The step** (`c_be_t_per_step`): at 2028, 75,374.9 + 152,191.5 + 179.0 = **227,745.4 T**, 2.3 times the 1e5 cap, so no step fits (`steps_under_cap` = 0). At 2033 and the tolerance of 2e3 plain steps, 315,799.0 + 1,668,259.0 + 1,127.9 = 1,985,185.9 T, of which the hop is 84% (`hop_share_of_c_be`). Inside the QSVT shot the same step is re-priced at that circuit's tolerance: 1,962,760 T at the low end and 2,002,540 T at the high end (`qsvt_c_step`). Before card MD1223-92 the steps were 243,917.4 T and 2,054,032.0 T.

### 4.4 2028 per-shot T and breakdown (`_model_2028`, lines 1197-1386)

The per-shot count is the one priced step, 227,745.4 T (`hard_ops`; `test_2028_hard_ops_band_and_breakdown`). Breakdown as printed by `--chapter ch10`:

```
magnetic_U_inv                  24 x       68 =       1632  COMPILED
magnetic_U_mul                  24 x      176 =       4224  COMPILED
magnetic_U_Tr                    4 x    358.6 =       1435  COMPILED
electric_U_FFT                  16 x     1647 =  2.635e+04  COMPILED
electric_U_phi                   8 x     5216 =  4.173e+04  COMPILED
hop_colour_squish_and_parity     8 x     7240 =  5.792e+04  SCALING
hop_colour_rotations             8 x     5868 =  4.695e+04  SCALING
hop_squish_and_flags             8 x      828 =       6624  COMPILED
hop_diagonalizers                8 x     5010 =  4.008e+04  COMPILED
hop_phasing_hwp                  8 x    77.13 =        617  SCALING
mass_hwp_rotations               8 x    20.38 =        163  SCALING
mass_hwp_toffolis                4 x        4 =         16  COMPILED
```

The executed circuit is the whole ramp plus the energy readout. A ten-step ramp priced as its own circuit (N_rot 71,000, eps_rot 3.75e-4) is 2.41e6 T (`ramp_original_t`; `test_2028_per_step_cost_derived_from_the_papers`). The ramp length, the preparation error and the grouped readout of H are not priced.

### 4.5 2033 per-shot T: the QSVT thermal filter (`qsvt_thermal`, lines 822-866; `qsvt_band`, lines 869-874)

- Degree: beta||H|| comes from the spectral width of the mass term at each temperature (ruling 2026-11-18, `beta_h_rule_2033`), 113 at T = 200 MeV to 225 at 100 MeV. The degree sqrt(beta||H|| ln(1/delta_beta)), rounded up, is then d_beta = 33, 35, 38, 41 and 46 from 200 down to 100 MeV. The assumed beta||H|| = 100 with d_beta = 30 is a record (`qsvt_assumed_record`). The polynomial is in e^{-beta H/2} alone: N_B commutes with H, so the e^{beta mu_B N_B/2} weight rides on the reference's sector weights and the degree does not depend on mu_B.
- Amplification: amplitude a = sqrt(0.01) = 0.1, k = ceil(pi / (4 arcsin a)) = 8 iterations, 2k + 1 = 17 filter calls (`qsvt_filter_calls`), 17 x 33 = 561 (200 MeV) to 17 x 46 = 782 (100 MeV) block-encoding queries (`qsvt_queries`).
- A query costs 2-4 Trotter steps (Stated), so a shot is 1,122-3,128 step equivalents, the low end at 200 MeV and 2 steps per query, the high end at 100 MeV and 4 (`qsvt_step_equivalents`).
- N_rot = step equivalents x 46,784 + 17 x 264 (product reference, one rotation per system qubit per call) + (17 x (d_beta + 1) + 8) (QSVT phases and one phase per amplification iteration), which sets each end's tolerance (section 4.2).
- T = step equivalents x c_step(eps) + (reference + phase rotations) x T per rotation + 8 reflections x 1,014 Toffolis x 7 T. Each reflection about the start state is priced on the full high-end register of 1,014 qubits at both ends (n - 1 Toffolis per C^nZ; an upper bound at the 514-LQ end, as the chapter's 'at most 1014 Toffolis' says). N_B is read in the computational basis with no T.

| end | filter | reference | phases | reflections | **T per shot** |
|---|---|---|---|---|---|
| low (2 steps per query) | 2,202,212,612 | 124,616 | 16,271 | 56,784 | **2,202,410,284** |
| high (4 steps per query) | 6,263,960,103 | 128,433 | 23,094 | 56,784 | **6,264,168,414** |

Everything besides the filter is under 1e-4 of the shot (`qsvt_overhead_share`, 9.0e-5 and 3.3e-5). The shot is 2.2-6.3 times the 1e9 reference (`reference_fraction`). Pinned by `test_2033_hard_ops_product` and `test_2033_qsvt_matches_ch09_construction`; `test_qsvt_rounds_follow_the_success_probability` checks that a smaller success probability raises the cost through k. The breakdown (low end, 15 primitives, as printed by `--chapter ch10`):

```
magnetic_U_inv               1.616e+05 x       68 =  1.099e+07  COMPILED
magnetic_U_mul               1.616e+05 x      176 =  2.844e+07  COMPILED
magnetic_U_Tr                2.693e+04 x    410.4 =  1.105e+07  COMPILED
electric_U_FFT               5.386e+04 x     2002 =  1.078e+08  COMPILED
electric_U_phi               2.693e+04 x     7108 =  1.914e+08  COMPILED
hop_colour_squish_and_parity 2.693e+04 x 2.172e+04 =  5.849e+08  SCALING
hop_colour_rotations         2.693e+04 x 2.399e+04 =   6.46e+08  SCALING
hop_squish_and_flags         2.693e+04 x     2484 =  6.689e+07  COMPILED
hop_diagonalizers            2.693e+04 x 2.035e+04 =   5.48e+08  COMPILED
hop_phasing_hwp              2.693e+04 x    202.8 =  5.462e+06  SCALING
mass_hwp_rotations            3.59e+04 x    27.77 =  9.969e+05  SCALING
mass_hwp_toffolis            6.283e+04 x        4 =  2.513e+05  COMPILED
qsvt_reference_rotations          4488 x    27.77 =  1.246e+05  SCALING
qsvt_signal_rotations              586 x    27.77 =  1.627e+04  SCALING
qsvt_reflection_toffolis          8112 x        7 =  5.678e+04  SCALING
```

### 4.6 Shots

**2028.** 2e3 shots per sector are Stated. With H normalized by the total norm lambda of its measured terms and a per-shot variance sigma^2 <= 1 (Assumed), that is sqrt(1/2000) = 2.24% of lambda per sector and sqrt(2) x 2.24% = 3.16% of lambda on mu_c (`eps_per_sector`, `eps_mu_c_over_lambda`; the per-sector value is pinned by `test_r25_2028_exports_and_sectors`).

**2033 campaign** (`ratio_variance_per_sample`, lines 1129-1161; `grid_shots_direct`, lines 1168-1176). The estimator of chi_4/chi_2 is the ratio of k-statistics r = k_4/k_2 of the N_B samples. Each shot is an independent preparation, so the variance is V_1/N with V_1 the delta-method (influence-function) variance per sample; shots per grid point are V_1/delta^2 at delta = 0.1 absolute. Since 2026-10-10 (author ruling, option (a)) N_B comes from the Hamiltonian strong-coupling site model (`nb_sc_logpmf`): a site holds colour-singlet clusters of 0, 3, 6 or 9 quarks (degeneracies 1, 10, 10, 1 for three staggered fields, `sc_site_degeneracy`), n_B = 0..3 on an even site and 0..-3 on an odd site relative to the staggered vacuum, at energy m_B |n_B| with m_B = 3 m_q, and the box is the convolution of its 8 sites. m_q = 313 MeV (`m_q_mev`), the constituent value, so m_B = 940 MeV (a m_q = 0.32 at a = 0.2 fm); kappa_2(mu_B = 0) runs from 6.7e-3 at T = 100 MeV to 0.64 at 200 MeV, 1.6 at (200, 600) MeV (`kappa2_mu0_by_T`, `kappa2_by_point`). The bracket that forced the change: at the a m_q = 0.1 of the phase check both the free end (1.6-2.0; on the periodic 2^3 lattice the two links joining each site pair carry equal staggered phases and the hop cancels) and the strong-coupling end (2.2-3.4) give kappa_2 ~ 2, two hundred times the Skellam toy's 0.01 (scratchpad ch10_kappa2/bracket.py). The delta method presumes non-zero N_B samples, so every point also takes at least 30 events, N >= 30 / P(N_B != 0) (`sc_min_events`; Monte Carlo reproduces the formula at 36 events and fails without events; the floor binds at (100, 0) MeV). The campaign samples two ensembles per T row, at mu_B = 25-50 and 600 MeV, and reweights them to the other points with exact positive weights (`grid_rw_pairs_sc_mev`), 61% fewer shots than sampling every point (`reweighting_saving_sc`). The Skellam toys (`nb_toy_logpmf`, kappa_2(0) = 0.01 at every T) are records.

| quantity | value | key | test |
|---|---|---|---|
| campaign shots, two reweighted ensembles per T row (strong coupling, m_q = 313 MeV) | 46,492 | `shots_total` | `test_2033_shots_from_eq_nshot` |
| every point sampled | 118,331 | `shots_total_direct` | same |
| per point, min (T = 125, mu_B = 0) to max (T = 100, mu_B = 300 MeV) | 2,940 - 5,709 | `shots_per_point_min`, `_max` | same |
| every-point grid at m_q = 400 / 500 MeV | 202,005 / 2,097,332 | `grid_shots_sc_by_m_q` | `test_strong_coupling_nb_model` |
| Skellam record, kappa_2(0) = 0.01 | 257,603 | `shots_total_skellam_record` | `test_2033_shots_from_eq_nshot` |
| Skellam record at kappa_2(0) = 0.05 / 0.1 | 907,698 / 2,240,611 | `grid_shots_k2_mid`, `_hi` | `test_f1_kappa2_records` |
| quark-Skellam toy (kappa_2 = 0.05), 0.1 absolute / 10% relative | 4,787 / 387,747 | `grid_shots_quark_abs`, `_rel` | same |
| Skellam record: reweighting from two ensembles per T row | saves 11% at 0.01, costs 42% more at 0.05 | `reweighting_saving_k2_lo`, `reweighting_ratio_k2_mid` | same |

**2033 first result** (`row_samples_sc`). The T = 150 MeV row: n_B to 30% relative for mu_B >= 150 MeV and chi_4/chi_2 to +-0.3 absolute at all five mu_B (`fr_chi_target_abs`; the strong-coupling ratio crosses zero along the row, so a relative target is undefined there), with the event floor on the sampled ensembles. The model takes the smaller of direct sampling (2,526, `fr_sc_direct`) and reweighting from the best pair of ensembles on the 25-MeV grid ((50, 600) MeV, 1,006, `fr_sc_reweighted`): 1,007 samples (`fr_samples`; `test_r25_2033_first_result`). Delta p is taken from the same samples. The Skellam-toy range 2,926 - 15,861 is a record (`fr_samples_skellam_record`).

### 4.7 Wall time, depth and factories (`_wall_shot_at_baseline`, lines 885-890; `common.depth_exports`)

One machine, serial: wall per shot = max(N_T x 1 us, D_R x 10 us) + 0.1 ms, with D_R = D_T + D_M, D_T the T-depth, D_M the layers of measured AND uncomputations (D_T x `toffoli_layer_share_2028`/`_2033`, the Toffoli layers' share of the serial step outside the held U_FFT) and 10 us the reaction time per layer. F* = N_T / D_T as before.

**Since 2026-12-20 (4 T AND ruling).** Toffolis with a spare qubit cost 4 T; the Sigma(36x3) U_FFT and the QSVT reflections stay at 7 T. 2028: T 3.25e5 (3.3x the reference), F* 8.0-12.2, D_M 2389-3620, D_R 2.91e4-4.41e4, 0.441 s per shot, 14.7 min per sector, 29-44 min for 2-3 sectors, eps_l 3.1e-7. 2033: T 2.8-7.9e9, F* 15.8-50.7, 2.8-7.9e3 s per shot, first result 37-76 d, campaign 4.8-9.8 yr (0.49-1.0 yr per point), floor 0.98-6.4 yr, eps_l 1.3e-11 (3.6e-11).

**Since 2026-12-21 (depth rescaled, ruling "accurate and consistent").** Neither factory band was re-run after the 4 T AND or the arXiv:2612.19261 hop. Each band is now scaled by T_now / T_ref at each end, T_ref the count the schedule was built for (`t_depth_2028_ref_t`, `t_depth_2033_ref_t`), which keeps the schedule's F*. 2028: T 2.44e5, D_T 1.63e4-2.47e4 (`depth_scale_2028` 0.610), F* 9.9-15, D_R 1.66e4-2.52e4, 0.252 s per shot (still depth-limited against 0.244 s serial), 8.4 min per sector, 17-25 min for 2-3 sectors. 2033: F* 17.5-56 (`f_star_matched`; was 13-42 against the live `t_hsim_lower_bound`), cross-paired export 6.1-160, walls unchanged (serial at both ends), floor 0.72-4.7 yr, inside the five-year window at both ends (was 0.97-6.3 yr).

**Since 2026-12-22 (rebuilt depths, card R4-ch10-N03-F, option (a)).** The depth inputs are the rebuilt schedule of section 9.3, read from `depth_schedule_output.json`. They stay Assumed because the packing widths inside the hop are those of the Ch. 5 schedule and are not shown for this register. 2028: one hop at a time in the ~100 ancillas, D_T 5.49e4 (hop packed inside) to 1.12e5 (hop serial inside), F* 2.2-4.4 (was 9.9-15), D_R 5.61e4-1.15e5, the shot depth-limited at both ends at 0.56-1.15 s (was 0.252 s), 19-38 min per sector (was 8.4), 37-115 min for 2-3 sectors (was 17-25). `wall_per_shot_baseline_s` is now a (low, high) pair. 2033: the packed hop, D_T 7.42e7 at the lower end of the shot with 750 ancillas and 3.72e8 at the upper end with 250, F* 17.4-30.7 (`f_star_matched`, was 17.5-56), cross-paired export 6.1-87 (was 6.1-160). The shot stays T-count limited at both ends, so the per-shot, first-result and campaign wall times do not move. The depth floor of the campaign is 1.3-4.7 yr (was 0.72-4.7), so one year is no longer reachable with more factories (`fits_1yr_matched` False at both ends, 40 factories needed against F* 30.7). `t_depth_2033_ref_t` is now a pair, the T count of the shot each depth was built for, and both depth scales are 1.

**Since 2026-12-24 (new Fourier transform, card MD1223-92, option (a)).** The Sigma(36x3) transform is the truncation of the recursive Sigma(216x3) transform, 669 T + 48 rotations (was 532 T + 102), and `depth_schedule.py` was rerun with it. 2028: T 2.28e5, D_T 5.26e4-1.10e5, F* 2.1-4.3, D_R 5.38e4-1.12e5, 0.54-1.12 s per shot, 18-37 min per sector, 36-112 min for 2-3 sectors, eps_l 4.4e-7. 2033: T 2.2-6.3e9, D_T 7.08e7 and 3.62e8, F* 17.3-31.1, cross-paired export 6.1-88, 2.2-6.3e3 s per shot, first result 30-60 d, campaign 3.8-7.8 yr, depth floor 1.3-4.6 yr, eps_l 1.6e-11 (4.5e-11). No logical-qubit count moves.

- **2028.** D_T = 5.26e4 - 1.10e5 (Assumed, the rebuilt schedule of section 9.3; `t_depth_2028`), F* = 2.1 - 4.3 (`f_star`). Since F* < 10 at both ends, the shot is depth-limited: 0.538 - 1.121 s instead of 0.228 s serial. 2e3 shots give 1,076 - 2,242 s = 18 - 37 min per sector (`wall_time_s`) and 2,152 - 6,725 s = 36 - 112 min for 2-3 sectors (`wall_campaign_s`). Tests: `test_2028_shots_wall_and_eps_l`, `test_r25_2028_exports_and_sectors`.
- **2033.** Each end's depth is the rebuilt schedule at that end's own T count (`depth_scale` 1), giving F* = 17.3 - 31.1 (`f_star_matched`). The shot is serial at both ends: 2,202 - 6,264 s, 37 - 104 min (`wall_per_shot_s`). The contract export `f_star` pairs the bands crosswise (6.1 - 88) and its low corner is not a real circuit; the walls use the matched ends. Tests: `test_2033_wall_time_chain`, `test_r25_2033_exports`.

| 2033 quantity | value | key |
|---|---|---|
| first result (1,007 shots) | 29.6 - 60.1 d | `wall_first_result_d` |
| campaign, 46,492 shots (two reweighted ensembles per T) | 3.83 - 7.77 yr | `wall_campaign_yr` |
| campaign sampling every point, 118,331 shots | 9.7 - 19.8 yr | `wall_campaign_direct_yr` |
| one directly sampled grid point | 0.39 - 0.79 yr | `wall_single_point_yr` |
| depth floor of the campaign (unlimited factories) | 1.3 - 4.6 yr (since 2026-12-24, was 1.3 - 4.7; before 2026-12-22 0.72 - 4.7) | `floor_wall_campaign_yr` |
| campaign over the 5-year window | 0.77 - 1.55x (the low end fits) | `horizon_reduction_needed` |
| per-shot T that would fit 5 years at the same shots | 3.4e9 | `t_per_shot_to_fit_horizon` |
| Skellam records: campaign at kappa_2(0) = 0.05 / 0.1 | 57 - 117 / 142 - 288 yr | `grid_wall_k2_mid_yr`, `grid_wall_k2_hi_yr` |

### 4.8 Required logical error rate

eps_l = 0.1 / N_T, so that a shot accrues 0.1 expected faults. 2028: 0.1 / 227,745 = 4.39e-7, so the RFI rate of 1e-8 suffices. 2033: 1.60e-11 at the upper end of the shot and 4.54e-11 at the lower, 220 - 626 times below the RFI rate; at 1e-8 a shot would accrue 22 - 63 faults (`eps_l_required`, `rfi_over_eps_l`, `faults_at_rfi_floor`; `test_2033_logical_error_row`).

### 4.9 Comparison routes the model also computes

These are reported in the chapter text but are not the headline.

- **The same filter at V = 2^2** (beta||H|| = 100, Assumed): 2.74e8 - 5.56e8 T, 2.7e3 - 5.6e3 times the 2028 cap (`qsvt_2x2_t`). This is why the 2028 benchmark is a ground-state ramp and not a thermal state.
- **V = 4^3 at 2033 parameters** (replaces V = 3^3, staggered ruling 2026-11-13: periodic staggered fields need an even side): beta||H|| scaled with the volume to 901 - 1,803, d_beta = 92 - 129, a 1.67e7-T step, 5.21e10 - 1.49e11 T per shot on 2,362 - 2,862 LQ (`v4cubed_*`; `test_2033_v4cubed_volume_row`). The old V = 3^3 row was 337.5, 56, 9.56e6, 1.82e10 - 3.70e10 T, 1,141 - 1,641 LQ.
- **A Lindbladian Gibbs sampler** (Chen-Kastoryano-Gilyen, arXiv:2311.09207; `gibbs_sample`, lines 770-813) on the same Trotter step: 288 local jumps, 20 sweeps, 5.48e13 T per sample at the central structure and 2.88e14 with the x K segment factor of Thm. I.2 (`gibbs_t_per_shot_range`, which the chapter gives as four to five orders of magnitude above the filter shot), 1.4e4 - 1.4e5 times the QSVT shot (`gibbs_over_qsvt`; `test_f2_sampler_step_derivation`). Over the sweep band of 10-40 the central structure spans 5.0e12 - 6.2e14 (`gibbs_t_sample_band`). The same sampler at V = 2^2 is 7.4e11 T (`gibbs_2x2_t_sample`; `test_f2_2028_gibbs_sample_priced`).
- **2e3 plain Trotter steps** (c_mix x beta||H|| = 20 x 100) at 1.99e6 T each: 3.97e9 T (`t_hsim_lower_bound`).

## 5. What the paper prints

The rows below are what the chapter writes to `resources.json`, which feeds the paper's resource-landscape figure. The two benchmark boxes and the summary table (Table 1.1) print rounded values of the same numbers, recorded in `PUBLISHED`. The current rows:

| era | label | `lq` | `t` | flags |
|---|---|---|---|---|
| 2028 | 2+1D SU(3) mu_B > 0 | [176, 176] | [227745.43, 227745.43] | |
| 2033 | 3D SU(3) Sigma(36x3) 2^3, QSVT/TPQ | [514, 1014] | [2202410283.52, 6264168413.98] | `conditional: true` |
| codesign | post-2033 Sigma(72x3) 4^3 | [2554, 3054] | [0.0, 0.0] | `lq_only: true`, `codesign: true` |

The `PUBLISHED` table (lines 1850-1870) holds what the boxes print: ~180 LQ and >~2.3e5 T (2028), ~500-1000 LQ and 2.2-6.3e9 T (2033), 2554-3054 LQ (stretch). `test_common.py::test_model_reproduces_published` requires the model to land within 10% of each, and `test_published_matches_the_boxes_as_printed` pins the printed values themselves. The other rows of the boxes, and where they come from:

| box row | 2028 | 2033 | tests |
|---|---|---|---|
| required eps_l | <~4.4e-7 | <~1.6e-11 (4.5e-11 at the lower end), 220-630x below RFI | `test_2028_shots_wall_and_eps_l`, `test_2033_logical_error_row` |
| shots | ~2e3 per sector, 2.2% of lambda | first result 1.0e3 (two reweighted ensembles); campaign 4.6e4 with two reweighted ensembles per T (1.2e5 sampling every point, 2.9e3-5.7e3 per point) | `test_r25_2028_exports_and_sectors`, `test_r25_2033_first_result`, `test_2033_shots_from_eq_nshot` |
| per-shot wall | 0.54-1.12 s (depth-limited since 2026-12-22, value of 2026-12-24) | 2.2-6.3e3 s (37-104 min) | `test_2028_shots_wall_and_eps_l`, `test_2033_wall_time_chain` |
| wall | 18-37 min per sector, 36-112 min for 2-3 sectors (values of 2026-12-24) | first result 30-60 d; campaign 3.8-7.8 yr (0.39-0.79 yr per directly sampled point) | `test_r25_2028_exports_and_sectors`, `test_r25_2033_first_result`, `test_2033_wall_time_chain` |

The intermediate numbers the chapter prose quotes (per-link costs, hop pieces, d_beta, call counts, factory counts, the kappa_2 sensitivity) are each pinned by the test named beside them in section 4. When the paper source sits next to the package, `test_r25_tex_prints_the_new_numbers` and `test_e29_tex_wording_fixes` also check that the chapter text contains them.

## 6. Circuit status

From `docs/CIRCUIT_STATUS.md` (generated by `python -m estimates --status`). COMPILED means an explicit gate-level circuit exists for the primitive; SCALING means the count rests on a counting argument. No Ch. 10 primitive is CONJECTURE or UNSOURCED.

| primitive | status | why |
|---|---|---|
| magnetic_U_inv, magnetic_U_mul, magnetic_U_Tr | COMPILED | arXiv:2405.05973 gate tables |
| electric_U_FFT | COMPILED | arXiv:2612.19261 Table XIII, arXiv:2611.08161 Table 9 (the truncated Sigma(216x3) transform) |
| electric_U_phi | COMPILED | arXiv:2405.05973 |
| hop_squish_and_flags, hop_diagonalizers | COMPILED | gate tables of arXiv:2612.19261 |
| mass_hwp_toffolis | COMPILED | Hamming-weight-phasing adders, arXiv:1709.06648, arXiv:1902.10673 |
| hop_colour_squish_and_parity | SCALING | the squish T counts of arXiv:2612.19261 Tab. 5; the circuits are not compiled here |
| hop_colour_rotations | SCALING | the V^dag half of the frame is not counted in arXiv:2612.19261; added here |
| hop_phasing_hwp, mass_hwp_rotations | SCALING | grouping of equal-angle rotations into one HWP group, derived here |
| qsvt_reference_rotations, qsvt_signal_rotations, qsvt_reflection_toffolis (2033 only) | SCALING | the QSVT wrapper, priced by counting |

Across both eras the file lists 16 COMPILED and 11 SCALING rows. By T, SCALING primitives carry 46.4% of the 2028 step and 56.2% of the 2033 low-end shot, almost all of it the hop's color frame.

## 7. Open items and limitations

From `docs/OPEN_ITEMS.md` and the chapter's own gap list.

- **The 2033 price is conditional on the reference state.** It assumes a reference whose filtered amplitude is about 0.1 with thermal weights correctly spread over the N_B and field-number sectors. A Haar-random reference succeeds with probability Z e^{beta E_0}/D (up to sqrt(D) amplification iterations, with D < 2^234 the dimension of the Gauss-law sector, `gauss_sector_log2_dim_bound`); a product reference is biased, with amplitude falling exponentially in V. No candidate closes this.
- **The QSVT degree and query cost are not derived.** d_beta is set by the mass-term bound on ||H||, not a block-encoding normalization; at the Chapter 9 value beta lambda = 864 (lambda/||H|| = 8.64) it would be round(sqrt(864 ln 1e4)) = 89 (`ch09_chiral_gauge.py`, `d_beta_stated`), and the shot 1.9 to 2.7 times larger. The 2-4 Trotter steps per query are Stated. The 17 calls are the standard amplification count at amplitude 0.1; a fixed-point sequence would need more calls, which is not priced (`docs/OPEN_ITEMS.md`).
- **N_B comes from the strong-coupling site model at m_q = 313 MeV (2026-10-10).** Its kappa_2 has the hadron-gas T dependence (6.7e-3 to 0.64 at mu_B = 0); the campaign is 4.6e4 shots with two reweighted ensembles per T. Heavier quarks starve the T = 100 MeV points of baryon events (every-point grid 2.0e5 at 400 MeV, 2.1e6 at 500 MeV); a lighter one (a m_q = 0.1) gives kappa_2 ~ 2 everywhere. The O(1/g^2) corrections to the site model and the coupling itself are not fixed.
- **The chi_4/chi_2 target may be the wrong one.** It is an absolute 0.1 (the first result's +-0.3 absolute since 2026-10-10, because the strong-coupling ratio crosses zero along the T = 150 MeV row); at small kappa_2 the ratio is pinned near 1 by the baryon content, so the precision on the deviation from that baseline may be what matters.
- **The 2028 count is a lower bound.** One ramp step is priced; the executed circuit is the N-step ramp plus the grouped energy readout (a ten-step ramp is 2.4e6 T). lambda, mu_c/lambda, the readout grouping, the ramp length and the term variances behind the 2e3 shots are open. The step itself is 2.3x the cap and needs a substantially cheaper color frame for the hop before it can run.
- **The precision of Delta p is not estimated.** Until 2026-11-09 the chapter printed a 5% pressure target, which was never separately costed (`eps_pressure_target` is a record). Delta p references the classical mu_B = 0 pressure of this exact Hamiltonian; if that is not available, p needs an energy channel that is not priced.
- **The hop frame undo is the model's addition.** arXiv:2612.19261 counts the two forward frame applications; the V^dag half and 4 T per flag AND are this package's readings. At 2028 one step is 2.3x the cap.
- **The depths rest on packing inside the hop.** Both T-depths are the rebuilt schedule of section 9.3 (card R4-ch10-N03-F, 2026-12-22): F* 2.1-4.3 at 2028 and 17-31 at 2033, Assumed. The lower 2028 depth and both 2033 depths pack the hop's rotations at the widths of the Ch. 5 schedule, which are not shown for this register. With each hop serial inside, the 2033 F* is 3.2-6.3 and the shot would be depth-limited.
- **Ancillas.** The 2033 band of 250-750 is Stated, not sized. The 2028 workspace (76 qubits with reuse, 132 without) comes from the registers of arXiv:2612.19261.
- **Average phase of the digitized path integral.** The 0.94-1 and 0.02-0.19 the chapter quoted until 2026-12-22 came from a script that is lost. `average_phase.py` is a new implementation of the same path integral with its output stored here (section 9.1, card R4-ch10-N01, 2026-12-21). It gives 0.9386-1 at weak coupling for a = 0.4 fm and 0.039-0.181 at g^2 = 8-16. The lower end differs from the 0.02 printed then. The chapter printed the recomputed 0.04-0.18 from 2026-12-22 and prints no average-phase number since 2026-12-23.
- **Subgroup truncation of 5-10%.** No calculation exists for Sigma(36x3). The number is an assumption by analogy with two measured cases, recorded in the model input `sys_subgroup_truncation` and in section 9.2 (card R4-ch10-N02, 2026-12-21).
- **Adiabatic steps 3-10 times larger.** The range the chapter gives for a measured Trotter bound is an assumption. Section 9.4 says what it corresponds to (card R4-ch10-N04, 2026-12-21).
- **Physics systematics outside the cost model.** Sigma(36x3) truncation (5-10%, a conjecture), discretization, finite volume and taste effects of order one at one 0.4 fm staggered cell (until 2026-11-12 the chapter gave ~20-30% for the discretization and m_pi L <~ 1), and the 4+2 taste content, which shifts the universality class and the critical point. The digitized Sigma(36x3) path integral has its own sign problem at mu_B = 0, so the classical-comparator verdict is not established.
- **Fault budget.** 0.1 expected faults per shot counts T gates only; Clifford, idle, measurement and injection faults are excluded.
- **Stretch.** The Sigma(72x3) instance has a register count only. A Sigma(72x3) fast Fourier transform exists (4846 T + 62 rotations, arXiv:2612.19261 Table XIII), but no gate count is made for this row.

## 8. Conventions used

This chapter follows the package-wide conventions described in the top-level `README.md`: logical qubits count the algorithmic register only (magic-state factories excluded); a Toffoli costs 4 T where a spare qubit holds a temporary AND (7 T for the held U_FFT and QSVT reflections); every synthesized rotation costs 1.15 log2(1/eps) + 9.2 T, with eps set per circuit from its own rotation count so the total synthesis error per shot is 0.01; the fault budget is 0.1 expected faults per shot; and wall times are for one machine, 1 us per T plus 0.1 ms per shot, with the depth correction of section 4.7 when fewer than ten factories can be kept busy.

## 9. Records of the referee round of 2026-12-21

Four cards of the referee round asked for a record in this folder. Each subsection gives the card, what the record is and how it compares with the paper. No model output changed.

### 9.1 Average phase of the path integral (card R4-ch10-N01)

**What the chapter printed on 2026-12-21.** An average phase of 0.94-1 on the grid at weak coupling and 0.02-0.19 at g^2 = 8-16 and 1/(aT) of about 5, on V = 2^3 with three staggered fields, and a phase that is as small at mu_B = 0. On 2026-12-22 the second range became the recomputed 0.04-0.18. Since 2026-12-23 the chapter prints no average-phase number. It says that the classical sign problem "may be mild, but we could not settle this" and that the path integral has its own sign problem at mu_B = 0. "Printed" below means the text of 2026-12-21.

**What survives of the original.** The scripts of 2026-10-04 and their output are lost. A method note of that date survives in the author's review notes (item "Referee G6 (ii)"). It records the following. The path integral reproduces Tr[P e^{-beta(H - mu N)}] of the Trotterized model exactly, in temporal gauge, with the exact heat kernel of the Sigma(36x3) Laplacian on the nearest-class Cayley graph scaled to C_F = 4/3, the magnetic term (2/g^2) sum (3 - Re tr U_p), the Kogut-Susskind hop, and Gauss's law as a sum over Polyakov loops. The weight is prod K x e^{-dt H_B} x det(1 + D(g) B_{N-1}...B_0)^3. The parameters are V = 2^3, three fields, a m = 0.1, 1/(aT) = 2.47-9.87 (a = 0.2-0.4 fm on the T grid) and mu_q/T = mu_B/(3T). The results are 0.938-1 at g^2 -> 0 (minimum at a = 0.4 fm, T = 200 MeV, mu_B = 600 MeV), and by Monte Carlo at 1/(aT) = 4.93 (dt = 0.15-0.31, 4000 sweeps): 0.065 (g^2 = 8) and 0.077 (16) at mu = 0, 0.017-0.033 (6-8), 0.077 (12) and 0.102 (16) at mu_q/T = 1, 0.068 (8) and 0.194 (16) at mu_q/T = 2. The note also gives exact hop-free values at infinite coupling: 0.597 at a m = 0, 0.604 at a m = 0.1 and mu_B = 0, 0.725 at 1/(aT) = 4.93 and mu_q/T = 1, 0.637 at 1/(aT) = 2.47 and mu_q/T = 1.

**The record.** `average_phase.py` is a new implementation written from that note. Its docstring states the model in full. Where the note is silent the script makes its own choice: B_t is the exact exponential of the one-particle matrix of a slice, and the Monte Carlo is single-link and single-loop Metropolis with 16 time slices (dt = 0.31).

| file | content |
|---|---|
| `average_phase.py` | the path integral, the exact limits, the Metropolis chain |
| `average_phase_exact.json` | output of `python applications/ch10_finite_density/average_phase.py exact` |
| `run_average_phase.sh` | the chain list of the Monte Carlo |
| `average_phase_mc.json` | output of the chains, combined by `average_phase.py collect` |

Note of 2026-12-28: the `printed` block of both JSON files, and `weak_coupling_printed` and `printed_range` in their `comparison` blocks, hold the 0.94-1 and 0.02-0.19 of the chapter text of 2026-12-21. The files are not regenerated.

**Checks.**

- The path sum equals the exact trace Tr[P e^{beta mu N} T^N] to a relative 5e-14 on a system small enough to diagonalize (a ring of two sites, a six-element group, one field, Hilbert space 2304). This is the `selftest` entry of `average_phase_exact.json`.
- The script reproduces the four exact hop-free numbers of the note: 0.596 (note 0.597), 0.604, 0.725 and 0.637.
- The script reproduces the note's weak-coupling minimum, 0.9386 at a = 0.4 fm, T = 200 MeV and mu_B = 600 MeV.
- With the hop removed at g^2 = 64 the Monte Carlo gives 0.726 +- 0.008 against the exact 0.7251.
- The chain's incremental weights agree with the direct formula (`test_n01_average_phase_updates_match_the_path_weight`).

**Weak coupling (exact).** The sum runs over the 211,896 commuting sets of three holonomies and one Polyakov loop.

| lattice spacing, mass | range on the 5 x 5 grid |
|---|---|
| a = 0.4 fm, a m = 0.1 | 0.9386 - 1 |
| a = 0.2 fm, a m = 0.1 | 0.9999 - 1 |
| a = 0.2 fm, a m = 0.317 (m_q = 313 MeV) | 0.9999 - 1 |

The printed 0.94-1 is the a = 0.4 fm row. At the chapter's own spacing of 0.2 fm the weak-coupling phase is 1 to four digits.

**Monte Carlo, 1/(aT) = 4.933, a m = 0.1.** Each chain has 16 time slices (dt = 0.308), 400 thermalization sweeps and 2500 measured sweeps. A sweep proposes every link and every Polyakov loop once. Each point at g^2 = 8 and 16 has three hot starts and one cold start. The point at g^2 = 6 has two hot starts and one cold start. The binned error uses 40 bins over all sweeps of a point. The 29 stored chains took 3.8 core hours in total, one core each.

| g^2 | mu_q/T | chains | average phase | binned error | error between chains | note of 2026-10-04 |
|---|---|---|---|---|---|---|
| 6 | 1 | 3 | 0.032 | 0.008 | 0.017 | 0.017-0.033 (g^2 = 6-8) |
| 8 | 0 | 4 | 0.048 | 0.004 | 0.005 | 0.065 |
| 8 | 1 | 4 | 0.039 | 0.006 | 0.002 | 0.017-0.033 (g^2 = 6-8) |
| 8 | 2 | 4 | 0.066 | 0.007 | 0.003 | 0.068 |
| 16 | 0 | 4 | 0.070 | 0.004 | 0.004 | 0.077 |
| 16 | 1 | 4 | 0.096 | 0.005 | 0.007 | 0.102 |
| 16 | 2 | 4 | 0.181 | 0.005 | 0.006 | 0.194 |

**Comparison with the chapter text of 2026-12-21.** The recomputed range at g^2 = 8-16 is 0.039-0.181 with errors up to 0.007. The chapter printed 0.02-0.19.

- Upper end. The recomputed 0.181 +- 0.006 is 1.5 standard errors below the printed 0.19 and 2 below the note's 0.194.
- Lower end. No point at g^2 = 8 or 16 is below 0.039 +- 0.006. The printed 0.02 is 3 standard errors below that. The note quotes its lowest value, 0.017, for g^2 = 6-8. At g^2 = 6 the two hot starts give 0.048 and 0.051 and the cold start gives -0.002 +- 0.008. The starts disagree, so 2500 sweeps have not converged at this coupling and the point is 0.03 +- 0.02. The Polyakov-loop acceptance there is 5%. This point is compatible with the note and does not confirm it.
- mu = 0. The note's 0.065 at g^2 = 8 is 3 standard errors above the recomputed 0.048. The chapter's statement that the phase is as small at mu_B = 0 holds: 0.048 and 0.070 at mu = 0 against 0.039-0.181 at mu_q/T = 1 and 2.
- Ordered side. At g^2 = 2 a cold start stays at phase 1.000 with a link acceptance of 0.03%. The local update does not move there, so this number says nothing about the phase at weak coupling. The exact sum above covers that limit.

The recomputed values differ from the printed range in the second digit at the lower end. The model holds none of these numbers. The paper was unchanged on 2026-12-21 and changed on the two later dates given at the top of this subsection. The note's chains used dt = 0.15-0.31 and 4000 sweeps, and its errors are not on record, so the difference may be statistical. A run of about 20,000 sweeps per chain at g^2 = 6 and 8 would decide the lower end. One such chain takes about one hour on one core:

    python applications/ch10_finite_density/average_phase.py mc --g2 6 --mu 1 --seed 1 --sweeps 20000 --therm 2000 --out applications/ch10_finite_density/mc_runs/long_g6_mu1_s1_hot.json

### 9.2 Subgroup truncation of 5-10% (card R4-ch10-N02)

The chapter prints a 5-10% truncation systematic for Sigma(36x3) three times and calls it a conjecture by analogy. No calculation of the difference between Sigma(36x3) and SU(3) exists, in the literature or here, and none exists for Sigma(72x3). The model input `sys_subgroup_truncation` holds the range as Assumed and enters no number.

The analogy is to the two digitizations whose error has been measured. Both sources were read on 2026-12-21.

- Sigma(360x3), 1080 elements, with a modified action. It reaches a of about 0.08 fm. Its continuum T_c sqrt(t_0) = 0.2489(11) agrees with the SU(3) values 0.2489(14) and 0.2473(7) (arXiv:1906.11213). Its low glueball masses agree with SU(3) at the percent level (arXiv:2112.08482). Its static potentials follow Casimir scaling within a few percent for the representations that subduce to one irreducible representation (arXiv:2405.12204).
- SU(2) digitized at about 7 qubits per link. The errors are about 10% in short-distance observables and 2% in long-distance observables (arXiv:1811.03629).

Neither case bounds the truncation here. The first group has ten times the elements of Sigma(36x3). The second is a different gauge group at a similar register size. Every crystal-like subgroup freezes before the scaling region with the Wilson action (arXiv:1906.11213 gives beta_f < 6 for all of them). Chapter 5 carries the same 5-10% for Sigma(216x3) on the same two sources.

What would close the card: a Euclidean comparison of Sigma(36x3) with SU(3) at the chapter's coupling, or the wording "not measured" in the chapter.

### 9.3 T-depth of the Trotter step (card R4-ch10-N03)

**What the paper uses.** The model inputs `t_depth_2028` and `t_depth_2033` set F* (the 17-31 factories of the chapter), the 0.54-1.12 s per shot of the 2028 benchmark and the 1.3-4.6 yr depth limit of the campaign figure. Since 2026-12-22 (card R4-ch10-N03-F, option (a)) they are the depths of the record below. Until then they came from a schedule script and its output file. Both are lost, and those bands had been scaled by T ratios after later recounts without a rerun. They gave 17-56 factories, 0.25 s per shot and a 0.72-4.7 yr depth limit, and are called archived below.

**The record.** `depth_schedule.py` builds a T-depth from the step structure the repository holds and writes `depth_schedule_output.json`. The layer rules are the ones the Ch. 5 model states: a Toffoli or an exact T gate is one layer, a synthesized rotation is t_rot layers, and the squish circuits of the hop take their measured layers (`groups.squish_layers`). The schedule runs the electric term on all links at once, the plaquettes in colour classes (2 on the 2^2 lattice and 4 on the 2^3 lattice, by exact graph colouring), the hops in rounds, and the mass term on all sites at once. The hop links form 2d matchings. A round holds as many hops of a matching as the ancilla count allows at 76 clean qubits per hop (`groups.hop_workspace`). Each primitive is serial inside. The script was rerun on 2026-12-24 with the Fourier transform of card MD1223-92, and the numbers below are those of the rerun. Before it the 2028 row read 2.2 and 4.4, the serial 2033 column 3.3 and 6.5, and the model inputs were 54,947.8 - 112,245.8 at 243,917.4 T and 7.4156e7 - 3.7191e8 at 2.2783e9 and 6.4825e9 T.

| instance | hop rounds | F* here, hop serial inside | F* here, hop packed inside | archived F* | F* in the model since 2026-12-22 |
|---|---|---|---|---|---|
| 2028, ~100 ancilla | 8 | 2.1 | 4.3 | 9.9 - 15 | 2.1 - 4.3 (serial to packed) |
| 2033, 250 ancilla | 12 (24 packed) | 3.2 | 17 | 17.5 - 56 | 17 (packed) |
| 2033, 750 ancilla | 6 (12 packed) | 6.3 | 31 | 17.5 - 56 | 31 (packed) |

The packed column uses the widths the Ch. 5 model records for the low end of its own 2033 schedule (fields side by side, the frame on both sites at once, three diagonalizers at once). Nothing in the repository shows that those widths hold for this chapter's register, so the inputs taken from that column are tagged Assumed.

**Comparison.** The re-derivation does not reproduce the archived bands.

- 2028. No schedule here reaches F* = 9.9. The four matchings of the note behind the archived `t_depth_2028` need two hops at once, which is 152 clean qubits against the ~100 of the benchmark since the hop workspace became 76. With one hop at a time the shot is depth-limited at 0.54-1.12 s, not 0.252 s. A sector of 2e3 shots is then 18-37 min, not 8.4 min.
- 2033. With each hop serial inside, F* is 3.2-6.3, below the 10-factory baseline. The shot would then be depth-limited at 3.5e3-2.0e4 s, not 2.2e3-6.3e3 s. With the hop packed inside, F* is 17-31, the shot stays serial and the printed wall times hold. The archived upper end of 56 factories is not reached.

So the archived F*, the 0.25 s shot and the old depth limit rested on packing inside the hop. The lost schedule had that packing and no file records it.

**What the model takes (card R4-ch10-N03-F, option (a), accepted 2026-12-22).** The model reads the record.

| input | value | from `depth_schedule_output.json` |
|---|---|---|
| `t_depth_2028` | 52,642.8 - 109,677.1 | `link_parallel_packed_hop` and `link_parallel` of the 2028 shot |
| `t_depth_2028_ref_t` | 227,745.4 T | `t_per_shot` of the 2028 shot |
| `t_depth_2033` | 7.0805e7 - 3.6213e8 | `link_parallel_packed_hop` of the low end (750 ancilla) and of the high end (250 ancilla) |
| `t_depth_2033_ref_t` | 2.2024e9 and 6.2642e9 T | `t_per_shot` of the low and the high end |

The model scales each depth by the T count of its shot over the reference, so F* is kept if a count changes. Both ratios are 1 today. What moves in the chapter: the 2028 shot is 0.54-1.12 s, a sector 18-37 min and 2-3 sectors 36-112 min, the 2033 shot could saturate 17-31 factories, and the depth limit of the campaign figure is 1.3-4.6 yr. No 2033 wall time, shot count or Table 1.1 entry moves, because the 2033 shot stays T-count limited. Option (b), the serial hop at both dates, was not taken. `test_n03_depth_schedule_output` checks that the model inputs equal the stored values. The script holds the archived depths as `ARCHIVED_DEPTH` and no longer reads them from the model.

**One fact about the lost schedule.** Each archived depth equals a + b t_rot with integer a and half-integer b, at the t_rot of the circuit it was built for. The script finds one such pair for each of the four depths.

| archived depth, per step | a + b t_rot | t_rot |
|---|---|---|
| 2028 low, 26,719.29 | 9791 + 816.5 t_rot | 20.7327 |
| 2028 high, 40,488.90 | 5067 + 1708.5 t_rot | 20.7327 |
| 2033 low, 49,227.05 | 14,779 + 1202.5 t_rot | 28.6470 |
| 2033 high, 157,856.59 | 14,779 + 4994.5 t_rot | 28.6470 |

The step of that date had 10,908 rotations (2028) and 75,872 (2033). The lost schedule therefore put them in 816.5-1708.5 and 1202.5-4994.5 rotation layers, a width of 6-13 and 15-63. This fixes the amount of packing. It does not say which rotations shared a layer or what ancilla that took.

What would remove the Assumed tag: a layer-by-layer schedule of the hop of arXiv:2612.19261 on this register (which rotations of the color basis change and of the diagonalizers share a layer, and the clean qubits that takes), run through `depth_schedule.py` in place of the two hop rows.

### 9.4 Adiabatic steps 3-10 times larger (card R4-ch10-N04)

The chapter says a measured Trotter error bound could allow 3-10 times larger adiabatic steps. The range is an assumption. It is not in the cited paper, in the model or in a study file, and the model has no step size for the adiabatic evolution (it counts one step).

What the range corresponds to. For a second-order formula the step error is bounded by W dt^3, so at a fixed error per unit time the step count goes as sqrt(W). Steps 3-10 times larger need a bound W that is 9-100 times tighter than the one in use. The cited paper, arXiv:2510.11621 (read on 2026-12-21), reports for the uniform electron gas on a 10 x 10 grid W = 7.2 Ha^3 against 1.1e3 Ha^3 in the earlier literature, more than 150 times tighter, which is a factor of about 12 in step count for its second-order formula. It does not treat adiabatic preparation or a lattice gauge theory.

So the upper end of the range is the electron-gas factor carried to this Hamiltonian, and the lower end has no source. No Trotter error bound for this chapter's Hamiltonian exists in the repository, loose or measured.

What would close the card: a commutator bound for the step of this chapter and a measured value beside it, or the wording "larger adiabatic steps" without the number.
