# Ch. 8, 2028 benchmarks: Trotter evolution of the biased double-well scalar, as an explicit circuit

Status 2026-12-19. Built in one pass and reviewed in a second (2026-12-18, verdict: sound with caveats). On 2026-12-19 the author ruled on what the circuit had found, and the headline became the second-order field-basis form defined below. The review predates that change. The build pass extended both checkers to the new form and ran them again. A second independent review on 2026-12-20 found the new headline and the N_phi = 8 row sound, with one caveat on the Trotter error of the N_phi = 8 row (section 10).

This directory holds gate-level circuits for the three 2028 rows of Chapter 8 and one superseded row (baryogenesis, bubble dynamics): one real scalar with a biased double well on a periodic 2+1D lattice, field amplitude digitized on N_phi points per site, closed real-time evolution by Trotter steps of dt = 0.1/m_phi at a m_phi = 0.5. One generator builds all four. The counts are read off the gate list by code and set next to the line items of the chapter model, `estimates/ch08_baryogenesis.py`.

**The headline circuit** (ruling of 2026-12-19). With V the diagonal layer of one step (potential and gradient) and K the kinetic layer, the headline is the product (K V)^(n-1) K V^(1/2): n steps U_K U_V with the angles of the diagonal layer of step 1 halved. This is the second-order (Strang) product V^(1/2) (K V)^(n-1) K V^(1/2) without its last half diagonal layer. It rests on one assumption, stated here once: **the readout is in the field basis.** A layer that is diagonal in the field basis and comes last thus changes no outcome probability. Two such layers are omitted, the last half diagonal layer of the Strang product and the last centering layer of the Fourier transform (section 3). The controlled phases are uncomputed by measurement, which is the model's convention. The headline is `HEADLINE` in `build.py`, the variant `measure_second_order_readout_dropped` in `counts.json` and the assembly `headline` in `manifest.json`. If the readout is not in the field basis, both layers are needed (section 7).

| instance | lattice | N_phi | steps | logical qubits, circuit / model | Toffoli | rotations | T gates | T total, circuit / model | ratio |
|---|---|---|---|---|---|---|---|---|---|
| `bubble_6x6_nphi16` (the 2028 benchmark) | 6^2 | 16 | 20 | 174 / 174 | 4,320 | 39,600 | 15,840 | 896,492 / 896,492 | 1.0000 |
| `family_8x8_nphi8` (the family row since 2026-12-19) | 8^2 | 8 | 12 | 222 / 222 | 1,536 | 21,504 | 10,752 | 474,841 / 474,841 | 1.0000 |
| `family_8x8_nphi16` | 8^2 | 16 | 12 | 286 / 286 | 4,608 | 42,240 | 16,896 | 958,519 / 958,519 | 1.0000 |
| `family_8x8_nphi4` (superseded 2026-12-19, a gate count only, section 7) | 8^2 | 4 | 12 | 128 / 158 | 0 | 9,216 | 4,608 | 194,392 / 194,392 | 1.0000 |

Every line item of the model is reproduced, the T total included (section 6). This is by construction: the circuit builds, term by term, the constructions the model names. The evidence that the circuit is right is the simulation of section 4, not the count match. The 174, 222 and 286 qubits are the model's allocation of 30 workspace qubits, not a derived count: the 6^2 circuit needs 145 and would use 180 with one ancilla per site (section 7). The committed one-step files and `manifest.json` assemble to these circuits without the generator (section 1).

The circuit of before the ruling was the first-order product (K V)^n with the last centering layer kept: 911,117 T at 6^2, 975,311 at 8^2 and N_phi = 16. The same form is 480,929 T at N_phi = 8 and 194,456 at N_phi = 4. It stays as a named variant (`measure_exact` in `counts.json`, assembly `exact` in `manifest.json`) with unchanged hashes, so those numbers stay reproducible.

**The family row at N_phi = 8** (ruling of 2026-12-19, after the N_phi = 4 row was marked a gate count only). The 8^2 family row moved from N_phi = 4 to N_phi = 8, 3 qubits per site, and `family_8x8_nphi8` builds it. With the grid rule of section 2 its eight field values are 0.961 apart against a site width of 0.531, 1.81 site widths, and the first gap of an oscillator of the site width on that grid is 8.6% low (61% at N_phi = 4, section 10). The QFT at three qubits has one controlled-T, so this circuit uses the 30 workspace qubits, unlike the N_phi = 4 circuit. `family_8x8_nphi4` stays as the record of the superseded row, with its files and hashes unchanged.

The circuit is the evolution only. The ramp that prepares the false vacuum and the false-vacuum projector of the readout are not built. The model carries both at 0 T with no construction (`UNSOURCED` in docs/CIRCUIT_STATUS.md), and the chapter says its count omits them.

## 1. Files

| file | content |
|---|---|
| `build.py` | the generator. `Instance`, `digitization` (classical coefficients), the blocks, `build_step_unit`, `build_circuit`, the walkers `count_gates`, `count_by_block`, `weighted_depth`, `rotation_layers`, and the OpenQASM 3 writer. Run as a script it writes the one-step files and `manifest.json`. |
| `verify_independent.py` | the reference and the checker. It imports nothing from `build.py`: its own QASM parser, its own numpy simulator with measurement and classical control, the lattice energy and the kinetic matrix from their definitions. Run as a script it assembles the full circuits from the exported files as `manifest.json` says, checks them block by block, recounts them and compares their hashes. |
| `test_circuit.py` | pytest checks (section 4). |
| `count.py` | walks the circuits, imports the model, writes `counts.json`, prints the tables. |
| `counts.json` | every count below, per block and total, for nine variants of each N_phi = 16 and N_phi = 8 instance and five at N_phi = 4, with the model values and ratios. |
| `bubble_6x6_nphi16_step.qasm` | OpenQASM 3, one Trotter step of the 6^2 benchmark (174 qubits, 8,532 gates, 0.18 MB). Repeats 20 times. |
| `bubble_6x6_nphi16_step_toffoli.qasm` | the same step as a unitary gate list (7,884 gates). |
| `family_8x8_nphi8_step.qasm`, `family_8x8_nphi8_step_toffoli.qasm` | one step of 8^2 at N_phi = 8 (222 qubits, 7,552 and 7,168 gates). Repeats 12 times. |
| `family_8x8_nphi4_step.qasm` | one step of 8^2 at N_phi = 4 (128 qubits, 2,944 gates), the superseded row. Repeats 12 times. |
| `family_8x8_nphi16_step.qasm`, `family_8x8_nphi16_step_toffoli.qasm` | one step of 8^2 at N_phi = 16 (286 qubits, 15,168 and 14,016 gates). Repeats 12 times. |
| `manifest.json` | for each step file the repetition count, the instance parameters, and under `full_circuits` three ways to assemble a full circuit from it (`headline`, `exact`, `explicit`). Each record has its own `prologue`, `first_step_replace` and `epilogue`, its product and boundary, gate counts and a hash. The 6^2 `headline` records also carry the 10-step early-time circuit. |
| `statevector_checks.json` | record of the statevector checks at 25 and 28 qubits, run once on a 32-core workstation. Records without a `product` are first-order circuits. |
| `independent_check.py`, `independent_check.json` | the checker of the review and its record (section 10). It imports nothing from `build.py`, `count.py` or `verify_independent.py`. The build pass extended it to the headline form on 2026-12-19 and rewrote the record. |
| `mutation_rerun.json` | the mutation runs of section 10 on the generator of the ruling of 2026-12-19 (run on 2026-12-20): the 44 mutants of the earlier rerun and 18 new ones. All 62 fail the suite. |
| `mutations/` | the scripts of those mutation runs: the mutant lists, the runner and the parser of the logs. |
| `review2/` | the code and run logs of the second independent review of 2026-12-20 (section 10). |

