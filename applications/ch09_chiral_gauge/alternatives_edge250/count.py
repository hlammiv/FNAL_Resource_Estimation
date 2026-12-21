"""Rough resource counts for the edge250 instances, with the conventions and helpers of
FNAL_Resource_Estimation/estimates/common.py (read-only import): RUS fit 1.15 log2(1/eps)+9.2, eps = sqrt(1e-2/N_rot),
4 T per Toffoli (an AND erased by measurement, ruling 2026-12-20; was 7), Hamming-weight phasing in groups of at most 32 (floor(log2 k)+1 rotations, k-w(k) Toffolis and ancilla),
one RUS ancilla, 0.1 faults per shot, 1 us per T + 0.1 ms per shot, one machine.  Nothing here is compiled."""
import sys, math
sys.dont_write_bytecode = True
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[3]))   # the repository root
from estimates.common import (t_per_rotation, eps_rot_for, hwp_synth_rotations, hwp_toffolis, hwp_ancilla,
                              RUS_ANCILLA, RFI_T_2028, RFI_T_2033)
from estimates.groups import spinor_counts
TOF = 4          # T per AND (ruling 2026-12-20; 7 before)
CHUNK = 32


def hwp(k):
    """(rotations, toffolis) for k equal-angle commuting rotations, chunked to groups of <= 32."""
    r = t = 0
    full, rem = divmod(k, CHUNK)
    for kk in [CHUNK] * full + ([rem] if rem else []):
        r += hwp_synth_rotations(kk); t += hwp_toffolis(kk)
    return r, t


