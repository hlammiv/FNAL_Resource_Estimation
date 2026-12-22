"""Tests for the fermion hop and mass (groups.hop_link_cost, fermion_hop_counts, staggered_mass_site).

Author ruling 2026-12-21 ("full alignment with the citation"): the hop's component counts are those of
arxiv_2612_19261 (groups.FERMION_PRIMITIVES), replacing the unpublished draft used since r17. Part 1 rebuilds the
paper's printed constants (Tab. 12, Eq. 53-57) from the component counts, and Tab. 14 (the fiducial KS totals) from
fermion_hop_counts in the paper's own conventions. Part 2 pins the report-rule counts (frame undo, 4-T AND, R-TOL
tolerance, HWP phasing), every addition labeled.
"""
import math

import pytest

from estimates import common as c
from estimates.groups import (FERMION_PRIMITIVES, FP_C_VH, fermion_hop_counts, fiducial_link_cost, fp_printed,
                              fp_reconstruct, hop_link_cost, hop_workspace, mcx_toffolis, rhop_link, spinor_counts,
                              staggered_mass_site, wilson_mass_rotations)

ALL = tuple(FERMION_PRIMITIVES)
EPS = 1e-4
L = math.log2(1 / EPS)
T_FULL = 1.15 * L + 9.2                       # 24.4809 T per rotation at 1e-4


# --------------------------------------------------------------------------- #
# 1. The paper's printed numbers, rebuilt
# --------------------------------------------------------------------------- #

@pytest.mark.parametrize("group", ALL)
@pytest.mark.parametrize("quantity", ("C_G", "C_hop", "C_S"))
def test_printed_constants_rebuild(group, quantity):
    """Tab. 12 C_G = squish + 7 x flags + rotations; C_hop = 2 (hop squish + 7 x flags) + n_diag C_VH;
    Eq. 55/56 C^S = 2 C_G + C_hop. Exact for all eight groups."""
    assert fp_reconstruct(group, quantity) == pytest.approx(FERMION_PRIMITIVES[group].printed[quantity], abs=1e-9)


def test_component_counts_as_printed():
    f = FERMION_PRIMITIVES
    # Tab. 5 (base-angle, after ->): N_B, squish T, flag Toffolis, n_s
    assert [(f[g].n_base, f[g].col_squish_t, f[g].col_flag_toffoli, f[g].col_squish_ns) for g in
            ("Q8", "2T", "2O", "D27", "D54", "S36x3", "S72x3", "S216x3")] == [
        (4, 26, 0, 1), (6, 86, 0, 5), (7, 281, 0, 11), (18, 199, 36, 5), (26, 822, 52, 31), (36, 3124, 124, 47),
        (36, 5708, 124, 86), (63, 18778, 426, 251)]
    # Tab. 10 (hop squish T, n_s), Tab. 11 (flag Toffolis), Tab. 8/9 (classes)
    assert [(f[g].hop_squish_t, f[g].hop_squish_ns, f[g].hop_flag_toffoli, f[g].n_classes) for g in ALL] == [
        (15, 1, 0, 3), (35, 3, 0, 5), (66, 5, 0, 7), (20, 1, 8, 4), (106, 11, 28, 7), (214, 23, 100, 10),
        (340, 39, 100, 10), (2252, 150, 220, 22)]
    assert FP_C_VH == (38.8, 4.6) == (2 + 4 * 9.2, 4 * 1.15)                    # Eq. 49
    assert all(f[g].col_flag_toffoli % 2 == 0 for g in ALL)                     # compute + uncompute pairs


def test_diagonalizer_count_as_printed():
    """FP counts 2 n_cls N diagonalizers (T and T^dag) for BO and the SU(3) groups but n_cls N for Q8 and BT
    (C_hop slopes 27.6 = 6 x 4.6, 46 = 10 x 4.6). Followed as printed."""
    f = FERMION_PRIMITIVES
    for g in ALL:
        mult = 1 if g in ("Q8", "2T") else 2
        assert f[g].n_diag == mult * f[g].n_classes * f[g].n
    assert f["S216x3"].n_diag == 132 and f["S36x3"].n_diag == f["S72x3"].n_diag == 60


