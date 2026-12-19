# Ch. 8, 2028 benchmarks: first-order Trotter evolution of the biased double-well scalar, as an explicit circuit

Status 2026-12-18. Built in one pass and reviewed in a second. Verdict of the review: sound with caveats (section 10).

This directory holds gate-level circuits for the three 2028 rows of Chapter 8 (baryogenesis, bubble dynamics): one real scalar with a biased double well on a periodic 2+1D lattice, field amplitude digitized on N_phi points per site, closed real-time evolution by first-order Trotter steps of dt = 0.1/m_phi at a m_phi = 0.5. One generator builds all three. The counts are read off the gate list by code and set next to the line items of the chapter model, `estimates/ch08_baryogenesis.py`.

| instance | lattice | N_phi | steps | logical qubits, circuit / model | Toffoli | rotations | T gates | T total, circuit / model | ratio |
|---|---|---|---|---|---|---|---|---|---|
| `bubble_6x6_nphi16` (the 2028 benchmark) | 6^2 | 16 | 20 | 174 / 174 | 4,320 | 39,672 | 15,876 | 911,117 / 909,452 | 1.0018 |
| `family_8x8_nphi4` | 8^2 | 4 | 12 | 128 / 158 | 0 | 9,216 | 4,672 | 194,456 / 194,392 | 1.0003 |
| `family_8x8_nphi16` | 8^2 | 16 | 12 | 286 / 286 | 4,608 | 42,368 | 16,960 | 975,311 / 972,343 | 1.0031 |

Every line item of the model is reproduced (section 6). This is by construction: the circuit builds, term by term, the constructions the model names. The evidence that the circuit is right is the simulation of section 4, not the count match. The circuit has one layer the model does not count, the last centering layer of the Fourier transform (section 3), which is the whole difference in T. The 174 and 286 qubits are the model's allocation of 30 workspace qubits, not a derived count: the 6^2 circuit needs 145 and would use 180 with one ancilla per site (section 7). The committed one-step files and `manifest.json` assemble to these circuits without the generator (section 1).

The circuit is the evolution only. The ramp that prepares the false vacuum and the false-vacuum projector of the readout are not built. The model carries both at 0 T with no construction (`UNSOURCED` in docs/CIRCUIT_STATUS.md), and the chapter says its count omits them.

## 1. Files

| file | content |
|---|---|
| `build.py` | the generator. `Instance`, `digitization` (classical coefficients), the blocks, `build_step_unit`, `build_circuit`, the walkers `count_gates`, `count_by_block`, `weighted_depth`, `rotation_layers`, and the OpenQASM 3 writer. Run as a script it writes the one-step files and `manifest.json`. |
| `verify_independent.py` | the reference and the checker. It imports nothing from `build.py`: its own QASM parser, its own numpy simulator with measurement and classical control, the lattice energy and the kinetic matrix from their definitions. Run as a script it assembles the full circuits from the exported files as `manifest.json` says, checks them block by block, recounts them and compares their hashes. |
| `test_circuit.py` | pytest checks (section 4). |
| `count.py` | walks the circuits, imports the model, writes `counts.json`, prints the tables. |
| `counts.json` | every count below, per block and total, for five variants of each N_phi = 16 instance and three at N_phi = 4, with the model values and ratios. |
| `bubble_6x6_nphi16_step.qasm` | OpenQASM 3, one Trotter step of the 6^2 benchmark (174 qubits, 8,532 gates, 0.18 MB). Repeats 20 times. |
| `bubble_6x6_nphi16_step_toffoli.qasm` | the same step as a unitary gate list (7,884 gates). |
| `family_8x8_nphi4_step.qasm` | one step of 8^2 at N_phi = 4 (128 qubits, 2,944 gates). Repeats 12 times. |
| `family_8x8_nphi16_step.qasm`, `family_8x8_nphi16_step_toffoli.qasm` | one step of 8^2 at N_phi = 16 (286 qubits, 15,168 and 14,016 gates). Repeats 12 times. |
| `manifest.json` | for each step file the repetition count, the instance parameters, and under `full_circuits` the two ways to assemble a full circuit from it, each with gate counts and a hash. |
| `statevector_checks.json` | record of the statevector checks at 25 and 28 qubits, run once on a 32-core workstation. |
| `independent_check.py`, `independent_check.json` | the checker of the review and its record (section 10). It imports nothing from `build.py`, `count.py` or `verify_independent.py`. |
| `mutation_rerun.json` | the mutation runs repeated after the review findings were fixed (section 10). |

