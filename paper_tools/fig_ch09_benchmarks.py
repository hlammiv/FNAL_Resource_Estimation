#!/usr/bin/env python3
"""Ch. 9: what the two instances measure (card MD1229-13, 2026-12-29; replaces the three-panel overview cartoon).

(a) 2028 benchmark. The 4 x 16 Wilson slab, a ring of 16 sites with 4 open rows. The ring links of rows 0 and 1
    carry the phase exp(i q theta / L), ramped to one flux quantum, and rows 2 and 3 carry identity links. The
    bars are the emulated change of every row occupation at 20 sweeps for this circuit, for the field on all four
    rows (the domain-wall control) and for a trivial bulk, M = -1. Read from
    applications/ch09_chiral_gauge/inflow_2028/v8.out (the values the model holds as INFLOW_EMULATION).
(b) 2033 target. The 48 x 4 ladder (12 of its 48 columns drawn): edge A with its left-movers of charge 3, 4 and
    right-movers of charge 5, 0, edge B with the mirrors and the six-fermion terms, one link per column shared by
    all rows. E_w is kicked by two units. The two curves are the EXPECTED <E_w(t)> = 2 cos(omega t) of
    Eq. (Rcount) at e^2 = 0.0025 for R = 50 and R = 100, with omega, the kick and the evolution time read from
    applications/ch09_chiral_gauge/ladder_2033/shots_omega.out. No emulation of the 48 x 4 ladder with the
    six-fermion terms exists, and no E_w(t) trace is stored for any size, so nothing in this panel is data.

Nothing is computed here but the two cosines.
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
sys.path.insert(0, str(REPO / "paper_tools"))

import numpy as np

import cartoon as ct
import fnalfig as ff
import labelcheck
import matplotlib.pyplot as plt

STUDY = REPO / "applications/ch09_chiral_gauge"
ARM, CONTROL, TRIVIAL, GAUGE = ff.BLUE, ff.ORANGE, ff.GREY, ff.GREEN
ROW_LIM = (3.62, -0.80)        # row 0 (the wall, edge A) on top


def _vec(text, key):
    m = re.search(re.escape(key) + r"\s*\[([^\]]*)\]", text)
    if not m:
        raise ValueError(f"{key!r} not in v8.out")
    return np.array([float(x) for x in m.group(1).split()])


def inflow_rows():
    """Row changes at 20 sweeps: the benchmark circuit, the domain-wall control, the trivial bulk."""
    t = (STUDY / "inflow_2028/v8.out").read_text()
    return (_vec(t, "n=20 4x16 signal circuit:"), _vec(t, "n=20 DW circuit:"), _vec(t, "n=20 trivial:"))


def ladder_signal():
    """omega at 48 x 4 for R = 50 and R = 100, the kick and the evolution time, as shots_omega.out prints them."""
    t = (STUDY / "ladder_2033/shots_omega.out").read_text()
    w = {int(R): float(om) for R, om in re.findall(r"48 x 4, R = (\d+), cosine\s+([\d.]+)", t)}
    head = re.search(r"kick = ([\d.]+), evolution time ([\d.]+) / t1", t)
    return w[50], w[100], float(head.group(1)), float(head.group(2))


def slab(ax):
    ff.blank(ax)
    ax.set_aspect("auto")
    L = 16
    ax.set_xlim(-1.1, L + 0.1)
    ax.set_ylim(*ROW_LIM)
    xs = np.arange(L)
    for x in xs:                                   # open direction
        ax.plot([x, x], [0, 3], color=ff.PALEGREY, lw=0.4, zorder=1)
    for s in range(4):
        on = s < 2                                 # rows that carry the phase
        col, lw = (ARM, 1.4) if on else (ff.GREY, 0.5)
        ax.plot([0, L - 1], [s, s], color=col, lw=lw, zorder=2)
        for end, d in ((0, -1), (L - 1, 1)):       # the ring closes
            ax.plot([end, end + 0.85 * d], [s, s], color=col, lw=lw * 0.8, ls=(0, (1.2, 1.2)), zorder=2)
        ax.plot(xs, np.full(L, s), "o", ms=2.6 if s in (0, 3) else 1.9,
                color=ARM if on else ff.MIDGREY, zorder=3)
    for x in (3.5, 7.5, 11.5):                     # the Hall response: charge leaves the wall, lands where the field ends
        ct.arrow(ax, (x, 0.16), (x, 1.5), color=ff.INK, lw=0.9, mut=6, z=5)
    ax.annotate(r"phase $e^{iq\theta/L}$,  $q\theta\!:0\to 2\pi$", xy=(7.5, ROW_LIM[1] + 0.12),
                ha="center", va="bottom", fontsize=7, color=ARM, annotation_clip=False)
    ax.annotate("ring of 16 sites", xy=(7.5, ROW_LIM[0] + 0.12), ha="center", va="top", fontsize=7,
                color=ff.MIDGREY, annotation_clip=False)


def row_changes(ax, sig, dw, tr):
    ax.set_ylim(*ROW_LIM)
    ax.set_xlim(-2.22, 1.52)
    h = 0.24
    for k, (v, col) in enumerate(((sig, ARM), (dw, CONTROL), (tr, TRIVIAL))):
        ax.barh(np.arange(4) + (k - 1) * h, v, height=h * 0.92, color=col, edgecolor=col, lw=0.5, zorder=3)
    ax.axvline(0, color=ff.INK, lw=0.6, zorder=4)
    ax.set_yticks(range(4))
    ax.set_yticklabels(["wall\nrow 0", "row 1", "row 2", "far wall\nrow 3"], fontsize=7, linespacing=0.95)
    ax.tick_params(axis="y", length=0, pad=3)
    ax.set_xticks([-1, 0, 1])
    ax.set_xticklabels([r"$-1$", r"$0$", r"$1$"], fontsize=7)
    ax.tick_params(axis="x", right=False, pad=2)
    ax.set_xlabel("emulated row change", fontsize=7, labelpad=1.5)
    # the numbers the chapter quotes
    ax.text(0.07, -h, rf"${sig[0]:.2f}$".replace("-", "{-}"), color=ARM, fontsize=7, ha="left", va="center")
    ax.plot([0.58, 0.66, 0.66, 0.58], [1 - h, 1 - h, 2 - h, 2 - h], color=ARM, lw=0.6, zorder=3)
    ax.text(0.71, 1.5 - h, rf"${sig[1] + sig[2]:+.2f}$", color=ARM, fontsize=7, ha="left", va="center")
    ax.text(-0.07, 3.0, rf"${dw[3]:+.2f}$", color=CONTROL, fontsize=7, ha="right", va="center")
    ax.text(0.07, 0.30, rf"${tr[0]:.3f}$".replace("-", "{-}"), color=ff.MIDGREY, fontsize=7, ha="left", va="center")
    # the three circuits, named where no bar is
    for y, s, col in ((0.98, "field on rows 0, 1", ARM), (1.50, "field on all rows", CONTROL),
                      (2.02, "trivial bulk", ff.MIDGREY)):
        ax.text(-2.13, y, s, color=col, fontsize=7, ha="left", va="center")


def ladder(ax):
    ff.blank(ax)
    ax.set_aspect("auto")
    n = 12                                         # columns drawn, of 48
    ax.set_xlim(-1.9, n)
    ax.set_ylim(*ROW_LIM)
    xs = np.arange(n)
    for x in range(n - 1):                         # one link per column, shared by all rows
        band = ax.fill_between([x + 0.30, x + 0.70], -0.30, 3.30, color=GAUGE, alpha=0.20, lw=0, zorder=0)
        band.set_gid(labelcheck.UNDER)
        for y in range(3):                         # the diagonal hops
            ax.plot([x, x + 1], [y, y + 1], color=ff.PALEGREY, lw=0.35, zorder=1)
            ax.plot([x, x + 1], [y + 1, y], color=ff.PALEGREY, lw=0.35, zorder=1)
    for x in xs:
        ax.plot([x, x], [0, 3], color=ff.GREY, lw=0.45, zorder=1)
    for y, col, lw in ((0, ARM, 1.4), (1, ff.GREY, 0.5), (2, ff.GREY, 0.5), (3, CONTROL, 0.9)):
        ax.plot([0, n - 1], [y, y], color=col, lw=lw, zorder=2)
        for end, d in ((0, -1), (n - 1, 1)):
            ax.plot([end, end + 0.8 * d], [y, y], color=col, lw=lw * 0.8, ls=(0, (1.2, 1.2)), zorder=2)
        ax.plot(xs, np.full(n, y), "o", ms=2.6 if y in (0, 3) else 1.9,
                color=col if y in (0, 3) else ff.MIDGREY, zorder=3)
    for x in range(0, n - 1, 2):                   # six-fermion terms on edge B
        ct.wavy(ax, (x + 0.12, 3.27), (x + 1.88, 3.27), n=3, amp=0.09, color=CONTROL, lw=0.7, z=4)
    # the movers of edge A
    ax.text(2.6, -0.50, r"$\leftarrow$ 3, 4", color=ARM, fontsize=7, ha="center", va="center")
    ax.text(8.4, -0.50, r"5, 0 $\rightarrow$", color=ARM, fontsize=7, ha="center", va="center")
    ax.annotate(r"kick: $E_w\to E_w+2$", xy=(5.5, ROW_LIM[1] - 0.10), ha="center",
                va="bottom", fontsize=7, color=GAUGE, annotation_clip=False)
    ax.annotate(r"mirrors, gapped by $g$", xy=(5.5, ROW_LIM[0] + 0.12), ha="center", va="top", fontsize=7,
                color=CONTROL, annotation_clip=False)
    ax.text(-1.15, 0, "A", color=ARM, fontsize=7, ha="right", va="center")
    ax.text(-1.15, 3, "B", color=CONTROL, fontsize=7, ha="right", va="center")


def field(ax, w50, w100, kick, T):
    t = np.linspace(0, T, 600)
    ax.axhline(0, color=ff.PALEGREY, lw=0.5, zorder=1)
    ax.plot(t, kick * np.cos(w100 * t), color=CONTROL, lw=1.0, ls=(0, (4, 1.6)), zorder=3)
    ax.plot(t, kick * np.cos(w50 * t), color=ARM, lw=1.3, zorder=4)
    ax.set_xlim(0, T)
    ax.set_ylim(-1.9 * kick, 1.9 * kick)
    ax.set_yticks([-kick, 0, kick])
    ax.set_yticklabels([rf"${-kick:.0f}$".replace("-", "{-}"), r"$0$", rf"${kick:.0f}$"], fontsize=7)
    ax.set_xticks([0, 20, 40])
    ax.set_xticklabels([r"$0$", r"$20$", r"$40$"], fontsize=7)
    ax.tick_params(axis="both", pad=2)
    ax.set_xlabel(r"time after the kick $(1/t_1)$", fontsize=7, labelpad=1.5)
    ax.set_ylabel(r"expected $\langle E_w\rangle$", fontsize=7, labelpad=1)
    ax.text(0.5 * T, 1.52 * kick, r"$R=50$, edge A alone", color=ARM, fontsize=7, ha="center", va="center")
    ax.text(0.5 * T, -1.52 * kick, r"$R=100$, with mirrors", color=CONTROL, fontsize=7, ha="center",
            va="center")


def main():
    ff.setup(truetype=True, tight=False)           # canvas = printed size (0.98 textwidth), as fig_ch09_chiral.py
    W, H = 0.98 * ff.TEXTWIDTH_IN, 1.6             # the height of the figure it replaces
    fig = plt.figure(figsize=(W, H), dpi=300)
    y0, y1 = 0.285, 0.895
    a1 = fig.add_axes([0.006, y0, 0.190, y1 - y0])
    a2 = fig.add_axes([0.270, y0, 0.242, y1 - y0])
    b1 = fig.add_axes([0.532, y0, 0.212, y1 - y0])
    b2 = fig.add_axes([0.808, y0, 0.184, y1 - y0])
    sig, dw, tr = inflow_rows()
    slab(a1)
    row_changes(a2, sig, dw, tr)
    ladder(b1)
    field(b2, *ladder_signal())
    for x, s in ((0.258, r"(a)  2028: flux through the $4\times 16$ slab"),
                 (0.762, r"(b)  2033: kick on the gauged $48\times 4$ ladder")):
        fig.text(x, 0.012, s, ha="center", va="bottom", fontsize=7.5, color=ff.INK)
    labelcheck.check(fig)                          # fails on any label that overlaps a line, a shape or a label
    ff.save(fig, "ch09_benchmarks")
    print("row changes:", sig, dw, tr)
    print("omega, kick, time:", ladder_signal())


if __name__ == "__main__":
    main()
