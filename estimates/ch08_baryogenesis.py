"""Ch. 8 — Baryogenesis (bubble nucleation and C-violating wall scattering).
Reproduces the LQ and hard-op numbers of applications/app05_baryogenesis.tex.

The chapter's cost model is Eqs. (Nq_baryo)-(Nshot_baryo), app05:81-83:

    N_q      = V [ log2 N_phi + 2 N_f ] + N_anc
    N_gate   = N_Trot * V * c_T(N_phi, N_f)          per shot
    N_nucl   ~ (1.8-6)e4 shots per time;  N_A ~ eps_C^-2 p0^-2 m_max^-1 N_bin ~ 5.4e4 queries   (depth-capped MLAE;
               the two counts add in machine time; Heisenberg floor eps_C^-1 N_bin)
On 2026-10-06 the third line read N_shot = max( N_rare, C_est eps_C^-2 m_max^-1 N_bin ) with N_rare ~ 1e3-1e4. The
chapter has printed N_nucl since 2026-11-05 at the latest. n_rare_range keeps the old range as a record.

ESTIMATOR CONSTANT (R16 author ruling; R15 derivation kept). C_est = 1, every circuit at m_max = 33. The authors
adopt |A_R| < sin(pi/66) = 0.048 as the branch prior for the Delta n arm (R16, 'that value sounds fine'); the
comparator's largest bin gives p0 A_R = 0.037, 1.3x inside it (the 1+1D 1e-3 estimate sat 48x inside). C_est is Stated(1, author prior). The R15 analysis below is why a prior
is needed (no bound is derived from the chapter's inputs); Suzuki's LIS constant 1.457 is kept as a sensitivity
(intermediates mlae_lis_*), not priced.
R15 analysis. The Delta n readout encodes the asymmetry as a = (1 + Delta)/2: a
control qubit in |+> selects the particle or antiparticle packet and the good outcome is (particle, reflected)
or (antiparticle, transmitted), so a = [P_R(p) + 1 - P_R(pbar)]/2. Suzuki's Fisher information (1904.10246
Manuscript_v2.tex Eq. Fisher_final, :238) per circuit of m = 2k+1 applications is m^2/(a(1-a)) for a, i.e.
m^2/(1 - Delta^2) for Delta. All N circuits at one depth m: queries N m = (1 - Delta^2)/(eps_C^2 m), constant 1
(the 1 - Delta^2 = 1 - 1e-6 is dropped). That requires a prior that keeps m theta in one monotone branch of
sin^2(m theta), theta = arcsin sqrt(a) = pi/4 + arcsin(Delta)/2. For odd m, m pi/4 is the center of a branch,
so the condition is |Delta| < sin(pi/(2 m)) = 0.0476 at m = 33. No state-independent bound gives this: the
~1e-3 is an order-of-magnitude estimate of the very quantity being measured, and the 'suppressed below
Delta theta_C' statement is itself a scaling estimate (|y| and the wall-profile integral are not fixed); even
taken as a bound, |Delta| < 0.1 is about twice sin(pi/66) = 0.048 (R15b). Without the R16 prior the 2033 schedule
would be Suzuki's LIS (:268, :271): m = 1, 3, ..., m_max, equal shots N per depth. Queries N sum m; Fisher N sum m^2;
at equal variance the query count is C_LIS/(eps_C^2 m_max), C_LIS = m_max sum m / sum m^2 = 33 x 289 / 6545
= 1.45714 (EIS 1, 3, 5, 9, 17, 33: 1.5020). Circuits rise 2.83x (r14 quotes circuit ratios for Ch. 3).

c_T IS DERIVED HERE (R12, item 14; app05:85). It was a stated undecomposed total (5e2 / 1e3 / +5e2).
Every T count in this block (the QFT, the totals per site-step, the R13 iteration and the instance table) is at 7 T
per Toffoli, the convention until 2026-12-20. At 4 T per AND a controlled-T is 5 T, a 4-qubit QFT is 23 T + 1
rotation, the scalar is 55 rotations + 46 T per site-step at N_phi = 16 (28 + 22 at N_phi = 8) and the 2033
site-step is 87 rotations + 62 T (RULING 2026-12-20, 4-T AND, below).
Per site per Trotter step, n_q = log2 N_phi qubits on the centered field-amplitude grid, phi linear in Z
(arxiv_2210_07985 Eq. phiqub, main.tex:341-346; arxiv_2108_10793 half-integer sampling, bosons.tex:2318):

  scalar (term-level counts from the papers; rotations only, no T given there)
    on-site polynomial a phi + b phi^2 + c phi^3 + d phi^4 (mass, phi^4, the bias of the biased well, the
      gradient's phi^2 share): every Z-string of weight 1..min(4, n_q), one R_Z each
      = C(n_q,1)+C(n_q,2)+C(n_q,3)+C(n_q,4)                  arxiv_2407_13819 Eq. rzTrotter (:1756-1762);
                                                              arxiv_2210_07985 Eqs. trdispl/trphi2/trphi4 (:374-435)
      -> 15 at n_q=4, 3 at n_q=2
    gradient phi_i phi_j: n_q^2 ZZ per link, links_per_site = d = 2 (periodic)  arxiv_2407_13819 E_D (log2k+1)^2 (:1760);
                                                              arxiv_2210_07985 Eq. trphijphik (:409-416)
      -> 32 at n_q=4, 8 at n_q=2
    pi^2 = F (sum ZZ) F^dag on the centered grid: C(n_q,2) ZZ  arxiv_2210_07985 Eq. trpi2 (:397-407)
      -> 6 at n_q=4, 1 at n_q=2. The centered F = D QFT D (Eq. fftqft, :350-356); the inner D's commute
      with the diagonal ZZ and cancel, the outer D's commute with every phi-diagonal term and cancel between
      steps, the first/last merge into the on-site weight-1 rotations (no extra rotations; derived here).
    two exact n_q-qubit QFTs per site per step (derived here; the paper's AQFT formula, arxiv_2407_13819
      Eq. approxQFT_ampTrot :1769, gives ~5e2 T per 4-qubit QFT and is not used). Controlled phase pi/2^k
      between qubits at distance k, (n_q - k) of them:
        k=1  controlled-S = T T CNOT T^dag CNOT        3 T exact
        k=2  controlled-T = Toffoli into ancilla + T  7 + 1 = 8 T exact (measurement uncompute)
        k>=3 Toffoli into ancilla + R_Z(pi/2^k)       7 T + 1 synthesized rotation
      -> per QFT at n_q=4: 3x3 + 2x8 + 1x7 = 32 T + 1 rotation; at n_q=3: 2x3 + 1x8 = 14 T, at n_q=2: 3 T.
    TOTAL scalar per site-step: n_q=4 (N_phi=16): 55 rotations + 64 T,  n_q=3 (N_phi=8): 28 rotations + 28 T,
      n_q=2 (N_phi=4): 12 rotations + 6 T.

  two 2-component Wilson flavors (L, R) with Yukawa, r = 1, under Jordan-Wigner (derived here; no paper
  gives a term count for this Hamiltonian). H = sum psi^dag beta (m+2r) psi
      - 1/2 sum_{x,j} [psi_x^dag (r beta - i alpha_j) psi_{x+j} + h.c.]
      + |y| phi [e^{i theta_C} psi_L^dag beta psi_R + h.c.],  beta = sigma_3, alpha_j = sigma_j.
    hopping: at r = 1, A_j = (sigma_3 - i sigma_j)/2 has rank 1, A_j = |v_j><u_j| with u_j orthogonal to v_j.
      Rotating each site's 2 modes to (v_j, u_j) (a pi/4 Givens with Clifford phases = two pi/8 Pauli
      rotations = 2 T; in and out = 4 T per site per flavor per direction) leaves one c^dag c + h.c. per
      link per flavor = (XX + YY)/2 x Z-string: 2 R_Z. Per site: links 2 x flavors 2 x 2 = 8 R_Z;
      d 2 x flavors 2 x 4 T = 16 T. JW strings are parity ladders: CNOTs only.
    mass + Wilson term: (m+2r)(n_1 - n_2) per flavor: 2 R_Z per flavor -> 4.
    Yukawa: per spinor component a, e^{i theta} c_La^dag c_Ra + h.c. = e^{-i theta n_La} (c^dag c + h.c.)
      e^{i theta n_La}; phi (x) (XX+YY)/2 = n_q Z-terms x 2 strings -> 2 n_q R_Z per component, plus the
      theta_C(z) phase frame in and out, 2 R_Z per component. Per site: 2 x 2 n_q + 2 x 2
      -> 16 + 4 = 20 at n_q=4, 8 + 4 = 12 at n_q=2.
    TOTAL fermion per site-step: 32 R_Z + 16 T at N_phi=16; 24 R_Z + 16 T at N_phi=4.
    4-component spinor: A_j rank 2, 4 mass terms, 4 Yukawa bilinears: every fermion count x2 (components/2).

  pricing (report rules): T per rotation = 1.15 log2(1/eps_rot) + 9.2 (common.t_per_rotation "rus"), with
  eps_rot = sqrt(1e-2 / N_rot) and N_rot the synthesized rotations in ONE circuit of that instance
  (common.eps_rot_for, R-TOL); a Toffoli is a 4-T AND since the ruling of 2026-12-20 (was 7 T, R5; the 2033 S_0
  reflection stays at 7 T); c_T = n_rot t_rot + n_T. So c_T differs between
  instances of the same Hamiltonian through t_rot.

  2033 deepest-circuit budget (R13 author ruling): the depth-capped MLAE schedule runs circuits of up to
  m_max base-circuit applications, each with its own eps_syn = 1e-2. The base circuit's rotations are
  synthesized to the deepest circuit's budget, N_rot = m_max x N_rot(base). m_max = floor(1e9 / T_base) and
  T_base depends on m_max through eps_rot, so the pair is iterated to its fixed point from m = 1 (the base
  circuit's own budget): m = 1 -> T 2.6555e7 -> m 37 -> T 2.9683e7 -> m 33 -> T 2.9583e7 -> m 33 (fixed).
  Every start m in [28, 39] maps to 33 and every m <= 27 maps to 34, which maps to 33: the fixed point is unique.

  Instances at 7 T per Toffoli, the values until 2026-12-20 (site-steps, N_rot, eps_rot, t_rot, c_T, raw T). The
  values at 4 T per AND are in applications/ch08_baryogenesis/README.md, section 4.3:
    2028 6^2 N_phi=16 scalar      720,   39600, 5.03e-4, 21.802, 1263.1, 9.095e5 (20 steps; at 12 steps 432, 23760, 5.356e5)
    8^2 N_phi=8 family            768,   21504, 6.82e-4, 21.296,  624.3, 4.794e5; /3.3 = 1.453e5 (ruling 2026-12-19)
    8^2 N_phi=4 family            768,    9216, 1.04e-3, 20.593,  253.1, 1.944e5; /3.3 = 5.89e4 (superseded 2026-12-19)
    8^2 N_phi=16 family           768,   42240, 4.87e-4, 21.856, 1266.1, 9.723e5; /3.3 = 2.95e5
    6^2 N_phi=16 + fermions       432,   37584, 5.16e-4, 21.759, 1973.0, 8.523e5; /3.3 = 2.58e5
    interim 4^2 N_phi=4 + ferm.   192,    6912, 1.20e-3, 20.354,  754.8, 1.449e5; /3.3 = 4.39e4
    2033 base-circuit budget    12000, 1044000, 9.79e-5, 24.517, 2212.9, 2.656e7 (superseded R13; recorded)
    2033 deepest-circuit budget 12000, 33 x 1044000 = 34452000, 1.70e-5, 27.417, 2465.3, 2.958e7 (raw; not banked)

INPUTS AND SOURCES
  V_2028 = 36 (6^2), N_phi = 16 -> 4 qubits/site, N_f = 0, N_anc = 30      app05:122-127
  N_Trot(2028) = 20 steps of dt = 0.1/m_phi to t = 2/m_phi (ruling 2026-10-11, was 12 to 1.2/m_phi)  app05:59, 97
  c_T reduction 3.3x: since RV1118-8d (H. Lamm 2026-11-18) NOT applied to the 2028 headline (9.0e5, unreduced; 9.1e5
    at 7 T until 2026-12-20); the reduced 2.7e5 (2.8e5 at 7 T) is quoted only in the Algorithm development list. Origin (traced 2026-11-18): set 2026-08-07, when the
    benchmark moved to 6^2, N_phi = 16, as '4.3e5 raw, landing at 1.3e5 with the 3-4x kappa reduction the
    algorithm-development section already promises' (that section then gave only routes and a factor ~2 for the
    fermion variant); 3.3 = 4.3e5/1.3e5 was fixed as the exact factor 2026-09-29/30 (R4). No paper or calculation supplies it.
  banked c_T reduction (record): ~3.3x printed in the box (R4 convention A); assumed development target, not derived or cited (R17 c)
    (R11); applies to every sector (R11 ch08-2e5-with-fermions A); not banked in 2033 (R11 A)
  V_2033 = 120 (15x8), N_f = 2, 2-component spinor, N_anc = 40 (30 bath + 10 workspace)  app05:156-164, 95
  N_Trot(2033) = t_max/dt = (10/m_phi)/(0.1/m_phi) = 100                     app05:82
  eps_C = 3e-3 (since 2026-10-12, was 1e-3), N_bin = 7 (since 2026-11-09, was 100, then 8), m_max = 33, the deepest
    circuit that fits 1e9 T, C_est/(p0^2 eps_C^2 m_max) = 7.8e3 queries per bin and 5.4e4 over the 7 bins, C_est = 1
    (R16). Was 3.0e4 per bin at eps_C = 1e-3 and unit flag contrast  app05:83, 88-89, 166-168
  2033 hard-op envelope 1e9, 2028 cap 1e5 (DOE RFI)
  t_gate_s = 1 us per T; shot_overhead_s = 0.1 ms (register init, final readout, decode; R17 g_rate)  app05:130, 151
    E27 (r23): one machine everywhere; no machine count is formed. R25 tiers and walls: see the wall-time section below.
  fault budget 0.1 expected faults per shot (R3)                             app05:131, 167
  interim variant (a record: the chapter dropped it on 2026-10-08): 4^2, N_phi=4, N_f=2 -> 96 system + 17 workspace
    = 113, then printed ~115  app05:176-177
  The 2028 run drops the fermion arm for resolution (N_phi=4 cannot resolve the biased well; the fermion
  arm enters at N_phi=16, 288 system qubits at 6^2, and waits for 2033); the T numbers are facts, not
  the reason (R11b gap-logic; R12 light touch, app05:91, 181).
WHAT IS NOT DERIVED HERE
  The 3-4x reduction (development target); the box banks 3.3 exactly, printed results rounded once (R4).
  R17 (c): the chapter states it as an assumed development target, neither derived nor cited; 'derived here'
  in the box applies to c_T only.
R17 (e) CHECK: the Fermion_Primitives (FP, arxiv_2612_19261) hop prices gauge-covariant hops; Ch.8 has no gauge field, so no
  color squish or diagonalizer enters and groups.hop_link_cost does not apply. Mass + Wilson term: 4 R_Z per
  site-step = FP (arxiv_2612_19261) Eq. 52, 2N at d = 2, N = N_c N_f = 2 (groups.wilson_mass_rotations(1, 2, 2)).
  Spinor basis change: FP's 8N T per link (W+ and W- at the two ends) would give 32 T per site-step; Ch.8 uses
  16 T because at r = 1 the hop is rank one with the same vector at both ends, so one pi/4 Givens per site per
  direction (in and out) serves every link of that direction. At FP's count c_T(2033) would rise by 16 T
  (0.6%). Nothing moves.
  Gibbs-state prep (2033), the diabatic ramp along the metastable branch (2028; the chapter said 'adiabatic ramp'
  until 2026-11-09), the Lindblad dissipator and the basin projector: carried
  at 0 T, UNSOURCED. Boundary conditions: c_T counts d = 2 links per site (periodic); open boundaries
  remove at most 1/L of the links (e.g. 8 of 240 on the 15x8 cylinder), not taken.
  MLAE queries/bin and m_max cited to arxiv_1904_10246, arxiv_2012_03348; C_est = 1 rests on the author-adopted
  branch prior (R16); the LIS sensitivity constant 1.457 derived here from Suzuki's Fisher information (R15). Since R13 the 2033 rotations are
  synthesized to the deepest MLAE circuit's budget (fixed point above); the 2028 box and the interim
  instance are single circuits and keep their own-circuit budget. Since r25 the 2033 nucleation circuits are
  single circuits too and are synthesized to their own budget (2.656e7 T at t, 8.45e6 T at t/3).
  The f_eq-weighted integrated asymmetry S_int is COMPUTED on the chapter's 15-site axis, read at t_max (2026-11-09,
  sint/scatter15.py, referee SR-ch8-1): 1.6e-2; 2.1e-2 on the 800-site chain of sint/scatter.py (2026-10-12), which the
  15-site axis never reaches; until 2026-10-12 the first-result tier took S_int = 1e-3 (the chapter's per-k estimate).
  The Delta-n wall scales as S_int^-2.
REFEREE REVISION (2026-10-04; editorial_review/REFEREE_REPORT.md B2, B3, G2; responses/ch08.md)
  G2: the 2033 headline (Result.hard_ops, PUBLISHED, Table 1.1) is the deepest executed circuit, m_max base
  circuits = 33 x 2.958e7 = 9.76e8 T, printed '>~9.8e8' because state preparation is unpriced. The base circuit
  (2.958e7) stays the per-query unit of every wall time (intermediates t_per_shot, base_circuit_s). Result.shots is
  the number of depth-33 circuits (9.18e4), so shots x hard_ops = queries x base circuit. The landscape row is
  conditional (preparation unpriced).
  B2 (derived here): the Delta-n base circuit is the unitary A = U_evo U_pk U_vac. U_vac is the vacuum of the wall
  background (Eq. deltan as written: f_eq carried classically, as a bin or a label amplitude); the Lindblad bath with
  mid-circuit resets supplies no A^dagger, and a purified Gibbs state (thermofield double) would double the
  960-qubit system register. Each Grover iterate = A^dagger, A, S_chi, S_0. Bounds derived here (not added to the
  count): S_chi = incident-side charge of <= n_modes = 480 occupations counted into a 9-bit register by controlled
  increments (<= 10 Toffolis each, ~20 ancillas; the arxiv_1902_10673 adder tree needs ~476 ancillas the register
  lacks), computed and uncomputed; S_0 = controlled phase on the ~1000-qubit input, lq - 2 Toffolis; together
  7.42e4 T per iterate (0.25% of the base circuit). S_chi is a threshold flag, not a projector onto a reflected
  particle: the Slater-determinant vacuum has no sharp half-system charge, and the C-odd vacuum polarization of
  the wall is a background; contrast and background are not quantified (NEEDS_AUTHOR). Packet: one fermion mode, <= n_modes - 1 Givens per charge, 2 charges,
  2 rotations per Givens, x2 for the selector control: 1.05e5 T. Free-fermion Slater determinant: <= n(n-1)/2
  Givens of two rotations (as Ch. 7): 6.30e6 T (21% of the base circuit). First-result label-controlled packets:
  <= 2^7 x packet = 1.34e7 T. The interacting dressing of U_vac is not priced. r = preparation / evolution.
  Depth cap with preparation: A costs (1 + r) x evolution; m_max = floor(1e9 / T_A) at the rotation budget of
  round(m (1 + r)) base circuits, iterated to its fixed point (prep_sensitivity). Delta-n walls grow ~(1 + r)^2:
  r = 1 -> m_max 16, odd depth 15, 12.5 yr per campaign Delta-n point (2.84 at r = 0).
  The 30 bath ancillas are not used by any Delta-n circuit (the bath serves the nucleation circuits only), so the
  first result's rotation workspace A = 33 needs no borrowing ruling.
OPEN ITEMS B2 / B5 / G4 (2026-10-05; responses/ch08.md 'Open items'; scratch scripts chopen/ch08/)
  B2 preparation, now priced per application of A (the r26 'bounds, not added' are superseded):
    scalar product state, N_phi - 1 = 15 rotations per site (binary-tree amplitude loading about phi_cl(z)): 1800 rot;
    fermion vacuum of the z-dependent wall, block-diagonal in k_y: 8 sectors x (N - eta) eta = 30 x 30 Givens
      (arxiv_1711_05395 Eq. n_gates), 2 rotations each: 14400 rot (was the dense 480*479/2 bound, 6.3e6 T);
    inverse 8-point fermionic FFT on 60 chains, rotation-free (arxiv_1902_10673 :1102): F_2 = 2 T, twiddles <= 1 T,
      32 T per chain, 1920 T;
    selector-controlled packet in one k_y sector, <= 59 Givens per charge: 472 rot.
    Total 4.59e5 T = 1.55% of the evolution (r_free). The rotations join the synthesis budget. A depth-m circuit also
    executes (m - 1)/2 reflection pairs (7.42e4 T each), so the headline is 33 x 3.0056e7 + 16 x 7.42e4 = 9.93e8 T.
    Depth 33 leaves 0.71 Trotter steps of headroom per application: any dressing ramp lowers the depth. The ramp
    (gradient, anharmonicity and Yukawa of the fluctuations) is r x the evolution, unpriced: r = 0.2 -> depth 27,
    9.7 yr per campaign point; r = 1 -> depth 15, 29 yr. First-result circuits carry 2^7 label-controlled packets
    (<= 1.66e6 T), so their A is 3.17e7 and they run at depth 31.
  B2 flag contrast (flag_contrast): particle branch [Q_inc >= 1], antiparticle [Q_inc >= 0] give
    a = 1/2 + delta/2 + p0 A_R/2, p0 = P(vacuum fluctuation q = 0) from the free-vacuum full counting statistics on the
    incident half: 0.571, 0.658, 0.767 at a m_f = 0.25, 0.5, 1 (one-flavor variances 0.32, 0.23, 0.14 reproduce the
    verifier). Queries x 1/p0^2 = 2.31 at a m_f = 0.5 (assumed = a m_phi). delta = 0: C' (c -> W c^dag, W = sigma_1 in
    flavor x sigma_1 in spinor) commutes with H term by term at any real phi (c_prime_residual = 0 on a C-violating
    wall), so the vacuum Q_inc distribution is symmetric. C' maps a flavor-L particle onto a flavor-R antiparticle
    with the same density at all times, so the flavor-summed Delta n vanishes exactly; the readout uses flavor-L
    packets in both branches (A_R = R(pL) - R(pbarL) = R(pL) - R(pR)). Walls: campaign Delta-n point 6.67 yr (was 2.84),
    first-result point 246 d (was 93), first result 1.41 yr (0.58), campaign 70.0 yr (31.7), 14.0x the horizon (6.3),
    scan + first result 4.67 yr (3.84).
  B5 (filtered_jump_t): arxiv_2311_09207 Thm. L_cost: ~beta of controlled Hamiltonian simulation per unit Lindblad
    time on a patch of radius v_LR beta; ||sum A+ A|| <= 1 with adjoints included. beta = 1/m_phi = 10 dt; patch 5x5;
    c_T at the nucleation circuit's own budget (2212.9): 5.53e5 T per unit time. A sweep over the >= 2V = 240 scalar
    jumps: 1.33e8 T = 5.0 nucleation circuits; the 1e9 envelope holds 7.3 sweeps. Lower-end estimate (uncontrolled,
    polylogs dropped); the sweeps to mix are unknown, so Gibbs prep and dissipator stay at 0 T (UNSOURCED).
  G4: Poisson faults, mean lam; p_f = 1 - e^-lam = 0.095 at the R3 budget. a_obs = (1 - p_f) a + p_f q_f, so the A_R
    estimate is scaled by 1 - p_f and shifted by 2 p_f (q_f - 1/2)/(m p0) <= p_f/(m p0) = 4.4e-3. Below the first
    result's sigma = S_int/3 = 3.3e-4 at m = 31: p_f <= 6.8e-3, eps_l <= 6.9e-12 per T; per bin (1e-3, m = 33):
    p_f <= 0.022, eps_l <= 2.2e-11. Idle locations: 1000 LQ x 993 s / 10 us = 9.93e10 qubit-cycles; at 1e-10 they add
    ~10 faults; 0.1 faults over T + idle needs 1.0e-12 per location (6.8e-14 for the first-result bias). No fault is
    heralded; the final occupation readout's total-charge check rejects X/Y faults on fermion qubits only. Null
    control: flavor-R antiparticle branch, a = 1/2 exactly by C'; equal-split difference quadruples the queries.
WALL TIME AND FACTORIES
  t_gate_s = 1e-6 s per T, shot_overhead_s = 1e-4 s per shot, ONE machine, serial (E27).
  Rulings R1/R2 (H. Lamm 2026-10-02) and the shot audit: Gamma/V is the slope of ln P_FV, so every nucleation
  point measures P_FV at two times. 2033: t/3 and t, 33 and 100 steps, 3e4 shots at each, 3x the single-time count.
  2028 since the ruling of 2026-10-11: t/2 and t, 10 and 20 steps, 1.8e4 shots at each, 6x the single-time count
  (was 1.5e4 at 4 and 12 steps). Each circuit is priced at its own depth.
  T-depth per shot. 2028: 28,779-30,929 for the 20-step shot, the re-derived range with 30 and 29 rotations in
  flight (ruling 2026-12-22 below. Was factory.json ch08, banked 5.4e3-7.0e3 at 12 steps, 29,700-38,500 at 20
  steps unreduced, F* 23-30). 2033 per base circuit, from factory.json:
  7.2e5 (A = 40, the 30 bath ancillas borrowed during the closed scattering segments) to 2.87e6 (A = 10 workspace).
  F* = N_T / D_T: 2028 29-31, 2033 10.3-41. Both >= 10, so the 10-factory baseline wall stands.
  First-result Delta-n circuits carry the ~7-qubit packet label, which leaves A = 3 workspace qubits:
  t_depth_2033_first 8.7e5 (A = 33, bath borrowed; F* 34) to 9.6e6 (A = 3; F* 3.1, the
  first result depth-bound at 0.115 yr instead of 0.103 yr; ~1.7 yr instead of ~0.58 yr at the earlier S_int = 1e-3).
  Mixed-depth runs enter depth_exports as full-circuit equivalents, shots x T_i / T_headline (depth scales with
  T under the ancilla-bound schedule); the walls themselves are summed circuit by circuit.
  2028 (one tier): one parameter point, slope to 20% -> wall_campaign_s 2.40e4 s = 6.7 h (was ~54 min with 1.5e4
  shots at 4 and 12 steps and the assumed 3.3x reduction); wall_first_result_s = None.
  2033 first result: 3-sigma detection of Delta n at T_c and 0.9 T_c (9/(p0^2 S_int^2 m_top) = 2.6e3 queries per
  point at S_int = 1.6e-2; 1.5e3 at the 800-site 2.1e-2, 2.73e5 at the earlier 1e-3) plus the slope at both temperatures
  -> wall_first_result_s ~38 d (records: ~37 d at 2.1e-2, ~0.58 yr at 1e-3).
  2033 campaign: 10 Delta-n points at +-3e-3 per bin over 7 bins (5.4e4 queries each) plus the slope at the
  same 10 temperatures at one Delta theta_C (ruling 2026-11-12, card RF3-ch8-M3) -> wall_campaign_s 0.84 yr (records: 0.85 yr at 7 T per Toffoli, 3.8 yr
  with the 100-point (T, Delta theta_C) scan, 2026-11-09, 7 bins; 3.9 yr at 8 bins since eps_c = 3e-3 on 2026-10-12, 32 yr at
  100 bins, 8.6 yr at 8 bins and eps_c = 1e-3); the scan plus the first result 0.36 yr (was 3.3; 0.33 until 2026-12-29, without the second point's doubled shots).
RULING 2026-12-19, AFTER THE EXPLICIT CIRCUIT (H. Lamm. Circuit: circuits/ch08_scalar_bubble, its README sections 7 and 10)
  The 2028 shot and both 8^2 family rows now exist as explicit circuits. Five rulings followed. No headline moves:
  174 qubits and 909,451.66 T at 6^2, 194,392.39 T and 972,343.21 T on the family rows (the N_phi = 4 row was
  replaced by N_phi = 8 later the same day, see FAMILY ROW below).
  R1 product formula (trotter_form_2028). The 2028 circuits are (K V)^(n-1) K V^(1/2): the step U_K U_V with the
    angles of the first diagonal layer halved. This is the second-order (Strang) product without its last half
    diagonal layer. The gate counts are those of n first-order steps, so N_gate = N_Trot V c_T stands. Was first
    order, (K V)^n.
  R2 the assumption, stated once. The readout is in the field basis: P_FV is a function of the measured field
    values. A diagonal layer at the end of the circuit thus changes no outcome probability. Two layers are omitted
    under this one assumption: the last half diagonal layer of the Strang product (R1) and the last centering layer
    of the Fourier transform. The model never counted the last centering layer. The first-order circuit that keeps
    it is a record: 911,117 T at 6^2 (72 rotations and 36 T gates more), 194,456 and 975,311 on the family rows
    (last_centering_counts, with_last_centering, intermediates *t_with_last_centering_layer). A readout outside
    the field basis needs both layers (t_second_order_any_readout, a model call, no circuit was built for it).
  R3 workspace label (n_anc_2028). The 30 ancillas are Fourier-transform workspace: the AND ancillas of the
    controlled phases of the QFTs. Was 'Trotter control, basin projector'. The count stays 30 and the register
    174. The circuit does not derive the 30: it runs with 1 ancilla (145 qubits) and uses 36 with one per site
    (180). The T-depth input t_depth_2028 was kept by this ruling (reversed on 2026-12-22, see the ruling of that
    date below). It came from factory.json, a file that is not in the
    repository, and it treated the 30 as synthesis ancillas of the rotations in flight. The circuit's own depths are
    records (t_depth_circuit_unlimited_2028, rotation_layers_circuit_2028): 16,736 with no limit on the rotations
    in flight, 28,823 and 29,847 with at most 30 and 29 in flight, against that input's 29,700 to 38,500.
  R4 the N_phi = 4 family row is a gate count only. Its four field values are 1.58 apart against a site width of
    0.53 and the first oscillator gap on that grid is 61% low (family_nphi4_*). Its circuit has no Toffoli and uses
    no ancilla (128 qubits against the row's 158). Superseded the same day by the FAMILY ROW ruling below.
  R5 conventions kept (superseded on 2026-12-20 by the 4-T AND ruling below). A Toffoli is 7 T. The 4 T of a
    measured AND is not adopted. The controlled phases of the
    QFT are uncomputed by measurement at 0 T (qft_cost): this is the model's convention and the headline circuit
    follows it. A unitary uncompute costs a second Toffoli per controlled phase, 939,692 T at 6^2
    (t_unitary_uncompute).
  Trotter error behind R1, on a toy lattice and not on the benchmark (circuits/ch08_scalar_bubble/
    independent_check.json): 2x2 periodic, N_phi = 16, 20 steps of tau = 0.2 from a Gaussian product state at the
    false vacuum, against second-order steps 64 times shorter. State infidelity 0.189 first order, 0.016 second
    order. Probability that every site is below the barrier top after 20 steps: 0.240 exact, 0.184 first order,
    0.222 second order and the headline form. Its log ratio between 10 and 20 steps is 30% high at first order
    and 8% high at second order. On 3x2 periodic at N_phi = 8 the same log ratio is 24% high at first order and
    14% high at second order.
  Not ruled and unchanged: couplings (stand-ins since 2026-12-20), shots, the slope design, the wall-time rule, the
  2033 rows.
FAMILY ROW, RULING 2026-12-19 (H. Lamm, after R4)
  The 8^2 family row moves from N_phi = 4 to N_phi = 8 (3 qubits per site, 12 steps, n_phi_family). Its eight
  field values are 0.96 apart against a site width of 0.53 (1.8 site widths), and the first oscillator gap on that
  grid is 8.6% low (family_nphi8_*). The row: 192 field qubits + 30 = 222 LQ, inside the DOE 2028 range of
  150-250. c_T 624.3, 479,448.88 T raw (480,928.98 with the last centering layer). The QFT at n_q = 3 has one
  controlled-T, so the circuit uses the 30 workspace qubits and has 1,536 Toffolis. The N_phi = 4 numbers stay as
  records (superseded_family_8x8_nphi4_*: gate count only, 61% first-gap error), out of INSTANCE_ROWS.
RULING 2026-12-20 (H. Lamm, after the same circuit)
  Measurement time. The headline shot uncomputes its 4,320 QFT AND ancillas by mid-circuit measurements with
    Clifford feed-forward (1,536 in the N_phi = 8 family row). A layer of them waits one reaction time
    (meas_layer_s, common.MEAS_LAYER_TIME_S). The circuit's walk has 240 measurement layers in sequence (12 per
    step) and they add in full to its T-depth (meas_layers_circuit_2028). The reaction depth is 29,940-38,740
    against the T-depth 29,700-38,500, N_T / D_R 23.5-30.4 against F* 23.6-30.6. Both are above 10, so the T
    supply sets each shot and the wall stays 6.8 h. The printed F* stays N_T / D_T as Ch. 1 defines it. The
    family row (72 layers, record meas_layers_family_2028) has no wall. The 2033 rows are not changed.
  Couplings. The 2028 benchmark's couplings are stand-ins, lambda m^2 / 2 g^2 = 0.5 and lambda = 0.194 m_phi, as in
    the circuit (alpha_stand_in_2028, lambda_stand_in_2028). The counts do not depend on them.
  Boundary. The lattice is periodic (links_per_site = 2), as the circuit is. The chapter now says so.
RULING 2026-12-20, 4-T AND (H. Lamm, R1)
  A Toffoli is counted as a temporary AND, 4 T into a fresh ancilla, uncomputed by measurement at 0 T
  (arxiv_1709_06648; common.T_PER_TOFFOLI["and"]), wherever the chapter has the spare qubit. The QFT controlled
  phases already target counted workspace ancillas and are measured away, so 7 -> 4 needs no qubit. The S_chi
  counter increments are ANDs into its ~20 counted ancillas at 4 T each; the counter is uncomputed unitarily, so
  both halves stay counted. Held at 7 T: the 2033 S_0 reflection (s0_toffoli_convention). Its lq - 2 = 998
  Toffolis assume ~997 clean ancillas that the 1000-qubit register does not hold. Effect: 2028 909,451.66 ->
  896,491.66 T (c_T 1263.1 -> 1245.1), 2033 deepest MLAE circuit 9.930e8 -> 9.855e8 T. The measurement layers are
  unchanged by the price (the reaction depth is the same circuit's). 2033 rows: the ANDs sit in the exact QFTs, one
  measurement layer per AND layer, at most 2 n_q - 4 = 4 per site-step against a rotation path of ~2.4e3 T per
  site-step. As in the 2028 circuit, sites that share an AND ancilla measure in turn, so a base circuit (one
  application of A, 100 steps) has 100 x ceil(120 / A) x 6 measurement layers: 1,800-7,200 against a T-depth of
  7.2e5-2.87e6, and 2,400-24,000 for the first-result circuits (A = 33 to 3) against 8.7e5-9.6e6
  (meas_layers_2033). D_M adds 0.25% at most. N_T / D_R stays above 10 at the borrowed end, so the walls, set by
  the T supply, do not move. The unborrowed first-result record takes D_R (first_result_yr_unborrowed).
RECORDS 2026-12-21 (referee cards R4-ch08-N02 to N06, each accepted as "keep, record the source in the model")
  No exported number moved. The audit files factory.json and shot_audit.json and the scratch file ch8_heur are not
  on disk. What the repository can derive again is stored under applications/ch08_baryogenesis/ and the tags point
  there. rotation_layer_depth is the rule: at most A rotations in flight, n ceil(N_rot / A) t_rot for n steps.
  N02, t_depth_2028 (tdepth/derive_tdepth.py). With 30 and 29 rotations in flight the step structure gives 28,779
    and 30,087, the built circuit 28,823 and 29,847 by rotation layers and 29,731 and 30,929 with its exact gates.
    The lower end of the input (29,700) agrees. The upper end (38,500) differs: it is 90 rotation layers per step,
    22 rotations in flight. No record says why. Derived F* 29-31 against the input's 23-30. The input was kept on
    2026-12-21 and replaced by the derived range on 2026-12-22 (ruling below).
  N03, t_depth_2033 (same script). Step structure at A = 40 and 10: 7.16e5 and 2.86e6, 0.6% and 0.2% below the
    input. Agrees. F* = A (1 + exact T over rotation T) when A divides the 10,440 rotations of a step, so F* >= 10
    holds at A = 10.
  N04, t_depth_2033_first and the 11% (same script). Step structure at A = 33 and 3: 8.69e5 and 9.54e6, 0.1% and
    0.6% below the input. Without the borrowed bath ancillas the first result takes 11.4% longer at the derived
    depth and 11.5% at the input. Agrees with the printed 11%. label_register_first = 7 has no derivation on
    record. The 56 bins need 6 qubits.
  N05, bath_mixing_sweeps (mixing/mixing_heuristic.py). The note's arithmetic gives tau = 4.0-4.5 sweeps and a cold
    start of 18.4-20.7, the upper end of the band. The lower end 3 is not reproduced (2 tau = 8). It needs tau = 1.5
    sweeps, which no record gives. The band was also not redone for the nucleation lattice at a m_phi = 1.
  N06, n_bath_anc_2033. Tagged Assumed. The cited sampler gives its resettable ancillas as O~(1) with no number,
    and the model builds no register for the dissipator.
RULING 2026-12-22 (H. Lamm, card R4-ch08-N02-F, option (a) "Print the re-derived range")
  t_depth_2028 takes the re-derived depths of tdepth/tdepth_results.json (y2028.derived_band): 28,779 to 30,929 for
  the 20-step shot. This reverses the ruling of 2026-12-19 (R3) and the record ruling of 2026-12-21 (N02), which
  kept the factory.json input. The lower end is the step structure with 30 rotations in flight. The upper end is
  the built circuit with its exact gates on 29 synthesis slots. Stored form: the input is now the T-depth of the
  unreduced 20-step shot itself (t_depth_2028_ref_steps = 20), so the model no longer multiplies it by the 3.3 of
  ct_reduction_banked. It still scales it by n_trot_2028 / t_depth_2028_ref_steps, which is 1. Was (5.4e3, 7.0e3)
  per 12-step shot at the assumed 3.3x reduction, 29,700 to 38,500 after x 3.3 x 20/12.
  Moved: t_depth_per_shot 29,700-38,500 -> 28,779-30,929, F* 23.3-30.2 -> 29.0-31.2 (printed 23-30 -> 29-31),
  the depth bound floor_wall_s 8.0e3-1.03e4 s -> 7.7e3-8.3e3 s, the reaction depth 29,940-38,740 ->
  29,019-31,169 and N_T / D_R 23.1-29.9 -> 28.8-30.9. Not moved: the register, the T count, the shots and the
  6.7 h wall time, since F* stays above 10 and the T supply still sets each shot.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, fields, replace

from estimates.common import (RFI_SRC, RFI_LQ_2028, RFI_T_2028, RFI_LQ_2033, RFI_T_2033, RFI_EPS_L,
                              SECONDS_PER_YEAR as _SECONDS_PER_YEAR)   # shared anchors (2026-10-09)
from estimates.common import (Assumed, Cited, Stated, Uncited, Tagged, Primitive,
                              CircuitStatus, Result, Published, ERAS,
                              EPS_SYN, EPS_SYN_SRC, SYNTHESIS_SRC, eps_rot_for, t_per_rotation, toffoli_t,
                              depth_exports, REACTION_TIME_S, MEAS_LAYER_TIME_S, MEAS_LAYER_SRC)

TEX = "app05"          # applications/app05_baryogenesis.tex
REC_TDEPTH = "applications/ch08_baryogenesis/tdepth/derive_tdepth.py"   # T-depth records of 2026-12-21 (cards R4-ch08-N02 to N04); the 2028 input since 2026-12-22
SEC_PER_YR = 365.25 * 86400.0
SEC_PER_DAY = 86400.0
DERIVED = "derived here (R12 item 14)"
SRC_SCALAR = "arxiv_2407_13819 Eq. rzTrotter (:1756-1762); arxiv_2210_07985 Eqs. trdispl-trphi4 (:374-435)"
SRC_KIN = "arxiv_2210_07985 Eqs. fftqft, trpi2 (:350-356, :397-407)"

# inputs that must be strictly positive for the model to mean anything
_POSITIVE = ("v_2028", "n_phi", "n_phi_small", "n_phi_family", "spinor_components", "lz_sites", "lperp_sites",
             "a_mphi", "v_family", "v_interim", "links_per_site", "lattice_dims", "eps_syn",
             "ct_reduction", "ct_reduction_banked", "n_trot_2028",
             "t_max_2033", "dt", "fault_budget_per_shot",
             "shots_2028", "shots_nucleation_2033", "eps_c", "n_bin", "envelope_2033", "cap_2028",
             "accuracy", "t_gate_s", "n_scan_points", "n_dn_points",
             "slope_times", "slope_early_fraction_2028", "slope_early_fraction_2033", "decrement_ref_time_2028",
             "detection_sigma", "n_points_first",
             "s_int", "s_int_long_chain", "s_int_readout_band", "t_depth_2028", "t_depth_2028_ref_steps", "t_depth_2033", "t_depth_2033_first",
             "sigma_over_mphi2", "nucl_lz_sites", "nucl_lperp_sites", "nucl_a_mphi", "nucl_alpha", "nucl_bubble_energy",
             "nucl_bubble_energy_continuum", "nucl_lambda_over_mphi", "nucl_second_point_decrement_ratio",
             "bath_mixing_sweeps", "bath_mixing_sweeps_central", "n_trot_family",
             "horizon_yr", "t_2028_box", "am_f", "beta_mphi", "lr_patch_radius", "idle_cycle_s")


@dataclass(frozen=True)
class Assumptions:
    # ---- lattice and registers ------------------------------------------
    v_2028: Tagged = Stated(36, f"{TEX}:49,122", "6^2 (2+1)D lattice, 36 sites")
    n_phi: Tagged = Stated(16, f"{TEX}:122,157", "N_phi=16 (4 qubits/site); resolves both minima and the barrier")
    n_phi_small: Tagged = Stated(4, f"{TEX}:134,176", "N_phi=4 (2 qubits/site) in the interim variant and the superseded "
                                 "N_phi=4 family record (superseded_family_8x8_nphi4_*)")
    n_phi_family: Tagged = Stated(8, "ruling 2026-12-19 (H. Lamm), after the explicit circuit",
                                  "N_phi=8 (3 qubits/site) in the 8^2 family row. Was n_phi_small = 4, a gate count "
                                  "only with a 61% first-gap error (family_nphi4_*). At N_phi = 8 the error is 8.6% "
                                  "(family_nphi8_first_gap_error)")
    n_f_2033: Tagged = Stated(2, f"{TEX}:156,163", "2 Wilson-fermion flavors; 2N_f=4 fermion qubits/site")
    spinor_components: Tagged = Stated(2, f"{TEX}:95", "2^floor((D+1)/2)=2-component Dirac spinor in 2+1D")
    n_anc_2028: Tagged = Stated(30, f"{TEX}:93,126-127", "30 ancillas: Fourier-transform workspace, the AND ancillas of the "
                                "controlled phases of the QFTs (ruling 2026-12-19, after the explicit circuit, was '~30 "
                                "ancilla: Trotter control, basin projector'). The count is the chapter's. The explicit "
                                "circuit does not derive it: it runs with 1 ancilla (145 qubits) and uses 36 with one "
                                "per site (180)")
    n_anc_2033: Tagged = Stated(40, f"{TEX}:95,164", "40 ancilla (30 bath + 10 workspace)")
    n_bath_anc_2033: Tagged = Assumed(30, "Lindblad bath, 30 shared ancillas (reset each step). The count is the chapter's "
                                      f"allocation ({TEX}:111,148) and is not derived. The dissipative step the model "
                                      "assumes (gibbs_cost_model, arxiv_2311_09207 Thm. L_cost, main.tex:397-411) gives its "
                                      "resettable ancillas only as O~(1), polylogarithmic in t, beta, ||H||, n, 1/epsilon and "
                                      "|A|, on top of those of the jump block-encoding and the Hamiltonian simulation. It "
                                      "gives no number. The model counts the dissipator at 0 T and builds no register for "
                                      "it. With the 10 workspace qubits the register is 960 + 40 = 1000. No derivation on "
                                      "record, card R4-ch08-N06, 2026-12-21. Was tagged Stated",
                                      f"{TEX}:111,148 (stated, not counted)")
    n_anc_generic: Tagged = Stated((10, 40), f"{TEX}:86", "'N_anc ~ 10-40' in the scaling section")
    lz_sites: Tagged = Stated(15, f"{TEX}:114,156", "15-site scattering axis")
    lperp_sites: Tagged = Stated(8, f"{TEX}:114,156", "8-site transverse direction")
    a_mphi: Tagged = Stated(0.5, f"{TEX}:157", "a m_phi = 0.5")
    v_family: Tagged = Stated(64, f"{TEX}:134", "8^2 family rows")
    v_interim: Tagged = Stated(16, f"{TEX}:176", "4^2 interim scalar+Wilson-fermion variant")
    family_nphi8_grid_spacing: Tagged = Assumed(0.96, "RECORD behind the family-row ruling of 2026-12-19: spacing of the "
                                                "eight field values of the N_phi = 8 family row, in the field units of the circuit",
                                                "circuits/ch08_scalar_bubble/counts.json (digitization, dphi)")
    family_nphi8_site_width: Tagged = Assumed(0.53, "RECORD (family row): free-field width of one site in the false vacuum, "
                                              "same units. The grid spacing is 1.8 site widths",
                                              "circuits/ch08_scalar_bubble/counts.json (digitization, sigma_phi)")
    family_nphi8_first_gap_error: Tagged = Assumed(0.086, "RECORD (family row): the first gap of an oscillator of the site "
                                                   "width on the eight-point grid is 8.6% below the exact gap (61% at "
                                                   "N_phi = 4)",
                                                   "circuits/ch08_scalar_bubble/independent_check.json (physics, oscillator)")
    family_nphi4_grid_spacing: Tagged = Assumed(1.58, "SUPERSEDED 2026-12-19 by N_phi = 8 (family_nphi8_*). RECORD behind ruling "
                                                "2026-12-19 (R4): spacing of the four field values "
                                                "of the N_phi = 4 family row, in the field units of the circuit",
                                                "circuits/ch08_scalar_bubble/counts.json (digitization, dphi)")
    family_nphi4_site_width: Tagged = Assumed(0.53, "SUPERSEDED 2026-12-19. RECORD (R4): free-field width of one site in the false vacuum, same units. "
                                              "The grid spacing is 3.0 site widths",
                                              "circuits/ch08_scalar_bubble/counts.json (digitization, sigma_phi)")
    family_nphi4_first_gap_error: Tagged = Assumed(0.61, "SUPERSEDED 2026-12-19. RECORD (R4): the first gap of an oscillator of the site width on the "
                                                   "four-point grid is 61% below the exact gap. The N_phi = 4 row is "
                                                   "thus a gate count only",
                                                   "circuits/ch08_scalar_bubble/independent_check.json (physics, oscillator)")
    workspace_interim_prior: Tagged = Stated(30, f"{TEX}:177", "'~30-qubit amplitude-estimation workspace' of a phase-register estimator, "
                                             "of which ~13 qubits are the phase register; MLAE needs no phase register")
    workspace_interim: Tagged = Stated(17, f"{TEX}:177", "'~17-qubit amplitude-estimation workspace ... a workspace budget, "
                                       "not an itemized count' = 30 - 13 (MLAE needs no phase register)")
    lq_interim_quoted: Tagged = Stated(115, f"{TEX}:177", "'The total is ~115 LQ'; 96+17=113")
    lq_two_register_quoted: Tagged = Stated(190, f"{TEX}:177", "'two-register protocol ... ~190': 96+96=192")

    # ---- c_T derivation inputs ---------------------------------
    lattice_dims: Tagged = Stated(2, f"{TEX}:49,156", "2+1D: d = 2 hopping directions")
    links_per_site: Tagged = Assumed(2, "d = 2 links per site, as for periodic boundaries (arxiv_2407_13819 E_D); periodic on the "
                                     "square 2028 lattices; the 2033 15x8 cylinder is open along its 15-site axis, "
                                     "8 of 240 links fewer (~1% of c_T), so the 2033 count is slightly conservative", "derived here")
    wilson_r: Tagged = Assumed(1, "Wilson parameter r = 1: the hopping matrix (r beta - i alpha_j)/2 has rank 1", "derived here")
    eps_syn: Tagged = Cited(EPS_SYN, EPS_SYN_SRC, "report-wide: total synthesis error per circuit 1e-2; eps_rot = sqrt(eps_syn/N_rot)")
    rot_synthesis: Tagged = Cited("rus", SYNTHESIS_SRC, "report-wide: 1.15 log2(1/eps_rot) + 9.2 T per rotation")
    toffoli_convention: Tagged = Cited("and", "main-overview:39 (report-wide); ruling H. Lamm 2026-12-20",
                                       "4 T per temporary AND, measured uncompute at 0 T (arxiv_1709_06648): the QFT "
                                       "ANDs and the S_chi counter target counted ancillas. Was 7 T (rulings R5, "
                                       "2026-12-19)")
    s0_toffoli_convention: Tagged = Assumed("textbook", "2033 S_0 reflection held at 7 T per Toffoli (ruling "
                                            "2026-12-20): its lq - 2 Toffolis assume ~997 clean ancillas not in the "
                                            "1000-qubit register, so there is no spare qubit for the AND", "ruling H. Lamm 2026-12-20")
    # printed c_T values (echoes of the derived numbers; checked against the model in the tests)
    c_t_2028_quoted: Tagged = Stated(1.25e3, "r12 record", "c_T 1245.1 T/site/step at 20 steps at 4 T per AND (1263.1 at 7 T; "
                                     "the rotations of a longer shot are synthesized tighter; 1221.8 at 12 steps); derived here, "
                                     "no longer printed since the Oct 6 cut")
    c_t_2033_quoted: Tagged = Stated(2.4e3, f"{TEX}:91,165", "'c_T ~ 2.4e3 (1.6e3 scalar, 8.9e2 fermion)' at the deepest circuit's budget (2.5e3 at 7 T per Toffoli, before 2026-12-20)")
    c_t_range_quoted: Tagged = Stated((1.2e3, 2.4e3), f"{TEX}:82", "'c_site of 1.2e3 in 2028 and 2.4e3 in 2033' (1.3e3 and 2.5e3 at 7 T per Toffoli, before 2026-12-20); the unprinted 8^2 N_phi=8 family row has 6.2e2 (family_8x8_nphi8_c_t), the superseded N_phi=4 row had 2.5e2")
    ct_reduction: Tagged = Assumed((3, 4), "model-internal sanity span for the banked ~3.3x (not printed in the chapter); "
                                   "assumed development target, not derived or cited", "")
    ct_reduction_banked: Tagged = Assumed(3.3, "assumed development target, not derived or cited: "
                                          "'divided by an assumed ~3.3x reduction that is a development target, not derived "
                                          "or cited'; carried exactly, printed results rounded once",
                                          f"{TEX}:91,126,162,163,179")
    t_2028_box: Tagged = Stated(9.0e5, f"{TEX}:130", "2028 benchmark '>~9.0e5' at 4 T per AND (9.1e5 at 7 T before 2026-12-20), the computed count (RV1118-8d, H. Lamm "
                                "2026-11-18: 'lead and only use 9.1e5 for the benchmark and table'; was '2.8e5 (9.1e5 before "
                                "the assumed 3.3x step reduction)')")
    t_2028_reduced_quoted: Tagged = Stated(2.7e5, f"{TEX}:175", "Algorithm development list: 'a 3.3x smaller c_site ... "
                                           "2.7e5 T' = 8.965e5/3.3 (RV1118-8d; 2.8e5 at 7 T)")
    t_with_fermions_6x6_raw_quoted: Tagged = Stated(8.5e5, f"{TEX}:91", "'8.5e5 T raw': 1973.0 x 36 x 12 = 8.523e5")
    t_with_fermions_6x6_quoted: Tagged = Stated(2.6e5, f"{TEX}:91", "'~2.6e5 T with the same reduction applied to every sector'")
    c_t_with_fermions_6x6_quoted: Tagged = Stated(2.0e3, f"{TEX}:91", "'c_T ~ 2.0e3'")
    system_qubits_with_fermions_6x6_quoted: Tagged = Stated(288, f"{TEX}:91", "'288 system qubits' = 36 x (4 + 4)")

    # ---- Trotter --------------------------------------------------------------
    n_trot_2028: Tagged = Stated(20, f"{TEX}:59,97", "'20 steps at the same delta t', to t = 2/m_phi: both slope times "
                                 "(10 and 20 steps) inside the chapter's 1-2/m_phi exponential window (ruling "
                                 "2026-10-11, was 12 steps with the early time 0.4/m_phi in the Zeno regime)")
    trotter_form_2028: Tagged = Stated("second_order_field_basis", "ruling 2026-12-19, after the explicit circuit",
                                       "product formula of the 2028 circuits: (K V)^(n-1) K V^(1/2), the step U_K U_V with "
                                       "the angles of the first diagonal layer halved. It is the second-order (Strang) "
                                       "product without its last half diagonal layer. ASSUMPTION, stated here once: the "
                                       "readout is in the field basis (P_FV is a function of the measured field values), "
                                       "so a diagonal layer at the end changes no outcome probability. Under this "
                                       "assumption the last half diagonal layer and the last centering layer of the "
                                       "Fourier transform are both omitted. The gate counts are those of n steps U_K U_V. "
                                       "Was first order, (K V)^n, with the same counts")
    n_trot_family: Tagged = Stated(12, "r16 record", "the 8^2 family rows and the interim 4^2 variant (no longer printed) "
                                   "were set at 12 steps to t = 1.2/m_phi; kept there as records")
    t_max_2033: Tagged = Stated(10.0, f"{TEX}:82,100", "t_max = 10/m_phi (units of 1/m_phi)")
    dt: Tagged = Stated(0.1, f"{TEX}:82,91", "'delta t = 0.1/m_phi'")
    t_window_2028: Tagged = Stated((1.0, 2.0), f"{TEX}:91,101,142", "'t ~ 1-2/m_phi', Zeno-to-exponential crossover")

    # ---- shots and readout ----------------------------------------------------
    shots_2028: Tagged = Stated(5e3, "r23 record", "single-time 20% count at t = 1.2/m_phi (r23 box '5e3'); it fixes the "
                                "ln P_FV decrement there, delta = 1/(N eps^2) = 5e-3, from which the slope shots follow")
    decrement_ref_time_2028: Tagged = Assumed(1.2, "time (1/m_phi) at which shots_2028 set the decrement; in the exponential "
                                              "regime the decrement grows linearly with t", "derived here 2026-10-11")
    n_rare_range: Tagged = Stated((1e3, 1e4), f"{TEX}:83 on 2026-10-06 (record; no longer printed)",
                                  "RECORD: 'N_rare ~ 1e3-1e4', the rare-event term of Eq. Nshot_baryo on 2026-10-06. The "
                                  "single-time count shots_2028 lies in it (shots_within_n_rare_range). The equation now "
                                  "prints 'N_nucl ~ (1.8-6)e4 shots per time', the two-time slope counts: 1.8e4 in 2028 "
                                  "(slope_shots_per_time), 3.0e4 and 5.9e4 in 2033 (nucleation_shots_per_time, "
                                  "nucleation_shots_per_time_0p9tc)")
    shots_nucleation_2033: Tagged = Stated(1e4, f"{TEX}:169", "nucleation arm '1e4 shots' per grid point")
    eps_c: Tagged = Stated(3e-3, f"{TEX}:63,115", "target precision on the per-bin asymmetry: 'a ninth of the largest "
                                                   "15-site bin', the largest per-bin |A_R| on the 15-site axis at t_max, 0.027 "
                                                   "(sint/sint15_results.json, max_abs_A of the reference run; 0.027/0.003 = "
                                                   "8.9). Until 2026-12-21 the chapter called it a tenth of the comparator's "
                                                   "typical bin (|A_R| 0.03-0.05 on the 800-site chain; author decision "
                                                   "2026-10-12, option 2; was 1e-3, the size the asymmetry itself was then "
                                                   "estimated at)")
    n_bin: Tagged = Stated(7, f"{TEX}:63,115", "'the 7 bins the 15-site axis resolves': floor(15/2) incident |k_z| > 0, "
                           "k_z = 2 pi n/15, n = 1..7, the bins sint/scatter.py samples (referee SR-ch8-1, 2026-11-09; was 8 = "
                           "floor(15/2) + 1, which counted k_z = 0, a mode with v_g = 0 that is not an incident packet; ruling "
                           "2026-10-11, batch 4 item 3b, set 8; was 'N_bin ~ 1e2', which the lattice cannot resolve)")
    mlae_queries_per_bin_quoted: Tagged = Stated(7.8e3, f"{TEX}:63", "'~8e3 queries per momentum bin' at eps_c = 3e-3 (C_est = 1, "
                                                 "x 1/p0^2 flag contrast; 2026-10-12, was '~7.0e4' at 1e-3)")
    c_est: Tagged = Stated(1.0, f"{TEX}:63", "author-adopted branch prior |p0 A_R| < sin(pi/66) = 0.048: "
                           "every circuit at m_max, Cramer-Rao constant one (Suzuki Fisher_final)")
    dn_branch_prior: Tagged = Stated(0.048, f"{TEX}:63", "'which we adopt as a prior rather than derive': |p0 A_R| < sin(pi/66) (author "
                                                     "choice); the comparator's largest bin gives p0 A_R = 0.037 (2026-10-12)")
    mlae_schedule: Tagged = Cited("single", "arxiv_1904_10246 Manuscript_v2.tex:238",
                                  "all circuits at m_max; LIS m = 1, 3, ..., m_max (:268, :271) kept as sensitivity")
    dn_estimate: Tagged = Assumed(0.056, "COMPUTED (2026-10-12, sint/scatter.py, after the Bloch-sign fix of the verification "
                                         "pass): the largest per-bin |A_R| of the chapter's "
                                        "free-fermion comparator (two Wilson flavours, a m_f = 0.5, static tanh wall |y| phi "
                                        "= 0.5 of width 1/m_phi, Delta theta_C = 0.1) over the 8 x 8 incident (k_z, k_y) "
                                        "bins (0.059 at width 1 a); it changes sign across the axis. The 1+1D "
                                        "estimate of arxiv_2412_10365 gave ~1e-3", "sint/sint_results.json")
    dn_estimate_1p1d_record: Tagged = Stated(1e-3, f"{TEX}:61", "'~1e-3 at Delta theta_C = 0.1' (arxiv_2412_10365), the "
                                                                "printed estimate until 2026-10-12 (record)")
    dn_state_independent_bound: Tagged = Assumed(1.0, "no derived bound on |Delta| follows from the chapter's inputs (the 'below Delta theta_C' "
                                                 "scaling, taken as a bound, gives 0.1 > 0.048); recorded only: the "
                                                 "single depth rests on the author prior (c_est), not on a derived bound", "derived here")
    m_max_quoted: Tagged = Stated(33, f"{TEX}:88,166", "'m_max = floor(1e9/3.0e7) = 33' (fixed point)")
    envelope_2033: Tagged = Cited(RFI_T_2033, "DOE RFI 2026", f"1e9 hard-op envelope, {TEX}:88,91,166")
    cap_2028: Tagged = Cited(RFI_T_2028, "DOE RFI 2026", f"1e5 T cap, {TEX}:128,181")
    accuracy: Tagged = Stated(0.2, f"{TEX}:49,160,201", "20% relative accuracy on Gamma/V")
    fault_budget_per_shot: Tagged = Assumed(0.1, "0.1 expected faults per shot, report-wide",
                                            "main:272 (report-wide)")
    eps_l_2028_quoted: Tagged = Stated(1e-7, f"{TEX}:130", "'Required epsilon_l <~ 1e-7' (0.1 expected faults per 9.1e5-T shot, "
                                       "RV1118-8d; was 4e-7 at the reduced 2.8e5, 6e-7 at 12 steps)")
    eps_l_2033_deepest_quoted: Tagged = Stated(1e-10, f"{TEX}:167", "'<~ 1e-10 for the deepest MLAE circuit (33 x 3.0e7 T)'")
    eps_l_2033_base_quoted: Tagged = Stated(3e-9, f"{TEX}:167", "'<~ 3e-9 for the base circuit'")

    # ---- wall time and campaign -------------------------------------------------
    t_gate_s: Tagged = Stated(1e-6, f"{TEX}:89,91", "'1 us per T-gate' (seconds per T)")
    shot_overhead_s: Tagged = Assumed(1e-4, "per-shot overhead t0 ~ 0.1 ms: register initialization (~1 logical cycle, 10 us), final transversal readout and decode (63 us decoder latency, Google_QEC_below_threshold); the wall is gate-limited, with no separate shot rate", f"{TEX}:130")
    n_scan_points: Tagged = Stated(10, f"{TEX}:107,158", "10 temperatures at one Delta theta_C (0.1): author ruling "
                                   "2026-11-12 (card RF3-ch8-M3), a choice, not derived. Gamma/V depends on T through the "
                                   "potential; Delta theta_C enters only the Yukawa coupling and the asymmetry is linear in "
                                   "it, so one value fixes it. Was 100, '~100-point (T, Delta theta_C) scan', which nothing "
                                   "derived")
    n_dn_points: Tagged = Stated(10, f"{TEX}:107,158", "the per-bin Delta n at each of the 10 scan temperatures (ruling "
                                 "2026-11-12, card RF3-ch8-M3; was 'at ~10 points of the ~100-point scan')")
    horizon_yr: Tagged = Stated(5, f"{TEX}:89,151,175", "'5-year campaign horizon', one machine, serial (no machine count is formed)")

    # ---- two-tier schedule (shot audit and factory analysis) ----------------
    slope_times: Tagged = Assumed(2, "Gamma/V is the slope of ln P_FV past the Zeno time, so two times (t/3 and t), "
                                  "not one", "shot_audit.json ch8 (1)")
    slope_early_fraction_2028: Tagged = Assumed(0.5, "2028 early time t/2: 10 of 20 steps (1.0 and 2.0/m_phi), both in the "
                                                "chapter's exponential window; shots per time follow from slope_shots "
                                                "(was t/3, 4 of 12 steps, with 0.4/m_phi in the Zeno regime)",
                                                "ruling 2026-10-11")
    slope_early_fraction_2033: Tagged = Assumed(1 / 3, "2033 early time t/3: 33 of 100 steps; a long lever arm is ~5x "
                                                "cheaper than t/1.5", "shot_audit.json ch8 lever (5)")
    detection_sigma: Tagged = Assumed(3, "the 2033 first result is a 3-sigma detection of Delta n", "H. Lamm 2026-10-02")
    n_points_first: Tagged = Stated(2, f"{TEX}:143", "first result at T = T_c and 0.9 T_c (the box's two temperatures)")
    s_int: Tagged = Assumed(1.6e-2, "COMPUTED on the chapter's 15-site axis (2026-11-09, sint/scatter15.py; referee SR-ch8-1): "
                                    "f_eq-weighted (Fermi-Dirac at a T = 0.5) mean of A_R over the 7 x 8 incident (k_z, k_y) bins "
                                    "for the comparator at |y| phi = 0.5, width 2a, Delta theta_C = 0.1, wall at z = 7 of 15, "
                                    "packet sigma_z = 1.5 sites at z = 2.5, read at t_max = 10/m_phi = 20 a, the end of the "
                                    "priced evolution: 1.57e-2 (1.59e-2 at sigma_z = 2.0); 1.7e-2 at 0.9 T_c; 1.5e-2 at width "
                                    "1 a, 0.8e-2 and 1.9e-2 at |y| phi = 0.3 and 1.0; zero at Delta theta_C = 0. S_int(t) rises "
                                    "from 0.6e-2 at t = 10 a to 1.4e-2 at 16 a (s_int_readout_band); by t_max the transmitted "
                                    "part of the fast bins has returned from the open end, as in the priced circuit; on an axis "
                                    "padded so nothing returns the same readout gives 1.556e-2, so the returns are 0.8% of it "
                                    "(sint/window_study.py, referee follow-up F2, 2026-11-11). The "
                                    "800-site chain of sint/scatter.py gives 2.14e-2 (s_int_long_chain), never reached on this "
                                    "axis. The first-result Delta-n wall scales as S_int^-2", "sint/sint15_results.json")
    s_int_readout_band: Tagged = Assumed((0.6e-2, 1.6e-2), "COMPUTED record (sint/scatter15.py): S_int on the 15-site axis over "
                                                            "readout times t = 10-20 a (5-10/m_phi), both packet widths; the "
                                                            "per-bin readout windows are in sint/README.md", "sint/sint15_results.json")
    s_int_long_chain: Tagged = Assumed(2.14e-2, "COMPUTED record (2026-10-12, sint/scatter.py, after the Bloch-sign fix of the "
                                                "verification pass; 1.33e-2 before it): the same comparator on an 800-site chain, "
                                                "sigma = 25 sites, each bin read at 2 (z_wall - z_pk)/v_g; 2.4e-2 at 0.9 T_c; "
                                                "converged in chain length and packet width; the C' relation R(hole_L) = R(p_R) "
                                                "holds to 1e-4. Printed by the chapter until 2026-11-09; Fig. ch08_asymmetry "
                                                "shows this run", "sint/sint_results.json")
    s_int_band: Tagged = Assumed((1.9e-2, 2.7e-2), "COMPUTED record (800-site chain, sint/scatter.py): S_int over the comparator's "
                                                   "wall amplitudes 0.3-1.0 and widths 1-2 a at T_c (1.9-2.4e-2) and 0.9 T_c "
                                                   "(2.1-2.7e-2); the range of the eight points of Fig. ch08_asymmetry(c)",
                                 "sint/sint_results.json")
    label_register_first: Tagged = Assumed(7, "packet-label register of the f_eq-weighted packet superposition, "
                                           "taken from the 10-qubit workspace. Its source, shot_audit.json ch8 item (1), is "
                                           "not on disk. The chapter's 56 (k_z, k_y) bins need ceil(log2 56) = 6 qubits "
                                           "(first_label_bits_for_bins). 7 holds up to 128 labels, the count behind "
                                           "label_packets_t. No derivation of the 7 on record, card R4-ch08-N04, 2026-12-21. "
                                           "Value unchanged",
                                           "shot_audit.json ch8 item (1), not on disk. No derivation on record, card "
                                           "R4-ch08-N04, 2026-12-21")
    t_depth_2028: Tagged = Assumed((28779.06, 30929.25), "T-depth of the 20-step shot, unreduced, with 30 and 29 rotations "
                                   "in flight: the re-derived range of tdepth/tdepth_results.json (y2028.derived_band, "
                                   "28,779.06 to 30,929.25). The lower end is the step structure with 30 in flight, 20 x "
                                   "ceil(1980/30) = 1,320 rotation layers x 21.80 T per rotation (t_depth_step_structure). "
                                   "The upper end is the built circuit with its exact gates on 29 synthesis slots. The "
                                   "other derivations lie between: 30,087 from the step structure with 29 in flight, "
                                   "28,823 and 29,847 from the rotation layers of the built circuit, 29,731 from the "
                                   "built circuit with its exact gates on 30 slots. F* = 29.0-31.2. Stored form: the "
                                   "depth of the 20-step shot itself. The model scales it by n_trot_2028 / "
                                   "t_depth_2028_ref_steps = 20/20 and no longer by the 3.3 of ct_reduction_banked. "
                                   "Ruling 2026-12-22 (H. Lamm, card R4-ch08-N02-F, option (a)). It reverses the rulings "
                                   "of 2026-12-19 and 2026-12-21 that kept the old input. Was (5.4e3, 7.0e3) per 12-step "
                                   "shot at the assumed 3.3x reduction, from factory.json ch08 run 1, a file not on disk: "
                                   "29,700-38,500 after x 3.3 x 20/12, F* 23-30. Its lower end lay inside the derived "
                                   "range. Its upper end was 90 rotation layers per step, 22 rotations in flight, with no "
                                   "derivation on record",
                                   f"{REC_TDEPTH} and tdepth_results.json, y2028.derived_band (card R4-ch08-N02-F, accepted "
                                   "2026-12-22). Was factory.json ch08 run 1, not on disk")
    t_depth_2028_ref_steps: Tagged = Assumed(20, "step count of the shot that t_depth_2028 is the depth of. Depth is "
                                             "proportional to the step count. 20 since 2026-12-22 (card R4-ch08-N02-F): "
                                             "the re-derived depths are those of the 20-step shot. Was 12, the step "
                                             "count of the factory.json run behind the old input, whose note the record "
                                             "confirms: ceil(1980/29) x 21.38 x 12 / 3.3 = 5,364 against the old 5.4e3, with "
                                             "21.38 the T per rotation of a 12-step shot (card R4-ch08-N02, 2026-12-21)",
                                             f"{REC_TDEPTH}, y2028.n_steps. Was factory.json ch08 run 1, not on disk")
    t_depth_circuit_unlimited_2028: Tagged = Assumed(16735.71, "RECORD, not used by any wall (ruling 2026-12-19): T-depth of "
                                                     "the explicit 20-step headline circuit with no limit on the rotations "
                                                     "in flight (740 rotation layers). A Toffoli and a T gate are one layer "
                                                     "each, a rotation takes its T count in layers",
                                                     "circuits/ch08_scalar_bubble/counts.json")
    rotation_layers_circuit_2028: Tagged = Assumed((1322, 1369), "RECORD, not used by any wall (ruling 2026-12-19): rotation "
                                                   "layers of the same circuit with at most 30 and at most 29 rotations in "
                                                   "flight. Times the T per rotation they give 28,823 and 29,847, next to "
                                                   "the lower end of the old t_depth_2028 input scaled to 20 steps "
                                                   "(29,700). That input was kept on 2026-12-19 and replaced on 2026-12-22 "
                                                   "by the re-derived range, which holds these two depths (card "
                                                   "R4-ch08-N02-F). The T-depth input treats the 30 ancillas as synthesis "
                                                   "ancillas of the rotations in flight, and in the explicit circuit the 30 "
                                                   "are the AND ancillas of the Fourier transforms",
                                                   "circuits/ch08_scalar_bubble/counts.json")
    t_depth_2033: Tagged = Assumed((7.2e5, 2.87e6), "T-depth per base circuit: A = 40 (bath ancillas borrowed during "
                                   "the closed scattering segments) to A = 10 (workspace only). Its first source, "
                                   "factory.json ch08 runs 2-5, is not on disk. Re-derived 2026-12-21 (card R4-ch08-N03) from "
                                   "the step structure: 100 steps x ceil(10440/A) = 261 and 1,044 rotation layers x 27.43 T "
                                   "per rotation = 7.16e5 and 2.86e6 (t_depth_step_structure), 0.6% and 0.2% below the "
                                   "input. The exact gates are not scheduled in the re-derivation. F* = 10.3-41.0 against "
                                   "10.2-40.8. The two agree. Value unchanged",
                                   f"{REC_TDEPTH} (re-derived 2026-12-21, card R4-ch08-N03). Was factory.json ch08 runs 2-5, not on disk")
    t_depth_2033_first: Tagged = Assumed((8.7e5, 9.6e6), "T-depth per first-result Delta-n base circuit: the 7-qubit "
                                         "label leaves A = 33 (bath borrowed) to A = 3 (workspace only). Scaled from "
                                         "t_depth_2033 by the rotation-layer count per step, ceil(10440/A): "
                                         "7.2e5 x 317/261 = 8.74e5 and 2.87e6 x 3480/1044 = 9.57e6. Re-derived 2026-12-21 "
                                         "(card R4-ch08-N04) from the step structure: 100 x 317 and 100 x 3,480 rotation "
                                         "layers x 27.42 T per rotation = 8.69e5 and 9.54e6 "
                                         "(first_t_depth_step_structure), 0.1% and 0.6% below the input. Without the "
                                         "borrowed bath ancillas the first result then takes 11.4% longer, 11.5% at the "
                                         "input (first_result_unborrowed_over_borrowed). The two agree. Value unchanged",
                                         f"{REC_TDEPTH} (re-derived 2026-12-21, card R4-ch08-N04). Was factory.json ch08 runs 2-5, "
                                         "rescaled, not on disk")

    # ---- ruling 2026-12-20 (H. Lamm), after the explicit circuit ---------------------------------------------------
    # Mid-circuit measurements take time. The headline shot uncomputes each of its 4,320 QFT AND ancillas by a
    # measurement with Clifford feed-forward (1,536 in the N_phi = 8 family row). A layer of them waits one reaction
    # time, as a non-Clifford layer does. The layers on the longest path add to the T-depth (the reaction depth).
    meas_layer_s: Tagged = Assumed(MEAS_LAYER_TIME_S, "time of one layer of mid-circuit measurements with Clifford "
                                   "feed-forward: one reaction time, as for a non-Clifford layer. Independent "
                                   "measurements in one layer count once (ruling 2026-12-20)", MEAS_LAYER_SRC)
    meas_layers_circuit_2028: Tagged = Assumed(240, "COMPUTED: measurement layers in sequence in the explicit 20-step "
                                               "headline circuit, 12 per step (6 per site per step, two sites on each "
                                               "of 6 of the 30 shared ancillas). Its walk with each measurement one "
                                               "layer is 240 above its T-depth with no limit on rotations in flight "
                                               "(16,976 against 16,736), thus the layers add in full",
                                               "circuits/ch08_scalar_bubble/counts.json instances.bubble_6x6_nphi16."
                                               "variants.measure_second_order_readout_dropped.measurement_layers")
    meas_layers_family_2028: Tagged = Assumed(72, "COMPUTED, record: measurement layers in sequence in the 12-step "
                                              "N_phi = 8 family circuit (1,536 measurements, 6 layers per step). The "
                                              "family row has no wall", "circuits/ch08_scalar_bubble/counts.json "
                                              "instances.family_8x8_nphi8.variants."
                                              "measure_second_order_readout_dropped.measurement_layers")
    # ---- ruling 2026-12-20: the couplings of the 2028 benchmark are stand-ins --------------------------------------
    alpha_stand_in_2028: Tagged = Assumed(0.5, "stand-in lambda m_phi^2 / 2 g^2 of the 2028 benchmark circuit. The gate "
                                          "counts do not depend on it (no angle is a multiple of pi/4). Whether it "
                                          "gives a decay in the time window is not checked",
                                          "circuits/ch08_scalar_bubble/build.py ALPHA_STAND_IN")
    lambda_stand_in_2028: Tagged = Assumed(0.194, "stand-in lambda / m_phi of the 2028 benchmark circuit, the value at "
                                           "which the uniform-path action on the 6^2 lattice equals the action the "
                                           "assumed decrement implies (8.06 against 8.05). The counts do not depend on it",
                                           "circuits/ch08_scalar_bubble/build.py LAMBDA_STAND_IN")

    # ---- state preparation, flag contrast, bath and fault model --------------------
    am_f: Tagged = Assumed(0.5, "fermion Wilson mass a m_f in the symmetric phase: not fixed by the chapter, taken equal to "
                           "a m_phi; flag contrast p0 = 0.57, 0.66, 0.77 at a m_f = 0.25, 0.5, 1 (flag_contrast)",
                           "NEEDS_AUTHOR (flag contrast)")
    slater_givens: Tagged = Cited("(N - eta) eta", "arxiv_1711_05395 Eq. n_gates (fhm_arXiv4.tex:346-350)",
                                  "Givens rotations for one Slater determinant of eta particles in N modes")
    fft8_rotation_free: Tagged = Cited(True, "arxiv_1902_10673 main.tex:1102",
                                       "FFFT of side 8 needs no arbitrary rotations; F_2 = two pi/8 Pauli rotations "
                                       "= 2 T, twiddles powers of T (<= 1 T each), derived here")
    beta_mphi: Tagged = Stated(1.0, f"{TEX}:99", "'plasma correlation time ~1/T ~ 1/m_phi' at T ~ T_c: beta = 1/m_phi")
    lr_patch_radius: Tagged = Assumed(2, "Lieb-Robinson radius v_LR beta in sites: beta = 1/m_phi = 2a at a m_phi = 0.5, "
                                      "v_LR ~ 1 site per unit a; patch (2R+1)^2 = 25 sites", "derived here")
    gibbs_cost_model: Tagged = Cited("t beta", "arxiv_2311_09207 Thm. L_cost and lattice estimate (main.tex:398-436)",
                                     "Hamiltonian simulation time ~beta per unit Lindblad time on a patch of radius "
                                     "v_LR beta; jumps normalized ||sum_a A^a+ A^a|| <= 1 (main.tex:346), adjoints included")
    idle_cycle_s: Tagged = Assumed(1e-5, "one logical cycle ~10 us (as in shot_overhead_s); idle qubit-cycles = "
                                      "LQ x circuit time / cycle", "derived here")
    bath_mixing_sweeps: Tagged = Assumed((3, 20), "sweeps of the filtered dissipator to mix the Gibbs state, a dynamic-"
                                         "exponent heuristic (not measured): relaxation time tau = xi^z = 4-4.5 sweeps at "
                                         "xi = 1/m_phi = 2a and z = 2-2.17 (model A). Warm start from a mean-field thermal "
                                         "state 2-3 tau = 3-14 sweeps, cold start to 1% local accuracy 7-21. Printed as "
                                         "words only (ruling 2026-10-11). The nucleation wall times stay lower bounds "
                                         "without the preparation. The scratch file of the estimate (ch8_heur) is not on "
                                         "disk. Checked 2026-12-21 (card R4-ch08-N05, mixing/mixing_heuristic.py). The "
                                         "upper end is on record: ln(100) tau = 18.4-20.7 sweeps, the cold start to 1%. "
                                         "The lower end is not: 2 tau = 8 sweeps, and the 3 and the 7 quoted above both "
                                         "need tau = 1.5 sweeps, which no record gives. Also, the band was set at a m_phi "
                                         "= 0.5 and was not redone for the nucleation lattice at a m_phi = 1 "
                                         "(nucl_a_mphi), where xi = 1a. Value unchanged",
                                         "estimate 2026-10-10 (scratch ch8_heur, not on disk). Upper end reproduced, lower "
                                         "end with no derivation on record: applications/ch08_baryogenesis/mixing/"
                                         "mixing_heuristic.py, card R4-ch08-N05, 2026-12-21")
    bath_mixing_sweeps_central: Tagged = Assumed(8, "central value of bath_mixing_sweeps (record; nothing printed uses it)",
                                                 "estimate 2026-10-10")

    # ---- finite-volume saddle behind the nucleation decrement (ruling 2026-10-11) --------------
    sigma_over_mphi2: Tagged = Assumed(1.32, "RECORD since 2026-11-20 (card RV1118-8a rev 3: the nucleation circuits moved to the "
                                       "periodic lattice of bubble_saddle). "
                                       "wall tension sigma / m_phi^2 of the 2033 scalar potential, chosen so that the "
                                       "wall-pair (slab) saddle on the 15x8 cylinder reproduces the decrement 2.5e-3 at "
                                       "t = 10/m_phi behind the printed 1e4 single-time shots; thin-wall phi^4: "
                                       "sigma = m^3/(3 lambda), so lambda/m_phi = 0.25. The chapter never fixed sigma or "
                                       "lambda; this is the stated assumption", "derived here 2026-10-10 (scratch ch8_heur)")
    latent_heat_ell: Tagged = Assumed(1.0, "free-energy difference Delta F = ell m_phi^3 (1 - T/T_c) between the wells "
                                      "(thin wall, T_c = m_phi from beta_mphi); lowers the slab action by ell (1 - T/T_c) "
                                      "L_perp over a strip of width 1/m_phi", "assumed 2026-10-10")

    # ---- critical bubble on the nucleation lattice (card RV1118-8a rev 3, 2026-11-20; bubble/critical_bubble.py) ----
    # V(phi) = m^2 phi^2/2 - g phi^3 + lambda phi^4/4 around the false vacuum (mass m = m_phi). In units of 1/m_phi the
    # bubble depends on alpha = lambda m^2 / (2 g^2) only (1 at T_c, 0 at the spinodal); lambda sets E_c / T.
    nucl_lz_sites: Tagged = Stated(12, f"{TEX}:97,146", "nucleation circuits: periodic 12 x 10 lattice, the 120 sites of the "
                                   "15 x 8 register (240 links, the count links_per_site already carries)")
    nucl_lperp_sites: Tagged = Stated(10, f"{TEX}:97,146", "short side of the nucleation lattice, periodic")
    nucl_a_mphi: Tagged = Stated(1.0, f"{TEX}:97,146", "a m_phi = 1 for the nucleation circuits (false-vacuum mass): 12/m_phi x "
                                 "10/m_phi. At a m_phi = 0.5 no 120-site lattice has a bubble saddle for any alpha: the bubble "
                                 "branches off the stripe only above a periodic length 2 pi / sqrt(5/4) = 5.62/m_phi (alpha "
                                 "= 0, more at larger alpha), the cylinder is 4/m_phi around")
    nucl_alpha: Tagged = Stated(0.5, f"{TEX}:97", "potential shape lambda m^2 / (2 g^2) = 0.5, halfway from T_c to the spinodal; "
                                "bubbles are saddles on this lattice for alpha <= 0.8 (bubble_results.json)")
    nucl_bubble_energy: Tagged = Assumed(4.7345, "COMPUTED (2026-11-20, bubble/critical_bubble.py): energy of the index-1 "
                                         "(plaquette-centred) saddle of the lattice energy on the periodic 12 x 10 lattice at "
                                         "a m_phi = 1, alpha = 0.5, in units of alpha m^2 / (2 lambda); 4.7465 on 24 x 24 "
                                         "(finite volume -0.3%); other centrings within 0.07% (no pinning to speak of)",
                                         "bubble/bubble_results.json")
    nucl_bubble_energy_continuum: Tagged = Assumed(5.0557, "COMPUTED (bubble/critical_bubble.py): the continuum 2D critical "
                                                   "droplet at alpha = 0.5 by shooting, same units; half-maximum radius "
                                                   "1.76/m_phi, 10-90% wall 2.8/m_phi (not a thin wall: the thin-wall "
                                                   "formulas do not apply)", "bubble/bubble_results.json")
    nucl_lambda_over_mphi: Tagged = Assumed(0.0853, "quartic coupling lambda / m_phi of the nucleation point, chosen so that "
                                            "the bubble's E_c / T = alpha e / (2 lambda/m) = 13.9 at T = m_phi reproduces the "
                                            "decrement 2.5e-3 at t = 10/m_phi behind the 1e4 single-time shots; then "
                                            "g = 0.29 m_phi^(3/2). Tree-level saddle of the bare lattice energy, as "
                                            "sigma_over_mphi2 was", "derived here 2026-11-20")
    nucl_second_point_decrement_ratio: Tagged = Assumed(0.5, "the second first-result nucleation point, nearer T_c, is taken "
                                                        "at half the decrement (2x the shots): E_c / T 5% higher, 14.6. Was "
                                                        "derived from the slab saddle at 0.9 T_c (0.499)",
                                                        "assumed 2026-11-20")

    # ---- interim variant (records: printed until 2026-10-08) -----------------------
    t_interim_quoted: Tagged = Stated(1.4e5, f"{TEX}:178,181", "'~1.4e5 T raw (c_T ~ 7.5e2: 2.5e2 + 5.0e2, x 16 x 12)'")
    gap_interim_quoted: Tagged = Stated(1.4, f"{TEX}:178,181", "'~1.4x above the 2028 hard-op cap'")
    t_interim_banked_quoted: Tagged = Stated(4.4e4, f"{TEX}:181", "'brings it to ~4.4e4 if applied to every sector'")
    t_interim_scalar_share_quoted: Tagged = Stated(1.1e5, f"{TEX}:181", "'~1.1e5 if applied to the scalar share alone, "
                                                   "below the benchmark's 1.6e5'")

    # ---- utility box: no dollar figure (referee G5, 2026-10-04; paper-wide ruling 2026-10-09) ----------------

    def __post_init__(self):
        for f in fields(self):
            v = getattr(self, f.name)
            if not isinstance(v, Tagged):
                raise TypeError(f"{f.name} must be Tagged")
            if isinstance(v.value, str):
                continue
            if v.is_range and not (v.lo <= v.hi):
                raise ValueError(f"{f.name}: range {v.value} is inverted")
            if v.lo < 0:
                raise ValueError(f"{f.name}: negative")
            if f.name in _POSITIVE and v.lo <= 0:
                raise ValueError(f"{f.name}: must be positive")
        for name in ("n_phi", "n_phi_small", "n_phi_family"):
            n = int(getattr(self, name).lo)
            if n < 2 or n & (n - 1):
                raise ValueError(f"{name}={n} must be a power of two >= 2; log2 N_phi is the qubits per site")
        if self.spinor_components.lo not in (2, 4):
            raise ValueError("spinor must be 2- or 4-component")
        if self.wilson_r.lo != 1:
            raise ValueError("the hopping count uses the rank-1 Wilson projector, r = 1")
        if self.n_bath_anc_2033.lo > self.n_anc_2033.lo:
            raise ValueError("bath ancillas exceed the total 2033 ancilla budget (negative workspace)")
        if not (self.accuracy.lo < 1 and self.eps_c.lo < 1):
            raise ValueError("accuracy and eps_c are fractions < 1")
        if not (self.ct_reduction.lo <= self.ct_reduction_banked.lo <= self.ct_reduction.hi):
            raise ValueError(f"ct_reduction_banked={self.ct_reduction_banked.lo} is outside the "
                             f"{self.ct_reduction.value} span the box quotes")
        if not (0 < self.fault_budget_per_shot.lo < 1):
            raise ValueError("fault_budget_per_shot is an expected fault count per shot, in (0, 1)")
        for name in ("slope_early_fraction_2028", "slope_early_fraction_2033"):
            if not (0 < getattr(self, name).lo < 1):
                raise ValueError(f"{name} is the early time over the late time, in (0, 1)")
        if int(self.slope_times.lo) != 2:
            raise ValueError("the slope is priced from exactly two times")
        if int(self.n_bin.lo) > int(self.lz_sites.lo) // 2:
            raise ValueError(f"n_bin={int(self.n_bin.lo)} exceeds the {int(self.lz_sites.lo) // 2} incident |k_z| > 0 "
                             "the scattering axis resolves (k_z = 0 has v_g = 0 and is not an incident packet)")
        if not (self.bath_mixing_sweeps.lo <= self.bath_mixing_sweeps_central.lo <= self.bath_mixing_sweeps.hi):
            raise ValueError("bath_mixing_sweeps_central is outside bath_mixing_sweeps")
        if self.label_register_first.lo > self.n_anc_2033.lo - self.n_bath_anc_2033.lo:
            raise ValueError("the packet-label register does not fit in the 2033 workspace")


# --------------------------------------------------------------------------- #
# Gate-level counts per site per Trotter step (derived here; see module docstring)
# --------------------------------------------------------------------------- #

def qubits_per_site(n_phi: int, n_f: int, components: int = 2) -> int:
    """log2 N_phi + N_f * components  (the chapter's 2 N_f is the 2-component case)."""
    return int(math.log2(n_phi)) + n_f * components


def qft_cost(n_q: int, tof_t: float) -> tuple[int, float]:
    """(synthesized rotations, exact T) of one exact n_q-qubit QFT, derived here.

    Controlled phase pi/2^k between qubits at distance k (n_q - k of them): k=1 controlled-S, 3 T;
    k=2 controlled-T via a Toffoli into an ancilla plus T, tof_t + 1 T; k>=3 Toffoli plus one synthesized
    R_Z(pi/2^k). The AND ancilla is uncomputed by measurement (0 T). That is the model's convention (kept by the
    ruling of 2026-12-19) and the headline circuit follows it."""
    rot, t = 0, 0.0
    for k in range(1, n_q):
        n = n_q - k
        if k == 1:
            t += 3 * n
        elif k == 2:
            t += (tof_t + 1) * n
        else:
            t += tof_t * n
            rot += n
    return rot, t


def meas_layers_2033(a: "Assumptions", ancillas: tuple[int, int]) -> tuple[float, float]:
    """Measurement layers per 2033 base circuit (one application of A) for (lo, hi) AND ancilla counts (ruling
    2026-12-20). Each site-step measures away the ANDs of its two exact QFTs, 2 qft_toffolis(n_q) layers. Sites that
    share an ancilla measure in turn, as in the 2028 circuit (12 layers per step on 30 ancillas for 36 sites), so a
    step has ceil(V / A) x that many layers."""
    d = _dims_2033(a)
    per_site = 2 * qft_toffolis(int(math.log2(d["n_phi"])))
    return tuple(float(d["n_trot"] * math.ceil(d["v"] / A) * per_site) for A in ancillas)


def qft_toffolis(n_q: int) -> int:
    """Toffolis of one exact n_q-qubit QFT under qft_cost: one per controlled phase at distance k >= 2."""
    return sum(n_q - k for k in range(2, n_q))


def rotation_layer_depth(n_rot_step: int, in_flight: int, n_steps: int, t_rot: float) -> float:
    """T-depth of n_steps Trotter steps from the step structure (record, cards R4-ch08-N02 to N04, 2026-12-21).

    Rule: at most `in_flight` rotations are synthesized at a time, one workspace qubit each, and a rotation takes
    its t_rot T gates in sequence. A step of n_rot_step rotations then has ceil(n_rot_step / in_flight) rotation
    layers. The exact T gates and the ANDs are not scheduled here. In the built 2028 circuit they add 36 layers per
    step. This is the rule the T-depth inputs were built on (the note of t_depth_2033_first states it). The model
    takes no wall time from this function. applications/ch08_baryogenesis/tdepth/derive_tdepth.py stores its values
    next to the inputs."""
    if in_flight < 1 or n_rot_step < 1 or n_steps < 1:
        raise ValueError("need at least one rotation, one rotation in flight and one step")
    return n_steps * math.ceil(n_rot_step / in_flight) * t_rot


def last_centering_counts(n_q: int) -> tuple[int, int]:
    """(synthesized rotations, T gates) per site of one centering layer written as its own gates.

    The centering phase on qubit q of n_q is R_Z(pi (2^n_q - 1) 2^q / 2^n_q), which is R_Z(-pi / 2^(n_q - q)) up to a
    Pauli Z: the top qubit takes an S, the next one a T, every lower one a synthesized rotation. The model never
    counts this layer: between steps the layers cancel, the first merges into the on-site rotations, and the last
    is omitted for a field-basis readout (ruling 2026-12-19). The first-order circuit of before that ruling kept it."""
    return max(n_q - 2, 0), (1 if n_q >= 2 else 0)


def scalar_counts(n_q: int, links: int, tof_t: float) -> dict:
    """Per site per step: synthesized rotations by term and exact T of the N_phi = 2^n_q scalar."""
    q_rot, q_t = qft_cost(n_q, tof_t)
    rot = {
        "onsite_polynomial": sum(math.comb(n_q, w) for w in range(1, min(4, n_q) + 1)),
        "gradient_links": links * n_q * n_q,
        "kinetic_pi2_zz": math.comb(n_q, 2),
        "qft_controlled_phase": 2 * q_rot,
    }
    return {"rot": rot, "t_exact": {"qft_exact": 2 * q_t}}


def fermion_counts(n_q: int, n_f: int, components: int, links: int, dims: int) -> dict:
    """Per site per step: rotations and exact T of n_f Wilson flavors (r = 1) plus the Yukawa to the
    n_q-qubit scalar, under Jordan-Wigner. Counts scale with components/2 (rank of the Wilson projector,
    number of mass and Yukawa bilinears). The Yukawa needs L/R pairs: n_f // 2 of them."""
    h = components // 2
    pairs = n_f // 2
    rot = {
        "wilson_hopping": links * n_f * 2 * h,          # (XX+YY)/2 x Z-string per link per flavor, per rank
        "mass_wilson_onsite": n_f * components,          # (m+2r)(n_1 - n_2) per flavor
        "yukawa_phi_bilinear": pairs * components * 2 * n_q,   # phi (n_q Z) x (XX+YY)/2 per component
        "yukawa_phase_frame": pairs * components * 2,    # e^{i theta_C(z) n_L} in and out per component
    }
    t_exact = {"hopping_basis_change": dims * n_f * 4 * h}   # pi/4 Givens (2 T) in and out per direction
    return {"rot": rot, "t_exact": t_exact}


def price_instance(a: Assumptions, v: int, n_steps: int, n_phi: int, n_f: int, components: int,
                   reduction: float = 1.0, budget_circuits: int = 1, extra_rot: int = 0) -> dict:
    """Price one instance: counts per site-step, N_rot per shot, eps_rot (R-TOL), c_T, raw T, and
    Primitives (each t_each divided by `reduction`, the banked development-target factor, if any).

    `budget_circuits` = number of base-circuit applications in the circuit whose eps_syn budget the
    rotations must meet (1 for a single circuit; m_max for the deepest MLAE circuit, R13):
    eps_rot = sqrt(eps_syn / (budget_circuits x N_rot(base))).
    `extra_rot` = synthesized rotations per application outside the Trotter steps (the priced B2 preparation),
    counted into the budget: N_rot = budget_circuits x (N_rot(base) + extra_rot)."""
    n_q = int(math.log2(n_phi))
    links = int(a.links_per_site.lo)
    dims = int(a.lattice_dims.lo)
    tof_t = toffoli_t(1, a.toffoli_convention.value)
    sc = scalar_counts(n_q, links, tof_t)
    fc = fermion_counts(n_q, n_f, components, links, dims) if n_f else {"rot": {}, "t_exact": {}}
    site_steps = v * n_steps
    rot_scalar = sum(sc["rot"].values())
    rot_ferm = sum(fc["rot"].values())
    t_scalar = sum(sc["t_exact"].values())
    t_ferm = sum(fc["t_exact"].values())
    n_rot_site_step = rot_scalar + rot_ferm
    n_rot_shot = n_rot_site_step * site_steps
    if budget_circuits < 1:
        raise ValueError("budget_circuits must be >= 1")
    n_rot_budget = (n_rot_shot + extra_rot) * budget_circuits
    eps_rot = eps_rot_for(n_rot_budget, float(a.eps_syn.lo))
    t_rot = t_per_rotation(eps_rot, a.rot_synthesis.value)
    ct_scalar = rot_scalar * t_rot + t_scalar
    ct_ferm = rot_ferm * t_rot + t_ferm
    c_t = ct_scalar + ct_ferm
    prims = []
    for sector, counts in (("scalar", sc), ("fermion", fc)):
        src = SRC_SCALAR if sector == "scalar" else DERIVED
        for name, n in counts["rot"].items():
            s = SRC_KIN if name == "kinetic_pi2_zz" else (DERIVED if name == "qft_controlled_phase" else src)
            prims.append(Primitive(f"{sector}_{name}", n * site_steps, t_rot / reduction, CircuitStatus.COMPILED, s,
                                   f"{n} R_Z/site/step at eps_rot={eps_rot:.3g} ({t_rot:.3f} T each)"
                                   + (f", synthesized to the {budget_circuits}-application circuit's budget"
                                      if budget_circuits != 1 else "")
                                   + (f", / banked {reduction:g}x (uncited development target)" if reduction != 1 else "")))
        for name, t in counts["t_exact"].items():
            prims.append(Primitive(f"{sector}_{name}", site_steps, t / reduction, CircuitStatus.COMPILED, DERIVED,
                                   f"{t:g} exact T/site/step (Toffoli = {tof_t:g} T)"
                                   + (f", / banked {reduction:g}x" if reduction != 1 else "")))
    return {
        "n_q": n_q, "site_steps": site_steps,
        "rot_scalar": rot_scalar, "rot_fermion": rot_ferm, "t_exact_scalar": t_scalar, "t_exact_fermion": t_ferm,
        "rot_by_term": {**{f"scalar_{k}": x for k, x in sc["rot"].items()}, **{f"fermion_{k}": x for k, x in fc["rot"].items()}},
        "n_rot_site_step": n_rot_site_step, "n_rot_shot": n_rot_shot, "n_rot_budget": n_rot_budget,
        "budget_circuits": budget_circuits, "eps_rot": eps_rot, "t_rot": t_rot,
        "c_t_scalar": ct_scalar, "c_t_fermion": ct_ferm, "c_t": c_t, "t_raw": c_t * site_steps,
        "primitives": tuple(prims),
    }


def with_extra_gates(a: "Assumptions", p: dict, extra_rot: int, extra_t: float) -> dict:
    """T of the circuit of price_instance record `p` with `extra_rot` synthesized rotations and `extra_t` exact T
    added once per circuit. The rotations join the synthesis budget of the circuit (R-TOL)."""
    n_rot = p["n_rot_shot"] + extra_rot
    eps_rot = eps_rot_for(n_rot, float(a.eps_syn.lo))
    t_rot = t_per_rotation(eps_rot, a.rot_synthesis.value)
    t_exact = (p["t_exact_scalar"] + p["t_exact_fermion"]) * p["site_steps"] + extra_t
    return {"n_rot": n_rot, "eps_rot": eps_rot, "t_rot": t_rot, "t_exact": t_exact, "t_total": n_rot * t_rot + t_exact}


def with_last_centering(a: "Assumptions", p: dict, v: int) -> dict:
    """The scalar circuit of `p` on v sites with the last centering layer kept (the first-order circuit of before
    the ruling of 2026-12-19): last_centering_counts per site, once per circuit."""
    rot, t = last_centering_counts(p["n_q"])
    return with_extra_gates(a, p, v * rot, v * t)


def slope_shots(eps: float, delta_late: float, r: float) -> float:
    """Shots at EACH of two times t1 = r t2 and t2 for a relative accuracy eps on the slope of ln P_FV.

    Binomial statistics at small decrement: var(ln P_i) = delta_i / N with delta_1 = r delta_2 (the decrement grows
    linearly with t in the exponential regime). The slope estimate (ln P_1 - ln P_2) / (t_2 - t_1) then has
    relative variance (1 + r) / (N delta_2 (1 - r)^2), so N = (1 + r) / (eps^2 delta_2 (1 - r)^2).
    At r = 1/3 this is 3x the single-time count 1 / (eps^2 delta_2) (the r25 'slope_shot_factor = 3');
    at r = 1/2 it is 6x. Derived here 2026-10-11."""
    if not (0 < r < 1) or not (0 < delta_late < 1) or eps <= 0:
        raise ValueError("need 0 < r < 1, 0 < delta_late < 1, eps > 0")
    return (1.0 + r) / (eps ** 2 * delta_late * (1.0 - r) ** 2)


def slab_saddle(a: "Assumptions", t_over_tc: float, t_mphi: float, sigma: float | None = None) -> dict:
    """RECORD since 2026-11-20 (card RV1118-8a rev 3): the nucleation circuits use the periodic lattice of
    bubble_saddle, and the shots no longer follow from this function. bubble/critical_bubble.py finds that with the
    15-site axis open the lowest saddle on the cylinder is a single wall entering at an open end, at half the energy of
    the wall pair assumed here.
    Finite-volume nucleation on the 15 x 8 cylinder from a wall-pair (slab) saddle (heuristic, derived here
    2026-10-10). A thin-wall bubble of tension s = sigma/m^2 against Delta F = ell m^3 x, x = 1 - T/T_c, has
    S_2/T >= 4 pi s^2 / (ell T) (at x = 1/2) and a radius s/(ell x) that must fit in L_perp/2 = 2/m_phi; on this
    lattice it never does, and the saddle is a pair of walls wrapping the L_perp = 8a direction with barrier
    2 s L_perp, lowered by ell x L_perp over a strip of width 1/m. Prefactor: translational zero mode along L_z and
    the Gaussian factor sqrt(S/2 pi) at scale m_phi. Everything in units of m_phi (T_c = m_phi, beta_mphi = 1).
    Returns the action over T, the decrement Gamma t over the window t_mphi (in 1/m_phi), and the bubble bound."""
    s = float(a.sigma_over_mphi2.lo) if sigma is None else float(sigma)
    ell = float(a.latent_heat_ell.lo)
    am = float(a.a_mphi.lo)
    lperp = int(a.lperp_sites.lo) * am                        # 4.0 / m_phi
    lz = int(a.lz_sites.lo) * am                              # 7.5 / m_phi
    x = 1.0 - t_over_tc
    action_over_t = (2.0 * s * lperp - ell * x * lperp) / t_over_tc
    rate = lz * math.sqrt(action_over_t / (2.0 * math.pi)) * math.exp(-action_over_t)   # per unit 1/m_phi time
    bubble_min_action_over_t = 4.0 * math.pi * s ** 2 / (ell * t_over_tc)
    return {"action_over_t": action_over_t, "decrement": rate * t_mphi,
            "bubble_min_action_over_t": bubble_min_action_over_t,
            "slab_dominates": action_over_t < bubble_min_action_over_t,
            "lambda_over_mphi_thin_wall": 1.0 / (3.0 * s)}


L_STAR_MIN_MPHI = 2.0 * math.pi / math.sqrt(1.25)
"""Shortest periodic length (in 1/m_phi) on which a critical bubble is a saddle distinct from the stripe, over all
alpha: the 1D droplet at alpha = 0 is (sech(x/2))^2 with negative eigenvalue -5/4 m^2, and a transverse modulation of
wavenumber 2 pi / L adds a second negative mode only for L above 2 pi / sqrt(5/4) = 5.62. Larger alpha needs more."""


def bubble_saddle(a: "Assumptions", t_mphi: float, lam: float | None = None) -> dict:
    """Critical bubble on the periodic nucleation lattice (card RV1118-8a rev 3, 2026-11-20). The saddle energy is the
    lattice number of bubble/critical_bubble.py (nucl_bubble_energy, units alpha m^2 / 2 lambda), so
    E_c / T = alpha e beta m / (2 lambda/m). Prefactor in the convention of slab_saddle with one more zero mode:
    Gamma t = (V m^2) (S / 2 pi) e^{-S} (m t). Returns the action over T, the decrement over the window t_mphi (in
    1/m_phi), and whether the lattices can hold a bubble at all."""
    lam = float(a.nucl_lambda_over_mphi.lo) if lam is None else float(lam)
    al = float(a.nucl_alpha.lo)
    am = float(a.nucl_a_mphi.lo)
    lz, lperp = int(a.nucl_lz_sites.lo) * am, int(a.nucl_lperp_sites.lo) * am          # 12, 10 (in 1/m_phi)
    action_over_t = al * float(a.nucl_bubble_energy.lo) * float(a.beta_mphi.lo) / (2.0 * lam)
    rate = lz * lperp * (action_over_t / (2.0 * math.pi)) * math.exp(-action_over_t)     # per unit 1/m_phi time
    return {"action_over_t": action_over_t, "decrement": rate * t_mphi,
            "cubic_over_mphi32": math.sqrt(lam / (2.0 * al)),
            "energy_over_continuum": float(a.nucl_bubble_energy.lo) / float(a.nucl_bubble_energy_continuum.lo),
            "short_side_over_l_star_min": min(lz, lperp) / L_STAR_MIN_MPHI,
            "cylinder_over_l_star_min": int(a.lperp_sites.lo) * float(a.a_mphi.lo) / L_STAR_MIN_MPHI,
            "sites": int(a.nucl_lz_sites.lo) * int(a.nucl_lperp_sites.lo),
            "omega_max_dt": math.sqrt(1.0 + 4.0 * int(a.lattice_dims.lo) / am ** 2) * float(a.dt.lo)}


def bounce_action_implied(gamma_over_area: float) -> float:
    """Vacuum (2+1D, three Euclidean dimensions) S_E with (S/2 pi)^{3/2} e^{-S} = Gamma/A in units of m_phi;
    bisection on [1, 60] (record for the 2028 benchmark; derived here 2026-10-10)."""
    f = lambda x: (x / (2 * math.pi)) ** 1.5 * math.exp(-x) - gamma_over_area
    lo, hi = 1.0, 60.0
    if f(lo) < 0 or f(hi) > 0:
        raise ValueError("Gamma/A outside the bracket")
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if f(mid) > 0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def _banked(raw: float, red: Tagged) -> tuple[float, float]:
    """The 3-4x span the 2028 box quotes, applied to a raw count: (raw/4, raw/3)."""
    return (raw / red.hi, raw / red.lo)


def eps_l_required(t_ops: float, fault_budget: float) -> float:
    """R3: required logical error rate for `fault_budget` expected faults over `t_ops` hard ops."""
    return fault_budget / t_ops


def _within(x: float, rng: Tagged) -> bool:
    return rng.lo <= x <= rng.hi


# --------------------------------------------------------------------------- #
# 2028
# --------------------------------------------------------------------------- #

def _model_2028(a: Assumptions) -> Result:
    v = int(a.v_2028.lo)
    n_phi = int(a.n_phi.lo)
    qps = qubits_per_site(n_phi, 0)
    system = v * qps
    lq = system + int(a.n_anc_2028.lo)
    n_trot = int(a.n_trot_2028.lo)
    red = float(a.ct_reduction_banked.lo)                   # 3.3, assumed; quoted only in the Algorithm development list
    p = price_instance(a, v, n_trot, n_phi, 0, 2)           # RV1118-8d (H. Lamm 2026-11-18): the computed count, unreduced
    c_t = p["c_t"]                                          # 1263.1 at 20 steps (1239.8 at 12)
    site_steps = p["site_steps"]
    raw = p["t_raw"]                                        # 9.095e5 (5.356e5 at 12 steps)
    t_point = raw                                           # 9.095e5, the headline (RV1118-8d; was raw / 3.3 = 2.756e5)
    t_reduced = raw / red                                   # 2.756e5: '2.8e5' in the Algorithm development list only
    banked = _banked(raw, a.ct_reduction)                   # (1.34e5, 1.79e5)
    cap = float(a.cap_2028.lo)
    dt = float(a.dt.lo)
    t_window = n_trot * dt
    steps_from_window = (a.t_window_2028.lo / dt, a.t_window_2028.hi / dt)
    box_t = float(a.t_2028_box.lo)

    shots = float(a.shots_2028.lo)
    gt = float(a.t_gate_s.lo)
    t0 = float(a.shot_overhead_s.lo)
    gates_only_s = t_point * gt * shots                     # 811.5 s, T gates alone
    gate_time_raw_s = raw * gt * shots                      # 2678 s, T gates alone
    wall_s = shots * (t_point * gt + t0)                    # 812.0 s = 13.5 min -> '~14 min'
    wall_raw_s = shots * (raw * gt + t0)                    # 2678.5 s = 44.6 min -> '~45 min at the unreduced c_T'

    # R25 (R2 + shot audit), re-timed 2026-10-11: the slope of ln P_FV from two times t/2 and t = 2/m_phi (10 and
    # 20 steps), both inside the chapter's 1-2/m_phi exponential window (the r25 schedule, 0.4 and 1.2/m_phi, put the
    # early time in the Zeno regime). Shots per time from slope_shots at the decrement the r23 single-time count
    # fixed: delta(1.2/m_phi) = 1/(5e3 x 0.2^2) = 5e-3, growing linearly with t. Each circuit at its own depth and
    # its own synthesis budget.
    eps = float(a.accuracy.lo)
    n_early = int(round(n_trot * float(a.slope_early_fraction_2028.lo)))     # 10 steps
    r_times = n_early / n_trot                                              # 0.5
    delta_ref = 1.0 / (shots * eps ** 2)                                    # 5e-3 at 1.2/m_phi
    delta_late = delta_ref * t_window / float(a.decrement_ref_time_2028.lo)  # 8.33e-3 at 2.0/m_phi
    p_early = price_instance(a, v, n_early, n_phi, 0, 2)
    t_early = p_early["t_raw"]                                              # 4.43e5 (1.34e5 with the assumed 3.3x)
    shots_per_time = slope_shots(eps, delta_late, r_times)                  # 1.8e4
    slope_shot_factor = shots_per_time * eps ** 2 * delta_late              # 6 (was 3 at r = 1/3)
    slope_wall_s = shots_per_time * ((t_point + t_early) * gt + 2 * t0)      # 2.44e4 s = 6.8 h (headline, RV1118-8d)
    slope_wall_raw_s = slope_wall_s                                          # record: the headline is now the raw count
    slope_wall_reduced_s = shots_per_time * ((t_reduced + t_early / red) * gt + 2 * t0)   # 7.4e3 s = 2.1 h with the 3.3x
    shots_equiv = shots_per_time * (1 + t_early / t_point)                  # full-circuit equivalents for depth_exports
    depth_scale = n_trot / float(a.t_depth_2028_ref_steps.lo)               # 20 / 20: depth grows with the steps
    # ruling 2026-12-22 (card R4-ch08-N02-F): the input is the re-derived depth of the unreduced 20-step shot, so
    # the 3.3 no longer multiplies it. Was factory.json's depth x 3.3 x 20/12 = 2.97e4-3.85e4 (RV1118-8d)
    t_depth = (float(a.t_depth_2028.lo) * depth_scale, float(a.t_depth_2028.hi) * depth_scale)   # 28,779-30,929
    dx = depth_exports(t_point, t_depth, shots_equiv, a.t_gate_s, a.shot_overhead_s)
    # ruling 2026-12-20: the measured uncomputes take one reaction time per layer. The circuit's 240 layers (12 per
    # step) add to the T-depth, and each circuit's shot is the wall rule on the sum. F* = N_T / D_T stays the
    # overview's. The reaction-depth F* is 28.8-30.9, above 10, so the T supply still sets both shots.
    m_layer = float(a.meas_layer_s.lo) / REACTION_TIME_S
    meas_late = float(a.meas_layers_circuit_2028.lo) * m_layer                     # 240
    meas_early = meas_late * n_early / n_trot                                      # 120
    d_react = (t_depth[0] + meas_late, t_depth[1] + meas_late)                     # 29,019-31,169
    d_react_early = tuple(x * n_early / n_trot for x in t_depth)
    d_react_early = (d_react_early[0] + meas_early, d_react_early[1] + meas_early)
    dx_react = depth_exports(t_point, d_react, shots_equiv, a.t_gate_s, a.shot_overhead_s)

    def _shot(t, d):     # wall rule, worst end of the depth band
        return max(t * gt, d * REACTION_TIME_S) + t0
    slope_wall_react_s = shots_per_time * (_shot(t_point, d_react[1]) + _shot(t_early, d_react_early[1]))
    # record: the vacuum bounce action the decrement implies on 6^2 (A = 36 a^2 = 9/m^2): Gamma/A = delta/(A t)
    area_2028 = v * float(a.a_mphi.lo) ** 2
    bounce_action = bounce_action_implied(delta_late / (area_2028 * t_window))   # ~8.0

    # family rows at the r16 record's 12 steps (n_trot_family; no longer printed). The low-N_phi row is N_phi = 8
    # since the family-row ruling of 2026-12-19. The N_phi = 4 row it replaces is kept as a superseded record.
    vf = int(a.v_family.lo)
    n_small = int(a.n_phi_small.lo)
    n_phi_fam = int(a.n_phi_family.lo)
    n_fam = int(a.n_trot_family.lo)
    fam8 = price_instance(a, vf, n_fam, n_phi_fam, 0, 2)
    fam4 = price_instance(a, vf, n_fam, n_small, 0, 2)                      # superseded record
    fam16 = price_instance(a, vf, n_fam, n_phi, 0, 2)
    fam8_system = vf * qubits_per_site(n_phi_fam, 0)                        # 192
    fam8_lq = fam8_system + int(a.n_anc_2028.lo)                            # 222
    fam4_lq = vf * qubits_per_site(n_small, 0) + int(a.n_anc_2028.lo)
    fam16_lq = vf * qps + int(a.n_anc_2028.lo)

    # Ruling 2026-12-19, after the explicit circuit (module docstring). Records next to the headline, none of them
    # enters hard_ops, the register or a wall.
    n_q = p["n_q"]
    tof_t = toffoli_t(1, a.toffoli_convention.value)
    n_toffoli = 2 * qft_toffolis(n_q) * site_steps                         # 4,320 with the measured uncompute
    n_t_exact = p["t_exact_scalar"] * site_steps                            # 46,080 exact T, Toffolis included
    n_t_gates = n_t_exact - tof_t * n_toffoli                               # 15,840 T gates outside Toffolis
    t_unitary = raw + tof_t * n_toffoli                                     # 939,692: a second Toffoli per controlled phase
    keep6 = with_last_centering(a, p, v)                                    # 911,117: the first-order circuit's count
    keep8 = with_last_centering(a, fam8, vf)                                # 480,929
    keep4 = with_last_centering(a, fam4, vf)                                # 194,456 (superseded record)
    keep16 = with_last_centering(a, fam16, vf)                              # 975,311
    # a readout outside the field basis needs the last half diagonal layer and the last centering layer
    diag_rot = v * (p["rot_by_term"]["scalar_onsite_polynomial"] + p["rot_by_term"]["scalar_gradient_links"])   # 1,692
    cen_rot, cen_t = last_centering_counts(n_q)
    any_readout = with_extra_gates(a, p, diag_rot + v * cen_rot, v * cen_t)
    layers = (float(a.rotation_layers_circuit_2028.lo), float(a.rotation_layers_circuit_2028.hi))
    t_depth_circuit = (layers[0] * p["t_rot"], layers[1] * p["t_rot"])       # 28,823 and 29,847
    # card R4-ch08-N02 (2026-12-21), records: the step-structure depth with 30 and 29 rotations in flight, and the
    # mean number of rotations in flight that the ends of the input correspond to. No wall uses them. Since
    # 2026-12-22 the input is the re-derived range and its lower end is the first of these two depths.
    n_rot_step = p["n_rot_site_step"] * v                                    # 1,980
    a_ws = int(a.n_anc_2028.lo)
    t_depth_structure = (rotation_layer_depth(n_rot_step, a_ws, n_trot, p["t_rot"]),        # 28,779 (66 layers per step)
                         rotation_layer_depth(n_rot_step, a_ws - 1, n_trot, p["t_rot"]))    # 30,087 (69)
    in_flight_at_input = (p["n_rot_shot"] * p["t_rot"] / t_depth[1], p["n_rot_shot"] * p["t_rot"] / t_depth[0])   # 27.9, 30.0 (22.4, 29.1 at the old input)
    workspace_qft_min = 1 if n_toffoli else 0                                # one AND ancilla serves every QFT in turn

    # the fermion arm at N_phi=16 on 6^2 (app05:91): a fact, not the reason it waits
    n_f = int(a.n_f_2033.lo)
    comp = int(a.spinor_components.lo)
    wf = price_instance(a, v, n_fam, n_phi, n_f, comp)
    with_f_raw = wf["t_raw"]                                # 8.523e5 (12-step record)
    with_f_banked_all_point = with_f_raw / red              # 2.583e5 -> '~2.6e5'
    with_f_system = v * qubits_per_site(n_phi, n_f, comp)   # 288

    # interim scalar-fermion variant
    vi = int(a.v_interim.lo)
    interim_qps = qubits_per_site(n_small, n_f, comp)
    interim_system = vi * interim_qps                        # 96
    phase_register_bits = math.ceil(math.log2(1.0 / (float(a.accuracy.lo) * float(a.eps_c.lo))))  # 13, dropped in R11b
    workspace_from_prior = int(a.workspace_interim_prior.lo) - phase_register_bits   # 17
    interim_lq = interim_system + int(a.workspace_interim.lo)  # 113 -> '~115'
    interim_lq_with_trotter_anc = interim_lq + int(a.n_anc_2028.lo)
    two_register_candidates = (interim_system + interim_system, interim_system + 2 * int(a.workspace_interim.lo))
    ip = price_instance(a, vi, n_fam, n_small, n_f, comp)
    interim_t = ip["t_raw"]                                  # 1.449e5 -> '~1.4e5' (12-step record)
    interim_t_banked_all = interim_t / red                   # 4.39e4 -> '~4.4e4'
    interim_t_banked_scalar_only = (ip["c_t_scalar"] / red + ip["c_t_fermion"]) * ip["site_steps"]   # 1.114e5
    gap = interim_t / cap                                    # 1.449 -> '~1.4'

    breakdown = p["primitives"] + (
        Primitive("adiabatic_state_prep", 1, 0.0, CircuitStatus.UNSOURCED, f"{TEX}:65,107,123",
                  "diabatic ramp along the metastable branch to the false vacuum (arxiv_2505_09607); not counted in "
                  "the chapter. The key keeps the name from before 2026-11-09, when the chapter said adiabatic ramp"),
        Primitive("basin_projector_and_readout", 1, 0.0, CircuitStatus.UNSOURCED, f"{TEX}:127",
                  "metastable-basin projector; direct-sampling readout; not priced"),
    )
    eps_l = eps_l_required(t_point, float(a.fault_budget_per_shot.lo))   # 1.1e-7 (3.6e-7 at the reduced count)
    # record 2026-12-28: the 2028 benchmark prints 'faults outnumber decays twelvefold'. The expected faults per shot
    # over the ln P_FV decrement at the late time, the decay probability of one shot: 0.1 / 8.33e-3 = 12.0
    faults_over_decays = float(a.fault_budget_per_shot.lo) / delta_late
    inter = {
        "qubits_per_site": qps, "system_qubits": system, "n_anc": int(a.n_anc_2028.lo), "lq": lq,
        "rot_per_site_step": p["n_rot_site_step"],            # 55
        "rot_by_term": p["rot_by_term"],
        "t_exact_per_site_step": p["t_exact_scalar"],         # 64
        "n_rot_shot": p["n_rot_shot"],                        # 23760
        "eps_rot": p["eps_rot"], "t_per_rotation": p["t_rot"],
        "c_t": c_t, "c_t_quoted": float(a.c_t_2028_quoted.lo),
        "site_steps": site_steps, "t_raw_per_shot": raw,
        "ct_reduction_banked": red, "t_banked_range": banked,
        "t_representative": t_point, "t_box_quoted": box_t,
        "t_if_reduced": t_reduced, "t_if_reduced_quoted": float(a.t_2028_reduced_quoted.lo),
        "t_reduced_within_banked_range": banked[0] <= t_reduced <= banked[1],
        "t_over_cap": t_point / cap, "t_over_cap_if_reduced": t_reduced / cap,
        "t_over_cap_range": (banked[0] / cap, banked[1] / cap),
        "rotation_share_of_c_t": p["rot_scalar"] * p["t_rot"] / c_t,
        "epsilon_l_required": eps_l, "epsilon_l_quoted": float(a.eps_l_2028_quoted.lo),
        "faults_over_decays": faults_over_decays,             # 12.0, 'faults outnumber decays twelvefold'
        "n_trot": n_trot, "t_window_over_mphi": t_window,
        "t_window_within_prose": _within(t_window, a.t_window_2028),
        "n_trot_from_prose_window": steps_from_window,
        "shots": shots, "shots_within_n_rare_range": _within(shots, a.n_rare_range),
        "wall_min": wall_s / 60.0, "wall_min_raw": wall_raw_s / 60.0, "shot_overhead_s": t0,
        "shot_overhead_fraction": t0 / (t_point * gt + t0),
        "gate_time_min": gates_only_s / 60.0, "gate_time_min_raw": gate_time_raw_s / 60.0,
        # ruling 2026-12-19, after the explicit circuit (records)
        "trotter_form": a.trotter_form_2028.value, "trotter_order": 2, "readout_basis_assumed": "field",
        "n_toffoli": n_toffoli, "n_t_exact": n_t_exact, "n_t_gates": n_t_gates,
        "t_unitary_uncompute": t_unitary, "t_unitary_uncompute_over_headline": t_unitary / t_point,
        "last_centering_rot": v * cen_rot, "last_centering_t": v * cen_t,
        "t_with_last_centering_layer": keep6["t_total"], "n_rot_with_last_centering_layer": keep6["n_rot"],
        "t_with_last_centering_layer_over_headline": keep6["t_total"] / t_point,
        "half_diagonal_layer_rot": diag_rot,
        "t_second_order_any_readout": any_readout["t_total"],
        "t_second_order_any_readout_over_headline": any_readout["t_total"] / t_point,
        "lq_one_ancilla": system + workspace_qft_min, "lq_one_ancilla_per_site": system + v,
        "t_depth_circuit_unlimited": float(a.t_depth_circuit_unlimited_2028.lo),
        "t_depth_circuit_rotation_layers": layers, "t_depth_circuit": t_depth_circuit,
        "t_depth_circuit_over_input_low": (t_depth_circuit[0] / t_depth[0], t_depth_circuit[1] / t_depth[0]),
        "t_depth_circuit_unlimited_over_input": (float(a.t_depth_circuit_unlimited_2028.lo) / t_depth[0],
                                                 float(a.t_depth_circuit_unlimited_2028.lo) / t_depth[1]),
        # card R4-ch08-N02 (2026-12-21): step-structure records next to the T-depth input
        "n_rot_per_step": n_rot_step, "t_depth_step_structure": t_depth_structure,
        "t_depth_step_structure_over_input": (t_depth_structure[0] / t_depth[0], t_depth_structure[1] / t_depth[1]),
        "t_depth_input_mean_rotations_in_flight": in_flight_at_input,
        # the family row at N_phi = 8 (ruling 2026-12-19, replaces N_phi = 4)
        "family_8x8_nphi8_n_phi": n_phi_fam,
        "family_8x8_nphi8_grid_spacing": float(a.family_nphi8_grid_spacing.lo),
        "family_8x8_nphi8_site_width": float(a.family_nphi8_site_width.lo),
        "family_8x8_nphi8_grid_spacing_over_site_width": float(a.family_nphi8_grid_spacing.lo) / float(a.family_nphi8_site_width.lo),
        "family_8x8_nphi8_first_gap_error": float(a.family_nphi8_first_gap_error.lo),
        "family_8x8_nphi8_system_qubits": fam8_system,
        "family_8x8_nphi8_n_toffoli": 2 * qft_toffolis(fam8["n_q"]) * fam8["site_steps"],
        "family_8x8_nphi8_t_with_last_centering_layer": keep8["t_total"],
        "family_8x8_nphi8_lq": fam8_lq, "family_8x8_nphi8_lq_within_rfi_2028": RFI_LQ_2028[0] <= fam8_lq <= RFI_LQ_2028[1],
        "family_8x8_nphi8_c_t": fam8["c_t"],
        "family_8x8_nphi8_t_raw": fam8["t_raw"], "family_8x8_nphi8_t_banked": fam8["t_raw"] / red,
        # superseded 2026-12-19: the N_phi = 4 family row, gate count only, 61% first-gap error (records)
        "superseded_family_8x8_nphi4_note": "superseded 2026-12-19 by N_phi = 8, gate count only, 61% first-gap error",
        "superseded_family_8x8_nphi4_gate_count_only": True,
        "superseded_family_8x8_nphi4_grid_spacing": float(a.family_nphi4_grid_spacing.lo),
        "superseded_family_8x8_nphi4_site_width": float(a.family_nphi4_site_width.lo),
        "superseded_family_8x8_nphi4_grid_spacing_over_site_width": float(a.family_nphi4_grid_spacing.lo) / float(a.family_nphi4_site_width.lo),
        "superseded_family_8x8_nphi4_first_gap_error": float(a.family_nphi4_first_gap_error.lo),
        "superseded_family_8x8_nphi4_system_qubits": vf * qubits_per_site(n_small, 0),
        "superseded_family_8x8_nphi4_n_toffoli": 2 * qft_toffolis(fam4["n_q"]) * fam4["site_steps"],
        "superseded_family_8x8_nphi4_t_with_last_centering_layer": keep4["t_total"],
        "superseded_family_8x8_nphi4_lq": fam4_lq, "superseded_family_8x8_nphi4_c_t": fam4["c_t"],
        "superseded_family_8x8_nphi4_t_raw": fam4["t_raw"], "superseded_family_8x8_nphi4_t_banked": fam4["t_raw"] / red,
        "family_8x8_nphi16_n_toffoli": 2 * qft_toffolis(fam16["n_q"]) * fam16["site_steps"],
        "family_8x8_nphi16_t_with_last_centering_layer": keep16["t_total"],
        "family_8x8_nphi16_lq": fam16_lq, "family_8x8_nphi16_c_t": fam16["c_t"],
        "family_8x8_nphi16_t_raw": fam16["t_raw"], "family_8x8_nphi16_t_banked": fam16["t_raw"] / red,
        "with_fermions_6x6_c_t": wf["c_t"], "with_fermions_6x6_rot_per_site_step": wf["n_rot_site_step"],
        "with_fermions_6x6_t_raw": with_f_raw, "with_fermions_6x6_t_banked_all_sectors_point": with_f_banked_all_point,
        "with_fermions_6x6_system_qubits": with_f_system,
        "with_fermions_6x6_t_raw_quoted": float(a.t_with_fermions_6x6_raw_quoted.lo),
        "with_fermions_6x6_t_quoted": float(a.t_with_fermions_6x6_quoted.lo),
        "interim_qubits_per_site": interim_qps, "interim_system_qubits": interim_system,
        "interim_lq": interim_lq, "interim_lq_quoted": int(a.lq_interim_quoted.lo),
        "interim_lq_with_2028_ancilla": interim_lq_with_trotter_anc,
        "interim_two_register_lq_quoted": int(a.lq_two_register_quoted.lo),
        "interim_two_register_lq_candidates": two_register_candidates,
        "interim_phase_register_bits": phase_register_bits,
        "interim_workspace": int(a.workspace_interim.lo), "interim_workspace_from_prior": workspace_from_prior,
        "interim_site_steps": ip["site_steps"], "interim_rot_per_site_step": ip["n_rot_site_step"],
        "interim_c_t": ip["c_t"], "interim_c_t_scalar": ip["c_t_scalar"], "interim_c_t_fermion": ip["c_t_fermion"],
        "interim_t_from_inputs": interim_t, "interim_t_quoted": float(a.t_interim_quoted.lo),
        "interim_t_banked_all_sectors": interim_t_banked_all,
        "interim_t_banked_quoted": float(a.t_interim_banked_quoted.lo),
        "interim_fits_cap_with_banked_reduction": interim_t_banked_all <= cap,
        "interim_t_banked_scalar_only": interim_t_banked_scalar_only,
        "interim_t_scalar_share_quoted": float(a.t_interim_scalar_share_quoted.lo),
        "interim_fits_cap_scalar_share_only": interim_t_banked_scalar_only <= cap,
        "interim_scalar_share_le_benchmark": interim_t_banked_scalar_only <= t_point,
        "gap_factor_vs_cap": gap, "gap_factor_vs_cap_quoted": float(a.gap_interim_quoted.lo),
        # R25 slope run (single tier) and R9 exports
        "wall_min_single_time_r23": wall_s / 60.0, "wall_min_raw_single_time_r23": wall_raw_s / 60.0,
        "slope_early_steps": n_early, "slope_t_early": t_early, "slope_t_early_over_late": t_early / t_point,
        "slope_time_ratio": r_times, "slope_decrement_ref": delta_ref, "slope_decrement_late": delta_late,
        "slope_shot_factor": slope_shot_factor,
        "slope_shots_per_time": shots_per_time, "slope_shots_total": 2 * shots_per_time,
        "slope_both_times_in_window": a.t_window_2028.lo <= n_early * dt and t_window <= a.t_window_2028.hi,
        "n_trot_family_record": n_fam, "t_depth_scaled": t_depth,
        "bounce_action_implied_2028": bounce_action, "area_2028_over_mphi2": area_2028,
        "slope_shots_full_equiv": shots_equiv,
        # ruling 2026-12-20: the measured uncomputes at one reaction time per layer (records and the wall check)
        "n_mid_circuit_measurements": n_toffoli, "meas_layers": meas_late, "meas_layers_early": meas_early,
        "reaction_depth_per_shot": d_react, "reaction_depth_early": d_react_early,
        "f_star_reaction": dx_react["f_star"], "depth_exports_reaction": dx_react,
        "slope_wall_min_with_measurement_layers": slope_wall_react_s / 60.0,
        "family_8x8_nphi8_n_mid_circuit_measurements": 2 * qft_toffolis(fam8["n_q"]) * fam8["site_steps"],
        "family_8x8_nphi8_meas_layers": float(a.meas_layers_family_2028.lo),
        "alpha_stand_in": float(a.alpha_stand_in_2028.lo), "lambda_over_mphi_stand_in": float(a.lambda_stand_in_2028.lo),
        "slope_wall_min": slope_wall_s / 60.0, "slope_wall_min_raw": slope_wall_raw_s / 60.0,
        "slope_wall_min_if_reduced": slope_wall_reduced_s / 60.0,
        "slope_wall_over_single_time": slope_wall_s / wall_s,
        **{k: dx[k] for k in ("t_per_shot", "t_depth_per_shot", "f_star", "floor_wall_s", "factories_for_1yr")},
        "baseline_ok": dx["baseline_ok"],
        "shot_s": t_point * gt + t0,                         # 'Maximum circuit time 0.16 s'
        "wall_first_result_s": None,                         # one tier: the benchmark point is the first result
        "wall_campaign_s": slope_wall_react_s,              # = slope_wall_s: F* > 10 with the measurement layers
    }
    notes = (
        f"c_T derived here: {p['n_rot_site_step']} R_Z + {p['t_exact_scalar']:g} T per site-step for the N_phi=16 scalar "
        f"(64 T at 7 T per Toffoli, before 2026-12-20); N_rot = {p['n_rot_site_step']} x {site_steps} = "
        f"{p['n_rot_shot']}; eps_rot = sqrt(1e-2/N_rot) = {p['eps_rot']:.3e}; {p['t_rot']:.3f} T/rotation; "
        f"c_T = {c_t:.1f}; headline = raw {raw:.4g}, printed '9.0e5' (RV1118-8d, 2026-11-18; was / 3.3 = {t_reduced:.4g}, '2.7e5').",
        "The 3.3x is an assumed target, not derived or cited (set 2026-08-07 as 4.3e5/1.3e5, the ratio that put the then "
        "c_T ~ 1e3 estimate at 1.3x the cap); it is quoted only in the Algorithm development list as 2.7e5.",
        f"0.1 expected faults per shot gives epsilon_l = {eps_l:.2e}; the box prints '<~1e-7' (was '<~4e-7' at the "
        f"reduced count, until 2026-11-18). The expected faults are {faults_over_decays:.3g} times the late-time "
        f"decrement {delta_late:.3g}: 'faults outnumber decays twelvefold' (faults_over_decays).",
        "State prep (diabatic ramp along the metastable branch) and the basin projector are not priced; carried at "
        "0 T UNSOURCED.",
        "The 2028 run drops the fermion arm for resolution: N_phi=4 cannot resolve the biased well and the fermion "
        f"arm enters at N_phi=16 ({with_f_system} system qubits, c_T {wf['c_t']:.0f}, {with_f_raw:.3g} raw, "
        f"{with_f_banked_all_point:.3g} with 3.3x, at 12 steps; c_T 1973, 8.5e5 and 2.6e5 at 7 T per Toffoli), which "
        "waits for 2033.",
    )
    notes = notes + (
        f"Ruling 2026-12-19, after the explicit circuit: the 2028 circuits are the second-order field-basis product "
        f"(K V)^(n-1) K V^(1/2), with the gate counts of {n_trot} steps U_K U_V. The readout is assumed to be in the "
        f"field basis, so the last half diagonal layer and the last centering layer are omitted. The first-order "
        f"circuit that keeps the centering layer has {keep6['t_total']:.6g} T. A readout outside the field basis "
        f"needs {any_readout['t_total']:.6g} T.",
        f"The {int(a.n_anc_2028.lo)} ancillas are Fourier-transform workspace (AND ancillas of the controlled phases). "
        f"The explicit circuit has {n_toffoli} Toffolis, {p['n_rot_shot']} rotations and {n_t_gates:g} T gates, "
        f"{raw:.6g} T, the model's count on every line item. It runs on {system + workspace_qft_min} to {system + v} "
        f"qubits, {lq} at the chapter's allocation. Its T-depth is {float(a.t_depth_circuit_unlimited_2028.lo):.5g} with "
        f"no limit on the rotations in flight and {t_depth_circuit[0]:.5g} to {t_depth_circuit[1]:.5g} with 30 and 29 "
        f"in flight. The T-depth input takes the re-derived range since 2026-12-22. The controlled phases are uncomputed by measurement (the model's "
        f"convention). A unitary uncompute gives {t_unitary:.6g} T.",
    )
    notes = notes + (
        f"Slope: P_FV at {n_early} and {n_trot} steps (both in the 1-2/m_phi window), {shots_per_time:.3g} shots each "
        f"({t_early:.4g} and {t_point:.4g} T; decrement {delta_late:.3g} at the late time, {slope_shot_factor:.1f}x the "
        f"single-time count); {slope_wall_s / 3600:.1f} h per point ({slope_wall_reduced_s / 3600:.1f} h with the 3.3x). "
        f"T-depth {t_depth[0]:.3g}-{t_depth[1]:.3g} (re-derived with 30 and 29 rotations in flight, card R4-ch08-N02-F, "
        f"2026-12-22, unreduced), F* {dx['f_star'][0]:.1f}-{dx['f_star'][1]:.1f}.",
        f"Ruling 2026-12-20: the {n_toffoli} measured uncomputes take one reaction time per layer. The circuit has "
        f"{meas_late:.0f} layers in sequence, so the reaction depth is {d_react[0]:.5g}-{d_react[1]:.5g} and "
        f"N_T / D_R is {dx_react['f_star'][0]:.1f}-{dx_react['f_star'][1]:.1f}. The T supply still sets each shot, "
        f"and the wall stays {slope_wall_react_s / 3600:.1f} h. The couplings of the circuit are stand-ins, "
        f"lambda m^2 / 2 g^2 = {float(a.alpha_stand_in_2028.lo)} and lambda = {float(a.lambda_stand_in_2028.lo)} m_phi. "
        "The counts do not depend on them. The lattice is periodic (two links per site).",
    )
    return Result(era="2028", lq=(lq, lq), hard_ops=(t_point, t_point), breakdown=breakdown,
                  intermediates=inter, shots=(2 * shots_per_time, 2 * shots_per_time),
                  wall_time_s=(slope_wall_react_s, slope_wall_react_s),
                  epsilon_l=(eps_l, eps_l), notes=notes)


# --------------------------------------------------------------------------- #
# MLAE estimator constant (R15, derived here; see module docstring)
# --------------------------------------------------------------------------- #

def mlae_depths(m_max: int) -> list[int]:
    """Suzuki LIS depths m = 2k+1 <= m_max (base-circuit applications per circuit)."""
    if m_max < 1:
        raise ValueError("m_max must be >= 1")
    return list(range(1, m_max + 1, 2))


def balanced_branch_bound(m: int) -> float:
    """Largest |Delta| that keeps m theta in one monotone branch of sin^2(m theta) for the balanced encoding
    a = (1 + Delta)/2, theta = pi/4 + arcsin(Delta)/2 (m odd: m pi/4 is a branch center, half-width pi/4)."""
    if m % 2 == 0:
        raise ValueError("odd depth required")
    return math.sin(math.pi / (2 * m))


def lis_query_constant(m_max: int) -> float:
    """Queries of LIS over queries of all-at-m_max at equal Cramer-Rao variance: m_max sum m / sum m^2."""
    ms = mlae_depths(m_max)
    return ms[-1] * sum(ms) / sum(x * x for x in ms)


def lis_circuit_constant(m_max: int) -> float:
    """Circuits of LIS over circuits of all-at-m_max at equal variance: (K+1) m_max^2 / sum m^2."""
    ms = mlae_depths(m_max)
    return len(ms) * ms[-1] ** 2 / sum(x * x for x in ms)


def lis_branch_margin(m_max: int, n_per_depth: float) -> float:
    """Smallest ratio, over the LIS ladder, of the next depth's branch half-width pi/(4 m_next) to the theta
    standard deviation sqrt(1/(4 N sum_{m <= current} m^2)) from the depths already run."""
    ms = mlae_depths(m_max)
    out = math.inf
    for k in range(len(ms) - 1):
        sig = 1.0 / (2.0 * math.sqrt(n_per_depth * sum(x * x for x in ms[:k + 1])))
        out = min(out, (math.pi / (4 * ms[k + 1])) / sig)
    return out


COUNTER_TOF_PER_INPUT = 10   # controlled increment of a ceil(log2(n+1)) = 9-bit counter, <= 10 Toffolis
GIVENS_ROTATIONS = 2         # a complex Givens rotation = two synthesized rotations (the Ch. 7 convention)


def mlae_reflection_t(n_modes: int, lq: int, tof_t: float, tof_t_s0: float | None = None) -> float:
    """T per Grover iterate for the two reflections (B2, derived here; executed in the deepest circuit).
    S_chi: incident-side charge counted into a 9-bit register by n_modes controlled increments of <= 10 Toffolis
    each (~20 ancillas, reused between applications of A), computed and uncomputed; the threshold compare is
    negligible. The adder tree of arxiv_1902_10673 App. A would need n - 1 ~ 476 ancillas, which the 40-ancilla
    register does not have (verifier, 2026-10-04). S_0: controlled phase on the lq-qubit input, lq - 2 Toffolis,
    priced at tof_t_s0 (7 T, s0_toffoli_convention: no spare qubits for the AND form; default tof_t)."""
    s0 = tof_t if tof_t_s0 is None else tof_t_s0
    return 2 * n_modes * COUNTER_TOF_PER_INPUT * tof_t + (lq - 2) * s0


def packet_rotations(n_sector_modes: int) -> int:
    """One packet per charge (particle or antiparticle) inside one transverse-momentum sector: <= n - 1 Givens
    rotations of two synthesized rotations, each controlled by the selector qubit (x2). Derived here (B2)."""
    return 2 * (n_sector_modes - 1) * GIVENS_ROTATIONS * 2


def packet_t(n_modes: int, t_rot: float) -> float:
    return packet_rotations(n_modes) * t_rot


def slater_t_max(n_modes: int, t_rot: float) -> float:
    """Superseded dense bound (referee revision 2026-10-04): <= n(n-1)/2 Givens on all n modes. Recorded only."""
    return n_modes * (n_modes - 1) / 2 * GIVENS_ROTATIONS * t_rot


def slater_rotations_ky(lz: int, lperp: int, n_f: int, comp: int) -> int:
    """Free-fermion vacuum of a z-dependent wall (B2, 2026-10-05). The periodic transverse axis makes the one-body
    Hamiltonian block-diagonal in k_y: lperp sectors of N = lz n_f comp modes at half filling eta = N/2, each a
    Slater determinant of (N - eta) eta Givens rotations (arxiv_1711_05395 Eq. n_gates)."""
    n = lz * n_f * comp
    eta = n // 2
    return lperp * (n - eta) * eta * GIVENS_ROTATIONS


def fft_transverse_t(lperp: int, chains: int) -> float:
    """Inverse fermionic FFT along the transverse axis, once per chain (lz n_f comp chains). (n/2) log2 n F_2 gates,
    each two pi/8 Pauli rotations = 2 T, and <= (n/2)(log2 n - 1) twiddle phases, powers of T (<= 1 T each).
    Rotation-free at side 8 (arxiv_1902_10673 main.tex:1102); T count derived here."""
    k = int(math.log2(lperp))
    if 2 ** k != lperp:
        raise ValueError("the transverse FFFT needs a power-of-two side")
    return chains * (lperp // 2 * k * 2 + lperp // 2 * (k - 1))


def scalar_product_rotations(v: int, n_phi: int) -> int:
    """Scalar product state: an on-site wave function about phi_cl(z) on the N_phi-point grid, binary-tree amplitude
    loading, N_phi - 1 rotations per site. The gradient coupling, the anharmonicity and the Yukawa coupling of the
    fluctuations are switched on by the dressing ramp r (not priced). Derived here (B2)."""
    return v * (n_phi - 1)


def _dims_2033(a: "Assumptions") -> dict:
    lz, lperp = int(a.lz_sites.lo), int(a.lperp_sites.lo)
    n_f, comp, n_phi = int(a.n_f_2033.lo), int(a.spinor_components.lo), int(a.n_phi.lo)
    v = lz * lperp
    lq = v * qubits_per_site(n_phi, n_f, comp) + int(a.n_anc_2033.lo)
    return dict(lz=lz, lperp=lperp, n_f=n_f, comp=comp, n_phi=n_phi, v=v, lq=lq, n_modes=v * n_f * comp,
                sector_modes=lz * n_f * comp, n_trot=int(round(float(a.t_max_2033.lo) / float(a.dt.lo))))


def free_prep(a: "Assumptions", label_bits: int = 0) -> dict:
    """Priced part of U_pk U_vac per application of A (B2, 2026-10-05): scalar product state, k_y-sector Slater
    determinant, transverse FFFT, selector-controlled packet (x 2^label_bits for the first result's label-controlled
    packets, a bound). Returns synthesized rotations and exact T."""
    d = _dims_2033(a)
    rot_scalar = scalar_product_rotations(d["v"], d["n_phi"])
    rot_slater = slater_rotations_ky(d["lz"], d["lperp"], d["n_f"], d["comp"])
    rot_packet = packet_rotations(d["sector_modes"]) * 2 ** label_bits
    t_fft = fft_transverse_t(d["lperp"], d["lz"] * d["n_f"] * d["comp"])
    return dict(rot_scalar=rot_scalar, rot_slater=rot_slater, rot_packet=rot_packet,
                rot=rot_scalar + rot_slater + rot_packet, t_exact=t_fft)


def dn_schedule(a: "Assumptions", prep: dict, r_ramp: float = 0.0) -> dict:
    """Depth-capped MLAE schedule of the Delta-n circuits (G2/B2/B3). One application of A = evolution x (1 + r_ramp)
    (r_ramp: the unpriced dressing ramp in units of the evolution, same Trotter step) + the priced free preparation.
    A depth-m circuit = m applications + (m - 1)/2 reflection pairs, its rotations synthesized to its own budget
    (R13, budget_circuits = m). The circuit cost f(m) = m t_A(m) + (m - 1)/2 refl rises with m (t_A(m) is
    nondecreasing), so the fitting depths are an interval [1, m_max]. Downward scan from the bound
    m0 = floor((env + refl/2) / (t_A(1) + refl/2)) >= m_max: m_max = the first m that fits, m_top = the largest odd
    one (m_max or m_max - 1), priced at its own budget. (Replaces a fixed-point iteration that cycled, e.g.
    33 -> 32 -> 33, for some r; verifier 2026-10-05.)"""
    if r_ramp < 0:
        raise ValueError("r is a cost ratio, >= 0")
    d = _dims_2033(a)
    tof_t = toffoli_t(1, a.toffoli_convention.value)
    refl = mlae_reflection_t(d["n_modes"], d["lq"], tof_t, toffoli_t(1, a.s0_toffoli_convention.value))
    env = float(a.envelope_2033.lo)
    n_rot_evo = price_instance(a, d["v"], d["n_trot"], d["n_phi"], d["n_f"], d["comp"])["n_rot_shot"]
    extra = prep["rot"] + int(round(r_ramp * n_rot_evo))

    def at(m: int) -> tuple:
        p = price_instance(a, d["v"], d["n_trot"], d["n_phi"], d["n_f"], d["comp"], budget_circuits=m, extra_rot=extra)
        t_evo = p["t_raw"]
        t_prep = prep["rot"] * p["t_rot"] + prep["t_exact"]
        t_a = (1 + r_ramp) * t_evo + t_prep
        return p, t_evo, t_prep, t_a, m * t_a + (m - 1) / 2 * refl

    t_a1 = at(1)[3]
    m0 = math.floor((env + refl / 2) / (t_a1 + refl / 2))
    if m0 < 1:
        raise ValueError(f"one application of A ({t_a1:.3g} T) exceeds the {env:.3g} envelope; "
                         "no depth-capped MLAE schedule fits")
    iterations, m_max = [], None
    for m in range(m0, 0, -1):
        cost = at(m)[4]
        iterations.append((m, cost, cost <= env))
        if cost <= env:
            m_max = m
            break
    m_top = m_max if m_max % 2 else m_max - 1
    p, t_evo, t_prep, t_a, deepest = at(m_top)
    return dict(m_max=m_max, m_top=m_top, m0=m0, p=p, t_evo=t_evo, t_prep=t_prep, t_a=t_a, refl=refl,
                deepest=deepest, iterations=tuple(iterations), r_ramp=r_ramp)


def circuit_s(a: "Assumptions", s: dict) -> float:
    """Serial time of one depth-m_top circuit: T x 1 us + t0."""
    return s["deepest"] * float(a.t_gate_s.lo) + float(a.shot_overhead_s.lo)


def _one_thread():
    """BLAS thread limit for the small dense algebra below (OpenBLAS oversubscription stalls a busy host)."""
    try:
        from threadpoolctl import threadpool_limits
        return threadpool_limits(1)
    except ImportError:            # pragma: no cover
        import contextlib
        return contextlib.nullcontext()


def _wilson_h_ky(a: "Assumptions", am: float, ky: float):
    """One-body Hamiltonian of the chapter's two Wilson flavors (app05:35; model docstring) at transverse momentum
    k_y on the cylinder open along z (L_z sites x n_f x 2 components), no wall: the symmetric phase."""
    import numpy as np
    d = _dims_2033(a)
    lz, nf = d["lz"], d["n_f"]
    s1 = np.array([[0, 1], [1, 0]], complex)
    s2 = np.array([[0, -1j], [1j, 0]])
    s3 = np.diag([1.0, -1.0]).astype(complex)
    rw = float(a.wilson_r.lo)
    hop = lambda alpha: -0.5 * (rw * s3 - 1j * alpha)
    onsite = s3 * (am + 2 * rw) + hop(s2) * np.exp(1j * ky) + hop(s2).conj().T * np.exp(-1j * ky)
    h = np.zeros((lz * nf * 2,) * 2, complex)
    for z in range(lz):
        for f in range(nf):
            i = (z * nf + f) * 2
            h[i:i + 2, i:i + 2] += onsite
            if z + 1 < lz:
                j = ((z + 1) * nf + f) * 2
                h[i:i + 2, j:j + 2] += hop(s1)
                h[j:j + 2, i:i + 2] += hop(s1).conj().T
    return h


def flag_contrast(a: "Assumptions", am_f: float | None = None, wall: float = 0.0, dtheta: float = 0.0) -> dict:
    """B2 flag contrast (derived here, 2026-10-05). The good flag thresholds the incident-side charge Q_inc = packet
    + vacuum fluctuation q: particle branch [Q_inc >= 1] (reflected), antiparticle branch [Q_inc >= 0] (transmitted).
    Then a = 1/2 + delta/2 + p0 A_R / 2, p0 = P(q = 0), delta = P(q >= 1) - P(q <= -1) (= 0 by C', c_prime_residual).
    q follows the full counting statistics of the free vacuum: independent Bernoulli(nu_i), nu_i the eigenvalues of
    the correlation matrix restricted to the incident half (z < L_z/2), computed sector by sector in k_y (the half is
    y-uniform). Two flavors, 2-component Wilson, r = 1, 15 x 8 cylinder open along z. Queries scale as 1/p0^2.
    wall > 0: the vacuum of the wall background U_vac actually prepares (|y| phi(z) = wall x tanh profile, theta_C
    = dtheta x profile; real-space _wilson_h, incident half z < L_z/2); wall = 0 reproduces the free value."""
    import numpy as np
    am = float(a.am_f.lo) if am_f is None else am_f
    d = _dims_2033(a)
    n_half = (d["lz"] // 2) * d["n_f"] * d["comp"]
    nus = []
    with _one_thread():
        if wall:
            e, v = np.linalg.eigh(_wilson_h(a, am, wall, dtheta))
            occ = v[:n_half * d["lperp"], e < 0]
            nus.extend(np.clip(np.linalg.eigvalsh(occ.conj() @ occ.T), 0.0, 1.0))
        else:
            for n in range(d["lperp"]):
                e, v = np.linalg.eigh(_wilson_h_ky(a, am, 2 * math.pi * n / d["lperp"]))
                occ = v[:n_half, e < 0]
                nus.extend(np.clip(np.linalg.eigvalsh(occ.conj() @ occ.T), 0.0, 1.0))
    dist = np.array([1.0])
    for x in nus:
        dist = np.convolve(dist, [1.0 - x, x])
    q = np.arange(len(dist)) - len(nus) // 2
    mean = float((dist * q).sum())
    return dict(am_f=am, p0=float(dist[q == 0][0]), var=float((dist * q * q).sum() - mean ** 2), mean=mean,
                delta=float(dist[q >= 1].sum() - dist[q <= -1].sum()))


def _wilson_h(a: "Assumptions", am: float, wall: float = 0.0, dtheta: float = 0.0, width: float = 1.0):
    """Real-space one-body Hamiltonian, 15 x 8 cylinder open along z, periodic along y, with a tanh wall
    |y| phi(z) = wall x prof(z) and theta_C(z) = dtheta x prof(z) in |y| phi [e^{i theta} psi_L^dag beta psi_R + h.c.]."""
    import numpy as np
    d = _dims_2033(a)
    lz, ly, nf = d["lz"], d["lperp"], d["n_f"]
    s1 = np.array([[0, 1], [1, 0]], complex)
    s2 = np.array([[0, -1j], [1j, 0]])
    s3 = np.diag([1.0, -1.0]).astype(complex)
    rw = float(a.wilson_r.lo)
    n = lz * ly * nf * 2
    h = np.zeros((n, n), complex)
    idx = lambda z, y, f: ((z * ly + y) * nf + f) * 2
    prof = lambda z: 0.5 * (1 + math.tanh((z - (lz - 1) / 2) / width))
    for z in range(lz):
        for y in range(ly):
            for f in range(nf):
                i = idx(z, y, f)
                h[i:i + 2, i:i + 2] += s3 * (am + 2 * rw)
                for dz, dy, alpha in ((1, 0, s1), (0, 1, s2)):
                    z2, y2 = z + dz, (y + dy) % ly
                    if z2 >= lz:
                        continue
                    j = idx(z2, y2, f)
                    hop = -0.5 * (rw * s3 - 1j * alpha)
                    h[i:i + 2, j:j + 2] += hop
                    h[j:j + 2, i:i + 2] += hop.conj().T
            if nf == 2 and wall:
                i, j = idx(z, y, 0), idx(z, y, 1)
                blk = wall * prof(z) * np.exp(1j * dtheta * prof(z)) * s3
                h[i:i + 2, j:j + 2] += blk
                h[j:j + 2, i:i + 2] += blk.conj().T
    return h


def c_prime_residual(a: "Assumptions", wall: float = 0.5, dtheta: float = 0.1) -> float:
    """max |W h^* W^dag + h| for W = sigma_1 (flavor) x sigma_1 (spinor) on every site, on a C-violating tanh wall.
    Zero means the Fock-space unitary C' (c -> W c^dagger) commutes with H: it maps a flavor-L particle onto a
    flavor-R antiparticle with the same position density at all times, so the flavor-summed Delta n vanishes and the
    flag background delta = 0. It holds term by term (mass, each hop, Yukawa at any real phi), so for the interacting
    H and every Trotter factor (derived here). W is a site-local permutation: (flavor, spin) -> (1-flavor, 1-spin)."""
    import numpy as np
    h = _wilson_h(a, float(a.am_f.lo), wall, dtheta)
    perm = np.arange(h.shape[0]) ^ 3      # flip the flavor and spin bits of the local index ((site*2+f)*2+s)
    return float(np.abs(h.conj()[np.ix_(perm, perm)] + h).max())


def filtered_jump_t(a: "Assumptions", c_t: float) -> float:
    """B5 (derived here from the arxiv_2311_09207 cost model): one unit of Lindblad time = controlled evolution of a
    patch of radius v_LR beta for a time ~beta. T >= patch sites x (beta/dt) steps x c_T (uncontrolled, polylogs dropped:
    a lower-end estimate)."""
    rr = int(a.lr_patch_radius.lo)
    patch = min((2 * rr + 1), int(a.lz_sites.lo)) * min((2 * rr + 1), int(a.lperp_sites.lo))
    steps = float(a.beta_mphi.lo) / float(a.dt.lo)
    return patch * steps * c_t


def prep_sensitivity(a: "Assumptions", r: float) -> dict:
    """B2/B3: the Delta-n schedule and walls when the unpriced dressing ramp costs r x the evolution (on top of the
    priced free preparation). Queries per bin 1/(p0^2 eps_C^2 m_top) (C_est = 1 holds a fortiori at shallower odd
    depth); walls serial, circuit by circuit."""
    p0 = flag_contrast(a)["p0"]
    s = dn_schedule(a, free_prep(a), r)
    s1 = dn_schedule(a, free_prep(a, int(a.label_register_first.lo)), r)
    eps = float(a.eps_c.lo)
    q_bin = 1.0 / (p0 ** 2 * eps ** 2 * s["m_top"])
    circ = q_bin * int(a.n_bin.lo) / s["m_top"]
    first_q = float(a.detection_sigma.lo) ** 2 / (p0 ** 2 * float(a.s_int.lo) ** 2 * s1["m_top"])
    return {"r": r, "m_max": s["m_max"], "m_top": s["m_top"], "t_A": s["t_a"], "deepest_t": s["deepest"],
            "queries_per_bin": q_bin, "dn_point_yr": circ * circuit_s(a, s) / SEC_PER_YR,
            "first_m_top": s1["m_top"], "first_dn_point_days": first_q / s1["m_top"] * circuit_s(a, s1) / SEC_PER_DAY}


# 2033
# --------------------------------------------------------------------------- #

def _model_2033(a: Assumptions) -> Result:
    v = int(a.lz_sites.lo) * int(a.lperp_sites.lo)
    n_f = int(a.n_f_2033.lo)
    comp = int(a.spinor_components.lo)
    n_phi = int(a.n_phi.lo)
    qps = qubits_per_site(n_phi, n_f, comp)                  # 8
    system = v * qps                                          # 960
    n_anc = int(a.n_anc_2033.lo)
    lq = system + n_anc                                       # 1000
    workspace = n_anc - int(a.n_bath_anc_2033.lo)             # 10
    four_comp_system = v * qubits_per_site(n_phi, n_f, 4)     # 1440

    n_trot = int(round(float(a.t_max_2033.lo) / float(a.dt.lo)))  # 100
    envelope = float(a.envelope_2033.lo)
    # R13: rotations synthesized to the deepest MLAE circuit's budget; m_max by a downward scan (dn_schedule).
    # B2 (2026-10-05): one application of A = evolution + the priced free preparation (scalar product state,
    # k_y-sector Slater determinant, transverse FFFT, selector-controlled packet); a depth-m circuit also carries
    # (m - 1)/2 reflection pairs. The interacting dressing ramp r is not priced (prep_sensitivity).
    p_base_budget = price_instance(a, v, n_trot, n_phi, n_f, comp)   # m = 1: 2.656e7 (the nucleation circuit)
    prep = free_prep(a)
    sched = dn_schedule(a, prep)
    iterations = sched["iterations"]
    m_max = sched["m_max"]                                     # 33
    p = sched["p"]
    c_t = p["c_t"]                                             # 2466
    t_per_step = c_t * v                                       # 2.959e5
    t_per_shot = p["t_raw"]                                    # evolution 2.959e7
    t_a = sched["t_a"]                                         # one application of A, 3.0e7
    contrast = flag_contrast(a)                                # p0 0.658 at a m_f = 0.5
    p0 = contrast["p0"]
    # verifier 2026-10-05: U_vac prepares the wall-background vacuum, where p0 is lower; the free p0 makes every
    # Delta-n query count a lower bound. |y| phi_wall = 0.3, 0.5, 1.0 (<= 2 m_f) at the chapter's Delta theta_C = 0.1.
    p0_wall = {w: flag_contrast(a, wall=w, dtheta=0.1)["p0"] for w in (0.3, 0.5, 1.0)}   # 0.654, 0.646, 0.603
    eps = float(a.eps_c.lo)
    per_bin_shot_noise = 1.0 / eps ** 2
    per_bin_heisenberg = 1.0 / eps
    # R16: estimator constant. Single depth (constant 1) when a derived bound or the author-adopted prior keeps
    # m_max theta in one branch (R16: prior |A_R| < sin(pi/66)); otherwise Suzuki LIS 1, 3, ..., m_max.
    m_top = m_max if m_max % 2 else m_max - 1                  # odd deepest depth (33)
    branch_bound = balanced_branch_bound(m_top)                # 0.0476
    derived_bound_ok = float(a.dn_state_independent_bound.lo) < branch_bound   # False (R15)
    prior_ok = (a.mlae_schedule.value == "single" and float(a.c_est.lo) == 1.0
                and round(float(a.dn_branch_prior.lo), 3) == round(branch_bound, 3)
                and p0 * float(a.dn_estimate.lo) < branch_bound)  # True: p0 A_R = 0.037 < 0.0476 (the chapter's bound is on |p0 A_R|)
    single_depth = derived_bound_ok or prior_ok
    if a.mlae_schedule.value not in ("single", "LIS"):
        raise ValueError("only the single-depth and Suzuki LIS schedules are priced")
    c_lis = lis_query_constant(m_top)                          # 1.45714 (sensitivity)
    c_est = 1.0 if single_depth else c_lis                     # 1 (R16)
    per_bin_single_depth = 1.0 / (eps ** 2 * m_max)            # 3.03e4 (constant 1, contrast 1: r25 record)
    per_bin_ideal = c_est / (eps ** 2 * m_top)                 # 3.03e4 at unit flag contrast (r26 record)
    per_bin_mlae = c_est / (p0 ** 2 * eps ** 2 * m_top)        # 7.8e3 at eps_c = 3e-3 (7.0e4 at 1e-3): B2 flag contrast, queries x 1/p0^2
    per_bin_lis = c_lis / (p0 ** 2 * eps ** 2 * m_top)         # (sensitivity)
    depths = [m_top] if single_depth else mlae_depths(m_top)
    n_per_depth = per_bin_mlae / sum(depths)                   # 918.3 circuits per depth per bin
    circuits_per_bin = n_per_depth * len(depths)               # 918.3
    lis_n_per_depth = per_bin_lis / sum(mlae_depths(m_top))    # 152.8 (sensitivity)
    n_bin = int(a.n_bin.lo)                                    # 7 incident |k_z| > 0 (SR-ch8-1, 2026-11-09; was 8, then 100)
    n_bin_distinct_kz = int(a.lz_sites.lo) // 2 + 1            # 8 distinct |k_z| counting k_z = 0 (record)
    n_bin_incident_kz = int(a.lz_sites.lo) // 2                # 7
    queries = per_bin_mlae * n_bin                             # 5.4e4 (6.2e4 at 8 bins; 5.6e5 at eps_c = 1e-3; 7.0e6 at 100 bins)
    queries_heisenberg = per_bin_heisenberg * n_bin
    overhead = per_bin_mlae / per_bin_heisenberg               # 30.3

    # E27 (r23): every wall time is serial on one machine, shots x per-shot time at the report convention
    # (1 us per T-gate plus t0 = 0.1 ms per circuit). No machine count is formed anywhere.
    t0 = float(a.shot_overhead_s.lo)
    horizon = float(a.horizon_yr.lo)
    base_circuit_s = t_a * float(a.t_gate_s.lo)            # 30.0 s, one application of A
    n_circuits = circuits_per_bin * n_bin                      # 2.1e5 circuits of depth m_top
    deepest_t_pre = sched["deepest"]
    dn_arm_s = n_circuits * circuit_s(a, sched)                # 2.1e8 s = 6.6 yr per campaign Delta-n point
    lis_circuits = lis_n_per_depth * len(mlae_depths(m_top)) * n_bin
    lis_dn_arm_s = per_bin_lis * n_bin * base_circuit_s + lis_circuits * t0   # (sensitivity; reflections dropped)
    nucl_single_time_s = float(a.shots_nucleation_2033.lo) * (t_per_shot * float(a.t_gate_s.lo) + t0)   # r23 record
    # R25 (R2 + shot audit): the nucleation slope from t/3 and t, 3x the single-time count at each time. These are
    # single circuits (no MLAE), so each is synthesized to its own budget (R-TOL per circuit) at its own depth.
    gt = float(a.t_gate_s.lo)
    n_early = int(round(n_trot * float(a.slope_early_fraction_2033.lo)))      # 33 steps
    t_nucl_late = p_base_budget["t_raw"]                                       # 2.6555e7 (own budget)
    t_nucl_early = price_instance(a, v, n_early, n_phi, n_f, comp)["t_raw"]    # 8.446e6
    acc = float(a.accuracy.lo)
    delta_2033 = 1.0 / (float(a.shots_nucleation_2033.lo) * acc ** 2)         # 2.5e-3 at t = 10/m_phi (box 1e4 shots)
    nucl_shots_per_time = slope_shots(acc, delta_2033, n_early / n_trot)      # 2.96e4 -> '3e4'
    nucl_s = nucl_shots_per_time * ((t_nucl_late + t_nucl_early) * gt + 2 * t0)   # 1.04e6 s = 12.0 d
    # Finite-volume saddle (ruling 2026-10-11, words in the chapter): on 15 x 8 no critical bubble fits and the
    # saddle is a wall pair wrapping L_perp; the decrement 2.5e-3 corresponds to sigma = 1.32 m_phi^2, Gamma/V is finite
    # at T_c, and at 0.9 T_c the action over T grows so the decrement roughly halves (2x the shots at that point).
    slab_tc = slab_saddle(a, 1.0, float(a.t_max_2033.lo))
    slab_09 = slab_saddle(a, 0.9, float(a.t_max_2033.lo))
    # Card RV1118-8a rev 3 (2026-11-20): the nucleation circuits run on a periodic 12 x 10 lattice at a m_phi = 1, where
    # a critical bubble is the saddle (bubble_saddle). Same 120 sites and 240 links, so the T counts above are
    # unchanged, and lambda is chosen to keep the decrement, so the shots are unchanged too. The slab numbers stay as
    # a record of the cylinder. The second point (key names keep '0p9tc') is taken at half the decrement.
    bubble = bubble_saddle(a, float(a.t_max_2033.lo))
    bubble_stiff = bubble_saddle(a, float(a.t_max_2033.lo), lam=float(a.nucl_lambda_over_mphi.lo) / 1.1)
    decrement_ratio_09 = float(a.nucl_second_point_decrement_ratio.lo)       # 0.5 (was the slab's 0.499 at 0.9 T_c)
    nucl_shots_per_time_09 = nucl_shots_per_time / decrement_ratio_09         # 5.9e4
    nucl_s_09 = nucl_s / decrement_ratio_09                                   # 24 d
    n_dn = int(a.n_dn_points.lo)
    dn_point_yr = dn_arm_s / SEC_PER_YR                        # 2.84
    dn_campaign_yr = n_dn * dn_point_yr                        # 28.4 yr serial
    n_scan = float(a.n_scan_points.lo)
    nucl_scan_yr = n_scan * nucl_s / SEC_PER_YR                # 0.33 yr serial (10 temperatures; 3.29 at 100 points)
    campaign_serial_yr = dn_campaign_yr + nucl_scan_yr         # 0.85 yr serial on one machine (3.8 with the 100-point scan)
    campaign_over_horizon = campaign_serial_yr / horizon       # 0.17 of the window (0.76 with the 100-point scan)

    # R25 first result (R1/R2): 3-sigma detection of the f_eq-weighted Delta n at the two box temperatures, plus
    # the nucleation slope at both. Queries (1 - S^2)/(sigma^2 m) with sigma = S/3; S_int computed (sint/scatter.py).
    s_int = float(a.s_int.lo)
    n_sig = float(a.detection_sigma.lo)
    n_first = int(a.n_points_first.lo)
    # B2: the label-controlled packets (2^7 x one packet, a bound) lengthen A, so these circuits run shallower.
    sched_first = dn_schedule(a, free_prep(a, int(a.label_register_first.lo)))
    m_first = sched_first["m_top"]                             # 31
    first_queries = c_est * n_sig ** 2 / (p0 ** 2 * s_int ** 2 * m_first)   # 2.6e3 per point (1.5e3 at the 800-site 2.1e-2; 6.7e5 at 1e-3)
    first_circuits = first_queries / m_first                   # 2.2e4 per point
    first_dn_s = first_circuits * circuit_s(a, sched_first)    # 2.2e7 s = 2.5e2 d
    first_s = n_first * first_dn_s + nucl_s + nucl_s_09        # 38 d (37 d at S_int = 2.1e-2, 528 d at 1e-3; T_c and 0.9 T_c slopes)
    # what fits in the horizon on one machine: the nucleation scan (which contains the two first-result
    # temperatures) plus the first-result Delta-n points, then whole campaign Delta-n points
    # R14-ch08-02 (2026-12-29): the scan holds the second temperature at the nominal shots only, so the rest of its
    # doubled shots (12 d) is added
    second_point_extra_s = nucl_s_09 - nucl_s
    scan_plus_first_yr = nucl_scan_yr + (n_first * first_dn_s + second_point_extra_s) / SEC_PER_YR   # 0.36 yr (was 0.33)
    dn_points_in_horizon = min(n_dn, math.floor((horizon - nucl_scan_yr) / dn_point_yr))   # 10
    fits_in_horizon_yr = scan_plus_first_yr
    lis_campaign_yr = n_dn * lis_dn_arm_s / SEC_PER_YR + nucl_scan_yr   # 1.1 yr serial (sensitivity)

    # R9 exports. Campaign: Delta-n base circuits plus nucleation circuits as full-circuit equivalents.
    # (equivalents in units of the evolution, whose T-depth factory.json gives; the preparation and reflections add
    # 1.6% and 0.25% and are carried in the T total, at the same T per layer)
    campaign_equiv = (n_dn * n_circuits * deepest_t_pre + n_scan * nucl_shots_per_time * (t_nucl_late + t_nucl_early)) / t_per_shot
    first_equiv = (n_first * first_circuits * sched_first["deepest"]
                   + (nucl_shots_per_time + nucl_shots_per_time_09) * (t_nucl_late + t_nucl_early)) / t_per_shot
    dx = depth_exports(t_per_shot, a.t_depth_2033, campaign_equiv, a.t_gate_s, a.shot_overhead_s)
    # The first-result Delta-n circuits carry the 7-qubit label, so they use t_depth_2033_first (A = 33 borrowed to
    # A = 3 not). The nucleation circuits in first_equiv carry no label; pricing them at this band too is conservative.
    dx_first = depth_exports(t_per_shot, a.t_depth_2033_first, first_equiv, a.t_gate_s, a.shot_overhead_s)
    # Without the borrowing (A = 3, F* ~ 3 < 10) each first-result base circuit is depth-bound at D x t_r.
    # Ruling 2026-12-20: the measured AND uncompute adds its layers (meas_layers_2033) to the depth, D_R = D_T + D_M.
    n_anc, lab = int(a.n_anc_2033.lo), int(a.label_register_first.lo)          # 40 = 30 bath + 10 workspace, 7
    dm = meas_layers_2033(a, (n_anc, n_anc - 30))                                 # A = 40, 10: 1,800, 7,200
    dm_first = meas_layers_2033(a, (n_anc - lab, n_anc - 30 - lab))               # A = 33, 3: 2,400, 24,000
    d_react = (float(a.t_depth_2033.lo) + dm[0], float(a.t_depth_2033.hi) + dm[1])
    d_react_first = (float(a.t_depth_2033_first.lo) + dm_first[0], float(a.t_depth_2033_first.hi) + dm_first[1])
    f_star_react = (t_per_shot / d_react[1], t_per_shot / d_react[0])
    f_star_react_first = (t_per_shot / d_react_first[1], t_per_shot / d_react_first[0])
    first_base_unborrowed_s = max(t_per_shot * gt, d_react_first[1] * MEAS_LAYER_TIME_S)   # 96 s per evolution
    first_dn_unborrowed_s = (first_circuits * sched_first["deepest"] / t_per_shot * first_base_unborrowed_s
                             + first_circuits * t0)   # 2.61e7 s = 302 d
    first_unborrowed_yr = (n_first * first_dn_unborrowed_s + nucl_s + nucl_s_09) / SEC_PER_YR   # 4.4 yr
    # Cards R4-ch08-N03 and N04 (2026-12-21), records: the same depths from the step structure (rotation_layer_depth),
    # and the first result without the borrowed bath ancillas at that depth. No wall and no export uses them.
    n_rot_step = p["n_rot_site_step"] * v                                         # 10,440
    ws_first = (n_anc - lab, n_anc - 30 - lab)                                    # 33, 3
    d_struct = (rotation_layer_depth(n_rot_step, n_anc, n_trot, p["t_rot"]),      # A = 40: 261 layers per step, 7.16e5
                rotation_layer_depth(n_rot_step, n_anc - 30, n_trot, p["t_rot"]))  # A = 10: 1,044 layers, 2.86e6
    t_rot_first = sched_first["p"]["t_rot"]                                       # the depth-31 circuit's own budget
    d_struct_first = tuple(rotation_layer_depth(n_rot_step, A, n_trot, t_rot_first) for A in ws_first)   # 8.69e5, 9.54e6
    first_base_unborrowed_struct_s = max(t_per_shot * gt, (d_struct_first[1] + dm_first[1]) * MEAS_LAYER_TIME_S)
    first_unborrowed_struct_yr = (n_first * (first_circuits * sched_first["deepest"] / t_per_shot
                                             * first_base_unborrowed_struct_s + first_circuits * t0)
                                  + nucl_s + nucl_s_09) / SEC_PER_YR
    label_bits_for_bins = math.ceil(math.log2(n_bin_incident_kz * int(a.lperp_sites.lo)))   # 6: the 56 (k_z, k_y) bins
    dx_dn_point = depth_exports(t_per_shot, a.t_depth_2033, n_circuits * deepest_t_pre / t_per_shot, a.t_gate_s,
                                a.shot_overhead_s)

    t_if_banked_point = t_per_shot / float(a.ct_reduction_banked.lo)   # not banked (R11 A); record only

    fb = float(a.fault_budget_per_shot.lo)
    deepest_t = sched["deepest"]                                         # 9.9e8 (33 x A + 16 reflection pairs)
    eps_l_base = eps_l_required(t_per_shot, fb)                          # 3.38e-9
    eps_l_deepest = eps_l_required(deepest_t, fb)                        # 1.02e-10

    # B2 preparation, priced per application of A (derived here, 2026-10-05; was 'bounded, not added')
    n_modes = v * n_f * comp                                   # 480
    sector_modes = int(a.lz_sites.lo) * n_f * comp             # 60 per k_y sector
    t_rot = p["t_rot"]
    refl_t = sched["refl"]                                     # 7.42e4 per Grover iterate
    pk_t = prep["rot_packet"] * t_rot                          # 1.3e4 (one k_y sector)
    slater_t = prep["rot_slater"] * t_rot                      # 3.9e5 (8 sectors x 900 Givens)
    scalar_prep_t = prep["rot_scalar"] * t_rot                 # 4.9e4
    fft_t = prep["t_exact"]                                    # 1.9e3
    slater_dense_t = slater_t_max(n_modes, t_rot)              # 6.3e6, superseded r26 bound (record)
    label_pk_t = 2 ** int(a.label_register_first.lo) * pk_t    # 1.7e6, first-result circuits only
    r_free = sched["t_prep"] / t_per_shot                      # 0.0155
    sens_r1 = prep_sensitivity(a, 1.0)
    sens_r02 = prep_sensitivity(a, 0.2)
    ramp_steps_at_depth33 = (envelope - deepest_t) / m_top / (t_per_shot / n_trot)   # < 1: any ramp lowers the depth
    c_prime = c_prime_residual(a)
    # G4 (derived here): fault model at the deepest circuit. Undetected logical faults Poisson, mean lam; a faulty
    # circuit returns its flag with an unknown probability q_f. Then a_obs = (1 - p_f) a + p_f q_f, so the estimate of
    # A_R is scaled by (1 - p_f) and shifted by 2 p_f (q_f - 1/2) / (m p0) <= p_f / (m p0) (worst case q_f in {0, 1}).
    p_fault = 1.0 - math.exp(-fb)                              # 0.095 at the R3 budget
    bias_worst = p_fault / (m_top * p0)                        # 4.4e-3 in A_R units
    sigma_bin = eps                                            # per-bin target
    sigma_first = s_int / n_sig                                # 3.3e-4
    p_fault_bin = m_top * p0 * sigma_bin                       # 0.022
    p_fault_first = m_first * p0 * sigma_first                 # 6.8e-3
    eps_l_bias_bin = -math.log(1 - p_fault_bin) / deepest_t
    eps_l_bias_first = -math.log(1 - p_fault_first) / sched_first["deepest"]
    qubit_cycles = lq * deepest_t * gt / float(a.idle_cycle_s.lo)   # 9.9e10 idle/Clifford locations
    lam_idle_at_box = qubit_cycles * eps_l_required(deepest_t, fb)      # ~10 faults if idles fail at the T rate
    eps_l_with_idle = fb / (deepest_t + qubit_cycles)          # 1.0e-12 per location for 0.1 faults
    qubit_cycles_first = lq * sched_first["deepest"] * gt / float(a.idle_cycle_s.lo)   # of the depth-31 circuit
    eps_l_with_idle_first = -math.log(1 - p_fault_first) / (sched_first["deepest"] + qubit_cycles_first)   # 7e-14
    null_control_factor = 4.0                                  # equal-split difference of two equal-precision estimates
    # verifier 2026-10-05: the null route costed. It removes only the bias common to the signal and null circuits
    # (different circuits). Delta-n queries x 4 at each first-result point; nucleation unchanged.
    first_null_yr = (n_first * null_control_factor * first_dn_s + nucl_s + nucl_s_09) / SEC_PER_YR   # ~5.5 yr
    scan_plus_first_null_yr = nucl_scan_yr + (n_first * null_control_factor * first_dn_s + second_point_extra_s) / SEC_PER_YR   # 0.38 yr
    # R14-ch08-01 (2026-12-29): the campaign with the null circuit on every per-bin Delta-n run
    campaign_null_yr = null_control_factor * dn_campaign_yr + nucl_scan_yr   # 2.4 yr
    # B5 (derived here from the arxiv_2311_09207 cost model): one unit of Lindblad time = one filtered jump on a
    # patch; ||sum A+ A|| <= 1 with adjoints included means a sweep over >= 2V scalar jumps (a_x and a_x^dag) is 2V
    # units. Nucleation circuits are single circuits at their own budget (c_T at m = 1).
    jump_t = filtered_jump_t(a, p_base_budget["c_t"])          # 5.5e5
    n_jumps_min = 2 * v                                        # 240
    sweep_t = n_jumps_min * jump_t                             # 1.3e8
    sweeps_in_envelope = (envelope - t_nucl_late) / sweep_t    # 7.3
    # RV1118-8b (applied 2026-11-18) and RV1118-8b-mark: the bath is stepped with the Trotter steps, so a nucleation
    # circuit carries one dissipative step (a sweep) per Trotter step, a lower-end count: 2.66e7 + 100 x 1.33e8 = 1.33e10.
    # It is the upper end of the 2033 hard-op band, so Table 1.1 marks the 2033 cell by it (lower bound, 13x the target).
    nucl_t_with_dissipator = t_nucl_late + n_trot * sweep_t     # 1.33e10
    # Mixing-time band (words only in the chapter; ruling 2026-10-11): if every nucleation shot paid n sweeps of
    # Gibbs preparation (each shot ends in a projective measurement), the shot, the point, the scan and the first
    # result would be:
    def _with_prep(n_sweeps: float) -> dict:
        t_prep = n_sweeps * sweep_t
        shot_late = t_nucl_late + t_prep
        point_s = nucl_shots_per_time * ((shot_late + t_nucl_early + t_prep) * gt + 2 * t0)
        return {"sweeps": n_sweeps, "prep_t": t_prep, "nucleation_shot_t": shot_late,
                "fits_envelope": shot_late <= envelope,
                "nucleation_point_days": point_s / SEC_PER_DAY,
                "nucleation_scan_yr": n_scan * point_s / SEC_PER_YR,
                "first_result_yr": (n_first * first_dn_s + point_s * (1 + 1 / decrement_ratio_09)) / SEC_PER_YR,
                "campaign_yr": dn_campaign_yr + n_scan * point_s / SEC_PER_YR}
    mixing = {k: _with_prep(n) for k, n in (("lo", float(a.bath_mixing_sweeps.lo)),
                                            ("central", float(a.bath_mixing_sweeps_central.lo)),
                                            ("hi", float(a.bath_mixing_sweeps.hi)))}
    # G2: the headline is the deepest executed circuit: m_top applications of A plus (m_top - 1)/2 reflection pairs.
    deep_prims = tuple(replace(q, count=q.count * m_top,
                               note=q.note + f"; x {m_top} applications of A (deepest MLAE circuit, G2)")
                       for q in p["primitives"])
    breakdown = deep_prims + (
        Primitive("vacuum_prep_scalar_product", prep["rot_scalar"] * m_top, t_rot, CircuitStatus.COMPILED, DERIVED,
                  f"on-site amplitude loading, {int(a.n_phi.lo) - 1} rotations per site, per application (B2)"),
        Primitive("vacuum_prep_slater_ky", prep["rot_slater"] * m_top, t_rot, CircuitStatus.COMPILED,
                  a.slater_givens.src, f"{int(a.lperp_sites.lo)} k_y sectors x (N - eta) eta = 900 Givens, N = "
                  f"{sector_modes}, 2 rotations each, per application (B2)"),
        Primitive("vacuum_prep_fft_transverse", m_top, fft_t, CircuitStatus.COMPILED, a.fft8_rotation_free.src,
                  "inverse 8-point fermionic FFT on 60 chains, rotation-free, per application (B2)"),
        Primitive("packet_prep", prep["rot_packet"] * m_top, t_rot, CircuitStatus.COMPILED, DERIVED,
                  f"selector-controlled packet in one k_y sector, <= {sector_modes - 1} Givens per charge (B2)"),
        Primitive("mlae_reflections", (m_top - 1) // 2, refl_t, CircuitStatus.COMPILED, DERIVED,
                  "S_chi (controlled-increment counter) + S_0 per Grover iterate (B2)"),
        Primitive("vacuum_prep_dressing", m_top, 0.0, CircuitStatus.UNSOURCED, f"{TEX}:83",
                  "adiabatic ramp switching on the scalar gradient, anharmonicity and Yukawa coupling of the "
                  "fluctuations about the wall; r x the evolution per application; not priced (B2)"),
        Primitive("lindblad_dissipator_step", n_trot, 0.0, CircuitStatus.UNSOURCED, f"{TEX}:55,99",
                  "nucleation circuits only: filtered dissipator each step; unpriced (B5 estimate in intermediates)"),
        Primitive("gibbs_state_prep", 1, 0.0, CircuitStatus.UNSOURCED, f"{TEX}:91,106",
                  f"nucleation circuits only: Gibbs preparation, >= {sweep_t:.2g} T per sweep (B5); basin projection; unpriced"),
    )
    inter = {
        "volume": v, "qubits_per_site": qps, "system_qubits": system, "n_anc": n_anc,
        "n_anc_within_generic_range": _within(n_anc, a.n_anc_generic),
        "workspace_anc_implied": workspace, "lq": lq, "four_component_system_qubits": four_comp_system,
        "lz_over_mphi": int(a.lz_sites.lo) * float(a.a_mphi.lo),
        "n_trot": n_trot,
        "rot_per_site_step": p["n_rot_site_step"], "rot_by_term": p["rot_by_term"],
        "t_exact_per_site_step": p["t_exact_scalar"] + p["t_exact_fermion"],
        "n_rot_shot": p["n_rot_shot"], "n_rot_budget": p["n_rot_budget"],
        "eps_rot": p["eps_rot"], "t_per_rotation": p["t_rot"],
        "m_max_iterations": tuple(iterations),
        "base_budget_eps_rot": p_base_budget["eps_rot"], "base_budget_c_t": p_base_budget["c_t"],
        "base_budget_t_per_shot": p_base_budget["t_raw"],
        "base_budget_m_max": math.floor(envelope / p_base_budget["t_raw"]),
        "c_t": c_t, "c_t_scalar": p["c_t_scalar"], "c_t_fermion": p["c_t_fermion"],
        "c_t_quoted": float(a.c_t_2033_quoted.lo),
        "t_per_step": t_per_step, "fraction_of_envelope": t_per_shot / envelope,
        "m_max": m_max, "m_max_quoted": int(a.m_max_quoted.lo),
        "per_bin_shot_noise": per_bin_shot_noise, "per_bin_heisenberg": per_bin_heisenberg,
        "per_bin_mlae": per_bin_mlae, "per_bin_mlae_quoted": float(a.mlae_queries_per_bin_quoted.lo),
        "mlae_single_depth": single_depth, "mlae_estimator_constant": c_est,
        "mlae_branch_bound_needed": branch_bound, "dn_estimate": float(a.dn_estimate.lo),
        "dn_estimate_headroom": branch_bound / (p0 * float(a.dn_estimate.lo)),   # 1.29 on p0 A_R (was 48 on A_R = 1e-3)
        "s_int_band": (a.s_int_band.lo, a.s_int_band.hi), "s_int_long_chain": float(a.s_int_long_chain.lo),
        "s_int_readout_band": (a.s_int_readout_band.lo, a.s_int_readout_band.hi), "n_bin_incident_kz": n_bin_incident_kz,
        "mlae_depths": tuple(depths), "mlae_circuits_per_depth_per_bin": n_per_depth,
        "mlae_circuits_per_bin": circuits_per_bin,
        "mlae_lis_circuit_constant": lis_circuit_constant(m_top),
        "mlae_lis_branch_margin_sigma": lis_branch_margin(m_top, lis_n_per_depth),
        "mlae_lis_query_constant": c_lis, "mlae_lis_per_bin": per_bin_lis, "mlae_lis_queries_total": per_bin_lis * n_bin,
        "mlae_lis_circuits_per_depth_per_bin": lis_n_per_depth,
        "mlae_lis_dn_arm_yr": lis_dn_arm_s / SEC_PER_YR, "mlae_lis_campaign_serial_yr": lis_campaign_yr,
        "mlae_lis_campaign_over_horizon": lis_campaign_yr / horizon,
        "mlae_derived_bound_ok": derived_bound_ok, "mlae_author_prior_ok": prior_ok,
        "n_bin": n_bin, "n_bin_distinct_kz": n_bin_distinct_kz,
        "per_bin_single_depth_r13": per_bin_single_depth, "queries_total_single_depth_r13": per_bin_single_depth * n_bin,
        "mlae_overhead_vs_heisenberg": overhead, "queries_heisenberg_total": queries_heisenberg,
        "queries_total": queries, "base_circuit_s": base_circuit_s,
        "dn_arm_yr": dn_arm_s / SEC_PER_YR, "nucleation_point_days": nucl_s / SEC_PER_DAY,
        "mlae_circuits_total": n_circuits, "shot_overhead_s": t0,
        "dn_campaign_serial_yr": dn_campaign_yr, "nucleation_scan_serial_yr": nucl_scan_yr,
        "campaign_serial_yr": campaign_serial_yr, "horizon_yr": horizon,
        "campaign_over_horizon": campaign_over_horizon,
        "dn_points_in_horizon": dn_points_in_horizon, "fits_in_horizon_yr": fits_in_horizon_yr,
        # R25 slope, tiers and R9 exports
        "nucleation_point_days_single_time_r23": nucl_single_time_s / SEC_PER_DAY,
        "nucleation_shots_per_time": nucl_shots_per_time, "nucleation_early_steps": n_early,
        "nucleation_decrement_late": delta_2033, "nucleation_slope_shot_factor": nucl_shots_per_time * acc ** 2 * delta_2033,
        # finite-volume saddle (slab_saddle), ruling 2026-10-11
        "slab_action_over_t_tc": slab_tc["action_over_t"], "slab_decrement_tc": slab_tc["decrement"],
        "slab_reproduces_assumed_decrement": math.isclose(slab_tc["decrement"], delta_2033, rel_tol=0.02),
        "bubble_min_action_over_t_tc": slab_tc["bubble_min_action_over_t"], "slab_dominates": slab_tc["slab_dominates"],
        "lambda_over_mphi_thin_wall": slab_tc["lambda_over_mphi_thin_wall"],
        "slab_action_over_t_0p9tc": slab_09["action_over_t"], "decrement_ratio_0p9tc": decrement_ratio_09,
        "slab_decrement_ratio_0p9tc_record": slab_09["decrement"] / slab_tc["decrement"],
        # critical bubble on the periodic nucleation lattice (bubble_saddle), card RV1118-8a rev 3
        "bubble_action_over_t": bubble["action_over_t"], "bubble_decrement": bubble["decrement"],
        "bubble_reproduces_assumed_decrement": math.isclose(bubble["decrement"], delta_2033, rel_tol=0.02),
        "bubble_energy_over_continuum": bubble["energy_over_continuum"],
        "bubble_cubic_over_mphi32": bubble["cubic_over_mphi32"],
        "bubble_shots_factor_10pct": bubble["decrement"] / bubble_stiff["decrement"],
        "nucl_short_side_over_l_star_min": bubble["short_side_over_l_star_min"],
        "cylinder_over_l_star_min": bubble["cylinder_over_l_star_min"],
        "bubble_fits_nucleation_lattice": bubble["short_side_over_l_star_min"] > 1.0,
        "bubble_fits_cylinder": bubble["cylinder_over_l_star_min"] > 1.0,
        "nucl_omega_max_dt": bubble["omega_max_dt"], "nucl_lattice_matches_register": bubble["sites"] == v,
        "nucleation_shots_per_time_0p9tc": nucl_shots_per_time_09, "nucleation_point_days_0p9tc": nucl_s_09 / SEC_PER_DAY,
        # bath mixing band (words only)
        "bath_mixing_sweeps": (float(a.bath_mixing_sweeps.lo), float(a.bath_mixing_sweeps.hi)),
        "bath_mixing_sensitivity": mixing,
        "bath_prep_dominates_nucleation_shot": mixing["lo"]["prep_t"] > t_nucl_late,
        "nucleation_shot_t_with_prep_band": (mixing["lo"]["nucleation_shot_t"], mixing["hi"]["nucleation_shot_t"]),
        "nucleation_scan_yr_with_prep_band": (mixing["lo"]["nucleation_scan_yr"], mixing["hi"]["nucleation_scan_yr"]),
        "first_result_yr_with_prep_band": (mixing["lo"]["first_result_yr"], mixing["hi"]["first_result_yr"]),
        "nucleation_t_late_own_budget": t_nucl_late, "nucleation_t_early": t_nucl_early,
        "s_int_taken": s_int, "first_detection_sigma": n_sig, "first_points": n_first,
        "first_queries_per_point": first_queries, "first_circuits_per_point": first_circuits,
        "first_dn_point_days": first_dn_s / SEC_PER_DAY, "first_result_days": first_s / SEC_PER_DAY,
        "first_result_yr": first_s / SEC_PER_YR, "scan_plus_first_yr": scan_plus_first_yr,
        "first_label_register": int(a.label_register_first.lo),
        "first_workspace_left": workspace - int(a.label_register_first.lo),
        "campaign_shots_full_equiv": campaign_equiv, "first_shots_full_equiv": first_equiv,
        "campaign_serial_yr_check": dx["serial_yr"],
        **{k: dx[k] for k in ("t_per_shot", "t_depth_per_shot", "f_star", "floor_wall_s", "factories_for_1yr")},
        "baseline_ok": dx["baseline_ok"],
        "first_t_depth_per_shot": dx_first["t_depth_per_shot"], "first_f_star": dx_first["f_star"],
        "first_baseline_ok": dx_first["baseline_ok"],
        "first_dn_point_days_unborrowed": first_dn_unborrowed_s / SEC_PER_DAY,
        "meas_layers_2033": dm, "meas_layers_2033_first": dm_first, "reaction_depth_2033": d_react,
        "reaction_depth_2033_first": d_react_first, "f_star_reaction_2033": f_star_react,
        "f_star_reaction_2033_first": f_star_react_first,
        "first_result_yr_unborrowed": first_unborrowed_yr,
        # cards R4-ch08-N03 and N04 (2026-12-21): step-structure records next to the T-depth inputs
        "n_rot_per_step": n_rot_step, "t_depth_step_structure": d_struct,
        "t_depth_step_structure_over_input": (d_struct[0] / float(a.t_depth_2033.lo), d_struct[1] / float(a.t_depth_2033.hi)),
        "f_star_step_structure": (t_per_shot / d_struct[1], t_per_shot / d_struct[0]),
        "first_workspace_in_flight": ws_first, "first_t_depth_step_structure": d_struct_first,
        "first_t_depth_step_structure_over_input": (d_struct_first[0] / float(a.t_depth_2033_first.lo),
                                                    d_struct_first[1] / float(a.t_depth_2033_first.hi)),
        "first_f_star_step_structure": (t_per_shot / d_struct_first[1], t_per_shot / d_struct_first[0]),
        "first_result_unborrowed_over_borrowed": first_unborrowed_yr / (first_s / SEC_PER_YR),
        "first_result_yr_unborrowed_step_structure": first_unborrowed_struct_yr,
        "first_result_unborrowed_over_borrowed_step_structure": first_unborrowed_struct_yr / (first_s / SEC_PER_YR),
        "first_label_bits_for_bins": label_bits_for_bins, "first_label_bins": n_bin_incident_kz * int(a.lperp_sites.lo),
        "first_floor_wall_s": dx_first["floor_wall_s"], "first_factories_for_1yr": dx_first["factories_for_1yr"],
        "dn_point_floor_wall_s": dx_dn_point["floor_wall_s"],
        "dn_point_factories_for_1yr": dx_dn_point["factories_for_1yr"],
        "wall_first_result_s": first_s,
        "wall_campaign_s": campaign_serial_yr * SEC_PER_YR,
        # retired (E27, r23): machines_over_horizon 5.87 and machines_needed 6 (ceil); the report assumes one machine
        "t_per_shot_if_reduction_banked": _banked(t_per_shot, a.ct_reduction),
        "t_per_shot_if_reduction_banked_point": t_if_banked_point,
        "deepest_mlae_circuit_t": deepest_t, "headline_t": deepest_t, "base_circuit_t": t_per_shot,
        "deepest_circuit_s": deepest_t * gt + t0,
        # B2 construction, priced (2026-10-05)
        "n_fermion_modes": n_modes, "sector_modes": sector_modes, "mlae_reflection_t_per_iterate": refl_t,
        "mlae_reflection_fraction": refl_t / t_per_shot,
        "packet_t": pk_t, "slater_t": slater_t, "slater_fraction": slater_t / t_per_shot,
        "scalar_prep_t": scalar_prep_t, "fft_t": fft_t, "free_prep_t": sched["t_prep"], "r_free": r_free,
        "slater_dense_bound_t_r26": slater_dense_t, "t_A": t_a,
        "label_packets_t": label_pk_t, "label_packets_fraction": label_pk_t / t_per_shot,
        "first_m_top": m_first, "first_t_A": sched_first["t_a"], "first_deepest_t": sched_first["deepest"],
        "flag_contrast_p0": p0, "flag_contrast_var": contrast["var"], "flag_vacuum_background": contrast["delta"],
        "query_factor_contrast": 1.0 / p0 ** 2, "per_bin_unit_contrast_r26": per_bin_ideal,
        "c_prime_residual": c_prime,
        "prep_r1_m_max": sens_r1["m_max"], "prep_r1_m_top": sens_r1["m_top"],
        "prep_r1_dn_point_yr": sens_r1["dn_point_yr"], "prep_r1_first_dn_point_days": sens_r1["first_dn_point_days"],
        "prep_r1_dn_wall_ratio": sens_r1["dn_point_yr"] / (dn_arm_s / SEC_PER_YR),
        # the campaign with a dressing ramp at r = 1: the Delta-n points at depth 15 plus the undressed scan (2.6 yr)
        "prep_r1_campaign_serial_yr": n_dn * sens_r1["dn_point_yr"] + nucl_scan_yr,
        "prep_r02_m_top": sens_r02["m_top"], "prep_r02_dn_point_yr": sens_r02["dn_point_yr"],
        "prep_r02_first_dn_point_days": sens_r02["first_dn_point_days"],
        # B3/G2: headroom left at depth 33 for the unpriced ramp, in Trotter steps per application (< 1)
        "ramp_steps_left_at_depth33": ramp_steps_at_depth33,
        "prep_r_depth33_exceeds_envelope": float(a.envelope_2033.lo) / deepest_t - 1.0,
        # G4 fault / bias model
        "fault_prob_per_circuit": p_fault, "fault_bias_worst_A_R": bias_worst, "fault_scale_bias": p_fault,
        "fault_prob_for_bias_below_bin_sigma": p_fault_bin, "fault_prob_for_bias_below_first_sigma": p_fault_first,
        "epsilon_l_bias_bin": eps_l_bias_bin, "epsilon_l_bias_first": eps_l_bias_first,
        "idle_qubit_cycles_deepest": qubit_cycles, "idle_faults_at_box_epsilon_l": lam_idle_at_box,
        "epsilon_l_with_idle": eps_l_with_idle, "epsilon_l_with_idle_first_bias": eps_l_with_idle_first,
        "null_control_query_factor": null_control_factor, "first_result_null_yr": first_null_yr,
        "scan_plus_first_null_yr": scan_plus_first_null_yr, "campaign_null_yr": campaign_null_yr,
        "second_point_extra_days": second_point_extra_s / SEC_PER_DAY,
        "flag_contrast_p0_wall": p0_wall,
        "query_factor_contrast_wall_max": 1.0 / min(p0_wall.values()) ** 2,
        # B5 filtered-bath cost model
        "filtered_jump_t": jump_t, "bath_jumps_min": n_jumps_min, "bath_sweep_t": sweep_t,
        "bath_sweep_over_nucleation_circuit": sweep_t / t_nucl_late, "bath_sweeps_in_envelope": sweeps_in_envelope,
        "nucleation_t_with_dissipator": nucl_t_with_dissipator,
        "epsilon_l_required_base_circuit": eps_l_base,
        "epsilon_l_required_deepest_mlae_circuit": eps_l_deepest,
        "epsilon_l_quoted_base_circuit": float(a.eps_l_2033_base_quoted.lo),
        "epsilon_l_quoted_deepest_mlae_circuit": float(a.eps_l_2033_deepest_quoted.lo),
    }
    notes = (
        f"c_T derived here: {p['n_rot_site_step']} R_Z + {p['t_exact_scalar'] + p['t_exact_fermion']:g} T per site-step "
        f"(80 T at 7 T per Toffoli, before 2026-12-20); N_rot(base) = {p['n_rot_site_step']} x {p['site_steps']} = {p['n_rot_shot']}; "
        f"synthesized to the deepest MLAE circuit's budget, N_rot = {m_max} x ({p['n_rot_shot']} + {prep['rot_scalar']} + {prep['rot_slater']} + {prep['rot_packet']}) = {p['n_rot_budget']}; "
        f"eps_rot = {p['eps_rot']:.3e}; {p['t_rot']:.3f} T/rotation; c_T = {c_t:.1f} "
        f"(scalar {p['c_t_scalar']:.1f}, fermion {p['c_t_fermion']:.1f}); raw, no reduction banked.",
        f"m_max downward scan from m0 = {sched['m0']} (m: m T_A(m) + (m-1)/2 refl vs 1e9): "
        + "; ".join(f"{mi}: {ci:.5g} {'fits' if ok else 'over'}" for mi, ci, ok in iterations) + ".",
        f"m_max = {m_max}; estimator constant {c_est:.5g} ({'single depth' if single_depth else 'Suzuki LIS 1..' + str(m_top)}; "
        f"|Delta| < {branch_bound:.4f} needed for a single depth: author-adopted prior; no derived bound; "
        f"LIS sensitivity {c_lis:.5g}); "
        f"{per_bin_mlae:.4g}/bin; {queries:.4g} total over {n_bin} bins (the incident |k_z| > 0 on the 15-site axis; "
        f"SR-ch8-1 2026-11-09, was 8, then 100); cited to arxiv_1904_10246 and arxiv_2012_03348.",
        "Gibbs prep and the Lindblad dissipator (nucleation circuits) and the Delta-n dressing ramp are not priced; "
        f"headline = deepest circuit {deepest_t:.4g} T, a lower bound (printed '>~9.9e8').",
        f"A = U_evo U_pk U_vac; priced free preparation {sched['t_prep']:.3g} T per application (r_free "
        f"{r_free:.4f}: Slater {slater_t:.3g}, scalar {scalar_prep_t:.3g}, FFFT {fft_t:.3g}, packet {pk_t:.3g}); "
        f"reflections {refl_t:.3g} per iterate; flag contrast p0 {p0:.3f} (queries x {1 / p0 ** 2:.3g}); C' residual "
        f"{c_prime:.1e}; at r = 1, m_max {sens_r1['m_max']} (odd {sens_r1['m_top']}), "
        f"{sens_r1['dn_point_yr']:.3g} yr per campaign Delta-n point.",
        f"Bath: filtered jump {jump_t:.3g} T per unit Lindblad time; sweep over {n_jumps_min} jumps {sweep_t:.3g} T "
        f"({sweep_t / t_nucl_late:.2g} nucleation circuits); {sweeps_in_envelope:.2g} sweeps fit 1e9. Mixing band "
        f"{a.bath_mixing_sweeps.value} sweeps (heuristic): a nucleation shot would be {mixing['lo']['nucleation_shot_t']:.2g}-"
        f"{mixing['hi']['nucleation_shot_t']:.2g} T, the scan {mixing['lo']['nucleation_scan_yr']:.0f}-"
        f"{mixing['hi']['nucleation_scan_yr']:.0f} yr, the first result {mixing['lo']['first_result_yr']:.1f}-"
        f"{mixing['hi']['first_result_yr']:.0f} yr; words only, not priced.",
        f"Nucleation lattice {int(a.nucl_lz_sites.lo)}x{int(a.nucl_lperp_sites.lo)} periodic at a m_phi = "
        f"{float(a.nucl_a_mphi.lo):g} (bubble_saddle): critical bubble at alpha = {float(a.nucl_alpha.lo):g}, lattice energy "
        f"{bubble['energy_over_continuum']:.3f} of the continuum droplet, E_c/T = {bubble['action_over_t']:.1f} at lambda = "
        f"{float(a.nucl_lambda_over_mphi.lo)} m_phi (g = {bubble['cubic_over_mphi32']:.2f} m_phi^1.5) reproduces the decrement "
        f"{bubble['decrement']:.2e} (assumed {delta_2033:.1e}); a 10% higher barrier costs x{bubble['decrement'] / bubble_stiff['decrement']:.1f} "
        f"the shots; short side {bubble['short_side_over_l_star_min']:.2f} of the minimum periodic length "
        f"{L_STAR_MIN_MPHI:.2f}/m_phi (the cylinder {bubble['cylinder_over_l_star_min']:.2f}); omega_max dt = "
        f"{bubble['omega_max_dt']:.2f}; the second point at x{decrement_ratio_09:.2f} the decrement.",
        f"Record, saddle on 15x8 (slab_saddle): wall pair, S/T = {slab_tc['action_over_t']:.1f} at sigma = "
        f"{float(a.sigma_over_mphi2.lo)} m^2 reproduces the decrement {slab_tc['decrement']:.2e} (assumed {delta_2033:.1e}); "
        f"bubble minimum S/T {slab_tc['bubble_min_action_over_t']:.1f}; at 0.9 T_c the slab decrement is "
        f"x{slab_09['decrement'] / slab_tc['decrement']:.2f}. Second nucleation point {nucl_s_09 / SEC_PER_DAY:.0f} d.",
        f"Fault model: p_f {p_fault:.3f}; worst bias {bias_worst:.2g} in A_R; eps_l for bias < first-result sigma "
        f"{eps_l_bias_first:.2g} per T; idle qubit-cycles {qubit_cycles:.3g} -> {lam_idle_at_box:.3g} faults at the box "
        f"eps_l; {eps_l_with_idle:.2g} per location for 0.1 faults.",
        f"epsilon_l = {eps_l_base:.2e} base circuit, {eps_l_deepest:.2e} deepest MLAE circuit "
        f"({deepest_t:.3g} T); printed '<~3e-9' and '<~1e-10'.",
        f"Tiers: first result {first_s / SEC_PER_DAY:.0f} d (2 x 3-sigma Delta n at {first_dn_s / SEC_PER_DAY:.1f} d, "
        f"S_int = {s_int:g} from the free-fermion comparator on the 15-site axis at t_max (sint/scatter15.py; "
        f"{float(a.s_int_long_chain.lo):g} on the 800-site chain); nucleation slopes {nucl_s / SEC_PER_DAY:.1f} d and "
        f"{nucl_s_09 / SEC_PER_DAY:.0f} d at the two supercooled points); campaign "
        f"{campaign_serial_yr:.2f} yr, {campaign_over_horizon:.2f}x the horizon; scan + first result {scan_plus_first_yr:.2f} yr fits.",
        f"T-depth {a.t_depth_2033.value} per base circuit (factory.json), F* {dx['f_star'][0]:.1f}-{dx['f_star'][1]:.1f}: "
        "the 10-factory baseline is just fed at A = 10. The first result's ~7-qubit packet label comes from the "
        "10-qubit workspace, leaving A = 3; with the bath borrowed (A = 33) its T-depth is "
        f"{a.t_depth_2033_first.lo:.2g}, F* {dx_first['f_star'][1]:.1f}; without, F* {dx_first['f_star'][0]:.1f} and the "
        f"first result is depth-bound at {first_unborrowed_yr:.2f} yr (NEEDS_AUTHOR).",
    )
    # hard_ops band: (deepest Delta-n circuit, counted; nucleation circuit with the dissipator, a lower-end estimate)
    return Result(era="2033", lq=(lq, lq), hard_ops=(deepest_t, nucl_t_with_dissipator), breakdown=breakdown,
                  intermediates=inter, shots=(n_circuits, n_circuits),
                  wall_time_s=(dn_arm_s, dn_arm_s), epsilon_l=(eps_l_deepest, eps_l_base), notes=notes)


def model(a: Assumptions, era: str) -> Result:
    """Return the Result for '2028' | '2033'. The chapter has no co-design instance."""
    if era == "2028":
        return _model_2028(a)
    if era == "2033":
        return _model_2033(a)
    if era in ERAS:
        raise ValueError("Ch. 8 quotes no codesign instance; the interim scalar-fermion variant "
                         "is an INSTANCE_ROWS row under 2028")
    raise ValueError(f"unknown era {era!r}")


PUBLISHED = {
    "2028": Published(lq=(174, 174), hard_ops=(9.0e5, 9.0e5),
                      src=f"{TEX}:2028 box ('174', '>~9.0e5'): c_T 1245.1 x 36 x 20 = 8.965e5 at 4 T per AND (9.095e5 at 7 T), unreduced (RV1118-8d, "
                          "2026-11-18; was 2.8e5 = 9.095e5 / 3.3, the assumed reduction now quoted only in the Algorithm development list)",
                      rel_tol=0.05),
    "2033": Published(lq=(1000, 1000), hard_ops=(9.9e8, 1.3e10),   # 9.855e8 at 4 T per AND (S_0 at 7 T)
                      src=f"{TEX}:2033 box ('1000', '>~9.9e8 T at depth 33 (longest MLAE circuit, m = m_max); one "
                          "application of A 3.0e7 T'). Exact 33 x 2.9840e7 + 16 x 4.5386e4 = 9.855e8 at 4 T per AND, S_0 "
                          "at 7 T (was 33 x 3.0056e7 + 16 x 7.42e4 = 9.930e8 at 7 T, until 2026-12-20; G2 2026-10-04; B2 "
                          "free preparation and reflections priced 2026-10-05, was 9.763e8). Upper end: the same box, "
                          "'nucleation circuit with a dissipative step per Trotter step: >~1.3e10 T' "
                          "(RV1118-8b; 2.63e7 + 100 x 1.32e8 = 1.32e10; RV1118-8b-mark)",
                      rel_tol=0.05),
}


def INSTANCE_ROWS(a, era, r):
    """Rows for resources.json: [(label, (lq_lo, lq_hi), (t_lo, t_hi), {extra}), ...]."""
    base = dict(t_bound=None, conditional=False, codesign=False, reconciled=False)
    if era == "2028":
        i = r.intermediates
        return [
            (r"scalar bubble $6^2$", r.lq, r.hard_ops,
             dict(base, reconciled=True,
                  note=f"{TEX}:130 prints 9.0e5 = 1245.1 x 36 x 20 (4 T per AND), unreduced (RV1118-8d; c_T derived here, R12; "
                       "slope times 10 and 20 steps, ruling 2026-10-11). Second-order field-basis product with the "
                       "same counts, readout in the field basis (ruling 2026-12-19, after the explicit circuit)")),
            (r"family $8^2$, $N_\phi{=}8$", (i["family_8x8_nphi8_lq"],) * 2,
             (i["family_8x8_nphi8_t_raw"],) * 2, dict(base, note="Family row at N_phi = 8 (ruling 2026-12-19, H. Lamm; the chapter "
                                                      "prints the 222 LQ, not the T count): 222 LQ, 4.7e5 T at 12 steps, unreduced. The eight field "
                                                      "values are 0.96 apart against a site width of 0.53 and the first oscillator "
                                                      "gap is 8.6% low. Replaces the N_phi = 4 row (158 LQ, 1.9e5 T), a gate "
                                                      "count only with a 61% first-gap error, kept as superseded_family_8x8_nphi4_*")),
            (r"family $8^2$, $N_\phi{=}16$", (i["family_8x8_nphi16_lq"],) * 2,
             (i["family_8x8_nphi16_t_raw"],) * 2, dict(base, note="r16 record (the chapter prints the 286 LQ, not the T count): 286 LQ, 9.6e5 T at 12 steps at 4 T per AND (9.7e5 at 7 T, until 2026-12-20), unreduced (AUD1121-3; was 2.9e5)")),
            # the interim 4^2 scalar+Wilson variant was removed from the chapter text (2026-10-08);
            # its intermediates are kept below as a record and are no longer published
        ]
    if era == "2033":
        return [(r"wall scattering $15{\times}8$", r.lq, r.hard_ops,
                 dict(base, reconciled=True, conditional=True,
                      note=f"{TEX}:2033 box: deepest MLAE circuit 33 x 2.9840e7 + 16 x 4.5386e4 = 9.855e8 T at 4 T per AND, "
                           "S_0 at 7 T (9.930e8 at 7 T, until 2026-12-20; G2; B2 free "
                           "preparation and reflections priced), a lower bound: dressing ramp unpriced (B2/B3)"))]
    return []


if __name__ == "__main__":
    a = Assumptions()
    for era in PUBLISHED:
        r = model(a, era)
        print(era, "LQ", r.lq, "T", r.hard_ops, "breakdown", r.breakdown_total())
        for k, v in r.intermediates.items():
            print(f"   {k:40s} {v}")
