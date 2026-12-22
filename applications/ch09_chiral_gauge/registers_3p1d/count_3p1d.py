"""The 3+1D register counts and the classical mirror-study sizes (cards R4-ch09-N01 and R4-ch09-N03, 2026-12-21).

The chapter prints three 3+1D numbers: a test begins near 1e4 logical qubits, a level crossing on the slab needs
1.4-3.2e4, and a test of mirror decoupling needs 1.3-2.2e5. The model holds them in CH09_ALTERNATIVES as
lq_3p1d_slab = (12544 + 1182, 27648 + 3897) and lq_3p1d_mirror = (1.31e5, 2.21e5), with the lattices in the notes:
a 7 x 7 x 2 or 6^3 boundary for the slab, and 8^3 x 4 and 12^3 x 2 for the mirror test. They came from a design
study (slab/review.md, smg/review.md) that is not in the repository and was not found on 2026-12-21.

Part 1 rebuilds the fermion registers from the lattices. A Wilson fermion on a slab with four spatial directions
has 4 spinor components, so one flavor takes 4 qubits per slab site. The two mirror counts equal 64 per site of the
stated lattice and the two slab counts 128 per boundary site, which we read as two layers at 64 (the thickness of
the 12^3 x 2 mirror lattice). 64 is 16 flavors of 4 components. The 16 is our reading: one Standard Model generation with a
right-handed neutrino, the spinor of the SO(10) and Pati-Salam constructions the chapter cites (arXiv:1305.1045,
arXiv:1412.4784). The design study's own statement of the content is not on record.

Part 2 looks at the two additions 1182 and 3897 on the slab counts. No rule on record gives them. The script prints
how close they are to 6 qubits per link (the binary octahedral link register of estimates/groups.py) and stops there.

Part 3 is for the classical mirror study on 8^3 to 16^3 lattices. It prints the dimension of the fermion matrix of
the slab at those sizes beside the published Monte Carlo studies of symmetric mass generation in four dimensions,
whose lattice sizes were checked in the papers on 2026-12-21. The time extent L of the slab lattice is ASSUMED.

Run from this folder: python3 count_3p1d.py > count_3p1d.out   (under a second)"""

SPINOR_4P1 = 4          # components of a Dirac spinor in 4+1 dimensions
FLAVORS = 16            # inferred from the stored counts, see the docstring
LINK_QUBITS_2O = 6      # estimates/groups.py GROUPS["2O"].link_qubits

# values in estimates/ch09_chiral_gauge.py CH09_ALTERNATIVES
MODEL_SLAB = ((12544, 1182), (27648, 3897))
MODEL_MIRROR = (1.31e5, 2.21e5)
MODEL_STUDY_L = (8, 16)

# lattices from the notes of CH09_ALTERNATIVES: (label, boundary extents, slab layers)
SLAB = (("7 x 7 x 2 boundary, 2 layers", (7, 7, 2), 2), ("6^3 boundary, 2 layers", (6, 6, 6), 2))
MIRROR = (("8^3 x 4", (8, 8, 8), 4), ("12^3 x 2", (12, 12, 12), 2))


def sites(ext, layers):
    n = layers
    for e in ext:
        n *= e
    return n


def fermion_register(ext, layers):
    return SPINOR_4P1 * FLAVORS * sites(ext, layers)


if __name__ == "__main__":
    print("PART 1. fermion registers = 4 components x 16 flavors x slab sites")
    print("lattice                          slab sites   computed    stored   agree")
    ok = True
    for (lab, ext, ls), (stored, _) in zip(SLAB, MODEL_SLAB):
        n = fermion_register(ext, ls)
        ok &= n == stored
        print(f"{lab:32s} {sites(ext, ls):10d} {n:10d} {stored:9d}   {n == stored}")
    for (lab, ext, ls), stored in zip(MIRROR, MODEL_MIRROR):
        n = fermion_register(ext, ls)
        agree = f"{n / 1e5:.2f}" == f"{stored / 1e5:.2f}"
        ok &= agree
        print(f"{lab:32s} {sites(ext, ls):10d} {n:10d} {stored:9.3g}   {agree} (stored to three digits)")
    print(f"all four fermion registers reproduced: {ok}")
    print()

    print("PART 2. the additions to the slab counts (no rule on record)")
    for (lab, ext, ls), (ferm, add) in zip(SLAB, MODEL_SLAB):
        b = sites(ext, 1)
        links3 = 3 * b
        long_dirs = sum(1 for e in ext if e > 2)
        links_long = long_dirs * b
        print(f"{lab}: addition {add}, total {ferm + add} = {(ferm + add) / 1e4:.2f}e4")
        print(f"   boundary sites {b}, links in three directions {links3}, links in the directions longer than two sites "
              f"{links_long}")
        print(f"   6 qubits x {links_long} links = {LINK_QUBITS_2O * links_long}, remainder {add - LINK_QUBITS_2O * links_long}")
    lo, hi = (f + a for f, a in MODEL_SLAB)
    flo, fhi = (f for f, _ in MODEL_SLAB)
    print(f"printed range with the additions: {lo / 1e4:.1f}-{hi / 1e4:.1f}e4. Fermion registers alone: "
          f"{flo / 1e4:.1f}-{fhi / 1e4:.1f}e4.")
    print("The additions are within 9 qubits of 6 qubits per link on the links of the directions longer than two")
    print("sites. The remainders 6 and 9, the gauge group and the ancilla rule are not on record. NOT REPRODUCED.")
    print(f"'begins near 1e4': the smaller slab count is {lo}, and no separate count for the threshold is on record.")
    print()

    print("PART 3. classical mirror study, boundary 8^3 to 16^3")
    print("Published Monte Carlo of symmetric mass generation in four dimensions (sizes read in the papers):")
    refs = (("arXiv:1609.08541", "four reduced staggered fermions, SU(4) four-fermion term, RHMC, Pfaffian real and "
             "positive semi-definite", "L^4 with L = 4, 6, 8, 12, and 8^3 x 16"),
            ("arXiv:1810.06117", "the same fermions with a scalar kinetic term", "L^4 with L = 4, 6, 8, 12, 16"),
            ("arXiv:1606.06312", "four reduced staggered fermions, fermion-bag Monte Carlo", "up to 12^4"))
    for key, what, size in refs:
        print(f"   {key}: {what}. {size}")
    print("Linear sizes 8 to 16 are thus the sizes that the existing four-dimensional studies reach.")
    print("Fermion modes per time slice of the slab (4 x 16 x L^3 x layers), the fermion-matrix dimension of an")
    print("L^3 x layers x L Euclidean lattice (time extent L assumed), and that of four reduced staggered fermions")
    print("on L^4 (4 L^4, one component per site and flavor):")
    print("   L  layers   per slice   L^3 x layers x L   reduced staggered L^4   ratio")
    for L in (MODEL_STUDY_L[0], 12, MODEL_STUDY_L[1]):
        for ls in (2, 4):
            per = SPINOR_4P1 * FLAVORS * L ** 3 * ls
            eucl = per * L
            stag = 4 * L ** 4
            print(f"  {L:2d}  {ls:6d}  {per:10d}  {eucl:17d}  {stag:22d}  {eucl / stag:6.0f}")
    print("The slab matrix is 32 to 64 times that of the published studies at the same L. The range 8^3 to 16^3 is")
    print("the design study's judgment. It matches the linear sizes of the published studies, and no cost estimate")
    print("for the slab at 16^3 is on record.")
