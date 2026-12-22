"""Count for a theta ramp on eight sites of the Z_N clock chain (card R4-ch09-N02, 2026-12-21).

The chapter printed 113-147 LQ and about 1e6 T for this alternative. The numbers are item 5 of SUMMARY.md
(113-147 LQ, 7.6e5-1.15e6 T, at 7 T per Toffoli) and the survey's script for them was not kept. This is a NEW count,
written from the Hamiltonian of the paper. It does not claim to be the survey's count. It prints its own numbers
beside the survey's.
Follow-up card R4-ch09-N02-F (2026-12-22): the chapter and the model now take this count, 79-115 LQ and
8.425e3-2.838e4 T per sweep at 4 T per Toffoli. The survey's numbers stay here and in SUMMARY.md.

MODEL. The reduced 3-4-5-0 chain of arXiv:2611.06880, Eq. (H-3450): two unconstrained Z_{N^2} registers per site,
(X_j, Z_j) and (x_j, z_j), with w = exp(2 pi i / N^2), and per site the five terms (each plus h.c.)
  T1  (J_p / 2) Z_j^-1
  T2  (J_p / 2) Z_j^2 z_j^-1
  T3  (J_e / 2) w^kappa X_j                                        (the electric term, theta = 2 pi kappa / N)
  T4  (J_x / 2) w^8 X_j^-1 z_j^4 (x_j^-1 x_{j+1})^2 Z_{j+1}^-8 X_{j+1}
  T5  (J_x / 2) x_j x_{j+1}^-1 Z_{j+1}^4
The theta ramp replaces w^kappa by a phase that grows from 0 to one unit of kappa over the sweeps (our reading of
"a theta ramp"). Ring of L = 8 sites.

REGISTERS. N^2 = 2^b levels on b qubits: N = 4 (b = 4) and N = 8 (b = 6). The paper's ground state is at N = 6,
where N^2 = 36 needs arithmetic modulo 36 on 6 qubits. That case is NOT counted here.

CIRCUIT (nothing compiled). Every term is W + W^dag with W a product of clock and shift powers, so a sweep is five
diagonal phases per site between basis changes:
  T1  diagonal in the clock basis of (X, Z).
  T2  one in-place addition (m - 2 n), the diagonal, the addition undone.
  T3  a Fourier transform of the (X, Z) register, the diagonal with the ramped phase, the transform undone.
  T5  one addition makes x_j x_{j+1}^-1 a shift of one register, a Fourier transform of it, one addition of 4 n,
      the diagonal, all undone: 4 additions and 2 transforms.
  T4  a quadratic phase ("chirp", checked below: C x C^dag = x z^k) on two registers turns W into a product of
      shifts, three additions make it a shift of one register, one Fourier transform, the diagonal, all undone:
      6 additions, 4 chirps and 2 transforms.
Prices, the conventions of count.py and count2033.py: an addition on b bits is b - 1 Toffolis, a Fourier transform
(b - 1)^2 Toffolis, and a chirp is ASSUMED to cost one Fourier transform. A diagonal exp(-i a cos(2 pi (n + phi) / 2^b))
is its nonzero Walsh components (2^(b-1), counted below), each one equal-angle rotation on every site of a layer, so
Hamming-weight phasing groups them: 8 sites for the on-site terms, 4 bonds for each of the two bond layers.
T per Toffoli 4 (an AND erased by measurement, ruling 2026-12-20) and 7 (the survey's price) are both printed.

NOT COUNTED: the preparation of the interacting ground state (the paper finds it with matrix-product states, no
circuit is on record), N = 6, and any shot count. The emulation of a vector-like chain that the chapter mentions has
no script in this folder either.

Run from this folder: python3 count_chain.py > count_chain.out   (under a second)"""
import sys
import numpy as np
sys.dont_write_bytecode = True
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[3]))   # the repository root
from estimates.common import (t_per_rotation, eps_rot_for, hwp_synth_rotations, hwp_toffolis, hwp_ancilla,
                              RUS_ANCILLA)

L = 8
SURVEY_LQ = (113, 147)                 # SUMMARY.md item 5, CH09_ALTERNATIVES["zn_chain_lq"] until 2026-12-22
SURVEY_T = (7.6e5, 1.15e6)             # SUMMARY.md item 5, at 7 T per Toffoli, CH09_ALTERNATIVES["zn_chain_t"] until then
ADDS_PER_SITE = 2 + 4 + 6              # T2, T5, T4
FOURIER_PER_SITE = 2 + 2 + 2           # T3, T5, T4
CHIRPS_PER_SITE = 4                    # T4
ONSITE_DIAGONALS, BOND_DIAGONALS = 3, 2


def walsh_components(b, phi=0.3):
    """Nonzero Walsh components (constant excluded) of cos(2 pi (n + phi) / 2^b) on b bits."""
    d = 2 ** b
    f = np.cos(2 * np.pi * (np.arange(d) + phi) / d)
    h = f.copy()
    step = 1
    while step < d:                     # fast Walsh-Hadamard transform
        for i in range(0, d, 2 * step):
            a, c = h[i:i + step].copy(), h[i + step:i + 2 * step].copy()
            h[i:i + step], h[i + step:i + 2 * step] = a + c, a - c
        step *= 2
    return int((np.abs(h[1:]) > 1e-9 * d).sum())


def chirp_check(b=4, k=-2):
    """max |C x C^dag - x z^k| for C = diag(w^(k n (n - 1) / 2)) on Z_{2^b}: the chirp turns x z^k into a shift."""
    d = 2 ** b
    w = np.exp(2j * np.pi / d)
    n = np.arange(d)
    x = np.roll(np.eye(d), 1, axis=0)                  # x |n> = |n + 1>
    z = np.diag(w ** n)
    C = np.diag(w ** (k * n * (n - 1) / 2))
    return float(np.abs(C @ x @ C.conj().T - x @ np.linalg.matrix_power(z, k % d)).max())


