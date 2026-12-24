#!/usr/bin/env python3
"""Ch. 6 cartoon: the light-cone problem, and the two ways around it.

Three panels in one row at text width (layout since 2026-10-12, author decision):
(a) the featured route (inject a colour-singlet pair, evolve, count by species),
(b) the fragmentation instance (the same source on the vacuum, shower, a hadron h
at momentum fraction z, D(z)), (c) the light-cone obstruction that applies to (b) only.

Labels carry no background patch and none may touch a line, a shape or another label:
labelcheck.check() fails the build when one does (card MD1223-52, 2026-12-23).

Usage: fig_ch06_collider.py [OUT.pdf]   (default: ch06_collider.pdf in FNALFIG_DIR)
"""

import sys

import numpy as np
from matplotlib.patches import Circle

import cartoon as ct
import fnalfig as ff
import labelcheck
import matplotlib.pyplot as plt

DASH = "\u2013"   # en dash: "--" outside math mode prints as two hyphens


def caption(ax, s):
    """Panel caption, two lines, set on a common baseline below all three panels."""
    ax.annotate(s, xy=(0.5, 0.01), xycoords=("axes fraction", "figure fraction"),
                ha="center", va="bottom", fontsize=7, color=ff.INK,
                annotation_clip=False, linespacing=1.1)


def lightcone(ax):
    """Coordinates are inches on the panel, so label sizes can be read off directly."""
    ff.blank(ax)
    ax.set_aspect("auto")
    ax.set_xlim(0, 1.58)
    ax.set_ylim(0, 1.32)
    x0, y0 = 0.48, 0.70      # the apex

    # light cone, labelled above its opening
    for sgn in (-1, 1):
        ax.plot([x0, x0 + sgn * 0.45], [y0, y0 + 0.45], color=ff.GREY, lw=0.7, ls=(0, (3, 2)))
    ct.txt(ax, (x0, 1.245), "light cone", size=7, color=ff.GREY)

    # the light-cone separation (what is wanted), label in the open wedge right of the arrow
    ct.arrow(ax, (x0, y0), (x0 + 0.37, y0 + 0.37), color=ff.ORANGE, lw=1.3, style="-|>")
    ct.txt(ax, (1.53, 0.925), "light-cone\nseparation", size=7, color=ff.ORANGE, ha="right",
           linespacing=1.1)

    # the equal-time surrogate in a boosted frame (what is computed), label below its arrow
    ct.arrow(ax, (x0, y0), (1.30, y0), color=ff.BLUE, lw=1.3, style="-|>")
    ct.txt(ax, (0.55, 0.565), r"equal-time, boost $P$", size=7, color=ff.BLUE, ha="left")

    ax.plot([x0], [y0], "o", ms=3.2, color=ff.INK, zorder=6)

    # matching, and where it fails: below the apex, where nothing is drawn. It is the
    # equal-time separation that is matched, so the block sits under that label.
    ct.txt(ax, (0.06, 0.405), "LaMET matching", size=7, color=ff.INK, ha="left")
    ct.txt(ax, (0.06, 0.280), r"needs large $zP$", size=7, color=ff.MIDGREY, ha="left")
    ct.txt(ax, (0.06, 0.155), r"breaks down as $z\to 0$", size=7, color=ff.ORANGE, ha="left")

    caption(ax, "(c)  light-cone obstruction,\n(b) only")


