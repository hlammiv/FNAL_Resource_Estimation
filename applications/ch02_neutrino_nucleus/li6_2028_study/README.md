# 6Li on 3^3 as a larger 2028 benchmark for Ch. 2

Study of 2026-12-23. Nothing in the paper, the chapter model or the tests uses this folder.

Question: can six nucleons on the 3^3 lattice replace the present 2028 benchmark (4He on 3^3, 37 LQ, 2.77e4 T per shot)?

## Answer

- Yes on resources. 49 LQ, 6.51e4 T per shot, 164,424 shots, 3.0 h at the T-count rate and 11.5 to 11.7 h with the circuit's depth.
- Yes on accuracy. Twelve preparation layers reach overlap squared 0.9941. With the chapter's step of 0.005 MeV^-1 (2, 4, 6 steps) the bias is 0.0055, 0.0097, 0.0129, slightly below the 4He values 0.0061, 0.0110, 0.0143.
- The gain is antisymmetry (two species doubly occupied) and 2.35 times the T count. The register stays far below 150 qubits, and the exact reference is still a few minutes on a laptop.
- The loss is signal and nuclear interpretation. The inelastic part at the last time is 0.107 against 0.166 for 4He, so the 0.02 tolerance is 19% of it and not 12%. The state is not bound against 4He + d in this model on 3^3 or on 4^3.

## Setup

- Hamiltonian: H = sum over nucleons of the 3^3 hopping term (6t on the diagonal, -t per hop) + C0 sum over pairs + D0 sum over triples of on-site contacts. a = 1.4 fm, t = 10.5794, C0 = -98.2265511, D0 = 127.839693 MeV. These are the couplings of the present 4He benchmark, not refitted.
- Sector: two p up, one p down, two n up, one n down, so S_z = 1 and T_z = 0. The ground state has S = 1, T = 0 (checked), total momentum zero, and is invariant under the cubic group. This is the 6Li channel. By SU(4) symmetry the S = 0, T = 1 state is degenerate with it.
- Lowest energy over all momenta and all cubic representations: E0 = -59.77927 MeV. The next level at P = 0 is at -43.77 MeV.
- Current: J = (1/3) sum over the three protons of exp(iqx), q = 2 pi/(3a). A sum of nine Hadamard tests with coefficient 1/9.
- Register: six labelled nucleons, two bits per three-valued coordinate, 36 position qubits. The two nucleons of a doubled species are antisymmetric under exchange of their registers. H is symmetric under the exchange, so the preparation and evolution layers keep the antisymmetry exactly.
- Start state: sum over the six lowest momenta k of A|0,k> for p up times A|0,-k> for n up, with p down and n down at zero momentum. It has P = 0, S = 1, T = 0 and cubic symmetry. Overlap squared with the ground state 0.367 (4He uniform state: 0.507).
- Its circuit uses the one-hot pattern of the momenta +-1 on the coordinate bits, controlled Hadamards for the exchange, and a three-point Fourier transform on each coordinate. 31 rotations and 92 T, no ancilla.

## Is it bound?

Each cluster alone in the same periodic box, P = 0, MeV:

| lattice | d | 3H | 4He | 6Li | 6Li - (4He + d) |
|---|---|---|---|---|---|
| 3^3 | -13.752 | -32.665 | -52.672 | -59.779 | +6.65 |
| 4^3 | -8.941 | -23.019 | -36.972 | -45.019 | +0.89 |

No. The six-nucleon ground state lies above 4He + d in both boxes. It lies 7.1 MeV below 4He plus two free nucleons on 3^3. The difference shrinks with the volume. Binding in a large box is not decided here. The benchmark would be a six-nucleon state in the 6Li channel in a 4.2 fm box.

## Preparation

Layers exp(-i b K) exp(-i a2 V2 - i a3 V3) on the start state, angles from an energy minimization with exact gradients. The present 4He recipe has a2 = a3. A separate triple angle uses the same gates. Overlap squared:

| layers | 6Li, one contact angle | 6Li, separate pair and triple angles | 4He, one angle | 4He, separate angles |
|---|---|---|---|---|
| 4 | 0.8959 | 0.9003 | 0.9297 | 0.9431 |
| 6 | 0.9392 | 0.9467 | 0.9887 | 0.9941 |
| 8 | 0.9731 | 0.9782 | 0.9979 | 0.9990 |
| 10 | 0.9887 | 0.9907 | | 0.9999 |
| 12 | 0.9933 | 0.9941 (chosen) | | |
| 14 | 0.9954 | 0.9955 | | |
| 16 | 0.9967 | not run | | |

