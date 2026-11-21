"""Counts for the strip (slab) instances S (background field) and S-dyn (one dynamical holonomy), same conventions as count.py."""
import sys, math
sys.dont_write_bytecode = True
from count import hwp, total, anc, TOF, spinor_counts, RFI_T_2033
import io, contextlib


def strip_sweep(W, L, s0, species=1):
    rot = tof = 0
    for k in (2 * W * L,                      # on-site, 2 Z per site
              W * L, W * L,                   # x-even and x-odd links (L even): W L/2 links x 2 strings each
              2 * L * ((W - 1 + 1) // 2), 2 * L * ((W - 1) // 2)):   # s-even, s-odd links x 2 strings
        if k:
            r, t = hwp(k); rot += r; tof += t
    links = W * L + L * (W - 1)
    r, t = hwp(s0 * L)                        # uniform link phase on rows s < s0: R_z before and after the hop
    return dict(rot=species * (rot + 2 * r), tof=species * (tof + 2 * t), t_direct=species * 16 * links, links=links,
                rot_phase=2 * r, tof_phase=2 * t)


def strip_prep(W, L):
    """Ground state by momentum space: per momentum a Slater determinant of W of 2W modes (W^2 complex Givens, 3 rotations
    each), then a fermionic Fourier transform on each of the 2W chains.  L = 16: 32 two-mode F_2 gates (2 T each),
    6 T and 4 synthesized twiddles, 12 synthesized antiperiodic phases per chain.  L = 8: 12 F_2, 2 T, 0 + 6 synthesized.
    L = 24 (radix 8 x 3): rough, 36 F_2 and about 110 synthesized rotations per chain."""
    per_chain = {8: (12 * 2 + 2, 6), 16: (32 * 2 + 6, 16), 24: (36 * 2, 110), 32: (80 * 2 + 22, 12 + 28)}[L]
    return dict(rot=L * W * W * 3 + 2 * W * per_chain[1], t_direct=2 * W * per_chain[0])


if __name__ == "__main__":
    for W, L, s0, n_pump in [(4, 16, 2, 16), (4, 16, 2, 24), (6, 16, 3, 16), (4, 24, 2, 16)]:
        sw = strip_sweep(W, L, s0); pr = strip_prep(W, L)
        parts = [("ground state: per-momentum Givens + Fourier transform", pr["rot"], 0, pr["t_direct"]),
                 (f"pump {n_pump} sweeps: on-site, hops, link phases (HWP)", n_pump * sw["rot"], n_pump * sw["tof"], 0),
                 (f"pump {n_pump} sweeps: spinor frames 16 T x {sw['links']} links", 0, 0, n_pump * sw["t_direct"])]
        total(parts, f"S  background inflow on a strip W={W} x L={L}, copy rows s<{s0}, one species per shot", 2 * W * L + anc, 5600)
        print(f"   per sweep: {sw['rot']} rotations, {sw['tof']} Toffolis, {sw['t_direct']} frame T")
    # dynamical holonomy on the wrap link (compact, Z_32 register), three charged species, W=4, L=8
    W, L, s0, b = 4, 8, 2, 5
    sw = strip_sweep(W, L, 0, species=3); pr = strip_prep(W, L)
    r2, t2 = hwp(s0)
    dress_rot = 3 * b * 2 * r2 + 3 * s0 * 2 + 2 * b; dress_tof = 3 * b * 2 * t2
    qft_tof = 2 * (b - 1) ** 2; el_rot = b + b * (b - 1) // 2
    for n_ev in (8, 16, 32):
        parts = [("3 ground states (per-momentum Givens + Fourier)", 3 * pr["rot"], 0, 3 * pr["t_direct"]),
                 ("holonomy wave packet, 5 qubits", 2 ** b - 1, 0, 0),
                 (f"{n_ev} sweeps: fermions, 3 species", n_ev * sw["rot"], n_ev * sw["tof"], n_ev * sw["t_direct"]),
                 (f"{n_ev} sweeps: holonomy-controlled wrap-link phases", n_ev * dress_rot, n_ev * dress_tof, 0),
                 (f"{n_ev} sweeps: electric zero mode (QFT, p^2, QFT)", n_ev * el_rot, n_ev * qft_tof, 0)]
        total(parts, f"S-dyn  strip W=4 x L=8, species L3 L4 R5 (control L5), one dynamical holonomy, {n_ev} sweeps", 3 * 2 * W * L + 2 * b + anc, 2400)
    # 2033: strip W=6 x L=32, three species, rim links with Coulomb term (no kernel map on a strip with a step profile:
    # rows s<3 copy the boundary link, so each dressed hop is a phase-gradient addition from the link register)
    W, L, s0, bl, acc = 6, 32, 3, 5, 10
    sw = strip_sweep(W, L, 0, species=3); pr = strip_prep(W, L)
    dressed = 3 * s0 * L
    dress_tof = dressed * 2 * 2 * bl
    gauge_tof = L * 2 * (bl - 1) ** 2; gauge_rot = L * (bl + bl * (bl - 1) // 2)
    # Gauss law in a circuit that keeps the links: nothing extra; the charge of rows s >= s0 is counted at its ring site
    Tsw = (sw["rot"] + gauge_rot) * 26 + (sw["tof"] + dress_tof + gauge_tof) * TOF + sw["t_direct"]
    n_sw = int(0.95e9 // Tsw)
    print(f"\nS-2033 sweep W={W} L={L}, 3 species, {L} link registers x {bl} qubits: {Tsw:.2e} T; sweeps in 0.95e9 T: {n_sw}")
    parts = [("3 ground states", 3 * pr["rot"], 0, 3 * pr["t_direct"]),
             (f"{n_sw} sweeps", n_sw * (sw["rot"] + gauge_rot), n_sw * (sw["tof"] + dress_tof + gauge_tof), n_sw * sw["t_direct"])]
    total(parts, f"S-2033  strip W={W} x L={L}, L3 L4 R5, dynamical ring links (truncated U(1), {bl} qubits), copy rows s<{s0}", 3 * 2 * W * L + L * bl + 2 * acc + anc, 1000, RFI_T_2033)
