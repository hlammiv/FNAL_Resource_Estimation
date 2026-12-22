# Ch. 9 alternatives at the 2028 scale (edge250, 2026-11-20)

The ranked survey behind the Algorithm choice section of the chapter: the Z_N clock chain (item 5, 113-147 LQ,
7.6e5-1.15e6 T) and the 4 x 8 slab with a dynamical Z_32 holonomy (item 2, 234 LQ, 1.1-2.0e5 T at 7 T per Toffoli,
9.8e4-1.7e5 T at 4 T after the ruling of 2026-12-20: `count.py` now uses 4, `count.out` and `count_strip.out` are
the reruns, and the survey's script for the chain was not kept so its count stays at 7 T, see the record below).
`SUMMARY.md` is
the survey's summary; the full report is not kept. The model carries the slab's numbers as `CH09_ALTERNATIVES`, and
for the chain the recount below.
The path in `count.py` was changed to the repository root, and its Toffoli price to 4 T (2026-12-20).

Record added 2026-12-21 (card R4-ch09-N02). `count_chain.py` is a new count of the clock chain, written from
Eq. (H-3450) of arXiv:2611.06880, and `count_chain.out` is its output. It is not the survey's count, which was not
kept. On a ring of 8 sites with Z_16 or Z_64 registers (N = 4 or 8) it gives 79-115 LQ, or 103-139 with the standing
31 phasing ancilla of `count.py`, against the survey's 113-147. One sweep is 8.4e3 T (N = 4) to 2.8e4 T (N = 8) at
4 T per Toffoli, so the survey's 7.6e5-1.15e6 T is 58-88 or 18-27 sweeps at its 7 T. The preparation of the
interacting ground state and the case N = 6 are not counted. Since the follow-up card R4-ch09-N02-F (2026-12-22)
the model and the chapter take this count, 79-115 LQ and 8.425e3-2.838e4 T per sweep (`zn_chain_lq`, `zn_chain_t`),
and the survey's numbers stay in `SUMMARY.md` and in the notes of the model. The emulation of
a vector-like chain that the chapter mentions has no script in this folder.
