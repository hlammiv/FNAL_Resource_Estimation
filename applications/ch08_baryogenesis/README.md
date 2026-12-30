# Chapter 8: baryogenesis (bubble nucleation and C-violating wall scattering)

Model: `estimates/ch08_baryogenesis.py`. Tests: `estimates/tests/test_ch08_baryogenesis.py`. Chapter source: `applications/app05_baryogenesis.tex` in the paper. Unless a line says otherwise, every number below is a model intermediate (printed by `python -m estimates --chapter ch08 --intermediates`), a value in `resources.json`, or an assertion in the test file. Each number names its source.

## 1. What is estimated

The chapter has two real-time calculations. The first is the false-vacuum decay rate Γ/V, measured as the slope of ln P_FV(t). The second is the reflection asymmetry of fermions off a bubble wall, A_R = |R_p|² − |R_p̄|², which builds the charge asymmetry Δn. The model prices two instances and no co-design instance. `model(a, "codesign")` raises, and `test_codesign_is_refused` checks that it does.

- **2028 benchmark: pure-scalar bubble nucleation on 6² (2+1)D.** One real φ⁴ scalar with a biased double well, N_φ = 16 field values per site (4 qubits). The false vacuum is prepared by a diabatic ramp along the metastable branch (not counted; the chapter said adiabatic ramp until 2026-11-09) and evolved in closed real time with 20 Trotter steps of δt = 0.1/m_φ, in the second-order field-basis form of the ruling of 2026-12-19 (section 4.7). P_FV is measured at two times, 10 and 20 steps (1.0 and 2.0/m_φ, both inside the chapter's 1-2/m_φ exponential window; ruling 2026-10-11, was 4 and 12 steps), and the slope gives Γ_vac/V to 20% at one parameter point. The same function also records three side instances. Two are 8² family rows kept at the r16 record's 12 steps (`n_trot_family`; N_φ = 8 and N_φ = 16). The third is an interim 4² scalar plus two Wilson flavors at N_φ = 4. The chapter dropped it on 2026-10-08, so it is a record and not a row of `resources.json`. The model also records the cost the fermion arm would have at N_φ = 16 on 6²; that arm waits for 2033.
- **2033 target: wall scattering on a 15×8 cylinder.** One scalar (N_φ = 16) plus two 2-component Wilson fermion flavors (r = 1), coupled by the C-violating Yukawa term |y|φ[e^{iθ_C(z)} ψ̄_L ψ_R + h.c.], at a m_φ = 0.5. The 15-site axis is the scattering axis and is open; the 8-site transverse axis is periodic. The instance has two arms.
  - *Nucleation:* a Lindblad bath on 30 shared ancillas prepares the thermal state. P_FV is measured at t/3 and t (33 and 100 steps) at 10 temperatures and one Δθ_C (ruling 2026-11-12, card RF3-ch8-M3; was a ~100-point (T, Δθ_C) scan).
  - *Δn readout:* one base circuit A = U_evo U_pk U_vac prepares the free vacuum of the wall background (U_vac), loads a flavor-L particle or antiparticle packet chosen by a control qubit (U_pk), and evolves for 100 steps (U_evo). The amplitude of a flag on the incident-side charge is then read by depth-capped maximum-likelihood amplitude estimation (MLAE).

  Two tiers are priced. The first result is a 3σ detection of Δn at T_c and 0.9 T_c, together with both nucleation slopes. The campaign is Δn to ±3×10⁻³ in 7 momentum bins (the incident |k_z| > 0 on the 15-site axis; SR-ch8-1 2026-11-09, was 8 = floor(15/2) + 1 counting k_z = 0; ruling 2026-10-11, was 100) and the nucleation slope at the same 10 temperatures.

## 2. How to run

From the repository root:

```
python -m estimates --chapter ch08                  # assumptions, resources.json rows, per-era exports
python -m estimates --chapter ch08 --intermediates  # also every named intermediate (174 for 2028, 229 for 2033)
python -m pytest estimates/tests/test_ch08_baryogenesis.py -q
python applications/ch08_baryogenesis/dump_assumptions.py   # the table in section 3
python applications/ch08_baryogenesis/tdepth/derive_tdepth.py      # T-depth records, section 4.8 (--check compares with the stored file)
python applications/ch08_baryogenesis/mixing/mixing_heuristic.py   # mixing-band record, section 4.8 (--check likewise)
```

`--chapter ch08` prints four things. First, the 119 assumptions with their provenance. Second, the four rows this chapter writes to `resources.json`. Third, for each era: the headline against the printed box (`[ok]` when it falls within the box's 5% tolerance), shots, wall time, ε_l, the T-depth and factory keys, and the primitive-by-primitive T breakdown, whose sum equals the headline. Fourth, the model's notes, which spell out the arithmetic.

`flag_contrast` diagonalizes 480×480 one-body Hamiltonians with numpy, so numpy is required. The whole chapter runs in under a second.

Test status in this repository on 2026-12-28: 69 passed, 7 skipped. Seven of the test cases compare the model with `circuits/ch08_scalar_bubble/counts.json` and `independent_check.json`, and they skip when the circuits folder is absent. Six test cases check the records of section 4.8 against their stored files. The skipped tests read the chapter `.tex` or the paper source, and they skip when it is absent. In `test_no_machine_count_anywhere`, `test_g4_fault_bias_model` and `test_repo_check_2026_12_28_printed_numbers_have_a_record` the numeric assertions run before the file is read, so a wrong number still fails. Only the text check ends in a skip.

## 3. Assumptions

Output of `dump_assumptions.py`, generated from the live `Assumptions` dataclass (lines 383-826). The model has a single dataclass. The rows are grouped by its section comments, and each row states which instance it serves. The provenance tags are the code's own. **Cited** means a published source or report-wide ruling gives the value. **Assumed** means a working assumption the model declares. **Stated-not-derived** means a chapter value taken without a derivation; many of these are printed values the tests compare against the model. Source tags of the form `app05:NN` name the chapter; their line numbers do not match the current file, so find the passage by the quoted phrase. Some quoted phrases (for example in `c_t_2028_quoted`, `eps_l_2033_base_quoted`, `lq_two_register_quoted`, `shots_2028`, `t_gate_s`) are not in the current chapter text; those values are model inputs the chapter uses without printing them.

119 fields: Cited 9, Assumed 48, Stated-not-derived 62

**Lattice and registers**

| field | value | provenance | source | note |
|---|---|---|---|---|
| `v_2028` | 36 | Stated-not-derived | app05:49,122 | 6^2 (2+1)D lattice, 36 sites |
| `n_phi` | 16 | Stated-not-derived | app05:122,157 | N_phi=16 (4 qubits/site); resolves both minima and the barrier |
| `n_phi_small` | 4 | Stated-not-derived | app05:134,176 | N_phi=4 (2 qubits/site) in the interim variant and the superseded N_phi=4 family record (superseded_family_8x8_nphi4_*) |
| `n_phi_family` | 8 | Stated-not-derived | ruling 2026-12-19 (H. Lamm), after the explicit circuit | N_phi=8 (3 qubits/site) in the 8^2 family row. Was n_phi_small = 4, a gate count only with a 61% first-gap error (family_nphi4_*). At N_phi = 8 the error is 8.6% (family_nphi8_first_gap_error) |
| `n_f_2033` | 2 | Stated-not-derived | app05:156,163 | 2 Wilson-fermion flavors; 2N_f=4 fermion qubits/site |
| `spinor_components` | 2 | Stated-not-derived | app05:95 | 2^floor((D+1)/2)=2-component Dirac spinor in 2+1D |
| `n_anc_2028` | 30 | Stated-not-derived | app05:93,126-127 | 30 ancillas: Fourier-transform workspace, the AND ancillas of the controlled phases of the QFTs (ruling 2026-12-19, after the explicit circuit, was '~30 ancilla: Trotter control, basin projector'). The count is the chapter's. The explicit circuit does not derive it: it runs with 1 ancilla (145 qubits) and uses 36 with one per site (180) |
| `n_anc_2033` | 40 | Stated-not-derived | app05:95,164 | 40 ancilla (30 bath + 10 workspace) |
| `n_bath_anc_2033` | 30 | Assumed | app05:111,148 (stated, not counted) | Lindblad bath, 30 shared ancillas (reset each step). The count is the chapter's allocation (app05:111,148) and is not derived. The dissipative step the model assumes (gibbs_cost_model, arxiv_2311_09207 Thm. L_cost, main.tex:397-411) gives its resettable ancillas only as O~(1), polylogarithmic in t, beta, \|\|H\|\|, n, 1/epsilon and \|A\|, on top of those of the jump block-encoding and the Hamiltonian simulation. It gives no number. The model counts the dissipator at 0 T and builds no register for it. With the 10 workspace qubits the register is 960 + 40 = 1000. No derivation on record, card R4-ch08-N06, 2026-12-21. Was tagged Stated |
| `n_anc_generic` | (10, 40) | Stated-not-derived | app05:86 | 'N_anc ~ 10-40' in the scaling section |
| `lz_sites` | 15 | Stated-not-derived | app05:114,156 | 15-site scattering axis |
| `lperp_sites` | 8 | Stated-not-derived | app05:114,156 | 8-site transverse direction |
| `a_mphi` | 0.5 | Stated-not-derived | app05:157 | a m_phi = 0.5 |
| `v_family` | 64 | Stated-not-derived | app05:134 | 8^2 family rows |
| `v_interim` | 16 | Stated-not-derived | app05:176 | 4^2 interim scalar+Wilson-fermion variant |
| `family_nphi8_grid_spacing` | 0.96 | Assumed | circuits/ch08_scalar_bubble/counts.json (digitization, dphi) | RECORD behind the family-row ruling of 2026-12-19: spacing of the eight field values of the N_phi = 8 family row, in the field units of the circuit |
| `family_nphi8_site_width` | 0.53 | Assumed | circuits/ch08_scalar_bubble/counts.json (digitization, sigma_phi) | RECORD (family row): free-field width of one site in the false vacuum, same units. The grid spacing is 1.8 site widths |
| `family_nphi8_first_gap_error` | 0.086 | Assumed | circuits/ch08_scalar_bubble/independent_check.json (physics, oscillator) | RECORD (family row): the first gap of an oscillator of the site width on the eight-point grid is 8.6% below the exact gap (61% at N_phi = 4) |
| `family_nphi4_grid_spacing` | 1.58 | Assumed | circuits/ch08_scalar_bubble/counts.json (digitization, dphi) | SUPERSEDED 2026-12-19 by N_phi = 8 (family_nphi8_*). RECORD behind ruling 2026-12-19 (R4): spacing of the four field values of the N_phi = 4 family row, in the field units of the circuit |
| `family_nphi4_site_width` | 0.53 | Assumed | circuits/ch08_scalar_bubble/counts.json (digitization, sigma_phi) | SUPERSEDED 2026-12-19. RECORD (R4): free-field width of one site in the false vacuum, same units. The grid spacing is 3.0 site widths |
| `family_nphi4_first_gap_error` | 0.61 | Assumed | circuits/ch08_scalar_bubble/independent_check.json (physics, oscillator) | SUPERSEDED 2026-12-19. RECORD (R4): the first gap of an oscillator of the site width on the four-point grid is 61% below the exact gap. The N_phi = 4 row is thus a gate count only |
| `workspace_interim_prior` | 30 | Stated-not-derived | app05:177 | '~30-qubit amplitude-estimation workspace' of a phase-register estimator, of which ~13 qubits are the phase register; MLAE needs no phase register |
| `workspace_interim` | 17 | Stated-not-derived | app05:177 | '~17-qubit amplitude-estimation workspace ... a workspace budget, not an itemized count' = 30 - 13 (MLAE needs no phase register) |
| `lq_interim_quoted` | 115 | Stated-not-derived | app05:177 | 'The total is ~115 LQ'; 96+17=113 |
| `lq_two_register_quoted` | 190 | Stated-not-derived | app05:177 | 'two-register protocol ... ~190': 96+96=192 |

**Inputs to the gate-level c_T**

| field | value | provenance | source | note |
|---|---|---|---|---|
| `lattice_dims` | 2 | Stated-not-derived | app05:49,156 | 2+1D: d = 2 hopping directions |
| `links_per_site` | 2 | Assumed | derived here | d = 2 links per site, as for periodic boundaries (arxiv_2407_13819 E_D); periodic on the square 2028 lattices; the 2033 15x8 cylinder is open along its 15-site axis, 8 of 240 links fewer (~1% of c_T), so the 2033 count is slightly conservative |
| `wilson_r` | 1 | Assumed | derived here | Wilson parameter r = 1: the hopping matrix (r beta - i alpha_j)/2 has rank 1 |
| `eps_syn` | 0.01 | Cited | TRACKED_CHANGES.md R-TOL (H. Lamm, 2026-09-29) | report-wide: total synthesis error per circuit 1e-2; eps_rot = sqrt(eps_syn/N_rot) |
| `rot_synthesis` | rus | Cited | bocharovRoettelerSvore2015,campbell2017 | report-wide: 1.15 log2(1/eps_rot) + 9.2 T per rotation |
| `toffoli_convention` | and | Cited | main-overview:39 (report-wide); ruling H. Lamm 2026-12-20 | 4 T per temporary AND, measured uncompute at 0 T (arxiv_1709_06648): the QFT ANDs and the S_chi counter target counted ancillas. Was 7 T (rulings R5, 2026-12-19) |
| `s0_toffoli_convention` | textbook | Assumed | ruling H. Lamm 2026-12-20 | 2033 S_0 reflection held at 7 T per Toffoli (ruling 2026-12-20): its lq - 2 Toffolis assume ~997 clean ancillas not in the 1000-qubit register, so there is no spare qubit for the AND |
| `c_t_2028_quoted` | 1250 | Stated-not-derived | r12 record | c_T 1245.1 T/site/step at 20 steps at 4 T per AND (1263.1 at 7 T; the rotations of a longer shot are synthesized tighter; 1221.8 at 12 steps); derived here, no longer printed since the Oct 6 cut |
| `c_t_2033_quoted` | 2400 | Stated-not-derived | app05:91,165 | 'c_T ~ 2.4e3 (1.6e3 scalar, 8.9e2 fermion)' at the deepest circuit's budget (2.5e3 at 7 T per Toffoli, before 2026-12-20) |
| `c_t_range_quoted` | (1200, 2400) | Stated-not-derived | app05:82 | 'c_site of 1.2e3 in 2028 and 2.4e3 in 2033' (1.3e3 and 2.5e3 at 7 T per Toffoli, before 2026-12-20); the unprinted 8^2 N_phi=8 family row has 6.2e2 (family_8x8_nphi8_c_t), the superseded N_phi=4 row had 2.5e2 |
| `ct_reduction` | (3, 4) | Assumed | - | model-internal sanity span for the banked ~3.3x (not printed in the chapter); assumed development target, not derived or cited |
| `ct_reduction_banked` | 3.3 | Assumed | app05:91,126,162,163,179 | assumed development target, not derived or cited: 'divided by an assumed ~3.3x reduction that is a development target, not derived or cited'; carried exactly, printed results rounded once |
| `t_2028_box` | 900000 | Stated-not-derived | app05:130 | 2028 benchmark '>~9.0e5' at 4 T per AND (9.1e5 at 7 T before 2026-12-20), the computed count (RV1118-8d, H. Lamm 2026-11-18: 'lead and only use 9.1e5 for the benchmark and table'; was '2.8e5 (9.1e5 before the assumed 3.3x step reduction)') |
| `t_2028_reduced_quoted` | 270000 | Stated-not-derived | app05:175 | Algorithm development list: 'a 3.3x smaller c_site ... 2.7e5 T' = 8.965e5/3.3 (RV1118-8d; 2.8e5 at 7 T) |
| `t_with_fermions_6x6_raw_quoted` | 850000 | Stated-not-derived | app05:91 | '8.5e5 T raw': 1973.0 x 36 x 12 = 8.523e5 |
| `t_with_fermions_6x6_quoted` | 260000 | Stated-not-derived | app05:91 | '~2.6e5 T with the same reduction applied to every sector' |
| `c_t_with_fermions_6x6_quoted` | 2000 | Stated-not-derived | app05:91 | 'c_T ~ 2.0e3' |
| `system_qubits_with_fermions_6x6_quoted` | 288 | Stated-not-derived | app05:91 | '288 system qubits' = 36 x (4 + 4) |

**Trotter schedule**

| field | value | provenance | source | note |
|---|---|---|---|---|
| `n_trot_2028` | 20 | Stated-not-derived | app05:59,97 | '20 steps at the same delta t', to t = 2/m_phi: both slope times (10 and 20 steps) inside the chapter's 1-2/m_phi exponential window (ruling 2026-10-11, was 12 steps with the early time 0.4/m_phi in the Zeno regime) |
| `trotter_form_2028` | second_order_field_basis | Stated-not-derived | ruling 2026-12-19, after the explicit circuit | product formula of the 2028 circuits: (K V)^(n-1) K V^(1/2), the step U_K U_V with the angles of the first diagonal layer halved. It is the second-order (Strang) product without its last half diagonal layer. ASSUMPTION, stated here once: the readout is in the field basis (P_FV is a function of the measured field values), so a diagonal layer at the end changes no outcome probability. Under this assumption the last half diagonal layer and the last centering layer of the Fourier transform are both omitted. The gate counts are those of n steps U_K U_V. Was first order, (K V)^n, with the same counts |
| `n_trot_family` | 12 | Stated-not-derived | r16 record | the 8^2 family rows and the interim 4^2 variant (no longer printed) were set at 12 steps to t = 1.2/m_phi; kept there as records |
| `t_max_2033` | 10 | Stated-not-derived | app05:82,100 | t_max = 10/m_phi (units of 1/m_phi) |
| `dt` | 0.1 | Stated-not-derived | app05:82,91 | 'delta t = 0.1/m_phi' |
| `t_window_2028` | (1, 2) | Stated-not-derived | app05:91,101,142 | 't ~ 1-2/m_phi', Zeno-to-exponential crossover |

**Shots, readout and fault budget**

| field | value | provenance | source | note |
|---|---|---|---|---|
| `shots_2028` | 5000 | Stated-not-derived | r23 record | single-time 20% count at t = 1.2/m_phi (r23 box '5e3'); it fixes the ln P_FV decrement there, delta = 1/(N eps^2) = 5e-3, from which the slope shots follow |
| `decrement_ref_time_2028` | 1.2 | Assumed | derived here 2026-10-11 | time (1/m_phi) at which shots_2028 set the decrement; in the exponential regime the decrement grows linearly with t |
| `n_rare_range` | (1000, 10000) | Stated-not-derived | app05:83 on 2026-10-06 (record; no longer printed) | RECORD: 'N_rare ~ 1e3-1e4', the rare-event term of Eq. Nshot_baryo on 2026-10-06. The single-time count shots_2028 lies in it (shots_within_n_rare_range). The equation now prints 'N_nucl ~ (1.8-6)e4 shots per time', the two-time slope counts: 1.8e4 in 2028 (slope_shots_per_time), 3.0e4 and 5.9e4 in 2033 (nucleation_shots_per_time, nucleation_shots_per_time_0p9tc) |
| `shots_nucleation_2033` | 10000 | Stated-not-derived | app05:169 | nucleation arm '1e4 shots' per grid point |
| `eps_c` | 0.003 | Stated-not-derived | app05:63,115 | target precision on the per-bin asymmetry: 'a ninth of the largest 15-site bin', the largest per-bin \|A_R\| on the 15-site axis at t_max, 0.027 (sint/sint15_results.json, max_abs_A of the reference run; 0.027/0.003 = 8.9). Until 2026-12-21 the chapter called it a tenth of the comparator's typical bin (\|A_R\| 0.03-0.05 on the 800-site chain; author decision 2026-10-12, option 2; was 1e-3, the size the asymmetry itself was then estimated at) |
| `n_bin` | 7 | Stated-not-derived | app05:63,115 | 'the 7 bins the 15-site axis resolves': floor(15/2) incident \|k_z\| > 0, k_z = 2 pi n/15, n = 1..7, the bins sint/scatter.py samples (referee SR-ch8-1, 2026-11-09; was 8 = floor(15/2) + 1, which counted k_z = 0, a mode with v_g = 0 that is not an incident packet; ruling 2026-10-11, batch 4 item 3b, set 8; was 'N_bin ~ 1e2', which the lattice cannot resolve) |
| `mlae_queries_per_bin_quoted` | 7800 | Stated-not-derived | app05:63 | '~8e3 queries per momentum bin' at eps_c = 3e-3 (C_est = 1, x 1/p0^2 flag contrast; 2026-10-12, was '~7.0e4' at 1e-3) |
| `c_est` | 1 | Stated-not-derived | app05:63 | author-adopted branch prior \|p0 A_R\| < sin(pi/66) = 0.048: every circuit at m_max, Cramer-Rao constant one (Suzuki Fisher_final) |
| `dn_branch_prior` | 0.048 | Stated-not-derived | app05:63 | 'which we adopt as a prior rather than derive': \|p0 A_R\| < sin(pi/66) (author choice); the comparator's largest bin gives p0 A_R = 0.037 (2026-10-12) |
| `mlae_schedule` | single | Cited | arxiv_1904_10246 Manuscript_v2.tex:238 | all circuits at m_max; LIS m = 1, 3, ..., m_max (:268, :271) kept as sensitivity |
| `dn_estimate` | 0.056 | Assumed | sint/sint_results.json | COMPUTED (2026-10-12, sint/scatter.py, after the Bloch-sign fix of the verification pass): the largest per-bin \|A_R\| of the chapter's free-fermion comparator (two Wilson flavours, a m_f = 0.5, static tanh wall \|y\| phi = 0.5 of width 1/m_phi, Delta theta_C = 0.1) over the 8 x 8 incident (k_z, k_y) bins (0.059 at width 1 a); it changes sign across the axis. The 1+1D estimate of arxiv_2412_10365 gave ~1e-3 |
| `dn_estimate_1p1d_record` | 0.001 | Stated-not-derived | app05:61 | '~1e-3 at Delta theta_C = 0.1' (arxiv_2412_10365), the printed estimate until 2026-10-12 (record) |
| `dn_state_independent_bound` | 1 | Assumed | derived here | no derived bound on \|Delta\| follows from the chapter's inputs (the 'below Delta theta_C' scaling, taken as a bound, gives 0.1 > 0.048); recorded only: the single depth rests on the author prior (c_est), not on a derived bound |
| `m_max_quoted` | 33 | Stated-not-derived | app05:88,166 | 'm_max = floor(1e9/3.0e7) = 33' (fixed point) |
| `envelope_2033` | 1000000000 | Cited | DOE RFI 2026 | 1e9 hard-op envelope, app05:88,91,166 |
| `cap_2028` | 100000 | Cited | DOE RFI 2026 | 1e5 T cap, app05:128,181 |
| `accuracy` | 0.2 | Stated-not-derived | app05:49,160,201 | 20% relative accuracy on Gamma/V |
| `fault_budget_per_shot` | 0.1 | Assumed | main:272 (report-wide) | 0.1 expected faults per shot, report-wide |
| `eps_l_2028_quoted` | 1e-07 | Stated-not-derived | app05:130 | 'Required epsilon_l <~ 1e-7' (0.1 expected faults per 9.1e5-T shot, RV1118-8d; was 4e-7 at the reduced 2.8e5, 6e-7 at 12 steps) |
| `eps_l_2033_deepest_quoted` | 1e-10 | Stated-not-derived | app05:167 | '<~ 1e-10 for the deepest MLAE circuit (33 x 3.0e7 T)' |
| `eps_l_2033_base_quoted` | 3e-09 | Stated-not-derived | app05:167 | '<~ 3e-9 for the base circuit' |

**Wall time and campaign**

| field | value | provenance | source | note |
|---|---|---|---|---|
| `t_gate_s` | 1e-06 | Stated-not-derived | app05:89,91 | '1 us per T-gate' (seconds per T) |
| `shot_overhead_s` | 0.0001 | Assumed | app05:130 | per-shot overhead t0 ~ 0.1 ms: register initialization (~1 logical cycle, 10 us), final transversal readout and decode (63 us decoder latency, Google_QEC_below_threshold); the wall is gate-limited, with no separate shot rate |
| `n_scan_points` | 10 | Stated-not-derived | app05:107,158 | 10 temperatures at one Delta theta_C (0.1): author ruling 2026-11-12 (card RF3-ch8-M3), a choice, not derived. Gamma/V depends on T through the potential; Delta theta_C enters only the Yukawa coupling and the asymmetry is linear in it, so one value fixes it. Was 100, '~100-point (T, Delta theta_C) scan', which nothing derived |
| `n_dn_points` | 10 | Stated-not-derived | app05:107,158 | the per-bin Delta n at each of the 10 scan temperatures (ruling 2026-11-12, card RF3-ch8-M3; was 'at ~10 points of the ~100-point scan') |
| `horizon_yr` | 5 | Stated-not-derived | app05:89,151,175 | '5-year campaign horizon', one machine, serial (no machine count is formed) |

**Two-tier schedule (first result and campaign) and T-depth**

| field | value | provenance | source | note |
|---|---|---|---|---|
| `slope_times` | 2 | Assumed | shot_audit.json ch8 (1) | Gamma/V is the slope of ln P_FV past the Zeno time, so two times (t/3 and t), not one |
| `slope_early_fraction_2028` | 0.5 | Assumed | ruling 2026-10-11 | 2028 early time t/2: 10 of 20 steps (1.0 and 2.0/m_phi), both in the chapter's exponential window; shots per time follow from slope_shots (was t/3, 4 of 12 steps, with 0.4/m_phi in the Zeno regime) |
| `slope_early_fraction_2033` | 0.3333333333 | Assumed | shot_audit.json ch8 lever (5) | 2033 early time t/3: 33 of 100 steps; a long lever arm is ~5x cheaper than t/1.5 |
| `detection_sigma` | 3 | Assumed | H. Lamm 2026-10-02 | the 2033 first result is a 3-sigma detection of Delta n |
| `n_points_first` | 2 | Stated-not-derived | app05:143 | first result at T = T_c and 0.9 T_c (the box's two temperatures) |
| `s_int` | 0.016 | Assumed | sint/sint15_results.json | COMPUTED on the chapter's 15-site axis (2026-11-09, sint/scatter15.py; referee SR-ch8-1): f_eq-weighted (Fermi-Dirac at a T = 0.5) mean of A_R over the 7 x 8 incident (k_z, k_y) bins for the comparator at \|y\| phi = 0.5, width 2a, Delta theta_C = 0.1, wall at z = 7 of 15, packet sigma_z = 1.5 sites at z = 2.5, read at t_max = 10/m_phi = 20 a, the end of the priced evolution: 1.57e-2 (1.59e-2 at sigma_z = 2.0); 1.7e-2 at 0.9 T_c; 1.5e-2 at width 1 a, 0.8e-2 and 1.9e-2 at \|y\| phi = 0.3 and 1.0; zero at Delta theta_C = 0. S_int(t) rises from 0.6e-2 at t = 10 a to 1.4e-2 at 16 a (s_int_readout_band); by t_max the transmitted part of the fast bins has returned from the open end, as in the priced circuit; on an axis padded so nothing returns the same readout gives 1.556e-2, so the returns are 0.8% of it (sint/window_study.py, referee follow-up F2, 2026-11-11). The 800-site chain of sint/scatter.py gives 2.14e-2 (s_int_long_chain), never reached on this axis. The first-result Delta-n wall scales as S_int^-2 |
| `s_int_readout_band` | (0.006, 0.016) | Assumed | sint/sint15_results.json | COMPUTED record (sint/scatter15.py): S_int on the 15-site axis over readout times t = 10-20 a (5-10/m_phi), both packet widths; the per-bin readout windows are in sint/README.md |
| `s_int_long_chain` | 0.0214 | Assumed | sint/sint_results.json | COMPUTED record (2026-10-12, sint/scatter.py, after the Bloch-sign fix of the verification pass; 1.33e-2 before it): the same comparator on an 800-site chain, sigma = 25 sites, each bin read at 2 (z_wall - z_pk)/v_g; 2.4e-2 at 0.9 T_c; converged in chain length and packet width; the C' relation R(hole_L) = R(p_R) holds to 1e-4. Printed by the chapter until 2026-11-09; Fig. ch08_asymmetry shows this run |
| `s_int_band` | (0.019, 0.027) | Assumed | sint/sint_results.json | COMPUTED record (800-site chain, sint/scatter.py): S_int over the comparator's wall amplitudes 0.3-1.0 and widths 1-2 a at T_c (1.9-2.4e-2) and 0.9 T_c (2.1-2.7e-2); the range of the eight points of Fig. ch08_asymmetry(c) |
| `label_register_first` | 7 | Assumed | shot_audit.json ch8 item (1), not on disk. No derivation on record, card R4-ch08-N04, 2026-12-21 | packet-label register of the f_eq-weighted packet superposition, taken from the 10-qubit workspace. Its source, shot_audit.json ch8 item (1), is not on disk. The chapter's 56 (k_z, k_y) bins need ceil(log2 56) = 6 qubits (first_label_bits_for_bins). 7 holds up to 128 labels, the count behind label_packets_t. No derivation of the 7 on record, card R4-ch08-N04, 2026-12-21. Value unchanged |
| `t_depth_2028` | (28779.06, 30929.25) | Assumed | applications/ch08_baryogenesis/tdepth/derive_tdepth.py and tdepth_results.json, y2028.derived_band (card R4-ch08-N02-F, accepted 2026-12-22). Was factory.json ch08 run 1, not on disk | T-depth of the 20-step shot, unreduced, with 30 and 29 rotations in flight: the re-derived range of tdepth/tdepth_results.json (y2028.derived_band, 28,779.06 to 30,929.25). The lower end is the step structure with 30 in flight, 20 x ceil(1980/30) = 1,320 rotation layers x 21.80 T per rotation (t_depth_step_structure). The upper end is the built circuit with its exact gates on 29 synthesis slots. The other derivations lie between: 30,087 from the step structure with 29 in flight, 28,823 and 29,847 from the rotation layers of the built circuit, 29,731 from the built circuit with its exact gates on 30 slots. F* = 29.0-31.2. Stored form: the depth of the 20-step shot itself. The model scales it by n_trot_2028 / t_depth_2028_ref_steps = 20/20 and no longer by the 3.3 of ct_reduction_banked. Ruling 2026-12-22 (H. Lamm, card R4-ch08-N02-F, option (a)). It reverses the rulings of 2026-12-19 and 2026-12-21 that kept the old input. Was (5.4e3, 7.0e3) per 12-step shot at the assumed 3.3x reduction, from factory.json ch08 run 1, a file not on disk: 29,700-38,500 after x 3.3 x 20/12, F* 23-30. Its lower end lay inside the derived range. Its upper end was 90 rotation layers per step, 22 rotations in flight, with no derivation on record |
| `t_depth_2028_ref_steps` | 20 | Assumed | applications/ch08_baryogenesis/tdepth/derive_tdepth.py, y2028.n_steps. Was factory.json ch08 run 1, not on disk | step count of the shot that t_depth_2028 is the depth of. Depth is proportional to the step count. 20 since 2026-12-22 (card R4-ch08-N02-F): the re-derived depths are those of the 20-step shot. Was 12, the step count of the factory.json run behind the old input, whose note the record confirms: ceil(1980/29) x 21.38 x 12 / 3.3 = 5,364 against the old 5.4e3, with 21.38 the T per rotation of a 12-step shot (card R4-ch08-N02, 2026-12-21) |
| `t_depth_circuit_unlimited_2028` | 16735.71 | Assumed | circuits/ch08_scalar_bubble/counts.json | RECORD, not used by any wall (ruling 2026-12-19): T-depth of the explicit 20-step headline circuit with no limit on the rotations in flight (740 rotation layers). A Toffoli and a T gate are one layer each, a rotation takes its T count in layers |
| `rotation_layers_circuit_2028` | (1322, 1369) | Assumed | circuits/ch08_scalar_bubble/counts.json | RECORD, not used by any wall (ruling 2026-12-19): rotation layers of the same circuit with at most 30 and at most 29 rotations in flight. Times the T per rotation they give 28,823 and 29,847, next to the lower end of the old t_depth_2028 input scaled to 20 steps (29,700). That input was kept on 2026-12-19 and replaced on 2026-12-22 by the re-derived range, which holds these two depths (card R4-ch08-N02-F). The T-depth input treats the 30 ancillas as synthesis ancillas of the rotations in flight, and in the explicit circuit the 30 are the AND ancillas of the Fourier transforms |
| `t_depth_2033` | (720000, 2870000) | Assumed | applications/ch08_baryogenesis/tdepth/derive_tdepth.py (re-derived 2026-12-21, card R4-ch08-N03). Was factory.json ch08 runs 2-5, not on disk | T-depth per base circuit: A = 40 (bath ancillas borrowed during the closed scattering segments) to A = 10 (workspace only). Its first source, factory.json ch08 runs 2-5, is not on disk. Re-derived 2026-12-21 (card R4-ch08-N03) from the step structure: 100 steps x ceil(10440/A) = 261 and 1,044 rotation layers x 27.43 T per rotation = 7.16e5 and 2.86e6 (t_depth_step_structure), 0.6% and 0.2% below the input. The exact gates are not scheduled in the re-derivation. F* = 10.3-41.0 against 10.2-40.8. The two agree. Value unchanged |
| `t_depth_2033_first` | (870000, 9600000) | Assumed | applications/ch08_baryogenesis/tdepth/derive_tdepth.py (re-derived 2026-12-21, card R4-ch08-N04). Was factory.json ch08 runs 2-5, rescaled, not on disk | T-depth per first-result Delta-n base circuit: the 7-qubit label leaves A = 33 (bath borrowed) to A = 3 (workspace only). Scaled from t_depth_2033 by the rotation-layer count per step, ceil(10440/A): 7.2e5 x 317/261 = 8.74e5 and 2.87e6 x 3480/1044 = 9.57e6. Re-derived 2026-12-21 (card R4-ch08-N04) from the step structure: 100 x 317 and 100 x 3,480 rotation layers x 27.42 T per rotation = 8.69e5 and 9.54e6 (first_t_depth_step_structure), 0.1% and 0.6% below the input. Without the borrowed bath ancillas the first result then takes 11.4% longer, 11.5% at the input (first_result_unborrowed_over_borrowed). The two agree. Value unchanged |

**ruling 2026-12-20 (H. Lamm), after the explicit circuit**

| field | value | provenance | source | note |
|---|---|---|---|---|
| `meas_layer_s` | 1e-05 | Assumed | arxiv_1905_09749; ruling H. Lamm 2026-12-20 | time of one layer of mid-circuit measurements with Clifford feed-forward: one reaction time, as for a non-Clifford layer. Independent measurements in one layer count once (ruling 2026-12-20) |
| `meas_layers_circuit_2028` | 240 | Assumed | circuits/ch08_scalar_bubble/counts.json instances.bubble_6x6_nphi16.variants.measure_second_order_readout_dropped.measurement_layers | COMPUTED: measurement layers in sequence in the explicit 20-step headline circuit, 12 per step (6 per site per step, two sites on each of 6 of the 30 shared ancillas). Its walk with each measurement one layer is 240 above its T-depth with no limit on rotations in flight (16,976 against 16,736), thus the layers add in full |
| `meas_layers_family_2028` | 72 | Assumed | circuits/ch08_scalar_bubble/counts.json instances.family_8x8_nphi8.variants.measure_second_order_readout_dropped.measurement_layers | COMPUTED, record: measurement layers in sequence in the 12-step N_phi = 8 family circuit (1,536 measurements, 6 layers per step). The family row has no wall |

**ruling 2026-12-20: the couplings of the 2028 benchmark are stand-ins**

| field | value | provenance | source | note |
|---|---|---|---|---|
| `alpha_stand_in_2028` | 0.5 | Assumed | circuits/ch08_scalar_bubble/build.py ALPHA_STAND_IN | stand-in lambda m_phi^2 / 2 g^2 of the 2028 benchmark circuit. The gate counts do not depend on it (no angle is a multiple of pi/4). Whether it gives a decay in the time window is not checked |
| `lambda_stand_in_2028` | 0.194 | Assumed | circuits/ch08_scalar_bubble/build.py LAMBDA_STAND_IN | stand-in lambda / m_phi of the 2028 benchmark circuit, the value at which the uniform-path action on the 6^2 lattice equals the action the assumed decrement implies (8.06 against 8.05). The counts do not depend on it |

**State preparation, flag contrast, bath and fault model**

| field | value | provenance | source | note |
|---|---|---|---|---|
| `am_f` | 0.5 | Assumed | NEEDS_AUTHOR (flag contrast) | fermion Wilson mass a m_f in the symmetric phase: not fixed by the chapter, taken equal to a m_phi; flag contrast p0 = 0.57, 0.66, 0.77 at a m_f = 0.25, 0.5, 1 (flag_contrast) |
| `slater_givens` | (N - eta) eta | Cited | arxiv_1711_05395 Eq. n_gates (fhm_arXiv4.tex:346-350) | Givens rotations for one Slater determinant of eta particles in N modes |
| `fft8_rotation_free` | True | Cited | arxiv_1902_10673 main.tex:1102 | FFFT of side 8 needs no arbitrary rotations; F_2 = two pi/8 Pauli rotations = 2 T, twiddles powers of T (<= 1 T each), derived here |
| `beta_mphi` | 1 | Stated-not-derived | app05:99 | 'plasma correlation time ~1/T ~ 1/m_phi' at T ~ T_c: beta = 1/m_phi |
| `lr_patch_radius` | 2 | Assumed | derived here | Lieb-Robinson radius v_LR beta in sites: beta = 1/m_phi = 2a at a m_phi = 0.5, v_LR ~ 1 site per unit a; patch (2R+1)^2 = 25 sites |
| `gibbs_cost_model` | t beta | Cited | arxiv_2311_09207 Thm. L_cost and lattice estimate (main.tex:398-436) | Hamiltonian simulation time ~beta per unit Lindblad time on a patch of radius v_LR beta; jumps normalized \|\|sum_a A^a+ A^a\|\| <= 1 (main.tex:346), adjoints included |
| `idle_cycle_s` | 1e-05 | Assumed | derived here | one logical cycle ~10 us (as in shot_overhead_s); idle qubit-cycles = LQ x circuit time / cycle |
| `bath_mixing_sweeps` | (3, 20) | Assumed | estimate 2026-10-10 (scratch ch8_heur, not on disk). Upper end reproduced, lower end with no derivation on record: applications/ch08_baryogenesis/mixing/mixing_heuristic.py, card R4-ch08-N05, 2026-12-21 | sweeps of the filtered dissipator to mix the Gibbs state, a dynamic-exponent heuristic (not measured): relaxation time tau = xi^z = 4-4.5 sweeps at xi = 1/m_phi = 2a and z = 2-2.17 (model A). Warm start from a mean-field thermal state 2-3 tau = 3-14 sweeps, cold start to 1% local accuracy 7-21. Printed as words only (ruling 2026-10-11). The nucleation wall times stay lower bounds without the preparation. The scratch file of the estimate (ch8_heur) is not on disk. Checked 2026-12-21 (card R4-ch08-N05, mixing/mixing_heuristic.py). The upper end is on record: ln(100) tau = 18.4-20.7 sweeps, the cold start to 1%. The lower end is not: 2 tau = 8 sweeps, and the 3 and the 7 quoted above both need tau = 1.5 sweeps, which no record gives. Also, the band was set at a m_phi = 0.5 and was not redone for the nucleation lattice at a m_phi = 1 (nucl_a_mphi), where xi = 1a. Value unchanged |
| `bath_mixing_sweeps_central` | 8 | Assumed | estimate 2026-10-10 | central value of bath_mixing_sweeps (record; nothing printed uses it) |

**Finite-volume saddle behind the nucleation decrement**

| field | value | provenance | source | note |
|---|---|---|---|---|
| `sigma_over_mphi2` | 1.32 | Assumed | derived here 2026-10-10 (scratch ch8_heur) | RECORD since 2026-11-20 (card RV1118-8a rev 3: the nucleation circuits moved to the periodic lattice of bubble_saddle). wall tension sigma / m_phi^2 of the 2033 scalar potential, chosen so that the wall-pair (slab) saddle on the 15x8 cylinder reproduces the decrement 2.5e-3 at t = 10/m_phi behind the printed 1e4 single-time shots; thin-wall phi^4: sigma = m^3/(3 lambda), so lambda/m_phi = 0.25. The chapter never fixed sigma or lambda; this is the stated assumption |
| `latent_heat_ell` | 1 | Assumed | assumed 2026-10-10 | free-energy difference Delta F = ell m_phi^3 (1 - T/T_c) between the wells (thin wall, T_c = m_phi from beta_mphi); lowers the slab action by ell (1 - T/T_c) L_perp over a strip of width 1/m_phi |

**critical bubble on the nucleation lattice (card RV1118-8a rev 3, 2026-11-20; bubble/critical_bubble.py)**

| field | value | provenance | source | note |
|---|---|---|---|---|
| `nucl_lz_sites` | 12 | Stated-not-derived | app05:97,146 | nucleation circuits: periodic 12 x 10 lattice, the 120 sites of the 15 x 8 register (240 links, the count links_per_site already carries) |
| `nucl_lperp_sites` | 10 | Stated-not-derived | app05:97,146 | short side of the nucleation lattice, periodic |
| `nucl_a_mphi` | 1 | Stated-not-derived | app05:97,146 | a m_phi = 1 for the nucleation circuits (false-vacuum mass): 12/m_phi x 10/m_phi. At a m_phi = 0.5 no 120-site lattice has a bubble saddle for any alpha: the bubble branches off the stripe only above a periodic length 2 pi / sqrt(5/4) = 5.62/m_phi (alpha = 0, more at larger alpha), the cylinder is 4/m_phi around |
| `nucl_alpha` | 0.5 | Stated-not-derived | app05:97 | potential shape lambda m^2 / (2 g^2) = 0.5, halfway from T_c to the spinodal; bubbles are saddles on this lattice for alpha <= 0.8 (bubble_results.json) |
| `nucl_bubble_energy` | 4.7345 | Assumed | bubble/bubble_results.json | COMPUTED (2026-11-20, bubble/critical_bubble.py): energy of the index-1 (plaquette-centred) saddle of the lattice energy on the periodic 12 x 10 lattice at a m_phi = 1, alpha = 0.5, in units of alpha m^2 / (2 lambda); 4.7465 on 24 x 24 (finite volume -0.3%); other centrings within 0.07% (no pinning to speak of) |
| `nucl_bubble_energy_continuum` | 5.0557 | Assumed | bubble/bubble_results.json | COMPUTED (bubble/critical_bubble.py): the continuum 2D critical droplet at alpha = 0.5 by shooting, same units; half-maximum radius 1.76/m_phi, 10-90% wall 2.8/m_phi (not a thin wall: the thin-wall formulas do not apply) |
| `nucl_lambda_over_mphi` | 0.0853 | Assumed | derived here 2026-11-20 | quartic coupling lambda / m_phi of the nucleation point, chosen so that the bubble's E_c / T = alpha e / (2 lambda/m) = 13.9 at T = m_phi reproduces the decrement 2.5e-3 at t = 10/m_phi behind the 1e4 single-time shots; then g = 0.29 m_phi^(3/2). Tree-level saddle of the bare lattice energy, as sigma_over_mphi2 was |
| `nucl_second_point_decrement_ratio` | 0.5 | Assumed | assumed 2026-11-20 | the second first-result nucleation point, nearer T_c, is taken at half the decrement (2x the shots): E_c / T 5% higher, 14.6. Was derived from the slab saddle at 0.9 T_c (0.499) |

**Interim scalar+Wilson variant (records, printed until 2026-10-08)**

| field | value | provenance | source | note |
|---|---|---|---|---|
| `t_interim_quoted` | 140000 | Stated-not-derived | app05:178,181 | '~1.4e5 T raw (c_T ~ 7.5e2: 2.5e2 + 5.0e2, x 16 x 12)' |
| `gap_interim_quoted` | 1.4 | Stated-not-derived | app05:178,181 | '~1.4x above the 2028 hard-op cap' |
| `t_interim_banked_quoted` | 44000 | Stated-not-derived | app05:181 | 'brings it to ~4.4e4 if applied to every sector' |
| `t_interim_scalar_share_quoted` | 110000 | Stated-not-derived | app05:181 | '~1.1e5 if applied to the scalar share alone, below the benchmark's 1.6e5' |

## 4. How the numbers are built

The module docstring (lines 1-344) narrates the same derivation. Its paragraph on the walls gives them at unit flag contrast, without the priced preparation and reflections. The computed intermediates and the tests include both and carry the numbers the paper prints; those are quoted here.

### 4.1 Qubits

`qubits_per_site(n_phi, n_f, components)` (lines 833-835) gives log₂N_φ + N_f × components per site. LQ is then V × that count + N_anc. This is the chapter's Eq. (Nq_baryo), with the 2N_f term as the 2-component case.

| instance | per site | system | ancilla | LQ | test |
|---|---|---|---|---|---|
| 2028, 6², N_φ=16 | 4 | 144 | 30 (Fourier-transform workspace, ruling 2026-12-19) | **174** | `test_2028_register_is_a_component_sum` |
| 8², N_φ=8 / N_φ=16 | 3 / 4 | 192 / 256 | 30 | 222 / 286 | `test_2028_family_rows`, `test_family_row_ruling_2026_12_19_nphi8` |
| 8², N_φ=4 (superseded 2026-12-19, a record) | 2 | 128 | 30 | 158 | `test_2028_family_rows` |
| interim 4², N_φ=4, N_f=2 | 6 | 96 | 17 (MLAE workspace, a budget, not itemized) | 113 (printed ~115 until 2026-10-08) | `test_interim_variant` |
| 2033, 15×8, N_φ=16, N_f=2 | 8 | 960 | 40 (30 bath + 10 workspace) | **1000** | `test_2033_register_is_a_component_sum` |

At N_φ = 16 the fermion arm on 6² needs 288 system qubits. A 4-component spinor would put the 2033 system register at 1440 qubits (`four_component_system_qubits`; `test_2033_four_component_spinor`).

### 4.2 Gate content of one site per Trotter step

Every count is for one site and one Trotter step. Each term is either a synthesized rotation or exact T.

**Scalar**, `scalar_counts` (lines 897-906). n_q = log₂N_φ qubits, with φ linear in Z on the centered grid.

- On-site polynomial (mass, φ⁴, bias, and the gradient's φ² share): one R_Z per Z-string of weight 1 to min(4, n_q), so Σ_{w≤4} C(n_q, w). That is 15 at n_q = 4 and 3 at n_q = 2 (arXiv:2407.13819 Eq. rzTrotter; arXiv:2210.07985 Eqs. trdispl to trphi4).
- Gradient φ_iφ_j: n_q² ZZ rotations per link, with 2 links per site. That is 32 at n_q = 4.
- Kinetic π²: conjugating by the centered QFT turns it into C(n_q, 2) ZZ rotations, so 6 at n_q = 4 (arXiv:2210.07985 Eqs. fftqft, trpi2). The diagonal phase matrices around the QFT commute through or merge into the weight-1 on-site rotations, so they add nothing.
- Two exact QFTs per site per step, from `qft_cost` (lines 838-855), counted by controlled phase π/2^k at distance k. A k = 1 phase is a controlled-S at 3 T. A k = 2 phase is a Toffoli (4 T) into an ancilla plus one T, 5 T. Each k ≥ 3 phase is a Toffoli plus one synthesized rotation. At n_q = 4 one QFT is 3×3 + 2×5 + 1×4 = 23 T plus 1 rotation. The AQFT formula of arXiv:2407.13819 would give more than 500 T per 4-qubit QFT and is not used (`test_scalar_counts_are_the_papers_term_counts`).
- Scalar total at N_φ = 16: **55 rotations + 46 exact T**. At N_φ = 8: 28 rotations + 22 T. At N_φ = 4: 12 rotations + 6 T.

**Fermions**, `fermion_counts` (lines 909-922). Two Wilson flavors at r = 1 under Jordan-Wigner. The JW strings are parity ladders and cost CNOTs only.

- Hopping: at r = 1 the hopping matrix (σ₃ − iσ_j)/2 has rank one. A π/4 Givens basis change per site per direction (2 T, in and out) leaves one c†c + h.c. per link per flavor, which is 2 R_Z. Per site this is 8 rotations, plus 16 exact T for the basis change.
- Mass plus Wilson term: 2 R_Z per flavor, so 4. This equals the Fermion-Primitives count 2N at d = 2 (`test_wilson_mass_matches_fermion_primitives`).
- Yukawa: per spinor component, φ ⊗ (XX+YY)/2 gives 2n_q rotations, plus 2 for the θ_C(z) phase frame. Per site that is 16 + 4 at n_q = 4 and 8 + 4 at n_q = 2.
- Fermion total: **32 rotations + 16 T** at N_φ = 16, and 24 rotations + 16 T at N_φ = 4. A 4-component spinor doubles every fermion count (`test_fermion_counts_are_derived_here`).

### 4.3 From counts to c_T and T per circuit

`price_instance` (lines 925-978) multiplies the per-site-step counts by V × N_Trot. It then applies the report's synthesis rule from `estimates/common.py`. The per-rotation tolerance is ε_rot = √(ε_syn / N_rot), with ε_syn = 10⁻² per circuit (`eps_rot_for`, line 172). The cost per rotation is t_rot = 1.15 log₂(1/ε_rot) + 9.2 T (`t_per_rotation`, line 125), and a Toffoli is 4 T (ruling 2026-12-20) (`toffoli_t`, line 209). Then

  c_T = n_rot × t_rot + n_T,  T_circuit = c_T × V × N_Trot.

N_rot counts the synthesized rotations in the whole circuit, so c_T varies between instances of the same Hamiltonian through t_rot. The `budget_circuits` argument covers the deep MLAE circuits: it synthesizes rotations to the budget of a circuit that contains m applications of the base circuit, plus `extra_rot` preparation rotations per application.

| instance | site-steps | N_rot | ε_rot | t_rot | c_T | T raw |
|---|---|---|---|---|---|---|
| 2028 6², N_φ=16 (20 steps) | 720 | 39,600 | 5.025e-4 | 21.802 | 1245.1 | 8.965e5 |
| 2028 6², N_φ=16 at 12 steps (r12 record) | 432 | 23,760 | 6.487e-4 | 21.379 | 1221.8 | 5.278e5 |
| 8², N_φ=8 | 768 | | | | 618.3 | 4.748e5 |
| 8², N_φ=4 | 768 | | | | 253.1 | 1.944e5 |
| 8², N_φ=16 | 768 | | | | 1248.1 | 9.585e5 |
| 6², N_φ=16 + fermions | 432 | | | | 1955.0 | 8.446e5 |
| interim 4², N_φ=4 + fermions | 192 | | | | 754.8 (250.3 scalar + 504.5 fermion) | 1.449e5 |
| 2033 nucleation, own budget | 12,000 | 1,044,000 | 9.787e-5 | | 2194.9 | 2.634e7 |
| 2033 Δn, depth-33 budget | 12,000 | 33 × 1,060,672 = 35,002,176 | 1.690e-5 | 27.430 | 2448.4 (1554.7 scalar + 893.8 fermion) | 2.938e7 |

All values are from the `--intermediates` output. They are pinned by `test_ct_is_priced_by_rtol_per_instance` (c_T 1245.1 at 20 steps, 1221.8 at 12, and 2448.4; N_rot budget 33 × (1,044,000 + 1800 + 14400 + 472)), by `test_ct_range_is_the_instances` (the instances span 6.2e2 to 2.5e3 since the family row moved to N_φ = 8, 2.5e2 to 2.5e3 before), and by the family, interim and fermion-arm tests.

### 4.4 The 2028 box (`_model_2028`, lines 1099-1415)

- **Per-shot T.** The count is c_T × 720 = **8.965e5** T (20 steps; ruling 2026-10-11, was 12), printed 9e5 (`resources.json`: 896491.7). Since 2026-11-18 it carries no reduction. The assumed 3.3× c_T reduction (`ct_reduction_banked`), neither derived nor cited, is kept as a record and would give 2.717e5 T (`t_if_reduced`). The rotations cost 21.802 T each and the QFT 46 exact T per site-step:

  | primitive | count | T each | T total |
  |---|---|---|---|
  | scalar_onsite_polynomial | 10,800 | 21.802 | 2.355e5 |
  | scalar_gradient_links | 23,040 | 21.802 | 5.023e5 |
  | scalar_kinetic_pi2_zz | 4320 | 21.802 | 9.419e4 |
  | scalar_qft_controlled_phase | 1440 | 21.802 | 3.140e4 |
  | scalar_qft_exact | 720 | 46 | 3.312e4 |
  | adiabatic_state_prep | 1 | 0 | 0 (UNSOURCED) |
  | basin_projector_and_readout | 1 | 0 | 0 (UNSOURCED) |

  The sum is 8.965e5 (`test_2028_breakdown_is_primitive_level_and_compiled`).
- **ε_l.** `eps_l_required` (lines 1086-1088) gives ε_l = 0.1 / T = **1.12e-7**, printed ≲ 1e-7. The printed "faults outnumber decays twelvefold" is the 0.1 expected faults per shot over the late-time decrement 8.33e-3, 12.0 (`faults_over_decays`, added 2026-12-28).
- **Shots.** The slope of ln P_FV comes from two times, t/2 (10 steps, 4.369e5 T) and t (20 steps), both inside the chapter's 1-2/m_φ exponential window. The shots follow from the lever arm, `slope_shots`: N = (1 + r)/(ε² δ₂ (1 − r)²) at each time, with r = t₁/t₂ and δ₂ the decrement at the late time (binomial statistics, decrement growing linearly with t). The r23 single-time count 5e3 at 20% fixed δ(1.2/m_φ) = 5e-3 (`shots_2028`, `decrement_ref_time_2028`), so δ(2.0/m_φ) = 8.33e-3 and r = 1/2 gives 6 × the single-time count: **1.8e4 shots at each time**, `Result.shots` = 3.6e4 (`slope_shot_factor` 6; the r25 schedule's factor 3 is the r = 1/3 case of the same formula).
- **Wall time.** 1.8e4 × [(8.965e5 + 4.369e5) × 1 µs + 2 × 0.1 ms] = 24,004 s = **6.7 h** per parameter point. With the assumed 3.3× reduction it would be 2.0 h. One shot takes 0.897 s (`shot_s`).
- **Depth.** The T-depth input `t_depth_2028` is 28,779 to 30,929 for the 20-step shot (`t_depth_2028_ref_steps` = 20, `t_depth_scaled`). It is the range derived from the step structure and the built circuit with 30 and 29 rotations in flight (sections 4.8 and 4.9, card R4-ch08-N02-F, 2026-12-22). `depth_exports` in common.py turns it into F* = N_T/D_T = 29.0 to 31.2, printed 29-31. Since F* ≥ 10, the ten-factory baseline (section 8) behind 1 µs per T is fed. The depth floor is 7.7e3 to 8.3e3 s. Until 2026-12-22 the input was 5.4e3 to 7.0e3 per 12-step shot at the assumed 3.3× reduction, from the factory analysis, which scaled to 29,700 to 38,500 and F* = 23 to 30.
- **Record.** The decrement 8.33e-3 at 2.0/m_φ on 6² (area 9/m_φ²) corresponds to a vacuum bounce action of about 8.0 (`bounce_action_implied_2028`, `bounce_action_implied`), the 2028 counterpart of the 2033 saddle below.

### 4.5 The 2033 target (`_model_2033`, lines 1729-2200)

**One application of A.** Per site-step the circuit has 87 rotations and 62 exact T, over 120 × 100 = 12,000 site-steps. The evolution is therefore c_T × 12,000 = 2.938e7 T, or 2.94e5 T per step. On top of that, `free_prep` (lines 1525-1535) prices the free part of the preparation for every application:

- scalar product state: N_φ − 1 = 15 rotations per site, 1800 rotations, 4.937e4 T (`scalar_product_rotations`);
- free-fermion vacuum of the wall background: the transverse axis is periodic, so the problem is block-diagonal in k_y. That gives 8 sectors of N = 60 modes at half filling, each needing (N − η)η = 900 Givens rotations (arXiv:1711.05395), at 2 rotations each: 14,400 rotations, 3.95e5 T (`slater_rotations_ky`);
- inverse 8-point fermionic FFT on 60 chains: rotation-free (arXiv:1902.10673), 32 T per chain, 1920 T (`fft_transverse_t`);
- selector-controlled packet in one k_y sector, ≤ 59 Givens per charge: 472 rotations, 1.295e4 T (`packet_rotations`).

The free preparation totals 4.592e5 T, or 1.56% of the evolution (`r_free`). One application then costs t_A = **2.984e7** T, printed "one application of 𝒜 3.0×10⁷ T".

**Reflections.** `mlae_reflection_t` (lines 1464-1472) prices each Grover iterate. S_χ counts ≤ 480 fermion occupations into a 9-bit register using ≤ 10 Toffolis per increment, computed and uncomputed. S₀ is a controlled phase on the 1000-qubit input, at LQ − 2 Toffolis. S_χ is at 4 T per Toffoli and S₀ at 7 T. Together that is 2 × 480 × 10 × 4 + 998 × 7 = **45,386 T** per iterate, 0.15% of the evolution (`test_b2_construction_priced`).

**Depth cap and the headline.** `dn_schedule` (lines 1538-1578) finds the deepest circuit that fits in 10⁹ T. The cost of a depth-m circuit is m t_A(m) + (m − 1)/2 × refl, where t_A(m) is priced with every rotation synthesized to that circuit's own budget. Because t_A rises with m, the depths that fit form an interval. The scan starts at m₀ = ⌊(10⁹ + refl/2)/(t_A(1) + refl/2)⌋ = 37 and steps down: 37, 36, 35 and 34 exceed 10⁹ (1.1086e9, 1.0778e9, 1.0470e9, 1.0162e9), and 33 fits at 9.8546e8. The headline, `Result.hard_ops`, is the deepest executed circuit:

  33 × 2.9840e7 + 16 × 45,386 = **9.855e8 T** (`resources.json`: 985460273.3), printed ≳ 9.9e8.

It is a lower bound because the interacting dressing ramp is not priced (section 7). The primitive breakdown multiplies each per-application count by 33. The largest pieces are the scalar gradient (3.476e8), the Yukawa bilinear (1.738e8) and the on-site polynomial (1.629e8). Preparation adds the Slater determinant (1.303e7), scalar loading (1.629e6), packet (4.27e5) and FFT (6.3e4), and the reflections add 7.26e5. The sum equals the headline (`test_2033_t_is_the_derived_product`, `test_2033_m_max_is_the_fixed_point`, `test_2033_breakdown_shows_the_unpriced_pieces`).

**ε_l.** At 0.1 expected faults, ε_l = 0.1/9.855e8 = **1.01e-10** for the deepest circuit and 0.1/2.938e7 = 3.40e-9 for one evolution (`test_epsilon_l_follows_r3`).

**Δn queries.** The flag fires on a threshold of the incident-side charge. The vacuum has no sharp value of that charge, so the good-outcome amplitude is a = ½ + ½ p₀ A_R. `flag_contrast` (lines 1620-1650) computes p₀ = P(q = 0) from the full counting statistics of the free vacuum restricted to the incident half, sector by sector in k_y. At a m_f = 0.5 it gives **p₀ = 0.6584**, which multiplies the query count by 1/p₀² = 2.31.

A second check covers the background. `c_prime_residual` (lines 1688-1697) confirms that charge conjugation combined with the flavor and spinor swap commutes with H on a C-violating wall; the residual is exactly 0. The vacuum background δ therefore vanishes, the flavor-summed Δn is zero, and the readout uses flavor-L packets.

With every circuit at depth 33 the estimator constant is 1. Writing a = (1 + Δ)/2 with Δ = p₀A_R, this is the Cramér-Rao bound from Suzuki's Fisher information m²/(1 − Δ²) per circuit, and it requires |Δ| < sin(π/66) = 0.0476 (`balanced_branch_bound`, line 1429; intermediate `mlae_branch_bound_needed`). The authors adopt |A_R| < 0.048, which implies it, as a prior; the comparator's largest bin, 0.056, sits 1.29 times inside it in p₀A_R (`dn_estimate_headroom`). The model checks that no derived bound supplies it (`mlae_derived_bound_ok = False`, `mlae_author_prior_ok = True`; `test_branch_condition_and_author_prior`). Then:

- queries per bin = 1/(p₀² ε_C² m) = 1/(0.6584² × 9×10⁻⁶ × 33) = **7.77e3**, not printed since the cut pass of 2026-11-13 (ε_C = 3e-3 since 2026-10-12, a ninth of the largest bin on the 15-site axis, 0.027 in `sint/sint15_results.json`; until 2026-12-21 the chapter called it a tenth of the comparator's typical bin; at the earlier 1e-3 it was 6.99e4);
- 7 bins (`n_bin`, the incident |k_z| > 0 on the 15-site axis, floor(15/2) = 7, checked in `__post_init__`; SR-ch8-1 2026-11-09, was 8 counting k_z = 0; ruling 2026-10-11, batch 4 item 3b, was 100) give 5.44e4 queries in **1.65e3 circuits** of depth 33 (`Result.shots`);
- this is 23.3 times the Heisenberg count ε_C⁻¹ N_bin = 2.33e3 (`test_2033_mlae_schedule`).

**Walls.** All walls are serial on one machine. Each circuit costs T × 1 µs + 0.1 ms; `circuit_s` is at lines 1581-1583.

- One depth-33 circuit takes 985 s (~16 min; `deepest_circuit_s`; with the 2028 `shot_s` pinned by `test_maximum_circuit_time`), and one application of A takes 29.84 s (`base_circuit_s`).
- One campaign Δn point is 1.65e3 × 985 s = **0.0514 yr** (`dn_arm_yr`; `Result.wall_time_s` = 1.62e6 s).
- The nucleation circuits are single circuits, so each is synthesized to its own budget. The shots follow `slope_shots` at the decrement the box's 1e4 single-time count fixes, δ(10/m_φ) = 2.5e-3 (`nucleation_decrement_late`): 2.96e4 at 33 steps (8.375e6 T) and 2.96e4 at 100 steps (2.634e7 T), printed 3e4, which comes to **11.9 d** at T_c. The 10-temperature scan takes 0.33 yr (3.26 yr at 100 points).
- **Critical bubble** (`bubble_saddle`, `bubble/critical_bubble.py`; card RV1118-8a rev 3, 2026-11-20). For V = m²φ²/2 − gφ³ + λφ⁴/4 the bubble's size in units of 1/m_φ depends only on α = λm²/2g², and a bubble is a saddle only on a periodic length above 2π/√(5/4) = 5.62/m_φ (`L_STAR_MIN_MPHI`). At a m_φ = 0.5 the cylinder is 4/m_φ around, and the script finds no bubble saddle on the cylinder or on any periodic 120-site lattice for α from 0 to 0.9. The nucleation circuits thus use a periodic 12×10 lattice at a m_φ = 1 (`nucl_*` fields): same 120 sites and 240 links, so the T counts do not move. At α = 0.5 the lattice saddle energy is 4.7345 (0.936 of the continuum droplet; finite volume −0.3%), the bubble is four sites wide at half maximum, and λ = 0.0853 m_φ gives E_c/T = 13.9 and the assumed decrement (2.49e-3 against 2.5e-3, `bubble_reproduces_assumed_decrement`). The second first-result point is assumed at half the decrement (`nucl_second_point_decrement_ratio`), so it costs 2 × the shots, **23.8 d** (`nucleation_point_days_0p9tc`; the key names keep `0p9tc`). `slab_saddle` and `sigma_over_mphi2` stay as a record of the cylinder; with the 15-site axis open its lowest saddle is a single wall at an open end, at half the wall-pair energy.
- The campaign is 10 × 0.0514 + 0.326 = **0.840 yr**, 0.17 of the 5-year window (`wall_campaign_s` 2.65e7 s).
- The first result runs at depth 31, not 33. MLAE depths are odd (`dn_schedule` returns the largest odd depth that fits as `m_top`). The 7-qubit label register drives 2⁷ label-controlled packets, which add 1.657e6 T per application. With the label packets t_A = 3.148e7, so depth 33 no longer fits in 10⁹ and the deepest odd depth that fits is 31 (`first_m_top`). Here S_int is the f_eq-weighted integral of A_R in the chapter's Eq. (deltan), taken at 1.6×10⁻² from the free-fermion comparator (`s_int`, section 7). Each temperature then needs 9/(p₀² S_int² × 31) = 2.62e3 queries in 84 circuits, or 0.95 d. The first result is 2 × 0.95 + 11.9 + 23.8 d = 37.6 d = **0.103 yr** (`wall_first_result_s` 3.25e6 s; the 0.9 T_c nucleation point carries the assumed factor 2). The nucleation scan plus the first result fits in **0.331 yr** (the two first-result nucleation points are already in the scan) (`test_2033_wall_time_and_campaign`, `test_2033_first_result_tier`).

**Depth and factories.** The T-depth per evolution, 7.2e5 to 2.87e6, is an Assumed input from the factory analysis. The low end is A = 40, which borrows the 30 bath ancillas as rotation workspace; no Δn circuit needs the bath. The high end is A = 10, the workspace alone. This gives F* = 10.2 to 40.8, so the ten-factory baseline holds at both ends. A 1-year campaign would need about 8.4 factories (`factories_for_1yr`).

The first-result label leaves A = 3 of the workspace. Rescaled by rotation layers per step, its T-depth band is 8.7e5 to 9.6e6, with F* = 3.1 to 34. Without borrowing the bath, the first result is depth-bound at 0.115 yr, 11% longer (`test_2033_depth_exports`, `test_2033_first_result_depth`). Since 2026-12-21 both bands are derived again from the step structure and agree to 1% (section 4.8, cards R4-ch08-N03 and N04).

### 4.6 Sensitivities the model computes but the boxes do not bank

- **Suzuki's linearly incremental schedule** (LIS, m = 1, 3, …, 33) instead of the single depth: query constant 33 × 289/6545 = 1.457. That gives 1.13e4 per bin, 0.075 yr per Δn point and 1.08 yr for the campaign (`lis_query_constant`, `test_lis_constant_is_suzukis_fisher_ratio`).
- **Bath mixing band** (`bath_mixing_sweeps` 3-20, `bath_mixing_sweeps_central` 8, `bath_mixing_sensitivity`; ruling 2026-10-11, words only). A dynamic-exponent heuristic (relaxation time τ = ξ^z = 4-4.5 sweeps at ξ = 1/m_φ = 2a and z = 2-2.17; warm start from a mean-field thermal state 2-3 τ = 3-14 sweeps, cold start to 1% local accuracy 7-21) puts the mixing time at 3-20 sweeps of the filtered dissipator. Every shot ends in a projective measurement, so every nucleation shot would pay the preparation: at 3 / 8 / 20 sweeps a nucleation shot is 4.2e8 / 1.1e9 / 2.7e9 T (the central value no longer fits 10⁹), a nucleation point 283 d / 2.0 yr / 5.0 yr, the 10-temperature scan 7.7 / 20 / 50 yr and the first result 2.3 / 6.0 / 15 yr. The chapter prints the band and the low-to-high consequence in words; the nucleation walls stay unpriced lower bounds (`bath_prep_dominates_nucleation_shot`, `test_bath_mixing_band_is_words_only`). The arithmetic of the heuristic is stored in `mixing/mixing_heuristic.json`. It reproduces the upper end of the band and not the lower end (section 4.8, card R4-ch08-N05).
- **Dressing ramp** costing r × the evolution (`prep_sensitivity`, lines 1710-1723). At r = 0.2 the depth drops to 27 and a Δn point takes 0.075 yr. At r = 1 the depth is 15 and a point takes 0.224 yr. Depth 33 leaves 1.50 Trotter steps of headroom per application, so any r > 0.015 lowers the depth (`test_b3_preparation_sensitivity`, `test_dn_schedule_depth_never_rises_with_r`).
- **Flag contrast in the wall background:** p₀ = 0.654, 0.646 and 0.603 at |y|φ_wall = 0.3, 0.5 and 1.0. The free p₀⁻² = 2.31 is therefore a lower bound on the query factor, which can reach 2.75.
- **c_T reduction applied to 2033:** banking the 3.3× would give 8.90e6 T per evolution. It is recorded but not banked.

### 4.7 Ruling 2026-12-19, after the explicit circuit

The 2028 shot and both 8² family rows were written out gate by gate in `circuits/ch08_scalar_bubble`. Five rulings by the author followed. No headline moved: 174 qubits and 9.095e5 T at 6², 1.944e5 T and 9.723e5 T on the family rows. The model's docstring carries the same text under the ruling's date. The T counts in this paragraph and in R2 and R5 are at 7 T per Toffoli, the values at that ruling. At 4 T per AND (ruling of 2026-12-20, below) the two rows with Toffolis are 8.965e5 T at 6² and 9.585e5 T at N_φ = 16, and the current value follows each count of R2 and R5 in parentheses.

- **R1, product formula** (`trotter_form_2028`). The 2028 circuits are (K V)^(n−1) K V^(1/2): the step U_K U_V with the angles of the first diagonal layer halved. This is the second-order (Strang) product without its last half diagonal layer. The gate counts are those of n first-order steps. It was first order, (K V)^n.
- **R2, the assumption.** The readout is in the field basis: P_FV is a function of the measured field values. A diagonal layer at the end of the circuit thus changes no outcome probability. Two layers are omitted under this one assumption, the last half diagonal layer of the Strang product and the last centering layer of the Fourier transform. The first-order circuit that keeps the centering layer is a record at 911,117 T (898,157 T at 4 T per AND; `t_with_last_centering_layer`, 72 rotations and 36 T gates more). A readout outside the field basis needs both layers, 949,442 T or 4.4% more (936,482 T or 4.5% more at 4 T per AND; `t_second_order_any_readout`, a model call, no circuit was built for it).
- **R3, workspace label** (`n_anc_2028`). The 30 ancillas are Fourier-transform workspace, the AND ancillas of the controlled phases of the QFTs. The label was "Trotter control, basin projector". The count stays 30. The circuit does not derive it: it runs with 1 ancilla (145 qubits, `lq_one_ancilla`) and uses 36 with one per site (180, `lq_one_ancilla_per_site`). This ruling kept the T-depth input `t_depth_2028`, then 29,700 to 38,500. The ruling of 2026-12-22 replaced it with the derived range (section 4.9). The input treats the 30 as synthesis ancillas of the rotations in flight. The circuit's own depths are records and no wall uses them: 16,736 with no limit on the rotations in flight (`t_depth_circuit_unlimited_2028`), 28,823 and 29,847 with at most 30 and 29 in flight (`rotation_layers_circuit_2028`, `t_depth_circuit`). Both lie inside the input since 2026-12-22, 28,779 to 30,929.
- **R4, the N_φ = 4 family row is a gate count only.** Its four field values are 1.58 apart against a site width of 0.53, and the first oscillator gap on that grid is 61% low (`family_nphi4_*`). Its circuit has no Toffoli and uses no ancilla, 128 qubits against the row's 158. A later ruling of the same day replaced the row (below).
- **R5, conventions kept.** A Toffoli is 7 T, and the 4 T of a measured AND is not adopted (superseded by the 4-T AND ruling of 2026-12-20, below). The controlled phases are uncomputed by measurement at 0 T. That is the model's convention and the headline circuit follows it. A unitary uncompute costs a second Toffoli per controlled phase, 939,692 T at 6² (913,772 T at 4 T per AND; `t_unitary_uncompute`).

Model against circuit, 6² headline (`counts.json`, variant `measure_second_order_readout_dropped`):

| line item | model | circuit |
|---|---|---|
| logical qubits | 174 | 174 (by allocation: 145 to 180) |
| on-site rotations | 10,800 | 10,800 |
| link rotations | 23,040 | 23,040 |
| kinetic ZZ rotations | 4,320 | 4,320 |
| QFT rotations | 1,440 | 1,440 |
| Toffolis | 4,320 | 4,320 |
| T gates outside Toffolis | 15,840 | 15,840 |
| exact T (4 per AND + T gates) | 33,120 | 33,120 |
| N_rot | 39,600 | 39,600 |
| T per rotation | 21.802 | 21.802 |
| T total | 896,491.66 | 896,491.66 |

The 8², N_φ = 16 row agrees on every item as well (286 qubits, 4,608 Toffolis, 42,240 rotations, 16,896 T gates, 958,519.21 T at 4 T per AND). So does the 8², N_φ = 8 row (222 qubits, 1,536 Toffolis, 21,504 rotations, 10,752 T gates, 474,840.88 T). The superseded 8², N_φ = 4 record agrees on every gate count (9,216 rotations, 4,608 T gates, 194,392.39 T) and differs in qubits, 128 in the circuit against 158 in the record. The 10-step early-time circuit has 436,861 T at 4 T per AND on both sides, so the campaign wall is the same 24,004 s. The tests are `test_ruling_2026_12_19_*` and `test_model_equals_the_explicit_circuit_line_item_by_line_item`.

**Ruling of 2026-12-20 (author, after the same circuit).**

- **Measurement time** (`meas_layer_s`, `meas_layers_circuit_2028`). The headline shot uncomputes its 4,320 QFT AND ancillas by mid-circuit measurements with Clifford feed-forward (1,536 in the N_φ = 8 family row). A layer of them waits one reaction time, 10 μs, as a non-Clifford layer does (`estimates.common.MEAS_LAYER_TIME_S`). The circuit's walk (`counts.json`, `measurement_layers`, `reaction_depth`) has 240 measurement layers in sequence, 12 per step, and they add in full to its depth: 16,976 against 16,736 with no limit on rotations in flight. The model adds them to its T-depth input: reaction depth 29,940-38,740, N_T / D_R = 23.5-30.4. That is above 10, so the T supply sets each shot and the wall stays 6.8 h. The printed F* = 24-31 stays N_T / D_T, as Ch. 1 defines it. These are the values at that ruling. With the 4-T AND and the T-depth input of 2026-12-22 (section 4.9) the reaction depth is 29,019-31,169, N_T / D_R = 28.8-30.9, the wall 6.7 h and the printed F* 29-31. The family row (72 layers) has no wall. The 2033 rows are not changed.
- **4-T AND** (ruling R1, `toffoli_convention` = "and", `s0_toffoli_convention`). Every AND is 4 T into a fresh ancilla, uncomputed by measurement at 0 T (arXiv:1709.06648). The QFT ANDs already sit on the 30 counted workspace qubits, so no qubit is added. 2028: c_T 1263.1 -> 1245.1, 909,451.66 -> 896,491.66 T, F* 23.3-30.2 (printed 23-30), N_T / D_R 23.1-29.9, wall 6.8 -> 6.7 h. 2033: the S_chi counter is at 4 T per AND (both halves counted, the counter is uncomputed unitarily). The S_0 reflection stays at 7 T: its 998 Toffolis per iterate assume ~997 clean ancillas the 1000-qubit register does not hold. Deepest MLAE circuit 9.930e8 -> 9.855e8 T, campaign 0.847 -> 0.840 yr, scan with Gibbs preparation 7.8-50 -> 7.7-50 yr, Δn estimate 0.518 -> 0.514 yr. The 2033 measurement layers (`meas_layers_2033`, 1,800-7,200 per application of A, 2,400-24,000 in the first-result circuits) add at most 0.25% to the T-depth, so N_T / D_R stays above 10 at the borrowed end and no 2033 wall moves.
- **Couplings** (`alpha_stand_in_2028`, `lambda_stand_in_2028`). The 2028 benchmark's couplings are stand-ins, λ m_φ²/2g² = 0.5 and λ = 0.194 m_φ, as in the circuit. The counts do not depend on them. The chapter's Setup row now says so.
- **Boundary.** The lattice is periodic (two links per site), as in the circuit. The chapter's Setup row now says so.

The Trotter error behind R1 was sized on a toy lattice, not on the benchmark: 2×2 periodic, N_φ = 16, 20 steps of the benchmark's τ from a Gaussian product state at the false vacuum. The probability that every site is below the barrier top after 20 steps is 0.240 exact, 0.184 at first order and 0.222 at second order and in the headline form. Its log ratio between 10 and 20 steps is 30% high at first order and 8% high at second order. On a 3×2 periodic lattice at N_φ = 8 it is 24% and 14% high (`circuits/ch08_scalar_bubble/README.md`, section 10).

**Family row at N_φ = 8** (ruling 2026-12-19, H. Lamm, after R4). The 8² family row moved from N_φ = 4 to N_φ = 8, 3 qubits per site and 12 steps (`n_phi_family`). Its eight field values are 0.96 apart against a site width of 0.53, 1.8 site widths, and the first oscillator gap on that grid is 8.6% low (`family_nphi8_*`, from `counts.json` and `independent_check.json`). The row has 192 field qubits and 30 workspace qubits, 222 LQ, inside the DOE 2028 range of 150 to 250. It is 474,840.88 T at c_T 618.3, and 476,320.98 T with the last centering layer (479,448.88 T at c_T 624.3 and 480,928.98 T at 7 T per Toffoli, the values on the day of the ruling). The QFT at three qubits has one controlled-T, so the circuit uses the 30 workspace qubits and has 1,536 Toffolis. The N_φ = 4 numbers stay as records under `superseded_family_8x8_nphi4_*` and are no longer a row of `resources.json`. The interim variant keeps `n_phi_small` = 4. The test is `test_family_row_ruling_2026_12_19_nphi8`.

### 4.8 Records of 2026-12-21 (referee cards R4-ch08-N02 to N06)

Five cards of the referee round of 2026-12-21 asked where a number comes from. Each was accepted as "keep, record the source in the model". No exported number moved on that date. The follow-up to card N02 moved the 2028 T-depth on 2026-12-22 (section 4.9). The audit files `factory.json` and `shot_audit.json` and the scratch file `ch8_heur` are not on disk. What the repository can derive again is stored beside a script, and the tags of the inputs point there.

- `tdepth/derive_tdepth.py` writes `tdepth/tdepth_results.json` (cards N02, N03, N04). It runs in about two seconds.
- `mixing/mixing_heuristic.py` writes `mixing/mixing_heuristic.json` (card N05).

The rule behind every T-depth input is `rotation_layer_depth` in the model. At most A rotations are synthesized at a time, one workspace qubit each, and a rotation takes its T gates in sequence. A step of N_rot rotations then has ceil(N_rot / A) rotation layers, and n steps have a T-depth of n ceil(N_rot / A) t_rot. The note of `t_depth_2033_first` states the same rule. The model takes no wall time from the derived depths. They are intermediates next to the inputs (`t_depth_step_structure`, `first_t_depth_step_structure`, `first_result_unborrowed_over_borrowed_step_structure`).

| card | quantity | in the model on 2026-12-21 | derived again | result |
|---|---|---|---|---|
| N02 | 2028 T-depth, 20 steps (the former `t_depth_2028` x 3.3 x 20/12) | 29,700 to 38,500, F* 23 to 30 | 28,779 to 30,929 with 30 and 29 rotations in flight, F* 29 to 31 | lower end agrees, upper end differs. The model takes the derived range since 2026-12-22 (section 4.9) |
| N03 | 2033 T-depth per application (`t_depth_2033`) | 7.2e5 to 2.87e6, F* 10.2 to 40.8 | 7.16e5 and 2.86e6 at A = 40 and 10, F* 10.3 to 41.0 | agrees, 0.6% and 0.2% |
| N04 | first-result T-depth (`t_depth_2033_first`) | 8.7e5 to 9.6e6 | 8.69e5 and 9.54e6 at A = 33 and 3 | agrees, 0.1% and 0.6% |
| N04 | first result without the borrowed bath ancillas | 11.5% longer | 11.4% longer | agrees with the "about 11%" the chapter printed until 2026-12-23 |
| N04 | label register (`label_register_first`) | 7 qubits | the 56 bins need 6 | no derivation on record |
| N05 | mixing band (`bath_mixing_sweeps`) | 3 to 20 sweeps | upper end 18.4 to 20.7, lower end 8 | upper end on record, lower end not |
| N06 | bath ancillas (`n_bath_anc_2033`) | 30 | none | tagged Assumed |

**N02, the 2028 T-depth.** Three derivations with 30 and 29 rotations in flight, the range the input's note names. The step structure (1,980 rotations per step, 66 and 69 layers) gives 28,779 and 30,087. The built circuit gives 28,823 and 29,847 by its rotation layers, the figure `counts.json` already held. The built circuit scheduled gate by gate on A synthesis slots, with a T gate and an AND one layer each, gives 29,731 and 30,929. The lower end of the input of that date, 29,700, lies inside 28,779 to 30,929. The upper end, 38,500, does not. That input's note calls it "the serial structural schedule". It is 90 rotation layers per step, which is 22 rotations in flight, and the built circuit reaches that depth only at 22 to 23 in flight. No record says why. The note's lower end is confirmed: ceil(1980/29) x 21.38 x 12 / 3.3 = 5,364 against 5.4e3. The then printed F* = 23 to 30 thus had a record only at its upper value. The derivations give 29 to 31. Both are above 10, so the wall time does not depend on the choice. The stored file keeps the comparison under `y2028.former_input`.

**N03, the 2033 T-depth.** No 2033 circuit is built, so this is the step structure alone: 10,440 rotations per step, 261 layers at A = 40 and 1,044 at A = 10, 100 steps, 27.43 T per rotation. The exact gates are not scheduled. They hold 2.5% of the T count of a step. F* = A (1 + exact T over rotation T) whenever A divides the rotations of a step, so F* is 10 or more at A = 10 by construction.

**N04, the first result.** The same rule at A = 33 and A = 3. The model's formula for the first result without the borrowed bath ancillas (each evolution takes the larger of its T supply time and its depth times the reaction time) gives 0.1148 yr at the derived depth and 0.1149 yr at the input, against 0.1030 yr with the ancillas. The 7-qubit label came from `shot_audit.json`. The chapter's label holds 56 (k_z, k_y) bins, which need 6 qubits (`first_label_bits_for_bins`). The model keeps 7, and with it the 2^7 label-controlled packets of `label_packets_t`.

**N05, the mixing band.** The note the model kept is redone as arithmetic. tau = xi^z = 4.0 to 4.5 sweeps at xi = 2 sites and z = 2 to 2.17. The value 2.17 is the two-dimensional Ising exponent for single-spin-flip dynamics, 2.1665(12) (arXiv:cond-mat/9601059). A cold start to 1% is ln(100) tau = 18.4 to 20.7 sweeps, which holds the upper end of the band. A warm start at 2 to 3 tau is 8.0 to 13.5 sweeps. The note quotes 3 to 14 and, for the cold start, 7 to 21. Both lower ends correspond to tau = 1.5 sweeps, and no record gives that value. The lower end of the band, 3, thus has no derivation on record. The band was set at a m_φ = 0.5. It was not redone when the nucleation circuits moved to a m_φ = 1 on 2026-11-20, where the correlation length is one site.

**N06, the bath ancillas.** `n_bath_anc_2033` is now tagged Assumed. The sampler the model's bath estimate cites (arXiv:2311.09207, Thm. L_cost) gives its resettable ancillas as O~(1), polylogarithmic in t, β, ‖H‖, n, 1/ε and |A|, on top of those of the jump block-encoding and the Hamiltonian simulation. It gives no number, and the model builds no register for the dissipator. The 30 is the chapter's allocation.

### 4.9 Ruling of 2026-12-22: the 2028 T-depth takes the derived range (card R4-ch08-N02-F)

The follow-up card to N02 was accepted with option (a), "Print the re-derived range". It reverses the ruling of 2026-12-19 (R3 in section 4.7) and the record ruling of 2026-12-21 (section 4.8), which kept the factory-analysis input.

- **Input.** `t_depth_2028` = (28779.06, 30929.25), the `y2028.derived_band` of `tdepth/tdepth_results.json` stored to two decimals. The lower end is the step structure with 30 rotations in flight, 20 x 66 rotation layers x 21.80 T per rotation. The upper end is the built circuit with its exact gates on 29 synthesis slots.
- **Stored form.** The input is now the T-depth of the unreduced 20-step shot itself, so `t_depth_2028_ref_steps` = 20 and the model no longer multiplies the input by the 3.3 of `ct_reduction_banked`. It still scales it by `n_trot_2028` / `t_depth_2028_ref_steps`, which is 1. The old input was (5.4e3, 7.0e3) per 12-step shot at the 3.3× reduction, scaled by 3.3 x 20/12.
- **Record.** `tdepth/derive_tdepth.py` keeps the old input as `FORMER_INPUT_2028` and stores the comparison with it under `y2028.former_input`. The derivation does not read the model input, so the derived range is the same file entry as on 2026-12-21.

| quantity | key | until 2026-12-22 | now |
|---|---|---|---|
| 2028 T-depth per shot | `t_depth_per_shot`, `t_depth_scaled` | 29,700 to 38,500 | 28,779 to 30,929 |
| F* = N_T / D_T | `f_star` | 23.3 to 30.2, printed 23-30 | 29.0 to 31.2, printed 29-31 |
| depth bound on the campaign | `floor_wall_s` | 7,951 to 10,307 s | 7,705 to 8,280 s |
| reaction depth per shot | `reaction_depth_per_shot` | 29,940 to 38,740 | 29,019 to 31,169 |
| reaction depth of the 10-step shot | `reaction_depth_early` | 14,970 to 19,370 | 14,510 to 15,585 |
| N_T / D_R | `f_star_reaction` | 23.1 to 29.9 | 28.8 to 30.9 |

The register (174), the T count (8.965e5), the shots and the 6.7 h wall time do not move. F* stays above 10, so the T supply sets each shot. The Ch. 8 record of the QAC benchmarks reads the upper end of `reaction_depth_per_shot`, 38,740 before and 31,169 now. `circuits/ch08_scalar_bubble/counts.json` and `independent_check.json` store a copy of `t_depth_scaled` and must be regenerated after this change.

## 5. What the paper prints

The chapter's numbers come from `PUBLISHED` (lines 2215-2228), the box values the model is checked against within a 5% tolerance, and from `INSTANCE_ROWS` (lines 2231-2259), which writes `resources.json`. The tests check the model against `PUBLISHED`; the model never reads it (`test_model_does_not_read_published`).

**`resources.json` rows for chapter 8** (current values):

| era | label | LQ | T | conditional | reconciled |
|---|---|---|---|---|---|
| 2028 | scalar bubble 6² | 174 | 896491.6611215536 | false | true |
| 2028 | family 8², N_φ=8 | 222 | 474840.8794845013 | false | false |
| 2028 | family 8², N_φ=16 | 286 | 958519.2130768509 | false | false |
| 2033 | wall scattering 15×8 | 1000 | 985460273.279399 to 13195998892.419205 | true | true |

Table 1.1 of the paper prints the two headline rows as "174 LQ, ≳9×10⁵ T" (2028) and "1000 LQ, ≳10¹⁰ T" (2033). The check of Table 1.1 against `resources.json` is `paper_tools/test_table.py`; it needs the paper source and runs through `sync_paper.sh`. It checks the ≳ relation and the value for (8, "2028"); it does not check the conditional mark.

**Box values and the tests that pin them**

| printed | model value | test |
|---|---|---|
| 2028 LQ 174 | `lq` 174 | `test_2028_register_is_a_component_sum`, `test_2028_box_row_closes`, `test_instance_rows` |
| 2028 per-shot T 9e5 (c_T derived, no reduction; 20 steps) | 8.965e5; c_T 1245.1 | `test_2028_banked_factor_is_assumed_and_carried_exactly`, `test_2028_raw_t_is_the_derived_product`, `test_ct_is_priced_by_rtol_per_instance` |
| 2028 T-depth 2.9e4-3.1e4, F* 29-31 | `t_depth_scaled` 28,779-30,929, `f_star` 29.0-31.2 (card R4-ch08-N02-F, 2026-12-22) | `test_2028_depth_exports` |
| 2028 ε_l ≲ 1e-7, faults outnumber decays twelvefold | 1.12e-7; `faults_over_decays` 12.0 | `test_epsilon_l_follows_r3`, `test_repo_check_2026_12_28_printed_numbers_have_a_record` |
| 2028 shots 1.8e4 at each of 10 and 20 steps | `slope_shots` at r = 1/2, δ₂ = 8.33e-3; 3.6e4 total | `test_2028_slope_two_times` |
| 2028 wall 6.7 h | 400.1 min | `test_2028_slope_two_times` |
| 8² rows 222 and 286 LQ. Their T counts, 4.7e5 (N_φ = 8) and 9.6e5, unreduced, are plotted in Fig. resource_landscape and not printed in the chapter | as in the table above | `test_2028_family_rows` |
| 2033 LQ 1000 | 960 + 40 | `test_2033_register_is_a_component_sum` |
| 2033 deepest circuit ≳9.9e8 T at depth 33 | 9.855e8; m_max 33 | `test_2033_t_is_the_derived_product`, `test_2033_m_max_is_the_fixed_point` |
| 2033 base circuit 3.0e7 T; c_T ≈ 2.4e3 | t_A 2.984e7; 2448.4 (1554.7 + 893.8) | `test_2033_t_is_the_derived_product`, `test_ct_is_priced_by_rtol_per_instance` |
| 2033 T-depth 0.72-2.9e6, F* 10-41 | 10.2-40.8 | `test_2033_depth_exports` |
| 2033 ε_l ≲ 1e-10 | 1.01e-10 | `test_epsilon_l_follows_r3` |
| flag contrast p₀ = 0.66 | 0.6584 | `test_b2_flag_contrast_and_c_prime` |
| Δn shots: 2.6e3 queries at depth 31 (first result); 5.4e4 over 7 bins at depth 33 (campaign) | 2.616e3; 5.437e4 | `test_2033_first_result_tier`, `test_2033_mlae_schedule` |
| nucleation 3e4 shots at each of two times; decrement 2.5e-3 at 10/m_φ from a critical bubble on the periodic 12×10 lattice with λ ≈ 0.085 m_φ; ×2 at the second point | 2.963e4 at 33 and 100 steps; `bubble_decrement` 2.49e-3; 23.8 d | `test_2033_wall_time_and_campaign`, `test_critical_bubble_point` |
| wall times: first result ≳38 d; campaign ≳0.84 yr; scan + first result ≳0.36 yr | 37.6 d; 0.840, 0.17 of the five-year window; 0.364 yr | `test_2033_first_result_tier`, `test_2033_wall_time_and_campaign` |
| any ramp r > 0.015 forces a shallower schedule | 0.015 | `test_2033_m_max_is_the_fixed_point` |
| bath sweep ≳1.3e8 T; mixing 3-20 sweeps: first result ≳2.3-15 yr, scan ≳7.7-50 yr | 1.317e8; `bath_mixing_sensitivity` | `test_b5_filtered_bath_estimate`, `test_bath_mixing_band_is_words_only` |
| ε_l ≲ 1e-12 per location with idles | 1.00e-12 | `test_g4_fault_bias_model` |

**Model records the chapter does not print** (moved out of the table above on 2026-12-28)

| record | model value | test |
|---|---|---|
| interim 4² variant, dropped from the chapter on 2026-10-08: then printed ~115 LQ, ~1.4e5 T raw, 4.4e4 / 1.1e5 with the reduction | 113; 1.449e5; 4.391e4 / 1.114e5 | `test_interim_variant` |
| fermion arm at N_φ = 16 on 6²: 288 qubits, c_T ~2.0e3, 8.4e5 raw, ~2.6e5 with the reduction | 288; 1955; 8.446e5; 2.559e5 | `test_2028_fermion_arm_numbers_are_facts` |
| superseded 8², N_φ = 4 family record: 158 LQ / 1.9e5 T | 158; 1.944e5 | `test_2028_family_rows` |
| Δn campaign circuits at depth 33: 1.6e3 | 1.648e3 | `test_2033_mlae_schedule` |
| nucleation shot with the Gibbs preparation at 3-20 sweeps: 0.4-2.7e9 T | `bath_mixing_sensitivity` | `test_bath_mixing_band_is_words_only` |
| ε_l ≲ 7e-11 per T to keep the fault bias below the per-bin error | 6.84e-11 | `test_g4_fault_bias_model` |

`test_referee_text_hooks` and parts of the tests above also check that the quoted strings appear in the chapter text. Those checks run only with the paper source present.

## 6. Circuit status

From `docs/CIRCUIT_STATUS.md` (Ch. 8: COMPILED 20, SCALING 0, CONJECTURE 0, UNSOURCED 5).

- **COMPILED, 2028 (5):** `scalar_onsite_polynomial`, `scalar_gradient_links` and `scalar_kinetic_pi2_zz`, all three term-level counts from arXiv:2407.13819 and arXiv:2210.07985, plus `scalar_qft_controlled_phase` and `scalar_qft_exact`, both derived here.
- **COMPILED, 2033 (15):** the same five scalar terms; the five fermion terms derived here (`fermion_wilson_hopping`, `fermion_mass_wilson_onsite`, `fermion_yukawa_phi_bilinear`, `fermion_yukawa_phase_frame`, `fermion_hopping_basis_change`); `vacuum_prep_scalar_product`; `vacuum_prep_slater_ky` (arXiv:1711.05395); `vacuum_prep_fft_transverse` (arXiv:1902.10673); `packet_prep`; and `mlae_reflections`.
- **UNSOURCED, priced at 0 T (5):**
  - 2028: `adiabatic_state_prep` and `basin_projector_and_readout`.
  - 2033: `vacuum_prep_dressing` (the interacting ramp of the Δn preparation), plus `lindblad_dissipator_step` and `gibbs_state_prep`. The last two belong to the nucleation circuits only.
- No primitive is SCALING or CONJECTURE.

"Compiled" here means a gate-level count, of rotations and exact T, of the Trotterized Hamiltonian and the free preparation. For the 2033 primitives it does not mean a full compiled circuit has been verified. The scalar Trotter circuit of the 2028 benchmark and of both 8² family rows exists as an explicit, checked circuit in `circuits/ch08_scalar_bubble` (section 4.7).

## 7. Open items and limitations

Taken from `docs/OPEN_ITEMS.md` and the chapter's algorithm-development gap. None of them changes a printed number.

- **Unpriced preparation makes the 2033 numbers lower bounds.** The free part of the Δn preparation is priced (4.6e5 T per application). The interacting dressing ramp is not, and any ramp lowers the MLAE depth: r = 0.2 gives depth 27 and 0.075 yr per campaign point, and r = 1 gives depth 15 and 0.224 yr (`prep_sensitivity`). A static wall needs a degenerate well or a pinning term.
- **The 2028 count is a lower bound.** It carries no c_T reduction since 2026-11-18. It omits the ramp preparation and the basin projector.
- **The 2028 run is scalar only.** N_φ = 4 cannot resolve the biased well. At N_φ = 16 the fermion arm needs 288 system qubits on 6², above the 2028 register reference, at c_T ≈ 2.0e3. It waits for 2033.
- **The flag contrast depends on a fermion mass the chapter does not fix.** p₀ = 0.66 at a m_f = 0.5 (taken equal to a m_φ) and 0.57-0.77 for a m_f = 0.25-1. On the wall background p₀ = 0.60-0.65, so the query factor 2.3 is a lower bound and can reach 2.75.
- **Δn is flavor-resolved by necessity.** An exact symmetry (charge conjugation with the flavor and spinor swap, `c_prime_residual` = 0) makes the flavor-summed asymmetry vanish identically.
- **The bath is estimated, not priced.** One unit of Lindblad time is about 5.5e5 T (`filtered_jump_t`). One application of each of the 240 scalar jumps is 1.3e8 T, five nucleation circuits, and 7.4 such sweeps fit in 10⁹. A dynamic-exponent heuristic puts the sweeps needed to mix at 3-20 (`bath_mixing_sweeps`, printed as words); at any value in the band the preparation dominates the nucleation shot (section 4.6). The dissipator rate during evolution is open. The Gibbs preparation and the basin projector are carried at 0 T.
- **S_int comes from the free-fermion comparator on the chapter's own 15-site axis.** `sint/scatter15.py` (2026-11-09, referee SR-ch8-1) reruns the comparator on the 15 x 8 geometry and reads it at t_max = 10/m_phi, the end of the priced evolution: S_int = 1.6e-2 at T_c (1.7e-2 at 0.9 T_c; 0.6-1.6e-2 over readout times 5-10/m_phi, `s_int_readout_band`; 0.8-1.9e-2 over wall amplitudes 0.3-1 and widths 1-2 a at t_max). The 800-site chain of `sint/scatter.py` (2026-10-12, after the Bloch-sign fix) gives 2.14e-2 (`s_int_long_chain`; 1.9-2.7e-2 over profiles and temperatures, `s_int_band`) and per-bin |A_R| up to 0.056 with sign changes; the 15-site axis never reaches it. Both are a static prescribed tanh wall in the free theory; the interacting, plasma-dressed wall is what the calculation determines. The first-result Δn wall scales as S_int⁻². The 1+1D estimate 10⁻³ is kept as a record (`dn_estimate_1p1d_record`).
- **The Δn readout rests on an adopted prior.** The single-depth schedule (estimator constant 1) uses the adopted prior |p₀A_R| < 0.048, and no bound is derived from the chapter's inputs; the comparator's largest bin gives p₀A_R = 0.037, headroom 1.3. Without the prior, Suzuki's LIS schedule costs 1.46 times the queries.
- **Fault bias.** At the 0.1-fault budget the deepest circuit has p_f = 0.095, which can shift A_R by up to 4.4e-3, above the per-bin 3×10⁻³. The bias is below the first-result error (7e-3) but above the campaign's per-bin 3e-3; keeping it below the per-bin target needs ε_l ≲ 7e-11 per T, or ≲ 7e-13 per location once 9.9e10 idle qubit-cycles are counted. A null circuit (the flavor-R antiparticle branch, a = ½ exactly) quadruples the first-result Δn queries: 0.119 yr for the first result, 0.347 yr with the scan. The fault budget counts T gates only; idle, Clifford and measurement faults are outside it.
- **Physics of the schedule.**
  - The 2028 slope now uses 1.0 and 2.0/m_φ (ruling 2026-10-11), both in the chapter's exponential window; the expected decrement there (5e-3 at 1.2/m_φ, from the r23 count) is still the chapter author's to confirm.
  - The decrement 2.5e-3 rests on the stated assumption λ = 0.0853 m_φ for the critical bubble on the periodic 12×10 lattice at a m_φ = 1 (`bubble_saddle`), a tree-level saddle of the bare lattice energy. The second point's factor 2 is assumed. The rate is that of a coarse lattice model (correlation length one site); no continuum limit is taken.
  - The campaign uses the 7 incident momentum bins the 15-site axis resolves (SR-ch8-1; ruling 3b set 8, which counted k_z = 0). The nucleation scan is over temperature alone (10 points at one Δθ_C; author ruling 2026-11-12, card RF3-ch8-M3), 0.33 yr for the scan alone against 3.3 yr for the earlier 100-point scan; if the Gibbs preparation were priced at the mixing band, the nucleation scan (7.7-50 yr), not the Δn arm, would set the campaign.
- **First-result workspace.** The first-result walls assume the 30 bath ancillas serve as rotation workspace during the closed Δn circuits. Without them, F* is 3.1 and the first result takes 0.115 yr, 11% longer.
- **Sources still owed after the records of 2026-12-21 (section 4.8).** The 2028 T-depth is no longer among them: since 2026-12-22 it is the derived range (section 4.9). The lower end of the mixing band (3 sweeps) has none. The 7-qubit label register has none, and the 56 bins need 6. The 30 bath ancillas are an allocation, not a count. The mixing band was not redone for the nucleation lattice at a m_φ = 1.
- **Boundaries.** c_T counts 2 links per site, as for periodic boundaries. The 15×8 cylinder is open along z and has 8 of 240 links fewer, so the 2033 count is slightly conservative (~1% of c_T).
- **Not estimated:** the tensor-network cost of the classical comparator for the 2+1D quantum scalar.

## 8. Conventions used

This chapter follows the conventions shared by every model, described in the top-level `README.md` and implemented in `estimates/common.py`.

- **R-TOL.** Each circuit's synthesized rotations share a total error of 10⁻². The per-rotation tolerance is √(10⁻²/N_rot), priced at 1.15 log₂(1/ε) + 9.2 T.
- **Toffoli** = 4 T per AND with measured uncompute (ruling 2026-12-20); the 2033 S_0 reflection stays at 7 T.
- **Logical qubits** count the algorithmic register only, not the magic-state factories.
- **Fault budget:** 0.1 expected faults per circuit, counted on T gates.
- **Wall-time model:** one machine, serial, 1 µs per T plus 0.1 ms per circuit, backed by about ten factories. F* = N_T/D_T ≥ 10 is the check that the baseline can be fed.