@pytest.mark.parametrize("group", ALL)
def test_link_cost_from_the_counts(group):
    """fermion_hop_counts in FP's reading (no undo, per field, no U_P, 7 T compute and uncompute) gives Eq. 53
    and Eq. 57 C^W = 2 ceil(d/2) [C^S + 4N] at d = 3."""
    a, b = FERMION_PRIMITIVES[group].printed["C_S"]
    n = FERMION_PRIMITIVES[group].n
    assert fiducial_link_cost(group) == pytest.approx((a, b), abs=1e-9)
    assert fiducial_link_cost(group, "wilson", 3) == pytest.approx((4 * (a + 4 * n), 4 * b), abs=1e-9)
    assert fiducial_link_cost(group, "wilson", 2) == pytest.approx((2 * (a + 4 * n), 2 * b), abs=1e-9)


# Tab. 13 pure-gauge primitives (a, b): U_x, U_-1, U_Tr, U_FT, U_Phi
PURE_GAUGE = {
    "Q8": [(7, 0), (7, 0), (73.6, 9.2), (14, 0), (73.6, 9.2)],
    "2T": [(154, 0), (28, 0), (101.2, 12.65), (98, 48.3), (294.4, 36.8)],
    "2O": [(392, 0), (112, 0), (350, 4.6), (216, 48.3), (588.8, 73.6)],
    "D27": [(186, 0), (76, 0), (148.8, 4.45), (358.6, 43.7), (2 ** 6 * 9.2, 2 ** 6 * 1.15)],
    "D54": [(196, 0), (90, 0), (1177.6, 147.2), (587, 46), (2 ** 7 * 9.2, 2 ** 7 * 1.15)],
    "S36x3": [(308, 0), (119, 0), (378, 8.05), (1110.6, 55.2), (2 ** 8 * 9.2, 2 ** 8 * 1.15)],
    "S72x3": [(1120, 0), (637, 0), (1414, 8.05), (5416.4, 71.3), (2 ** 9 * 9.2, 2 ** 9 * 1.15)],
    "S216x3": [(2548, 0), (2065, 0), (30924, 17.25), (13597.2, 489.9), (330, 11.5)],
}
# Tab. 14 (staggered, Wilson): N_R, log2(1/eps), per link, total, as printed (two digits; L one decimal)
TAB14 = {
    "Q8": ((1.1e7, 50.0, 5.0e3, 7.6e8), (3.6e7, 51.7, 1.7e4, 2.6e9)),
    "2T": ((3.2e7, 51.5, 1.5e4, 2.3e9), (7.2e7, 52.7, 3.5e4, 5.3e9)),
    "2O": ((4.8e7, 52.1, 2.6e4, 3.9e9), (1.2e8, 53.5, 6.4e4, 9.7e9)),
    "D27": ((4.7e7, 52.1, 2.4e4, 3.7e9), (1.2e8, 53.4, 6.4e4, 9.6e9)),
    "D54": ((9.1e7, 53.0, 4.8e4, 7.2e9), (2.1e8, 54.2, 1.2e5, 1.8e10)),
    "S36x3": ((1.1e8, 53.3, 6.7e4, 1.0e10), (2.8e8, 54.7, 1.8e5, 2.7e10)),
    "S72x3": ((1.5e8, 53.8, 1.1e5, 1.6e10), (3.3e8, 54.9, 2.4e5, 3.6e10)),
    "S216x3": ((2.5e8, 54.5, 2.5e5, 3.7e10), (6.0e8, 55.7, 5.8e5, 8.7e10)),
}
# The same totals to three digits (the Sec. VIII and abstract ranges: 7.6e8-3.7e10 staggered, 2.6e9-8.7e10 Wilson)
TAB14_3 = {"Q8": (7.57e8, 2.58e9), "2T": (2.33e9, 5.28e9), "2O": (3.89e9, 9.67e9), "D27": (3.66e9, 9.61e9),
           "D54": (7.19e9, 1.75e10), "S36x3": (9.99e9, 2.71e10), "S72x3": (1.65e10, 3.61e10),
           "S216x3": (3.73e10, 8.65e10)}


