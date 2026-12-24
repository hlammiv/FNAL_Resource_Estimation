# First-quantized nuclei with A >= 12 as the Ch. 2 2033 benchmark: scoping study

Prepared 2026-11-12 for the accepted card on the 2033 instance of `app01_neutrino_nucleus.tex`.
Nothing in the paper, in `estimates/` or in the tests was changed. Everything here is new and lives in this folder.

Recount of 2026-12-23. The counts below use the report convention of 2026-12-20, 4 T per AND. The first version counted
7 T per Toffoli and charged compute and uncompute separately. Now a compute and uncompute pair is one AND whose uncompute
is measured and free, an in-place Toffoli is one AND, and Toffolis derived from published T counts keep the 4 T of their
source, because no split into compute and uncompute is printed there. Registers, rotations, step counts and shots did not
change. `VERIFICATION.md` checked the first version and its T counts are at 7 T per Toffoli. Its verdicts on algebra,
registers and assumptions stand.

Question. Should the 2033 benchmark be a first-quantized nucleus with A >= 12 (12C, 16O or 40Ar on an 8^3 lattice)
instead of the occupation-mode triton on 6^3?

## 0. Result

Short answer: not as a replacement. A first-quantized 12C on 8^3 fits the register and the per-shot T target, and its
campaign is within or near the five-year window, but only under three inputs that nobody has computed. 40Ar does not fit.
The first-quantized triton is far smaller than the present one and leaves the 1000-qubit class entirely.

| instance, method | LQ | T per shot (deepest circuit) | first result | campaign | fits 1000 LQ | fits 1e9 T | fits 5 yr | the verdict hinges on |
|---|---|---|---|---|---|---|---|---|
| 3H 6^3, occupation modes (current box) | 909 | 2.07e8 | 9.3 d | 250 d | yes | yes | yes | nothing assumed; 864 of the 909 qubits are an encoding choice |
| 3H 8^3, first quantized, PF2 | 48 | 2.61e7 | 2.1 d | 49.3 d | yes | yes | yes | nothing assumed; the 2^20-rotation loader is 98% of the count |
| 3H 6^3, first quantized, PF2 | 48 | 2.67e7 | 2.1 d | 50.1 d | yes | yes | yes | same; the mod-6 Fourier step is a bound, not a circuit |
| 12C 8^3, PF2, calibrated step | 160 | 2.01e8 | 37.3 d | 2.4 yr | yes | yes | yes | the Trotter step (triton-calibrated; the rigorous bound gives 1.17e10 T). Then overlap^2 >= 0.04 |
| 12C 8^3, GQSP | 223 | 1.10e8 | 80.1 d | 5.1 yr | yes | yes | near | overlap^2 >= 0.10 at a 4.44 MeV gap |
| 16O 8^3, PF2, calibrated step | 208 | 2.64e8 | 49.0 d | 3.2 yr | yes | yes | yes | the Trotter step, then overlap^2 >= 0.05 |
| 16O 8^3, GQSP | 275 | 1.42e8 | 100.2 d | 6.4 yr | yes | yes | near | overlap^2 >= 0.13 at a 6.05 MeV gap |
| 40Ar 8^3, PF2, calibrated step | 496 | 7.71e9 | 3.9 yr | 92.2 yr | yes | no | no | the 1.46 MeV gap; no overlap rescues it |
| 40Ar 8^3, GQSP | 589 | 3.25e9 | 7.0 yr | 163.5 yr | yes | no | no | the 1.46 MeV gap; needs gap near 8 MeV and overlap^2 >= 0.5 together |

Baseline for the A >= 12 rows: chapter Hamiltonian with C_t != C_s and the three-body contact, species-labeled registers,
mean-field overlap squared 0.1, gap equal to the physical first excited state, charge correlator at the chapter's three
times and tolerances, serial shots on one machine at 1 us per T. "T per shot" is the deepest complete circuit: one
successful preparation attempt, insertion and controlled evolution to tau = 0.20 MeV^-1. Wall times also count the
rejected preparation attempts. "near" means within 3x of the target, as in the report.

The three assumptions that matter most:

1. **Mean-field overlap (assumed 0.1, plausible 1e-3 to 0.5).** The campaign wall scales roughly as 1/overlap^2. 12C
   needs overlap^2 >= 0.04 (product formula) or 0.10 (GQSP) for five years. At 0.01 the A >= 12
   campaigns take 16 yr (12C, product formula) to centuries. No value for this lattice contact model exists.
2. **Product-formula step (assumed, calibrated on the triton).** The step is the chapter's measured triton step scaled
   by sqrt(3/A). The rigorous bound of the source paper needs 54 times more steps, which puts 12C at 1.2e10 T per
   shot. The GQSP rows do not use this assumption.
3. **Gap of the finite-volume model (assumed equal to the physical first excited state).** The filter length scales as
   1/gap. Leading-order pionless EFT finds no 16O that is stable against breakup into four alphas (arXiv:1701.06516),
   so the gap in this model may be set by cluster thresholds in an 11.2 fm box and could be near 1 to 2 MeV. At 1 MeV
   the 12C campaign takes 11 yr (product formula) or 23 yr (GQSP).

What could not be settled: whether the contact model binds 12C or 16O at all with the triton couplings; the overlap;
the Trotter error for A >= 12; a compiled circuit for any of the new pieces; T-depth. There is also no exact classical
reference for A >= 12 on 8^3, so the benchmark would lose the check against "the exact finite-volume model" that both
present boxes rely on.

