# edge250 summary (2026-11-21; full report is in the session transcript, scripts and outputs are in this folder)

Ranked instances at the 2028 scale (target 1e5 T):
1. S: anomaly inflow on a 4 x 16 Wilson slab (ring of 16 x 4 rows), background holonomy on rows 0-1, one species per shot. 160 LQ (128 fermion + 31 phasing + 1 synthesis), 1.16e5 T (1.8e4 preparation + 16 sweeps at 6.1e3), eps_l 8.6e-7. Emulated row changes: wall -1.05, rows 1+2 +1.02, far wall +0.03. Controls: uniform-link domain wall puts +1.09 on the far wall; trivial mass 0.01; hopping off 0. Common field 2pi/5: sum q dN = +0.004 for {L3,L4,R5}, -10.5 for {L3,L4,L5}. First result 21 s, campaign 9.3 min. Free fermions, classically exact at any size. 24 sweeps: 1.66e5.
2. S-dyn: 4 x 8 slab, L3 L4 R5 together, one dynamical Z_32 holonomy. 234 LQ, 1.1e5 (8 sweeps) to 2.0e5 T (16). Own construction, not emulated, a classical theta reproduces the criterion.
3. A: open 6 x 6 disk, 104 LQ, 1.34e5 T. 8x8: 3.5x. 10x10 (232 LQ): 8.9x.
4. B: 3-4-5-0 four-leg ladder 8 x 4 with six-fermion terms (Chi et al. 2610.42103): 165 LQ, quench 1.4e5 T (operator check only), ground state 2e6-9e6 T. DMRG already did this size.
5. C: Lootens-Singh chain, 113-147 LQ, 7.6e5-1.15e6 T, vector-like chain passes.
2033: S-2033 (slab 4 x 32, three species, 32 dynamical ring links, 980 LQ, ~8e4 T per sweep, 1.2e4 sweeps in 1e9) or B-2033 (ladder 32 x 4 or 32 x 6 with gapped mirror and a link field, 680-936 LQ). Both unemulated.
