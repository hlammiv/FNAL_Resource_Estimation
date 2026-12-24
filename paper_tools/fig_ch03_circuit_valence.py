#!/usr/bin/env python3
"""Ch. 3 schematic: one shot as a circuit, and the valence-space truncation (card MD1223-31, draft 2).

(a) Two rows. Each draws the physical process over the circuit that computes it, element above element.
    Top, mu -> e conversion on 27Al: the nucleus over the one ground-state projection (N_proj = 1), the
    contact vertex with the muon in and the electron out over the query of the block-encoded operator, here
    inside a Hadamard test (H, control, H on the test qubit) that returns <Psi|O_X|Psi>/lambda. The final
    nucleus is the initial one and has no filter under it.
    Bottom, 0nubb for the pair 76Ge/76Se: the parent over the first projection, the vertex (two neutrons in,
    two protons and two electrons out) over the query, opened once into PREPARE, SELECT and PREPARE^dagger,
    and the daughter over the second projection in the same register (N_proj = 2). The run succeeds with
    probability |M/lambda|^2.
    A projection is drawn as a filter on the spectrum: the ground level passes, the excited levels are greyed,
    and the gap Delta that sets its length is marked. The system register is a bundle of three wires, colored
    after a filter by the nucleus whose ground state it then holds.
(b) The valence spaces of the survey table as one level scheme. Each column is one space: the orbits of the inert
    core, the orbits kept as active modes, and the orbits dropped. In the 100Mo column the left marks are the
    protons (jj44) and the right marks the neutrons (jj55).

Panel (a) prints no number. The orbit lists and the mode counts of panel (b) come from the Ch. 3 model. The
vertical order of the orbits is schematic and the spacings carry no energies.

Usage:  python3 paper_tools/fig_ch03_circuit_valence.py [out.pdf]

With no argument the PDF goes to the figure directory of fnalfig (FNALFIG_DIR), as for every script that
build_figures.sh lists.
"""
import sys
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Circle

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import estimates                                                                  # noqa: E402

import cartoon as ct                                                              # noqa: E402
import fnalfig as ff                                                              # noqa: E402

W, H = 0.98 * ff.TEXTWIDTH_IN, 2.60          # canvas = printed size, so the fonts print at their nominal sizes
WA, GAP = 3.34, 0.10                         # width of panel (a) and the gap to panel (b), inches
FS = 7.0

# Rows of panel (b), bottom to top: (label, orbits (n, l, 2j) of the row, extra space above the row).
L_NAME = "spdfgh"
ROWS = (
    (r"$0s,\,0p$", ((0, 0, 1), (0, 1, 3), (0, 1, 1)), True),
    (None, ((0, 2, 5),), False), (None, ((1, 0, 1),), False), (None, ((0, 2, 3),), True),
    (None, ((0, 3, 7),), True),
    (None, ((1, 1, 3),), False), (None, ((0, 3, 5),), False), (None, ((1, 1, 1),), False), (None, ((0, 4, 9),), True),
    (None, ((0, 4, 7),), False), (None, ((1, 2, 5),), False), (None, ((1, 2, 3),), False), (None, ((2, 0, 1),), False),
    (None, ((0, 5, 11),), True),
    ("higher", (), False),
)
# Columns of panel (b): (nucleus, space label, proton space, neutron space) with the model's SHELLS keys.
COLUMNS = (
    (r"$^{27}$Al", r"$sd$", "sd", "sd"),
    (r"$^{48}$Ca", r"$f_{7/2}p_{3/2}$", "f7p3", "f7p3"),
    (r"$^{48}$Ca", r"$pf$", "pf", "pf"),
    (r"$^{76}$Ge", r"$jj44$", "jj44", "jj44"),
    (r"$^{100}$Mo", None, "jj44", "jj55"),
    (r"$^{136}$Xe", r"$jj55$", "jj55", "jj55"),
)