def _fiducial(group, fermion, d=3, n_s=10, n_t=50, n_f=1, eps_t=1e-8):
    """FP Sec. VIII: the KS total on N_s^d sites, N_t steps, eps = eps_T / N_R. Fermion link cost from
    fermion_hop_counts (fiducial_link_cost), mass from wilson_mass_rotations / one R_Z per staggered mode."""
    add = lambda *xs: (sum(x[0] for x in xs), sum(x[1] for x in xs))
    mul = lambda k, x: (k * x[0], k * x[1])
    ux, um, tr, ft, ph = PURE_GAUGE[group]
    n = FERMION_PRIMITIVES[group].n
    gauge = add(mul(2, ft), ph, mul(d - 1, add(mul(0.5, tr), mul(3, ux), mul(3, um))))
    link = add(gauge, mul(n_f, fiducial_link_cost(group, fermion, d)))
    rz_site = n * n_f if fermion == "staggered" else wilson_mass_rotations(n, n_f, d)
    mass = mul(n_s ** d * rz_site, (9.2, 1.15))
    tot = add(mul(d * n_t * n_s ** d, link), mul(n_t, mass))
    n_r = tot[1] / 1.15
    lg = math.log2(n_r / eps_t)
    return n_r, lg, link[0] + link[1] * lg, tot[0] + tot[1] * lg


def _two_digits(x):
    return float(f"{x:.1e}")


@pytest.mark.parametrize("group", ALL)
def test_tab14_fiducial_reproduced(group):
    """FP Tab. 14 to its printed digits from the model's hop counts in FP's conventions (eps = 1e-8 / N_R,
    7 T per Toffoli, no frame undo, no U_P, squish per field)."""
    for fermion, printed, total3 in zip(("staggered", "wilson"), TAB14[group], TAB14_3[group]):
        n_r, lg, per_link, total = _fiducial(group, fermion)
        assert (_two_digits(n_r), round(lg, 1), _two_digits(per_link), _two_digits(total)) == printed, (group, fermion)
        assert float(f"{total:.2e}") == total3


def test_tab14_ranges():
    stag = [_fiducial(g, "staggered")[3] for g in ALL]
    wil = [_fiducial(g, "wilson")[3] for g in ALL]
    assert (f"{min(stag):.1e}", f"{max(stag):.1e}", f"{min(wil):.1e}", f"{max(wil):.1e}") == \
        ("7.6e+08", "3.7e+10", "2.6e+09", "8.7e+10")
    ratios = [w / s for w, s in zip(wil, stag)]
    assert (round(min(ratios), 1), round(max(ratios), 1)) == (2.2, 3.4)


# --------------------------------------------------------------------------- #
# 2. Report-rule counts (frame undo, 4-T AND, R-TOL tolerance, HWP phasing)
# --------------------------------------------------------------------------- #

def test_mcx_conventions():
    assert [mcx_toffolis(n) for n in range(1, 8)] == [0, 1, 2, 3, 4, 5, 6]
    assert [mcx_toffolis(n, "2n-3") for n in range(1, 8)] == [0, 1, 3, 5, 7, 9, 11]
    with pytest.raises(ValueError):
        mcx_toffolis(3, "bogus")


def test_s216x3_breakdown():
    """Ch. 5's 2033 hop: 3 fields, undo, per-field squish (FP's N_f copies), HWP phasing."""
    items = {i["name"]: (i["toffoli"], i["uncompute_toffoli"], i["t_direct"], i["n_rot"])
             for i in fermion_hop_counts("S216x3", 3)["items"]}
    assert items == {"colour_squish_and_parity": (4 * 3 * 213, 4 * 3 * 213, 3 * 2 * 18778, 0),
                     "colour_rotations": (0, 0, 0, 4 * 3 * 2 * 63),               # 4 frame applications x 3 fields
                     "hop_squish_and_flags": (3 * 220, 3 * 220, 3 * 2 * 2252, 0),
                     "hop_diagonalizers": (0, 0, 2 * 396, 4 * 396),               # 396 = 132 x 3 fields
                     "hop_phasing_hwp": (16, 0, 0, 5)}                            # HWP(k=18)
    h = hop_link_cost("S216x3", 3, eps=EPS, toffoli_convention="and", legacy=False)
    assert h["t"] == pytest.approx(4 * (2556 + 660 + 16) + 3 * 2 * (18778 + 2252) + 792 + (1512 + 1584 + 5) * T_FULL)
    # FP's own C^S x 3 fields at the same eps, 7 T: the model adds the undo (1512 / 2 rotations, flags) and the HWP
    lit = hop_link_cost("S216x3", 3, eps=EPS, undo=False, phasing="none", legacy=False)
    assert lit["t"] == pytest.approx(3 * fp_printed("S216x3", "C_S", EPS), rel=1e-12)


