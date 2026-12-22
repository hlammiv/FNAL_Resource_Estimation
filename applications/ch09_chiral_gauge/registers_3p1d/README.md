# Ch. 9, the 3+1D registers and the classical mirror study

Record for cards R4-ch09-N01 and R4-ch09-N03 (2026-12-21). `count_3p1d.py` prints everything below and
`count_3p1d.out` is its stored output. Run from this folder: `python3 count_3p1d.py > count_3p1d.out`.

## What the chapter prints

"By our counts a classically hard 3+1D test begins near 1e4 logical qubits. A level crossing with chiral
anomaly-free content on the slab needs 1.4-3.2e4, and a test of mirror decoupling needs 1.3-2.2e5." Then:
"A classical study on 8^3 to 16^3 lattices can thus find or exclude the coupling window with gapped mirrors first."

The model holds these as `CH09_ALTERNATIVES["lq_3p1d_slab"]` = (12544 + 1182, 27648 + 3897),
`["lq_3p1d_mirror"]` = (1.31e5, 2.21e5) and `["classical_mirror_study_L"]` = (8, 16). They came from a design study
of 2026-11-21 (`slab/review.md`, `smg/review.md`). That study is not in the repository and was not found on
2026-12-21. The lattices survive in the notes of the model: a 7 x 7 x 2 or 6^3 boundary for the slab, and 8^3 x 4
and 12^3 x 2 for the mirror test.

## What is reproduced (N01)

The fermion registers. A Wilson fermion on a slab with four spatial directions has 4 spinor components, so a flavor
takes 4 qubits per slab site. With 16 flavors that is 64 qubits per slab site.

| lattice | slab sites | 64 x sites | stored |
|---|---|---|---|
| 7 x 7 x 2 boundary, 2 layers | 196 | 12544 | 12544 |
| 6^3 boundary, 2 layers | 432 | 27648 | 27648 |
| 8^3 x 4 | 2048 | 131072 | 1.31e5 |
| 12^3 x 2 | 3456 | 221184 | 2.21e5 |

All four agree. Two points are our reading of the stored numbers and not statements of the lost study. The first is
the 16 flavors: one Standard Model generation with a right-handed neutrino, the spinor of the SO(10) and Pati-Salam
constructions that the chapter cites (arXiv:1305.1045, arXiv:1412.4784). The second is the two layers of the slab
lattices, read from 128 qubits per boundary site.

## What is not reproduced (N01)

The additions 1182 and 3897 on the two slab counts. They are 6 qubits per link on 196 and 648 links plus 6 and 9.
Six qubits is the binary octahedral link register of `estimates/groups.py`, and 196 and 648 are the boundary links
in the directions longer than two sites. No record gives the gauge group, the remainders or the ancilla rule, so
this is an observation about the numbers and not a derivation. Without the additions the slab range is 1.3-2.8e4
where the chapter prints 1.4-3.2e4.

"Begins near 1e4" has no count of its own on record. The smaller slab count is 13726.

Owed by the author: the gauge group and link register of the 3+1D slab count and the ancilla rule, or a ruling to
print the fermion registers alone.

## The classical mirror study (N03)

The sizes 8^3 to 16^3 are the design study's judgment and no size estimate was found. What can be recorded is the
size that published Monte Carlo of symmetric mass generation in four dimensions reaches. The lattice sizes below
were read in the papers on 2026-12-21.

| reference | model and method | lattices |
|---|---|---|
| Catterall and Schaich, arXiv:1609.08541 | four reduced staggered fermions, SU(4) four-fermion term, RHMC, Pfaffian real and positive semi-definite | L^4 with L = 4, 6, 8, 12, and 8^3 x 16 |
| Butt, Catterall and Schaich, arXiv:1810.06117 | the same fermions with a scalar kinetic term | L^4 with L = 4, 6, 8, 12, 16 |
| Ayyar and Chandrasekharan, arXiv:1606.06312 | four reduced staggered fermions, fermion-bag Monte Carlo | up to 12^4 |

Linear sizes of 8 to 16 are thus what existing studies reach. The slab is larger at the same L. Its fermion matrix
on an L^3 x layers x L lattice (time extent L assumed) has dimension 64 L^4 x layers against 4 L^4 for four reduced
staggered fermions, a factor of 32 at two layers and 64 at four. At 16^3 x 4 x 16 the dimension is 1.7e7. No cost
estimate for that run is on record, so the upper end 16^3 stays a stated judgment.

None of the three papers is in the chapter's bibliography. The chapter's sentence carries no citation for the sizes.
