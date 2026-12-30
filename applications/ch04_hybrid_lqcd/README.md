# Chapter 4: hybrid lattice QCD

Model: [`estimates/ch04_hybrid_lqcd.py`](../../estimates/ch04_hybrid_lqcd.py). Tests: [`estimates/tests/test_ch04_hybrid_lqcd.py`](../../estimates/tests/test_ch04_hybrid_lqcd.py).

## 1. What is estimated

Classical Monte Carlo produces the gauge configurations; the quantum computer evaluates one trace of the fermion matrix per configuration. It block-encodes the sparse staggered matrix, applies a QET/QSVT polynomial ($\log|x|$ or $1/x$), and reads out a trace. The register grows as $\log_2 V$, so the per-shot T-count, not the register width, is what binds. The model prices three instances.

- **2028 benchmark, $\log\det W$ on free staggered fermions at $V = 4^4$** (`_model_2028`). $W = M^\dagger M$, $m_0 = 0.4$, $K = 1$, periodic. The circuit is the free-fermion block encoding of arXiv:2407.13080 Sec. II.2 (9 nonzeros per column, a 4-qubit column register, one flag qubit), a QET of the shifted normalized logarithm at degree $d = 84$, and a Hadamard-test trace. The validation target is the exact answer $\log\det W = 150.55$ (`logdet_W`, computed from the plane-wave spectrum). The model also prices the gauged $V = 4^4$ circuit as a comparison, and it does not fit the budget.
- **2033 target, $\mathrm{Tr}\,M^{-1}$ on SU(3) staggered $V = 8^3\times 16$** (`_model_2033`). $N_f = 2+1$, $am = 0.04$, $\kappa \approx 10^2$. The block encoding is of $M$ itself at $D V\log_2 V$ T per query. QSVT applies $1/x$ at $d_\mathrm{inv} = 501$, and the readout is the block-encoding success probability $P = p_0^2\,am\,c$, $c = (1/V_F)\,\mathrm{Re\,Tr}\,M^{-1}$. The link data are loaded by three parallel unary-iteration subtrees, which are in the register, and their measured erasures are counted as measurement layers (card R9-ch04-07, 2026-12-28). A second row on the same register, the Banks-Casher mode number $\nu(\Lambda)/V_F$ at $a = 0.15$ fm, is the physics demonstration.
- **Co-design row (post-2033), $\mathrm{Tr}\,M^{-1}$ at $V = 24^3\times 48$, $\kappa \approx 10^3$** (`_model_codesign`). The same circuit at $d_\mathrm{inv} = 5\times 10^3$. It is the stage at $\epsilon_l \sim 10^{-12}$ whose target is the disconnected HVP. Its per-shot T is quoted before and after the required $2.6\times$ reduction, and the production lattice $48^3\times 96$ is costed alongside.

## 2. How to run

From the repository root:

```
python -m estimates --chapter ch04                    # assumptions, resources.json rows, per-era exports
python -m estimates --chapter ch04 --intermediates    # also every intermediate the model records
OMP_NUM_THREADS=2 python -m pytest estimates/tests/test_ch04_hybrid_lqcd.py -q
python applications/ch04_hybrid_lqcd/dump_assumptions.py   # the table of Section 3
```

`--chapter ch04` recomputes the model and writes nothing. It prints the 122 assumptions with their provenance, then the four rows this chapter contributes to `resources.json`. For each era it prints the headline LQ and T beside the values the paper prints (with an `ok` flag at the 2% tolerance), followed by shots, wall time, the required $\epsilon_l$, the T-depth and factory exports, the primitive breakdown and the model's notes. The intermediates (135, 158 and 92 keys for 2028, 2033 and the co-design row) appear with `--intermediates`.

The tests need `numpy` and `scipy` for the dense cross-check of the spectrum and for the two linear programs that reproduce $d = 84$ and the $d_\mathrm{inv}$ law (the two LP scripts in `estimates/apply_log/`), and for the recomputations of the stored outputs of Section 4.4. In this repository the run gives 40 passed and 16 skipped. The skipped tests first check the model's numbers and then check that the chapter prints them. Here the model checks run and pass, and the test is reported as skipped when it reaches the first chapter-text check. Section 5 says which numbers are pinned in each layout.

## 3. Assumptions

`dump_assumptions.py` reads `Assumptions()` from the live model and prints every field. The provenance tags are those of `estimates/common.py`. `cited` means a published source gives the value. `assumed` is a working assumption of this chapter. `stated-not-derived` is a number the chapter asserts without derivation. `uncited` is asserted with no source. The source and note columns are the code's own strings, verbatim. Short labels in them (R3, R7, SYN-BUDGET, E27 and the like) are the identifiers of author decisions recorded in the module docstring (H2, in the `hvp_site_variance` note, is a referee question; the comments of `_model_codesign` treat it). `appNN:line` is the code's pointer into the chapter. The line numbers are not kept in step with the .tex, so the quoted phrase in the note is the reliable locator. Finally, `txt:NNN` points into the text of arXiv:2407.13080. Rows are grouped by the section comments of the dataclass. "Used by" lists the era functions that read the field, so the conventions stored in one section but used everywhere (`p_f`, `t_gate_s`, `shot_overhead_s`) are visible.

Output of `python applications/ch04_hybrid_lqcd/dump_assumptions.py`:

122 fields: stated-not-derived 47, uncited 2, cited 22, assumed 51

#### Shared: lattice and formulation

| field | value | provenance | used by | source | note |
|---|---|---|---|---|---|
| `D` | 4 | stated-not-derived | 2028, 2033, codesign | app12:48 | D-dimensional Euclidean lattice; 4D (app12:200) |
| `n_s` | 1 | stated-not-derived | 2033 | app12:48 | n_s=1 for staggered fermions |
| `log_base` | 2 | stated-not-derived | 2028, 2033, codesign | app12:55,89 | 'we evaluate the gauged cost as D^2 V log_2 V' (R7); 1.7e6 at V=8192 = 16*8192*13 |
| `scaling_prefactor` | 1.0 | uncited | 2028, 2033, codesign | - | GAUGED circuit only: app12:55 'a working prefactor of one T per unit' of D^2 V log2 V; no compiled circuit and no citation for the prefactor. Rework on record, value kept (card R4-ch04-N10, 2026-12-21): applications/ch04_hybrid_lqcd/block_encoding/gauged_be_prefactor.json counts the link load of two constructions. The linear combination of the 2D + 1 hop unitaries has subnormalization am + D = 4.04, the alpha_M of the chapter, and costs 0.31 to 2.5 units of D V log2 V per query on 8^3x16 for 1 to 8 link lookups per query (0.21 to 1.7 on 24^3x48). The sparse-access layout of the register (4 column and 4 color qubits) costs 5.6 units per query at subnormalization 32, which is 44 times the per-shot T of the model |
| `toffoli_convention` | and | cited | 2028 | arxiv_1709_06648; ruling R1 (H. Lamm 2026-12-20) | temporary AND at 4 T, uncomputed by measurement at 0 T; the last Toffoli of each C^nX ladder writes into a spare workspace qubit (was 'textbook', 7 T per Toffoli, ruling R5) |

#### 2028 benchmark: log det W, free staggered V = 4^4 (this section also holds the shot, wall-time and campaign conventions every era uses)