def test_staggered_breakdown_2O():
    items = {i["name"]: (i["toffoli"], i["t_direct"], i["n_rot"]) for i in fermion_hop_counts("2O", 1)["items"]}
    assert items == {"colour_squish_and_parity": (0, 2 * 281, 0),               # SU(2): no flags (Sec. IV.C)
                     "colour_rotations": (0, 0, 4 * 4 * 7),                      # 4 applications x 4 N_B
                     "hop_squish_and_flags": (0, 2 * 66, 0),
                     "hop_diagonalizers": (0, 2 * 28, 4 * 28),                   # 28 = 2 x 7 classes x N=2
                     "hop_phasing_hwp": (3, 0, 3)}                               # HWP(k=4)


@pytest.mark.parametrize("group,n_stag,tof,tdir,rot", [
    ("2T", 1, 3, 262, 139), ("2O", 1, 3, 750, 227),
    ("S36x3", 1, 352, 6796, 531), ("S36x3", 3, 1060, 20388, 1589),
    ("S72x3", 3, 1060, 36648, 1589), ("S216x3", 1, 1076, 42324, 1035), ("S216x3", 3, 3232, 126972, 3101)])
def test_staggered_counts_per_link(group, n_stag, tof, tdir, rot):
    """Default: share="field", undo=True, HWP phasing."""
    h = fermion_hop_counts(group, n_stag)
    assert (h["share"], h["undo"]) == ("field", True)
    assert (h["toffoli"], h["t_direct"], h["n_rot"]) == (tof, tdir, rot)
    assert h["toffoli"] == sum(i["toffoli"] for i in h["items"])


def test_undo_and_sharing_variants():
    full, no_undo = fermion_hop_counts("S72x3", 3), fermion_hop_counts("S72x3", 3, undo=False)
    assert full["t_direct"] == no_undo["t_direct"]                               # the squish count is FP's
    assert full["n_rot"] - no_undo["n_rot"] == 2 * 3 * 72                         # V_C^dag rotation sets
    assert full["toffoli"] - no_undo["toffoli"] == 2 * 3 * 62                      # and their flags
    link = fermion_hop_counts("S72x3", 3, share="link")
    assert full["t_direct"] - link["t_direct"] == 2 * 2 * (5708 + 340)             # squishes shared by 3 fields (2026-12-21 (340-T Sigma(72x3) hop squish): was 343)
    assert full["toffoli"] - link["toffoli"] == 2 * 100                            # hop flags shared
    assert link["n_rot"] == full["n_rot"]
    with pytest.raises(ValueError):
        fermion_hop_counts("S72x3", 3, share="draft")


def test_toffoli_conventions():
    """Under "and" each flag compute is a 4-T AND and its uncompute is measured; under "textbook" FP's 7 T
    for both."""
    a = hop_link_cost("S36x3", 3, eps=EPS, toffoli_convention="and", legacy=False)
    t = hop_link_cost("S36x3", 3, eps=EPS, toffoli_convention="textbook", legacy=False)
    assert a["t_toffoli"] == 4 * a["toffoli"]
    assert t["t_toffoli"] == 7 * (t["toffoli"] + t["uncompute_toffoli"])
    assert t["t"] - a["t"] == pytest.approx(7 * (a["toffoli"] + a["uncompute_toffoli"]) - 4 * a["toffoli"])
    assert sum(i["t"] for i in a["items"]) == pytest.approx(a["t"], rel=1e-12)


def test_phasing_options():
    hwp = fermion_hop_counts("S36x3", 3)
    plain = fermion_hop_counts("S36x3", 3, phasing="plain")
    none = fermion_hop_counts("S36x3", 3, phasing="none")
    assert plain["n_rot"] - none["n_rot"] == 18 and plain["toffoli"] == none["toffoli"]
    assert hwp["n_rot"] - none["n_rot"] == c.hwp_synth_rotations(18) == 5
    assert hwp["toffoli"] - none["toffoli"] == c.hwp_toffolis(18) == 16


