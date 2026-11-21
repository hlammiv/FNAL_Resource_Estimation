# verifyS summary (2026-11-21): independent check of the 2028 inflow benchmark "S"

Physics confirmed by independent code (Kaplan-Sen eq. e1, M = r = 1, ring 16 antiperiodic x 4 open rows,
holonomy on rows 0-1, sin^2 ramp, dt 0.25, alternating sweep order = second order).

RECOMMENDED INSTANCE: 20 sweeps (not 16), merged boundary layers.
- Register 202 LQ = 128 fermion + 62 adder (two phasing groups per slot) + 12 synthesis. (160-165 LQ is
  possible but then depth-limited: shot 0.27-0.48 s, F* 2.4-3.4. Register and wall must be printed together.)
- T per shot 9.4e4 (0.94 x 1e5). Domain-wall control arm 1.08e5 (1.08x), the heaviest circuit.
  Per sweep: 64.5 synthesized rotations (19.2-19.4 T each at eps_rot 2.1-2.5e-3) + 333 Toffolis + 512 frame T
  (repo Ch. 8 rule, 4 T per site per direction) = 4082 T. State prep 640 rotations + 576 T = 1.29e4 T
  (momentum-space Slater determinants, 2 rotations per Givens, fermionic Fourier transform on 8 chains).
- eps_l 1.1e-6. T-depth 4.2-7.0e3, F* 13-22. Shot 94.5 ms.
- First result 49 shots, 4.9 s (signal + domain-wall + trivial arms at 30%). Campaign about 760 shots, 1.2 min
  (those three plus L3, L4, R5 at 10%). No reference run needed (ramp off leaves every row at 16 exactly).
- Emulated at 20 sweeps: wall row -1.03, rows 1+2 +1.00, far wall +0.03; domain-wall control far wall +1.06;
  trivial (M = -1) 0.011; hopping off 0; common field 2pi/5: sum q dN = 0.000 for {L3,L4,R5}, -10.3 for {L3,L4,L5}.
  Exact evolution slow limit: wall -0.99. Schedule spread (shape, dt, hold): 5% rms at 20 sweeps, 11% at 16.
  Trotter error on the wall row -0.012 at 20 sweeps. Variance of a row occupation 1.98.
- 16-sweep variant: 202 LQ, 7.8e4 T, wall -1.053. Designer's 1.16e5 used 16 T per link frames (gauge-covariant
  figure), not needed for a classical phase.
- Do not raise dt: trivial control shows 0.07-0.09 at dt 0.30.

CAVEATS THE CHAPTER MUST CARRY
1. Free fermions in a classical background: classically exact at any size (Gaussian). Verification benchmark,
   no advantage claim. Use the predicted variance (1.9) as a second pass criterion; post-select on N = 64.
2. The anomaly sum is arithmetic (9 + 16 - 25) on one measured linear coefficient from single-species runs.
   Response is linear in q theta; R = -L exactly. Vector-like {L3,R3} also sums to 0.
3. Far wall stays quiet because rows 2-3 carry identity links. The test certifies a bulk Hall response of one
   unit per flux quantum deposited where the field ends, not mirror decoupling. "Vector-like fails" only in the
   sense of s-independent links.
4. Wall row is not a clean edge readout at 4 rows (holonomy on row 0 only gives -0.55; on row 1 only, wall -0.5).
   State the two-row choice.
5. Quantized to about 5% (ramp time 4%, Trotter 2%). Pass = agreement with emulated value of the same circuit.
6. Replace "hopping off" control by the ramp-off run (theta = 0: every row 16, variance 1.9).
7. Published: Kaplan-Sen 2312.04012 (free spectra), Dang-Karur-Sen 2606.05306 (Euclidean background inflow),
   Grabowska 2611.13886 (Hamiltonian U(1) slab 24 x 12-20, static seas along a winding, bulk charge 0.999 for one
   Weyl vs 3e-4 for 3-4-5-0). New here: the 16 x 4 reduction with a two-row step, the real-time ramp
   (non-adiabatic linear Hall response, ramp time x level spacing = 1.6), a fifth of a winding, the circuit.
8. Wording to avoid: "tests a chiral gauge theory", "simulates the 3-4-5-0 model", "anomaly cancellation
   observed", "Gauss-law violation", "mirror decoupling demonstrated", "the anomalous theory fails",
   "adiabatic pump", "quantized" without the 5%, any advantage language.

Scripts: slabv.py, v1..v9 with .out files in this folder.
