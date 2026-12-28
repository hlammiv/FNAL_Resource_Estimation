# Chapter 9: chiral lattice fermions for real-time gauge dynamics

**Since the CH91121 redraft (2026-11-21)** the chapter's instances are the anomaly-inflow benchmark on the 4 x 16
Wilson slab (2028, `inflow_2028/`) and the gauged 3-4-5-0 ladder at 48 x 4 (2033, conditional, `ladder_2033/`), with
the survey of alternatives in `alternatives_edge250/`. The 3+1D register counts and the sizes of the classical
mirror study are in `registers_3p1d/` (referee round of 2026-12-21, which also added `inflow_2028/v10_level_spacing.py`,
`ladder_2033/shots_omega.py`, `ladder_2033/ed_state_count.py` and `alternatives_edge250/count_chain.py`, each with a
stored output, and `CH09_RECORD_CHECKS` in the model). Since the follow-up of 2026-12-22 (cards R4-ch09-N02-F and
R4-ch09-N05-F) the model takes two of these script values: the clock chain is 79-115 LQ and 8.4e3-2.8e4 T per sweep
(was 113-147 LQ and about 1e6 T), and the ramp time times the level spacing is 1.95 (was 1.6, the 16-sweep product).
No benchmark row moves. The rest of this file documents the retired instances, which
the model keeps as records (`instance_2028 = "domain_wall"`, `instance_2033 = "su2_higgs"`, `PUBLISHED_RECORD`).
Since the ruling of 2026-12-20 the two headline instances count every Toffoli at 4 T, a temporary AND into a counted
ancilla erased by measurement (`headline_toffoli_convention = "and"`), and the 2028 walls add one measurement layer
per adder layer (`meas_layer_s`): 7.4e4 / 8.4e4 T, shot 75-111 ms at 2028, 7.7e8 T at 2033. The records below keep
7 T per Toffoli (`toffoli_convention = "textbook"`) and their own numbers.
Since card MD1223-08-N (2026-12-23) the 2033 target has a T-depth from a layer schedule on its 833-LQ register
(`ladder_depth`, record `ladder_2033/layer_schedule.py`): D_T = 0.76-0.99e8, F* = 7.8-10, shot 17-25 min, first result
11-16 h, campaign 22-32 d (was 8.5 h and 16.9 d as serial T-counts). Nothing is compiled.

Model: `estimates/ch09_chiral_gauge.py`. Tests: `estimates/tests/test_ch09_chiral_gauge.py` (the headline instances) and `estimates/tests/test_ch09_records.py` (the retired instances documented below). Chapter text: `applications/app06_chiral_gauge.tex` in the paper source (not in this repository).

The numbers of sections 1 to 7 are those of the retired instances, evaluated by the current model with `instance_2028 = "domain_wall"` and `instance_2033 = "su2_higgs"`. The headline instances are named where they appear. Every number comes from `python -m estimates --chapter ch09`, `resources.json`, `model(Assumptions(), era)` or a direct call of one of the model's functions (named where used). Where a number is pinned by a test, the test is named.

## 1. What is estimated

The retired chapter had three instances (2028, the 2033 method test, and the 2033 rate instance in pure SU(2) on 4^3 with 2T at beta_L = 3: `sph_rate_point`, `SPH3D_CLASSICAL`, classical inputs in `sph3d/`) and no co-design row (`model(a, era)` raises for any era other than `2028` and `2033`).

**2028 record (retired 2026-11-21): 1+1D domain-wall fermions with a Z3 gauge field.** One Dirac flavor, three colors, L = 8 sites, fifth-direction extent L5 = 4, gauge group Z3 inside SU(3) at 2 qubits per link. The state is prepared by an adiabatic ramp of 20 Trotter steps, and one probe step follows. The observable is the chiral condensate ⟨ψ̄ψ⟩ and its residual-mass scaling in L5, compared with a classical Z3 domain-wall calculation at the same L5. The benchmark exercises the register layout and the fifth-direction hopping. It does not exercise the overlap sign function, non-Abelian digitization, the Higgs sector or thermal-state preparation. The first result is L5 = 4 at 30%; the campaign is L5 = 2, 3, 4 at 10%.

**2033 record (retired 2026-11-21): SU(2)-Higgs with overlap fermions on a 3^3 spatial lattice.** SU(2) is digitized to the binary octahedral group 2O (48 elements, 6 qubits per link). One Dirac flavor of overlap fermions (an SU(2) doublet), two gauge-singlet Dirac fields χ_b (the mass partners the projected Yukawa needs, since three SU(2) doublets contain no singlet), a Higgs field Φ = ρU with the radial mode on N_ρ = 16 levels, and a Ginsparg-Wilson-projected Yukawa ψ̄Φχ + h.c. The singlets hop on the free Wilson kernel H_W[1] inside the same block encoding (a species qubit gates the link read), so the single-particle modes are Q = 432 (216 doublet + 216 singlet; `fermion_content_2033`, 2026-11-06). The Hamiltonian is ψ†h_ov[U]ψ with h_ov = γ⁰ + sgn(H_W[U]); the sign function is a quantum-signal-processing (QSP) polynomial of the single-particle Wilson kernel, lifted to Fock space by the construction of arXiv:2607.28524. A thermal state at T a = 0.5 is prepared by a quantum-singular-value-transformation (QSVT) filter on a reference state and evolved to t = 10a. The observable is a method test: the early-time growth of the full ⟨(ΔN_CS)²⟩ (background included) at t = 5a and 10a at one temperature to 30%, compared with the free-field value and with classical real-time simulation. The campaign adds the condensate at 4-8 temperatures to 10%. No sphaleron rate is claimed at 3^3.

Headlines (`resources.json`): 2028, 202 logical qubits (LQ) and 7.45e4-8.43e4 T per shot; 2033, 833 logical qubits and 7.690e8 T per shot. The records: 250 LQ and 2.690e5-2.885e5 T, and 1235 LQ and 4.356e10 T.

## 2. How to run

From the repository root (Python 3 with `numpy`; see `requirements.txt`):

```
python -m estimates --chapter ch09                    # assumptions, resources.json rows, exports per era
python -m estimates --chapter ch09 --intermediates    # also every intermediate the model records
python -m pytest estimates/tests/test_ch09_chiral_gauge.py -q
python applications/ch09_chiral_gauge/dump_assumptions.py   # the table in section 3
```

`--chapter ch09` recomputes the model and writes nothing. It prints:

- the 286 assumption fields with value, provenance and source;
- the two rows this chapter writes to `resources.json`;
- for each era, the headline against the printed box, shots, wall time, ε_l, and the depth and factory exports;
- the primitive breakdown (count × T each = T total, with its circuit status);
- the model's own notes.

The 2033 model computes free-field backgrounds with `numpy` and takes a few seconds.

The two test files have 136 tests: 127 pass and 9 skip here, because the 9 read the chapter's `.tex` from `../applications/` (the repository's parent directory, `conftest.PAPER_ROOT`). With the paper source there, all 136 pass. `estimates/tests/test_rhop.py` (26 tests) also concerns this chapter: it pins the Z3 spatial-hop rule `groups.rhop_link` priced in the 2028 step and checks that the Hamming-weight-phasing helpers of this module agree with `common.py` for k = 1-256. `test_fermion_primitives.py` covers `groups.hop_link_cost`, which this chapter uses only in a consistency check of the Z3 hop (lines 2209-2211) and in the second-quantized comparison of section 4.3.

## 3. Assumptions

The table is printed by `dump_assumptions.py` from `Assumptions()` (lines 1303-2059 of the model). Name, value and provenance are the code's. Sources and notes are quoted from the code, whitespace collapsed, notes cut at 150 characters (the full text is in the model). Notes use the code's own labels for report-wide conventions (R-TOL for the synthesis tolerance, R3 for the fault budget, R5 for 7 T per Toffoli, and so on); the conventions themselves are summarized in the top-level README.

Rows are grouped by instance and by role. Since 2026-12-28 the fields of the two headline instances (`instance_*`, `inflow_*`, `ladder_*` and the three conventions only they read) have their own groups, all inputs, and the groups of the retired instances are titled records: their printed figures are what the chapter printed until the CH91121 redraft (2026-11-21). *Inputs* are the fields the code does not mark otherwise. Most feed the headline; perturbing each by 20% shows that some feed only the comparisons and sensitivities of section 4.4. These are: the two envelopes, the 1+1D overlap comparison (`kappa_1p1d_*`, `delta_1p1d_a`, `sgn_T_1p1d_*`, `n_sgn_gs_prep`), the worst-case Trotter bound (`casimir_max_2O`, `hop_n_spin`), the Chern-Simons readout and unit checks (`ncs_e_max`, `ncs_b_max`, `tc_ew_gev`, `mr_rate_*`), the thermal-route alternatives (`haar_*`, `gibbs_*`), and `m0_wilson`, `L5_backup`, `kappa_physical`, `dt_empirical_fm`, `shots_2033`, `campaign_yr`, `lever_eps_obs`, `fpaa_reflection_ancilla`, `lcu_strings_per_bilinear`, `hop_mcx`. *Printed figures* are fields named `*_stated`: numbers the chapter prints, which the tests compare with the model's own value (their notes give the printed text and the model value it rounds). *Comparison records* are fields whose source or note carries the code's record marker: inputs of alternative constructions the model evaluates so that their costs can be compared. Perturbing each of them leaves every headline (qubits, T, shots, wall, ε_l) unchanged.

286 fields: Cited 37, Assumed 88, Stated-not-derived 161.

#### Shared by both instances: inputs (9)