Side result: the separate triple angle would raise the present 4He overlap from 0.9979 to 0.9990 at eight layers with no change in the gate count.

## Correlator

Exact values and the chosen circuit (12 layers, separate angles). C is normalized as in the chapter.

| tau (MeV^-1) | steps | T | exact C | bias | from preparation | from product formula |
|---|---|---|---|---|---|---|
| 0.01 | 2 | 4.80e4 | 0.36878 - 0.06561i | 0.00553 | 0.00265 | 0.00378 |
| 0.02 | 4 | 5.65e4 | 0.33941 - 0.11914i | 0.00969 | 0.00359 | 0.00713 |
| 0.03 | 6 | 6.51e4 | 0.30247 - 0.15684i | 0.01292 | 0.00432 | 0.01001 |

- Step rule: the chapter uses a fixed step of 0.005 MeV^-1 and its total bias stays below the 0.02 tolerance at all three times. The same step does so here. At six steps the bias is 3.8% of |C| (4He 2.35%), since |C| is smaller. Eight steps give 0.0088 at the last time for 7.38e4 T.
- The product-formula bias is 0.0100 at six steps against 0.0124 for 4He. The sqrt(A/4) step scaling of the scoping note is not needed. Doubling the steps divides it by 4.0.

| at tau = 0.03 | 4He | 6Li |
|---|---|---|
| static strength (start state) | 0.659 (0.500) | 0.380 (0.296) |
| elastic excitation (MeV), share of the static strength | 11.95, 72.6% | 9.31, 65.9% |
| abs(C) | 0.611 | 0.341 |
| abs(C minus elastic) | 0.166 | 0.107 |
| 0.02 over the inelastic part | 12% | 19% |

- Holding the 12% needs a tolerance of 0.0129, 2.4 times the shots, 7.2 h at the T-count rate and 28 h with depth. The bias is then as large as the tolerance.
- Longer times do not help. The 6Li inelastic part falls to 0.083 at 0.05 and 0.034 at 0.10 MeV^-1.

## Resources

Counted by walking the gate list (`circuit_li6.py`) with `circuits/ch02_four_nucleon/count.py` and the chapter's conventions: 4 T per AND, measured erasure, randomized synthesis at 1e-2 per circuit, one synthesis qubit.

- Contacts: 13 pairs and 12 triples of different species, compared as in the 4He circuit. Equal-species contacts vanish by antisymmetry and are left out.
- One preparation layer: 115 rotations, 197 ANDs, 72 T. One evolution step: 166 rotations, 215 ANDs, 72 T.
- Total: 2,511 rotations, 3,672 ANDs, 1,460 other T, 65,148 T.
- The coherent Ross-Selinger term in place of the randomized one gives 1.59e5 T.
- The counter construction of the scoping note gives 56 LQ and 5.96e4 T for the same layers and steps. It has no circuit here.

| row of the 2028 benchmark | present, 4He | 6Li |
|---|---|---|
| Setup | SU(4) contact interaction, 3^3 periodic lattice, 4.2 fm box | same |
| Species | one nucleon each | p up and n up doubled, antisymmetric, S = 1, T = 0 |
| Exact / prepared energy | -52.67220 / -52.45933 MeV | -59.77927 / -59.50881 MeV |
| Preparation | 8 layers, overlap squared 0.997943 | 12 layers, 0.994090 |
| Target observable | Re and Im C at 0.01, 0.02, 0.03 MeV^-1, four Hadamard-test terms | same times, nine terms |
| Cross-checks | exact model, explicit unsynthesized circuit with independent recount | exact model, explicit unsynthesized circuit, text recount, no full-register check yet |
| Systematics | endpoint bias 0.01434, 2.35% of abs(C) | 0.01292, 3.8% |
| Logical qubits | 37: 24 position, 11 workspace, 1 synthesis, 1 Hadamard | 49: 36 position, 11 workspace, 1 synthesis, 1 Hadamard |
| Per-shot T | 2.77e4 | 6.51e4 |
| Shots | 27,404 per estimate, six estimates at 0.02 | same |
| Campaign | 164,424 shots, 4.56e9 T | 164,424 shots, 1.07e10 T |
| Wall time | 1.3 h, 4.6 to 4.7 h with depth | 3.0 h, 11.5 to 11.7 h with depth |
| Required eps_l | 3.6e-6 | 1.5e-6 |
| Exact reference, states after translations | 2.0e4 | 3.3e6 |