Recommendation: **present both.** Keep the triton as the validated 2033 box. State next to the 909 that a
first-quantized layout of the same calculation needs 48 logical qubits and 2.6e7 T on 8^3 (or on 6^3), so the register
is visibly a choice. Give 12C on 8^3 as a scoped extension in the post-2033 paragraph, with its assumptions named.
A 12C box would carry: 160 LQ (120 system, 40 workspace); 2.0e8 T per shot, of which the filter is 1.9e8 and the
evolution 5.2e6; 4.6e8 T expected per accepted shot; first result 7,012 accepted shots, 3.2e12 T, 37 d; campaign
164,424 accepted shots, 7.5e13 T, 2.4 yr; eps_l <= 5.0e-10. The GQSP variant: 223 LQ, 1.1e8 T per shot, 9.9e8 T
expected per accepted shot, 80 d, 5.1 yr, eps_l <= 9.1e-10.

A side finding for line 221 of the chapter. The "about 500 qubits and 3e7 T" for argon is Table 5 of arXiv:2507.22814:
4 T per Toffoli, t = 0.062 MeV^-1, error 0.1, SU(4) contacts. In the report convention the same point is 3.4e7 T. At
the chapter's tau = 0.20 with spin-dependent contacts the evolution alone is 1.2e8 T on 589 LQ.

## 1. Register

System register. Eq. (5) of arXiv:2507.22814 gives (3m+2) A qubits: 132, 176 and 440 for 12C, 16O and 40Ar at m = 3.
This study uses a species-labeled register instead: protons sit in registers 0..Z-1 and neutrons in Z..A-1, each species
is antisymmetrized on its own, and the isospin qubit is dropped. That gives (3m+1) A = 120, 160 and 400. The chapter
Hamiltonian never changes a particle's isospin label in this form (section 3(i)), and `spin_contact_check.py` confirms
that the labeled spectrum equals the one-proton sector of the fully antisymmetrized one (24 states, difference 1e-13).
The reason to do this is the observable, not the 2 A qubits (section 3(iv)).

| instance | method | system | workspace | total | share of 1000 |
|---|---|---|---|---|---|
| 3H 8^3 | PF2 | 30 | 18: 3 pair flags, 8 equality ladder, 5 AND chain, 1 synthesis, 1 Hadamard | 48 | 5% |
| 3H 8^3 | GQSP | 30 | 74: 65 block encoding and phase gradients (Eq. (132)), 9 second selection | 104 | 10% |
| 12C 8^3 | PF2 | 120 | 40: 24 occupancy counters, 8 ladder, 5 AND chain, 3 synthesis, Hadamard, filter | 160 | 16% |
| 12C 8^3 | GQSP | 120 | 103: 85 block encoding and phase gradients, 18 second selection register and flags | 223 | 22% |
| 16O 8^3 | PF2 | 160 | 48 | 208 | 21% |
| 16O 8^3 | GQSP | 160 | 115 | 275 | 28% |
| 40Ar 8^3 | PF2 | 400 | 96 | 496 | 50% |
| 40Ar 8^3 | GQSP | 400 | 189 | 589 | 59% |
| 12C 6^3 | PF2 | 120 | 40 | 160 | 16% |

The Slater-determinant step needs Z-1 and N-1 ancillas (arXiv:2509.07279); these reuse the counter qubits. With the
Eq. (5) register the totals are 235, 291 and 629 (GQSP). No instance comes near 1000 logical qubits. 12C on 6^3 has the
same register as on 8^3, because 6 sites also need 3 bits. It is not informative beyond that: the Fourier step mod 6
has no power-of-two circuit and is counted here only as a bound (about twice the T per step).

## 2. Evolution cost from the published lemmas

### 2a. Check: Table 5 of arXiv:2507.22814

`spagnoli_lemmas.py` implements Lemmas 1 and 3, Theorems 2 to 5, Appendix A and the norms of Appendix C in the paper's
own convention. Ratios to the published value are in parentheses.

| method | A | T at t_cross: ours / paper | LQ: ours / paper | T at t_dw: ours / paper | LQ: ours / paper |
|---|---|---|---|---|---|
| PF2 | 16 | 1.88e+09 / 1.3e+09 (1.44) | 207 / 196 | 1.13e+08 / 8.2e+07 (1.38) | 201 / 190 |
| PF2 | 40 | 3.53e+10 / 3.3e+10 (1.07) | 427 / 416 | 2.22e+09 / 2.1e+09 (1.05) | 423 / 410 |
| QSP | 16 | 6.98e+07 / 7e+07 (1.00) | 234 / 235 | 1.11e+07 / 1.12e+07 (0.99) | 233 / 234 |
| QSP | 40 | 4.01e+08 / 4e+08 (1.00) | 499 / 500 | 6.4e+07 / 6.4e+07 (1.00) | 497 / 498 |
| GQSP | 16 | 3.74e+07 / 3.75e+07 (1.00) | 235 / 235 | 5.93e+06 / 5.99e+06 (0.99) | 234 / 234 |
| GQSP | 40 | 2.11e+08 / 2.11e+08 (1.00) | 500 / 500 | 3.37e+07 / 3.38e+07 (1.00) | 498 / 498 |

- QSP and GQSP: T counts agree to 1%. GQSP qubit counts agree exactly. QSP is one qubit low because the paper prints
  the GQSP count for both.