def model_numbers():
    m = estimates.load(3)
    a = m.Assumptions()
    i = m.model(a, "2033").intermediates
    assert i["n_proj_pairs"] == 2 and i["n_registers_pairs"] == 1                # as drawn in panel (a)
    states = lambda key: sum(tj + 1 for _, _, tj in m.SHELLS[key])            # per species
    modes = [states(p) + states(n) for _, _, p, n in COLUMNS]
    assert modes[4] == sum(i["register_mo_ru_modes"])                         # protons jj44 + neutrons jj55
    return dict(shells=m.SHELLS, modes=modes)


def orbit_label(o):
    n, l, tj = o
    return rf"${n}{L_NAME[l]}_{{{tj}/2}}$"


def panel_axes(fig, x0, w):
    """Bare axes in inch units, so positions and sizes below are inches on the printed page."""
    ax = fig.add_axes([x0 / W, 0, w / W, 1])
    ff.blank(ax)
    ax.set_aspect("auto")
    ax.set_xlim(0, w)
    ax.set_ylim(0, H)
    return ax


# ---------------------------------------------------------------- panel (a): drawing elements
PALE_ORANGE = "#fdf0e6"
MINT = "#7fd4bd"                    # second nucleon species of the daughter
AL = dict(color=ff.BLUE, alt=ff.SKY, seed=5)
GE = dict(color=ff.BLUE, alt=ff.SKY, seed=2)
SE = dict(color=ff.GREEN, alt=MINT, seed=9)
NN = 12                             # nucleons drawn per nucleus
R_NUC = 0.135                       # nucleus radius, inches (the halo is 1.32 times this)
R_HALO = 1.32 * R_NUC
PAD = 0.105                         # how far a box reaches above and below its wires


def meter(ax, x, y, w=0.20, h=0.17, color=ff.INK):
    """Measurement symbol centered on (x, y)."""
    ct.box(ax, (x - w / 2, y - h / 2), w, h, color=color, lw=0.8, r=0.02, z=5)
    ax.add_patch(Arc((x, y - 0.045), 0.12, 0.12, theta1=0, theta2=180, color=color, lw=0.7, zorder=6))
    ax.plot([x, x + 0.045], [y - 0.045, y + 0.045], color=color, lw=0.7, zorder=6)


def bundle(ax, x0, x1, y, color=ff.GREY):
    """The system register: three parallel wires."""
    for dy in (-0.021, 0.0, 0.021):
        ax.plot([x0, x1], [y + dy, y + dy], color=color, lw=0.65, zorder=2, solid_capstyle="butt")


def wire(ax, x0, x1, y, color=ff.GREY):
    ax.plot([x0, x1], [y, y], color=color, lw=0.7, zorder=2, solid_capstyle="butt")


def gate(ax, x0, x1, ylo, yhi, text, color, fc="white", size=FS):
    ct.box(ax, (x0, ylo), x1 - x0, yhi - ylo, color=color, fc=fc, lw=0.9, r=0.03, z=5)
    ct.txt(ax, ((x0 + x1) / 2, (ylo + yhi) / 2), text, size=size, color=color)


def spectrum_filter(ax, x0, ylo, yhi, color, w=0.46):
    """Ground-state projection drawn as a filter on the spectrum: the ground level passes (bold, in the
    color of its nucleus), the excited levels are greyed, and the gap that sets the cost is marked."""
    ct.box(ax, (x0, ylo), w, yhi - ylo, color=color, lw=1.0, r=0.04, z=5)
    h = yhi - ylo
    y0, y1 = ylo + 0.075, ylo + 0.075 + 0.42 * h
    xa, xb = x0 + 0.055, x0 + 0.265
    ax.plot([xa, xb], [y0, y0], color=color, lw=2.2, solid_capstyle="butt", zorder=6)
    top = yhi - 0.055
    for y in (y1, y1 + 0.52 * (top - y1), top):
        ax.plot([xa, xb], [y, y], color=ff.LIGHTGREY, lw=1.0, solid_capstyle="butt", zorder=6)
    xg = x0 + 0.318
    ct.arrow(ax, (xg, y0), (xg, y1), color=ff.MIDGREY, lw=0.6, style="<|-|>", mut=3.5, z=6)
    ct.txt(ax, (xg + 0.028, 0.5 * (y0 + y1)), r"$\Delta$", size=FS, color=ff.MIDGREY, ha="left")


