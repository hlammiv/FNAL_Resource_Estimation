"""State count behind "exact diagonalization stops near 32 fermion modes" (card R4-ch09-N07, 2026-12-21).

The 3-4-5-0 ladder has four flavors on Lx x Ly sites, so 4 Lx Ly fermion modes. The hops conserve each flavor
number. The six-fermion terms of edge B change the flavor numbers by the vectors L1 = (1, -2, 1, 2) and
L2 = (2, 1, -2, 1) (ed_smg.py). The ground-state sector is the set of flavor-number sectors reached from half filling
by these moves, and its dimension is the sum over sectors of prod_I C(Lx Ly, n_I). This is the basis ed_smg.py uses.
The hops need an even number of columns (the bond pattern of ladder.py has a two-column unit cell), so the ring
lengths are 4, 6, 8.

The script prints the dimension, the memory of one complex vector and of a three-vector Lanczos run, and the ratio to
a published large exact diagonalization, 3.2e11 states after symmetry reduction for 50 spins 1/2 on 3456 cores
with 15.5 TB (Wietek and Lauchli, arXiv:1804.05028, abstract and the table of benchmark runs, checked 2026-12-21).
We know of no larger published run, but did not search for one. The stored 4 x 2 runs in ed_out/ took 718 to 2250 s per point on a 32-core host. The estimate uses 800 s.

Run from this folder: python3 ed_state_count.py > ed_state_count.out   (under a second)"""
from math import comb

L1 = (1, -2, 1, 2)
L2 = (2, 1, -2, 1)
RECORD_DIM = 3.2e11          # arXiv:1804.05028, square lattice, 50 sites, after 400 symmetries
RECORD_MEM_TB = 15.5
MODEL_VALUE = 32             # LADDER_STATED["ed_mode_limit"] in estimates/ch09_chiral_gauge.py


def sectors(ns):
    """Flavor-number sectors reached from half filling by +-L1 and +-L2 (ed_smg.py Model.__init__)."""
    half = ns // 2
    secs, frontier = set(), [(half,) * 4]
    while frontier:
        s = frontier.pop()
        if s in secs or min(s) < 0 or max(s) > ns:
            continue
        secs.add(s)
        for l in (L1, L2):
            for sg in (1, -1):
                frontier.append(tuple(a + sg * b for a, b in zip(s, l)))
    return sorted(secs)


def dimension(Lx, Ly):
    ns = Lx * Ly
    secs = sectors(ns)
    dim = 0
    for s in secs:
        d = 1
        for n in s:
            d *= comb(ns, n)
        dim += d
    return len(secs), dim


if __name__ == "__main__":
    print("ladder  modes  sectors  dimension   one vector  Lanczos (3 vectors)  / 3.2e11 (ref.)  with translations")
    rows = {}
    for Lx, Ly in ((4, 2), (6, 2), (8, 2), (4, 4), (48, 4)):
        nsec, dim = dimension(Lx, Ly)
        modes = 4 * Lx * Ly
        gb = 16 * dim / 1e9
        rows[(Lx, Ly)] = (modes, nsec, dim)
        print(f"{Lx:3d} x {Ly}  {modes:5d}  {nsec:7d}  {dim:9.3e}  {gb:9.3e} GB  {3 * gb:13.3e} GB  {dim / RECORD_DIM:14.3e}"
              f"  {dim / (Lx // 2) / RECORD_DIM:15.3e}")
    d42, d62, d44 = rows[(4, 2)][2], rows[(6, 2)][2], rows[(4, 4)][2]
    print()
    print(f"4 x 2 (32 modes): {d42:.3e} states. This is the run in ed_out/ ('dim=3.465e+07').")
    print(f"6 x 2 (48 modes): {d62:.3e} states, {d62 / d42:.2e} times the 4 x 2 run and {d62 / RECORD_DIM:.1f} times the "
          f"50-spin run of arXiv:1804.05028.")
    print(f"   One vector is {16 * d62 / 1e12:.0f} TB against the {RECORD_MEM_TB} TB of that run. The two-column translation "
          f"divides by 3, to {d62 / 3 / RECORD_DIM:.1f} times that run.")
    print(f"   At 800 s per point for 3.5e7 states on 32 cores, linear scaling gives {800 * d62 / d42 / 3.156e7:.2f} years "
          f"per point on the same host.")
    print(f"4 x 4 (64 modes): {d44:.3e} states, {d44 / RECORD_DIM:.1e} times that run.")
    print()
    print(f"value in the model and in the chapter: {MODEL_VALUE} modes")
    print("RESULT: 32 modes is the largest ladder that was diagonalized here, and 48 modes, the next ring length, is")
    print("above the 50-spin exact diagonalization of arXiv:1804.05028. The limit of the method for this model lies between")
    print("32 and 48 modes, so 'stops near 32 fermion modes' holds as a statement about the next size up.")