| field | value | provenance | used by | source | note |
|---|---|---|---|---|---|
| `L_2028` | 4 | assumed | 2028 | app12:26,110 | linear extent, periodic; V = L^D = 4^4 = 256 (app12:110). Ruling R7: the old V = 2^4 instance is degenerate (M = m0 x identity) |
| `m0_2028` | 0.4 | stated-not-derived | 2028 | app12:110 | bare mass m_0 = 0.4 |
| `K_2028` | 1.0 | cited | 2028 | arxiv_2407_13080 | txt:266-267 'The K coupling is typically set to one'; app12:110 'K=1' |
| `nnz_free_2028` | 9 | cited | 2028 | arxiv_2407_13080 | Sec. II.2, txt:323-324 'only nine nonzero entries in each row/column' = 2D+1; app12:111 |
| `column_qubits_2028` | 4 | cited | 2028 | arxiv_2407_13080 | Sec. II.1, txt:103-105 'l = 0-7 ... 8 <= l < 16', Fig. 1 draws l_0..l_3; reused for free fermions (txt:317-319). The paper's 'six qubits' (txt:349) is the U(1)-gauged matrix, 33 nonzeros |
| `be_flag_qubits_2028` | 1 | cited | 2028 | arxiv_2407_13080 | Figs. 2-3: the \|0> qubit the O_A y-rotations act on |
| `qet_signal_qubits_2028` | 1 | assumed | 2028 | - | QET signal qubit carrying the projector-controlled phases; the standard construction, not drawn in the paper |
| `mcx_workspace_2028` | 3 | assumed | 2028 | - | clean workspace for the Toffoli ladders: the 5-control projector AND needs 5-2 = 3; the 4-control shifts of O_c need 2 of the same 3 |
| `hadamard_qubits_2028` | 1 | assumed | 2028 | - | Hadamard-test ancilla. The Hadamard test is this chapter's choice; the paper's trace step is QME (Sec. III) |
| `n_qpe_2028` | 8 | assumed | 2028 | - | m = 8 QPE register on the QME upgrade path; the paper's example runs m = 6, 7, 8, 9 (txt:554) |
| `qme_sign_qubits_2028` | 1 | cited | 2028 | arxiv_2407_13080 | txt:592-594 'QME ... requires one additional qubit, which we shall label a' |
| `poly_shift_2028` | 0.5 | cited | 2028 | arxiv_2407_13080 | Sec. IV, txt:697-703 'it helps to shift the entire polynomial away from y = -1 ... A shift of 1/2 works well. This known shift can always be subtracted at the end of the calculation'; app12:100,113 |
| `target_rel_2028` | 0.01 | assumed | 2028 | - | relative error on log det W: guaranteed for the polynomial by the uniform tolerance, and resolved by the sampling as an rms error (app12:116-117; ruling 'SHIFT + 1%'; rms since R16) |
| `d_log_2028` | 84 | assumed | 2028 | - | LP-minimal degree, this work: smallest even d with uniform error <= 1.784e-3 on the shifted target log\|x\|/log(s/lambda_min) + 1/2 over [lambda_min/s, 1] and \|p\| <= 1 on [-1, 1], at lambda_min/s = 0.0370. Not in the paper |
| `d_log_lam_norm` | 0.037037037037037035 | assumed | 2028 | - | the lambda_min/s the LP degrees here were computed for; the model flags d as stale if the instance moves off it |
| `d_log_err` | 0.0016993 | assumed | 2028 | - | LP optimum at d = 84 with the shift: the uniform error reached |
| `d_log_err_below` | 0.001866 | assumed | 2028 | - | LP optimum at d - 2 = 82 with the shift: above the tolerance, so 84 is minimal |
| `d_shifted_tol_1e2` | 48 | assumed | 2028 | - | LP-minimal degree with the shift at tolerance 1e-2 (err(48) = 9.939e-3, err(46) = 1.104e-2); app12:100 |
| `d_unshifted_tol_1e2` | 112 | assumed | 2028 | - | LP-minimal degree WITHOUT the shift at tolerance 1e-2 (err(112) = 9.907e-3, err(110) = 1.026e-2): the round-B box before this ruling; app12:100 |
| `d_unshifted_2028` | 314 | assumed | 2028 | - | LP-minimal degree WITHOUT the shift at the tolerance 1.784e-3 (err(314) = 1.7704e-3, err(312) = 1.7945e-3): what the shift saves; app12:100,136 |
| `d_lp_at_lam016` | 36 | assumed | 2028 | - | record: LP-minimal degree at lambda_min = 0.16, no shift, tolerance 1e-2 (err 8.99e-3; err(34) = 1.011e-2): what the old 16+12 = 28 box was sized for |
| `d_lp_at_tol_1e3` | 510 | assumed | 2028 | - | record: LP-minimal degree at lambda_min/s = 0.0370, no shift, tolerance 1e-3: err(510) = 9.985e-4, err(508) = 1.0061e-3 |
| `d_fig12_paper` | (64, 70) | cited | 2028 | arxiv_2407_13080 | Fig. 12 caption, txt:644-647: total degree d = 64, 66, 68, 70 with d_r = 60, d = d_f + d_r (txt:686); the paper states NO lambda_min for it |
| `oc_shift_gates_2028` | (4, 8) | assumed | 2028 | - | controlled shifts in O_c: 8 as Fig. 1 draws them (add2 for +mu, sub2 for -mu); 4 when the +2mu and -2mu shifts, which coincide on L = 4, are merged |
| `oc_controls_2028` | (3, 4) | assumed | 2028 | - | controls per shift: the 4 column qubits as drawn; 3 when the sign bit is dropped by the merge |
| `oa_rotations_2028` | (2, 4) | assumed | 2028 | - | O_A at GENERIC angles: Fig. 2 draws two singly-controlled R_y. 4 synthesized rotations if each controlled R_y is 2 rotations + 2 CNOT; 2 if the pair is compiled as one multiplexed rotation. The model drops rotations whose angle is Clifford+T exact (R-TOL): at s = 2(m0^2+2K^2) theta_0 = 0, so both ends are 2 (oa_synthesized_rotations) |
| `projector_toffolis_2028` | 8 | assumed | 2028 | - | one controlled projector phase: the AND of the 5 block-encoding qubits (4 column + 1 flag) is computed onto the signal qubit by a 4-Toffoli ladder and uncomputed by 4 more |
| `and_tree_depth_2028` | 3 | assumed | 2028 | - | the 5-control AND onto the signal qubit is a 3-layer tree on the 3 workspace qubits; measurement uncompute is Clifford (T-depth 0). The tree is two ANDs in layer 1, one in layer 2 and one onto the signal qubit in layer 3: 4 ANDs in ceil(log2 5) = 3 layers. Was cited to factory.json, which is no longer on disk (referee round, 2026-12-21) |
| `meas_layer_s` | 1e-05 | assumed | 2028, 2033, codesign | arxiv_1905_09749; ruling H. Lamm 2026-12-20 | time of one layer of mid-circuit measurements with Clifford feed-forward (measured AND erasure), one reaction time; independent measurements in one layer count once (ruling 2026-12-20) |
| `circuit_t_depth_2028` | 7286.380709360452 | assumed | 2028 | circuits/ch04_logdet_staggered/counts.json variants.*.t_depth.commuting | COMPUTED: T-depth of the explicit 2028 circuit (both ends), 'commuting' ordering at the model's t_rot, erasures 0; the model's structural D_T is 7370 (1.2% above) |
| `circuit_reaction_depth_2028` | (7455.380709360451, 8095.190354680222) | assumed | 2028 | circuits/ch04_logdet_staggered/counts.json variants.*.reaction_depth.commuting | COMPUTED: reaction depth (T-depth + one layer per measured AND erasure) of the explicit 2028 circuit, merged and literal, 'commuting' ordering at the model's t_rot |
| `projector_rotations_2028` | 2 | assumed | 2028 | - | the phase rotation controlled on the Hadamard-test ancilla: 2 synthesized rotations + 2 CNOT. For even d the block-encoding queries need no control |
| `synth_to_poly_2028` | 0.1 | stated-not-derived | 2028 | ruling SYN-BUDGET (H. Lamm, 2026-09-29): EPS_SYN = 1e-2 stays the report-wide default; a circuit may set a tighter budget when its accuracy target needs one. Ch. 4 2028: eps_syn = 0.1 x the polynomial tolerance 1.784e-3 (app12:125) | synthesis budget of the 2028 circuit as a fraction of the polynomial tolerance: eps_syn = 0.1 x 1.784e-3 = 1.784e-4 per shot, tighter than the report-wide EPS_SYN = 1e-2 because the 1% guarantee on log det W rests on the polynomial tolerance; eps_rot = sqrt(eps_syn / N_rot) from the circuit's own rotation count (common.eps_rot_for). Replaces eps_syn = 1e-2 |
| `shot_variance` | 1.0 | stated-not-derived | 2028, codesign | ruling R16 (H. Lamm, 2026-10-01); app12:92 | per-shot variance of the +-1 Hadamard-test outcome, 1 - mu^2 <= 1; the bound 1 is used. Shots = Var/eps^2 at rms additive eps (the convention of Chs. 3 and 8). Replaces confidence delta = 1e-2 and ln(1/delta)/eps^2 |
| `eps_l_2028` | 1e-08 | cited | 2028 | DOE_RFI_2026 | app12:26: the RFI's eps_l=1e-8. The box prints the requirement 0.1/T instead (R3) |
| `t_cap_2028` | 100000.0 | cited | 2028 | DOE_RFI_2026 | app12:26,126: <=1e5 T per circuit |
| `t_gate_s` | 1e-06 | cited | 2028, 2033, codesign | app12:128 | 1 us per T-gate; convention in Ch. overview |
| `shot_overhead_s` | 0.0001 | assumed | 2028, 2033, codesign | - | per-shot overhead t0 ~ 0.1 ms (register init, final readout, decode), report rule, main-overview:48; as Ch. 8 shot_overhead_s. Wall = shots x (T x 1 us + t0), serial on ONE machine (ruling E27, 2026-10-02) |
| `campaign_horizon_yr` | 5 | stated-not-derived | 2033, codesign | app12:Requirements | 'Campaign horizon 5 years'. Serial time on one machine is compared with it; no machine count enters (ruling E27) |

#### 2028 comparison: the gauged V = 4^4 circuit (its levers are reused by the co-design row)

| field | value | provenance | used by | source | note |
|---|---|---|---|---|---|
| `lcu_saving` | (3, 10) | stated-not-derived | 2028, codesign | app12:97 | LCU-based block encoding, '3-10x' lower T-count, which the chapter calls a working range of its own. No derivation on record, card R4-ch04-N01, 2026-12-21. The cited paper (LCU_block_encoding_Dicke_2025, arXiv:2507.20887) counts CNOT gates of spin-chain Hamiltonians and reports more than an order of magnitude fewer CNOTs than conventional LCU (abstract, Figs. 8 and 9, Tables IV and V). It has no T-count and no staggered-fermion count. Its headline matches the upper end 10 in CNOTs only. Nothing in it gives the lower end 3 |
| `sublattice_saving` | 2 | cited | 2028, codesign | arxiv_2407_13080 | Sec. V, txt:755-760 'only half the matrix need be block-encoded, since the even and odd sub-lattices are completely independent' |

#### 2033 target: Tr M^-1 on 8^3x16, and the Banks-Casher demonstration row