def vertex(ax, xy, r=0.05, color=ff.ORANGE, z=6):
    """Fuzzy contact vertex, the BSM operator."""
    for k, (rr, a) in enumerate(((r * 1.75, 0.10), (r * 1.35, 0.18), (r, 0.85))):
        ax.add_patch(Circle(xy, rr, facecolor=color, alpha=a, edgecolor="none", zorder=z + k))


def link(ax, x, y0, y1):
    """Dotted tie between the contact vertex and the query that block-encodes its operator."""
    ax.plot([x, x], [y0, y1], color=ff.ORANGE, lw=0.8, ls=(0, (1, 1.6)), zorder=3)


def kets(ax, x, ys, labels):
    for y, s in zip(ys, labels):
        ct.txt(ax, (x, y), s, size=FS, ha="right")


def circuits(ax):
    """Data units are inches. Each row is the physical process (nuclei, contact vertex, leptons) drawn
    over the circuit that computes it, element above element: a nucleus over the filter that projects
    onto its ground state, the vertex over the query of the block-encoded operator."""
    XK, XW = 0.22, 0.25                 # right edge of the input kets, start of the wires
    XF1, WF = 0.32, 0.46                # first filter
    XQ0, XQ1 = 0.85, 2.23               # the opened query of the lower row
    XF2 = 2.30                          # second filter (lower row), and the column of the final nucleus
    TIP = 0.155                         # how far the lepton lines rise above the vertex
    xn1, xq, xn2 = XF1 + WF / 2, 0.5 * (XQ0 + XQ1), XF2 + WF / 2

    # ------------------------------------------------ mu -> e: one projection, Hadamard test of one query
    ys, ya, yt = 1.875, 1.665, 1.455
    yn = ys + PAD + 0.02 + R_HALO
    ct.txt(ax, (0.03, 2.505), r"$\mu\to e$:  one ground-state projection, $N_{\rm proj}=1$", size=7.5, ha="left")

    ct.nucleus(ax, (xn1, yn), r=R_NUC, n=NN, **AL)
    ct.nucleus(ax, (xn2, yn), r=R_NUC, n=NN, **AL)
    ct.txt(ax, (xn1 - R_HALO - 0.035, yn), r"$^{27}$Al", size=FS, color=ff.BLUE, ha="right")
    ct.txt(ax, (xn2 + R_HALO + 0.035, yn), r"$^{27}$Al", size=FS, color=ff.BLUE, ha="left")
    vertex(ax, (xq, yn))
    ct.arrow(ax, (xn1 + R_HALO + 0.02, yn), (xq, yn), color=ff.BLUE, lw=0.9, mut=5, shrinkB=6)
    ct.arrow(ax, (xq, yn), (xn2 - R_HALO - 0.02, yn), color=ff.BLUE, lw=0.9, mut=5, shrinkA=6)
    ct.txt(ax, (0.5 * (xn1 + R_HALO + xq), yn - 0.085), r"$N$", size=FS, color=ff.BLUE)
    ct.txt(ax, (0.5 * (xn2 - R_HALO + xq), yn - 0.085), r"$N$", size=FS, color=ff.BLUE)
    ct.arrow(ax, (xq - 0.36, yn + TIP), (xq, yn), color=ff.INK, lw=0.9, mut=5, shrinkB=5)
    ct.arrow(ax, (xq, yn), (xq + 0.36, yn + TIP), color=ff.INK, lw=0.9, mut=5, shrinkA=5)
    ct.txt(ax, (xq - 0.39, yn + TIP), r"$\mu^-$", size=7.5, ha="right")
    ct.txt(ax, (xq + 0.39, yn + TIP), r"$e^-$", size=7.5, ha="left")
    ct.txt(ax, (xq, yn + 0.172), r"$\hat{\mathcal{O}}_X$", size=FS, color=ff.ORANGE)

    link(ax, xq, ys + PAD, yn - 0.095)

    kets(ax, XK, (ys, ya, yt), (r"$|{\rm ref}\rangle$", r"$|0\rangle$", r"$|0\rangle$"))
    u0, u1 = xq - 0.22, xq + 0.22       # the query, closed
    xe = 1.90                           # where the system and ancilla wires end
    bundle(ax, XW, XF1, ys)
    bundle(ax, XF1 + WF, u0, ys, ff.BLUE)
    bundle(ax, u1, xe, ys)              # after the controlled query the state is no longer the 27Al one
    wire(ax, XW, XF1, ya)
    wire(ax, XF1 + WF, u0, ya)
    wire(ax, u1, xe, ya)
    spectrum_filter(ax, XF1, ya - PAD, ys + PAD, ff.BLUE, w=WF)
    gate(ax, u0, u1, ya - PAD, ys + PAD, r"$U_{\mathcal{O}}$", ff.ORANGE, fc=PALE_ORANGE, size=8)
    ct.txt(ax, (xe + 0.05, ys), "system", size=FS, color=ff.MIDGREY, ha="left")
    ct.txt(ax, (xe + 0.05, ya), "ancillae", size=FS, color=ff.MIDGREY, ha="left")
    # the test qubit: H, control of the query, H, measurement
    hw = 0.085
    h1, h2, xm = 1.04, 2.02, 2.29
    for xa_, xb_ in ((XW, h1 - hw), (h1 + hw, h2 - hw), (h2 + hw, xm - 0.10)):
        wire(ax, xa_, xb_, yt)
    for xh in (h1, h2):
        gate(ax, xh - hw, xh + hw, yt - hw, yt + hw, r"$H$", ff.INK)
    ax.plot([xq, xq], [yt, ya - PAD], color=ff.ORANGE, lw=0.8, zorder=3)
    ax.plot([xq], [yt], "o", ms=3.6, color=ff.ORANGE, zorder=6)
    meter(ax, xm, yt)
    ct.txt(ax, (xm + 0.15, yt), r"$\langle\Psi|\hat{\mathcal{O}}_X|\Psi\rangle/\lambda$", size=FS, ha="left")

    # ------------------------------------------------ 0nubb: two projections around one query
    ys, ya = 0.59, 0.37
    yn = ys + PAD + 0.02 + R_HALO
    ct.txt(ax, (0.03, 1.24), r"$0\nu\beta\beta$:  two projections around one query, $N_{\rm proj}=2$",
           size=7.5, ha="left")

    ct.nucleus(ax, (xn1, yn), r=R_NUC, n=NN, **GE)
    ct.nucleus(ax, (xn2, yn), r=R_NUC, n=NN, **SE)
    ct.txt(ax, (xn1 - R_HALO - 0.035, yn), r"$^{76}$Ge", size=FS, color=ff.BLUE, ha="right")
    ct.txt(ax, (xn2 + R_HALO + 0.035, yn), r"$^{76}$Se", size=FS, color=ff.GREEN, ha="left")
    vertex(ax, (xq, yn))
    for dy in (0.045, -0.045):
        ct.arrow(ax, (xn1 + R_HALO + 0.02, yn + dy), (xq, yn), color=ff.BLUE, lw=0.8, mut=5, shrinkB=6)
        ct.arrow(ax, (xq, yn), (xn2 - R_HALO - 0.02, yn + dy), color=ff.GREEN, lw=0.8, mut=5, shrinkA=6)
    ct.txt(ax, (0.5 * (xn1 + R_HALO + xq) - 0.06, yn - 0.115), r"$2n$", size=FS, color=ff.BLUE)
    ct.txt(ax, (0.5 * (xn2 - R_HALO + xq) + 0.06, yn - 0.115), r"$2p$", size=FS, color=ff.GREEN)
    for sgn in (-1, 1):
        ct.arrow(ax, (xq, yn), (xq + sgn * 0.25, yn + TIP), color=ff.INK, lw=0.9, mut=5, shrinkA=5)
        ct.txt(ax, (xq + sgn * 0.28, yn + TIP), r"$e^-$", size=7.5, ha="left" if sgn > 0 else "right")
    ct.txt(ax, (xq, yn + 0.172), r"$\hat{\mathcal{O}}^{0\nu}$", size=FS, color=ff.ORANGE)

    link(ax, xq, ys + PAD, yn - 0.095)

    kets(ax, XK, (ys, ya), (r"$|{\rm ref}\rangle$", r"$|0\rangle$"))
    ylo, yhi = ya - PAD, ys + PAD
    xm = 2.91
    bundle(ax, XW, XF1, ys)
    bundle(ax, XF1 + WF, XQ0, ys, ff.BLUE)
    bundle(ax, XQ1, XF2, ys)
    bundle(ax, XF2 + WF, xm + 0.10, ys, ff.GREEN)
    wire(ax, XW, XF1, ya)
    wire(ax, XF1 + WF, XQ0, ya)
    wire(ax, XQ1, XF2, ya)
    wire(ax, XF2 + WF, xm - 0.10, ya)
    spectrum_filter(ax, XF1, ylo, yhi, ff.BLUE, w=WF)
    spectrum_filter(ax, XF2, ylo, yhi, ff.GREEN, w=WF)
    meter(ax, xm, ya)

    # the query opened once: PREPARE on the ancillae, SELECT on the system, PREPARE^dagger on the ancillae
    ct.box(ax, (XQ0, ylo), XQ1 - XQ0, yhi - ylo, color=ff.ORANGE, fc=PALE_ORANGE, lw=0.9, r=0.04, z=3)
    gh = 0.078
    p0, p1 = XQ0 + 0.04, XQ0 + 0.60                    # PREPARE
    d0, d1 = XQ1 - 0.665, XQ1 - 0.04                   # PREPARE^dagger
    xc = 0.5 * (p1 + d0)                               # control of SELECT
    s0, s1 = xc - 0.24, xc + 0.24                      # SELECT
    bundle(ax, XQ0, s0, ys, ff.BLUE)
    bundle(ax, s1, XQ1, ys)
    for xa_, xb_ in ((XQ0, p0), (p1, d0), (d1, XQ1)):
        wire(ax, xa_, xb_, ya)
    gate(ax, p0, p1, ya - gh, ya + gh, "PREPARE", ff.ORANGE)
    gate(ax, d0, d1, ya - gh, ya + gh, r"PREPARE$^\dagger$", ff.ORANGE)
    gate(ax, s0, s1, ys - gh, ys + gh, "SELECT", ff.ORANGE)
    ax.plot([xc, xc], [ya, ys - gh], color=ff.ORANGE, lw=0.8, zorder=4)
    ax.plot([xc], [ya], "o", ms=3.6, color=ff.ORANGE, zorder=6)

    ct.txt(ax, (xm + 0.14, ya), r"$|M/\lambda|^2$", size=FS, ha="left")

    ct.txt(ax, (WA / 2, 0.07), "(a)  one shot: the process and its circuit", size=7.5, va="bottom")