- Product formula: the potential term alone gives 0.96 and 0.98 of the published totals at
  t_dw (A = 16, 40), so the published kinetic contribution must be small. With T_DIAG = 8 b (2m-1)/2 as printed in
  Eq. (19) the totals come out 5% to 44% high. With T_DIAG = 4 b w_H and w_H = 1, the smallest value Lemma 6 allows,
  the ratios are 1.07 and 1.00 at t_dw and 1.10 and 1.01 at t_cross. The
  paper does not say which was used. Our product-formula qubit count is 11 to 13 above the published one and we could
  not find the cause.
- The published qubit counts use 3m A system qubits, without the spin and isospin qubits of Eq. (5). That is the
  410 against 440 puzzle noted in `ch2_M1_encoding_lit.md`.

The kinetic discrepancy does not enter the results below. This study does not use the phase-kickback kinetic step.

### 2b. Published SU(4) lemmas in the report convention

Evolution only, uncontrolled, SU(4) couplings of the paper, tau = 0.20 MeV^-1, error 0.00731. Toffoli-derived T counts
keep the 4 T per Toffoli of the source and each rotation costs c_T = 1.15 log2(1/eps_rot) + 9.2 with eps_rot = sqrt(1e-2/N_rot). The
product-formula step count is the paper's bound, Eq. (54) with alpha_2 of Eq. (217). Register with the Eq. (5) system.

| A | PF2 steps (bound) | PF2 T/step | PF2 T | PF2 LQ | GQSP queries | GQSP T/query | GQSP T | GQSP LQ |
|---|---|---|---|---|---|---|---|---|
| 12 | 23132 | 5.18e+04 | 1.20e+09 | 199 | 3461 | 3368 | 1.17e+07 | 216 |
| 16 | 26711 | 9.97e+04 | 2.66e+09 | 245 | 4607 | 4234 | 1.95e+07 | 268 |
| 40 | 42233 | 1.16e+06 | 4.92e+10 | 513 | 11483 | 9506 | 1.09e+08 | 581 |
  paper point A=16 t=0.0618 eps=0.1: PF2 1.14e+08 (paper conv. 1.13e+08), GQSP 5.96e+06 (paper conv. 5.93e+06)
  paper point A=40 t=0.0624 eps=0.1: PF2 2.24e+09 (paper conv. 2.22e+09), GQSP 3.38e+07 (paper conv. 3.37e+07)

The bound-based product formula exceeds 1e9 T already for 12C. GQSP is 2e7 to 2e8 T.

## 3. What the paper leaves out and the chapter needs

### (i) Spin-dependent two-body contact, C_t != C_s

Appendix E of the paper writes the pair term as delta_ij (C_0 + C_1 sigma_i.sigma_j), notes that these terms no longer
commute, and leaves the count to future work. With Cbar = (C_t+C_s)/2 = -87.911 MeV and dC = (C_t-C_s)/2 = -5.715 MeV
the pair term is delta_ij (Cbar + dC SWAP_ij), where SWAP exchanges the two spin qubits.

Construction. On an allowed state a site holds at most four nucleons. For three or four on one site the pair SWAPs sum
to zero (total spin 1/2 or 0). So the interaction equals

    V = sum_i g(n_i) + dC sum_(i<j) e_ij SWAP_ij,   g(n) = Cbar n/2 + D n(n-1)/6,

where n_i counts the other particles on particle i's site and e_ij = delta_ij [n_i = 1] selects pairs that are alone
on their site. All terms of this form commute, so a potential layer is exact, as in the chapter's occupation circuit.
`spin_contact_check.py` verifies: equality with the non-commuting form on antisymmetric states (1e-14); zero
commutators between the exclusive terms on the full space (the plain pair terms give 0.41); the on-site energies
C_t (x3), C_s (x3), 3 Cbar + D (x4), 6 Cbar + 4 D, identical to the chapter's 22 Pauli terms in
`2033_model_study/triton_resources.json`; and the two-qubit identity
exp(-i th SWAP) = e^(-i th) B^dag diag(1,1,1,e^(2 i th)) B with B = (H x 1) CNOT.

Circuit for one controlled layer, A particles, P = A(A-1)/2 pairs, dm = 9 coordinate bits:

1. For each pair, test equality of the coordinates (dm CNOTs and one C^dm X) and add the flag into the 2-bit counters
   n_i and n_j. Uncompute the flag.
2. Three controlled Walsh phases on each counter apply g(n_i): 6 A rotations.
3. For each pair, recompute the flag, map the spin singlet to |11> with B, take the AND of (flag, n_i = 1, both spin
   bits, Hadamard control) and rotate it: one rotation per pair.
4. Uncompute the counters with a third sweep.

Count: P (3 (dm-1) + 9) ANDs and P + 6 A rotations per layer, at 4 T per AND with measured uncomputes at 0 T. Per
pair these are three flags of dm-1 ANDs, four counter increments in place and one five-AND chain. This is O(A^2) where Lemma 3 is O(A^3), and it includes the three-body contact. Per layer:
2,178 ANDs for 12C, 3,960 for 16O, 25,740 for 40Ar. Status: construction-level count, verified algebra, no compiled circuit.

Trotter error. With exact layers the only error is between T and V. We extend alpha_2 of Eq. (217) to this
interaction (C -> Cbar plus |dC| terms for doubly and triply occupied sites) and use the hopping dispersion's largest
single-particle kinetic energy, 12 t. This is our extension and has not been reviewed.