The full circuits are 0.7 to 3.8 MB each and are not committed. The steps are identical, so each file holds one step. `manifest.json` gives two assemblies without the generator:

- `exact`, the headline circuit of the table above. Step 1 is the step file with the lines of `first_step_replace` exchanged, 144 of its 8,532 at 6^2. They are the weight-1 on-site rotations, which carry the first centering layer in step 1. Then come the other 19 copies of the step file and the lines of `epilogue`. The result is the text that `python circuits/ch08_scalar_bubble/build.py --full` writes (`*_20steps.qasm`, `*_12steps.qasm`), by hash.
- `explicit`: the lines of `prologue`, 20 copies of the step file, `epilogue`. It has 72 more rotations and 36 more T gates than the headline at 6^2, 912,783 T.

`verify_independent.py` and the suite build both from the committed files and check them.

Run from the repository root:

```
python circuits/ch08_scalar_bubble/build.py                # one-step QASM files and manifest.json
python circuits/ch08_scalar_bubble/build.py --full         # also the full circuits
python circuits/ch08_scalar_bubble/count.py                # counts.json and the tables
python -m pytest circuits/ch08_scalar_bubble/test_circuit.py -q -p no:cacheprovider
python circuits/ch08_scalar_bubble/verify_independent.py   # exported files and their assemblies block by block, and a recount
python circuits/ch08_scalar_bubble/independent_check.py    # the checker of the review, about 1 to 2 minutes
```

Other sizes: `build.build_circuit(build.Instance("name", dims, n_q, n_steps), cphase, boundary)` for any periodic lattice in any number of dimensions.

## 2. How the circuit maps to the chapter

The chapter's potential is V_eff = m_phi^2 phi^2/2 - g phi^3 + lambda phi^4/4 with the false vacuum at phi = 0. In lattice units (a = 1, h = a m_phi = 0.5) the Hamiltonian is

  H = sum_x [ Pi_x^2/2 + h^2 s^2 U(phi_x/s) ] + (1/2) sum_links (phi_x - phi_y)^2,  U(chi) = chi^2/2 - chi^3/2 + alpha chi^4/8,

with alpha = lambda m_phi^2 / (2 g^2) and s = sqrt(h alpha m_phi / (2 lambda)). This is the scaled form of `applications/ch08_baryogenesis/bubble/critical_bubble.py`. One step of length tau = dt/a = 0.2 is

  U_K(tau) U_V(tau),  U_V = exp(-i tau [potential + gradient]) first,  U_K = prod_x exp(-i tau Pi_x^2/2).

The chapter calls the steps first order with omega_max dt about 0.6. The circuit has 0.574.

- Register: n_q = log2 N_phi qubits per site, qubit q of a site carries bit q of the grid index j. Site (x_0, x_1) is register x_0 L + x_1. The workspace qubits follow the field register.
- Field grid (arXiv:2210.07985 Eqs. phiqub, piqub): phi_j = phi_c + dphi (j - (K-1)/2), K = N_phi, so phi - phi_c = -(dphi/2) sum_q 2^q Z_q. The conjugate grid has spacing dpi = 2 pi / (K dphi), and Pi is diagonal after the centered Fourier transform F = D QFT^dag D up to a phase, with D a layer of single-qubit phases (Eq. fftqft).
- Model instances: `count.py` asserts that the generator defaults equal the model's V, N_phi, step counts, dt, a m_phi and N_anc (`v_2028`, `n_phi`, `n_trot_2028`, `v_family`, `n_phi_small`, `n_trot_family`, `dt`, `a_mphi`, `n_anc_2028`).

Stand-ins. The chapter and the model fix neither the couplings nor the field grid of the 2028 benchmark. The exported angles use:

- alpha = 0.5, the potential shape the chapter states for its 2033 nucleation point.
- lambda = 0.194 m_phi. At this value the uniform-path action of the study on the 3/m_phi lattice (`bubble_results.json`, `vacuum_2028`, 6.26 in units alpha m_phi / 2 lambda) is 8.06, the action the model's assumed decrement implies (`bounce_action_implied_2028` = 8.05).
- the grid from the sampling rule of the study (`n_sigma_supported`): the phi range K dphi holds the distance between the two vacua plus n sigma on both sides, the Pi range holds n sigma on both sides, and (K dphi)(K dpi) = 2 pi K fixes n. The widths are the free-field site widths in the false vacuum. This gives dphi = 0.608 and n = 5.2 at N_phi = 16, and dphi = 1.58 and n = 2.0 at N_phi = 4.

