# target2033 summary (2026-11-21): the gauged 3-4-5-0 ladder

Scripts and .out files are in this folder (emu_free, ehrenfest, free_spec, calib_mass, calib_dyn, calib_ramp,
ed_table, trotter_test, count2033.py / count_final.out, ed_out/).

## Target
Four-leg 3-4-5-0 ladder of Zeng-Zhu-Wang-You 2202.12355 and Chi et al. 2610.42103 (four spinless flavors per site,
charges 3,4,5,0, Chern-insulator hops t1 = 1 with phase e^{i pi/4}, diagonals +-t2 = 0.5, flavors 3 and 4 with
conjugate hops; six-fermion terms on the far edge B, eq. (Hint) of 2610.42103, g1 = g2 = g), with its anomaly-free
U(1) gauged by one ring gauge field (our minimal coupling, "(inference)": one link per column bond shared by all
rows, link powers U^4 and U^2 on the two six-fermion channels). Gauss's law solved on the ring (tree gauge):
one holonomy register theta in Z_256 (8 qubits) plus the Coulomb term H_E = (e^2/2) sum_x (E_w + S_x)^2.
2202.12355 names the gauged model as the next step. Golterman-Shamir 2603.15985 discuss this model and recommend
the vacuum polarization of the gauged current as the test of massless content.

Why not the Wilson slab with a copy rule: no defined dynamics in the literature; same frequency in both arms
(R = 68.5); non-universal stiffness from flux forced into the bulk.

## Protocol
(1) four Slater determinants and a Gaussian rotor state; (2) ramp g from 0 to about 5.5 with the Coulomb term on;
(3) shift E_w by 2 units; (4) evolve 1.5 periods; (5) measure E_w and every occupation in one shot.
Control arm on the same register: complex-conjugate the hops of the charge-5 flavor (edge A becomes L3 L4 L5 R0).

## Observable and criterion
R = 2 pi omega^2 / (e^2 v), omega = frequency of the electric-field oscillation (the gauge boson mass; continuum
omega^2 = e^2 v sum q^2 / 2 pi over massless Weyl modes; edge velocity v = 2.00 t1). R = 50 if only the chiral
edge is light (m = 5e/sqrt(pi), eq. (m3450) of 2608.02728), R = 100 if the mirror survives.
Also: near-edge flavor numbers change in the ratio 3 : 4 : -5 per winding; far-row gauge charge stays 0
(anomaly-free) against 50 per winding (control).

## Emulation results
- Free mirror (g = 0), classical holonomy, 32 x 4: R = 94.4 (e^2 = 0.01), 98.7 (e^2 = 0.0025); static 100.2.
  Near-row slopes -3.051, -4.068, +5.085 per winding. Far-row gauge charge slope 0.001 (anomaly-free) vs 50.85
  (control).
- Quantum holonomy, exact, 4 x 2 free mirror: classical theta reproduces the mean to 1.7%; rotor-fermion
  entanglement 0.105 nats.
- Solvable mirror gap calibration at 48 x 4 (level spacing 0.26 t1): R = 100, 79, 58, 50.4, 50.0 for mirror gap
  0, 0.07, 0.14, 0.27, 0.5. The count halves once the mirror gap exceeds 2 pi v / L.
- Six-fermion arm, exact diagonalization 4 x 2 (3.5e7 states): R = 118.0, 109.4, 93.1 at g = 0, 4, 6
  (anomaly-free) and 118.0, 117.8, 105.0 (control). No plateau at this size. At g = 8 the anomaly-free ground
  state is near-degenerate (Z2 breaking above g ~ 6, as in 2610.42103).
- Trotter: first-order sweeps dt = 0.05 shift the lowest gaps of a 2 x 2 ladder by 4%.
- NOT shown: that R reaches 50 with the six-fermion terms. Needs a mirror gap above 0.26 t1 at 48 columns;
  nobody has computed it. Not emulated: Coulomb term at nonzero momentum, six-fermion arm beyond 4 x 2,
  total flavor-number violation, the ramp through the transition.

## Counts (repo conventions, nothing compiled, T-depth not established)
Per sweep at 48 x 4: 2856 rotations, 7630 Toffolis, 2688 direct T = 1.33e5 T
(hops 4.11e8 per shot, Coulomb term 4.41e8, six-fermion terms 5.5e7, hop phases 1.9e7, state prep 3.0e6).
| ladder | LQ | sweeps (ramp + evolution) | T per shot | vs 1e9 | eps_l | 40 shots | 1900 shots | mirror gap needed |
| 16 x 4 | 321 | 2000 + 950 | 1.3e8 | 0.13 | 7.6e-10 | 1.5 h | 2.9 d | 0.79 (not reachable: circuit check only) |
| 48 x 4 | 833 (768 fermion + 8 holonomy + 25 arithmetic + 32 ancilla) | 6000 + 950 | 9.3e8 | 0.93 | 1.1e-10 | 10.3 h | 20.4 d | 0.26 |
| 64 x 4 | 1089 | 8000 + 950 | 1.6e9 | 1.6 (miss) | 6.2e-11 | 17.8 h | 35.2 d | 0.20 |
First result 40 shots (omega to 6%, R to 11%, separates 50 from 100). Campaign 1900 shots: both arms at two
gauge couplings (960), g = 4 and 7 (480), one strong kick (240), g = 0 calibration (220). Ramp time 6.25 Lx assumed.

## Classical hardness (honest)
Exact diagonalization stops near 32 modes. g = 0 arm with only the holonomy is classical. Published DMRG:
40 x 2 at D = 6000-8000; 8 x 4 at D up to 17500. The 48 x 4 ground state with a twist is probably reachable with
large effort, so the small-amplitude frequency is a cross-check, not an advantage. The continuum 3-4-5-0 gauge
theory is exactly solved (2608.02728). Only the strong-kick real-time run (one or more windings, omega comparable
to the mirror gap) at 48 x 4 or 64 x 4 is a candidate for quantum advantage.

## Development list (ordered)
1. Mirror gap against g on at least 16 x 4 by DMRG, with and without the gauge coupling (classical, decisive).
2. The gauged Hamiltonian written up (column links, link powers, effect of the Coulomb term on the transition).
3. Preparation through the transition with a gapless edge A (ramp length is the least constrained number).
4. Size and coupling dependence of the control arm.
5. Circuits: six-fermion rotation, Coulomb prefix-sum arithmetic, wrap phase, T-depth.
6. Trotter budget at scale (tested only at 2 x 2).

## What a pass certifies / does not
Certifies: in this lattice model the gauge field sees only the chiral content at frequency omega and zero momentum.
Does not certify: a continuum limit; absence of induced marginal four-fermion couplings (2603.15985 expects them in
1+1D; they move R off 50); anything about 2611.13886, the disk constructions, or 3+1D.