Block encoding (GQSP route). The paper block-encodes the diagonal part with C = C_0 - C_1 and leaves the SWAP part
open. We use an LCU over pairs: select a second particle with a second unary register and swap network, compare
coordinates, apply the spin SWAP when they match and a sign-averaged identity otherwise. Bounds: one-norm
|dC| A(A-1)/2 (377, 686, 4458 MeV for 12C, 16O, 40Ar), added to A (6 t + (3|Cbar| + 4 D)/2) = 449.3 A MeV; extra
SELECT cost 2(A-1)(dm+2) + 2(dm-1) + 5 ANDs plus a second PREPARE. The total norm is 5768, 7874 and 22428 MeV. We
did not construct this SELECT gate by gate or verify that it stays self-inverse. The count is a bound by construction
sketch.

### (ii) Three-body contact as the chapter uses it

The chapter's term D sum over on-site triples is the paper's V_3 with G = D. In the product-formula route it is the
D n(n-1)/6 part of g(n) above and adds no gates. In the GQSP route it is inside the paper's potential block encoding
(Lemma 5), norm included above. D = 126.954 MeV was fitted to the triton in the 6^3 box. It is not refitted for
A >= 12 or for 8^3, and nothing here says what binding energies it gives there.

### (iii) Kinetic term

The chapter uses nearest-neighbor hopping, evolved exactly in momentum space. The paper uses a q^2 dispersion by
squaring and phase kickback. We keep the chapter's Hamiltonian. On 8 sites cos(2 pi p/8) has four Walsh terms, so one
controlled kinetic layer costs, per coordinate, two exact QFT_8 (each two controlled-S, 6 T, and one controlled-T,
3 rotations) and 8 rotations: 14 rotations and 12 T. The Fourier transforms are not controlled.

### (iv) Ground-state preparation

The chapter's triton is loaded from a classical wavefunction with no filter and no overlap assumption. That is not
possible for A >= 12. We use:

- Mean-field state. One Slater determinant per species, antisymmetrized with the recursive algorithm of Rule et al.
  (arXiv:2509.07279, Quantum 10, 2056): n(n+1)/2 uses of the orbital unitaries and n(n-1)/2 of their inverses,
  n(n-1)/2 controlled swaps with a C^k X, and n^2 - 4n + 3 rotations, for n = Z and n = N. Each orbital unitary is
  counted as a real-amplitude loader on the 9 spatial qubits, 511 rotations. Cost: 9e5 T (12C), 1.6e6 (16O),
  1.1e7 (40Ar). This is under 1% of every per-shot count. The antisymmetrization of composite states in
  arXiv:2512.16138 was not needed.
- Filter to the correlated ground state. Assumed overlap squared gamma^2 = 0.1 and gap = 4.44, 6.05, 1.46 MeV (the
  physical first excited states of 12C, 16O, 40Ar, used as proxies). Assumed residual excited weight 1e-3. Assumed
  that E_0 is known to much better than the gap from classical lattice Monte Carlo; a quantum energy estimate is not
  counted.
  - Product-formula route: rodeo filter (arXiv:2009.04092) with Gaussian times of rms 3/gap. Each cycle halves the
    excited weight, 14 cycles, total controlled evolution 33.6/gap (7.6 MeV^-1 for 12C, 38 times the response
    evolution). A rejected attempt stops at its first failed cycle, after 2.0 cycles on average. The cycle factor is
    the published one; the schedule is ours and is not optimized.
  - GQSP route: eigenstate filter of Lin and Tong (arXiv:1910.14596, Lemma 2), degree 2 l with
    l = sqrt(2) lambda ln(2/eps_f)/gap. That is 19,276 walk steps for 12C against 2,330 for the evolution. It has one
    flag at the end, so a rejected attempt costs the full filter.
- Attempts per accepted shot: 1/gamma^2 = 10. Amplitude amplification and a staged filter with early rejection would
  lower this and are not counted.

The filter is 97% of the 12C per-shot count in the product-formula route and 88% in the GQSP route. Preparation,
not evolution, decides every A >= 12 verdict.

### (v) Response measurement and shots

Same observable, times and tolerances as the chapter: Re and Im of the normalized charge correlator at tau = 0.05,
0.10, 0.20 MeV^-1, Hadamard test, first result at tau = 0.10 to +-0.05 (7,012 shots), campaign of six estimates at
+-0.02 (164,424 shots). The momentum is q = 2 pi/(8a) = 110.7 MeV. On 8 sites e^(i q x) is a T, an S and a Z gate.

The register layout matters here. With species-labeled registers J = (1/Z) sum_p e^(i q x_p) is an average of Z
unitaries, sampled classically as in the 2028 benchmark, and the shot counts are the chapter's. With the fully
antisymmetrized register of Eq. (5), J needs the projector (1 + tau_z)/2 on every particle. Its LCU norm is A/Z per
insertion, so the same absolute tolerance needs (A/Z)^4 times the shots: 16 for 12C and 16O, 24 for 40Ar. The 12C GQSP
campaign would then take 83 yr. We could not remove this factor inside the Eq. (5) layout.

Shots counted here are accepted shots. The chapter subtracts a classically computed elastic pole. No such reference
exists for A >= 12, so the deliverable would be the full correlator only.

### (vi) Logical error rate

eps_l <= 0.1/N_T at the deepest circuit: 3.8e-9 for the first-quantized triton, 5.0e-10 (12C, product formula),
9.1e-10 (12C, GQSP), 3.8e-10 and 7.0e-10 for 16O, 1.3e-11 and 3.1e-11 for 40Ar. The current triton needs 4.8e-10.

