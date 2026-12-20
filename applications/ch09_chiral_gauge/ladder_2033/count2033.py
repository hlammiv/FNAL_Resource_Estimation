"""Resource counts for the gauged 3-4-5-0 ladder (2033 target), in the conventions of
FNAL_Resource_Estimation/estimates/common.py (read-only import) and of edge250/count.py:
RUS fit 1.15 log2(1/eps)+9.2 per synthesized rotation, eps = sqrt(1e-2/N_rot) (R-TOL), 4 T per Toffoli (an AND erased by measurement, ruling 2026-12-20; was 7),
Hamming-weight phasing (HWP) in groups of <= 32 equal-angle commuting rotations, one RUS ancilla, 0.1 faults per shot
(eps_l = 0.1/T), 1 us per T + 0.1 ms per shot, one machine, serial.  A 'sweep' applies every term once.
Nothing here is compiled; every line is a count of a circuit sketched in the docstring of its function."""
import sys, math
sys.dont_write_bytecode = True
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[3]))   # the repository root
from estimates.common import (t_per_rotation, eps_rot_for, hwp_synth_rotations, hwp_toffolis, hwp_ancilla,
                              RUS_ANCILLA, RFI_T_2033)
TOF = 4; CHUNK = 32          # T per AND (ruling 2026-12-20; 7 before)


def hwp(k):
    r = t = 0
    full, rem = divmod(k, CHUNK)
    for kk in [CHUNK] * full + ([rem] if rem else []):
        r += hwp_synth_rotations(kk); t += hwp_toffolis(kk)
    return r, t


def fermion_sweep(Lx, Ly, flavors=4):
    """Hops of ladder.py for 4 flavors.  NN bonds: Lx Ly (x) + Lx (Ly-1) (y), amplitude t1 e^{+-i pi/4}: the phase is a T / T^dag
    pair on one mode (2 T per bond and flavor), the hop is 2 equal-angle Pauli strings (XX + YY with Jordan-Wigner Z strings,
    Clifford).  NNN: 2 Lx (Ly-1) diagonals, amplitude +-t2, 2 strings each.  Strings of one commuting sublayer and one angle
    go through HWP in groups of 32.  Six-fermion terms (edge B): 2 channels x Lx bonds, each a rotation in a two-dimensional
    subspace of 6 qubits = Clifford + a 5-controlled X rotation = 4 Toffolis (controls, uncomputed by measurement) + 2 rotations."""
    nn = Lx * Ly + Lx * (Ly - 1); nnn = 2 * Lx * (Ly - 1)
    r1, t1 = hwp(2 * nn * flavors); r2, t2 = hwp(2 * nnn * flavors)
    n_int = 2 * Lx
    return dict(rot=r1 + r2 + 2 * n_int, tof=t1 + t2 + 4 * n_int, t_direct=2 * nn * flavors, n_int=n_int,
                rot_hop=r1 + r2, tof_hop=t1 + t2, rot_int=2 * n_int, tof_int=4 * n_int, strings=2 * (nn + nnn) * flavors)


def gauge_sweep(Lx, Ly, b):
    """Gauss's law solved on the ring (tree gauge): one holonomy register of b qubits (Z_{2^b}) holds theta, its Fourier dual E0.
    (a) Coulomb term (g^2/2) sum_x (E0 + S_x)^2, S_x = charge of columns <= x: in the E basis, per column: Hamming weight of the Ly
        modes of each of the 3 charged flavors (Ly - w(Ly) Toffolis each), 5 additions of a (floor(log2 Ly)+1)-bit weight into the
        b-bit E register (3n = n+2n, 4n, 5n = n+4n; b-1 Toffolis each), then exp(-i dt g^2 E^2/2) on the b-bit register:
        b + b(b-1)/2 synthesized rotations.  Weights uncomputed by measurement.  The register returns to E0 after the last column
        (total charge zero).
    (b) wrap-bond phase exp(i theta Q_col0) before and after the wrap-bond terms: weighted charge of column 0 into a b-bit register
        (same adder count as one column of (a)), then b controlled additions into a b-bit phase-gradient register (b-1 Toffolis each).
    (c) 2 Fourier transforms of the holonomy register per sweep, (b-1)^2 Toffolis each with a phase-gradient register
        (the convention of edge250/count.py)."""
    hw = 3 * (Ly - bin(Ly).count("1"))
    add = 5 * (b - 1)
    col_tof = hw + add
    col_rot = b + b * (b - 1) // 2
    wrap_tof = 2 * (hw + add + b * (b - 1))
    qft_tof = 2 * (b - 1) ** 2
    return dict(rot=Lx * col_rot, tof=Lx * col_tof + wrap_tof + qft_tof)


def givens(n_modes, n_occ):
    return 3 * n_occ * (n_modes - n_occ)