def wilson_sweep(n, species=1):
    """One sweep (each term once) of the 2-component Wilson Hamiltonian on an open n x n square, per species.
    on-site: 2 Z rotations per site, equal |angle| (groups.wilson_mass_rotations, d=2: 2N).
    hop: spinor frame (groups.spinor_counts(2,1): 8 T per link and field since 2026-12-21, arXiv:2612.19261 Eq. 39;
         16 T when count.out and count_strip.out were written) then ONE mode pair per link
         (the hop matrix gamma_0(gamma_mu + r)/2 has rank 1 at r=1) = 2 Pauli strings (XX+YY) of equal angle.
    Commuting sublayers: x-even, x-odd, y-even, y-odd."""
    rot = tof = 0
    r, t = hwp(2 * n * n); rot += r; tof += t
    xe = n * ((n - 1 + 1) // 2); xo = n * ((n - 1) // 2)
    for links in (xe, xo, xe, xo):
        r, t = hwp(2 * links); rot += r; tof += t
    n_links = 2 * n * (n - 1)
    t_frame = n_links * spinor_counts(2, 1)["t_direct"]
    return dict(rot=species * rot, tof=species * tof, t_direct=species * t_frame, links=n_links,
                strings=species * (2 * n * n + 2 * n_links))


def flux_dressing(n, c):
    """Background link phases in Landau gauge: x-links in the core columns, rows above the first core row.
    A phase on a hop = R_z(a) on one mode before and R_z(-a) after.  Equal angles within a row."""
    cols = n - 1 - 2 * c
    rows_core = n - 1 - 2 * c          # rows with distinct angle 1..rows_core (x phi)
    rows_top = c                       # rows above the core, angle = rows_core x phi
    groups = [cols] * (rows_core - 1) + [cols * (1 + rows_top)]
    rot = tof = 0
    for k in groups:
        r, t = hwp(k); rot += 2 * r; tof += 2 * t
    return dict(rot=rot, tof=tof, links=cols * (rows_core + rows_top))


def givens(n_modes, n_occ):
    g = n_occ * (n_modes - n_occ)
    return dict(givens=g, rot=3 * g)   # complex Givens: 2 equal-angle Pauli rotations + 1 phase


def total(parts, label, lq, shots=None, target=RFI_T_2028):
    """parts: list of (name, n_rot, n_tof, t_direct)."""
    nrot = sum(p[1] for p in parts)
    eps = eps_rot_for(nrot); trot = t_per_rotation(eps)
    T = 0
    print(f"\n### {label}")
    for name, r, t, d in parts:
        tt = r * trot + t * TOF + d
        T += tt
        print(f"   {name:46s} rot {r:9.0f}  Tof {t:9.0f}  direct T {d:9.0f}  ->  T {tt:11.3e}")
    print(f"   rotations/shot {nrot:.0f}, eps_rot {eps:.2e}, T/rotation {trot:.1f}")
    print(f"   TOTAL T per shot {T:.3e} = {T/target:.2f} x target {target:.0e};  logical qubits {lq};  eps_l = 0.1/T = {0.1/T:.1e}")
    if shots:
        w = shots * (T * 1e-6 + 1e-4)
        print(f"   shots {shots:.0f}: serial wall {w:.3g} s = {w/3600:.3g} h = {w/86400:.3g} d")
    return T


anc = hwp_ancilla(32) + RUS_ANCILLA
print("ancilla: one phasing group of 32 at a time (31) + one RUS ancilla =", anc)

# ---------------- A: background-field inflow, one species per shot ----------------
for n, c, n_pump, shots in [(5, 1, 12, 3000), (6, 1, 16, 3000), (8, 2, 16, 3000), (10, 2, 24, 3000)]:
    sw = wilson_sweep(n); fl = flux_dressing(n, c); gv = givens(2 * n * n, n * n)
    parts = [("Slater determinant, Givens network", gv["rot"], 0, 0),
             (f"pump: {n_pump} sweeps, on-site + hops (HWP)", n_pump * sw["rot"], n_pump * sw["tof"], 0),
             (f"pump: spinor frames, 16 T x {sw['links']} links", 0, 0, n_pump * sw["t_direct"]),
             (f"pump: link phases on {fl['links']} links", n_pump * fl["rot"], n_pump * fl["tof"], 0)]
    T = total(parts, f"A  background inflow, open {n}x{n}, collar c={c}, one species per shot", 2 * n * n + anc, shots)
    Tsw = sw["rot"] * 21 + sw["tof"] * TOF + sw["t_direct"] + fl["rot"] * 21 + fl["tof"] * TOF
    print(f"   per sweep about {Tsw:.0f} T ({sw['rot']+fl['rot']} rotations, {sw['tof']+fl['tof']} Toffolis, {sw['t_direct']} frame T)")
    # alternative: adiabatic preparation in place of the Givens network (n=6: 80 sweeps at dt=0.25, explore.py)
    if n == 6:
        parts2 = [("adiabatic preparation: 80 sweeps", 80 * sw["rot"], 80 * sw["tof"], 80 * sw["t_direct"])] + parts[1:]
        total(parts2, "A  same, adiabatic preparation in place of the Givens network (80 sweeps)", 2 * n * n + anc)

# ---------------- A2: dynamical holonomy, three charged species ----------------
n, c, b = 6, 1, 5
sw = wilson_sweep(n, species=3); fl = flux_dressing(n, c); gv = givens(2 * n * n, n * n)
# holonomy-controlled link phases: per species, per register bit, the same equal-angle groups as the background dressing,
# as ZZ rotations between the mode and the bit (before and after the hop); plus one R_z per link mode and per bit
dress_rot = 3 * (b * fl["rot"] + 2 * fl["links"]) + 2 * b
dress_tof = 3 * b * fl["tof"]
qft_tof = 2 * (b - 1) ** 2            # phase-gradient QFT and inverse, (b-1)^2 Toffolis each (lattice/design.md convention)
el_rot = b + b * (b - 1) // 2         # exp(-i dt g^2 p^2/2): quadratic phase on b bits
for n_ev in (8, 16, 29):
    parts = [("3 Slater determinants (Givens)", 3 * gv["rot"], 0, 0),
             ("holonomy wave packet on 5 qubits", 2 ** b - 1, 0, 0),
             (f"{n_ev} sweeps: fermions, 3 species", n_ev * sw["rot"], n_ev * sw["tof"], n_ev * sw["t_direct"]),
             (f"{n_ev} sweeps: holonomy-controlled link phases", n_ev * dress_rot, n_ev * dress_tof, 0),
             (f"{n_ev} sweeps: electric term (QFT, p^2, QFT)", n_ev * el_rot, n_ev * qft_tof, 0)]
    lq = 3 * 2 * n * n + b + b + anc
    total(parts, f"A2 dynamical holonomy, open 6x6, species L3 L4 R5 (or L5), {n_ev} sweeps of dt=0.25", lq, 2400)

# ---------------- B: mirror decoupling, Chi et al. 2610.42103 ladder ----------------
def ladder_sweep(Lx, Ly, flavors=4):
    nn = Lx * Ly + Lx * (Ly - 1)            # x-links (periodic/twisted in x) + y-links
    nnn = 2 * Lx * (Ly - 1)                 # two diagonals per plaquette
    r1, t1 = hwp(2 * nn * flavors); r2, t2 = hwp(2 * nnn * flavors)
    t_phase = 2 * nn * flavors              # e^{i pi/4} on NN hops: T and T^dag on one mode
    n_int = 2 * Lx                          # two six-fermion channels per bond on edge B
    return dict(rot=r1 + r2 + 2 * n_int, tof=t1 + t2 + 4 * n_int, t_direct=t_phase, n_int=n_int, links=nn + nnn)

Lx, Ly = 8, 4
sw = ladder_sweep(Lx, Ly); gv = givens(Lx * Ly, Lx * Ly // 2)
Tsw = sw["rot"] * 21 + sw["tof"] * TOF + sw["t_direct"]
print(f"\nB sweep on {Lx}x{Ly} x 4 flavors: {sw['rot']} rotations, {sw['tof']} Toffolis, {sw['t_direct']} T  -> about {Tsw:.0f} T")
for label, n_sw in [("quench only, 8 sweeps (operator check, not a decoupling test)", 8),
                    ("adiabatic turn-on of g to 5.5, 200 sweeps (assumed)", 200), ("same, 800 sweeps (assumed)", 800)]:
    parts = [("4 Slater determinants (Givens, 32 modes each)", 4 * gv["rot"], 0, 0),
             (f"{n_sw} sweeps: hops (HWP) + 16 six-fermion terms", n_sw * sw["rot"], n_sw * sw["tof"], n_sw * sw["t_direct"])]
    total(parts, f"B  3-4-5-0 four-leg ladder {Lx}x{Ly}, {label}", 4 * Lx * Ly + anc + 5, 2000)

# ---------------- 2033 scalings ----------------
print("\n================ 2033 scalings ================")
# A at n=20, full winding
n, c = 20, 4
sw = wilson_sweep(n); fl = flux_dressing(n, c); gv = givens(2 * n * n, n * n)
parts = [("Slater determinant (Givens)", gv["rot"], 0, 0), ("pump 100 sweeps", 100 * (sw["rot"] + fl["rot"]), 100 * (sw["tof"] + fl["tof"]), 100 * sw["t_direct"])]
total(parts, "A  background inflow, open 20x20, one species, full winding", 2 * n * n + anc, 1000, RFI_T_2033)
# A2 with rim links and the kernel map, n = 10, three species
n = 10; rim = 4 * (n - 1); bulk_links = 2 * n * (n - 1) - rim; bl = 5; acc = 12
sw = wilson_sweep(n, species=3)
kernel_tof = bulk_links * rim * bl * acc           # controlled constant additions, uncomputed by measurement
dress_tof = 3 * (bulk_links + rim) * 2 * acc       # phase-gradient additions of q x angle onto each hop, both ways
gauge_tof = rim * 2 * (bl - 1) ** 2; gauge_rot = rim * (bl + bl * (bl - 1) // 2)
per = dict(rot=sw["rot"] + gauge_rot, tof=sw["tof"] + kernel_tof + dress_tof + gauge_tof, d=sw["t_direct"])
Tsw = per["rot"] * 27 + per["tof"] * TOF + per["d"]
print(f"\nA2-2033 sweep, open 10x10, 3 species, {rim} rim links x {bl} qubits, {bulk_links} bulk links: kernel {kernel_tof:.2e} Tof, dressing {dress_tof:.2e} Tof -> {Tsw:.2e} T per sweep ({kernel_tof*TOF/Tsw:.0%} kernel)")
gv = givens(2 * n * n, n * n)
for n_sw in (200, 400):
    parts = [("3 Slater determinants (Givens)", 3 * gv["rot"], 0, 0), (f"{n_sw} sweeps", n_sw * per["rot"], n_sw * per["tof"], n_sw * per["d"])]
    total(parts, f"A2 rim gauge field with Coulomb term, open 10x10, 3 species, {n_sw} sweeps", 3 * 2 * n * n + rim * bl + 2 * acc + anc, 1000, RFI_T_2033)
# B at 32 x 4 and 32 x 6, with an s-independent Z_16 / truncated U(1) x-link field (4 qubits per link)
for Lx, Ly in [(32, 4), (32, 6)]:
    sw = ladder_sweep(Lx, Ly); gv = givens(Lx * Ly, Lx * Ly // 2)
    # gauge dressing: every x-hop of every charged flavor (3) picks up U^q: two phase-gradient additions of 4 bits each way
    xhops = (Lx * Ly + 2 * Lx * (Ly - 1)) * 3
    g_tof = xhops * 2 * 2 * 4 + Lx * 2 * 9; g_rot = Lx * 10
    Tsw = (sw["rot"] + g_rot) * 27 + (sw["tof"] + g_tof) * TOF + sw["t_direct"]
    n_sw = int(0.9e9 // Tsw)
    parts = [("4 Slater determinants (Givens)", 4 * gv["rot"], 0, 0),
             (f"{n_sw} sweeps: hops, six-fermion terms, link dressing, E^2", n_sw * (sw["rot"] + g_rot), n_sw * (sw["tof"] + g_tof), n_sw * sw["t_direct"])]
    print(f"\nB-2033 sweep {Lx}x{Ly}: {Tsw:.2e} T; sweeps inside 0.9e9 T: {n_sw}")
    total(parts, f"B  3-4-5-0 ladder {Lx}x{Ly} with gapped mirror and a dynamical x-link field", 4 * Lx * Ly + 4 * Lx + 8 + anc, 1000, RFI_T_2033)