The counts do not depend on these values unless an angle lands on a multiple of pi/4. None does.

Gate set: Clifford (h, x, z, s, sdg, cx, cz), t and tdg, ccx, and rz with an angle that is not a multiple of pi/4. Rotations by multiples of pi/4 are written as Clifford or T gates. Every arbitrary rotation stays an explicit rz with its angle. The default variant also has a measurement of one ancilla and a cz and an x conditioned on its outcome. The walker raises an error on any other gate.

## 3. The blocks

One step, in the order the blocks act:

| block | action | construction | per site and step at N_phi = 16 (N_phi = 4) |
|---|---|---|---|
| `onsite` | exp(-i tau f(phi_x)), f = potential + the phi^2 share of the gradient | one R_z per Z-string of weight 1 to 4, each on a CNOT ladder. Count of arXiv:2407.13819 Eq. rzTrotter. The quadratic and quartic strings equal the closed forms of arXiv:2210.07985 Eqs. trphi2 and trphi4 (tested). The cubic term and the offset phi_c add the strings of weight 1 and 3. The angles are the Walsh transform of tau f on the grid. | 15 rotations (3) |
| `link` | exp(+i tau w x_x x_y) on each link, x = phi - phi_c | n_q^2 ZZ rotations (arXiv:2210.07985 Eq. trphijphik), two links per site | 32 rotations (8) |
| `qft_inv` | swap-free inverse QFT | H and controlled phases pi/2^k. k = 1: controlled-S, 3 T. k = 2: Toffoli into an ancilla, T, uncompute. k = 3: Toffoli, R_z(pi/8), uncompute. This is the model's `qft_cost`. | 3 Toffoli + 11 T + 1 rotation (3 T) |
| `pi2` | exp(-i tau p^2/2) in the Fourier basis | C(n_q, 2) ZZ rotations with bit-reversed weights (arXiv:2210.07985 Eq. trpi2) | 6 rotations (1) |
| `qft` | swap-free QFT | as `qft_inv` | 3 Toffoli + 11 T + 1 rotation (3 T) |

Total per site and step: 55 rotations, 6 Toffoli and 22 T at N_phi = 16, which is the model's 55 rotations + 64 T. At N_phi = 4: 12 rotations and 6 T.

The uncompute of the AND ancilla has three variants (`cphase`):