def instance(Lx, Ly, b, n_ramp, n_evol, shots_first, shots_camp, label, target=RFI_T_2033, verbose=True):
    f = fermion_sweep(Lx, Ly); g = gauge_sweep(Lx, Ly, b)
    n_sw = n_ramp + n_evol
    prep_rot = 4 * givens(Lx * Ly, Lx * Ly // 2) + (2 ** b - 1)
    nrot = prep_rot + n_sw * (f["rot"] + g["rot"])
    eps = eps_rot_for(nrot); trot = t_per_rotation(eps)
    lines = [("Slater determinants, 4 flavors (Givens) + rotor Gaussian", prep_rot, 0, 0),
             (f"hops, {n_sw} sweeps (HWP)", n_sw * f["rot_hop"], n_sw * f["tof_hop"], 0),
             (f"hop phases e^(+-i pi/4), {n_sw} sweeps", 0, 0, n_sw * f["t_direct"]),
             (f"six-fermion terms, {n_sw} sweeps x {f['n_int']}", n_sw * f["rot_int"], n_sw * f["tof_int"], 0),
             (f"Coulomb term + wrap phase + 2 QFT, {n_sw} sweeps", n_sw * g["rot"], n_sw * g["tof"], 0)]
    T = 0
    anc = hwp_ancilla(32) + RUS_ANCILLA
    lq_f = 4 * Lx * Ly; lq_g = b + b + b + (math.floor(math.log2(Ly)) + 1) * 3   # holonomy, phase gradient, column-charge workspace, weights
    lq = lq_f + lq_g + anc
    Tsw = (f["rot"] + g["rot"]) * trot + (f["tof"] + g["tof"]) * TOF + f["t_direct"]
    if verbose:
        print(f"\n### {label}: ladder {Lx} x {Ly}, 4 flavors, holonomy Z_{2**b}")
        print(f"   logical qubits: {lq_f} fermion + {lq_g} gauge and arithmetic + {anc} phasing/synthesis = {lq}  ({lq/1000:.2f} x 1000)")
        for name, r, t, d in lines:
            tt = r * trot + t * TOF + d; T += tt
            print(f"   {name:58s} rot {r:10.0f}  Tof {t:11.0f}  direct T {d:10.0f} -> T {tt:10.3e}")
        print(f"   per sweep: {f['rot']+g['rot']} rotations ({f['rot_hop']} hop, {f['rot_int']} six-fermion, {g['rot']} gauge), "
              f"{f['tof']+g['tof']} Toffolis ({f['tof_hop']} hop, {f['tof_int']} six-fermion, {g['tof']} gauge), {f['t_direct']} T -> {Tsw:.3e} T")
        print(f"   rotations per shot {nrot:.3e}, eps_rot {eps:.2e}, T per rotation {trot:.1f}")
        print(f"   sweeps: {n_ramp} preparation ramp + {n_evol} evolution = {n_sw}")
        print(f"   T per shot {T:.3e} = {T/target:.2f} x 1e9;  eps_l = 0.1/T = {0.1/T:.1e}")
        for nm, sh in (("first result", shots_first), ("campaign", shots_camp)):
            w = sh * (T * 1e-6 + 1e-4)
            print(f"   {nm}: {sh} shots, serial wall {w:.3g} s = {w/86400:.3g} d")
    else:
        for name, r, t, d in lines:
            T += r * trot + t * TOF + d
    return dict(T=T, lq=lq, Tsw=Tsw)


if __name__ == "__main__":
    dt = 0.05
    print("conventions: dt =", dt, "per sweep; ramp and evolution times in units of 1/t1")
    # (Lx, Ly, b, ramp time, evolution time)
    for Lx, Ly, b, tr, te, lab in [(16, 4, 8, 60, 40, "smaller variant"), (32, 4, 8, 120, 80, "intermediate"), (48, 4, 8, 100, 60, "2033 target"),
                                   (64, 4, 8, 80, 40, "larger variant A (longer ring)"), (48, 6, 8, 60, 40, "larger variant B (wider bulk)")]:
        instance(Lx, Ly, b, int(tr / dt), int(te / dt), 200, 2400, lab)
    print("\nsweeps that fit in 1.0e9 and 1.5e9 T:")
    for Lx, Ly in [(16, 4), (32, 4), (48, 4), (64, 4), (48, 6), (96, 4)]:
        r = instance(Lx, Ly, 8, 1000, 1000, 1, 1, "", verbose=False)
        print(f"   {Lx} x {Ly}: {r['lq']} LQ, {r['Tsw']:.3e} T per sweep, {1e9/r['Tsw']:.0f} sweeps (time {1e9/r['Tsw']*dt:.0f}) in 1e9, {1.5e9/r['Tsw']:.0f} (time {1.5e9/r['Tsw']*dt:.0f}) in 1.5e9")