## 4. Per-shot counts and wall times

Report time model: 1 us per T plus 0.1 ms per attempt, one machine, serial shots. No T-depth is derived, as in the
chapter, so every wall time is a lower bound. The qubitized circuits are sequential and may not be able to use ten
factories; the report quotes F* of 1 to 50 for such circuits.

"cal." is the calibrated step, "bound" the rigorous one. "eq5" rows use the fully antisymmetrized register and show
the (A/Z)^4 shot factor. T/step is one second-order step (PF2) or one walk step (GQSP).

| instance | method | encoding | LQ | T/step | T evol (0.20) | T filter/attempt | T deepest circuit | E[T]/accepted shot | campaign shots | first result | campaign | eps_l | fits 1e9 T | fits 5 yr |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3H 8^3 | PF2 cal. | labeled | 48 | 3568 | 3.57e+05 | 0.00e+00 | 2.61e+07 | 2.61e+07 | 1.64e+05 | 2.1 d | 49.3 d | 3.8e-09 | yes | yes |
| 3H 6^3 | PF2 cal. | labeled | 48 | 9783 | 9.79e+05 | 0.00e+00 | 2.67e+07 | 2.67e+07 | 1.64e+05 | 2.1 d | 50.1 d | 3.7e-09 | yes | yes |
| 3H 8^3 | PF2 bound | labeled | 48 | 3627 | 1.96e+07 | 0.00e+00 | 4.58e+07 | 4.58e+07 | 1.64e+05 | 2.9 d | 71.6 d | 2.2e-09 | yes | yes |
| 3H 8^3 | GQSP | labeled | 104 | 2201 | 1.25e+06 | 0.00e+00 | 2.70e+07 | 2.70e+07 | 1.64e+05 | 2.1 d | 50.4 d | 3.7e-09 | yes | yes |
| 12C 6^3 | PF2 cal. | labeled | 160 | 5.29e+04 | 1.06e+07 | 4.01e+08 | 4.12e+08 | 9.42e+08 | 1.64e+05 | 76.0 d | 4.9 yr | 2.4e-10 | yes | yes |
| 12C 8^3 | PF2 cal. | labeled | 160 | 2.57e+04 | 5.16e+06 | 1.95e+08 | 2.01e+08 | 4.62e+08 | 1.64e+05 | 37.3 d | 2.4 yr | 5.0e-10 | yes | yes |
| 12C 8^3 | PF2 bound | labeled | 160 | 2.78e+04 | 3.02e+08 | 1.14e+10 | 1.17e+10 | 2.66e+10 | 1.64e+05 | 5.9 yr | 137.7 yr | 8.5e-12 | no | no |
| 12C 8^3 | GQSP | labeled | 223 | 5020 | 1.17e+07 | 9.72e+07 | 1.10e+08 | 9.93e+08 | 1.64e+05 | 80.1 d | 5.1 yr | 9.1e-10 | yes | near |
| 16O 8^3 | PF2 cal. | labeled | 208 | 3.95e+04 | 9.14e+06 | 2.53e+08 | 2.64e+08 | 6.09e+08 | 1.64e+05 | 49.0 d | 3.2 yr | 3.8e-10 | yes | yes |
| 16O 8^3 | PF2 bound | labeled | 208 | 4.24e+04 | 5.30e+08 | 1.47e+10 | 1.53e+10 | 3.44e+10 | 1.64e+05 | 7.6 yr | 178.2 yr | 6.6e-12 | no | no |
| 16O 8^3 | GQSP | labeled | 275 | 6237 | 1.98e+07 | 1.21e+08 | 1.42e+08 | 1.24e+09 | 1.64e+05 | 100.2 d | 6.4 yr | 7.0e-10 | yes | near |
| 40Ar 8^3 | PF2 cal. | labeled | 496 | 1.81e+05 | 6.64e+07 | 7.63e+09 | 7.71e+09 | 1.77e+10 | 1.64e+05 | 3.9 yr | 92.2 yr | 1.3e-11 | no | no |
| 40Ar 8^3 | PF2 bound | labeled | 496 | 1.90e+05 | 3.76e+09 | 4.32e+11 | 4.36e+11 | 9.99e+11 | 1.64e+05 | 221.5 yr | 5194.5 yr | 2.3e-13 | no | no |
| 40Ar 8^3 | GQSP | labeled | 589 | 1.37e+04 | 1.23e+08 | 3.12e+09 | 3.25e+09 | 3.14e+10 | 1.64e+05 | 7.0 yr | 163.5 yr | 3.1e-11 | no | no |
| 12C 8^3 | GQSP | eq5 | 235 | 5021 | 1.17e+07 | 9.72e+07 | 1.11e+08 | 1.00e+09 | 2.63e+06 | 3.5 yr | 83.1 yr | 9.0e-10 | yes | no |
| 16O 8^3 | GQSP | eq5 | 291 | 6239 | 1.98e+07 | 1.21e+08 | 1.44e+08 | 1.26e+09 | 2.63e+06 | 4.4 yr | 104.4 yr | 7.0e-10 | yes | no |
| 40Ar 8^3 | GQSP | eq5 | 629 | 1.37e+04 | 1.23e+08 | 3.12e+09 | 3.26e+09 | 3.15e+10 | 4.01e+06 | 170.5 yr | 4000.3 yr | 3.1e-11 | no | no |
| 3H 6^3 occupation (current) | PF2 | charge | 909 | 1.8e6 | 1.8e8 | none | 2.07e8 | 2.07e8 | 1.64e+05 | 9.3 d | 250.0 d | 4.8e-10 | yes | yes |