The full circuits are 0.7 to 3.8 MB each and are not committed. The steps 2 to n are identical, so each file holds one such step. `manifest.json` gives three assemblies without the generator, by one rule: the declarations of the step file, the lines of the record's `prologue`, the gate lines of the step file with the lines of the record's `first_step_replace` exchanged, repetitions - 1 further copies of the gate lines, and the lines of the record's `epilogue`.

- `headline`, the circuit of the table above. `first_step_replace` exchanges 1,692 of the 8,532 lines at 6^2 (704 at 8^2 and N_phi = 4, 1,600 at N_phi = 8, 3,008 at N_phi = 16): every rotation of the diagonal layer of step 1, on-site and link, at half its angle. The weight-1 on-site rotations of step 1 also carry the first centering layer, which is not halved. Only angles of `rz` lines change. There is no prologue and no epilogue. The result is the text that `python circuits/ch08_scalar_bubble/build.py --full` writes (`*_20steps.qasm`, `*_12steps.qasm`), by hash. The early-time circuit of the slope measurement is the same assembly with 10 repetitions (`early_time` in the record, `bubble_6x6_nphi16_10steps.qasm`).
- `exact`, the first-order circuit of before the ruling. It exchanges 144 lines at 6^2, the weight-1 on-site rotations with the first centering layer, and its `epilogue` is the last centering layer (144 lines). 911,117 T at 6^2. Its hash is the one it had before the ruling.
- `explicit`, first order with both centering layers as their own gates: `prologue`, 20 copies of the step file, `epilogue`. 912,783 T at 6^2.

| headline assembly | gates | sha256 |
|---|---|---|
| 6^2, measured uncompute (`bubble_6x6_nphi16_step.qasm`) | 170,640 | `6c494084d756084348097c157369456b1490f46cc1a0c3b6495674de7b036ad7` |
| 6^2, unitary (`bubble_6x6_nphi16_step_toffoli.qasm`) | 157,680 | `946509b5a042a2c8b7fa0644821e8058218a2d44b8a1419fe1cc98f2aadf47f2` |
| 6^2, 10 steps, measured uncompute | 85,320 | `582a5e52e298cd97f7e567f9a511379eb9cb60b84bd61cb49df6cee4b4476cd6` |
| 8^2, N_phi = 8, measured uncompute | 90,624 | `03702cd61a28f3a1ea067756379626a1bf20e415f5c611dfe7bb80ac27223e70` |
| 8^2, N_phi = 8, unitary | 86,016 | `a3621cc6ae53d1d2ab83c3672f9a300744c6bb90ff113602198351db3e73840f` |
| 8^2, N_phi = 4 (superseded) | 35,328 | `07e4961ae33c7bbfa72f6a16f8f80ee2f6d4b8d7f6486d88bc418c4acd72fae3` |
| 8^2, N_phi = 16, measured uncompute | 182,016 | `33dd2f6717dcbd5772f5cab2cf5e366051c99a6aacd5011dbeb7977a587dd7e5` |
| 8^2, N_phi = 16, unitary | 168,192 | `16657888360554fb1e98e8f65cead04bb9546d70c94a3e7b668da0251dfb7b55` |

The generator refuses to write a manifest whose records do not assemble to its own full text (`assembly_record` raises), and the suite tests that refusal. `verify_independent.py` and the suite build all three assemblies of each step file from the committed files and check them.

Run from the repository root:

```
python circuits/ch08_scalar_bubble/build.py                # one-step QASM files and manifest.json
python circuits/ch08_scalar_bubble/build.py --full         # also the full circuits
python circuits/ch08_scalar_bubble/count.py                # counts.json and the tables
python -m pytest circuits/ch08_scalar_bubble/test_circuit.py -q -p no:cacheprovider
python circuits/ch08_scalar_bubble/verify_independent.py   # exported files and their assemblies block by block, and a recount
python circuits/ch08_scalar_bubble/independent_check.py    # the checker of the review, about 1 to 2 minutes
```

Other sizes: `build.build_circuit(build.Instance("name", dims, n_q, n_steps), cphase, boundary, product=product)` for any periodic lattice in any number of dimensions. The defaults are the headline.

## 2. How the circuit maps to the chapter

The chapter's potential is V_eff = m_phi^2 phi^2/2 - g phi^3 + lambda phi^4/4 with the false vacuum at phi = 0. In lattice units (a = 1, h = a m_phi = 0.5) the Hamiltonian is

  H = sum_x [ Pi_x^2/2 + h^2 s^2 U(phi_x/s) ] + (1/2) sum_links (phi_x - phi_y)^2,  U(chi) = chi^2/2 - chi^3/2 + alpha chi^4/8,

with alpha = lambda m_phi^2 / (2 g^2) and s = sqrt(h alpha m_phi / (2 lambda)). This is the scaled form of `applications/ch08_baryogenesis/bubble/critical_bubble.py`. One step of length tau = dt/a = 0.2 is

  U_K(tau) U_V(tau),  U_V = exp(-i tau [potential + gradient]) first,  U_K = prod_x exp(-i tau Pi_x^2/2).

The chapter calls the steps first order with omega_max dt about 0.6. The circuit has 0.574. Since the ruling of 2026-12-19 the headline orders the same steps as the second-order field-basis product (U_K U_V)^(n-1) U_K U_V(tau/2).

- Register: n_q = log2 N_phi qubits per site, qubit q of a site carries bit q of the grid index j. Site (x_0, x_1) is register x_0 L + x_1. The workspace qubits follow the field register.
- Field grid (arXiv:2210.07985 Eqs. phiqub, piqub): phi_j = phi_c + dphi (j - (K-1)/2), K = N_phi, so phi - phi_c = -(dphi/2) sum_q 2^q Z_q. The conjugate grid has spacing dpi = 2 pi / (K dphi), and Pi is diagonal after the centered Fourier transform F = D QFT^dag D up to a phase, with D a layer of single-qubit phases (Eq. fftqft).
- Model instances: `count.py` asserts that the generator defaults equal the model's V, N_phi, step counts, dt, a m_phi and N_anc (`v_2028`, `n_phi`, `n_trot_2028`, `v_family`, `n_phi_family`, `n_phi_small`, `n_trot_family`, `dt`, `a_mphi`, `n_anc_2028`). The superseded N_phi = 4 row is compared with the model's records `superseded_family_8x8_nphi4_*`.

Stand-ins. The chapter and the model fix neither the couplings nor the field grid of the 2028 benchmark. The exported angles use:

