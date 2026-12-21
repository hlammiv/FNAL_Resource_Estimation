"""Recount of instance S in the repo conventions (read-only import of estimates/common.py).
R-TOL eps_rot = sqrt(1e-2 / N_rot), RUS fit 1.15 log2(1/eps) + 9.2, 4 T per Toffoli (an AND into a counted carry,
erased by measurement; ruling 2026-12-20, was 7), HWP groups <= chunk,
T-depth rule of ch09 hwp_step_depth_2028 (Toffoli = one layer, RUS rotation depth = its T count),
measurement layers D_M: the carries of a slot are erased in reverse through the adder tree, one layer per adder layer,
wall per shot = max(N_T x 1 us, (D_T + D_M) x 10 us) + 0.1 ms, one machine."""
import sys, math
sys.dont_write_bytecode = True
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[3]))   # the repository root
from estimates.common import (t_per_rotation, eps_rot_for, hwp_synth_rotations, hwp_toffolis, hwp_ancilla, RUS_ANCILLA,
                              RFI_T_2028, REACTION_TIME_S)
TOF = 4          # T per AND (ruling 2026-12-20; 7 before)
L, W = 16, 4
SITES = L * W


def hwp(k, chunk):
    """list of group sizes for k equal-angle rotations"""
    full, rem = divmod(k, chunk)
    return [chunk] * full + ([rem] if rem else [])