For the first-quantized triton the loader is 2.57e7 of the 2.61e7 T. One evolution step costs 3.6e3 T (136 rotations,
31 ANDs, 108 T) against 1.8e6 T in the occupation circuit. Within 1e9 T the first-quantized triton could run
2.7e5 steps, tau = 546 MeV^-1.

## 5. Sensitivity of the verdict

Campaign wall in years, with the per-shot T of the deepest circuit in parentheses. Rows are the assumed overlap
squared, columns the assumed gap in MeV. The third column is the baseline gap.

12C PF2 (calibrated steps)
| overlap^2 | gap 1.0 | gap 2.0 | gap 4.44 | gap 8.0 |
|---|---|---|---|---|
| 0.9 | 2.4 (4.45e+08) | 1.2 (2.23e+08) | 0.54 (1.02e+08) | 0.3 (5.86e+07) |
| 0.5 | 4.3 (7.03e+08) | 2.1 (3.50e+08) | 0.96 (1.58e+08) | 0.54 (8.95e+07) |
| 0.2 | 7 (8.32e+08) | 3.5 (4.13e+08) | 1.6 (1.87e+08) | 0.88 (1.05e+08) |
| 0.1 | 11 (8.97e+08) | 5.3 (4.45e+08) | 2.4 (2.01e+08) | 1.3 (1.13e+08) |
| 0.01 | 73 (1.09e+09) | 36 (5.41e+08) | 16 (2.43e+08) | 9.2 (1.36e+08) |
| 0.001 | 6.9e+02 (1.35e+09) | 3.4e+02 (6.70e+08) | 1.5e+02 (3.01e+08) | 87 (1.68e+08) |

12C GQSP
| overlap^2 | gap 1.0 | gap 2.0 | gap 4.44 | gap 8.0 |
|---|---|---|---|---|
| 0.9 | 1.5 (2.64e+08) | 0.77 (1.38e+08) | 0.37 (6.90e+07) | 0.22 (4.38e+07) |
| 0.5 | 3.6 (3.55e+08) | 1.8 (1.83e+08) | 0.85 (8.94e+07) | 0.49 (5.51e+07) |
| 0.2 | 10 (4.12e+08) | 5.3 (2.12e+08) | 2.4 (1.02e+08) | 1.4 (6.23e+07) |
| 0.1 | 23 (4.46e+08) | 11 (2.29e+08) | 5.1 (1.10e+08) | 2.9 (6.64e+07) |
| 0.01 | 2.8e+02 (5.45e+08) | 1.4e+02 (2.78e+08) | 63 (1.32e+08) | 35 (7.88e+07) |
| 0.001 | 3.3e+03 (6.41e+08) | 1.6e+03 (3.26e+08) | 7.4e+02 (1.54e+08) | 4.1e+02 (9.07e+07) |

16O PF2 (calibrated steps)
| overlap^2 | gap 1.0 | gap 2.0 | gap 6.05 | gap 8.0 |
|---|---|---|---|---|
| 0.9 | 4.2 (7.92e+08) | 2.1 (3.97e+08) | 0.71 (1.36e+08) | 0.54 (1.05e+08) |
| 0.5 | 7.7 (1.25e+09) | 3.8 (6.22e+08) | 1.3 (2.09e+08) | 0.96 (1.60e+08) |
| 0.2 | 12 (1.48e+09) | 6.2 (7.36e+08) | 2.1 (2.46e+08) | 1.6 (1.87e+08) |
| 0.1 | 19 (1.59e+09) | 9.5 (7.92e+08) | 3.2 (2.64e+08) | 2.4 (2.01e+08) |
| 0.01 | 1.3e+02 (1.94e+09) | 64 (9.63e+08) | 21 (3.19e+08) | 16 (2.43e+08) |
| 0.001 | 1.2e+03 (2.40e+09) | 6.1e+02 (1.19e+09) | 2e+02 (3.94e+08) | 1.5e+02 (2.99e+08) |

16O GQSP
| overlap^2 | gap 1.0 | gap 2.0 | gap 6.05 | gap 8.0 |
|---|---|---|---|---|
| 0.9 | 2.5 (4.48e+08) | 1.3 (2.34e+08) | 0.48 (9.15e+07) | 0.38 (7.44e+07) |
| 0.5 | 6.1 (6.02e+08) | 3.1 (3.11e+08) | 1.1 (1.17e+08) | 0.83 (9.35e+07) |
| 0.2 | 18 (6.99e+08) | 8.9 (3.60e+08) | 3 (1.33e+08) | 2.3 (1.06e+08) |
| 0.1 | 38 (7.56e+08) | 19 (3.88e+08) | 6.4 (1.42e+08) | 4.9 (1.13e+08) |
| 0.01 | 4.7e+02 (9.24e+08) | 2.4e+02 (4.72e+08) | 78 (1.70e+08) | 59 (1.34e+08) |
| 0.001 | 5.6e+03 (1.09e+09) | 2.8e+03 (5.53e+08) | 9.2e+02 (1.97e+08) | 7e+02 (1.54e+08) |