def fragmentation(ax):
    ff.blank(ax)
    ax.set_aspect("auto")
    ax.set_xlim(0, 6.0)
    ax.set_ylim(-0.55, 2.75)

    # The source of panel (a) again, acting on the vacuum as in Eq. (6.1): the quark q whose
    # fragmentation is measured, tied by one flux link to the antiquark that keeps it a singlet.
    y0 = 1.44
    ax.plot([0.44, 0.96], [y0, y0], color=ff.ORANGE, lw=2.2, alpha=0.75, zorder=3,
            solid_capstyle="round")
    for x, lab in ((0.40, r"$\bar q$"), (1.00, r"$q$")):
        ax.add_patch(Circle((x, y0), 0.085, facecolor=ff.BLUE, edgecolor="white", lw=0.5, zorder=5))
        ct.txt(ax, (x, y0 + 0.30), lab, size=7.4, color=ff.BLUE)
    ct.txt(ax, (0.80, 0.90), "source on\nthe vacuum", size=7, color=ff.ORANGE)

    # the quark line leaves the source and ends where the shower starts
    ct.arrow(ax, (1.10, y0), (2.30, y0), color=ff.INK, lw=1.0)

    # a gluon radiated off the quark line itself, not floating beside it
    ct.coil(ax, (1.84, 1.42), (2.44, 0.96), n=4, amp=0.065, color=ff.ORANGE,
            lw=0.75)

    # the shower: three partons leaving the end of the quark line and reaching
    # the hadrons they become, rather than arrows stopping in open space
    for tip in ((3.22, 1.92), (3.30, 1.18), (3.14, 0.62)):
        ct.arrow(ax, (2.32, 1.44), tip, color=ff.GREY, lw=0.6, mut=5, z=2,
                 shrinkB=4)

    # the outgoing hadrons, each a little blob; the second is the hadron h of N_h(P_h), whose
    # momentum fraction z is binned, and the rest are the X of the out-state sum
    zs = [(3.52, 1.98, 0.20), (3.62, 1.10, 0.26), (3.98, 1.62, 0.16),
          (4.06, 0.78, 0.13), (3.46, 0.44, 0.11)]
    for n, (hx, hy, hr) in enumerate(zs):
        ct.hadron(ax, (hx, hy), r=hr, quarks=2, color=ff.ORANGE if n == 1 else ff.BLUE, seed=n + 1,
                  z=4, alpha=0.16, lw=0.7)
    ct.txt(ax, (4.03, 1.12), r"$h$", size=7.4, color=ff.ORANGE)
    ct.txt(ax, (3.80, 2.44), "hadrons", size=7, color=ff.BLUE)

    # binned into the fragmentation function
    x0 = 4.55
    for i in range(5):
        h = 0.28 + 0.86 * np.exp(-((i - 1.1) ** 2) / 2.4)
        ct.box(ax, (x0 + i * 0.26, 0.16), 0.21, h, color=ff.BLUE, fc=ff.BLUE,
               lw=0, r=0.03, alpha=0.28 + 0.11 * i, z=3)
    ax.plot([x0 - 0.06, x0 + 5 * 0.26], [0.16, 0.16], color=ff.INK, lw=0.7)
    # axis label under the bars only, on two lines
    ct.txt(ax, (x0 + 0.62, -0.22), "momentum\n" r"fraction $z$ of $h$", size=7, linespacing=1.1)
    ct.txt(ax, (x0 + 0.62, 1.76), r"$D^h_q(z)$", size=7.6, color=ff.BLUE)
    ct.arrow(ax, (4.30, 1.20), (4.62, 1.20), color=ff.GREY, lw=0.7, mut=6)

    caption(ax, "(b)  fragmentation instance:\nsame source to $D^h_q(z)$")