def layer_groups(n, merged, dressed_rows=2, chunk=32, drop_final_onsite=False):
    """All phasing groups of an n-sweep pump as a list of (layer name, [group sizes]); order per sweep on,xe,xo,ye,yo
    alternating.  merged: adjacent identical layers at the sweep boundaries (yo.yo and on.on, neither depends on theta)
    are applied once with twice the angle (same unitary)."""
    out = []
    n_on = n if not merged else n // 2 + 1
    if drop_final_onsite:
        n_on -= 1          # the last layer of an even number of sweeps is the on-site term: diagonal, commutes with the readout
    n_yo = n if not merged else n // 2
    out += [("on-site 2 Z per site", hwp(2 * SITES, chunk))] * n_on
    out += [("x-even hops", hwp(2 * (W * L // 2), chunk))] * n
    out += [("x-odd hops", hwp(2 * (W * L // 2), chunk))] * n
    out += [("y-even hops (rows 0-1, 2-3)", hwp(2 * L * 2, chunk))] * n
    out += [("y-odd hops (rows 1-2)", hwp(2 * L * 1, chunk))] * n_yo
    out += [("link phase R_z before x layers", hwp(dressed_rows * L, chunk))] * n
    out += [("link phase R_z after x layers", hwp(dressed_rows * L, chunk))] * n
    return out


def frames_T(n, convention):
    if convention == "FP16":      # designer: 16 T per link (groups.spinor_counts(2,1) before 2026-12-21; now 8, Eq. 39)
        return n * 16 * (W * L + L * (W - 1))
    if convention == "ch8":       # one pi/4 Givens (2 T) per site per direction, in and out
        return n * 2 * SITES * 4
    if convention == "chained":   # z->x->y | y->x->z: two frame changes of 2 T per site per sweep
        return n * 2 * SITES * 2
    raise ValueError


def prep(givens_rot, chunk=None):
    """momentum-space Slater determinants + FFFT with antiperiodic phases.  Returns rotations, exact T, and the
    rotation layers (for depth)."""
    n_giv = L * W * W
    rot_g = n_giv * givens_rot
    per_chain_synth = 4 + 12          # pi/8 twiddles of the 16-point stage + antiperiodic phases pi x/16
    per_chain_T = 32 * 2 + 6 + 2      # 32 F_2 x 2 T, exact twiddles (2 + 4), antiperiodic x = 4, 12
    chains = 2 * W
    layers = [givens_rot * L * m for m in (1, 2, 3, 4, 3, 2, 1)] + [4 * chains, 12 * chains]
    return dict(rot=rot_g + chains * per_chain_synth, t=chains * per_chain_T, layers=layers, t_layers=4 + 3 + 1)


def cost(n, merged=True, frame="ch8", givens_rot=2, chunk=32, dressed_rows=2, drop_final_onsite=False, label=""):
    lg = layer_groups(n, merged, dressed_rows, chunk, drop_final_onsite)
    rot = sum(hwp_synth_rotations(k) for _, g in lg for k in g)
    tof = sum(hwp_toffolis(k) for _, g in lg for k in g)
    pr = prep(givens_rot)
    n_rot = rot + pr["rot"]
    eps = eps_rot_for(n_rot); trot = t_per_rotation(eps)
    fr = frames_T(n, frame)
    T_prep = pr["rot"] * trot + pr["t"]
    T_pump = rot * trot + tof * TOF + fr
    T = T_prep + T_pump
    return dict(n=n, rot_pump=rot, tof_pump=tof, frames=fr, rot_prep=pr["rot"], t_prep_exact=pr["t"], n_rot=n_rot, eps=eps,
                trot=trot, T_prep=T_prep, T_pump=T_pump, T=T, lg=lg, pr=pr, chunk=chunk, label=label)


def depth(c, groups_per_slot, rus):
    """T-depth (lo, hi) of one shot.  A slot holds up to groups_per_slot phasing groups of one commuting layer.
    rus = RUS ancilla available: weight-bit rotations of a slot run ceil(n_rot_slot / rus) at a time.
    adder depth lo = min(ceil(2 log2 k), k - w(k)) (carry-save), hi = k - w(k) (ripple)."""
    lo = hi = 0.0
    peak = 0
    for _, g in c["lg"]:
        for i in range(0, len(g), groups_per_slot):
            slot = g[i:i + groups_per_slot]
            nrot = sum(hwp_synth_rotations(k) for k in slot)
            rounds = math.ceil(nrot / rus)
            lo += rounds * c["trot"] + max(min(math.ceil(2 * math.log2(k)), hwp_toffolis(k)) for k in slot)
            hi += rounds * c["trot"] + max(hwp_toffolis(k) for k in slot)
            peak = max(peak, sum(hwp_ancilla(k) for k in slot) + min(rus, nrot))
    # frames: every frame change is one T layer across all sites
    fl = c["frames"] / (2 * SITES)
    lo += fl; hi += fl
    # preparation: rotation layers limited by the RUS ancilla (all workspace is free during preparation)
    work = peak
    pl = sum(math.ceil(r / work) for r in c["pr"]["layers"]) * c["trot"] + c["pr"]["t_layers"]
    lo += pl; hi += pl
    return lo, hi, peak, pl


def meas_layers(c, groups_per_slot):
    """Measurement layers (lo, hi) of one shot: each slot's carries are erased after its rotations, in reverse
    through the adder tree, so a slot adds as many measurement layers as it has adder layers (same lo/hi rule as
    depth()). Independent measurements in one layer count once. Preparation and frames have none."""
    lo = hi = 0
    for _, g in c["lg"]:
        for i in range(0, len(g), groups_per_slot):
            slot = g[i:i + groups_per_slot]
            lo += max(min(math.ceil(2 * math.log2(k)), hwp_toffolis(k)) for k in slot)
            hi += max(hwp_toffolis(k) for k in slot)
    return lo, hi


def wall(T, D):
    return max(T * 1e-6, D * REACTION_TIME_S) + 1e-4


def show(c):
    print(f"\n### {c['label']}")
    print(f"   preparation: {c['rot_prep']} rotations + {c['t_prep_exact']} exact T -> {c['T_prep']:.3e} T")
    print(f"   pump {c['n']} sweeps: {c['rot_pump']} synthesized rotations, {c['tof_pump']} Toffolis, {c['frames']} frame T -> {c['T_pump']:.3e} T "
          f"({c['T_pump']/c['n']:.0f} per sweep: {c['rot_pump']/c['n']:.1f} rot, {c['tof_pump']/c['n']:.1f} Tof, {c['frames']/c['n']:.0f} frame T)")
    print(f"   rotations/shot {c['n_rot']}, eps_rot {c['eps']:.2e}, T/rotation {c['trot']:.2f}")
    print(f"   T per shot {c['T']:.4e} = {c['T']/RFI_T_2028:.2f} x 1e5;  eps_l = 0.1/N_T = {0.1/c['T']:.2e}")


if __name__ == "__main__":
    print("== A. reproduce the designer's count (FP frames 16 T/link, 3 rotations per Givens, no merging)")
    c = cost(16, merged=False, frame="FP16", givens_rot=3, label="designer conventions, 16 sweeps"); show(c)
    c = cost(24, merged=False, frame="FP16", givens_rot=3, label="designer conventions, 24 sweeps"); show(c)

    print("\n== B. term-by-term recount, per sweep (unmerged), chunk 32")
    for name, g in layer_groups(1, False):
        print(f"   {name:34s} k = {sum(g):3d} equal-angle rotations -> groups {g}: {sum(hwp_synth_rotations(k) for k in g)} rot, {sum(hwp_toffolis(k) for k in g)} Tof")

    print("\n== C. recount variants")
    variants = [
        ("R0: repo Ch.8 frames (4 T/site/direction), 2-rotation Givens, no merging", dict(merged=False, frame="ch8")),
        ("R1: R0 + merged boundary layers (on.on, yo.yo; same unitary)", dict(merged=True, frame="ch8")),
        ("R2: R1 + chained frames (2 changes per sweep) + final on-site layer dropped", dict(merged=True, frame="chained", drop_final_onsite=True)),
        ("R3: R2 with phasing groups of 64 (63 ancilla)", dict(merged=True, frame="chained", drop_final_onsite=True, chunk=64)),
    ]
    table = {}
    for n in (16, 20, 24):
        for lab, kw in variants:
            c = cost(n, label=f"{lab}; {n} sweeps", **kw); show(c); table[(n, lab[:2])] = c
    c_dw = cost(16, merged=True, frame="ch8", dressed_rows=4, label="R1, DW control arm (link phases on all four rows), 16 sweeps"); show(c_dw)
    c_dw24 = cost(24, merged=True, frame="ch8", dressed_rows=4, label="R1, DW control arm, 24 sweeps"); show(c_dw24)

    print("\n== D. T-depth, F*, wall per shot (max(N_T x 1 us, D_R x 10 us) + 0.1 ms, D_R = D_T + D_M)")
    print("   schedule: (groups per slot, RUS ancilla) -> ancilla = adders + RUS; LQ = 128 + ancilla")
    for key in [(16, "R0"), (16, "R1"), (20, "R1"), (24, "R1"), (24, "R2"), (24, "R3")]:
        c = table[key]
        print(f"   -- {key[1]} {key[0]} sweeps, N_T = {c['T']:.3e}")
        scheds = [(1, 1), (1, 6), (2, 12), (4, 24)] if c["chunk"] == 32 else [(1, 1), (1, 7), (2, 14)]
        for gps, rus in scheds:
            lo, hi, peak, pl = depth(c, gps, rus)
            mlo, mhi = meas_layers(c, gps)
            lq = 2 * SITES + peak
            print(f"      {gps} group(s)/slot, {rus:2d} RUS: ancilla {peak:3d}, LQ {lq}: D_T {lo:8.0f} - {hi:8.0f} (prep {pl:.0f}); "
                  f"D_M {mlo:5d} - {mhi:5d}; D_R {lo+mlo:8.0f} - {hi+mhi:8.0f}; "
                  f"F* {c['T']/hi:5.1f} - {c['T']/lo:5.1f}; wall/shot {wall(c['T'], lo+mlo)*1e3:6.1f} - {wall(c['T'], hi+mhi)*1e3:6.1f} ms "
                  f"(count-limited {(c['T']*1e-6+1e-4)*1e3:.1f} ms)")
    # the designer's own circuit on the designer's 160-LQ register
    cd = cost(16, merged=False, frame="FP16", givens_rot=3)
    cd["pr"]["layers"] = [3 * L * m for m in (1, 2, 3, 4, 3, 2, 1)] + [32, 96]
    lo, hi, peak, pl = depth(cd, 1, 1)
    # with one RUS ancilla the preparation rotations are serial: use the adder ancilla as RUS workspace would need 32 RUS units; with ONE:
    pl1 = cd["rot_prep"] * cd["trot"] + 8
    lo1 = lo - pl + pl1; hi1 = hi - pl + pl1
    print(f"\n   designer circuit (1.159e5 T) on 160 LQ with ONE synthesis ancilla throughout (preparation serial): D_T {lo1:.0f} - {hi1:.0f}, "
          f"F* {cd['T']/hi1:.1f} - {cd['T']/lo1:.1f}, wall/shot {wall(cd['T'], lo1)*1e3:.0f} - {wall(cd['T'], hi1)*1e3:.0f} ms (claimed {(cd['T']*1e-6+1e-4)*1e3:.0f} ms)")
    print(f"   same, if the 31 idle adder ancilla serve as synthesis ancilla during preparation: D_T {lo:.0f} - {hi:.0f}, F* {cd['T']/hi:.1f} - {cd['T']/lo:.1f}, "
          f"wall/shot {wall(cd['T'], lo)*1e3:.0f} - {wall(cd['T'], hi)*1e3:.0f} ms")
    for shots, nm in ((181, "designer first result (181 shots implied by 21 s)"), (4800, "designer campaign (4800 shots implied by 9.3 min)")):
        print(f"      {nm}: {shots*wall(cd['T'], lo1):.0f} - {shots*wall(cd['T'], hi1):.0f} s  (one RUS ancilla);  {shots*wall(cd['T'], lo):.0f} - {shots*wall(cd['T'], hi):.0f} s (adder ancilla reused in preparation)")