40Ar PF2 (calibrated steps)
| overlap^2 | gap 1.0 | gap 2.0 | gap 1.46 | gap 8.0 |
|---|---|---|---|---|
| 0.9 | 30 (5.63e+09) | 15 (2.83e+09) | 21 (3.86e+09) | 3.9 (7.52e+08) |
| 0.5 | 54 (8.84e+09) | 27 (4.42e+09) | 37 (6.05e+09) | 6.9 (1.14e+09) |
| 0.2 | 88 (1.05e+10) | 44 (5.22e+09) | 60 (7.16e+09) | 11 (1.34e+09) |
| 0.1 | 1.3e+02 (1.13e+10) | 67 (5.63e+09) | 92 (7.71e+09) | 17 (1.44e+09) |
| 0.01 | 9.1e+02 (1.37e+10) | 4.6e+02 (6.83e+09) | 6.2e+02 (9.36e+09) | 1.2e+02 (1.74e+09) |
| 0.001 | 8.6e+03 (1.69e+10) | 4.3e+03 (8.44e+09) | 5.9e+03 (1.16e+10) | 1.1e+03 (2.13e+09) |

40Ar GQSP
| overlap^2 | gap 1.0 | gap 2.0 | gap 1.46 | gap 8.0 |
|---|---|---|---|---|
| 0.9 | 16 (2.78e+09) | 8.1 (1.46e+09) | 11 (1.95e+09) | 2.3 (4.63e+08) |
| 0.5 | 38 (3.73e+09) | 19 (1.93e+09) | 26 (2.60e+09) | 5.2 (5.82e+08) |
| 0.2 | 1.1e+02 (4.34e+09) | 55 (2.23e+09) | 76 (3.01e+09) | 14 (6.58e+08) |
| 0.1 | 2.4e+02 (4.69e+09) | 1.2e+02 (2.41e+09) | 1.6e+02 (3.25e+09) | 31 (7.02e+08) |
| 0.01 | 2.9e+03 (5.73e+09) | 1.5e+03 (2.93e+09) | 2e+03 (3.97e+09) | 3.7e+02 (8.32e+08) |
| 0.001 | 3.4e+04 (6.74e+09) | 1.7e+04 (3.43e+09) | 2.4e+04 (4.66e+09) | 4.3e+03 (9.57e+08) |

Overlap needed for a five-year campaign at the baseline gap: 12C 0.04 (PF2, calibrated) or 0.10 (GQSP); 16O 0.05 or
0.13; 40Ar 0.998 or 0.995. With the rigorous step bound 12C needs 0.998 and exceeds 1e9 T per shot, and 16O and 40Ar do
not fit at any overlap.

Is a first-quantized triton a better 2033 benchmark than the occupation-mode one? It is the same physics at 48 instead
of 909 logical qubits and 2.6e7 instead of 2.07e8 T, with a 49 d campaign instead of 250 d. It is fully checkable and
assumes nothing. But it is a 50-qubit calculation, so it no longer represents a 1000-qubit machine; it needs the 2033
machine only for its T count. The 8^3 box is the natural one (power-of-two Fourier transform, and the chapter already
has E_0 = -6.4475 MeV there). Its cost is set by the loader, which grows as the square of the volume: a 16^3 box would
need 2^26 rotations, about 1.8e9 T. So the first-quantized triton cannot grow in volume by loading. It can grow in
evolution time.

## 6. Inputs and provenance