def featured(ax):
    """The featured route: a colour-singlet q-qbar source injected into the vacuum, evolved in real time for
    the 30-50 a window, its hadrons tallied by species with N_h = U Pi_h U^dagger."""
    ff.blank(ax)
    ax.set_aspect("auto")
    ax.set_xlim(0, 6.0)
    ax.set_ylim(-0.55, 2.85)

    # the injected pair: quark and antiquark joined by one flux link, moving apart along the source axis
    qx, ax_y = (0.55, 1.45), 1.42
    ax.plot([0.62, 1.38], [ax_y, ax_y], color=ff.ORANGE, lw=2.2, alpha=0.75, zorder=3,
            solid_capstyle="round")
    for x, lab in ((0.58, r"$q$"), (1.42, r"$\bar q$")):
        ax.add_patch(Circle((x, ax_y), 0.085, facecolor=ff.BLUE, edgecolor="white", lw=0.5, zorder=5))
        ct.txt(ax, (x, ax_y + 0.30), lab, size=7.4, color=ff.BLUE)
    # short motion arrows under each quark, clear of the time label to their right
    ct.arrow(ax, (0.68, ax_y - 0.26), (0.38, ax_y - 0.26), color=ff.MIDGREY, lw=0.7, mut=5)
    ct.arrow(ax, (1.32, ax_y - 0.26), (1.62, ax_y - 0.26), color=ff.MIDGREY, lw=0.7, mut=5)
    ct.txt(ax, (1.62, 0.60), "color-singlet source,\n" rf"$P\!\sim\!1.5${DASH}$3.1$ GeV", size=7, color=ff.MIDGREY)
    ct.txt(ax, (1.00, 2.20), "injected into\nthe vacuum", size=7, color=ff.ORANGE)

    # real-time evolution across the window
    ct.arrow(ax, (1.95, ax_y), (3.05, ax_y), color=ff.INK, lw=1.0)
    ct.txt(ax, (2.50, ax_y + 0.24), r"evolve $e^{-iHt}$", size=7)
    ct.txt(ax, (2.54, ax_y - 0.26), rf"$t = 30${DASH}$50\,a$", size=7, color=ff.MIDGREY)

    # the hadrons that come out: mesons (2 quarks), a baryon pair (3), a kaon pair marked s
    # two columns, so that each label has a clear slot to the right of its hadron
    had = [((3.40, 2.08), 0.19, 2, "M"), ((3.40, 1.26), 0.20, 2, "M"), ((3.98, 1.67), 0.22, 3, "B"),
           ((3.98, 0.85), 0.22, 3, r"$\bar B$"), ((3.40, 0.44), 0.17, 2, "K")]
    for n, (xy, r, nq, lab) in enumerate(had):
        ct.hadron(ax, xy, r=r, quarks=nq, color=ff.BLUE, seed=n + 11, z=4, alpha=0.16, lw=0.7)
        ct.txt(ax, (xy[0] + r + 0.20, xy[1]), lab, size=7, color=ff.BLUE)
    ct.txt(ax, (3.40, 2.60), "hadrons", size=7, color=ff.BLUE)

    # the species tally: N_h = U Pi_h U^dagger, three bars
    x0 = 4.85
    ct.arrow(ax, (4.36, 1.26), (4.72, 1.26), color=ff.GREY, lw=0.7, mut=6)
    for i, (lab, h) in enumerate((("M", 1.10), ("B", 0.42), ("K", 0.30))):
        ct.box(ax, (x0 + i * 0.34, 0.16), 0.26, h, color=ff.BLUE, fc=ff.BLUE, lw=0, r=0.03,
               alpha=0.30 + 0.12 * i, z=3)
        ct.txt(ax, (x0 + i * 0.34 + 0.13, 0.16 + h + 0.17), lab, size=7)
    ax.plot([x0 - 0.06, x0 + 3 * 0.34], [0.16, 0.16], color=ff.INK, lw=0.7)
    # the count label over the tally it describes, what is read off the tally under it
    ct.txt(ax, (x0 + 0.47, 2.46), "count by\n" r"species, $\mathcal{N}_h$", size=7, color=ff.BLUE, linespacing=1.1)
    ct.txt(ax, (x0 + 0.45, -0.22), "$B/M$,\nstrangeness", size=7, color=ff.MIDGREY, linespacing=1.1)

    caption(ax, "(a)  featured route: evolve a\ncolor-singlet pair, count species")


def main(out=None):
    # canvas = printed size (full textwidth), so every label prints at >= 7pt
    ff.setup(truetype=True, tight=False)
    W, H = ff.TEXTWIDTH_IN, 1.63
    fig = plt.figure(figsize=(W, H), dpi=300)
    # panel widths and gaps in inches: (a), (b), (c)
    x, widths, gap, bot = 0.03, (2.33, 2.30, 1.58), 0.13, 0.30
    axes = []
    for w in widths:
        axes.append(fig.add_axes([x / W, bot / H, w / W, (H - bot - 0.01) / H]))
        x += w + gap
    featured(axes[0])
    fragmentation(axes[1])
    lightcone(axes[2])
    labelcheck.check(fig)
    if out:
        fig.savefig(out)
        print(f"wrote {out}")
    else:
        ff.save(fig, "ch06_collider")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