- alpha = 0.5, the potential shape the chapter states for its 2033 nucleation point.
- lambda = 0.194 m_phi. At this value the uniform-path action of the study on the 3/m_phi lattice (`bubble_results.json`, `vacuum_2028`, 6.26 in units alpha m_phi / 2 lambda) is 8.06, the action the model's assumed decrement implies (`bounce_action_implied_2028` = 8.05).
- the grid from the sampling rule of the study (`n_sigma_supported`): the phi range K dphi holds the distance between the two vacua plus n sigma on both sides, the Pi range holds n sigma on both sides, and (K dphi)(K dpi) = 2 pi K fixes n. The widths are the free-field site widths in the false vacuum. This gives dphi = 0.608 and n = 5.2 at N_phi = 16, dphi = 0.961 and n = 3.3 at N_phi = 8, and dphi = 1.58 and n = 2.0 at N_phi = 4. The site width is 0.531 on the 8^2 lattice.

The counts do not depend on these values unless an angle lands on a multiple of pi/4. None does.

Gate set: Clifford (h, x, z, s, sdg, cx, cz), t and tdg, ccx, and rz with an angle that is not a multiple of pi/4. Rotations by multiples of pi/4 are written as Clifford or T gates. Every arbitrary rotation stays an explicit rz with its angle. The default variant also has a measurement of one ancilla and a cz and an x conditioned on its outcome. The walker raises an error on any other gate.

## 3. The blocks

One step, in the order the blocks act:

| block | action | construction | per site and step at N_phi = 16 (N_phi = 8, N_phi = 4) |
|---|---|---|---|
| `onsite` | exp(-i tau f(phi_x)), f = potential + the phi^2 share of the gradient | one R_z per Z-string of weight 1 to 4, each on a CNOT ladder. Count of arXiv:2407.13819 Eq. rzTrotter. The quadratic and quartic strings equal the closed forms of arXiv:2210.07985 Eqs. trphi2 and trphi4 (tested). The cubic term and the offset phi_c add the strings of weight 1 and 3. The angles are the Walsh transform of tau f on the grid. | 15 rotations (7, 3) |
| `link` | exp(+i tau w x_x x_y) on each link, x = phi - phi_c | n_q^2 ZZ rotations (arXiv:2210.07985 Eq. trphijphik), two links per site | 32 rotations (18, 8) |
| `qft_inv` | swap-free inverse QFT | H and controlled phases pi/2^k. k = 1: controlled-S, 3 T. k = 2: Toffoli into an ancilla, T, uncompute. k = 3: Toffoli, R_z(pi/8), uncompute. This is the model's `qft_cost`. | 3 Toffoli + 11 T + 1 rotation (1 Toffoli + 7 T, 3 T) |
| `pi2` | exp(-i tau p^2/2) in the Fourier basis | C(n_q, 2) ZZ rotations with bit-reversed weights (arXiv:2210.07985 Eq. trpi2) | 6 rotations (3, 1) |
| `qft` | swap-free QFT | as `qft_inv` | 3 Toffoli + 11 T + 1 rotation (1 Toffoli + 7 T, 3 T) |

Total per site and step: 55 rotations, 6 Toffoli and 22 T at N_phi = 16, which is the model's 55 rotations + 64 T. At N_phi = 8: 28 rotations, 2 Toffoli and 14 T, the model's 28 rotations + 28 T. At N_phi = 4: 12 rotations and 6 T.

The uncompute of the AND ancilla has three variants (`cphase`):