| field | value | provenance | used by | source | note |
|---|---|---|---|---|---|
| `V_2033` | 8192 | stated-not-derived | 2033 | app12:144 | V=8^3x16 |
| `VF_box_2033` | 25000.0 | stated-not-derived | 2033 | app12:144 | 'V_F = N_c V ~= 2.5e4 per flavor' as printed (was 1.6e5; ch04-VF-8x8x8x16) |
| `Nc_2033` | 3 | stated-not-derived | 2033, codesign | app12:145 | SU(3) staggered |
| `Nf_2033` | 3 | stated-not-derived | 2033 | app12:145 | N_f=2+1 |
| `kappa_2033` | 100.0 | stated-not-derived | 2033, codesign | app12:146 | kappa ~ 1e2 (am ~ 0.04, m_pi ~ 600 MeV, near the strange mass; was m_pi ~ 300-400 MeV). The 600 MeV is the intermediate m_pi_2033_mev since card R4-ch04-N05, 2026-12-21 |
| `a_2033_fm` | 0.12 | stated-not-derived | 2033 | app12 2033 target | 'coarse staggered ensemble at a ~ 0.12 fm'. Printed before this card, not a model input |
| `hisq_am_s_012` | 0.0507 | cited | 2033 | arXiv:1303.1670 (HPQCD, HISQ N_f = 2+1+1) Table III, set 6 | valence strange mass in lattice units on the a = 0.12 fm physical-point HISQ ensemble (beta = 6.00, 48^3x64) |
| `hisq_aM_etas_012` | 0.41478 | cited | 2033 | arXiv:1303.1670 (HPQCD, HISQ N_f = 2+1+1) Table III, set 6 | eta_s mass in lattice units, 0.41478(4) |
| `hisq_a_fm_012` | 0.1212 | cited | 2033 | arXiv:1303.1670 (HPQCD, HISQ N_f = 2+1+1) Table IV, sixth row | a = 0.1212(6) fm for set 6 |
| `hisq_am_s_015` | 0.0628 | cited | 2033 | arXiv:1303.1670 (HPQCD, HISQ N_f = 2+1+1) Table III, set 3 | valence strange mass on the a = 0.15 fm physical-point HISQ ensemble (beta = 5.80, 32^3x48), for the Banks-Casher row |
| `hisq_aM_etas_015` | 0.50656 | cited | 2033 | arXiv:1303.1670 (HPQCD, HISQ N_f = 2+1+1) Table III, set 3 | eta_s mass in lattice units, 0.50656(6) |
| `hisq_a_fm_015` | 0.1509 | cited | 2033 | arXiv:1303.1670 (HPQCD, HISQ N_f = 2+1+1) Table IV, third row | a = 0.1509(8) fm for set 3 |
| `eps_poly_trace` | 0.0009118819655545162 | assumed | 2033 | - | tolerance at which the chapter calls the result the trace (app12:144, 'eps_poly ~ e^-7, d_inv ~ 700 and 1.4x the per-shot T'). The model records the bias bound it gives (poly_bias_bound_on_P_trace_tolerance, 3-6% against 23-45% at e^-5). The criterion that picks e^-7 is not on record: no derivation on record, card R4-ch04-N06, 2026-12-21 |
| `d_inv_eps_rel` | 0.006737946999085467 | assumed | 2033, codesign | - | uniform error of the 1/x polynomial relative to the peak of 1/x on [1/kappa, 1]: e^-5 = 0.674% (app12:147,169; ruling R11 ch04-dinv-500-1e4 B') |
| `d_inv_2033` | 501 | assumed | 2033, codesign | - | card R13-ch04-02 (2026-12-29): the odd degree itself, was the rounded 500. LP-minimal odd degree, this work: kappa ln(1/eps_rel) = 1e2 x 5 (apply_log/ch04_r11_lp_odd.py: err(501) = 3.334e-3 = 0.5 e^-5.01); app12:147 'd_inv = 500, the smallest degree ... (linear program, this work)' |
| `neighbor_box_2033` | 4 | stated-not-derived | 2033 | app12 1000-LQ box | '13 site + 4 column index + 4 color' (R3, 2026-10-02: the box block-encodes M, 2D+1 = 9 entries; was 6, the M^dag M count) |
| `n_qpe_2033` | 12 | stated-not-derived | 2033 | app12:152 | 12 QPE |
| `n_anc_2033` | 50 | stated-not-derived | 2033 | app12:152 | ~50 ancilla (BE workspace + phase loader + QME) |
| `eps_2033` | 0.01 | stated-not-derived | 2033, codesign | app12 1e4-LQ paragraph | eps=1e-2 rms per configuration (R16): the Hadamard-test target the 1000-LQ box used before R3; kept as the 1e4-LQ rung's inherited shot plan (1e4 per configuration) |
| `n_cfg_2033` | 100 | stated-not-derived | - | retired 2033 plan (R3) | ~1e2 configurations; informational since R3 |
| `be_D_power_M` | 1 | stated-not-derived | 2033, codesign | ruling R3 (H. Lamm, 2026-10-02); shot audit ch04 needs_author 4 | the Tr M^-1 rungs block-encode M, 2D+1 = 9 entries per column: D V log2 V per query. D^2 V log2 V (33 entries of M^dag M) stays for the gauged 4^4 log det |
| `L_s_2033` | 8 | stated-not-derived | 2033 | app12 1000-LQ box | V = 8^3 x 16, spatial extent |
| `L_t_2033` | 16 | stated-not-derived | 2033 | app12 1000-LQ box | V = 8^3 x 16, temporal extent (antiperiodic for the free c) |
| `am_2033` | 0.04 | stated-not-derived | 2033 | ruling R3; shot audit ch04 change (1) | bare mass am ~ 0.04: kappa = (4 + am)/am ~ 1e2 at subnormalization 4 + am (am = 4/99) |
| `condensate_interacting_2033` | 0.09785663087123708 | assumed | 2033 | applications/ch04_hybrid_lqcd/condensate/quenched_condensate_b585.json | COMPUTED: the interacting end of c = (1/V_F) Re Tr M^-1 at am = 0.04 is c_mean of the quenched beta = 5.85 record, the value of condensate_quenched_2033 (card R4-ch04-N10-F2, accepted 2026-12-22, option b). It was 0.08, the 'up to 0.08' of a shot audit that is no longer on disk and had no derivation (card R4-ch04-N10, 2026-12-21). Quenched links, 3 configurations, so an estimate for the N_f = 2+1 ensemble the row names. The free end is computed here |
| `condensate_quenched_2033` | 0.09785663087123708 | assumed | 2033 | applications/ch04_hybrid_lqcd/condensate/quenched_condensate_b585.json | COMPUTED: c = (1/V_F) Re Tr M^-1 of the model's thin-link matrix at am = 0.04 on quenched SU(3) Wilson links, 8^3x16, beta = 5.85 (a = 0.123 fm from r0 = 0.5 fm). Mean of 3 configurations (0.103, 0.100, 0.091), error of the mean 0.004. It is 3.6 times the free value and 1.22 times the 0.08 the model carried until 2026-12-22. Quenched links, so an estimate for the N_f = 2+1 ensemble the row names, not its value. The record of card R4-ch04-N10, 2026-12-21. Since card R4-ch04-N10-F2 condensate_interacting_2033 holds the same value and the exported numbers read that field, not this one |
| `sigma_max_quenched_2033` | 2.2410168869942857 | assumed | 2033 | applications/ch04_hybrid_lqcd/condensate/quenched_condensate_b585.json | COMPUTED: the largest singular value of M on the same 3 configurations, against the bound 4 + am = 4.04 that sets kappa. Record only (card R4-ch04-N10, 2026-12-21) |
| `bc_modes_quenched` | (109.33333333333333, 228.66666666666666) | assumed | 2033 | applications/ch04_hybrid_lqcd/condensate/quenched_condensate_b575.json | COMPUTED: singular values of the thin-link M below Lambda = 0.10 and 0.15 per configuration on quenched SU(3) Wilson links, 8^3x16, beta = 5.75 (a = 0.152 fm from r0 = 0.5 fm), am = 0.04. Mean of 3 configurations (118, 94, 116 and 238, 210, 238). The Banks-Casher row assumes 18 and 27. The bare thin-link condensate is larger than the MS-bar value the row uses. Quenched links. Record only (card R4-ch04-N04, 2026-12-21) |
| `prefactor_lcu_2033` | (0.31339205228365385, 2.492412860576923) | assumed | 2033 | applications/ch04_hybrid_lqcd/block_encoding/gauged_be_prefactor.json | COMPUTED: T per query of M in units of D V log2 V on 8^3x16 for the linear combination of the 2D + 1 hop unitaries, with 1 and 8 link lookups per query (3 lookups: 0.94), subnormalization 4.04. Record beside scaling_prefactor = 1, which no count reads from here (card R4-ch04-N10, 2026-12-21) |
| `prefactor_sparse_access_2033` | 5.553739107572115 | assumed | 2033 | applications/ch04_hybrid_lqcd/block_encoding/gauged_be_prefactor.json | COMPUTED: the same for the sparse-access encoding the register describes (one lookup over 589824 addresses), at subnormalization subnorm_sparse_access_2033. Record only (card R4-ch04-N10, 2026-12-21) |
| `subnorm_sparse_access_2033` | 32.0 | assumed | 2033 | applications/ch04_hybrid_lqcd/block_encoding/gauged_be_prefactor.json | COMPUTED: 2^m times the largest entry 1/2 of M, with m = 6 slot qubits (4 column, 2 color), arXiv:2203.10236 Theorem 4.1. The degree d_inv grows with it, by 32 / 4.04 = 7.9 (card R4-ch04-N10, 2026-12-21) |
| `prefactor_lcu_codesign` | (0.2071047921403354, 1.6567161520942004) | assumed | codesign | applications/ch04_hybrid_lqcd/block_encoding/gauged_be_prefactor.json | COMPUTED: as prefactor_lcu_2033 on 24^3x48. The prefactor falls as 1 / log2 V because a lookup over D V addresses costs 4 D V T gates (card R4-ch04-N10, 2026-12-21) |
| `peak_norm_2033` | 0.5 | assumed | 2033, codesign | - | QET polynomial normalized to 1/2 at sigma_min (the 0.5 e^-5 tolerance of the uncertainty row); P = f^2 am c (shot audit readout lever 1) |
| `rel_first_2033` | 0.3 | stated-not-derived | 2033 | ruling R1 (H. Lamm, 2026-10-02) | first result at 30% statistical error |
| `n_cfg_first_2033` | 1 | stated-not-derived | 2033 | ruling R1; shot audit ch04 minimal_first_result | one configuration |
| `rel_campaign_2033` | 0.2 | stated-not-derived | 2033, codesign | ruling R3 | campaign: 20% relative against the classical value |
| `n_cfg_campaign_2033` | 3 | stated-not-derived | 2033 | ruling R3 '1-3 configurations' | three priced, the top of 1-3 |
| `parallelism_2033` | (4, 4) | assumed | 2033 | applications/ch04_hybrid_lqcd/link_load/unary_iteration_depth.json | COMPUTED: F* = N_T / D_T = 4.000 for a single unary-iteration (QROM) tree. The load is L - 1 temporary ANDs in sequence (arXiv:1805.03662 Sec. III.A), each 4 T at T-depth 1 and erased by measurement (arxiv_1709_06648 Fig. 3), so N_T = 4L - 4 and D_T = L - 1. Counted on the explicit gate list for 2 to 12 address bits and for the 17 bits of 8^3x16, in both depth orderings (card R4-ch04-N02, 2026-12-21. Was cited to factory.json, which is no longer on disk). Since card R9-ch04-07 (2026-12-28) the counted 2033 load is link_subtrees_2033 parallel subtrees. The single tree is the comparison load of the load-options figure and sets subtrees_for_baseline. A multiplexed rotation on the flag qubit would be F* = 1 (every T on the critical path), but its synthesized rotation per link exceeds the T counted, so that end is dropped (RV1118-4d; was (1, 4)). Ratio-preserving: D_T = N_T / F*, carried to the D V log2 V count |
| `subtree_lq` | 34 | assumed | 2033 | applications/ch04_hybrid_lqcd/link_load/unary_iteration_depth.json | LQ per parallel unary-iteration subtree, F* ~ 4k for k subtrees. Included in the register since card R9-ch04-07 (2026-12-28), link_subtrees_2033 of them. The 34 came from factory.json, which is no longer on disk. Rework on record, value kept (card R4-ch04-N03, 2026-12-21): the explicit layout at 17 address bits has 33 LQ per subtree (17 for a copy of the address, 16 unary-iteration ancillas), or 35 if each subtree also holds a copy of the control. Three subtrees are 99 to 105 LQ against 102 here, at F* = 12.0 (N_T 524408, D_T 43706) |
| `link_subtrees_2033` | 3 | stated-not-derived | 2033 | ruling on card R9-ch04-07, option a (H. Lamm, 2026-12-28) | the counted 2033 link load is three parallel unary-iteration subtrees, each walking one slice of the address range with its own copy of the address. Their qubits are in the register (subtree_lq each) and their measured erasures are counted as measurement layers. Until then the count was a single tree at F* = 4 with no measurement layer, and the subtrees were an option outside the register |
| `subtree_load_t_2033` | 524408 | assumed | 2033 | applications/ch04_hybrid_lqcd/link_load/unary_iteration_depth.json | COMPUTED: N_T of three subtrees with own address copies at the 17 address bits of 8^3x16 (summary.t_count_three_subtrees). With subtree_load_t_depth_2033 it gives F* = 11.9985, printed 12. Card R9-ch04-07, 2026-12-28 |
| `subtree_load_t_depth_2033` | 43706 | assumed | 2033 | applications/ch04_hybrid_lqcd/link_load/unary_iteration_depth.json | COMPUTED: T-depth of the same gate list, in both depth orderings (summary.t_depth_three_subtrees) |
| `subtree_load_reaction_depth_2033` | 87412 | assumed | 2033 | applications/ch04_hybrid_lqcd/link_load/unary_iteration_depth.json | COMPUTED: reaction depth D_R = D_T + D_M of the same gate list, with one layer per measured AND erasure, in both depth orderings (summary.reaction_depth_three_subtrees). It is twice the T-depth. Carried to the D V log2 V count as the ratio D_R / N_T. Card R9-ch04-07, 2026-12-28 |
| `tree_reaction_over_t_depth` | 2.0 | assumed | 2033, codesign | applications/ch04_hybrid_lqcd/link_load/unary_iteration_depth.json | COMPUTED: D_R / D_T of a single unary-iteration tree: 30, 510, 8190 and 262142 layers against 15, 255, 4095 and 131071 at 4, 8, 12 and 17 address bits (summary.reaction_over_t_depth_single_tree). The next AND into an ancilla waits for the measured erasure of that ancilla. Read by the single-tree comparison at 2033 and by the unary-iteration end of the post-2033 row (card R9-ch04-07, 2026-12-28) |
| `rotation_reaction_over_t_depth` | 1.0 | assumed | 2033, codesign | applications/ch04_hybrid_lqcd/link_load/unary_iteration_depth.json | COMPUTED: D_R / D_T of the multiplexed rotation, which has no AND and no erasure (summary.reaction_over_t_depth_multiplexed_rotation). Card R9-ch04-07, 2026-12-28 |
| `bc_a_fm` | 0.15 | stated-not-derived | 2033 | app12 Banks-Casher paragraph; ruling R7 | coarse a = 0.15 fm variant (MILC HISQ class) |
| `bc_hbarc_gev_fm` | 0.1973 | cited | 2033 | PDG | hbar c = 0.1973 GeV fm |
| `bc_sigma_third_gev` | 0.27 | cited | 2033 | arXiv:2111.09849 (FLAG 2021) Eq. (112) | Sigma^(1/3) = 272(5) MeV for N_f = 2+1, MS-bar at 2 GeV. The model carries 270. The cut Lambda is a bare lattice eigenvalue, so Lambda Sigma carries a renormalization factor that is not included. The only computed check is quenched: bc_modes_quenched has 6.1-8.4x the modes of this row, outside the 2x band on P (bc_p_uncertainty). Cards R4-ch04-N04 and N10, 2026-12-21 |
| `bc_tastes` | 4 | stated-not-derived | 2033 | app12 Banks-Casher paragraph | 4 staggered tastes |
| `bc_p_uncertainty` | 2.0 | assumed | 2033 | - | app12 Banks-Casher paragraph: 'P is uncertain by about 2x' in the 1.2 fm box (epsilon-regime, random-matrix matching). Author ruling 2026-10-09 ('put some bands'): printed as a band on the row's shots and walls, which scale as 1/P; no ensemble value is sought |
| `bc_lambda_lo` | 0.1 | stated-not-derived | 2033 | app12 Banks-Casher paragraph | Lambda = 0.10 (lattice units), d = 640 |
| `bc_lambda_hi` | 0.15 | stated-not-derived | 2033 | app12 Banks-Casher paragraph | Lambda = 0.15 (lattice units, 197 MeV), d = 430 |
| `bc_d_lambda_lo` | 640 | assumed | 2033 | applications/ch04_hybrid_lqcd/step_filter/step_filter_lp.json | step-filter degree at Lambda = 0.10, from the study that is no longer on disk. Its transition width and tolerance are not on record, so the degree has no derivation on record (card R4-ch04-N04, 2026-12-21). The rebuilt filter LP gives, at d = 640, uniform error 1.04e-2 for a transition band of +-20% of Lambda and 4.4e-3 for +-25% |
| `bc_d_lambda_hi` | 430 | assumed | 2033 | applications/ch04_hybrid_lqcd/step_filter/step_filter_lp.json | step-filter degree at Lambda = 0.15, as bc_d_lambda_lo. The rebuilt filter LP gives, at d = 430, uniform error 1.01e-2 for +-20% of Lambda and 4.2e-3 for +-25% (card R4-ch04-N04, 2026-12-21) |
| `bc_n_cfg` | 5 | stated-not-derived | 2033 | app12 2033 target, Banks-Casher row | 5 configurations; gauge variance of nu ~ nu per config |
| `eps_l_2033` | 1e-10 | stated-not-derived | 2033 | app12:154 | eps_l ~ 1e-10 |
| `t_cap_2033` | 1000000000.0 | cited | 2033, codesign | DOE_RFI_2026 | app12:156: ~1e9 hard-op envelope |
| `V_16x4` | 65536 | stated-not-derived | 2033 | app12:22 | '87 LQ at V=16^4' |
| `V_128x4` | 268435456 | stated-not-derived | 2033 | app12:22 | '99 LQ at V=128^4' |

#### Co-design row (post-2033): Tr M^-1 on 24^3x48 (p_f here is the fault convention of every era)

| field | value | provenance | used by | source | note |
|---|---|---|---|---|---|
| `p_f` | 0.1 | stated-not-derived | 2028, 2033, codesign | app12:180 | <=0.1 expected fault per shot (app12:94: p_f/eps_l); report-wide convention by ruling R3 (2026-09-28) |
| `eps_l_codesign` | 1e-12 | stated-not-derived | codesign | app12:180 | eps_l ~ 1e-12 |
| `V_codesign` | 663552 | stated-not-derived | codesign | app12:180 | V ~ 24^3x48 |
| `kappa_codesign` | 1000.0 | stated-not-derived | codesign | app12:180 | kappa ~ 1e3 (am = 0.004, heavier than physical light quarks) |
| `am_light_physical` | (0.0012, 0.00184) | cited | codesign | arXiv:1212.4768 (MILC, HISQ N_f = 2+1+1) Table IV | bare light-quark mass in lattice units on the physical-point HISQ ensembles: 0.00184 at a ~ 0.12 fm (beta = 6.00, 48^3x64) and 0.0012 at a ~ 0.09 fm (beta = 6.30, 64^3x96). kappa = (4 + am) / am is 2.2e3 and 3.3e3, the '2-3e3' of app12:186 (kappa_physical_light). HISQ masses. The model's thin-link matrix has its own bare mass at the physical point, which is not on record. Card R4-ch04-N07, 2026-12-21 |
| `d_inv_codesign` | 5000.0 | assumed | codesign | - | kappa ln(1/eps_rel) = 1e3 x 5 at the 2033 tolerance: the LP law, extrapolated (the LP runs out of memory near d ~ 5e3); app12:33,182 'd_inv ~= 5e3' (R11; was 1e4) |
| `per_shot_reduction` | 2.6 | stated-not-derived | codesign | app12 1e4-LQ paragraph | 'cut the per-shot T by at least 2.6x' (R3 reprice at D V log2 V, 2026-10-02: 2.567e11 / 1e11; was 10.3x at D^2 V log2 V, E19 P1) |
| `parallelism_codesign` | (1, 4) | assumed | 2033, codesign | applications/ch04_hybrid_lqcd/link_load/unary_iteration_depth.json | COMPUTED: the two loads of the link data. F* = 1.000 for a multiplexed rotation on the flag qubit (every T on the critical path) and F* = 4.000 for unary iteration, counted on the explicit gate lists (card R4-ch04-N09, 2026-12-21. Was cited to factory.json, which is no longer on disk). LCU keeps the PREP+SELECT unary-iteration form, so F* does not change. Since card R9-ch04-07 (2026-12-28) the wall of the unary-iteration end holds its measured erasures (tree_reaction_over_t_depth), and the low end is also the multiplexed-rotation comparison of the 2033 load-options figure. This row keeps a single tree. Parallel subtrees are not counted here |
| `synth_to_poly_2033` | 0.1 | stated-not-derived | 2033, codesign | ruling SYN-BUDGET (H. Lamm, 2026-09-29): EPS_SYN = 1e-2 stays the report-wide default; a circuit may set a tighter budget when its accuracy target needs one. Ch. 4 2028: eps_syn = 0.1 x the polynomial tolerance 1.784e-3 (app12:125) extended to the 1000-LQ and 1e4-LQ rungs (author, E19 P1) | total synthesis error = 0.1 x the polynomial error 0.5 e^-5 = 3.369e-3 on the normalized trace (peak of 1/x = 1/2), i.e. 3.369e-4 = 0.067% of the peak; app12:155,162. Informational: the SCALING count has a unit prefactor, so no hard_ops change |
| `V_production` | 10616832 | stated-not-derived | codesign | app12:180 | physical-mass 48^3x96 |
| `n_cfg_production` | 1000.0 | stated-not-derived | codesign | app12:196 | 'x 1e3 production cfg' |
| `subroutine_calls_box_1e4` | 10000000.0 | stated-not-derived | codesign | app12:188 | '~1e7' (1e4 shots/cfg x 1e3 production cfg); R16 rms, was 4.6e7. The 1e4 per configuration is the retired eps = 1e-2 plan. Tied to a precision since card R4-ch04-N09, 2026-12-21: 20% on P on one 24^3x48 configuration at the free-field c takes 9.9e6 shots (shots_per_cfg_20pct_free_c), so 1e7 shots are one configuration at the 2033 precision |
| `hvp_site_variance` | 1.0 | assumed | codesign | - | referee H2 (2026-10-04): gauge variance per site of the local one-link current term <x\|Gamma M^-1\|x>, order one; not measured. Sets the noise-matched disconnected-HVP shot count (central value) |
| `hvp_site_variance_band` | (0.5, 2.0) | assumed | codesign | - | author ruling 2026-10-09 ('put some bands'): the site variance is printed as a band 1/2-2 about the order-one central value; the shot count scales as 1/variance. No ensemble value is sought |
| `n_qpe_codesign` | 12 | stated-not-derived | codesign | app12:180 | '12 QPE', carried from the 1000-LQ box (app12:152) |
| `n_anc_codesign` | 50 | stated-not-derived | codesign | app12:180 | '~50 ancilla', carried from the 1000-LQ box (app12:152) |

#### Informational: outside every per-shot count

| field | value | provenance | used by | source | note |
|---|---|---|---|---|---|
| `qsp_phase_eps` | 0.0001 | uncited | 2033 | - | no synthesis tolerance stated for the phase loader (app12:100); 1e-4 is the value this informational figure carried before R-TOL (there is no longer a fixed report-wide tolerance; R-TOL would set it from the loader's own rotation count); NOT in the chapter's per-shot T and not printed |

## 4. How the numbers are built

Sections 4.1 to 4.3 and Section 5 were written on 2026-10-02 and predate the rulings of 2026-11-18 to 2026-12-20 (one more ancilla per register, $F^* = 4$ only at 2033, the AND convention). Their line numbers and some of their values are out of date. The commands of Section 2 print the live values. The register, depth and wall paragraphs of Sections 4.2 and 4.3 and the tables of Section 5 were brought up to card R9-ch04-07 on 2026-12-28. Sections 4.4 and 4.5 are current. All line numbers refer to `estimates/ch04_hybrid_lqcd.py`. Values below are the model's own outputs (`python -m estimates --chapter ch04 --intermediates`), shown to four figures.

### 4.1 2028: $\log\det W$, free staggered, $V = 4^4$ (`_model_2028`, lines 673-937)

**The matrix (lines 680-690).** `free_W_spectrum` (605-614) diagonalizes Eq. 24 of arXiv:2407.13080 by plane waves, $\lambda = m_0^2 + K^2\sum_\mu \sin^2(2\pi n_\mu/L)$. It gives $\lambda_\mathrm{min} = 0.16$, $\lambda_\mathrm{max} = 4.16$, $\kappa = 26$ and $\log\det W = \sum \log\lambda = 150.5528$. The tests rebuild $M$ and $W$ from plain lists, independently of the model, and check the sparsity, the spectrum and this value (with a dense numpy cross-check). The circuit block-encodes $W/s$, and `be_subnormalization` (617-623) takes the smallest $s$ for which the $O_A$ angles of Eqs. 25-26 exist, $s = \max(2(m_0^2 + DK^2/2),\ 2^c K^2/4) = 4.32$. The QET therefore sees $\lambda_\mathrm{min}/s = 0.0370$. Two terms are restored classically: $V\log s = 374.59$ is added back, and the shift term $V\log(s/\lambda_\mathrm{min})\times\tfrac12 = 421.87$ is subtracted.

**Register (692-699).** 8 site + 4 column + 1 flag + 1 QET signal + 3 workspace + 1 Hadamard-test ancilla + 1 repeat-until-success ancilla = **19 LQ**. The workspace is what the 5-control projector AND needs ($5 - 2 = 3$). On the QME route the Hadamard ancilla is replaced by a copy of the site register (8), an 8-qubit QPE register and one sign qubit, which gives 35.

**Accuracy target (702-707, 751-763).** The polynomial tolerance is the one that guarantees 1% on $\log\det W$:

$$\mathrm{tol} = \frac{0.01\,|\log\det W|}{V\log(s/\lambda_\mathrm{min})} = 1.784\times10^{-3}.$$

$d = 84$ is the smallest even degree whose minimax error on the shifted target $\log|x|/\log(s/\lambda_\mathrm{min}) + \tfrac12$ is within it: the LP error is $1.6993\times10^{-3}$ at 84 and $1.8660\times10^{-3}$ at 82. The test `test_2028_lp_degree_is_minimal` reruns the LP. The resulting error budget on $\log\det W$ is polynomial $\le 1.5055$ (1%), sampling 1% rms at $\varepsilon = \mathrm{tol}$, and synthesis $0.1506$ (0.1%), a combined worst case of 2.1%. Without the shift the same tolerance needs $d = 314$ and $4.31\times10^4$-$6.32\times10^4$ T per shot, still under the cap at 3.8x the T.

**Per-shot T (701-742; the inner function `circuit` is 713-723).** The two ends of the band are two circuits, and each sets its own synthesis tolerance from its own rotation count.

| piece | merged / multiplexed end | literal end (as Figs. 1-2 draw it) | where |
|---|---|---|---|
| $O_c$ controlled shifts per query | 4 shifts x $C^3X$ (3 Toffolis, 2 ANDs) = 12 Toffolis, 8 ANDs | 8 shifts x $C^4X$ (5 Toffolis, 3 ANDs) = 40 Toffolis, 24 ANDs | `shift2_toffolis`, `shift2_ands`, `common.mcx_toffoli_count` ($2n-3$) |
| $O_A$ synthesized rotations per query | 2 | 2 | `oa_angles` 626-631, `oa_synthesized_rotations` 640-646 |
| projector phase, $d = 84$ of them | 8 Toffolis (4 ANDs) + 2 rotations | same | assumptions `projector_toffolis_2028`, `projector_rotations_2028` |

On L = 4 the $+2\hat\mu$ and $-2\hat\mu$ shifts land on the same site, which is what allows the merge. At $s = 4.32$, Eq. 25 gives $\theta_0 = 0$, so the controlled $R_y(\theta_0)$ is the identity and is not synthesized. Only the $\theta_1 = 5.509$ rotations are, which is why both ends carry 2 rotations per query and not the 2-4 that generic angles would need. Each shot then holds $N_\mathrm{rot} = 2d + 2(d+1) = 338$ synthesized rotations, and

$$\varepsilon_\mathrm{syn} = 0.1\,\mathrm{tol} = 1.784\times10^{-4},\quad \varepsilon_\mathrm{rot} = \sqrt{\varepsilon_\mathrm{syn}/N_\mathrm{rot}} = 7.266\times10^{-4},\quad t_\mathrm{rot} = 1.15\log_2(1/\varepsilon_\mathrm{rot}) + 9.2 = 21.19\ \mathrm{T}$$

(`common.eps_rot_for`, `common.t_per_rotation`). Since ruling R1 (H. Lamm, 2026-12-20) each Toffoli is a temporary AND at 4 T erased by measurement at 0 T; the last Toffoli of a C^nX ladder writes into a spare workspace qubit (the merged C^3X uses 2 of the 3, the literal C^4X all 3) and is copied onto the site bit by a CNOT. A query costs 74.4 or 138.4 T and a projector phase costs 58.37 T, so

$$N_T = d\,T_\mathrm{query} + d\,T_\mathrm{phase} = 1.115\times10^4\ \text{to}\ 1.653\times10^4,$$

which is 6.05-8.97x below the $10^5$ cap (at 7 T per Toffoli, before the ruling: 1.888e4-3.534e4). The primitive breakdown is the literal end and sums to its total:

| primitive | count | T each | T total | status |
|---|---|---|---|---|
| `O_c_controlled_shift_toffolis` (ANDs) | 2016 | 4 | 8064 | COMPILED |
| `O_A_entry_rotations` | 168 | 21.19 | 3559 | COMPILED |
| `projector_phase_toffolis` (ANDs) | 336 | 4 | 1344 | SCALING |
| `projector_phase_rotations` | 168 | 21.19 | 3559 | SCALING |

**Shots, $\epsilon_l$ and wall time (765-778).** The shot count is $\mathrm{Var}/\varepsilon^2$ at Var = 1 and $\varepsilon = \mathrm{tol}$, giving $3.1408\times10^5$ shots (`shots_incoherent`). The required logical error rate is $p_f/N_T$ with $p_f = 0.1$, i.e. $6.051\times10^{-6}$ at the literal end, which binds, and $8.968\times10^{-6}$ at the other. For the T-depth, the $O_A$ and phase rotations form one sequential chain on the flag and signal qubits, and $O_c$ runs underneath:

$$D_T = d\,(2t_\mathrm{rot}) + d\,(3 + 2t_\mathrm{rot}) = 84\times42.37 + 84\times45.37 = 7370,$$

where 3 is the depth of the AND tree. $F^* = N_T/D_T = 1.51$-$2.24 < 10$, so the 10 factories behind 1 µs per T cannot be fed. Each measured AND erasure on the longest path costs one reaction time, so the shot runs on the reaction depth $D_R = D_T + D_M$ of the explicit circuit, 7455 (merged) to 8095 (literal), from `circuits/ch04_logdet_staggered/counts.json` (`circuit_reaction_depth_2028`, `meas_layer_s` = `common.MEAS_LAYER_TIME_S`). Each shot is charged `corrected_shot_s`, $\max(N_T\cdot 1\,\mu\mathrm s,\ D_R\cdot 10\,\mu\mathrm s) + t_0 = 74.7$-$81.1$ ms. The run is $2.345$-$2.546\times10^4$ s = 6.51-7.07 h, against 0.98-1.45 h at the 1 µs-per-T baseline. The total T is $3.502\times10^9$-$5.191\times10^{9}$. The 6.51-7.07 h assumes the two to three factories a shot can feed. On one factory a shot is $N_T\times10\,\mu$s, and the demo takes 9.7-14.4 h (`test_2028_depth_and_factories`). Either way it finishes far inside a year (`factories_for_1yr` < $2\times10^{-3}$).

**The gauged $V = 4^4$ comparison (780-788).** This is a different circuit. Loading links costs $D^2V\log_2V = 32768$ units per query at one T per unit (`scaling_prefactor`, uncited), so the shot is $84\times 32768 = 2.753\times10^6$ T, 27.5x the cap. The two levers are LCU compression (3-10x) and block-encoding one sublattice (2x), together 6-20x. At the top of that range the shot is still $1.376\times10^5$ T, 1.38x the cap.

### 4.2 2033: $\mathrm{Tr}\,M^{-1}$ on $8^3\times16$, and the Banks-Casher row (`_model_2033`, lines 940-1125)

**Register (950-959).** `register_M` (510-512): $\lceil\log_2 V\rceil$ site + $\lceil\log_2(2D+1)\rceil$ column + $\lceil\log_2 N_c^2\rceil$ color + 12 QPE + 50 ancilla + 1 repeat-until-success ancilla = 13 + 4 + 4 + 12 + 50 + 1 = 84 LQ (`lq_eq`). Since card R9-ch04-07 (2026-12-28) the register also holds the three parallel subtrees of the link load, $3\times34 = 102$ LQ (`link_subtrees_2033`, `subtree_lq`, `lq_link_subtrees`), so the 2033 target is **186 LQ**. Without the QPE register the count is 174 (72 before the subtrees). Because the register of the formula grows as $\log_2 V$, the same formula gives 87 at $16^4$ and 99 at $128^4$. These two are without the subtrees, and the chapter says so.

**Per-shot T (961-972).** $N_T = d_\mathrm{inv}\cdot D V\log_2 V$ with a unit prefactor (`scaling_units_M`, 515-518). $d_\mathrm{inv} = \kappa\ln(1/\varepsilon_\mathrm{rel}) = 100\times5 = 500$ at $\varepsilon_\mathrm{rel} = e^{-5}$ of the peak of $1/x$ (`d_inv_lp`, 569-572; the LP law is checked at $\kappa = 30$ by `test_d_inv_lp_law_odd`). One query is $4\times8192\times13 = 4.260\times10^5$ T, and the shot is $500\times4.260\times10^5 = 2.130\times10^8$ T. The required $\epsilon_l = 0.1/N_T = 4.695\times10^{-10}$.

**Readout (974-989).** The observable is the block-encoding success probability $P = p_0^2\,am\,c$, with $p_0 = 1/2$ the polynomial's value at $\sigma_\mathrm{min}$ (`peak_norm_2033`) and $am = 0.04$. $c$ runs from the free value 0.02749 (`free_condensate`, 521-530, $8^3\times16$, antiperiodic in time; the function is checked against a direct CG solve on $4^3\times4$, and the $8^3\times16$ value is pinned at 0.0275 by `test_free_condensate_matches_a_direct_solve`) to 0.0979, the value computed on quenched $\beta = 5.85$ links (Section 4.4. It was the estimate 0.08 until card R4-ch04-N10-F2, 2026-12-22). That gives $P = 2.749\times10^{-4}$-$9.786\times10^{-4}$. The shots per configuration at relative error $r$ are $(1-P)/(P r^2)$ (`shots_success_probability`, 533-535):

| tier | configurations, $r$ | shots | T total |
|---|---|---|---|
| first result | 1 at 30% | $1.134\times10^4$-$4.040\times10^4$ | $2.416\times10^{12}$-$8.605\times10^{12}$ |
| campaign | 3 at 20% | $7.657\times10^4$-$2.727\times10^5$ | $1.631\times10^{13}$-$5.808\times10^{13}$ |

A Hadamard test of the same trace has mean $am\,c/2$ and would need $2.901\times10^6$-$3.675\times10^7$ shots for the first result, 256-910 times more. At 0.1 expected faults per shot, shots with a fault are 102-364 times as frequent as true successes (`faults_over_true_successes`), and if they count as successes the required rate is $0.2\,P/N_T = 2.58\times10^{-13}$ at the smallest $P$ (`eps_l_required_if_faults_count`, the $3\times10^{-13}$ the chapter prints, recorded on 2026-12-28).

**Depth and walls.** No link-loading circuit is compiled, so the depths are carried as ratios of the counted load to its T count (Section 4.5). The counted load is three parallel unary-iteration subtrees (card R9-ch04-07, 2026-12-28): $F^* = N_T/D_T = 524408/43706 = 12.0$, and each measured AND erasure is one measurement layer, so $D_M = D_T$ and $N_T/(D_T + D_M) = 6.0$. A shot takes $\max(N_T\cdot1\,\mu\mathrm s,\ (D_T + D_M)\cdot10\,\mu\mathrm s) + t_0$ = 355.0 s, against 213.0 s at the baseline. The band runs from $c = 0.0979$ to $c = 0.0275$. The first result takes 46.6-166.0 d. The campaign takes 0.861-3.068 yr, which is 0.17-0.61x the five-year window. The two comparison loads of the load-options figure carry their erasures too. A single tree ($F^* = 4$, $D_M = D_T$) takes 1065 s per shot and 2.584-9.203 yr, and the multiplexed rotation ($F^* = 1$, no erasure) 2130 s and 5.168-18.41 yr. Until 2026-12-28 the count was the single tree with no measurement layer: 532.5 s, 69.9-249.0 d and 1.292-4.601 yr.

**Banks-Casher row (1006-1022).** With $a^{-1} = 0.1973/0.15 = 1.315$ GeV, $\Sigma^{1/3} = 270$ MeV and 4 tastes, $P = 2\Lambda\,(4\,a^3\Sigma)/(\pi N_c)$. The modes per configuration are $\nu = P\cdot V_F = 27.1$ ($\Lambda = 0.15$) and 18.0 ($\Lambda = 0.10$), with $V_F = 24576$ per flavor. The shots are $(1-P)/\big(P\,(0.3^2 - 1/(5\nu))\big)$ over 5 configurations: $1.098\times10^4$-$1.725\times10^4$. The T per shot is the filter degree times one query: $430\times4.26\times10^5 = 1.832\times10^8$ to $640\times4.26\times10^5 = 2.726\times10^8$. The wall time is 38.8 to 90.7 d on the same link load (58.2 to 136.1 d until 2026-12-28, at $F^* = 4$ with no measurement layer), and the required $\epsilon_l$ is $3.668\times10^{-10}$.

### 4.3 Co-design row: $24^3\times48$, $\kappa \approx 10^3$ (`_model_codesign`, lines 1128-1297)

The same formulas give 20 + 4 + 4 + 12 + 50 + 1 = **91 LQ** and $N_T = 5000\times 4\times663552\times\log_2 663552 = 5000\times5.133\times10^7 = 2.567\times10^{11}$ T. At $\epsilon_l = 10^{-12}$ the per-shot budget is $p_f/\epsilon_l = 10^{11}$, so the row is 2.57x over it. A 2.6x reduction (`per_shot_reduction`) leaves $9.872\times10^{10}$. LCU alone (3x) closes the gap and the even-odd split alone (2x) does not. The production lattice $48^3\times96$ needs 95 LQ and $4.956\times10^{12}$ T, 49.6x the budget, beyond the 20x the levers reach. The campaign figures are intermediates only; the row exports no shots or wall time. $10^4$ shots per configuration ($\mathrm{Var}/\varepsilon^2$ at $\varepsilon = 10^{-2}$) on $10^3$ configurations make $10^7$ shots. The link load is a single tree here ($F^* = 1$-4, no subtree qubits), and since card R9-ch04-07 the unary-iteration end holds its measured erasures ($D_R = 2D_T$). At 5.71-11.4 days per shot that is $1.564\times10^5$-$3.128\times10^5$ yr, and five years hold 160-320 shots (2.86-11.4 days, $7.820\times10^4$-$3.128\times10^5$ yr and 160-640 shots until 2026-12-28). Lines 1153-1179 cost the disconnected HVP itself. Noise-matching the current loops needs $4.967\times10^{11}$ shots per configuration per flavor and current direction at $24^3\times48$ ($1.490\times10^{12}$ for the three spatial currents), and $7.947\times10^{12}$ per direction at $48^3\times96$ ($2.384\times10^{13}$ for the three currents), at order-one site variance.

### 4.4 Records of the referee round of 2026-12-21 (cards R4-ch04-N01 to N10)

The audit files `factory.json`, `simplobs.json` and the shot audit are no longer on disk. Each value that traced to them now points at a script in this folder and its stored output, or its tag says that no derivation is on record. No exported number moved in that round. On 2026-12-22 card R4-ch04-N10-F2 moved the condensate, as described below. Each script runs from its own folder, and the tests recompute a small case of each.

| folder | command | stored output | cards |
|---|---|---|---|
| `link_load/` | `python unary_iteration_depth.py` (20 s) | `unary_iteration_depth.json` | N02, N03, N09 |
| `step_filter/` | `python step_filter_lp.py` (10 minutes) | `step_filter_lp.json` | N04 |
| `block_encoding/` | `python gauged_be_prefactor.py` (1 s) | `gauged_be_prefactor.json` | N10, item 1 |
| `condensate/` | `python quenched_condensate.py --beta 5.85 --low 128 --seed 20261221 --out quenched_condensate_b585.json` and the same with `--beta 5.75 --low 192 --seed 20261222 --out quenched_condensate_b575.json` (one thread each) | `quenched_condensate_b585.json`, `quenched_condensate_b575.json` | N10, item 2, and N04 |

**Link load (N02, N03, N09).** The script writes the unary-iteration load of arXiv:1805.03662 as a gate list of temporary ANDs (arXiv:1709.06648: 4 T, T-depth 1, erased by measurement) and checks it on every basis state up to 6 address bits. $N_T = 4L - 4$ and $D_T = L - 1$, so $F^* = N_T/D_T = 4.000$ for 2 to 12 address bits and for the 17 bits of $8^3\times16$, in both depth orderings. This is `parallelism_2033`. Three parallel subtrees at 17 bits give $N_T = 524408$, $D_T = 43706$ and $F^* = 12.0$ on 33 LQ per subtree (17 for a copy of the address, 16 unary-iteration ancillas), or 35 if each subtree also holds a copy of the control. The model keeps 34 (`subtree_lq`), so the 102 LQ the chapter adds for the three subtrees stand for 99 to 105. A multiplexed rotation on the flag qubit has $F^* = 1.000$, the lower end of `parallelism_codesign`.

**Step filter (N04).** The study that gave the degrees 430 and 640 did not leave its transition width or its tolerance, so the two degrees have no derivation on record. The script is the linear program for an even step filter with pass band $[0, \Lambda(1-w)]$ and stop band $[\Lambda(1+w), \alpha_M]$. At the two carried degrees it gives uniform error $1.0\times10^{-2}$ for $w = 0.20$ and $4.2$-$4.4\times10^{-3}$ for $w = 0.25$. The two degrees reach the same error at every $w$, so they are one design at $d\,\Lambda \approx 64$. $\Sigma^{1/3} = 272(5)$ MeV is the FLAG 2021 average for $N_f = 2+1$ (arXiv:2111.09849, Eq. 112), and the mode number $\nu = (2/\pi)\Lambda\Sigma V$ is arXiv:0812.3638, Eq. 4.2. The cut $\Lambda$ is a bare lattice eigenvalue and $\Sigma$ is an $\overline{\mathrm{MS}}$ value, so their product carries a renormalization factor that the model does not include.

**Block-encoding prefactor (N10, item 1).** `scaling_prefactor = 1` stays uncited. The script builds two encodings of the gauged $M$ numerically on small lattices and counts the link load of each. A linear combination of the $2D+1$ hop unitaries has subnormalization $am + D = 4.04$, the $\alpha_M$ of the chapter. Its load is a lookup over $D V$ links (4 T per address, arXiv:1805.03662) with measured erasure (arXiv:1902.02134) and additions into a phase-gradient register. For 1, 3 and 8 lookups per query the prefactor is 0.31, 0.94 and 2.5 on $8^3\times16$, and 0.21, 0.62 and 1.7 on $24^3\times48$. It falls as $1/\log_2 V$. The sparse-access encoding of arXiv:2203.10236 that the register describes (4 column and 4 color qubits) has prefactor 5.6 at subnormalization $2^6/2 = 32$. The degree grows with the subnormalization, so its per-shot T is 44 times the model's. The model stores these as `prefactor_lcu_2033`, `prefactor_sparse_access_2033`, `subnorm_sparse_access_2033` and `prefactor_lcu_codesign`. No count reads them.

**Condensate (N10, item 2, and N04).** Until 2026-12-22 the model carried `condensate_interacting_2033 = 0.08`, with no derivation on record. The script generates quenched SU(3) Wilson-gauge configurations on $8^3\times16$ (heatbath with overrelaxation) and computes $c = (1/V_F)\,\mathrm{Re}\,\mathrm{Tr}\,M^{-1}$ for the model's own thin-link matrix at $am = 0.04$. At $\beta = 5.85$ ($a = 0.123$ fm from $r_0 = 0.5$ fm, hep-lat/0108008) the mean over 3 configurations is $c = 0.0979$ with spread 0.0064, which is 3.6 times the free value and 1.22 times that 0.08 (`condensate_quenched_2033`). The largest singular value of $M$ is 2.241, below the bound $4 + am$. At $\beta = 5.75$ ($a = 0.152$ fm) $c = 0.1234$, and the number of singular values of $M$ below $\Lambda = 0.10$ and $0.15$ is 109 and 229 per configuration, against the 18 and 27 of the Banks-Casher row. The links are quenched and the 2033 row names an $N_f = 2+1$ ensemble, so these are estimates of the interacting values, not the values on that ensemble.

**Condensate taken into the model (N10-F2, accepted 2026-12-22, option b).** `condensate_interacting_2033` now holds the stored `c_mean` of `quenched_condensate_b585.json`, 0.09786, printed as 0.098. Only the fast ends of the 2033 ranges move.

| quantity | at 0.08 | at 0.098 |
|---|---|---|
| $P$ | $2.7$-$8.0\times10^{-4}$ | $2.7$-$9.8\times10^{-4}$ |
| Hadamard-test shots over $P$ shots | 310-910 | 260-910 |
| first result, shots | $1.4$-$4.0\times10^4$ | $1.1$-$4.0\times10^4$ |
| first result, T | $3.0$-$8.6\times10^{12}$ | $2.4$-$8.6\times10^{12}$ |
| first result, time | 86-249 d | 70-249 d |
| campaign, shots | $0.94$-$2.7\times10^5$ | $0.77$-$2.7\times10^5$ |
| campaign, T | $2.0$-$5.8\times10^{13}$ | $1.6$-$5.8\times10^{13}$ |
| campaign, time | 1.6-4.6 yr | 1.3-4.6 yr |
| campaign with three subtrees | 0.63-1.8 yr | 0.52-1.8 yr |

The per-shot T ($2.13\times10^8$), the required $\epsilon_l$ ($4.7\times10^{-10}$), the 532.5 s shot and the Banks-Casher row do not depend on $c$ and did not move. The times of this table are those of that day. Section 4.5 holds the current ones. At the top of the band 0.1 expected faults per shot is $102\,P$ (it was $125\,P$). The Banks-Casher row keeps its continuum $\Sigma$ estimate.

**Records in the model alone.**

- N01, `lcu_saving`. The cited paper (arXiv:2507.20887) counts CNOT gates of spin-chain Hamiltonians. It has no T-count. The range 3-10 stays `stated-not-derived` with no derivation on record.
- N05, `a_2033_fm` and the six `hisq_*` inputs (arXiv:1303.1670, Tables III and IV). $m_\pi = M_{\eta_s}\sqrt{am/am_s} = 675\ \mathrm{MeV}\times\sqrt{0.04/0.0507} = 600$ MeV at $a = 0.12$ fm (`m_pi_2033_mev`). The same $am$ at $a = 0.15$ fm is 529 MeV, with $m_\pi L = 3.2$ in the 1.2 fm box. The chapter's $m_\pi L \approx 3.6$ is 600 MeV in that box (`m_pi_L_bc_as_printed`). These are HISQ masses. The model's matrix has thin links.
- N06, `eps_poly_trace`. The worst-case bias of $P$ from a uniform polynomial error $\varepsilon$ is $2\varepsilon/\sqrt{am\,c} + \varepsilon^2/(am\,c)$: 23-45% at $e^{-5}$ and 2.9-5.6% at $e^{-7}$. The criterion that picks $e^{-7}$ is not on record.
- N07, `am_light_physical` (arXiv:1212.4768, Table IV). $\kappa = (4+am)/am = 2175$ and $3334$ at the physical-point HISQ light masses 0.00184 and 0.0012.
- N08, `qme_calls_per_cfg_first` and `qme_calls_per_cfg_campaign`. The calls are the square root of the shots: 107-201 for the first result and 160-302 per configuration of the campaign, in one circuit of $2.3$-$6.4\times10^{10}$ T. The 100 calls of the retired $\varepsilon = 10^{-2}$ stay as `t_per_shot_qme_coherent`.
- N09, `shots_per_cfg_20pct_free_c`. One $24^3\times48$ configuration at 20% on $P$, at the free-field $c = 0.0025$, takes $9.9\times10^{6}$ shots, so the chapter's $10^7$ shots are one configuration at the 2033 precision.

### 4.5 The 2033 link load: three parallel subtrees, erasures counted (card R9-ch04-07, 2026-12-28)

The report bounds a shot by $(D_T + D_M)\times10\,\mu$s, with $D_M$ the layers of mid-circuit measurement with feed-forward (ruling of 2026-12-20). Until this card the 2033 target gave each measured AND erasure no layer. `link_load/unary_iteration_depth.py` now reports the reaction depth $D_R = D_T + D_M$ of each load from the same scheduler, with one layer per erasure, in both depth orderings. Every key the stored output held before is unchanged.

| load at 17 address bits | $N_T$ | $D_T$ | $D_R$ | $F^* = N_T/D_T$ | $N_T/D_R$ |
|---|---|---|---|---|---|
| single tree | 524284 | 131071 | 262142 | 4.000 | 2.000 |
| three parallel subtrees, own address copies | 524408 | 43706 | 87412 | 11.999 | 5.999 |
| multiplexed rotation (12 bits, 30 T per rotation) | 122880 | 122880 | 122880 | 1.000 | 1.000 |

In a single tree the next AND into an ancilla waits for the erasure of that ancilla, so $D_R = 2D_T$ exactly: 30, 510, 8190 and 262142 layers at 4, 8, 12 and 17 address bits. The multiplexed rotation has no AND and no erasure.

The ruling (option a) counts the erasures and makes the counted load the three parallel subtrees. The model holds the record in tagged fields whose source is the stored output (`subtree_load_t_2033`, `subtree_load_t_depth_2033`, `subtree_load_reaction_depth_2033`, `tree_reaction_over_t_depth`, `rotation_reaction_over_t_depth`), and `test_r9_ch04_07_reaction_depth_record_and_model` compares them with the file. The depths are carried to the unit-prefactor count as ratios to $N_T$. The subtrees are in the register at `subtree_lq` = 34 each (the record counts 33, or 35 with a copy of the control).

| quantity | until 2026-12-28 | now | model key |
|---|---|---|---|
| counted load | single tree, no measurement layer | three parallel subtrees, erasures counted | `link_subtrees_2033` |
| register | 84 LQ | 186 LQ (84 + 102) | `lq_total`, `lq_link_subtrees` |
| $F^*$ | 4 | 12.0 | `f_star` |
| $N_T/(D_T + D_M)$ | 4 | 6.0 | `t_per_reaction_layer` |
| shot | 532.5 s | 355.0 s | `wall_per_shot_s` |
| first result | 69.9-249.0 d | 46.6-166.0 d | `wall_first_result_days` |
| campaign | 1.292-4.601 yr | 0.861-3.068 yr | `wall_campaign_yr` |
| campaign, single tree with erasures | 1.292-4.601 yr | 2.584-9.203 yr | `wall_campaign_unary_iteration_yr` |
| campaign, multiplexed rotation | 5.168-18.41 yr | 5.168-18.41 yr | `wall_campaign_multiplexed_rotation_yr` |
| Banks-Casher row | 58.2-136.1 d (29.1-272.1 d) | 38.8-90.7 d (19.4-181.4 d) | `bc_wall_days`, `bc_wall_band_days` |
| post-2033 shot, single tree | 2.86-11.4 d | 5.71-11.4 d | `wall_per_shot_after_reduction_days` |
| post-2033, $10^7$ shots over five years | $1.56$-$6.26\times10^4$ | $3.13$-$6.26\times10^4$ | `horizon_ratio_serial` |

The per-shot T, the shots and the required $\epsilon_l$ do not move. $F^* = 12$ alone would feed ten factories (213.0 s per shot, `wall_per_shot_without_meas_layers_s`). The measurement layers are what keep the shot depth-bound. The post-2033 row keeps a single tree and its 91-LQ register.

### Polynomial error on P (card R12-ch04-01, 2026-12-29)

`poly_error/poly_error.py` averages the degree-501 polynomial over a spectrum. The error on $P$ is 0.14% on the free $8^3\times 16$ spectrum and at most 0.12% for low modes spread evenly below 0.05 to 0.5. The worst-case bound of the model, 23-45%, assumes an error of one sign. On three quenched $\beta = 5.85$ configurations it is 0.54%, 0.63% and 0.68%, each to 0.03% (`poly_error_gauge.py`, card R13-ch04-01). A single mode can be off by -64% to +93%.

## 5. What the paper prints

`resources.json` holds four rows for this chapter (written by `INSTANCE_ROWS`, lines 1334-1354). `paper_tools/resources.py` reads them for the paper's figures and table.

| era | label | LQ | T per shot | other keys |
|---|---|---|---|---|
| 2028 | log det W, free staggered V=4^4 (Hadamard test) | 19 | 11150.4-16526.4 | eps_l 6.051e-6, shots 314075.1, lq_qme_route 35, degree 84 |
| 2033 | Tr M^-1, SU(3) staggered V=8^3x16, kappa~1e2 (success-probability readout) | 186 | 212992000 | eps_l 4.695e-10, shots_first 11343.4-40401.1, shots_campaign 76567.7-272707.3, n_cfg_campaign 3 |
| 2033 | Banks-Casher mode number, V=8^3x16, a=0.15 fm (demonstration) | 186 | 183173120-272629760 | eps_l 3.668e-10, shots 10979.8-17247.1 |
| codesign | Tr M^-1, V=24^3x48, kappa~1e3, d_inv~5e3 (before reduction) | 91 | 256659922982.3 | eps_l 1e-12, codesign true |

Table 1.1 of the paper (the chapter list in the overview) prints "19 LQ, 1-2e4 T" for 2028 and "186 LQ, 2e8 T" for 2033. `PUBLISHED` (lines 1311-1331) holds the box values the model is checked against at a 2% tolerance: (19, 1.1e4-1.7e4, at 3% since ruling R1), (186, 2.1e8) and (91, 2.6e11).

Two sets of tests pin these numbers. The first runs in every layout:

- `test_published_is_the_box_as_printed`: LQ and T of all three eras against `PUBLISHED`.
- `test_instance_rows_carry_model_numbers`: the `resources.json` rows equal the model (19 LQ, QME route 35, degree 84, $3.1408\times10^5$ shots).
- `test_2028_register_19_and_35`, `test_2028_per_query_t`, `test_2028_per_shot_range`: the register, the 74-138 T query, the 58 T phase, $1.115\times10^4$/$1.653\times10^4$ per shot, the 6.1/9.0 margins and the breakdown.
- `test_2028_accuracy_statement`, `test_2028_rotations_and_synthesis_error`, `test_2028_rtol_tolerance_per_circuit`: tol, $d$, the 1%/1%/0.1% budget and $\varepsilon_\mathrm{rot}$.
- `test_2028_shots_wall_time_and_eps_l`: $3.1\times10^5$ shots, $\epsilon_l \lesssim 6.1\times10^{-6}$, $3.5$-$5.2\times10^{9}$ T.
- `test_2028_gauged_instance_does_not_fit`: the gauged 4^4 comparison.
- `test_r9_exports_2028_and_2033`: the seven depth and factory exports are present, and $F^* = N_T/D_T$ holds.
- `test_depth_budget_rule`: $p_f/\epsilon_l = 10^7, 10^9, 10^{11}$.
- `test_synthesis_budget_1000lq_and_1e4lq`: the 2033 and co-design synthesis budget.
- `test_2033_d_inv_is_the_lp_minimum`: $d_\mathrm{inv} = 501$.
- `test_free_condensate_matches_a_direct_solve`: $c = 0.0275$.
- `test_2028_model_moves_under_perturbation`: changing $L$, $m_0$, $d$ or the synthesis fraction moves the outputs as it should.
- `test_r9_ch04_07_reaction_depth_record_and_model`: the reaction depth of the stored link-load record is twice the T-depth for a single tree, 87412 against 43706 for three subtrees, and the model's depth fields are the stored values.

The second set checks the model's numbers and then the chapter's printed strings. In this repository the model checks run and pass, and pytest reports the test as skipped when it reaches the chapter text. A few model checks come after the first chapter-text check and run only in the paper tree: the Banks-Casher $\epsilon_l = 3.7\times10^{-10}$, the amplitude-amplification $6.4\times10^8$ T and $1.6\times10^{-10}$, and the $4.3\times10^5$ per-query T (`test_2033_per_shot_t`).

- `test_2028_depth_and_factories`: the circuit's reaction depth 7455-8095, 75-81 ms, 6.5-7.1 h, $F^* = 1.5$-2.2.
- `test_2033_register_addends`, `test_register_scales_as_log_V`: 186 (84 + 102), 174, and 84, 87, 99 without the subtrees.
- `test_2033_per_shot_t`: $2.1\times10^8$, $\epsilon_l \lesssim 4.7\times10^{-10}$, $3.7\times10^{-10}$ and $3\times10^{-13}$.
- `test_2033_p_readout_two_tiers`: $P$, $1.1$-$4.0\times10^4$ and $0.77$-$2.7\times10^5$ shots, $2.4$-$8.6\times10^{12}$ and $1.6$-$5.8\times10^{13}$ T.
- `test_2033_depth_factories_and_walls`: $F^* = 12$, 356 s, 47-166 d, 0.86-3.1 yr, and the comparison loads at 2.6-9.2 yr and 5.2-18 yr.
- `test_2033_banks_casher_demonstration`: $1.8$-$2.7\times10^8$ T, $1.1$-$1.7\times10^4$ shots, 39-91 d, and the 2x band on $P$ (19-181 d).
- `test_codesign_24x48_instance`, `test_codesign_production_48x96_after_reduction`, `test_codesign_one_machine_campaign_horizon`: 91 LQ, $2.6\times10^{11}$, 2.6x, $5.0\times10^{12}$, ~50x, 5.7-11 days per shot, $1.6\times10^5$-$3.1\times10^5$ yr, $3.1$-$6.3\times10^4$ times the five-year window.

## 6. Circuit status

From `docs/CIRCUIT_STATUS.md`: COMPILED 2, SCALING 4, CONJECTURE 0, UNSOURCED 0.

| era | primitive | status | what that means here |
|---|---|---|---|
| 2028 | `O_c_controlled_shift_toffolis` | COMPILED | The source draws the circuit (arXiv:2407.13080 Fig. 1). The adder realization (one X on the high bit) and the clean-ancilla ladders are this model's, since the paper gives no T-count. |
| 2028 | `O_A_entry_rotations` | COMPILED | Fig. 2 and Eqs. 25-26 of the same paper. The split of each controlled $R_y$ into 2 rotations + 2 CNOT and the synthesis cost are this model's. |
| 2028 | `projector_phase_toffolis` | SCALING | The standard projector-controlled phase of QET, which the paper does not draw. |
| 2028 | `projector_phase_rotations` | SCALING | The QET phases controlled on the Hadamard-test ancilla, which the paper does not draw. |
| 2033 | `BE_query_M_SU3_staggered_8^3x16` | SCALING | $D V\log_2 V$ per query at a unit prefactor. No compiled gauged block encoding. |
| codesign | `BE_query_M_SU3_staggered_24^3x48` | SCALING | Same. |

The 2028 count is therefore gate-level throughout, with assumptions stated per primitive. The 2033 and co-design counts rest entirely on the scaling of the gauged block encoding.

## 7. Open items and limitations

- **Polynomial degrees are inputs.** $d = 84$ (and 314, 48, 112) and $d_\mathrm{inv} = 501$ come from linear programs carried as `Assumed`. The tests rerun them with scipy. $d_\mathrm{inv} = 5\times10^3$ at $\kappa = 10^3$ is the law $\kappa\ln(1/\varepsilon_\mathrm{rel})$ extrapolated, because the LP runs out of memory near that degree. If the instance moves off the $\lambda_\mathrm{min}/s$ the degrees were computed for, the model flags $d$ as stale (`d_is_for_this_instance`).
- **The gauged block encoding has no circuit.** One T per unit of $D V\log_2 V$ (or $D^2V\log_2 V$ for $M^\dagger M$) is uncited (`scaling_prefactor`). Every gauged query is SCALING. The count of Section 4.4 puts the prefactor of an LCU encoding at 0.3 to 2.5 on $8^3\times16$ and the sparse-access encoding at 44 times the model's per-shot T. Which encoding the chapter means is the author's call (card R4-ch04-N10). $F^* = 12$ and $D_M = D_T$ are the counts of the three-subtree unary-iteration load, not a schedule of a compiled circuit.
- **The 2028 ancillas and Toffoli ladders are this model's compilation** of the structure arXiv:2407.13080 draws. The paper specifies no adder and no T-counts.
- **The condensate $c$ sets the 2033 shot band.** The model carries the free value 0.0275 and the 0.098 computed on quenched links (Section 4.4), which replaced an estimate of 0.08 on 2026-12-22. A value on an $N_f = 2+1$ ensemble at $am = 0.04$ on $8^3\times16$ would pin it.
- **What the 2033 result validates.** $P$ is compared with a classical evaluation of the same polynomial on the same configurations. Calling the result $\mathrm{Tr}\,M^{-1}$ itself would need $d_\mathrm{inv} \approx 700$ and 1.4x the per-shot T (`docs/OPEN_ITEMS.md`). Continuum and finite-volume effects are not addressed at this stage.
- **The 2033 walls are depth-bound** at 356 s per shot. The counted link load is three parallel unary-iteration subtrees ($F^* = 12$, 102 LQ in the 186-LQ register), and their measured erasures double the depth (card R9-ch04-07, 2026-12-28. Until then 530 s for a single tree at $F^* = 4$ with no measurement layer). The 34 LQ per subtree is the value of an audit file that is no longer on disk, against 33 or 35 counted. One step of amplitude amplification is computed but not adopted. It would make a $6.4\times10^8$-T shot at $\epsilon_l \approx 1.6\times10^{-10}$ (`test_2033_per_shot_t`, checked in the paper tree).
- **The Banks-Casher inputs** ($\Sigma^{1/3} = 270$ MeV, 4 tastes, 5 configurations, filter degrees 430/640) come from a simplified-observable study that is no longer on disk. The filter degrees have no derivation on record (Section 4.4), and the quenched thin-link spectrum at $a = 0.15$ fm holds 109 to 229 modes below $\Lambda$ where the row assumes 18 to 27. In a 1.2 fm box $P$ is uncertain by about 2x, and the physics is in the $\epsilon$ regime; since the 2026-10-09 ruling that 2x is printed as a band on the row's shots and walls, 19-181 d (`bc_p_uncertainty`, `bc_wall_band_days`), and no ensemble value is sought.
- **The post-2033 row is priced at $D V\log_2 V$** with the 2033 block encoding. If link loading needs the extra factor $D$, the cost is $D^2 V\log_2 V$ instead.
- **The disconnected HVP needs far more shots than the row prices.** The $10^4$ shots per configuration price $\mathrm{Tr}\,M^{-1}$ and are a lower bound for the HVP. Noise-matched loops need $0.75$-$3.0\times10^{12}$ per configuration at $24^3\times48$ for a site variance between 2 and 1/2 (`hvp_site_variance_band`, printed as a band since the 2026-10-09 ruling; the central $1.5\times10^{12}$ is at variance 1), and no coherent variance-reducing estimator is costed.
- **The co-design campaign does not fit the horizon on one machine** even after the 2.6x reduction: $1.6\times10^5$-$3.1\times10^5$ yr. The row keeps a single unary-iteration tree. Parallel subtrees are not counted there. QME would cut the calls 100x, but each circuit would then be 100x deeper.
- **Finite-density reweighting is not a deliverable.** A phase estimator for $\arg\det M$ is not costed.
- **Synthesis of the 2033 phase loader** (`qsp_phase_eps`) is informational and outside every per-shot T.

## 8. Conventions used

The shared conventions are set out in the top-level [README](../../README.md) and `docs/CONTRACT.md`. Logical qubits count the algorithmic register only, without factories. A Toffoli is a temporary AND at 4 T with measured uncompute at 0 T (`toffoli_convention = "and"`, ruling R1 of 2026-12-20); each measured erasure on the longest path adds one reaction time (ruling of the same day). Rotations use the full synthesis fit $1.15\log_2(1/\varepsilon) + 9.2$, with $\varepsilon_\mathrm{rot} = \sqrt{\varepsilon_\mathrm{syn}/N_\mathrm{rot}}$ from the circuit's own rotation count (R-TOL). The fault budget is $p_f = 0.1$ expected faults per shot. Wall times are serial on one machine at 1 µs per T plus 0.1 ms per shot, with a $10\,\mu$s reaction time per T-depth layer wherever $F^* < 10$. The chapter departs from the report default in one place: its synthesis budget is $0.1\times$ the polynomial tolerance (`synth_to_poly_2028`, `synth_to_poly_2033`) rather than `EPS_SYN = 1e-2`, because the accuracy claim rests on that tolerance.