def test_wilson_2O_d3():
    """Ch. 9's 2O Wilson kernel at d = 3: 2 ceil(d/2) = 4 spinor components (FP Eq. 54), each with its own color
    frame, squish and hop; the spinor frame 8 ceil(d/2) N = 32 T, no Toffoli (Eq. 39)."""
    w = fermion_hop_counts("2O", 1, fermion="wilson", d=3, phasing="none")
    assert w["n_spin"] == 4
    assert (w["toffoli"], w["t_direct"], w["n_rot"]) == (0, 4 * (2 * 281 + 2 * 66 + 2 * 28) + 32, 4 * (4 * 28 + 4 * 28))
    assert spinor_counts(3, 2) == {"toffoli": 0, "t_direct": 32, "n_rot": 0}
    assert spinor_counts(2, 1) == {"toffoli": 0, "t_direct": 8, "n_rot": 0}
    assert fermion_hop_counts("2O", 1, fermion="wilson", d=2)["n_spin"] == 2
    with pytest.raises(ValueError):
        fermion_hop_counts("2O", 1, fermion="wilson")


def test_workspace():
    """Clean qubits of one link's hop, one field at a time: the angle register is held, the squish scratch is
    released between the color and the eigen-class squish (FP Tab. 5, Tab. 10)."""
    assert hop_workspace("S216x3") == {"angle_register": 32, "colour_squish_scratch": 251, "eig_register": 5,
                                       "hop_squish_scratch": 150, "colour_stage": 283, "hop_stage": 187, "peak": 283}
    assert hop_workspace("S72x3")["peak"] == 29 + 86 == 115
    assert hop_workspace("S36x3")["peak"] == 29 + 47 == 76
    assert FERMION_PRIMITIVES["S216x3"].n_base == 12 + 18 + 14 + 7 + 6 + 6       # per-value thetas + phi base angles
    assert FERMION_PRIMITIVES["S36x3"].n_base == 7 + 6 + 4 + 7 + 6 + 6


def test_z3_keeps_rhop_structure_at_full_fit():
    h = hop_link_cost("Z3", 3, eps=EPS)
    assert (h["toffoli"], h["n_rot"]) == (8 * 7, 8 * 4)
    assert h["t"] == pytest.approx(rhop_link("Z3", 3, 3, EPS, synthesis="rus")["t"], rel=1e-12)
    assert h["t"] == pytest.approx(8 * (4 * T_FULL + 49), rel=1e-12)
    assert hop_link_cost("Z3", 4, eps=EPS, k=12)["n_rot"] == 32


def test_cost_at_eps_and_rtol():
    h = hop_link_cost("2O", 1, eps=EPS)
    assert h["t"] == pytest.approx(7 * 3 + 750 + 227 * T_FULL, rel=1e-12)
    r = hop_link_cost("S72x3", 3, n_rot_circuit=1e6)
    assert r["eps"] == pytest.approx(1e-4, rel=1e-12)
    with pytest.raises(ValueError):
        hop_link_cost("2O", 1)


def test_legacy_comparison_carried():
    h = hop_link_cost("S72x3", 3, eps=EPS)
    old = rhop_link("S72x3", 3, 3, EPS, synthesis="rus-slope")["t"]
    assert h["legacy"]["rhop_rus_slope"] == old == pytest.approx(6940.25, abs=0.01)   # app10:90 '6.9e3'
    assert h["legacy"]["ratio_new_over_rhop_rus_slope"] == pytest.approx(h["t"] / old)


# --------------------------------------------------------------------------- #
# Mass
# --------------------------------------------------------------------------- #

def test_staggered_mass_site():
    m = staggered_mass_site(3, 3, EPS)
    assert (m["k"], m["n_rot"], m["n_toffoli"]) == (9, 4, 7)
    assert m["t"] == pytest.approx(4 * T_FULL + 49, rel=1e-12)
    assert staggered_mass_site(3, 1, n_rot_circuit=1e6)["t"] == pytest.approx(2 * T_FULL + 7, rel=1e-12)
    with pytest.raises(ValueError):
        staggered_mass_site(3, 1)


def test_wilson_mass_rotations():
    """FP Eq. 52: 2 ceil(d/2) N_psi."""
    assert wilson_mass_rotations(2, 1, 1) == 4 and wilson_mass_rotations(2, 1, 2) == 4
    assert wilson_mass_rotations(2, 1, 3) == 8 and wilson_mass_rotations(3, 2, 4) == 24