- `measure` (default, the model's accounting): H on the ancilla, measure, and on outcome 1 a CZ on the two controls and an X on the ancilla (arXiv:1709.06648 Fig. 3). No T gate.
- `toffoli`: a second Toffoli. A unitary gate list, 12 Toffoli per site and step.
- `no_ancilla`: the controlled phase as P(lam/2), P(lam/2), CX, P(-lam/2), CX. No ancilla, three rotations for each pair at distance 2 or 3.

The centering layers. exp(-i tau Pi^2/2) = D^dag W Phi W^dag D on a site, with W the swap-free QFT, Phi the `pi2` phases and D = prod_q P_q(pi (K-1) 2^q / K). Everything between two kinetic layers is diagonal, so D and D^dag cancel between steps and the evolution is D^dag (step)^n D. There are three ways to place the two layers that are left (`boundary`):

- `exact` (default): the first D is added to the angles of the weight-1 on-site rotations of step 1, at no gate. The last D^dag is the block `centering_out`: two rotations, one T and one S per site at N_phi = 16, one T, one Z and one S at N_phi = 4.
- `readout_dropped`: as `exact` without `centering_out`. D^dag is diagonal in the field basis, so a readout of the field does not see it. This is the model's accounting.
- `explicit`: both layers as their own gates.

## 4. What was verified

The reference is `verify_independent.py`. It evaluates the lattice energy sum_x h^2 s^2 U(phi_x/s) + (1/2) sum_links (phi_x - phi_y)^2 directly, builds exp(-i tau Pi^2/2) as a dense K x K matrix from the centered discrete Fourier transform, and takes the lattice links from coordinates. It recomputes the field grid from the physical inputs. It has no Z-strings and no QFT circuit. Tolerance: 1e-9 on every amplitude after removing one global phase. Observed errors are at or below 2e-14.

| check | size | reference | observed max error |
|---|---|---|---|
| controlled phase, three variants, pi/2 to pi/16, both signs, every measurement record | 2 + 1 qubits, dense | diag(1, 1, 1, e^(i lam)), ancilla back in zero | below 1e-15 |
| swap-free QFT and its inverse, three variants, n_q = 1 to 4, every record | up to 4 + 1 qubits, dense | Fourier matrix with bit reversal | below 1e-14 |
| kinetic block, three variants, n_q = 2, 3, 4, all 64 records at n_q = 4 | 4 + 1 qubits, dense | D exp(-i tau Pi^2/2) D^dag, every outcome at probability 1/2 | 2e-15 |
| diagonal layer, every configuration of the lattice | 8 to 12 qubits (rings of 2 and 3 sites, 2x2, 3x2) | lattice energy | below 1e-13 |
| diagonal layer, site by site and link by link | up to 6^2 at N_phi = 16 (144 qubits) | every site on its K values, every link on its K^2 pairs | 4e-15 |
| complete circuits, 3 variants x 3 boundaries, 2 or 3 steps | 7 lattices, 4 to 16 qubits (N_phi = 4, 8 and 16), statevector on a random state | Trotter product of the reference | 2e-14 |
| complete circuits, 2 steps | 18 qubits: 3x3 at N_phi = 4, 2x2 at N_phi = 16 with 2 ancillas, 3x2 at N_phi = 8 as `no_ancilla` | same | 2e-16 |
| complete circuits, 2 steps, on a 32-core workstation (`statevector_checks.json`) | 25 qubits: 3x2 at N_phi = 16. 28 qubits: 3x3 at N_phi = 8, `measure` and `toffoli` | same | 1.1e-16 |
| final state against the measurement record | 14 qubits, three different records | the three states are equal | below 1e-9 |
| the five exported one-step files, block by block | 174, 128 and 286 qubits | text below | 4.2e-15 |
| the full circuits, all steps, block by block: the three headline circuits, the 6^2 circuit as `readout_dropped` and as `toffoli`, and the ten assemblies of `manifest.json` (`exact` and `explicit` of each step file) | 174, 128, 286 qubits. 35,520 to 182,528 gates | text below | 7.3e-15 |
| the committed files as the headline circuit | the five `exact` assemblies | text, hash, counts and T total equal to the generator's full circuit and to `counts.json` | exact |
| qiskit `Operator`, `toffoli` variant, two steps | 8 + 1 qubits | reference step matrix squared | below 1e-9 |
| qiskit-aer, `measure` variant with mid-circuit measurement, two steps | 9 + 1 qubits | reference Trotter product | below 1e-9 |
| Walsh coefficients of phi^2 and phi^4 | n_q = 2 to 5 | closed forms of arXiv:2210.07985 Eqs. trphi2, trphi4 | below 1e-11 |
| QASM | all files | text equal to a fresh export. Reload with `qiskit.qasm3.loads`, same gate counts | exact |
| counts | the full circuits | the walker of `build.py` against a recount of the QASM text by the checker | exact |

Block by block. The checker reads the QASM text and cuts the gate list by structure alone into contiguous pieces that exhaust it: per step one diagonal layer and one kinetic block per site, and at the end the last centering layer. That is 741 pieces for the 6^2 circuit and 781 for each 8^2 circuit.

- A diagonal layer is read as a parity network. The CNOTs must return every qubit to itself, and every rotation is then a phase on a Z-string. The strings are grouped by the sites they touch. A group on one site is compared on all K values of that site. A group on two sites must sit on a link of the lattice and is compared on all K^2 pairs. Every link must appear. The reference splits (w/2)(phi_x - phi_y)^2 into its two-site part and its one-site means, so the site and link phases add up to tau times the lattice energy on every configuration.
- A kinetic block is run as a dense matrix on its site and its ancilla for every one of its 64 measurement records. The result must be D exp(-i tau Pi^2/2) D^dag with the ancilla in zero and every outcome at probability 1/2. Blocks with the same gate sequence on relabelled qubits are run once.
- In step 1 the site phases must include D. The last layer must be D^dag.

With these the 174-qubit circuit is the product D^dag (prod_x B_x V)^20 D with B_x and V exact on their whole domain. Since D commutes with V, this is the first-order Trotter product. The same identity is checked numerically by the statevector rows.

Tests that fail for a wrong circuit. At 13 qubits: a link left out, one Z-string left out, the classically controlled CZ left out, a T in place of a Tdg, one kinetic angle 5% off, no centering layers, QFT and inverse QFT exchanged, the cubic term with the opposite sign. Each is asserted to miss the reference by more than 1e-3 of the largest amplitude. At full size, inside the 20-step 6^2 circuit: one on-site angle changed by 1e-3 on site 29 of step 13, one link angle in step 17, one kinetic angle on site 35 of step 19, one CZ correction left out in step 7, one ancilla reset left out in step 3, a link moved to a site that is not a neighbour, a kinetic block left out, the last centering layer left out. Each is asserted to be found by the block check.

Mutations of the generator. Eighteen single faults were written into a copy of `build.py`, one at a time, and the suite was run on each copy with the exported files as they are here. The faults: the sign of the link angle, the phi^2 share of the gradient left out, the kinetic weights not bit-reversed, a QFT angle halved, the CZ correction left out, the ancilla reset left out, the first centering layer merged with the wrong sign, the last centering layer not inverted, on-site angles 1e-4 off on sites 20 and up, on-site angles 1e-4 off from step 9 on, the phase on a control in place of the ancilla, a CNOT ladder not closed, half the links of each axis left out, the conjugate spacing with K - 1 in place of K, a phase of 3 pi/4 written as S, the kinetic step at tau/2, a controlled-S with the wrong sign, and a Toffoli of the unitary uncompute on the wrong control. The suite failed on all eighteen. The 3 pi/4 fault touches only the first centering layer of the `explicit` assembly at N_phi = 4. In the first pass only the comparison of a fresh export with the committed files found it. Two N_phi = 4 lattices were then added to the statevector tests, and these find it directly. The mutated copies are not in the repository.

Result of the last run: 169 tests passed and none was skipped, in about 2 minutes with 2 threads. `verify_independent.py`: every piece of the five step files and the ten assemblies within tolerance, largest error 7.3e-15, every hash and count as in `manifest.json`. The 25-qubit run took 12 minutes and each 28-qubit run 81 to 82 minutes on one core. They are not part of the suite, which checks their record against the circuit the generator writes today.

## 5. What was not verified

- No benchmark circuit was run as one statevector. The 6^2 circuit has 174 qubits. It is checked as a product of blocks, each exact on its whole domain (section 4).
- No periodic 2D lattice with four distinct neighbours per site was run as a statevector at N_phi = 16. The smallest, 3x3, has 36 qubits. The 3x3 lattice was run at N_phi = 4 (18 qubits) and N_phi = 8 (28 qubits), and N_phi = 16 on 3x2 (25 qubits) and smaller.
- Rotation synthesis. The rz gates stay symbolic and the T per rotation is the formula `common.t_per_rotation`. No synthesizer is installed. The synthesis error budget was not simulated.
- The preparation ramp, the false-vacuum projector and the readout. They are not built, and the model has no construction for them.
- The physics of the instance: the Trotter error at omega_max dt = 0.57, the digitization error, and whether the stand-in couplings give a decay in the window. No test covers them. The review sized the first two on toy problems (section 10).
- The T-depth is a schedule on the circuit's own qubits with no routing and no limit from magic-state supply. The time of a measurement and its classical feed-forward is taken as zero. It is not a compiled lattice-surgery depth.
- Minimality. The counts are upper bounds for these constructions. The CNOT ladders were not optimized.
- The suite checks the `no_ancilla` variant and the variants with other workspace sizes on reduced lattices only. The review checked them block by block at full size (section 10).

## 6. Counts

From `python circuits/ch08_scalar_bubble/count.py` (`counts.json`). Convention from `estimates/common.py`: 7 T per Toffoli (`toffoli_t`), T per rotation = `t_per_rotation(eps_rot_for(N_rot, 1e-2))` with N_rot the rotations of the complete circuit, per shot, serial, one machine. The model's c_T is the T per site and step. Model values are from `price_instance(a, V, steps, N_phi, 0, 2)`, `scalar_counts`, `model(a, "2028").intermediates` and `INSTANCE_ROWS`.

The 2028 benchmark, 6^2 at N_phi = 16, 20 steps (default variant):

| item | circuit | model | circuit / model |
|---|---|---|---|
| logical qubits | 174 (144 + 30 workspace) | 174 (144 + 30) | equal by allocation (section 7) |
| on-site polynomial, rotations | 10,800 | 10,800 | 1 |
| gradient links, rotations | 23,040 | 23,040 | 1 |
| kinetic pi^2, rotations | 4,320 | 4,320 | 1 |
| QFT controlled phase, rotations | 1,440 | 1,440 | 1 |
| QFT exact T (7 per Toffoli + T gates) | 46,080 | 46,080 | 1 |
| last centering layer, rotations | 72 | 0 | |
| last centering layer, T gates | 36 | 0 | |
| N_rot | 39,672 | 39,600 | 1.0018 |
| N_Toffoli | 4,320 | | |
| N_T_fixed | 15,876 | | |
| eps_rot | 5.021e-4 | 5.025e-4 | |
| T per rotation | 21.804 | 21.802 | 1.0001 |
| T per site and step | 1,265.4 | 1,263.1 | 1.0018 |
| T total | 911,117 | 909,452 | 1.0018 |

Per block (T at 21.804 per rotation):

| block | calls | Toffoli | rotations | T gates | T total |
|---|---|---|---|---|---|
| `onsite` | 720 | 0 | 10,800 | 0 | 235,481 |
| `link` | 1,440 | 0 | 23,040 | 0 | 502,360 |
| `qft_inv` | 720 | 2,160 | 720 | 7,920 | 38,739 |
| `pi2` | 720 | 0 | 4,320 | 0 | 94,193 |
| `qft` | 720 | 2,160 | 720 | 7,920 | 38,739 |
| `centering_out` | 36 | 0 | 72 | 36 | 1,606 |

Variants of the three instances (same walker):

| instance | variant | logical qubits | Toffoli | rotations | T gates | T total | T / model | T-depth |
|---|---|---|---|---|---|---|---|---|
| 6^2, N_phi = 16 | `measure`, `exact` (default) | 174 | 4,320 | 39,672 | 15,876 | 911,117 | 1.0018 | 16,757 |
| | `measure`, `readout_dropped` (the model's accounting) | 174 | 4,320 | 39,600 | 15,840 | 909,452 | 1.0000 | 16,736 |
| | `measure`, `explicit` | 174 | 4,320 | 39,744 | 15,912 | 912,783 | 1.0037 | 16,780 |
| | `toffoli`, `exact` | 174 | 8,640 | 39,672 | 15,876 | 941,357 | 1.0351 | 16,997 |
| | `no_ancilla`, `exact` | 144 | 0 | 51,192 | 12,996 | 1,140,003 | 1.2535 | 18,635 |
| 8^2, N_phi = 4 | `exact` (default) | 128 | 0 | 9,216 | 4,672 | 194,456 | 1.0003 | 2,767 |
| | `readout_dropped` | 128 | 0 | 9,216 | 4,608 | 194,392 | 1.0000 | 2,766 |
| 8^2, N_phi = 16 | `measure`, `exact` (default) | 286 | 4,608 | 42,368 | 16,960 | 975,311 | 1.0031 | 11,566 |
| | `measure`, `readout_dropped` | 286 | 4,608 | 42,240 | 16,896 | 972,343 | 1.0000 | 11,545 |
| | `toffoli`, `exact` | 286 | 9,216 | 42,368 | 16,960 | 1,007,567 | 1.0362 | 11,782 |
| | `no_ancilla`, `exact` | 256 | 0 | 54,656 | 13,888 | 1,220,125 | 1.2548 | 11,217 |

At N_phi = 4 the QFT is one controlled-S and uses no ancilla, so the three `cphase` variants are one gate list.

The early-time circuit of the slope measurement, 6^2 at 10 steps: 444,965 T (default) against the model's 443,341 (`slope_t_early`), ratio 1.0037. With the last centering layer dropped it is 443,341. With the circuit counts at both times, the model's 1.8e4 shots per time and its 1e-6 s per T gate, the campaign is 24,413 s against the model's 24,354 s, 6.8 h in both.

T-depth. Convention: a Toffoli is one layer, a T gate one layer, a rotation 21.8 layers, each gate as soon as its qubits are free, no limit on rotations in flight. The 6^2 circuit has 16,757 with 30 workspace qubits. The model's input is 29,700 to 38,500 (`t_depth_scaled`), formed with at most 29 to 30 rotations in flight. A greedy schedule of this circuit with that limit has 1,370 and 1,323 rotation layers, about 29,900 and 28,800 at 21.8 per layer, at the model's lower end. With 10 rotations in flight it is about 86,500.

Workspace of the 6^2 circuit (default variant, T total unchanged):

| workspace qubits | logical qubits | T-depth |
|---|---|---|
| 1 | 145 | 100,410 |
| 10 | 154 | 21,677 |
| 30 | 174 | 16,757 |
| 36 (one per site) | 180 | 14,296 |

## 7. Where the circuit and the model differ

No T line item differs by more than 1%. The differences:

1. **Last centering layer.** The model says the centering phases of the Fourier transform add no rotation. The block `centering_out` of section 3 is the exception, once per shot: +0.18% of the 6^2 benchmark, +0.03% and +0.31% of the family rows. A false-vacuum projector that reads the field would allow `readout_dropped`. The projector is not built, so the default keeps the layer.
2. **Workspace qubits at N_phi = 16.** The circuit needs one AND ancilla for each site whose QFT is in flight, so 145 qubits at least for 6^2. It allocates the model's N_anc = 30 and uses all 30, which gives the model's 174 and 286. The model does not derive the 30 from a circuit. Its note calls them Trotter control and basin projector, and its T-depth input treats them as 29 to 30 synthesis ancillas. A first-order product formula has no control qubit. While a site's QFT holds one of the 30, that qubit is not free for synthesis.
3. **Qubits at N_phi = 4.** The circuit uses 128 qubits and no workspace. The model row has 158.
4. **Measured uncompute.** The model counts one Toffoli per controlled phase and takes the uncompute by measurement at 0 T. The default circuit does the same and has 4,320 measurements with classically controlled Clifford gates in the 6^2 circuit. As a unitary gate list the 6^2 circuit is 941,357 T, 3.5% above the model.
5. **T-depth.** With 30 workspace qubits and no limit on rotations in flight the circuit's T-depth is 0.44 to 0.56 of the model's input. With the model's limit of 29 to 30 rotations in flight it is at the model's lower end. The model's input comes from `factory.json`, a file that is not in the repository.

## 8. Choices the circuit forced

1. **Order inside a step.** The model counts one diagonal and one kinetic layer and does not order them. The circuit applies the diagonal layer first, which puts the leftover centering layer of section 3 at the end of the shot and not at the start.
2. **Field offset.** The grid is centered between the two vacua, not on the false vacuum. The offset moves coefficients between the strings of weight 1 to 4 and adds none.
3. **Gradient.** (phi_x - phi_y)^2 is split into -2 x_x x_y on the link and x^2 on the two sites, with x measured from the grid center, so a link has no single-qubit terms.
4. **Controlled-phase ancilla.** One ancilla per site in flight, taken from the workspace in turn (site x uses workspace qubit x mod 30). With 30 workspace qubits, 30 of the 36 QFTs of a layer run at once.
5. **Toffoli cost.** Each AND is a `ccx` and is counted at 7 T, the report convention. The compute of an AND into a clean ancilla is 4 T in arXiv:1709.06648. At 4 T the 6^2 circuit would be 12,960 T lower, 1.4%.
6. **QFT.** Exact, with the textbook controlled phases. The approximate QFT of arXiv:2407.13819 is not used, as in the model.
7. **Stand-in couplings and grid** (section 2).

## 9. Caveats

- gridsynth, Qualtran and pyLIQTR are not installed and were not used.
- pyzx and stim are installed but were not used. No automated T-count optimization was run.
- The `measure` files use OpenQASM 3 measurement and `if`. Tools that need a unitary gate list can use the `_toffoli` files.
- All counts are for one machine, serial, one shot.

## 10. Review

Verdict of the review: sound with caveats. No count was wrong and no block missed the reference. The second pass recounted the QASM text with its own parser, wrote its own reference and simulators, and ran single-fault mutations of the generator. Its checker is `independent_check.py`, its record `independent_check.json`.

What the review checked:

- Recount. Its parser agrees with `counts.json` on every field for the five step files, their assemblies and 14 generator variants, including the T-depths and capped layer counts from its own scheduler.
- Blocks at full size. Its reference imports the potential, the vacua, the site widths and the grid rule from the study code (`applications/ch08_baryogenesis/bubble/critical_bubble.py`) and exponentiates Pi^2 as a real symmetric matrix. It checked 24 full circuits written by the generator: all 3 x 3 variants of both N_phi = 16 instances, the three at N_phi = 4, and the 6^2 circuit with 1, 10 and 36 workspace qubits. Diagonal layers were read two ways, as a parity network (site 8.8e-15, link 2.6e-15) and on the whole 144- or 256-qubit register for 2,048 random configurations (1.7e-12, rounding in phase sums of several hundred radians). Kinetic blocks as Kraus operators for all 64 records: 2.3e-15.
- Statevectors. 13 complete circuits of 8 to 28 qubits on its own simulator, all at or below 1.4e-15. Three of them are the circuits of `statevector_checks.json`, by hash, so those records are confirmed by a second simulator.
- Momentum grid. The spectrum of Pi^2/2 + w^2 x^2/2 on the field grid has the right first gap to 3.5e-5 at N_phi = 16, which fixes dpi = 2 pi / (K dphi) and the Fourier convention without the circuit.
- Mutations. 40 single faults in `build.py` and `count.py`, each run against the suite with the exports as committed and again after the mutant had rewritten the exports. 39 and 37 failed the suite.

What was changed after the review:

- The committed files did not assemble to the headline circuit. `manifest.json` described only the `explicit` assembly, 912,783 T at 6^2 against the headline 911,117. It now carries the `exact` assembly (section 1), and the suite compares its text with the generator's.
- The three surviving mutants each have a test. A depth walker that ignores the classical wait of a conditioned gate (no reported number depended on it) fails `test_depth_walkers`. A stand-in coupling of 0.25 fails `test_stand_in_couplings_give_the_action_the_model_implies`. The third survivor exchanges the two qubits of every QFT controlled phase. That is the same operator with another gate order, so no reference can see it. `test_controlled_phase_order_is_a_convention_and_is_pinned` shows the equality and pins the order the generator writes.
- The 40 mutants and four new ones on the added lines were run again (`mutation_rerun.json`). All 44 fail the suite both ways.
- `independent_check.py` was run again on the files as they are here and on the same 24 full circuits, written again by the generator with unchanged hashes. No count differs from `counts.json`, every block is within tolerance, and its 10 and 7 planted faults are found. `independent_check.json` is the record of the review and was not rewritten.

Caveats from the review:

1. **Qubits.** The match 174 / 174 and 286 / 286 is by allocation (section 7, item 2). An index entry should read 145 to 180, 174 at the model's allocation.
2. **Trotter error of the specified step.** The chapter's systematics row has no estimate. The review ran 20 steps of the same tau on a 2x2 periodic lattice at N_phi = 16 from a Gaussian product state at the false vacuum, against second-order steps 64 times shorter. The first-order state has infidelity 0.189, a second-order product at the same step 0.016. The probability that every site is below the barrier top after 20 steps is 0.240 exact, 0.184 first order and 0.222 second order. The log ratio of that probability between 10 and 20 steps is 0.807 exact, 1.048 first order (+30%) and 0.872 second order (+8%). The state and the projector are choices of the check, the lattice has four sites, and the ramp and the real projector are not built. This sizes the error. It is not the benchmark observable.
3. **Second order at the same count.** The first-order product (K V)^n and the second-order one differ by half diagonal layers at the two ends. With half angles in the diagonal layer of step 1 the circuit is the second-order product up to a last half layer that a field-basis readout does not see. It changes angles and no count, under the same condition that allows `readout_dropped`. Without that condition it costs one more diagonal layer, 1,692 rotations at 6^2, about +4% in T. The review gave the +4% figure. The form at equal count was found afterwards and is tested on the reference only (`test_half_first_diagonal_layer_gives_second_order_field_probabilities`). The variant is not built as a circuit.
4. **N_phi = 4 is a count, not a usable grid.** Its four points are 1.58 apart against a site width of 0.53. In the oscillator check the first gap is off by -61% and the ground energy by +39%. The count does not depend on this.
5. **Size of the checks.** The limits of section 5 hold for the review as well.