def sweep(b):
    """Rotations and Toffolis of one sweep (each term once) on the ring of L sites."""
    comps = walsh_components(b)
    rot = ONSITE_DIAGONALS * comps * hwp_synth_rotations(L) + BOND_DIAGONALS * comps * 2 * hwp_synth_rotations(L // 2)
    tof_hwp = ONSITE_DIAGONALS * comps * hwp_toffolis(L) + BOND_DIAGONALS * comps * 2 * hwp_toffolis(L // 2)
    tof_add = L * ADDS_PER_SITE * (b - 1)
    tof_ft = L * (FOURIER_PER_SITE + CHIRPS_PER_SITE) * (b - 1) ** 2
    return dict(comps=comps, rot=rot, tof_hwp=tof_hwp, tof_add=tof_add, tof_ft=tof_ft, tof=tof_hwp + tof_add + tof_ft)


def register(b, standing_32=False):
    """Matter 2 L b, a b-bit phase gradient, b - 1 adder carries, the phasing ancilla and one RUS ancilla."""
    matter = 2 * L * b
    phasing = hwp_ancilla(32) if standing_32 else hwp_ancilla(L)
    return dict(matter=matter, gradient=b, carries=b - 1, phasing=phasing, rus=RUS_ANCILLA,
                lq=matter + b + (b - 1) + phasing + RUS_ANCILLA)


def t_shot(b, n_sweeps, tof_price):
    s = sweep(b)
    n_rot = n_sweeps * s["rot"]
    t_rot = t_per_rotation(eps_rot_for(n_rot))
    return n_sweeps * (s["rot"] * t_rot + s["tof"] * tof_price), t_rot


def sweeps_within(b, budget, tof_price):
    n = 1
    while t_shot(b, n + 1, tof_price)[0] <= budget:
        n += 1
    return n


if __name__ == "__main__":
    print(f"chirp check on Z_16, k = -2 and k = -8: {chirp_check(4, -2):.1e}, {chirp_check(4, -8):.1e}")
    out = {}
    for N, b in ((4, 4), (8, 6)):
        s, r8, r32 = sweep(b), register(b), register(b, True)
        out[N] = (s, r8, r32)
        print(f"\n### Z_N clock chain, N = {N}: Z_{N * N} registers on {b} qubits, ring of {L} sites")
        print(f"   Walsh components of one diagonal: {s['comps']} (phase 0: {walsh_components(b, 0.0)})")
        print(f"   one sweep: {s['rot']} rotations, {s['tof']} Toffolis = {s['tof_hwp']} phasing + {s['tof_add']} additions "
              f"+ {s['tof_ft']} Fourier transforms and chirps")
        print(f"   register: {r8['matter']} matter + {r8['gradient']} phase gradient + {r8['carries']} carries + "
              f"{r8['phasing']} phasing + {r8['rus']} RUS = {r8['lq']} LQ")
        print(f"             with the standing 31 phasing ancilla of count.py: {r32['lq']} LQ")
        print("   sweeps   T per shot at 4 T   at 7 T   T per rotation")
        for n in (16, 32, 64, 128):
            t4, tr = t_shot(b, n, 4)
            t7, _ = t_shot(b, n, 7)
            print(f"   {n:6d}   {t4:15.3e}   {t7:.3e}   {tr:.1f}")
        t4, _ = t_shot(b, 1, 4)
        print(f"   one sweep alone: {t4:.3e} T at 4 T per Toffoli")
        for budget in (SURVEY_T[0], 1e6, SURVEY_T[1]):
            print(f"   sweeps within {budget:.2e} T: {sweeps_within(b, budget, 4)} at 4 T, {sweeps_within(b, budget, 7)} at 7 T")
    lo, hi = out[4][1]["lq"], out[8][1]["lq"]
    lo32, hi32 = out[4][2]["lq"], out[8][2]["lq"]
    print()
    print(f"survey (SUMMARY.md item 5, script not kept): {SURVEY_LQ[0]}-{SURVEY_LQ[1]} LQ, {SURVEY_T[0]:.2e}-{SURVEY_T[1]:.2e} T")
    print(f"this count, N = 4 to 8: {lo}-{hi} LQ ({lo32}-{hi32} with the standing phasing ancilla), preparation not counted")
    print(f"   the survey's T range is {sweeps_within(4, SURVEY_T[0], 7)}-{sweeps_within(4, SURVEY_T[1], 7)} sweeps at N = 4 "
          f"and {sweeps_within(6, SURVEY_T[0], 7)}-{sweeps_within(6, SURVEY_T[1], 7)} at N = 8, at the survey's 7 T per Toffoli")
    print(f"   at 4 T per Toffoli the same sweeps cost {t_shot(4, sweeps_within(4, SURVEY_T[0], 7), 4)[0]:.2e}-"
          f"{t_shot(4, sweeps_within(4, SURVEY_T[1], 7), 4)[0]:.2e} T (N = 4) and "
          f"{t_shot(6, sweeps_within(6, SURVEY_T[0], 7), 4)[0]:.2e}-{t_shot(6, sweeps_within(6, SURVEY_T[1], 7), 4)[0]:.2e} T (N = 8)")
    print("RESULT: the register of this count is below the survey's by 8 to 34 LQ, and 'about 1e6 T' is some tens of")
    print("sweeps of this count. The survey's own breakdown is not recovered. The model takes this count, the register")
    print("and the T of one sweep at 4 T per Toffoli (card R4-ch09-N02-F, 2026-12-22). The survey's numbers stay on record.")