| name | value | provenance | source | note |
|---|---|---|---|---|
| `eps_syn` | 0.01 | Cited | TRACKED_CHANGES.md R-TOL (H. Lamm, 2026-09-29) | app06:108 'the total synthesis error per shot is 1e-2, and the tolerance is set from the circuit's rotation count' |
| `rot_synthesis` | rus | Cited | bocharovRoettelerSvore2015,campbell2017 | app06:108 'from the fit, 1.15 log2(1/eps) + 9.2' (repeat-until-success, randomized); the chapter's rotations other than the R-HOP hop |
| `toffoli_convention` | textbook | Cited | main-overview:47 (ruling R5, H. Lamm 2026-09-28) | 'it uses 7 T per Toffoli throughout'; app06:99 'with every Toffoli priced at 7 T'; was the 4-T measurement-assisted Toffoli of arXiv:1709.06648 |
| `t_gate_s` | 1e-06 | Assumed | - | app06 boxes 'at 1 us/T-gate' |
| `shot_overhead_s` | 1e-04 | Assumed | - | per-shot overhead ~0.1 ms (register initialization, final readout, decode), report rule as Chs. 8 and 10; moves no printed number here |
| `faults_per_shot` | 0.1 | Assumed | - | ruling R3 (TRACKED_CHANGES.md 2026-09-28): eps_l = 0.1 expected faults per shot, report-wide; app06:103 'at 0.1 expected faults per shot' |
| `sigma2_condensate` | 10 | Stated-not-derived | app06 shot-count paragraph | 'sigma^2 ~ 10 for the average over the 27 sites of the 2033 lattice' |
| `eps_obs` | 0.1 | Assumed | - | app06 'at eps=0.1'; box: '10% statistical' |
| `eps_first` | 0.3 | Assumed | - | ruling R1 (H. Lamm 2026-10-02): the minimal first result at 30% statistical error ('for some of this physics even 30% statistical error would be inter ... |

#### Shared by both instances: comparison records (2)

| name | value | provenance | source | note |
|---|---|---|---|---|
| `t_per_rot` | 30 | Cited | bocharovRoettelerSvore2015,campbell2017 | RETIRED (R-TOL 2026-09-29): app06:108 was '~30 T-gates per rotation (~25 from the fit, rounded up)' at eps_gs ~ 1e-4; record only |
| `eps_rot` | 1e-04 | Assumed | - | RETIRED (R-TOL 2026-09-29): app06:108 was 'eps_gs ~ 1e-4'; record only |

#### Shared by the 2028 benchmark and the 2033 target only: inputs (3)

| name | value | provenance | source | note |
|---|---|---|---|---|
| `phasing_chunk` | 32 | Stated-not-derived | app06: Per-system resource scaling | 'Hamming-weight phasing ... in groups of at most 32' (k - w(k) = 31 ancilla per group) |
| `headline_toffoli_convention` | and | Cited | arxiv_1709_06648; ruling H. Lamm 2026-12-20 (R1) | the headline instances (inflow, ladder): every Toffoli is a temporary AND into a fresh, counted ancilla (HWP carries, the six-fermion ladder, the gaug ... |
| `meas_layer_s` | 1e-05 | Assumed | arxiv_1905_09749; ruling H. Lamm 2026-12-20 | one reaction time per layer of mid-circuit measurements with Clifford feed-forward on the longest path; independent measurements in one layer count on ... |

#### 2028 benchmark (4 x 16 Wilson slab, anomaly inflow): inputs (23)

| name | value | provenance | source | note |
|---|---|---|---|---|
| `instance_2028` | inflow | Assumed | - | CH91120-B rev 2 (H. Lamm, 2026-11-20): the 2028 benchmark is the slab anomaly-inflow test; 'domain_wall' returns the retired 1+1D Z3 record |
| `inflow_L` | 16 | Stated-not-derived | app06: 2028 benchmark Setup | 'antiperiodic ring of 16 sites' |
| `inflow_W` | 4 | Stated-not-derived | app06: 2028 benchmark Setup | '4 open rows' |
| `inflow_spinor` | 2 | Stated-not-derived | app06: Per-system resource scaling | 'The slab has n_c = 2 spinor components' |
| `inflow_M` | 1.0 | Stated-not-derived | app06: eq. (Hslab) | 'M = r = 1' (arxiv_2312_04012 eq. (e1)) |
| `inflow_r` | 1.0 | Stated-not-derived | app06: eq. (Hslab) | 'M = r = 1' |
| `inflow_M_trivial` | -1.0 | Stated-not-derived | app06: Concrete instantiations | 'With a trivial bulk, M = -1' |
| `inflow_field_rows` | (0, 1) | Stated-not-derived | app06: 2028 benchmark Setup | 'classical holonomy on rows 0--1' |
| `inflow_ramp_shape` | sin2 | Stated-not-derived | app06: workflow | 'ramp theta to one flux quantum with a sin^2 profile' |
| `inflow_n_sweeps` | 20 | Stated-not-derived | app06: workflow; verifyS/SUMMARY.md 'RECOMMENDED INSTANCE: 20 sweeps (not 16)' | 'over 20 Trotter sweeps of step Delta t = 0.25' |
| `inflow_dt` | 0.25 | Stated-not-derived | app06: workflow | 'step Delta t = 0.25 in lattice units' |
| `inflow_alternate` | True | Stated-not-derived | app06: Algorithm choice (e) | 'alternates the order of its five layers of commuting terms, which makes the sweeps second order' |
| `inflow_merged_boundary` | True | Assumed | - | verifyS v6_count.py R1: the identical layers at the sweep boundaries (yo.yo and on.on, neither depends on theta) are applied once at twice the angle, ... |
| `inflow_givens_rotations` | 2 | Stated-not-derived | verifyS v4.out sec. 4 | a real Givens rotation is 2 equal-angle Pauli rotations (256 Givens, 512 rotations) |
| `inflow_frame_t` | 4 | Cited | estimates/ch08_baryogenesis.py frame rule; verifyS v4.out sec. 2 | frame changes: a pi/4 Givens (2 T) per site in and out per direction, 4 T per site per direction, 512 T per sweep on 64 sites |
| `inflow_prep_rot_per_chain` | 16 | Stated-not-derived | verifyS v6_count.py prep() | 4 pi/8 twiddles of the 16-point stage + 12 antiperiodic phases pi x / 16, on 2 W chains |
| `inflow_prep_t_per_chain` | 72 | Stated-not-derived | verifyS v6_count.py prep() | 32 F_2 x 2 T + exact twiddles (6) + the exact antiperiodic phases x = 4, 8, 12 (2) |
| `inflow_groups_per_slot` | 2 | Assumed | - | verifyS v6.out D: two phasing groups of one layer at a time (62 adder ancilla) with 12 RUS ancilla; 202 LQ |
| `inflow_rus_parallel` | 12 | Assumed | - | verifyS v6.out D: 12 repeat-until-success rotations in flight |
| `inflow_eps_first` | 0.3 | Stated-not-derived | app06: 2028 benchmark Target observable | 'to 30% in the first result' |
| `inflow_eps_campaign` | 0.1 | Stated-not-derived | app06: 2028 benchmark Target observable | '10% in the campaign' |
| `inflow_common_flux` | 0.2 | Stated-not-derived | app06: Concrete instantiations | 'in a common field theta = 2 pi / 5' (a fifth of a flux quantum) |
| `inflow_campaign_charges` | (3, 4, 5) | Stated-not-derived | app06: Concrete instantiations | 'species of charge 3 and 4 and a species of charge 5 and opposite chirality' |

#### 2033 target (gauged 3-4-5-0 ladder at 48 x 4): inputs (28)

| name | value | provenance | source | note |
|---|---|---|---|---|
| `instance_2033` | ladder | Assumed | - | CH91120-B rev 2: the 2033 target is the gauged 3-4-5-0 ladder, conditional on the mirror gap; 'su2_higgs' returns the retired 3^3 SU(2)-Higgs record |
| `ladder_Lx` | 48 | Stated-not-derived | app06: 2033 target Setup | '48 x 4 sites' |
| `ladder_Ly` | 4 | Stated-not-derived | app06: 2033 target Setup | 'four-leg ladder' |
| `ladder_charges` | (3, 4, 5, 0) | Stated-not-derived | app06: Specific background | 'four spinless fermion flavors of charge 3, 4, 5 and 0' (NEWREF arXiv:2202.12355) |
| `ladder_t1` | 1.0 | Cited | arxiv_2610_42103 | nearest-neighbour amplitude t1 e^{i pi/4} (units of t1) |
| `ladder_t2` | 0.5 | Cited | arxiv_2610_42103 | 'the diagonal one +-t1/2' |
| `ladder_velocity` | 2.0 | Stated-not-derived | target2033/SUMMARY.md 'edge velocity v = 2.00 t1' | free_spec.out gives 1.94 from the level spacing at 64 x 4; the count uses 2 |
| `ladder_holonomy_qubits` | 8 | Stated-not-derived | app06: Per-system resource scaling | 'a Z_256 holonomy on N_theta = 8 qubits' |
| `ladder_g` | 5.5 | Stated-not-derived | app06: workflow | 'ramps g from zero to about 5.5' |
| `ladder_kick_units` | 2 | Stated-not-derived | app06: workflow | 'Each shot shifts E_w by two units' |
| `ladder_periods` | 1.5 | Stated-not-derived | app06: workflow | 'evolves for up to 1.5 periods' |
| `ladder_evolution_time` | 47.5 | Stated-not-derived | target2033/count_final.py | 1.5 periods of the chiral-count mode at e^2 = 0.0025 (omega = 0.20), in 1/t1 |
| `ladder_e2` | 0.0025 | Stated-not-derived | target2033/count_final.py | the gauge coupling that sets the evolution time |
| `ladder_dt` | 0.05 | Stated-not-derived | app06: Algorithm choice (e) | 'first-order sweeps at Delta t = 0.05/t1' |
| `ladder_ramp_per_column` | 6.25 | Assumed | - | app06: Per-system resource scaling 'We assume a ramp time of 6.25 L/t1, which we have not emulated' (ramp time x level spacing = 78) |
| `ladder_six_fermion_channels` | 2 | Cited | arxiv_2610_42103 eq. (Hint) | two six-fermion channels per bond of edge B, g1 = g2 = g |
| `ladder_six_fermion_toffolis` | 4 | Stated-not-derived | target2033/count2033.py fermion_sweep | a rotation in a two-dimensional subspace of 6 qubits: 4 Toffolis (5 controls, uncomputed by measurement) |
| `ladder_six_fermion_rotations` | 2 | Stated-not-derived | target2033/count2033.py fermion_sweep | 2 rotations per six-fermion term |
| `ladder_givens_rotations` | 3 | Stated-not-derived | target2033/count2033.py givens | 3 rotations per complex Givens rotation (the 2028 slab's determinants are real: 2) |
| `ladder_qft_per_sweep` | 2 | Stated-not-derived | target2033/count2033.py gauge_sweep | two Fourier transforms of the holonomy register per sweep, (b - 1)^2 Toffolis each |
| `ladder_groups_per_slot` | 1 | Assumed | applications/ch09_chiral_gauge/ladder_2033/layer_schedule.json | card MD1223-08-N (2026-12-23): one phasing group at a time. The 31 carries of a 32-string group fill the 32 ancillas with one synthesis qubit |
| `ladder_rus_parallel` | 6 | Assumed | applications/ch09_chiral_gauge/ladder_2033/layer_schedule.json | card MD1223-08-N (2026-12-23): the 6 weight-bit rotations of a group at once, on the synthesis ancilla and 5 idle arithmetic qubits |
| `ladder_idle_arithmetic` | True | Assumed | applications/ch09_chiral_gauge/ladder_2033/layer_schedule.json | card MD1223-08-N (2026-12-23): the column-charge register (8) and the weights (9) serve as synthesis and AND ancillas while they are idle. False leave ... |
| `ladder_shots_first` | 40 | Stated-not-derived | app06: 2033 target Shots and applications/ch09_chiral_gauge/ladder_2033/shots_omega.py, shots_omega.out | 'first result 40': omega to 6%, R to 12%. Card R4-ch09-N06 (2026-12-21): no derivation of the 40 is on record. A fit of omega to 40 sampled shots of E ... |
| `ladder_shots_campaign` | (960, 480, 240, 220) | Stated-not-derived | app06: 2033 target; target2033/SUMMARY.md | both arms at two gauge couplings (960), g = 4 and 7 (480), one strong kick (240), g = 0 calibration (220). Card R4-ch09-N06 (2026-12-21): the split is ... |
| `ladder_g_campaign` | (4.0, 7.0) | Stated-not-derived | app06: 2033 target Target observable | 'campaign: ... two gauge couplings, g = 4 and 7' |
| `ladder_eps_omega_first` | 0.06 | Stated-not-derived | app06: 2033 target Target observable and applications/ch09_chiral_gauge/ladder_2033/shots_omega.py | 'omega to 6%'. Card R4-ch09-N06 (2026-12-21): not reproduced. The computed precision at 40 shots is 1.9% to 4.1% (CH09_RECORD_CHECKS). The stated 6% i ... |
| `ladder_eps_R_first` | 0.12 | Stated-not-derived | app06: 2033 target Target observable | 'R to 12%': R ~ omega^2, so twice the 6% on omega (CH9R-5, 2026-11-21; target2033/SUMMARY.md printed 11%) |

#### 2028 record (1+1D Z3 domain wall): inputs (26)

| name | value | provenance | source | note |
|---|---|---|---|---|
| `envelope_2028` | 1e+05 | Cited | DOE_RFI_2026 | app06:105 '<= 1e5 T-gates' |
| `gauge_group_2028` | Z3 | Assumed | - | app06:105 'Z3-digitized 1+1D toy' |
| `D_2028` | 1 | Assumed | - | app06:105 '1+1D' |
| `L_2028` | 8 | Assumed | - | app06:105 'L=8' |
| `L5_2028` | 4 | Assumed | - | app06:105 'truncated L5=4' |
| `Nf_2028` | 1 | Assumed | - | app06:105 'N_f=1' |
| `Nc_2028` | 3 | Assumed | - | app06:105 'three colors ... decoupled identical copies' |
| `anc_rus` | 1 | Cited | bocharovRoettelerSvore2015; ruling E26 (r22, H. Lamm 2026-10-01); common.RUS_ANCILLA | repeat-until-success synthesis holds ONE ancilla while a rotation is in flight ('Clifford+T basis, plus one ancilla qubit and measurement'); the weigh ... |
| `n_pauli_per_hop` | 2 | Stated-not-derived | app06:108 | 'two Pauli strings per hopping bilinear' |
| `n_pauli_per_electric` | 3 | Stated-not-derived | app06:108 | 'three diagonal Z-strings per two-qubit link, each grouped across the eight links' |
| `fifth_boundary` | open | Cited | Kaplan_chiral_lattice_fermions, arxiv_2505_20419; r21 (3a), H. Lamm 2026-10-01 | DERIVED HERE: domain-wall fermions have open boundaries in the fifth direction. The chiral modes sit on the walls s = 1 and s = L5, and the only term ... |
| `spatial_hop_grouping` | color+s | Stated-not-derived | app06:108 | 'The twelve color and s copies of each spatial hop share one s-independent link and form one group per link and Pauli string: $64$ groups of $k=12$' ( ... |
| `hop_synthesis` | rus | Cited | r17 ruling (e), H. Lamm 2026-10-01 (apply_log/r17_core.md, r17_ch09.md); arxiv_2612_19261 Sec. VIII | the Z3 spatial hop's rotations at the full fit 1.15 log2(1/eps) + 9.2, the chapter's own price and the fermion-primitive paper's convention for every ... |
| `onsite_term_2028` | wilson | Cited | arxiv_2505_20419; arxiv_2612_19261 Eq. 52 | r17 ruling (f), H. Lamm 2026-10-01: the on-site part of h_DW = gamma^0 D_W, coefficient r(1+d) - m_0 with m_0 the domain-wall height of Eq. Dov (= 2 - ... |
| `hwp_chunk_k` | 32 | Stated-not-derived | app06 2028 derivation | 'Splitting the k=72 and k=192 groups into groups of at most k=32 needs 31 and fits' (E26: one ancilla per adder, no separate weight register; was '37 ... |
| `n_trotter_2028` | 20 | Stated-not-derived | app06:109 | 'We shorten the adiabatic ground-state ramp from N_Trotter ~ 30 to N_Trotter = 20 steps' (ruling R6) |
| `n_trotter_2028_before_r6` | 30 | Stated-not-derived | app06:109 | 'from N_Trotter ~ 30'; the ramp length before R6, emitted so the trade is visible |
| `n_probe_steps` | 1 | Stated-not-derived | app06:109 | 'With a single-time-step probe ... the shot is 21 steps' |
| `kappa_1p1d_a` | 30 | Assumed | - | app06 2028 derivation 'even at kappa ~ 30' |
| `delta_1p1d_a` | 0.01 | Assumed | - | app06 2028 derivation 'delta_sgn ~ 1e-2' |
| `sgn_T_1p1d_a` | 56000.0 | Stated-not-derived | app06 2028 derivation | 'one application of the block-encoded overlap Hamiltonian costs 5.6e4 T' (140 queries + lift; r21 3.0e5 in the second-quantized pricing) |
| `kappa_1p1d_b` | 50 | Assumed | - | app06 algorithm requirements 'at kappa >~ 50' |
| `sgn_T_1p1d_b` | 90000.0 | Stated-not-derived | app06 algorithm requirements | 'already costs ~9e4 T' (9.28e4; r21 ~5e5) |
| `n_sgn_gs_prep` | 10 | Stated-not-derived | app06 algorithm requirements | 'ground-state preparation needs at least O(10) of them' (a floor under the lifted normalization 2Q = 96) |
| `spatial_concurrency_2028` | 3 | Assumed | - | r25 R10, DERIVED HERE: three spatial-hop phasing groups per slot on mutually non-adjacent links (disjoint sites, commuting strings); 3 x 10 adders fit ... |
| `L5_campaign_2028` | (2, 4) | Assumed | - | shot audit (r25): residual-mass scaling needs at least three L5 values; the 2028 campaign is L5 = 2, 3, 4 at the box's 1125 shots each |

#### 2028 record (1+1D Z3 domain wall): printed figures (23)

| name | value | provenance | source | note |
|---|---|---|---|---|
| `t_per_step_2028_stated` | (12800.0, 13700.0) | Stated-not-derived | app06 2028 derivation | '~1.28e4 T per step' unchunked, '~1.37e4 T per step' chunked to k <= 32 (r21 a: 24 fifth-direction hops; r17 1.31e4 / 1.42e4) |
| `t_per_shot_2028_stated` | (2.69e+05, 2.89e+05) | Stated-not-derived | app06 2028 derivation | '~2.69e5 T-gates unchunked and ~2.89e5 chunked' (r21 a; r17 2.76-2.97e5) |
| `ratio_to_envelope_2028_stated` | (2.7, 2.9) | Stated-not-derived | app06 2028 derivation | 'a factor 2.7-2.9 above the first-generation 1e5 envelope' |
| `t_per_rot_coherent_stated` | 31 | Stated-not-derived | app06:109 | 'per-rotation cost would rise to ~31 T' (R-TOL: the same 1e-2 total summed linearly; was ~40 at 1e-4) |
| `t_per_step_coherent_stated` | 16000.0 | Stated-not-derived | app06 2028 derivation | 'the unchunked step to 290 x 31.3 + 991 x 7 ~ 1.60e4 T' (r21 a; r17 1.64e4) |
| `t_per_shot_coherent_stated` | 3.4e+05 | Stated-not-derived | app06 2028 derivation | 'and the shot to ~3.4e5 T' (3.363e5) |
| `hwp_ancilla_unchunked_stated` | 190 | Stated-not-derived | app06 2028 derivation | 'The k=192 group holds 190' (E26, r22: k - w(k); was 'about 200' with the weight register counted twice) |
| `hwp_ancilla_chunked_stated` | 31 | Stated-not-derived | app06 2028 derivation | 'needs 31 and fits' (E26, r22; was 37) |
| `lq_unchunked_stated` | 400 | Stated-not-derived | app06 2028 derivation | 'the unchunked end needs 191, a register of about 400 LQ' (192 + 16 + 190 + 1 = 399; was ~410) |
| `lq_single_copy_stated` | 110 | Stated-not-derived | app06 2028 derivation | 'rather than the ~110 LQ a single copy would need' (64 + 16 + 32 = 112; was ~120) |
| `eps_l_2028_stated` | 3.5e-07 | Stated-not-derived | app06 2028 derivation and box | 'eps_l <~ 3.5e-7' at 0.1 expected faults per shot (R3), from the chunked 2.885e5 T |
| `shots_2028_stated` | 1100.0 | Stated-not-derived | app06 2028 box | '1.1e3 (psi-bar psi at one coupling)'; 1125 from sigma^2 = 11.25 (r21 d; was 1e3, borrowed from V = 27) |
| `shots_2028_worst_stated` | 9000.0 | Stated-not-derived | app06 shot-count paragraph | 'at most sigma^2 ~ 90, 9e3 shots' if the sites of a color copy are fully correlated |
| `wall_per_shot_2028_stated` | (0.27, 0.29) | Stated-not-derived | app06 2028 derivation | '0.27-0.29 s per shot at 1 us per T-gate' (r21 a; r17 0.28-0.30) |
| `c_sp_1p1d_stated` | 400.0 | Stated-not-derived | app06 2028 derivation | 'a query is 40 Toffolis and 6 synthesized rotations, ~4.0e2 T' (393-406 over the four circuits) |
| `gs_prep_1p1d_stated` | 5.8e+05 | Stated-not-derived | app06 2028 derivation | 'at least O(10) of them, ~5.8e5 T' (r21 3.1e6) |
| `gs_prep_over_dwf_stated` | 2 | Stated-not-derived | app06 2028 derivation | 'about six times the budget and twice the domain-wall shot' (5.78e5 / 2.885e5 = 2.0; r21 'eleven') |
| `gs_prep_over_envelope_stated` | 6 | Stated-not-derived | app06 2028 derivation | 'about six times the budget' (5.8) |
| `gs_prep_1p1d_b_stated` | 1e+06 | Stated-not-derived | app06 algorithm requirements | '~1e6 T, an order of magnitude past the 1e5 envelope' (9.55e5) |
| `wall_s_first_2028_stated` | 36 | Stated-not-derived | app06 2028 box | first result '36 s' (125 shots; 36.08) |
| `wall_min_campaign_2028_stated` | 13 | Stated-not-derived | app06 2028 box | campaign '13 min' (L5 = 2, 3, 4; 13.24) |
| `lq_2028_stated` | 250 | Stated-not-derived | app06 2028 derivation and box | '250 = 192 + 16 + 42' (r25 R10) |
| `depth_step_2028_stated` | (1100.0, 1300.0) | Stated-not-derived | app06 2028 derivation | 'a T-depth of 1.1-1.3e3' per step (1059.7-1318.7) |

#### 2028 record (1+1D Z3 domain wall): comparison records (3)

| name | value | provenance | source | note |
|---|---|---|---|---|
| `ancilla_2028_asserted` | 40 | Stated-not-derived | app06:145 (pre-r20) | RECORD (E23 (5)): the asserted '40 ancilla for the adiabatic preparation, measurement and Hamming-weight phasing'; replaced by the itemized peak (39 a ... |
| `hop_synthesis_legacy` | rus-slope | Cited | TRACKED_CHANGES.md 'RULING, R-HOP report-wide' (H. Lamm 2026-09-29) | RETIRED by r17 ruling (e): R-HOP's slope-only price, kept so the 2.0e5 record stays reproducible |
| `c_be_1p1d_sq_stated` | 2200.0 | Stated-not-derived | app06 (r21) | RECORD (second-quantized pricing, r21 e): 'c_be ~ 2.2e3 T per query' (240 Toffolis + 25 rotations) |

#### 2033 record (3D 2O overlap + Higgs): inputs (80)

| name | value | provenance | source | note |
|---|---|---|---|---|
| `envelope_2033` | 1e+09 | Cited | DOE_RFI_2026 | app06:102 '~1e9 2033 resource limit' |
| `gauge_group_2033` | 2O | Assumed | - | app06 '\|G\|=48 [2O binary octahedral]' |
| `D_2033` | 3 | Assumed | - | app06 'D=3' |
| `L_2033` | 3 | Assumed | - | app06 'V=3^3=27' |
| `Nf_2033` | 1 | Assumed | - | app06 'N_f=1' (Witten anomaly minimum) |
| `fermion_content_2033` | two_dirac_singlets | Assumed | - | ruling r26-yukawa, H. Lamm 2026-11-06 (option (a) on SIDE-2): gauge-singlet fermions added so the Yukawa is gauge invariant; the count is DERIVED HERE ... |
| `Nc_2033` | 2 | Assumed | - | app06 'N_c=2 [SU(2)]' |
| `N_rho` | 16 | Assumed | - | app06 'N_rho=16' |
| `sgn_architecture` | single_particle_lift | Cited | arxiv_2607_28524; ruling E26 (i), H. Lamm 2026-10-01 ('do whatever is easiest and cheaper') | the Hamiltonian is the bilinear psi^dag h_ov[U] psi with h_ov = gamma^0 + sgn(H_W[U]); sgn acts on the single-particle kernel, a Q x Q matrix of link ... |
| `m0_wilson` | 1.5 | Assumed | - | r22: the negative Wilson mass -m_0 of the overlap kernel, inside the doubler window 0 < m_0 < 2 (the chapter states none). Used only for the normaliza ... |
| `eps_qsp` | 0.01 | Assumed | - | r22: total QSP (Jacobi-Anger truncation) error of the kernel evolution over one shot; each Trotter step gets eps_qsp / N. Same size as the synthesis b ... |
| `anc_readout` | 1 | Assumed | - | E23 (5), r20; r22 wording (validation): control qubit of the Ramsey / Hadamard-test readout of the unequal-time Chern-Simons correlator (arxiv_2208_13 ... |
| `anc_qsp_signal` | 1 | Assumed | - | E23 (5), r20; r22: one QSP signal qubit, shared by the TPQ filter and the kernel evolution (a real polynomial needs one signal qubit, gilyen2018QSingV ... |
| `anc_fpaa` | 1 | Assumed | - | E23 (5), r20: marker qubit of the fixed-point amplitude amplification (used at the amplification reflections only) |
| `anc_h_lcu` | 2 | Assumed | - | E23 (5), r20: LCU index over the parts of H (overlap fermion part, gauge, Higgs) |
| `anc_dov_lcu` | 1 | Assumed | - | E23 (5), r20: LCU qubit of h_ov = gamma^0 + sgn(H_W) (the chapter's D_ov = 1 + gamma5 sgn(H_W)) |
| `anc_sgn_signal` | 1 | Assumed | - | E23 (5), r20: QSP signal qubit of sgn(H_W) |
| `anc_sgn_real_part` | 1 | Assumed | - | r22: the qubit that selects the two phase sequences +-Phi whose average is the real sign polynomial (gilyen2018QSingValTransfArXiv) |
| `anc_lift_type` | 2 | Cited | arxiv_2607_28524 (Supplement theorem) | the two-qubit register A of the lift: four Majorana types (X or Y on each side) |
| `fpaa_reflection_ancilla` | 2 | Cited | arxiv_2407_17966 | r22 (validation tier A): the amplification reflects about the reference state on the whole register; an n-controlled NOT costs 2n Toffolis on two clea ... |
| `L5_backup` | (8, 16) | Assumed | - | app06 route selection 'L5 factor (8-16 for the back-up here, 16-32 in production)' |
| `kappa_2033` | 30 | Assumed | - | r24 (H. Lamm 2026-10-02, 'lower kappa is ok'): app06 'kappa = 30 (a heavier, coarse-mass regime)'; was 1e2 (r17-r23). Since r22 kappa = alpha / Delta, ... |
| `delta_sgn` | 0.001 | Assumed | - | app06 'delta_sgn ~ 1e-3'; the box budget row prints '~0.1% (1e-3)' (ch09-delta-sgn) |
| `lcu_strings_per_bilinear` | 2 | Cited | Jordan-Wigner encoding (standard) | a color-diagonal bilinear a^dag b + h.c. is (XX + YY)/2 with a Z string: two Pauli strings (record: the hop strings of the second-quantized LCU) |
| `lcu_toffoli_per_term` | 1 | Stated-not-derived | app06 2033 derivation; Babbush_PRX_2018 | one SELECT Toffoli per LCU term (unary iteration over L terms costs L - 1): the 40 Higgs strings per site of the headline, and the second-quantized re ... |
| `n_umult_per_higgs_site` | 1 | Stated-not-derived | app06 2033 derivation | '27 compiled group multiplications U_x' (ruling VERTEX, kept for the Higgs; the cost is read from GROUPS['2O'].primitives['U_mul'], 56 Toffolis = 392 ... |
| `hop_fermion_2033` | wilson | Stated-not-derived | app06 2033 derivation | the overlap kernel H_W is the Wilson operator |
| `hop_n_spin` | 2 | Cited | ruling E21 (2), H. Lamm 2026-10-01 (author-confirmed); arxiv_2612_19261 Sec. II | spinor components that hop after the spinor frame, n_D/2 = 2 at d=3, r=1 (1 - gamma^0 has rank 2). Sets the hop norm N_c n_spin = 4 of the worst-case ... |
| `clifford_2O` | clifford | Cited | standard group theory (E23 (1), H. Lamm 2026-10-01: 'a math fact') | 2O is the lift to SU(2) of the octahedral rotation group O = single-qubit Clifford group mod phases (24 elements); every 2O element normalizes the Pau ... |
| `t_evol_fm` | 2 | Assumed | - | r24 (H. Lamm 2026-10-02, 'ok to run for a shorter amount of time'): app06 't = 2 fm = 10a'; was 10 fm = 50a (r17-r23) |
| `a_fm` | 0.2 | Assumed | - | app06 2033 box 'a ~ 0.2 fm' |
| `eps_trotter` | 0.1 | Assumed | - | app06 'at eps ~ 0.1' |
| `trotter_rule_2033` | state | Cited | ruling E26 (ii), H. Lamm 2026-10-01 ('i dont think we can do such a wildly off result'); AlvesLammLiu_inprep (FERMILAB-PUB-26-0397-T), evaluation DERIVED HERE | N_Trotter from the state-dependent second-order estimate in the thermal state (trotter_state_dependent_steps): norms of the nested commutators replace ... |
| `temp_lat_2033` | 0.5 | Assumed | - | r22: temperature in lattice units, T a, for the thermal-state variances. The chapter says T ~ T_c only; 0.15-1 moves the central count over 5008-5342 |
| `g2_bare` | 1.0 | Assumed | - | r21 (3b): bare gauge coupling for the WORST-CASE bound. The chapter states none; an order-one coupling. The state-dependent estimate does not depend o ... |
| `casimir_max_2O` | 12.0 | Assumed | - | RN-P3-02 2026-11-14: largest Casimir of the 2O electric term; the four irreps outside j <= 3/2 take the Casimir of the lowest SU(2) spin containing th ... |
| `dt_empirical_fm` | 0.01 | Cited | app03 2033 box ('2nd-order Trotter at Delta t = a_t/10', a_t = 0.1 fm/c) | the fixed step of Ch. 5's 3^3 evolution, the printed comparison |
| `beta_H_rule` | normalization | Assumed | - | referee C1 (2026-10-04), DERIVED HERE: the filter e^{-beta H/2} is a polynomial in H / 2Q, so beta\|\|H\|\| = 2Q / (T a) = 864 ('normalization'); 'stated' ... |
| `delta_beta` | 1e-04 | Assumed | - | app06 'and delta_beta ~ 1e-4' (ch09-delta-beta); sqrt(1e2 ln 1e4) = 30.35 -> d_beta = 30; 1e-3 would give 26.3 |
| `aa_rounds` | 8 | Stated-not-derived | app06 2033 derivation, route (iv) | '~8 rounds of fixed-point amplitude amplification'; 'an estimate rather than a derivation' |
| `aa_call_rule` | 2k+1 | Assumed | - | verifier 2026-10-04: k rounds of amplitude amplification call the filter 2k + 1 times (U and U^dag once per round, plus the first call); 'per_round' k ... |
| `kappa_physical` | (1000.0, 10000.0) | Stated-not-derived | app06 2033 derivation | 'kappa ~ 1e3-1e4 ... near-physical-mass' |
| `haar_deficit_frac` | 0.05 | Assumed | - | app06 route (iv) 'even a 5% deficit' |
| `haar_register_qubits` | 1000.0 | Assumed | - | app06 route (iv) 'on a 1e3-qubit register' |
| `gibbs_terms` | 300 | Stated-not-derived | app06 route (iv) | 'approximately 300 local jump operators' |
| `gibbs_sweeps` | 10 | Stated-not-derived | app06 route (iv) | 'an optimistic ten sweeps' |
| `gibbs_n_evol` | (1, 4) | Assumed | - | E23 (3), r20: controlled evolutions of length T_OFT per jump; low 1 (single evolution), high 4 (OFT e^{iHt} A e^{-iHt}, its uncompute, and the coheren ... |
| `gibbs_n_evol_central` | 2 | Assumed | - | E23 (3), r20: the OFT's forward and backward evolutions |
| `gibbs_eps_oft` | 0.001 | Assumed | - | E23 (3), r20: Gaussian time window truncated at 1e-3, T_OFT = beta sqrt(ln 1/eps) (central and high; the low end takes T_OFT = beta) |
| `gibbs_sweeps_high` | 30 | Assumed | - | E23 (3), r20: the chapter calls ten sweeps optimistic; high end 30 |
| `gibbs_accept_T` | 1000.0 | Assumed | - | E23 (3), r20: Metropolis weight on the frequency register and the local jump LCU, an upper allowance per jump; negligible next to the evolution |
| `ncs_counting_chis` | (32.0, 56.0, 80.0) | Assumed | - | rn_est v2 (referee item 2): the three nonzero counting fields of the readout at 10a and 5a, with chi = 0: four settings for three fit parameters, so t ... |
| `ncs_counting_floor` | 0.2 | Assumed | - | rn_est v2: least shot fraction per setting, so every setting enters the residual; +31% (10a) and +33% (5a) on sigma^2 over the optimal split |
| `ncs_counting_unit_chi_max` | (1.0, 2.0) | Assumed | - | rn_est v2 (referee item 1): the largest setting of a readout that resolves unit Delta N_CS (chi <~ 1), with chi = 0 and chi_max/2 (ncs_counting_unit_s ... |
| `count_ncs_counting_term` | True | Assumed | - | rn_est v2 (referee item 8): the counting term is the measurement, so it is counted in every evolution shot (NCS_COUNTING_LINK on each of the 81 links) ... |
| `ncs_e_max` | 1.5 | Assumed | - | C3: \|\|E^a\|\| = j_max on the 2O irreps restricting SU(2) j <= 3/2 (the chapter's 'Casimir cut at j = 3/2'); E^a = 0 on the other four irreps |
| `ncs_b_max` | 2.0 | Assumed | - | C3: B^a = -i Tr(sigma^a U_clover), \|B^a\| <= 2 |
| `tc_ew_gev` | 159.0 | Cited | DOnofrio_Rummukainen_Tranberg_2014 | abstract: 'cross-over ... T_c = (159 +- 1) GeV' |
| `mr_rate_box3` | 0.0023 | Cited | Moore_Rummukainen_2000 | Table (Vol_table), a = 1/(2 g^2 T) (beta = 8): L g^2 T = 3.0 -> Gamma/alpha^4 T^4 = 0.0023 +- 0.0016 |
| `mr_rate_box10` | 1.68 | Cited | Moore_Rummukainen_2000 | same table: L g^2 T = 10 -> 1.68 +- 0.03; 'large volume behavior is obtained by L = 8/g^2T' |
| `mr_rate_box3_err` | 0.0016 | Cited | Moore_Rummukainen_2000 | same table: the +-0.0016 on 0.0023 at L g^2 T = 3.0 (suppression 431-2400, quoted ~1e3) |
| `shots_2033` | 10000.0 | Stated-not-derived | app06 2033 box | '1e4 (psi-bar psi: 1e3/coupling; Gamma_sph: 1e4/coupling)' |
| `campaign_yr` | 5 | Stated-not-derived | app06 requirements | 'Campaign horizon 5 years' |
| `lever_eps_obs` | 0.15 | Assumed | - | r24 lever: a 15% statistical target on Gamma_sph (shots sigma^2 / eps^2) |
| `yukawa_coupling_y` | 1.0 | Assumed | - | author ruling 2026-10-10 ('go for' the Yukawa estimate): the Yukawa of the vector-like fermion to the digitized doublet, taken at the top-like value y ... |
| `higgs_rho_max_lat` | 1.0 | Assumed | - | author ruling 2026-10-10: the top of the N_rho = 16 radial register in lattice units, rho_max a ~ 1, about twice the zero-temperature <rho> a = v a / ... |
| `yukawa_weight_band` | (0.3, 2.0) | Assumed | - | author ruling 2026-10-10: y rho_max between 0.3 x 1 and 1 x 2; the normalization factor (2 + y rho_max)/2 runs 1.15-2.0 (central 1.5) |
| `count_yukawa_normalization` | True | Assumed | - | author ruling 2026-10-10 ('the Hersh yukawa go for'): the projected Yukawa's weight y rho_max Q joins the fermion kinetic 2Q in the block-encoding nor ... |
| `yukawa_placement` | inside | Stated-not-derived | author ruling r25 (a), H. Lamm 2026-10-02, relaying H. Singh | 'the Ginsparg-Wilson-projected Yukawa is INSIDE': the Yukawa couples the projected fields, whose projector (1 - sgn(H_W))/2 is a second QSVT polynomia ... |
| `count_gauge_steps_and_reflections` | True | Assumed | - | batch 5 item 12 (H. Lamm 2026-10-09, 'Do 1-13'): the gauge terms of every evolution step (estimated here, KS multiplicities with the group FFT, about ... |
| `depth_variant_2033` | fanout | Assumed | - | ruling R10 (H. Lamm 2026-10-02): where F* < 10 the box quotes the workspace fix; factory analysis: a CNOT fan-out of the shared control on 5 extra LQ ... |
| `anc_fanout_2033` | 5 | Assumed | - | r25 R10, factory analysis: ~5 LQ for the CNOT fan-out of the leaf flag (5 copy Toffolis), the orientation and Dirac flags and the mux ANDs |
| `t_short_fm` | 1.0 | Assumed | - | ruling r25 (e): the first result reads one temperature at 5a and 10a; 5a = 1 fm, priced at its own evolution depth (ruling R4) |
| `n_temperatures` | (4, 8) | Stated-not-derived | author ruling r25 (e), H. Lamm 2026-10-02 | 'campaign 4-8 temperatures (not 50 couplings)' on the symmetric / near-T_c side; the two-time linearity check at one of them, 10a only at the rest |
| `rate_group_2033` | 2T | Assumed | - | author decision 2026-11-14: the 2033 sphaleron-rate deliverable is pure SU(2) near 4^3 on 2T, a same-lattice quantum-against-classical comparison; 4^3 ... |
| `rate_L_2033` | 4 | Assumed | - | author decision 2026-11-14: 4^3; 5^3 on 2T is 1899 LQ, 3^3 is L g^2 T = 4.4 |
| `rate_beta_L_2033` | 3.0 | Assumed | - | classical study 2026-11-14 (applications/ch09_chiral_gauge/sph3d): beta_L = 4/(g^2 a T) = 3 (g^2 = 8/3 at T a = 0.5); at 4^3 the Kubo rate is 1.04 +- ... |
| `rate_t_window_2033` | (5.0, 20.0) | Assumed | - | classical study: the Kubo <(Delta N_CS)^2> is linear from 5a (slope over 5a-20a within 2% of 20a-80a at beta_L = 3); two times give the slope and its ... |
| `rate_t_therm_2033` | 10.0 | Assumed | - | a quench from a product state, 10a of gauge evolution before the window; classical check (sph3d/quench.py): plaquette and kinetic energies settle in ~ ... |
| `rate_counting_chis_2033` | (3.5, 6.0, 8.5) | Assumed | - | counting settings for <(Delta N)^2> ~ 0.02-0.09: chi^2 S/2 ~ 0.1-3; chi kappa <= 0.29 at g^2 = 8/3 |

#### 2033 record (3D 2O overlap + Higgs): printed figures (50)

| name | value | provenance | source | note |
|---|---|---|---|---|
| `d_sgn_stated` | 208 | Stated-not-derived | app06 2033 derivation and box | 'd_sgn = ceil(kappa ln delta^-1) = 208' at kappa = 30 (r24; r17-r23 691, printed ~700) |
| `higgs_strings_per_site_stated` | 80 | Stated-not-derived | app06 2033 derivation | r26-yukawa 2026-11-06: was 40. '$40$ select strings per site' of the Higgs vertex (8 on-site Z strings x the 5-term binary expansion of rho) |
| `sp_query_toffoli_stated` | 601 | Stated-not-derived | app06 2033 derivation | r26-yukawa 2026-11-06: was 598. '561 of the query's 598 Toffolis'; the query is 598 Toffolis, 24 T and 6 rotations |
| `c_sp_stated` | 4400.0 | Stated-not-derived | app06 2033 derivation | '598 x 7 + 24 + 6 x 29.1 ~ 4.4e3 T' per query (4384.8) |
| `t_per_dov_stated` | 1.9e+06 | Stated-not-derived | app06 2033 derivation | r26-yukawa 2026-11-06: was 1.8e6. '417 queries per application and 1.8e6 T' (r25 (a), Yukawa inside: 1,847,747.1; r24 9.4e5; r22 3.1e6) |
| `n_trotter_2033_stated` | 450 | Stated-not-derived | app06 2033 derivation and box | 'N_Trotter ~ 450 steps of dt ~ 0.022 a' (r24 at t = 10a; r22 5031 at 50a) |
| `n_trotter_range_stated` | (110.0, 1300.0) | Stated-not-derived | app06 2033 derivation | 'a range of 1.1e2-1.3e3 steps' (r24: 107, 1274) (1186 fastest-mode phase; 14,242 with the mean kept) |
| `lambda_sd_stated` | 20 | Stated-not-derived | app06 2033 derivation | 'Lambda_sd ~ 20 a^-3' at T a = 0.5 (20.25) |
| `n_modes_stated` | 156 | Stated-not-derived | app06 2033 derivation | '156 transverse oscillators (three colors, two polarizations, 26 nonzero momenta)' |
| `n_trotter_bound_stated` | 7400.0 | Stated-not-derived | app06 2033 derivation | '7.4e3 steps' of the worst-case bound (r24: 7442 at t = 10a; r21-r23 83,195 at 50a) |
| `lambda_2033_stated` | 5500.0 | Stated-not-derived | app06 2033 derivation | 'Lambda ~ 5.5e3 a^-3' of the worst-case bound (5537 at g^2 = 1) |
| `t_shot_empirical_step_stated` | 3.7e+10 | Stated-not-derived | app06 2033 derivation | rn_est v2 2026-11-14 (counting term counted, four-setting fit): was 3.6e10. r26-yukawa 2026-11-06: was 2.1e10. '200 steps ... the shot would be 1.4e10 ... |
| `n_dov_per_step_stated` | 43 | Stated-not-derived | app06 2033 derivation | r26-yukawa 2026-11-06: was 25. '19 applications per step': the Jacobi-Anger order at 2Q dt = 9.6 (r24; r22 13 at 4.3) |
| `n_dov_per_step_worst_stated` | 9 | Stated-not-derived | app06 2033 derivation | '7.4e3 steps of 6 applications each' at the worst-case step (r24) |
| `n_dov_evolution_stated` | 19000.0 | Stated-not-derived | app06 2033 derivation | r26-yukawa 2026-11-06: was 1.1e4. 'The evolution is then 8.6e3 applications' (r24: 8550; r22 65,403) |
| `n_dov_floor_stated` | 13000.0 | Stated-not-derived | app06 2033 derivation | r26-yukawa 2026-11-06: was 6.5e3. 'no step size takes the evolution below 2Qt = 4320 applications, 4.1e9 T' (r24; r22 21,600) |
| `t_evolution_stated` | 3.6e+10 | Stated-not-derived | app06 2033 derivation | r26-yukawa 2026-11-06: was 2.1e10. 'or 1.6e10 T-gates' (r25: 1.5798e10; r24 8.0e9) |
| `t_shot_range_stated` | (3.4e+10, 6.2e+10) | Stated-not-derived | app06 2033 derivation | rn_est v2 2026-11-14 (counting term counted, four-setting fit): was (3.3e10, 5.6e10). r26-yukawa 2026-11-06: was 1.9-3.7e10. batch 5 item 12 (2026-10- ... |
| `t_shot_bound_stated` | 2.8e+11 | Stated-not-derived | Fig. ch09_t_per_shot (RN-P3-02b 2026-11-14) | rn_est v2 2026-11-14 (counting term counted, four-setting fit): was 2.1e11. RN-P3-02b: was 1.4e11 at casimir_max_2O = 3.75. r26-yukawa 2026-11-06: was ... |
| `d_beta_stated` | 155 | Stated-not-derived | app06 2033 derivation | r26-yukawa 2026-11-06: was 109. referee C1 (2026-10-04): 'degree d_beta = 89' at beta\|\|H\|\| = 2Q / (T a) = 864 (89.2); r25 '~30' at the record 1e2 |
| `n_dov_tpq_stated` | 2600.0 | Stated-not-derived | app06 2033 derivation | r26-yukawa 2026-11-06: was 1.9e3. '1.5e3 applications' (89 x 17 = 1513: 2k + 1 filter calls in k = 8 rounds, verifier 2026-10-04; first referee pass 7 ... |
| `t_tpq_stated` | 4.9e+09 | Stated-not-derived | app06 2033 derivation | r26-yukawa 2026-11-06: was 3.4e9. '2.8e9 T' inside the sphaleron shot (2.796e9 at 17 calls; first referee pass 1.3e9; r25: 4.4346e8; r24 2.3e8; r22 7. ... |
| `t_per_shot_2033_stated` | 4.4e+10 | Stated-not-derived | app06 2033 derivation and box | rn_est v2 2026-11-14 (counting term counted, four-setting fit): was 4.1e10. r26-yukawa 2026-11-06: was 2.5e10. 'per-shot total over the N_Dov = 8.8e3 ... |
| `ratio_representative_stated` | 44 | Stated-not-derived | app06 2033 derivation | rn_est v2 2026-11-14 (counting term counted, four-setting fit): was 41. r26-yukawa 2026-11-06: was 25. 'a factor 19 above the budget' (17 filter calls ... |
| `gibbs_T_stated` | (1.5e+13, 4.6e+14) | Stated-not-derived | app06 route (iv) | r26-yukawa 2026-11-06: was 7.2e12-2.3e14. 'The range is 5.5e11-1.7e13' (r25, re-priced at the Yukawa-inside application; r24 2.8e11-8.9e12; r22 9.2e11 ... |
| `gibbs_T_central_stated` | 7.7e+13 | Stated-not-derived | app06 route (iv) | r26-yukawa 2026-11-06: was 3.8e13. '2.5e13 T' (C1 2026-10-04, beta\|\|H\|\| = 864: 2.518e13; r25: 2.914e12; r24 1.5e12; r22 4.8e12) |
| `gibbs_over_tpq_stated` | 16000.0 | Stated-not-derived | app06 route (iv) | r26-yukawa 2026-11-06: was 1.1e4. '9.0e3 times' (17 filter calls: 9005; C1 2026-10-04: 1.914e4; r25 6.6e3; both scale with the application price) |
| `t_physical_stated` | (1.3e+12, 1.3e+13) | Stated-not-derived | app06 2033 derivation | r26-yukawa 2026-11-06: was 8.0e11-8.0e12. '6.1e11-6.1e12 T' (17 filter calls: 6.107e11, 6.120e12; C1: 5.620e11, 5.632e12; r25: 5.333e11, 5.345e12; r24 ... |
| `eps_l_2033_stated` | 2.3e-12 | Stated-not-derived | app06 2033 derivation and box | rn_est v2 2026-11-14 (counting term counted, four-setting fit): was 2.4e-12. r26-yukawa 2026-11-06: was 4.1e-12. 'eps_l <~ 5.3e-12' (batch 5 item 12, ... |
| `wall_per_shot_2033_stated` | 44000.0 | Stated-not-derived | app06 requirements and wall-time paragraph | rn_est v2 2026-11-14 (counting term counted, four-setting fit): was 4.1e4. r26-yukawa 2026-11-06: was 2.5e4. '1.9e4 s' per 10a shot (18,597; C1 17,115 ... |
| `t_shot_condensate_stated` | 4.9e+09 | Stated-not-derived | app06 2033 box and wall-time paragraph | r26-yukawa 2026-11-06: was 3.4e9. 'condensate shot 2.8e9 T' (TPQ alone at its own R-TOL, 17 filter calls: 2.7901e9; C1 1.3119e9; r25 4.4166e8, r24 2.2 ... |
| `eps_l_condensate_stated` | 2e-11 | Stated-not-derived | app06 2033 box | r26-yukawa 2026-11-06: was 2.9e-11. 'eps_l <~ 3.6e-11' for the condensate (17 filter calls: 3.584e-11; C1: 7.623e-11; r25 2.264e-10; r24 4.5e-10) |
| `wall_day_condensate_point_stated` | 57 | Stated-not-derived | app06 wall-time paragraph | r26-yukawa 2026-11-06: was 40. '32 days per temperature' (1e3 condensate shots; 32.29; C1 15.18; r25 5.112; r24 2.6 days per coupling point) |
| `t_shot_kappa_r22_stated` | 1.4e+11 | Stated-not-derived | app06 2033 derivation | r26-yukawa 2026-11-06: was 8.0e10. batch 5 item 12 (2026-10-09): 6.150e10 with the gauge steps (was 6.1e10); 'at kappa ~ 1e2 the same circuit costs 5. ... |
| `lever_low_step_stated` | 1.4 | Stated-not-derived | app06 wall-time paragraph | 'the low end of the step range (1.5)' (r24) |
| `lever_eps15_stated` | 2.25 | Stated-not-derived | app06 wall-time paragraph | 'a 15% statistical target (2.25)' (r24) |
| `wall_yr_lever_low_step_stated` | 1.8 | Stated-not-derived | app06 wall-time paragraph | '1.8 yr' at the low end (r24) |
| `wall_yr_lever_eps15_stated` | 1.2 | Stated-not-derived | app06 wall-time paragraph | '1.2 yr' at 15% (r24) |
| `wall_yr_lever_both_stated` | 0.8 | Stated-not-derived | app06 wall-time paragraph | 'together 0.8 yr' (r24) |
| `t_shot_short_stated` | 2.2e+10 | Stated-not-derived | app06 wall-time paragraph and box | r26-yukawa 2026-11-06: was 1.3e10. batch 5 item 12 (2026-10-09): 9.7007e9 with the gauge steps and reflections (was 9.6e9); '160 steps of 23 applicati ... |
| `eps_l_short_stated` | 4.5e-12 | Stated-not-derived | app06 2033 box | rn_est v2 2026-11-14 (counting term counted, four-setting fit): was 4.7e-12. r26-yukawa 2026-11-06: was 7.7e-12. '1.0e-11 at 5a' (17 filter calls: 1.0 ... |
| `wall_s_short_stated` | 22000.0 | Stated-not-derived | app06 wall-time paragraph | r26-yukawa 2026-11-06: was 1.3e4. '9.7e3 s' per 5a shot (batch 5 item 12, 2026-10-09: 9700.7; before 9589.7; C1 8109; r25 7236.6) |
| `wall_s_condensate_stated` | 4900.0 | Stated-not-derived | app06 wall-time paragraph | r26-yukawa 2026-11-06: was 3.4e3. '2.8e3 s' per condensate shot (17 filter calls: 2790.1; C1: 1311.9; r25 441.7) |
| `f_star_register_stated` | (5.6, 6.3) | Stated-not-derived | app06 wall-time paragraph | 'only 5.6-6.3 T gates per reaction layer' as itemized (10a shot: 5.59-6.32) |
| `slowdown_register_stated` | (1.6, 1.8) | Stated-not-derived | app06 wall-time paragraph | '1.6-1.8 times slower' (10 / F*) |
| `f_star_2033_stated` | 12 | Stated-not-derived | app06 wall-time paragraph | 'raises this to 12' (12.17-12.54 over the runs) |
| `shots_first_stated` | (500.0, 1200.0) | Stated-not-derived | app06 box | rn_est v2 2026-11-14 (counting term counted, four-setting fit): was (3.8e2, 8.7e2). rn_est 2026-11-14: '3.8e2 at 10a + 8.7e2 at 5a' (377, 873), counti ... |
| `wall_yr_first_stated` | 1.5 | Stated-not-derived | app06 box and wall-time paragraph | rn_est v2 2026-11-14 (counting term counted, four-setting fit): was 1.1. rn_est 2026-11-14: 1.090 with the counting-field shots, was 5.2. r26-yukawa 2 ... |
| `wall_yr_campaign_stated` | (2.1, 2.7) | Stated-not-derived | app06 box and wall-time paragraph | CIRC1118-1 2026-11-18 (U_mul 3(d-1)): was (2.1, 2.8), 2.751 -> 2.748. rn_est v2 2026-11-14 (counting term counted, four-setting fit): was (1.7, 2.3). ... |
| `campaign_over_horizon_stated` | (0.42, 0.55) | Stated-not-derived | app06 box | CIRC1118-1 2026-11-18: was (0.43, 0.55). rn_est v2 2026-11-14 (counting term counted, four-setting fit): was (0.34, 0.47). rn_est 2026-11-14: '0.34-0. ... |

#### 2033 record (3D 2O overlap + Higgs): comparison records (39)

| name | value | provenance | source | note |
|---|---|---|---|---|
| `ancilla_2033_asserted` | 110 | Stated-not-derived | app06 (pre-r20) | RECORD (E23 (5)): '+ ~110 ancilla', asserted; replaced by the itemized peak (43 at r20, 33 at r21, 38 at r22 in the single-particle architecture) |
| `anc_unary_control` | 1 | Assumed | - | RECORD (second-quantized construction, r20): the control qubit of SELECT's unary iteration (Babbush_PRX_2018); the AND ladder holds ceil(log2 L) - 1 t ... |
| `anc_link_pq` | 7 | Cited | arxiv_2612_19261 Tab. 5 (BO, N_B = 7) | RECORD (second-quantized construction, FP frame): the 2O angle register, one indicator bit per base angle, held through V, hop, V^dag. Was 6 (the unpu ... |
| `anc_link_hop_register` | 3 | Cited | arxiv_2612_19261 Sec. VI.A, Tab. 8 | RECORD (second-quantized construction, FP frame): 'at most a 3-qubit ancilla register for the eigenvalue computations', held with the angle register |
| `anc_link_parity` | 0 | Cited | arxiv_2612_19261 Sec. IV.C | RECORD (second-quantized construction, FP frame): with base-angle codes each SU(2) rotation is controlled on one bit and needs no flag. Was 1 (the dra ... |
| `anc_spinor` | 0 | Cited | arxiv_2612_19261 Sec. V.C | RECORD (second-quantized construction): the d=3 spinor frame's rotations are singly controlled and exact, no ancilla. Was 2 (the draft's 'requires 2 s ... |
| `kappa_2033_r22` | 100.0 | Assumed | - | RECORD (r17-r23 headline kappa ~ 1e2): prices the retired second-quantized construction and the r22 headline (2.008e11), so every earlier print stays ... |
| `lcu_terms_stated_pre_r21` | 1700.0 | Stated-not-derived | app06 (pre-r21) | RECORD: '~1.7e3-term LCU', an absolute at V=27. 8Q = 1728 is exactly the 4Q + 4Q selected strings of U_L and U_R in arxiv_2607_28524: the old line was ... |
| `lcu_terms_per_site_stated` | 72 | Stated-not-derived | app06 (r21) | RECORD (second-quantized construction): '72 Pauli strings per site': 24 hop + 8 on-site + 40 Higgs |
| `lcu_terms_stated` | 1900.0 | Stated-not-derived | app06 (r21) | RECORD (second-quantized construction): '1944 at V = 27' |
| `link_frame` | multiplexer | Cited | r21 ruling (1), H. Lamm 2026-10-01 ('promote'); DERIVED HERE r20 (colour_multiplexer_2O; arxiv_2312_10285 ordered-product encoding) | RECORD (second-quantized construction): the link-dressed Fock-space hop as the 2O color multiplexer W and W^dag on the far site plus the spinor frame; ... |
| `hop_frame_undo` | True | Cited | ruling E21 (1), H. Lamm 2026-10-01 (apply_log/r19_core.md); arxiv_2612_19261 Fig. 1, Eq. 53 | RECORD (second-quantized, FP frame). OUR ESTIMATE, ruled in: the color frame V_g is applied AND undone on both sites of every link in every BE query. ... |
| `hop_share` | field | Cited | ruling 2026-12-21 ('full alignment with the citation'); arxiv_2612_19261 Eq. 54 | RECORD (second-quantized, FP frame): the color squish and flags repeated per spinor component, as FP counts them; 'link' shares them (FP Sec. IX, the ... |
| `hop_phasing_be` | none | Stated-not-derived | app06 (r21) | RECORD (second-quantized, draft frame): a block-encoding query carries no Trotter phasing |
| `w2_cs_multiplicity` | 4 | Cited | arxiv_2612_19261 Eq. 57 | RECORD (the r17-r20 band top): FP's d = 3 Wilson hop C^W = 4 [C^S + 4N] per link (the draft printed 4 C^S + 148 N) |
| `w2_spinor_t_per_colour` | 16 | Cited | arxiv_2612_19261 Eq. 57 | RECORD: '4 x 4N' (the draft's '+148N') |
| `n_rot_be` | 25 | Stated-not-derived | app06 (r21) | RECORD (second-quantized construction): '~25 synthesized rotations in PREPARE and the QSP phases' per query |
| `c_be_stated` | 63000.0 | Stated-not-derived | app06 (r21) | RECORD (second-quantized construction): 'c_be ~ 6.3e4 T-gates' (62,896) |
| `c_be_draft_stated` | 2.4e+06 | Stated-not-derived | app06 (r21) | RECORD: 'c_be ~ 2.4e6' with the draft's diagonalizing frame |
| `t_shot_draft_stated` | 7e+14 | Stated-not-derived | app06 (r21) | RECORD: '7.0e14 T per shot' with the draft's frame (7.007e14) |
| `draft_over_mux_stated` | 39 | Stated-not-derived | app06 (r21) | RECORD: '39 times the estimate we quote' (38.7) |
| `draft_over_mux_link_stated` | 64 | Stated-not-derived | app06 (r21) | RECORD: '64 times the multiplexer's 468 T' (63.6) |
| `t_per_dov_sq_stated` | 4.3e+07 | Stated-not-derived | app06 (r21) | RECORD (second-quantized construction): '691 x 6.3e4 ~ 4.3e7 T' |
| `t_per_shot_sq_stated` | 1.8e+13 | Stated-not-derived | app06 (r21 box) | RECORD (second-quantized construction at the worst-case step): '~1.8e13' (1.809e13), 1005 LQ |
| `t_evol_fm_r22` | 10 | Assumed | - | RECORD (r17-r23 evolution time 10 fm = 50a): prices the retired records and the r22 headline |
| `n_trotter_2033_pre_r21` | 30 | Stated-not-derived | app06 (pre-r21) | RECORD: 'N_Trotter ~ 30 steps', dt = 1.7 a. With a valid block encoding it would need 752 applications per step |
| `n_dov_per_step_bound_stated` | 5 | Stated-not-derived | app06 (r22-r23) | RECORD: 'with 5 applications per step' at the r22 worst-case step (derived there too); also the r21 '~5 D_ov applications per step' that the second-qu ... |
| `beta_H` | 100.0 | Assumed | - | RECORD (r25 and earlier): app06 'beta\|\|H\|\| ~ 1e2'. Referee C1 (2026-10-04): inconsistent with the chapter's own block encoding, whose normalization is ... |
| `haar_rounds_stated` | 3e+07 | Stated-not-derived | app06 route (iv), RECORD | '~3e7 amplification rounds' (ch09-haar-rounds; was ~1e7); retired from the prose 2026-10-05 (typical_reference_tpq: 7.0e29 at 3^3) |
| `gibbs_sampler_T` | (1e+10, 1e+12) | Stated-not-derived | app06 (pre-r20) | RETIRED from the prose (E23 (3)): the unrepriced '1e10 ... toward 1e12'; record only |
| `sigma2_ncs` | 100.0 | Stated-not-derived | app06 shot-count paragraph | 'sigma^2_NCS ~ 1e2 at the longest t'. Chapter-open pass (referee C3, 2026-10-05): an IDEAL-readout assumption; the Hadamard-test readout of the Kubo f ... |
| `wall_yr_per_point_stated` | 2.6 | Stated-not-derived | RECORD (r24 box) | '2.6 yr per point' for Gamma_sph (r24: 1e4 x 8241 s = 2.61 yr; r23 64); r25: 5.15 yr per temperature at 10a, inside the campaign |
| `wall_yr_serial_stated` | 130.0 | Stated-not-derived | RECORD (r24 wall-time paragraph) | '1.3e2 yr for the ~50-point scan' (r24: 130.6; r23 3.2e3); retired by r25 (e) |
| `n_coupling` | 50 | Stated-not-derived | RECORD (r24 Eq. (Nshot), box, requirements) | 'N_coupling ~ 50'; r25 (e): 4-8 temperatures |
| `reduction_scan_stated` | 26 | Stated-not-derived | RECORD (r24 wall-time paragraph) | 'the scan needs its cost cut by 26' (r24: 130.6 / 5 = 26.1; r23 6.4e2) |
| `t_shot_to_fit_scan_stated` | 3.2e+08 | Stated-not-derived | RECORD (r24 wall-time paragraph) | 'a shot of 3.2e8 T' (3.156e8; unchanged: set by the shot count) |
| `wall_yr_condensate_scan_stated` | 0.36 | Stated-not-derived | RECORD (r24 box) | '0.36 yr for the ~50-point scan'; retired by r25 (e) |
| `ncs_var_ratio_short` | 4 | Assumed | - | RECORD (shot audit, r25): under linear growth the 5a signal is half the 10a signal, so at the same absolute noise its relative variance is 4x. Replace ... |
| `wall_yr_campaign_r25_stated` | (80, 133) | Stated-not-derived | RECORD (app06 before the 2026-10-05 method-test ruling) | '36-60 yr for 4-8 temperatures, 7-12x the 5-year horizon' (rate campaign; at 30%: '4.0-6.7 yr') |

## 4. How the numbers of the retired instances are built

### 4.1 Rules both instances use

- **Rotations.** Each circuit sets its own per-rotation tolerance from the number N_rot of synthesized rotations in one shot, ε_rot = sqrt(ε_syn / N_rot) with ε_syn = 10⁻² (`common.eps_rot_for`), and prices each rotation at the repeat-until-success (RUS) fit 1.15 log2(1/ε_rot) + 9.2 T (`common.t_per_rotation`). The tolerance depends on the count and the count does not depend on the tolerance, so there is no iteration (`_step_rtol_2028`, lines 2171-2182, asserts this).
- **Toffolis** cost 7 T in these records (4 T in the headline instances). **Logical error rate** ε_l = 0.1 / (T per shot).
- **Wall time** on one machine: shots × (T per shot × 1 µs + 0.1 ms). Where a circuit cannot feed ten factories (F* = N_T / D_T < 10, with D_T the T-depth and a 10 µs reaction time per layer), each shot is charged the longer of N_T × 1 µs and D_T × 10 µs. The depth exports come from `common.depth_exports`.

### 4.2 2028: Trotter step under Hamming-weight phasing (`_model_2028`, lines 2185-2629)

**Qubits** (`_model_2028`). Fermions 2 Dirac components × 3 colors × V = 8 × L5 = 4 = 192; gauge D × V × 2 = 16; ancilla 42; total 250.

**Terms and grouping** (`_hwp_groups_2028`, lines 2079-2123). The Pauli rotations of one first-order step are grouped into sets of k equal-angle rotations. Hamming-weight phasing (`hwp_synth_rotations`, `hwp_toffolis`, `hwp_ancilla`, lines 448-465) does a group with floor(log2 k) + 1 synthesized rotations and k − w(k) adder Toffolis, where w(k) is the binary weight of k, and holds k − w(k) ancilla.

| term | rotations per step | groups | synthesized per step | Toffolis per step |
|---|---|---|---|---|
| fifth-direction hops: open boundary, V(L5 − 1) = 24 hops × 3 colors × 2 strings | 144 | 2 × (k = 72) | 14 | 140 |
| spatial hops: V L5 = 32 hops × 3 colors × 8 strings per copy on a Z3 link (`groups.rhop_link`); the 12 color and s copies share one link | 768 | 64 × (k = 12) | 256 | 640 |
| electric: 8 links × 3 diagonal Z strings | 24 | 3 × (k = 8) | 12 | 21 |
| on-site m + r(1 + d) of the domain-wall kernel: 2N Z rotations per site on 32 sites | 192 | 1 × (k = 192) | 8 | 190 |
| total | 1128 | | 290 | 991 |

**Step and shot** (`_step_cost_2028`, lines 2126-2168). One shot is 21 steps (20 ramp + 1 probe), so N_rot = 290 × 21 = 6090, ε_rot = 1.2814e-3 and 20.249 T per rotation. One step is 290 × 20.249 + 991 × 7 = 12,809.3 T and the shot 268,994.9 T. The spatial hops are 75% of it (9,663.8 T per step).

**Chunking.** The k = 192 group needs 190 adder ancilla, a register of 399 LQ. Splitting every group to k ≤ 32 (`hwp_chunk_k`; fifth-direction hops 4 × 32 + 2 × 8, on-site 6 × 32) gives 336 synthesized rotations and 985 Toffolis per step; N_rot = 7056, ε_rot = 1.1905e-3, 20.371 T per rotation, 13,739.8 T per step, **288,535.5 T per shot**. This is the circuit the 250-LQ register runs. `hard_ops` is the pair (268,994.9, 288,535.5) and `t_per_shot` is the chunked value.

**Ancilla and depth** (`hwp_step_depth_2028`, lines 1275-1295). Groups run one slot at a time. Inside a slot every weight-bit rotation runs at once on its own repeat-until-success ancilla, and three spatial-hop groups on mutually non-adjacent links share a slot. The peak is a spatial-hop slot, 3 × (10 adder + 4 RUS) = 42 ancilla. A slot costs one rotation layer plus the adder depth, ceil(2 log2 k) for a carry-save tree (low) or k − w(k) (high). One step is 37 slots, T-depth 1059.7-1318.7; one shot 22,255-27,694; F* = 10.42-12.97.

**Shots and wall** (`_model_2028`). The chapter's σ² ≈ 10 is the condensate averaged over the 27 sites of the 2033 lattice. The 2028 estimator averages 3 colors × 8 sites = 24 copies, taken as independent: σ² = 10 × 27 / 24 = 11.25, so 1125 shots at 10% and 125 at 30%. If the sites of a color were fully correlated, σ² = 90 and 9000 shots. First result: 125 × (288,535.5 × 1 µs + 0.1 ms) = 36.1 s. Campaign: L5 = 2, 3, 4 at 1125 shots each, each on its own register (149, 197, 250 LQ) at its own tolerance (1.586e5, 2.391e5, 2.885e5 T). L5 = 2 has F* below 10 and is charged its depth-limited wall. Total 794.2 s. ε_l = 0.1 / T = 3.47e-7 (chunked) to 3.72e-7.

**Why not the overlap operator in 1+1D** (`_model_2028`). The same single-particle architecture as 2033, built for the 1+1D Z3 kernel (`single_particle_query_Z3_1p1d`, `lift_cost`): one query is 40 Toffolis and 6 rotations, 391.6 T. At κ = 30 and δ = 10⁻² (κ the condition number α/Δ of the Wilson kernel, Δ its spectral gap), one application of the overlap Hamiltonian is 140 queries plus the lift, 5.62e4 T, and a ground-state preparation of 10 applications is 5.78e5 T, 2.0 times the domain-wall shot and 5.8 times the 10⁵ budget.

### 4.3 2033: overlap fermions by QSP, thermal state by a filter (`_model_2033`, lines 2636-3674)

**Qubits** (`_model_2033`). Fermions 4 spins × (2 colors + 2 singlets) × 27 = 432 (Q = 432 single-particle modes: 216 doublet + 216 singlet); gauge 3 × 27 × 6 = 486; Higgs 27 × (4 + 6) = 270; ancilla 47. The ancilla are itemized at the peak of the schedule:

- 5 held for the whole shot: readout control, QSP signal, amplification marker, and 2 linear-combination-of-unitaries (LCU) qubits over the parts of H;
- 15 held through one application: 2 lift-type qubits, the 10-qubit index register of color, species, spin and coordinates, the LCU qubit of h_ov, and the signal and real-part qubits of the sign polynomial;
- 5 for the term register of one query;
- 17 inside the link read: 3 direction flags, 6 unary-iteration temporaries, 5 for the copied link, 3 for the species gate that lets a singlet read the identity link;
- 5 for a CNOT fan-out of the shared control, which lets the link read feed ten factories.

**Sign-function degree** (lines 2696-2703). d_sgn = ceil(κ ln(1/δ_sgn)) = ceil(30 × ln 10³) = 208, with κ = α/Δ and α = 2D + |D − m_0| = 7.5 the normalization of the H_W block encoding.

**One query of the single-particle Wilson kernel** (`single_particle_query_2O`, lines 614-662). An LCU of 4D + 1 = 13 unitaries (the on-site term, and a Dirac and a Wilson hop per direction and orientation) on a 5-qubit term register (PREPARE loads the term weights into that register; SELECT applies the chosen term). SELECT walks the sites by unary iteration (`Babbush_PRX_2018`), copies the addressed link, and applies the 2O color rotation to the color qubit of the index register. On a single qubit that multiplexer is 10 T and no Toffoli (`colour_multiplexer_index_2O`, lines 585-599; checked on all 48 elements in `test_2O_index_register_multiplexer_is_10_T`).

| item | Toffolis |
|---|---|
| direction flags (D − 1) | 2 |
| backward / forward / Dirac flags (D each) | 3 + 3 + 3 |
| controlled shifts mod 3 (2D × 2) | 12 |
| read pass, unary iteration D(L^D − 1) | 78 |
| link copy (b − 1) × D L^D, b = 6 | 405 |
| multiplexer ANDs on the orientation qubit 2(b − 1) | 10 |
| fix-up pass D(L^D − 1) | 78 |
| projector on the term register | 4 |
| singlet species gate on the link read (a singlet reads the identity) | 3 |
| total | 601 |

Plus 24 direct T (multiplexer and inverse 20, controlled-H in PREPARE 4) and 6 rotations (PREPARE and inverse 4, controlled QSP phase 2). The link read (read, copy, fix-up) is 561 of the 601 Toffolis and 89% of the query's T. A gate-level check of SELECT against the covariant Wilson kernel is `test_single_particle_select_reproduces_the_covariant_wilson_kernel`.

**One application** of ψ†h_ov ψ / 2Q (lines 2753-2780, `_price_sp` lines 2783-2810):
- 417 queries: 209 for sgn(H_W) in h_ov and 208 for the projector (1 − sgn(H_W))/2 of the projected Yukawa;
- the lift to Fock space (`lift_cost`): two selected-Majorana unitaries over 2Q = 864 strings each, 2 × 863 = 1726 Toffolis, 12 T and 6 rotations for the uniform preparation over the three coordinates mod 3;
- the reflection of the outer QSP on the 19 block-encoding ancilla: 18 Toffolis and 1 rotation;
- the Higgs vertex, once per application and outside the sign function: 27 group multiplications U_x at 392 T each (56 Toffolis, `GROUPS["2O"].primitives["U_mul"]`, arXiv:2312.10285) and 2160 SELECT Toffolis (80 strings per site: the eight doublet-singlet bilinears, two Pauli strings each, × the 5-term binary expansion of ρ).

**Step count** (`trotter_state_dependent_steps`, lines 730-765). Second-order Trotter steps. The nested-commutator norms are replaced by their standard deviations in the thermal state (Alves, Lamm, Liu, FERMILAB-PUB-26-0397-T). These are evaluated at weak coupling on the 156 transverse oscillators of 3^3 (3 colors × 2 polarizations × 26 momenta) at T a = 0.5, giving Λ_sd = 20.25 a⁻³ and N = ceil(sqrt(Λ_sd t³ / ε)) = 450 steps for t = 10a, ε = 0.1.

**Applications per step** (`jacobi_anger_order`, `dov_per_step`). The normalization is λ = Q(2 + yρ_max) = 1296 with Q = 432 (author estimate 2026-10-10: y = 1, ρ_max a = 1; `yukawa_coupling_y`, `higgs_rho_max_lat`, switch `count_yukawa_normalization`; band yρ_max = 0.3-2 gives λ = 994-1728, `yukawa_norm_factor_band` 1.15-2.0). The Jacobi-Anger order at x = λ dt = 1296 × 10 / 450 = 28.8 with truncation error 10⁻² / 450 per step: 43 (25 at Q = 216). Evolution: 450 × 43 = 19,350 applications. The order is the application count because the block encoding is self-inverse: one CNOT from the term-type bit onto the orientation bit before SELECT swaps each hop term with its Hermitian conjugate, so SELECT is Hermitian and the LCU unitary squares to the identity with the same block (derived 2026-10-09, `test_block_encoding_is_self_inverse_with_one_cnot`); without it the count would double.

**Thermal state.** The filter e^(−βH/2) is a polynomial in H/λ, so βλ = λ / (T a) = 2592 and d_β = round(sqrt(2592 ln 10⁴)) = 155 applications per call (109 at Q = 216). Eight rounds of amplitude amplification call the filter 2 × 8 + 1 = 17 times: 2635 applications.

**Tolerance and shot.** Each application has 417 × 6 + 6 + 1 = 2509 rotations; over 19,350 + 2635 = 21,985 applications that is 55,160,365, so ε_rot = 1.346e-5 and 27.808 T per rotation. Then

- c_sp = 601 × 7 + 24 + 6 × 27.808 = 4,397.8 T per query,
- application = 417 × 4,397.8 + 12,260.8 (lift) + 160.8 (reflection) + 25,704 (Higgs) = 1,872,027.2 T,
- itemized shot = 21,985 × 1,872,027.2 = 4.11565e10 T; since 2026-10-09 (batch 5 item 12, `count_gauge_steps_and_reflections`) the shot also carries the gauge terms of the 450 steps (5.065e5 T per step: the Kogut-Susskind multiplicities of arXiv:2312.10285 with the group Fourier transform of arXiv:2408.00075, at the shot's own tolerance; 2.279e8 T) and the 16 amplification reflections (2 × 1188-controlled NOTs at 2n Toffolis, arXiv:2407.17966; 2.661e5 T). Since 2026-11-14 it also carries the counting term of the Chern-Simons readout (4.830e6 T per step, 2.174e9 T),
- **shot = 4.35584e10 T**, 43.6 times the 10⁹ budget; 83% evolution, 5% counting term, 11% thermal state (filter and reflections). Over the Yukawa-weight band the shot is 3.6e10-5.3e10 T. The Higgs terms of a step are not estimated.

In the primitive breakdown the query Toffolis are 3.857e10 T (89%), query rotations 1.53e9, the counting term 2.17e9, Higgs SELECT 3.32e8, the lift 2.66e8, the Higgs U_x 2.33e8, the gauge terms of the steps 2.28e8, direct T 2.2e8.

**The other two shots.** At t = 5a the same estimate gives 160 steps of 55 applications plus the thermal state, 11,435 applications and 2.2245e10 T (itemized plus the gauge and counting terms of 160 steps and the reflections). The condensate is read from the prepared state, so its shot is the 2635 filter applications alone, at its own tolerance (26.05 T per rotation), plus the reflections: 4.9214e9 T.

**Depth** (`sp_query_depth_2O`, `application_depth_2O`, lines 1243-1272). T-depth counted in 10 µs reaction layers per item of the query, with the read and fix-up walks serial. The gauge terms and reflections have no itemized depth and are taken at the itemized circuit's T per layer (the depth scales with the shot). With the fan-out the 10a shot has T-depth 3.597e9-3.628e9 and F* = 12.01-12.11; as itemized without it, F* = 5.57-6.32.

**Shots and wall** (`_model_2033`). The counting-field readout has a computed variance per shot of 44.6 at 10a and 104.3 at 5a (`ncs_counting_sigma2`), so the 10a test takes 44.6 / 0.3² = 495 shots and the 5a test 1159. The variance of 10² with 1111 and 5497 shots, used before 2026-11-14, is a record (`shots_first_r26`; the 5a ratio 4.947 comes from `ncs_lattice_background`, lines 839-909). Wall per shot: 43,558 s (10a), 22,245 s (5a), 4,921 s (condensate). First result 4.737e7 s = 1.50 yr (3.156e7 s per year in this module). Campaign: the first result plus 10³ condensate shots at each of 4-8 temperatures, 6.705e7-8.674e7 s = 2.1-2.7 yr, 0.42-0.55 of the five-year window. ε_l = 2.30e-12 (10a), 4.50e-12 (5a), 2.03e-11 (condensate).

### 4.4 Sensitivities and comparisons the model also computes

All are in `--intermediates` and none enters a headline.

- Step-count range 107 steps (only the phase of the fastest gauge mode held to ε) to 1274 (mean kept): 3.374e10-6.183e10 T. Worst-case commutator bound (`trotter_bound_steps`, lines 546-578; Λ = 21,060 a⁻³ at g² = 1): 14,513 steps, 2.729e11 T. Ch. 5's fixed step: 3.670e10 T. No step count brings the evolution below 2λt = 12,960 applications, 2.426e10 T (`n_dov_floor`; `test_2033_trotter_rule_switch_and_records`).
- Not self-inverse: 7.98e10 T (record). κ read as ‖H_W‖/Δ: d_sgn = 346, 7.03e10 T. κ = 10²: 1.37e11 T. κ = 10³-10⁴: 1.34e12-1.34e13 T.
- Thermal route: a Gibbs sampler estimated at the same application price, 1.46e13 / 7.65e13 / 4.59e14 T (low / central / high), 1.6e4 times the filter at the center. A typical reference state succeeds with probability e^(−275.9) (about 10⁻¹²⁰) on the free fermion sector, 416 of whose 432 modes lie above 2/β, which would need 6.3e59 amplification rounds (`typical_reference_tpq`).
- A second-quantized construction (the sign of the many-body operator ψ†H_Wψ rather than of the kernel, so not the chapter's Hamiltonian): 2.256e13 T per shot, recorded as `t_record_second_quantized`.
- Readout: the Hadamard test of the Kubo form needs relative variance 1.06e14 at 10a on the free-field background, so 1.17e15 shots at 30%, against the 44.6 of the counting-field readout.

## 5. What the paper prints

`resources.json` rows (the chapter's boxes and Table 1.1 read these), headline instances:

| key | 2028 | 2033 |
|---|---|---|
| `lq` | (202, 202) | (833, 833) |
| `t` | (74,472.5, 84,274.0) | (7.690e8, 7.690e8) |
| `t_box` (the box as printed) | (7.4e4, 8.4e4) | (7.7e8, 7.7e8) |
| `shots` | 759 | 1900 |
| `f_star` | (10.67, 17.71) | (7.80, 10.15) |
| `wall_first_result_s` | (3.85, 5.43) | (4.063e4, 5.892e4) |
| `wall_campaign_s` | (58.4, 84.1) | (1.930e6, 2.799e6) |

Other exports (`python -m estimates --chapter ch09`): 2028 ε_l 1.19e-6-1.34e-6, first result 49 shots, T-depth per signal shot 4,206-6,978, shot 75-111 ms; 2033 ε_l 1.30e-10, first result 40 shots, T-depth per shot 7.58e7-9.86e7. The retired instances: 2028 ε_l 3.47e-7-3.72e-7, 36.1 s first result and 794.2 s campaign, T-depth per shot 22,255-27,694, campaign floor wall 653-771 s; 2033 ε_l 2.30e-12, T-depth per 10a shot 3.597e9-3.628e9, campaign floor wall 5.51e7-7.18e7 s, and 21.2-27.5 factories to run the campaign in one year.

Table 1.1 prints, for Ch. 9: 202 LQ and 8e4 T (2028); 833 LQ and 8e8 T, 11-16 h and 22-32 d (2033). The 2028 box prints 202 LQ, 7.4e4 T (8.4e4 for the domain-wall control), 49 and 7.6e2 shots. The 2033 box prints 833 LQ, 7.7e8 T, 40 and 1900 shots, ε_l ≲ 1.3e-10. The boxes of the retired chapter printed, for 2028, 250 = 192 + 16 + 42, 2.7-2.9e5 T, ε_l ≲ 3.5e-7, 1.3e2 and 1.1e3 shots, 36 s and 13 min, and for 2033 1235 = 432 (216 doublet, 216 singlet) + 486 + 270 + 47, 4.9e9 T (condensate), ≳4.4e10 T (10a, 3.6-5.3e10 over the Yukawa-weight band) and 2.2e10 T (5a), ε_l ≲ 2.0e-11 / 2.3e-12 / 4.5e-12, 5.0e2 + 1.2e3 counting-field shots, ≳1.5 yr and ≳2.1-2.8 yr. Its rate-instance row printed 984 LQ, 1.4e10 T (20a), ε_l ≲ 7.0e-12, 2.1e3 shots and 0.57 yr.

Tests that pin the retired instances (`test_ch09_records.py`). The headline instances are pinned in `test_ch09_chiral_gauge.py`:

- `PUBLISHED_RECORD` is the box as printed: `test_published_is_the_box_as_printed`; the model lies within 10% of it: `test_both_boxes_reproduce`, `test_2033_hard_ops_matches_box`.
- 2028: `test_2028_lq_components_exact`, `test_2028_step_arithmetic_by_hand`, `test_2028_chunked_variant_by_hand`, `test_2028_hard_ops_is_the_printed_range` (268,995 and 288,535 exactly), `test_2028_ancilla_itemized`, `test_2028_shots_and_wall_time`, `test_r25_2028_schedule_tiers_and_exports` (depth, F*, 36 s, 13 min).
- 2033: `test_2033_lq_components_exact`, `test_2033_single_particle_query_itemized`, `test_2033_one_application_components`, `test_2033_trotter_steps_state_dependent`, `test_2033_jacobi_anger_applications_per_step`, `test_2033_dov_evolution_tpq_total` (4.3558399e10; itemized 4.1156518e10), `test_2033_eps_l_at_0p1_faults_per_shot`, `test_r24_condensate_arm_is_the_preparation_alone` (4.921423e9), `test_r25_short_time_shot_at_its_own_depth`, `test_r25_exports_2033`, `test_r25_two_tiers_2033` (1.50 yr, 2.1-2.7 yr), `test_2033_trotter_rule_switch_and_records` (the 2.4e10 floor).
- With the paper source present, the `test_text_*` tests of `test_ch09_chiral_gauge.py` check that the chapter's boxes and prose quote the headline numbers.

## 6. Circuit status

`docs/CIRCUIT_STATUS.md` lists the headline instances: no COMPILED, 11 SCALING, 2 CONJECTURE (the six-fermion terms of the ladder), no UNSOURCED. The retired instances have 6 COMPILED and 15 SCALING:

- **COMPILED.** 2028: the Hamming-weight adders of all four term groups (k − w(k) Toffolis per group, arXiv:1709.06648, 1902.10673). 2033: the 601 Toffolis and 24 direct T of the single-particle query, compiled here; the tests simulate SELECT at gate level on the 3^3 lattice and compare sampled columns with the covariant Wilson kernel.
- **SCALING, 2028.** The synthesized rotations of the four groups (the RUS fit at the circuit's tolerance; the spatial-hop string count comes from the derived Z3 hop rule).
- **SCALING, 2033.** The query rotations; the lift's Toffolis, direct T and rotations (counts derived here from the construction of arXiv:2607.28524); the outer QSP reflection and its rotation; the Higgs U_x (compiled in arXiv:2312.10285, but no controlled variant is compiled, so one U_x is the price of a controlled 2O action); the Higgs SELECT Toffolis; and, since 2026-10-09, the gauge terms of each Trotter step (Kogut-Susskind multiplicities with the group Fourier transform, estimated here) and the 16 amplification reflections (arXiv:2407.17966). The counting term of the Chern-Simons readout is SCALING since 2026-11-14.

## 7. Open items and limitations

- **Thermal reference state.** The 17 filter calls are a placeholder. A typical reference succeeds with probability about e^(−276) (10⁻¹²⁰) at 3^3 and β = 2a, 416 of the 432 free modes lying above 2/β; an amplified random basis state is biased; a Gibbs-like product reference does better but without control. The 2033 thermal preparation is conditional.
- **Filter normalization.** The filter is priced on the fermion block encoding only. The electric, magnetic and Higgs terms inside e^(−βH/2) raise the normalization above λ = 1296 and add their own cost; neither is counted. The weight of the projected Yukawa, yρ_max Q with y = 1 and ρ_max a = 1 (author estimate 2026-10-10, band 0.3-2), is counted in λ.
- **Chern-Simons readout.** The variance of 44.6 per shot at 10a belongs to the counting-field readout. A Hadamard test of the Kubo form against the free-field background has relative variance 1.06e14 at 10a (`ncs_hadamard_rel_var`, with the block-encoding normalization taken at its lower bound 9.23/a). The multiplicative renormalization of the rate operator is open.
- **Box size.** At g² = 1 and T a = 0.5 the box has L g² T = 1.5, where the classical sphaleron rate is suppressed about 730 times (431-2400 within the quoted errors) relative to large volume. No rate is claimed at 3^3; Higgs-mass matching and the location of T_c are open. The window t = 10a is marginal for the linear regime of Chern-Simons diffusion.
- **Step count.** 450 steps is the state-dependent estimate; the worst-case bound is 14,513. Keeping the common mean of the nested commutators, which only shifts a global phase, gives 1274 (`n_trotter_range`). T a = 0.5 is a choice (the chapter says T ~ T_c; `trotter_state_dependent_steps(3, 3, 10.0, 0.1, T)` gives 448-478 steps for T a = 0.15-1), g² = 1 enters only the worst-case bound, and the Higgs modes are not in the oscillator sum. The chapter estimates that they would add 15–20% and that the fermion terms change the count by about 1%; the model computes neither.
- **Counted since 2026-10-09 (author ruling, batch 5 item 12).** The gauge terms of each Trotter step (5.06e5 T, 0.6% of a step, `gauge_step_T`) and the amplification reflections (2.66e5 T per shot, `aa_reflection_T`) are in every current 2033 shot (`count_gauge_steps_and_reflections`; the r22-r25 records keep their totals). The Higgs terms of a step are not estimated. The block encoding is made self-inverse by one CNOT (derived 2026-10-09); without it the shot would be 7.98e10 T (record).
- **2028 ramp.** The diabatic error of the 20-step ramp is not estimated; the benchmark is meant to measure it. The step is taken first order (the chapter states no order). The quark mass m_f = 0 removes the wall-joining term; m_f ≠ 0 adds two groups of k = 24, +510 T per step (the `fifth_boundary` note), 4% of the unchunked step.
- **2028 shots.** 1125 shots treat the 24 site-color copies as independent (they share the link); full correlation within a color gives 9000.
- **Registers.** The 2028 register holds the chunked circuit; the unchunked one needs 399 LQ. F* ≥ 10 at 2028 needs three concurrent spatial-hop groups per slot, and at 2033 the five fan-out qubits; without them F* is 5.6-6.3 and every 2033 wall is 1.6-1.8 times longer.
- **Primitive counts.** The k − w(k) Toffoli count assumes adders uncomputed by measurement; a unitary uncompute doubles it. The adder depth ceil(2 log2 k) is a carry-save estimate. The 1+1D overlap comparison and the 2028 Z3 hop use string counts derived in this package, not compiled circuits.
- **Shared items** (`docs/OPEN_ITEMS.md`, last section): the fault budget counts T gates only; Clifford, idle, measurement and injection faults are excluded.

## 8. Conventions used

R-TOL is the 1% total synthesis error per shot and the per-circuit tolerance. The other conventions are Toffoli = 7 T for the retired instances and 4 T for the headline instances, the fault budget of 0.1 expected faults per shot, and the one-machine wall-time model (1 µs per T, 0.1 ms per shot, ten factories at a 10 µs reaction time, depth correction where F* < 10). All are report-wide conventions described in the top-level `README.md` and implemented in `estimates/common.py`. This module uses 3.156e7 s per year (`SEC_PER_YR`).