- `measure` (default, the model's accounting): H on the ancilla, measure, and on outcome 1 a CZ on the two controls and an X on the ancilla (arXiv:1709.06648 Fig. 3). No T gate.
- `toffoli`: a second Toffoli. A unitary gate list, 12 Toffoli per site and step.
- `no_ancilla`: the controlled phase as P(lam/2), P(lam/2), CX, P(-lam/2), CX. No ancilla, three rotations for each pair at distance 2 or 3.

The centering layers. exp(-i tau Pi^2/2) = D^dag W Phi W^dag D on a site, with W the swap-free QFT, Phi the `pi2` phases and D = prod_q P_q(pi (K-1) 2^q / K). Everything between two kinetic layers is diagonal, so D and D^dag cancel between steps and the evolution is D^dag (step)^n D. There are three ways to place the two layers that are left (`boundary`):

- `readout_dropped` (default since the ruling of 2026-12-19): the first D is added to the angles of the weight-1 on-site rotations of step 1, at no gate. The last D^dag is omitted. It is diagonal in the field basis, so a readout of the field does not see it. This is the model's accounting.
- `exact`: as `readout_dropped` with the last D^dag as the block `centering_out`: two rotations, one T and one S per site at N_phi = 16, one rotation, one T and one S at N_phi = 8, one T, one Z and one S at N_phi = 4.
- `explicit`: both layers as their own gates.

The product (`product`):

- `second_order` (default since the ruling): every angle of the diagonal layer of step 1, on-site and link, is multiplied by one half (`first_step_scale`). The first centering layer is then added in full to the halved weight-1 angles. The kinetic layers and the steps 2 to n are unchanged. The circuit is (K V)^(n-1) K V^(1/2). Its field-basis probabilities are those of the Strang product.
- `first_order`: (K V)^n, the circuit of before the ruling.

No gate count depends on the product. Half an angle is still an arbitrary rotation, and none lands on a multiple of pi/4.

## 4. What was verified

The reference is `verify_independent.py`. It evaluates the lattice energy sum_x h^2 s^2 U(phi_x/s) + (1/2) sum_links (phi_x - phi_y)^2 directly, builds exp(-i tau Pi^2/2) as a dense K x K matrix from the centered discrete Fourier transform, and takes the lattice links from coordinates. It recomputes the field grid from the physical inputs. It has no Z-strings and no QFT circuit. It forms both products, (K V)^n and (K V)^(n-1) K V^(1/2), and the Strang product with its last half layer. Tolerance: 1e-9 on every amplitude after removing one global phase. Observed errors are at or below 2e-14. Field-basis probabilities are compared without any phase removed.

| check | size | reference | observed max error |
|---|---|---|---|
| controlled phase, three variants, pi/2 to pi/16, both signs, every measurement record | 2 + 1 qubits, dense | diag(1, 1, 1, e^(i lam)), ancilla back in zero | below 1e-15 |
| swap-free QFT and its inverse, three variants, n_q = 1 to 4, every record | up to 4 + 1 qubits, dense | Fourier matrix with bit reversal | below 1e-14 |
| kinetic block, three variants, n_q = 2, 3, 4, all 64 records at n_q = 4 | 4 + 1 qubits, dense | D exp(-i tau Pi^2/2) D^dag, every outcome at probability 1/2 | 2e-15 |
| diagonal layer, every configuration of the lattice | 8 to 12 qubits (rings of 2 and 3 sites, 2x2, 3x2) | lattice energy | below 1e-13 |
| diagonal layer, site by site and link by link | up to 6^2 at N_phi = 16 (144 qubits) | every site on its K values, every link on its K^2 pairs | 4e-15 |
| complete circuits, 3 variants x 3 boundaries x 2 products, 2 or 3 steps | 7 lattices, 4 to 16 qubits (N_phi = 4, 8 and 16), statevector on a random state | the product of the reference for that circuit, with and without the last centering layer. Each circuit is also asserted to miss the other product | 2e-14 |
| complete circuits, 2 steps, headline form and first order | 18 qubits: 3x3 at N_phi = 4, 2x2 at N_phi = 16 with 2 ancillas, 3x2 at N_phi = 8 as `no_ancilla` | same | 2e-16 |
| headline form, field-basis probabilities | 6 lattices, 6 to 18 qubits, 2 to 5 steps, `measure` and `toffoli` | the Strang product of the reference with its last half layer. The first-order product for contrast | equal to Strang below 1e-13. Different from first order by more than 1% of the largest probability |
| first-order circuits, 2 steps, on a 32-core workstation (`statevector_checks.json`) | 25 qubits: 3x2 at N_phi = 16. 28 qubits: 3x3 at N_phi = 8, `measure` and `toffoli` | (K V)^2 of the reference | 1.1e-16 |
| headline form, 2 steps, on a 32-core workstation (`statevector_checks.json`) | 25 qubits: 3x2 at N_phi = 16, `measure`. 28 qubits: 3x3 at N_phi = 8, `measure` | (K V)(K V^(1/2)) of the reference, and the Strang field probabilities | amplitudes 8.3e-17 and 8.0e-18 (largest amplitude 1.0e-3 and 3.7e-4). Probabilities 4.4e-20 and 4.8e-21 from Strang, and 1.0e-6 and 1.1e-7 from first order, the size of the largest probability |
| final state against the measurement record | 14 qubits, three different records | the three states are equal | below 1e-9 |
| the seven exported one-step files, block by block | 174, 128, 222 and 286 qubits | text below | 4.2e-15 |
| the full circuits, all steps, block by block: the four headline circuits, their first-order and `exact` forms, the `toffoli` forms, the 21 assemblies of `manifest.json` (`headline`, `exact` and `explicit` of each step file) and the two 10-step assemblies | 174, 128, 222, 286 qubits. 35,328 to 182,528 gates | text below | 7.3e-15 |
| the committed files as the headline circuit and as the first-order circuit | the seven `headline` and the seven `exact` assemblies, and the 10-step headline | text, hash, counts and T total equal to the generator's full circuit and to `counts.json` | exact |
| qiskit `Operator`, `toffoli` variant, two steps, headline form and first order | 8 + 1 qubits | the matrix of the product from the reference step matrices | below 1e-9 |
| qiskit-aer, `measure` variant with mid-circuit measurement, two steps, headline form and first order | 9 + 1 qubits | the product of the reference, and the Strang probabilities for the headline form | below 1e-9 |
| Walsh coefficients of phi^2 and phi^4 | n_q = 2 to 5 | closed forms of arXiv:2210.07985 Eqs. trphi2, trphi4 | below 1e-11 |
| QASM | all files | text equal to a fresh export. Reload with `qiskit.qasm3.loads`, same gate counts | exact |
| counts | the full circuits | the walker of `build.py` against a recount of the QASM text by the checker | exact |

Block by block. The checker reads the QASM text and cuts the gate list by structure alone into contiguous pieces that exhaust it: per step one diagonal layer and one kinetic block per site, and at the end the last centering layer if the circuit has one. That is 740 pieces for the 6^2 headline and 780 for each 8^2 headline, and one more for a circuit with the last centering layer.

- A diagonal layer is read as a parity network. The CNOTs must return every qubit to itself, and every rotation is then a phase on a Z-string. The strings are grouped by the sites they touch. A group on one site is compared on all K values of that site. A group on two sites must sit on a link of the lattice and is compared on all K^2 pairs. Every link must appear. The reference splits (w/2)(phi_x - phi_y)^2 into its two-site part and its one-site means, so the site and link phases add up to tau times the lattice energy on every configuration.
- A kinetic block is run as a dense matrix on its site and its ancilla for every one of its 64 measurement records. The result must be D exp(-i tau Pi^2/2) D^dag with the ancilla in zero and every outcome at probability 1/2. Blocks with the same gate sequence on relabelled qubits are run once.
- In step 1 the site phases must include D. In the headline form the site and link phases of step 1 are compared with the reference at half the step, and D is compared in full. A circuit with a last layer must have D^dag there. In the headline any gate after the last kinetic block is an error.

With these the 174-qubit headline is the product (prod_x B_x V)^19 (prod_x B_x) V^(1/2) D with B_x = D K_x D^dag and V exact on their whole domain. Since D commutes with V, this is D (K V)^19 K V^(1/2), the headline product followed by a layer that is diagonal in the field basis. The first-order circuit is D^dag (prod_x B_x V)^20 D = (K V)^20 in the same way. The same identities are checked numerically by the statevector rows.

Tests that fail for a wrong circuit. At 13 qubits: a link left out, one Z-string left out, the classically controlled CZ left out, a T in place of a Tdg, one kinetic angle 5% off, no centering layers, QFT and inverse QFT exchanged, the cubic term with the opposite sign. Each is asserted to miss the reference by more than 1e-3 of the largest amplitude. At full size, inside the 20-step 6^2 circuit: one on-site angle changed by 1e-3 on site 29 of step 13, one link angle in step 17, one kinetic angle on site 35 of step 19, one CZ correction left out in step 7, one ancilla reset left out in step 3, a link moved to a site that is not a neighbour, a kinetic block left out, the last centering layer left out. Each is asserted to be found by the block check.

Faults of the second-order form. Ten single faults are made from the headline circuit, at 13 qubits and 3 steps and again inside the 174-qubit circuit: the on-site rotations of one site in step 1 at the full angle, one link of step 1 at the full angle, half angles in step 2 as well, the kinetic layer of step 1 at half the step (on every site, and on one site), the first centering layer halved with the diagonal layer, the centering layer dropped at the wrong end (the first dropped, the last kept), both centering layers dropped, the last centering layer kept, and the last centering layer in place of the first. At 13 qubits each misses the reference amplitudes by more than 1e-3 of the largest amplitude. Nine also miss the second-order field probabilities. The tenth, the last centering layer kept, has the same probabilities: it is a diagonal layer at the end, which is the assumption of the headline. At full size the block check finds all ten, seven by an error above 1e-3 in the layer concerned and the three with a last centering layer by the gates left after the last step. Six of the faults are also written into the generator (half angles in step 2, link angles of step 1 not halved, on-site angles of step 1 not halved, centering phases halved, a factor one quarter, the kinetic step halved in step 1), and each rebuilt circuit misses the reference. A manifest whose `headline` record is taken from a circuit with half angles in step 2 is refused by the generator.

Mutations of the generator. Eighteen single faults were written into a copy of `build.py`, one at a time, and the suite was run on each copy with the exported files as they are here. The faults: the sign of the link angle, the phi^2 share of the gradient left out, the kinetic weights not bit-reversed, a QFT angle halved, the CZ correction left out, the ancilla reset left out, the first centering layer merged with the wrong sign, the last centering layer not inverted, on-site angles 1e-4 off on sites 20 and up, on-site angles 1e-4 off from step 9 on, the phase on a control in place of the ancilla, a CNOT ladder not closed, half the links of each axis left out, the conjugate spacing with K - 1 in place of K, a phase of 3 pi/4 written as S, the kinetic step at tau/2, a controlled-S with the wrong sign, and a Toffoli of the unitary uncompute on the wrong control. The suite failed on all eighteen. The 3 pi/4 fault touches only the first centering layer of the `explicit` assembly at N_phi = 4. In the first pass only the comparison of a fresh export with the committed files found it. Two N_phi = 4 lattices were then added to the statevector tests, and these find it directly. The mutated copies are not in the repository. These eighteen runs are of the generator of before the ruling of 2026-12-19 and were not repeated. The mutation set of section 10 was run on the new generator on 2026-12-20.

Result of the last run (2026-12-19, with the N_phi = 8 family row): 280 tests passed and none was skipped, in about 3 minutes. `verify_independent.py`: every piece of the seven step files, the 21 assemblies and the two 10-step assemblies within tolerance, largest error 7.3e-15 (1.8e-15 at N_phi = 8), every hash and count as in `manifest.json`. `independent_check.py`: section 10. The statevector runs at 25 and 28 qubits of `statevector_checks.json` are not part of the suite, which checks their record against the circuit the generator writes today. The 25-qubit first-order run took 12 minutes and each 28-qubit run 81 to 82 minutes on one core. The 25-qubit headline run took 36 minutes on one core of the same machine under load, and the 28-qubit headline run at N_phi = 8 took 84 minutes.

## 5. What was not verified

- No benchmark circuit was run as one statevector. The 6^2 circuit has 174 qubits. It is checked as a product of blocks, each exact on its whole domain (section 4).
- No periodic 2D lattice with four distinct neighbours per site was run as a statevector at N_phi = 16. The smallest, 3x3, has 36 qubits. The 3x3 lattice was run at N_phi = 4 (18 qubits) and N_phi = 8 (28 qubits, both products), and N_phi = 16 on 3x2 (25 qubits, both products) and smaller.
- Rotation synthesis. The rz gates stay symbolic and the T per rotation is the formula `common.t_per_rotation`. No synthesizer is installed. The synthesis error budget was not simulated.
- The preparation ramp, the false-vacuum projector and the readout. They are not built, and the model has no construction for them.
- The assumption of the headline. That the readout is in the field basis is a ruling. The false-vacuum projector is not built, so no test can check it.
- The physics of the instance: the Trotter error at omega_max dt = 0.57, the digitization error, and whether the stand-in couplings give a decay in the window. No test covers them on the benchmark lattice. The first two were sized on toy problems, for the first-order and for the headline product (section 10).
- The second independent review did not cover the 8^2 circuit at N_phi = 16 (section 10).
- The T-depth is a schedule on the circuit's own qubits with no routing and no limit from magic-state supply. The time of a measurement and its classical feed-forward is taken as zero in the T-depth. The reaction depth of the ruling of 2026-12-20 counts each measurement layer as one more layer (`reaction_depth`, `measurement_layers` in `counts.json`). Neither is a compiled lattice-surgery depth.
- Minimality. The counts are upper bounds for these constructions. The CNOT ladders were not optimized.
- The suite checks the `no_ancilla` variant and the variants with other workspace sizes on reduced lattices only. `independent_check.py` checks them block by block at full size (section 10).

## 6. Counts

From `python circuits/ch08_scalar_bubble/count.py` (`counts.json`). Convention from `estimates/common.py`: 4 T per AND with measured uncompute (`toffoli_t`, "and", ruling 2026-12-20), T per rotation = `t_per_rotation(eps_rot_for(N_rot, 1e-2))` with N_rot the rotations of the complete circuit, per shot, serial, one machine. The model's c_T is the T per site and step. Model values are from `price_instance(a, V, steps, N_phi, 0, 2)`, `scalar_counts`, `model(a, "2028").intermediates` and `INSTANCE_ROWS`.

The 2028 benchmark, 6^2 at N_phi = 16, 20 steps (the headline):

| item | circuit | model | circuit / model |
|---|---|---|---|
| logical qubits | 174 (144 + 30 workspace) | 174 (144 + 30) | equal by allocation (section 7) |
| on-site polynomial, rotations | 10,800 | 10,800 | 1 |
| gradient links, rotations | 23,040 | 23,040 | 1 |
| kinetic pi^2, rotations | 4,320 | 4,320 | 1 |
| QFT controlled phase, rotations | 1,440 | 1,440 | 1 |
| QFT exact T (4 per AND + T gates) | 33,120 | 33,120 | 1 |
| last centering layer, rotations | 0 | 0 | |
| last centering layer, T gates | 0 | 0 | |
| N_rot | 39,600 | 39,600 | 1 |
| N_Toffoli | 4,320 | 4,320 | 1 |
| N_T_fixed | 15,840 | 15,840 | 1 |
| eps_rot | 5.025e-4 | 5.025e-4 | 1 |
| T per rotation | 21.802 | 21.802 | 1 |
| T per site and step | 1,245.1 | 1,245.1 | 1 |
| T total | 896,492 | 896,492 | 1 |

The model's Toffoli and T-gate counts are its intermediates `n_toffoli` and `n_t_gates`, added with the ruling. The same holds on every line of the 8^2, N_phi = 16 row. The superseded 8^2, N_phi = 4 row is equal on every gate count and differs in qubits (128 against 158). `counts.json` lists the items that differ under `line_items_differing_from_model`: none at 6^2, `logical qubits` at N_phi = 4, none at N_phi = 16 and none at N_phi = 8.

The family row, 8^2 at N_phi = 8, 12 steps (headline form):

| item | circuit | model | circuit / model |
|---|---|---|---|
| logical qubits | 222 (192 + 30 workspace) | 222 (192 + 30) | equal by allocation (section 7) |
| on-site polynomial, rotations | 5,376 | 5,376 | 1 |
| gradient links, rotations | 13,824 | 13,824 | 1 |
| kinetic pi^2, rotations | 2,304 | 2,304 | 1 |
| QFT controlled phase, rotations | 0 | 0 | |
| QFT exact T (4 per AND + T gates) | 16,896 | 16,896 | 1 |
| last centering layer, rotations and T gates | 0 and 0 | 0 and 0 | |
| N_rot | 21,504 | 21,504 | 1 |
| N_Toffoli | 1,536 | 1,536 (`family_8x8_nphi8_n_toffoli`) | 1 |
| N_T_fixed | 10,752 | 10,752 | 1 |
| eps_rot | 6.819e-4 | 6.819e-4 | 1 |
| T per rotation | 21.296 | 21.296 | 1 |
| T per site and step | 618.28 | 618.28 | 1 |
| T total | 474,840.88 | 474,840.88 | 1 |

At three qubits per site the QFT has two controlled-S gates and one controlled-T, and no controlled phase at distance 3, so it has no rotation.

Per block (T at 21.802 per rotation):

| block | calls | Toffoli | rotations | T gates | T total |
|---|---|---|---|---|---|
| `onsite` | 720 | 0 | 10,800 | 0 | 235,465 |
| `link` | 1,440 | 0 | 23,040 | 0 | 502,325 |
| `qft_inv` | 720 | 2,160 | 720 | 7,920 | 32,258 |
| `pi2` | 720 | 0 | 4,320 | 0 | 94,186 |
| `qft` | 720 | 2,160 | 720 | 7,920 | 32,258 |

Variants of the four instances (same walker). The first row of each instance is the headline. Rows marked first order are the circuits of before the ruling of 2026-12-19, under the names they had.

| instance | variant in `counts.json` | product | logical qubits | Toffoli | rotations | T gates | T total | T / model | T-depth |
|---|---|---|---|---|---|---|---|---|---|
| 6^2, N_phi = 16 | `measure_second_order_readout_dropped` (headline) | second order | 174 | 4,320 | 39,600 | 15,840 | 896,492 | 1.0000 | 16,736 |
| | `toffoli_second_order_readout_dropped` (unitary headline) | second order | 174 | 8,640 | 39,600 | 15,840 | 913,772 | 1.0193 | 16,976 |
| | `measure_second_order_exact` | second order | 174 | 4,320 | 39,672 | 15,876 | 898,157 | 1.0019 | 16,757 |
| | `no_ancilla_second_order_readout_dropped` | second order | 144 | 0 | 51,120 | 12,960 | 1,138,323 | 1.2698 | 18,614 |
| | `measure_exact` (headline before the ruling) | first order | 174 | 4,320 | 39,672 | 15,876 | 898,157 | 1.0019 | 16,757 |
| | `measure_readout_dropped` | first order | 174 | 4,320 | 39,600 | 15,840 | 896,492 | 1.0000 | 16,736 |
| | `measure_explicit` | first order | 174 | 4,320 | 39,744 | 15,912 | 899,823 | 1.0037 | 16,780 |
| | `toffoli_exact` | first order | 174 | 8,640 | 39,672 | 15,876 | 915,437 | 1.0211 | 16,997 |
| | `no_ancilla_exact` | first order | 144 | 0 | 51,192 | 12,996 | 1,140,003 | 1.2716 | 18,635 |
| 8^2, N_phi = 4 (superseded) | `measure_second_order_readout_dropped` (headline) | second order | 128 | 0 | 9,216 | 4,608 | 194,392 | 1.0000 | 2,766 |
| | `measure_exact` | first order | 128 | 0 | 9,216 | 4,672 | 194,456 | 1.0003 | 2,767 |
| | `measure_explicit` | first order | 128 | 0 | 9,216 | 4,736 | 194,520 | 1.0007 | 2,768 |
| 8^2, N_phi = 16 | `measure_second_order_readout_dropped` (headline) | second order | 286 | 4,608 | 42,240 | 16,896 | 958,519 | 1.0000 | 11,545 |
| | `toffoli_second_order_readout_dropped` (unitary headline) | second order | 286 | 9,216 | 42,240 | 16,896 | 976,951 | 1.0192 | 11,761 |
| | `no_ancilla_second_order_readout_dropped` | second order | 256 | 0 | 54,528 | 13,824 | 1,217,130 | 1.2698 | 11,196 |
| | `measure_exact` (headline before the ruling) | first order | 286 | 4,608 | 42,368 | 16,960 | 961,487 | 1.0031 | 11,566 |
| | `toffoli_exact` | first order | 286 | 9,216 | 42,368 | 16,960 | 979,919 | 1.0223 | 11,782 |
| | `no_ancilla_exact` | first order | 256 | 0 | 54,656 | 13,888 | 1,220,125 | 1.2729 | 11,217 |
| 8^2, N_phi = 8 | `measure_second_order_readout_dropped` (headline) | second order | 222 | 1,536 | 21,504 | 10,752 | 474,841 | 1.0000 | 6,980 |
| | `toffoli_second_order_readout_dropped` (unitary headline) | second order | 222 | 3,072 | 21,504 | 10,752 | 480,985 | 1.0129 | 7,052 |
| | `measure_second_order_exact` | second order | 222 | 1,536 | 21,568 | 10,816 | 476,321 | 1.0031 | 7,000 |
| | `no_ancilla_second_order_readout_dropped` | second order | 192 | 0 | 26,112 | 9,216 | 569,498 | 1.1993 | 6,276 |
| | `measure_exact` | first order | 222 | 1,536 | 21,568 | 10,816 | 476,321 | 1.0031 | 7,000 |
| | `measure_readout_dropped` | first order | 222 | 1,536 | 21,504 | 10,752 | 474,841 | 1.0000 | 6,980 |
| | `measure_explicit` | first order | 222 | 1,536 | 21,632 | 10,880 | 477,801 | 1.0062 | 7,022 |
| | `toffoli_exact` | first order | 222 | 3,072 | 21,568 | 10,816 | 482,465 | 1.0161 | 7,072 |
| | `no_ancilla_exact` | first order | 192 | 0 | 26,176 | 9,280 | 570,988 | 1.2025 | 6,296 |

The counts of a second-order circuit equal those of the first-order circuit with the same boundary and uncompute. The ruling moved the headline from `measure_exact` to the first row: at 6^2 72 rotations and 36 T gates fewer, 1,665 T fewer (0.18%). At 8^2 it is 64 T gates fewer at N_phi = 4, 64 rotations, 64 T gates and 1,480 T fewer at N_phi = 8, and 128 rotations, 64 T gates and 2,968 T fewer at N_phi = 16.

At N_phi = 4 the QFT is one controlled-S and uses no ancilla, so the three `cphase` variants are one gate list.

The early-time circuit of the slope measurement, 6^2 at 10 steps: 443,341 T, the model's `slope_t_early`. With the circuit counts at both times, the model's 1.8e4 shots per time and its 1e-6 s per T gate, the campaign is 24,354 s in the circuit and in the model, 6.8 h. The first-order circuit with the last centering layer had 444,965 T and 24,413 s.

T-depth. Convention: a Toffoli is one layer, a T gate one layer, a rotation 21.8 layers, each gate as soon as its qubits are free, no limit on rotations in flight. The 6^2 headline has 16,736 with 30 workspace qubits. The model's input is 28,779 to 30,929 (`t_depth_scaled`), derived with at most 30 and 29 rotations in flight (card R4-ch08-N02-F, accepted 2026-12-22. It was 29,700 to 38,500). A greedy schedule of this circuit with that limit has 1,369 and 1,322 rotation layers, 29,847 and 28,823 at 21.8 per layer, inside the model's range. With 10 rotations in flight it is 86,381. The model records the three numbers (`t_depth_circuit_unlimited_2028`, `rotation_layers_circuit_2028`) and no wall uses them. The 8^2, N_phi = 16 headline has 11,545, and 30,817 and 31,888 with 30 and 29 rotations in flight. The 8^2, N_phi = 8 headline has 6,980, and 15,290 and 15,801 with 30 and 29 rotations in flight. Its workspace sweep is in `counts.json`: 193 qubits and a T-depth of 59,602 with one workspace qubit, 256 and 5,255 with one per site.

Reaction depth (ruling 2026-12-20). The same walk with each mid-circuit measurement one layer: the 6^2 headline's 4,320 measurements form 240 layers in sequence (12 per step), and its reaction depth is 16,976, 240 above its T-depth. The 8^2, N_phi = 8 headline's 1,536 form 72 layers, reaction depth 7,052. The model adds the 240 layers to its T-depth input (`meas_layers_circuit_2028`). The T supply still sets the shot, so no wall moves.

Workspace of the 6^2 headline (T total unchanged):

| workspace qubits | logical qubits | T-depth |
|---|---|---|
| 1 | 145 | 100,384 |
| 10 | 154 | 21,656 |
| 30 | 174 | 16,736 |
| 36 (one per site) | 180 | 14,275 |

## 7. Where the circuit and the model differ

The first pass found five differences. The author ruled on them on 2026-12-19, and the model records the ruling under that date. No T line item of the headline now differs from the model.

Resolved by the ruling:

1. **Last centering layer.** The first-order circuit kept the block `centering_out` of section 3, once per shot: +0.18% of the 6^2 benchmark, +0.03% and +0.31% of the family rows. The ruling assumes a field-basis readout and omits the layer. The headline thus equals the model, which never counted it. The model keeps the count with the layer as a record (`t_with_last_centering_layer`, 911,117).
2. **Product formula.** The model counts n steps and does not fix the product. The ruling fixes the second-order field-basis form, at the same counts, under the same assumption.
3. **Workspace label.** The model's note called its 30 ancillas Trotter control and basin projector. A product formula has no control qubit. The note now calls them Fourier-transform workspace, the AND ancillas of the controlled phases, which is what the circuit uses them for.
4. **N_phi = 4 row.** The model's note marks the row as a gate count only: its four field values are 1.58 apart against a site width of 0.53, and the first oscillator gap on that grid is 61% low. A second ruling of the same day replaced the row by N_phi = 8 (`family_8x8_nphi8`), which matches the model on every line item, qubits included. The N_phi = 4 numbers stay as model records and its circuit stays here.
5. **Toffoli cost and uncompute.** Ruled 2026-12-19 at 7 T per Toffoli. Since the ruling of 2026-12-20 each AND is 4 T with measured uncompute at 0 T (arXiv:1709.06648). Measured uncompute of the controlled phases stays the model's convention and is stated as such in `qft_cost`.

What remains:

1. **The assumption.** The headline holds for a readout in the field basis. The false-vacuum projector is not built, so the assumption is a ruling and not a property the circuit checks. A readout outside the field basis needs the last half diagonal layer and the last centering layer: 1,692 + 72 rotations and 36 T gates more at 6^2, 949,442 T or 4.4% above the headline by the model's rule (`t_second_order_any_readout`). No circuit was built for that case.
2. **Workspace count at N_phi = 16 and 8.** The circuit needs one AND ancilla for each site whose QFT is in flight, so 145 qubits at least for 6^2 and 180 with one per site. It allocates the model's 30 and uses all 30, which gives the model's 174, 222 and 286. At N_phi = 8 the range is 193 to 256. The 30 is the chapter's number. No circuit derives it.
3. **Qubits at N_phi = 4.** The circuit has no Toffoli and uses 128 qubits and no workspace. The model record has 158. This was not ruled on, and the row is now superseded.
4. **Measured uncompute.** The headline has 4,320 measurements with classically controlled Clifford gates in the 6^2 circuit. As a unitary gate list the 6^2 circuit is 913,772 T, 1.9% above the model (`t_unitary_uncompute`, the uncompute AND at 4 T).
5. **T-depth.** Until 2026-12-22 the model's input, 29,700 to 38,500, came from `factory.json`, a file that is not in the repository. It is now the range 28,779 to 30,929 derived in `applications/ch08_baryogenesis/tdepth/derive_tdepth.py` (card R4-ch08-N02-F). It treats the 30 ancillas as 29 to 30 synthesis ancillas of the rotations in flight. While a site's QFT holds one of the 30, that qubit is not free for synthesis. With 30 workspace qubits and no limit on rotations in flight the circuit's T-depth is 0.54 to 0.58 of the input. With the limit of 30 and 29 rotations in flight it is 28,823 and 29,847, inside the input's range.

## 8. Choices the circuit forced

1. **Order inside a step.** The model counts one diagonal and one kinetic layer and does not order them. The circuit applies the diagonal layer first, which puts the leftover centering layer of section 3 at the end of the shot and not at the start. The same order puts the half diagonal layer that the headline omits at the end of the shot, where a field-basis readout does not see it.
2. **Field offset.** The grid is centered between the two vacua, not on the false vacuum. The offset moves coefficients between the strings of weight 1 to 4 and adds none.
3. **Gradient.** (phi_x - phi_y)^2 is split into -2 x_x x_y on the link and x^2 on the two sites, with x measured from the grid center, so a link has no single-qubit terms.
4. **Controlled-phase ancilla.** One ancilla per site in flight, taken from the workspace in turn (site x uses workspace qubit x mod 30). With 30 workspace qubits, 30 of the 36 QFTs of a layer run at once.
5. **Toffoli cost.** Each AND is a `ccx` and is counted at 4 T, the compute of an AND into a clean ancilla in arXiv:1709.06648, by the ruling of 2026-12-20. At the 7 T of before, the 6^2 circuit was 12,960 T higher (909,452 T).
6. **QFT.** Exact, with the textbook controlled phases. The approximate QFT of arXiv:2407.13819 is not used, as in the model.
7. **Stand-in couplings and grid** (section 2).

## 9. Caveats

- gridsynth, Qualtran and pyLIQTR are not installed and were not used.
- pyzx and stim are installed but were not used. No automated T-count optimization was run.
- The `measure` files use OpenQASM 3 measurement and `if`. Tools that need a unitary gate list can use the `_toffoli` files.
- All counts are for one machine, serial, one shot.

## 10. Review

The review was made on 2026-12-18, of the first-order circuit. What follows up to the caveats is its record. The last part of the section covers the ruling of 2026-12-19.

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
- The 40 mutants and four new ones on the added lines were run again. All 44 failed the suite both ways. That record was replaced on 2026-12-20 by the run on the new generator (below).
- `independent_check.py` was run again on the files as they are here and on the same 24 full circuits, written again by the generator with unchanged hashes. No count differs from `counts.json`, every block is within tolerance, and its 10 and 7 planted faults are found. `independent_check.json` was then still the record of the review. It was rewritten on 2026-12-19 (below).

Caveats from the review:

1. **Qubits.** The match 174 / 174 and 286 / 286 is by allocation (section 7, item 2). An index entry should read 145 to 180, 174 at the model's allocation.
2. **Trotter error of the specified step.** The chapter's systematics row has no estimate. The review ran 20 steps of the same tau on a 2x2 periodic lattice at N_phi = 16 from a Gaussian product state at the false vacuum, against second-order steps 64 times shorter. The first-order state has infidelity 0.189, a second-order product at the same step 0.016. The probability that every site is below the barrier top after 20 steps is 0.240 exact, 0.184 first order and 0.222 second order. The log ratio of that probability between 10 and 20 steps is 0.807 exact, 1.048 first order (+30%) and 0.872 second order (+8%). The state and the projector are choices of the check, the lattice has four sites, and the ramp and the real projector are not built. This sizes the error. It is not the benchmark observable.
3. **Second order at the same count.** The first-order product (K V)^n and the second-order one differ by half diagonal layers at the two ends. With half angles in the diagonal layer of step 1 the circuit is the second-order product up to a last half layer that a field-basis readout does not see. It changes angles and no count, under the same condition that allows `readout_dropped`. Without that condition it costs one more diagonal layer, 1,692 rotations at 6^2, about +4% in T. The review gave the +4% figure. The form at equal count was found afterwards. The ruling of 2026-12-19 adopted it, and it is now the headline circuit.
4. **N_phi = 4 is a count, not a usable grid.** Its four points are 1.58 apart against a site width of 0.53. In the oscillator check the first gap is off by -61% and the ground energy by +39%. The count does not depend on this. The family row has been N_phi = 8 since a ruling of 2026-12-19. Its eight points are 0.961 apart, 1.81 site widths, and the same check gives a first gap 8.6% low and a ground energy 1.2% high (`oscillator_family_8x8_nphi8`). The checker of the review was not run on this row by a second reviewer. The build pass ran it (below).
5. **Size of the checks.** The limits of section 5 hold for the review as well.

After the ruling of 2026-12-19. The author ruled on the caveats and on the differences of section 7: the headline is the second-order field-basis form (caveat 3), the last centering layer is omitted under the same assumption, the model's ancillas are Fourier-transform workspace, the N_phi = 4 row is a gate count only (caveat 4), and the Toffoli stays at 7 T with measured uncompute. The build pass then did the following. It is the work of the pass that built the circuit, not of a second reviewer.

- Generator. `build.py` has the product as an argument, the headline as its default, and three assemblies per step file. The step files did not change. The `exact` and `explicit` assemblies have the hashes they had.
- Checkers. `verify_independent.py` and `independent_check.py` were extended to the second-order form: a half first diagonal layer in the block check, the product (K V)^(n-1) K V^(1/2) and the Strang product in the references, field-basis probabilities in the statevector check. Each still imports nothing from the generator. `independent_check.py` was run on the 15 assemblies of `manifest.json`, the two 10-step assemblies and 45 full circuits written by the generator: both products, three boundaries and three uncompute variants of each N_phi = 16 instance, both products and three boundaries at N_phi = 4, and the 6^2 headline with 1, 10 and 36 workspace qubits. Every block is within tolerance (largest error 1.7e-12, in the phase sums of the whole-register check), no count differs from `counts.json`, the T-depths and capped layer counts of its own scheduler agree, and its planted faults are found: 10 of 10 and 7 of 7 in the step files, 8 of 8 in the 6^2 and the N_phi = 4 headline assemblies. The 24 records of the review are replaced by the 45.
- Single faults of the new code paths are in section 4.
- The N_phi = 8 family row (later on 2026-12-19). `independent_check.py` was run again with the two N_phi = 8 step files and their six assemblies added, and 18 more full circuits written by the generator (both products, three boundaries and three uncompute variants at N_phi = 8), 63 in all. Every block is within tolerance (largest error 1.7e-12, as before, and 1.2e-12 at N_phi = 8), no count differs from `counts.json`, the headline of each step file has no line item that differs from the model but for the qubits of the superseded N_phi = 4 row, and its planted faults are found: 10 of 10 in the N_phi = 8 step file and 8 of 8 in its headline assembly. The oscillator check gives a first gap 8.6% low at N_phi = 8. `independent_check.json` is the record of this run. This is again the build pass, not a second reviewer.
- Mutations on the new generator (2026-12-20). The 44 mutants were run again on the generator of the ruling. Four of them (M10, M19, M32, M42) were moved to the lines that changed, with the same fault. 18 mutants were added. Twelve touch the code paths of the second-order form, the field-basis boundary and the headline assembly: the factor one half set to 1, the link or the on-site angles of step 1 not halved, the merged centering phases halved, half angles in step 2 as well, the kinetic layer of step 1 at half the step, the last centering layer kept, the first centering layer merged with the wrong sign or not at all, a first-order headline, and the headline record of the manifest built or counted from the `exact` circuit. Six act only at N_phi = 8 or only on the 8^2 lattice: the pi/4 phase of the QFT with the opposite sign, the last H of the QFT dropped, the QFT phase at distance 2 left out, the weight-3 on-site string left out, the link between sites 50 and 58 left out, and the conjugate spacing with K - 1 in place of K. All 62 fail the suite both ways, with the exports as committed and after the mutant rewrote them. Each of the six fails tests of `family_8x8_nphi8`. The unmutated copy passes. No check had to be added. M14, the equivalent mutant of the review, still fails only the pin of the gate order. `mutation_rerun.json` is the record of this run. This is again the build pass, not a second reviewer.
- Second independent review (2026-12-20), of the headline form and the N_phi = 8 row. The reviewer used none of the checkers, tests or claims of this folder. It wrote its own QASM parser, a statevector simulator with mid-circuit measurement, and a Hamiltonian built from the physics. Verdict: the headline is sound, and the N_phi = 8 row is sound with one caveat on its Trotter error.
  - Diagonal layer. On the whole 144- and 192-qubit registers, 400 random basis states get the phase -tau H_V to 3e-13 and 5e-13. Open boundaries, a link factor of 1 in place of 1/2, and the opposite sign all fail at O(1). The lattice is periodic. Step 1 carries -tau H_V / 2 and the centering layer to 4e-13.
  - Kinetic block. One site with the ancilla, both outcomes forced, gives exp(-i tau Pi^2 / 2) to 1.6e-13 at n_q = 4 and 3, with Pi from the reviewer's own centered transform.
  - Second order. 6x6 blocks on a 2x2 lattice (17 qubits, 20 steps) and N_phi = 8 blocks on a 3x2 lattice (19 qubits, 12 steps), every mid-circuit measurement sampled at random. The field-basis probabilities equal the symmetric Strang product to 1.5e-12. On the 2x2 lattice the error against exact evolution falls as tau^2, with fidelity 0.994 against 0.865 at first order.
  - Counts. Its own count of the files gives 909,451.7 T and 479,448.9 T, equal to the model, and every AND is uncomputed by measurement with Pauli feed-forward only.
  - Caveat on the N_phi = 8 row. At tau = 0.2 its Trotter error is not yet second order. On the 3x2 lattice the distance to exact evolution is 0.052, 0.054 and 0.005 at tau, tau/2 and tau/4, and the second-order form gains about 1.5 times over first order on P(below the barrier). The barrier top lies 0.047 below a grid point, so that observable depends on the grid at N_phi = 8. The row is a gate count in the paper, and this does not change it.
  - Cost note. The 6x6 step has 72 rotations by pi/8 on the AND ancillas. They are counted at the full synthesis cost, 1,440 of 39,600 rotations per shot, so the count is high by at most about 3%.
- Not done: the toy Trotter comparison on 3x2 at N_phi = 16 (the 3x2 lattice was run at N_phi = 8).

Trotter error of the two products on toy lattices, from the reference alone (`independent_check.py --trotter`). 20 steps of tau = 0.2 from a Gaussian product state at the false vacuum, against second-order steps much shorter. "Headline form" is the product (K V)^19 K V^(1/2). Its field probabilities equal those of the Strang product to rounding (1.9e-17 on the 2x2 lattice), so the two share a column.

| lattice | product | state infidelity | P(every site below the barrier top) after 20 steps | log ratio of P between 10 and 20 steps |
|---|---|---|---|---|
| 2x2 periodic, N_phi = 16, a toy size | reference (steps 64 times shorter) | | 0.2396 | 0.8070 |
| | first order (the headline before the ruling) | 0.1886 | 0.1841 | 1.0482 (+29.9%) |
| | second order and headline form | 0.0158 | 0.2223 | 0.8721 (+8.1%) |
| 3x2 periodic, N_phi = 8, a toy size | reference (steps 64 times shorter) | | 0.5604 | 0.2259 |
| | first order | 0.1996 | 0.4914 | 0.2800 (+24.0%) |
| | second order and headline form | 0.0904 | 0.5207 | 0.2585 (+14.4%) |

The first-order numbers are those of the review (caveat 2), reproduced. The state and the projector are choices of the check, the lattices have four and six sites, and the ramp and the real projector are not built. The numbers size the error of the step. They are not the benchmark observable. The total variation distance of the field distribution from the reference is 0.231 at first order and 0.070 in the headline form on the 2x2 lattice, and 0.173 and 0.116 on the 3x2 lattice at N_phi = 8. The second-order form is closer to the reference in every row. The gain is smaller on the six-site lattice at N_phi = 8 than on the four-site lattice at N_phi = 16.