## Files and rerun

Run in this folder with `python3 -B`. NumPy, SciPy, Numba, Qiskit. `NUMBA_NUM_THREADS` sets the threads (default 4). Under 3 GB of memory except `05_volume.py` at NL=4.

| script | output | content |
|---|---|---|
| `engine.py` | | symmetry-reduced H, evolution, current, start state |
| `01_spectrum.py` | `spectrum.json`, `li6_ground.npz` | cluster energies, 2 min |
| `02_checks_energy.py [a b c d]` | `checks_energy.json` | independent energy checks, a: 22 min, b: 4 min |
| `03_prep.py li6 3 4 6 8 10 12` | `prep_<nucleus>_mode<m>.json` | preparation, mode 2 one contact angle, mode 3 separate. About 1 h for this line. `SEEDS=interpolated` was set for 8 layers and more |
| `04_correlator.py li6 3 8 10 12` | `correlator_<nucleus>.json` | spectrum of J\|0>, exact, prepared and product-formula correlators, 5 min per layer number |
| `05_volume.py` (NL=3 or 4) | `volume_L<L>.json` | cluster energies in two boxes. NL=4 has 2.6e8 states, needs tens of GB, 5 min |
| `circuit_li6.py`, `06_circuit_checks.py` | `circuit_checks.json` | circuit and its checks, 2 min |
| `07_resources.py` | `resources.json` | counts for 8 to 20 layers and 2 to 16 steps |
| `08_check_labelled.py` | `check_labelled.json` | chosen circuit's layers replayed on six labelled nucleons, 2 min |
| `09_export_chosen.py` | `chosen.json`, `li6_3x3x3_layers12_steps6_re_p0p0.qasm3` | the table numbers and the circuit file |

## Checks

- 4He through the same code: E0 = -52.67220 MeV, overlaps 0.7628, 0.9297, 0.9887, 0.997943, biases 0.00609, 0.01098, 0.01434, static strength 0.65942, 27,748 T, 4.61 and 4.70 h. All equal the present values.
- 6Li eigenvector residual 3e-13 MeV.
- 6Li energy, second construction: 27^5 array of labelled nucleons with an FFT kinetic term. Residual of the lifted state 4e-13, and its own Lanczos run from a random antisymmetric vector agrees to 3e-13 MeV.
- Third construction, no point group: the lowest level at P = 0 is the cubic-invariant state (overlap squared 1). The lowest levels at the three other momentum classes are -50.47, -49.57 and -42.51 MeV.
- Jordan-Wigner matrices: all 81 levels on 3^1 agree to 2e-13, the three lowest distinct levels on 3^2 (104,976 states) to the 1e-7 compared.
- Spin and isospin: S+ and T+ annihilate the state to 1e-15.
- 4^3: the 4He energy equals the scoping value -36.9723 MeV.
- Gradients against finite differences: 6e-10 or better.
- Exact correlator by Krylov and by Chebyshev evolution: equal to 1e-15.
- Prepared energy, overlap and the six-step C on labelled nucleons with FFT: equal to 1e-13 MeV, 1e-14 and 3e-15.
- Circuit: Fourier block and start state over all 2^24 amplitudes to 1e-15, the potential layer on 1,200 basis states with workspace returned, and the complete circuit on 3^1 (16 qubits, nine proton pairs, Re and Im) against the engine to 2e-14.
- The rotations, Toffolis and T in the exported file, counted from the text, equal the walked counts.

## Not checked

- The full 48-qubit circuit on 3^3 was not simulated as gates. Its blocks, the 3^1 version and the layer sequence on 3^3 were.
- The recount reads the text of our own file. No second person or tool has counted it. No measured-erasure file and no QAC record exist.
- Rotations are not synthesized. No layout, routing, factory schedule or noise.
- Angles are local minima from interpolated starts. From 8 layers on only one start was tried per layer number. Up to 6 layers several starts were tried and all but one reached the same minimum.
- At 4^3 only the cubic-invariant P = 0 sector was solved. No larger box.
- Couplings are not fitted to any nucleus. The chapter's caveats on the box and on q = 295 MeV apply unchanged.