| input | value | tag | source | note, range |
|---|---|---|---|---|
| t_hop, C_t, C_s, D | 10.5794, -93.62604, -82.19588, 126.95409 MeV | Cited | app01_neutrino_nucleus.tex 2033 model; TRITON.md | Chapter couplings, fitted for A<=3 in the 6^3 box. Not refitted for A>=12 or for 8^3. |
| lattice spacing | 1.4 fm | Cited | app01; arXiv:1911.06368 |  |
| time grid | 0.05, 0.10, 0.20 MeV^-1 | Cited | app01 2033 box | Kept. q = 2 pi/(8a) = 110.7 MeV on 8^3. |
| shots | 7012 first result; 27404 x 6 campaign | Cited | app01 Eq. (Nshot) | Hoeffding plus union bound; +-0.05 (2 estimates) and +-0.02 (6 estimates), 95% simultaneous. |
| system register | (3m+2) A qubits, m=3 | Cited | arXiv:2507.22814 Eq. (5) | Labeled triton: (3m+1) A = 30. |
| Lemma 1, Lemma 3, Thm 2-5, App. A, Eqs. (90), (108), (217) | formulas | Cited | arXiv:2507.22814 | Implemented in spagnoli_lemmas.py; Table 5 reproduced (README section 2). |
| 4 T/AND, RUS synthesis, eps_syn=1e-2 | common.py | Cited | main-overview.tex conventions; estimates/common.py |  |
| 1 us per T, 0.1 ms per shot, 0.1 faults per shot | report | Cited | main-overview.tex | Serial T count on one machine; no T-depth derived. |
| spin-dependent contact, exclusive-pair form | V_excl | Computed | spin_contact_check.py | Equal to the chapter's on-site interaction on antisymmetric states; all terms commute. Circuit is a construction-level count, not compiled. |
| potential layer counts | P(3(dm-1)+9) ANDs, P+6A rotations | Computed | scoping.py potential_layer | Three equality sweeps; compute at 4 T per AND, uncompute measured at 0 T. |
| kinetic layer counts (8^3) | 14 rotations + 12 T per coordinate | Computed | scoping.py kinetic_layer; Walsh count in spin_contact_check.py | Exact QFT_8 (2 CS + 1 CT each way) and 4 controlled Walsh phases for the hopping dispersion. |
| kinetic layer counts (6^3) | <= 40 rotations + 16 ANDs per coordinate | Computed (bound) | scoping.py kinetic_layer | CRT relabeling, generic two-qubit QFT_3; no circuit constructed. |
| generalized alpha_2 for C_t != C_s | Eq. (217) with C -> Cbar and +|dC| terms | Computed | scoping.py alpha2_chapter | Our extension of the paper's semi-norm bound; hopping dispersion uses max single-particle kinetic energy 12 t. |
| block-encoding norm | lambda = A(6t + (3|Cbar|+4D)/2) + |dC| A(A-1)/2 | Computed (bound) | scoping.py lam_chapter | Paper Eq. (90) form with hopping kinetic LCU and a pair-SWAP LCU. The paper leaves the SWAP block encoding to future work. |
| spin SELECT cost | 2(A-1)(dm+2)+2(dm-1)+5 ANDs plus a second PREPARE | Computed (bound) | scoping.py walk_step | Second swap network and comparator; construction-level, self-inverse property not verified. |
| Slater-determinant preparation | A^2 orbital unitaries, A(A-1)/2 swap+C^kX, A^2-4A+3 rotations | Cited | arXiv:2509.07279 Sec. 2-3 | Each orbital unitary costed here as a 511-rotation real loader on 9 spatial qubits (Computed). |
| eigenstate filter degree | 2 l, l = ln(2/eps_f) lambda sqrt(2)/gap | Cited | arXiv:1910.14596 Lemma 2 | Needs E_0 known to much better than the gap. That knowledge is Assumed. |
| evolution error target | 0.00731 | Assumed | this study | Half the +-0.02 tolerance; chapter measured 0.0073. T scales as eps^-1/2 (PF) or log (QSP). |
| PF step count, calibrated | 100 sqrt(A/3) (tau/0.2)^1.5 sqrt(0.00731/eps) | Assumed | chapter triton bias, extensive scaling | No A>=12 numerics exist. Range: this value up to the rigorous bound (60-110 times more steps). |
| PF step count, bound | sqrt(4 tau^3 alpha_2/eps) | Cited | arXiv:2507.22814 Lemma 7 | Worst-case semi-norm; 100 times above the triton's measured need. |
| ground-state gap | 4.44 (12C), 6.05 (16O), 1.46 (40Ar) MeV | Assumed | physical first excited states as proxies | The model's finite-volume gap is unknown. Range 1-8 MeV; LO pionless nuclei may sit near cluster thresholds. |
| mean-field overlap squared | 0.1 | Assumed | no source | Range 1e-3 to 0.5. Sets attempts per accepted shot. |
| filter infidelity | 0.001 | Assumed | this study | Enters logarithmically. |
| rodeo filter time | N_cyc x 0.8 x 3/gap | Assumed | arXiv:2009.04092 cycle factor [1+exp(-gap^2 sigma^2/2)]/2, sigma=3/gap | Product-formula route only. Constants from the published cycle factor; schedule not optimized. |
| charge-operator LCU norm | (A/Z)^2 on the correlator, (A/Z)^4 on shots | Computed | scoping.py shot_factor | Antisymmetrized registers carry no proton label. Isoscalar density has factor 1. |
| qubitized-route extra qubits | A + 6 | Assumed | this study | Second unary register and flags; not laid out. |
| current triton numbers | 909 LQ, 2.07e8 T, 9.3 d, 250 d | Cited | app01 2033 box |  |

## 7. Not settled

- No circuit in this study is compiled. The exclusive-pair layer has verified algebra and a gate-level description. The
  spin SELECT of the GQSP route and the mod-6 Fourier step are bounds from sketches.
- Product-formula step for A >= 12. No numerics exist; the calibrated and rigorous step counts differ by 54.
- Whether the triton-fitted contact model binds 12C, 16O or 40Ar on 8^3, and with what gap and mean-field overlap.
  The couplings are not refitted.
- E_0 for the filter is assumed known.
- There is no exact classical reference for A >= 12, and no elastic subtraction.
- T-depth, factory schedule, and whether the qubitized circuits can feed ten factories.
- The kinetic part of the paper's product-formula rows in Table 5 (section 2a).
- Rodeo schedule constants, amplitude amplification, staged filters and Hamming-weight phasing were not optimized. They
  could lower the counts by small integer factors.

## 8. Files and reproduction

| file | content |
|---|---|
| `spagnoli_lemmas.py` | arXiv:2507.22814 formulas in the paper's convention; reproduces Table 5 |
| `spin_contact_check.py`, `spin_contact_check.json` | numerical checks of section 3(i) and of the labeled register |
| `scoping.py` | the model in the report convention; imports `estimates/common.py` |
| `results.json` | every number in this README, with the inputs and their tags |
| `run_output.txt` | printed tables of the last run |

    python3 spagnoli_lemmas.py
    OMP_NUM_THREADS=1 python3 spin_contact_check.py
    python3 scoping.py > run_output.txt

Each runs in a few seconds on one thread. The remote host was not needed. Sources read: arXiv:2507.22814 (full text),
2509.07279, 2512.16138, 1910.14596 (Lemma 2), 1711.10460, and the abstracts of 2009.04092, 1701.06516, 1712.10246.
The rodeo cycle factor [1 + exp(-gap^2 sigma^2/2)]/2 is quoted from memory of arXiv:2009.04092 and should be checked
against the paper before it is cited.