def levels(ax, num, w):
    x_lab, x0, dx, half = 0.47, 0.52, 0.395, 0.135
    xc = [x0 + dx * (k + 0.5) for k in range(len(COLUMNS))]

    # row heights
    pitch, extra, y = 0.101, 0.030, 0.62
    ys = []
    for _, _, gap_above in ROWS:
        ys.append(y)
        y += pitch + (extra if gap_above else 0.0)

    # where the core ends and the valence space ends, per species and column
    shells = num["shells"]
    row_of = {o: r for r, (_, orbs, _) in enumerate(ROWS) for o in orbs}

    def span(key):
        rows = sorted(row_of[o] for o in shells[key])
        assert rows == list(range(rows[0], rows[-1] + 1)), key          # the kept orbits are adjacent rows
        return rows[0], rows[-1]

    def mark(xa, xb, r, lo, hi):
        if r < lo:
            ax.plot([xa, xb], [ys[r]] * 2, color=ff.LIGHTGREY, lw=2.4, solid_capstyle="butt", zorder=3)
        elif r <= hi:
            ax.plot([xa, xb], [ys[r]] * 2, color=ff.BLUE, lw=2.4, solid_capstyle="butt", zorder=3)
        else:
            ax.plot([xa, xb], [ys[r]] * 2, color=ff.GREY, lw=0.6, ls=(0, (2, 1.6)), zorder=3)

    for k, (nuc, space, kp, kn) in enumerate(COLUMNS):
        (plo, phi), (nlo, nhi) = span(kp), span(kn)
        for r in range(len(ROWS)):
            if kp == kn:
                mark(xc[k] - half, xc[k] + half, r, plo, phi)
            else:                                   # protons left, neutrons right
                mark(xc[k] - half, xc[k] - 0.02, r, plo, phi)
                mark(xc[k] + 0.02, xc[k] + half, r, nlo, nhi)
        if space:
            ct.txt(ax, (xc[k], 2.355), space, size=FS)
        else:
            ct.txt(ax, (xc[k] - 0.078, 2.355), r"$p$", size=FS)
            ct.txt(ax, (xc[k] + 0.078, 2.355), r"$n$", size=FS)
        ct.txt(ax, (xc[k], 0.47), f"{num['modes'][k]}", size=FS)

    # nuclei, with one label over the two 48Ca columns
    for k, (nuc, *_ ) in enumerate(COLUMNS):
        if k in (1, 2):
            continue
        ct.txt(ax, (xc[k], 2.51), nuc, size=FS)
    ct.txt(ax, (0.5 * (xc[1] + xc[2]), 2.51), COLUMNS[1][0], size=FS)
    ax.plot([xc[1] - half, xc[2] + half], [2.435, 2.435], color=ff.GREY, lw=0.6, zorder=3)

    for r, (lab, orbs, _) in enumerate(ROWS):
        ct.txt(ax, (x_lab, ys[r]), lab or orbit_label(orbs[0]), size=FS, ha="right",
               color=ff.MIDGREY if lab == "higher" else ff.INK)
    ct.txt(ax, (x_lab, 0.47), "modes", size=FS, ha="right")

    # legend
    yl = 0.30
    for x, kind, lab in ((0.30, "core", "inert core"), (1.26, "val", "active"), (2.02, "drop", "dropped")):
        if kind == "core":
            ax.plot([x, x + 0.20], [yl, yl], color=ff.LIGHTGREY, lw=2.4, solid_capstyle="butt")
        elif kind == "val":
            ax.plot([x, x + 0.20], [yl, yl], color=ff.BLUE, lw=2.4, solid_capstyle="butt")
        else:
            ax.plot([x, x + 0.20], [yl, yl], color=ff.GREY, lw=0.6, ls=(0, (2, 1.6)))
        ct.txt(ax, (x + 0.25, yl), lab, size=FS, ha="left", color=ff.MIDGREY)

    ct.txt(ax, (w / 2, 0.07), "(b)  orbits kept by each valence space", size=7.5, va="bottom")


def main(out=None):
    num = model_numbers()
    ff.setup(truetype=True, tight=False)
    fig = plt.figure(figsize=(W, H), dpi=300)
    wb = W - WA - GAP - 0.02
    circuits(panel_axes(fig, 0.02, WA))
    levels(panel_axes(fig, 0.02 + WA + GAP, wb), num, wb)
    if out:
        out = Path(out)
        out.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(out)
        print(f"wrote {out}")
    else:
        ff.save(fig, "ch03_circuit_valence")
    return fig


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
