#!/usr/bin/env python3
"""Ch. 7 schematic: the model and the circuit.

(a) The model. A patch of the cubic lattice at two times: the comoving spacing b is fixed and the
physical spacing a(t) b grows. One site is opened into its register, the field-amplitude qubits of
the K-point grid and, at 2033, the four Wilson-fermion qubits (Eq. Nq_curved of the chapter). The
register drawn is the 2033 one, four field qubits for K = 16 (2028 has three, K = 8). The
inset is a(t) of the two instances from the model (estimates/ch07_curved_space.py): de Sitter for
the one step of 0.5/H_inf at 2028, and a = (1 + 1.5 H_inf t)^(2/3) over 10/H_inf at 2033.

(b) The circuit as blocks. Top row: in-vacuum preparation, the Trotter step with its repeat count,
the measurement and the classical Fourier transform to <n_k>. Bottom row: the 2033 step opened into
its blocks, D/2 [hop . F pi^2 F^-1 . hop] D/2 (shot_counts in the model: the diagonal block is
outermost and the hop is applied twice). The 2028 step has no fermion and no hop, and its pi^2
half-steps are outermost (B/2 D B/2).

Usage: fig_ch07_model_circuit.py [out.pdf]

With no argument the PDF goes to the figure directory of fnalfig (FNALFIG_DIR), as for every
script that build_figures.sh lists.
"""

import sys
from pathlib import Path

import numpy as np

import cartoon as ct
import fnalfig as ff
import matplotlib.pyplot as plt

FS = 7.0                    # every label, printed size
PHI, PSI = ff.BLUE, ff.ORANGE

# Model inputs drawn in the inset (estimates/ch07_curved_space.py: dt_Hinf_2028, T_phys_Hinf_2033)
T_2028, T_2033 = 0.5, 10.0


def panel_label(ax, s):
    ax.annotate(s, xy=(0.5, 0.008), xycoords=("axes fraction", "figure fraction"), ha="center",
                va="bottom", fontsize=7.4, color=ff.INK, annotation_clip=False)


def model(fig, ax):
    """Data units are inches."""
    # the lattice at t_in and later: same comoving spacing b, larger physical spacing
    P0 = ct.cube(ax, (0.12, 0.40), 0.26, nx=3, color=ff.GREY, lw=0.5, site_ms=1.6)
    P1 = ct.cube(ax, (0.90, 0.28), 0.46, nx=3, color=ff.GREY, lw=0.6, site_ms=2.2)
    ct.arrow(ax, (0.53, 0.56), (0.80, 0.56), color=ff.INK, lw=0.8, mut=6)
    ct.txt(ax, (0.665, 0.65), r"$t$", size=FS)

    for P, yb, lab, xl in ((P0, 0.335, r"$a(t_{\rm in})\,b$", 0.29), (P1, 0.215, r"$a(t)\,b$", None)):
        (x0, _), (x1, _) = P(0, 0, 0), P(1, 0, 0)
        ax.plot([x0, x0, x1, x1], [yb + 0.03, yb, yb, yb + 0.03], color=ff.INK, lw=0.6, zorder=4)
        ct.txt(ax, (xl or 0.5 * (x0 + x1), yb - 0.09), lab, size=FS)

    # one site opened into its register
    sx, sy = P1(2, 2, 2)
    ax.plot([sx], [sy], "o", ms=3.4, color=ff.INK, zorder=6)
    bx0, bx1, by0, bh = 0.62, 2.30, 0.97, 0.22
    for bx in (bx0 + 0.02, bx1 - 0.02):
        ax.plot([sx, bx], [sy, by0], color=ff.GREY, lw=0.5, ls=(0, (3, 2)), zorder=2)
    ct.box(ax, (bx0, by0), bx1 - bx0, bh, color=ff.INK, fc="white", lw=0.8, r=0.06, z=3)
    yq = by0 + bh / 2
    for xc, col in ((1.02, PHI), (1.90, PSI)):
        for i in range(4):
            ax.plot([xc + (i - 1.5) * 0.14], [yq], "o", ms=5.2, color=col, mec="white", mew=0.5,
                    zorder=5)
    ct.txt(ax, (1.02, 1.43), "field amplitude", size=FS, color=PHI)
    ct.txt(ax, (1.02, 1.30), r"on $K$ grid points", size=FS, color=PHI)
    ct.txt(ax, (1.90, 1.43), "Wilson fermion", size=FS, color=PSI)
    ct.txt(ax, (1.90, 1.30), "(2033)", size=FS, color=PSI)
    ct.txt(ax, (0.30, 1.08), "one site", size=FS, color=ff.MIDGREY)

    # inset: a(t) of the two instances
    p = ax.get_position()
    sx_, sy_ = p.width / (ax.get_xlim()[1] - ax.get_xlim()[0]), p.height / (ax.get_ylim()[1] - ax.get_ylim()[0])
    ix0, iy0, iw, ih = 1.92, 0.29, 0.70, 0.48
    ins = fig.add_axes([p.x0 + ix0 * sx_, p.y0 + iy0 * sy_, iw * sx_, ih * sy_])
    t = np.linspace(0, T_2033, 200)
    a33 = (1 + 1.5 * t) ** (2 / 3)
    ins.plot(t, a33, color=ff.GREEN, lw=1.1)
    t28 = np.linspace(0, T_2028, 20)
    ins.plot(t28, np.exp(t28), color=ff.INK, lw=1.1)
    ins.plot([T_2028], [np.exp(T_2028)], "o", ms=2.6, color=ff.INK)
    ins.set_xlim(-0.75, 10.6)
    ins.set_ylim(0.55, 7.2)
    ff.despine(ins)
    ins.set_xticks([0, 10])
    ins.set_yticks([])
    ins.tick_params(labelsize=FS, length=2.0, pad=1.5, top=False, right=False)
    ins.set_xlabel(r"$H_{\rm inf}t$", fontsize=FS, labelpad=-6.5)
    ins.set_ylabel(r"$a(t)$", fontsize=FS, labelpad=2)
    ins.text(1.3, 1.30, "2028", fontsize=FS, color=ff.INK, ha="left", va="center")
    ins.text(6.0, 6.0, "2033", fontsize=FS, color=ff.GREEN, ha="right", va="center")

    panel_label(ax, "(a)  the model: an expanding lattice of site registers")


def circuit(ax):
    """Data units are inches."""
    # top row: the shot
    yc, bh = 1.165, 0.31
    items = [  # x0, width, text, edge color, line style
        (0.03, 0.66, "in-vacuum\npreparation", ff.INK, "-"),
        (0.81, 0.70, "Trotter step", ff.INK, "-"),
        (1.63, 0.86, "measure in\n" r"$\phi$ or $\pi$ basis", ff.INK, "-"),
        (2.61, 0.52, "classical\nFT", ff.MIDGREY, (0, (3, 2))),
    ]
    for x0, w, s, col, ls in items:
        ct.box(ax, (x0, yc - bh / 2), w, bh, color=col, fc="#f2f8fd" if s == "Trotter step" else "white",
               lw=0.9, r=0.05, ls=ls)
        ct.txt(ax, (x0 + w / 2, yc), s, size=FS, color=col, linespacing=1.05)
    for xa, xb in ((0.69, 0.81), (1.51, 1.63), (2.49, 2.61), (3.13, 3.25)):
        ct.arrow(ax, (xa + 0.01, yc), (xb - 0.01, yc), color=ff.INK, lw=0.8, mut=5)
    ct.txt(ax, (3.38, yc), r"$\langle n_k\rangle$", size=7.6, color=ff.INK)
    ct.txt(ax, (1.16, 1.44), r"$2\times 10^{4}$ steps at 2033, one at 2028", size=FS, color=ff.MIDGREY)

    # bottom row: one step opened into its blocks, on the field and fermion registers
    ex0, ex1, ey0, ey1 = 0.03, 3.47, 0.06, 0.84
    ct.box(ax, (ex0, ey0), ex1 - ex0, ey1 - ey0, color=ff.LIGHTGREY, fc="#f2f8fd", lw=0.6, r=0.06, z=1)
    for xa, xb in ((0.81, ex0 + 0.03), (1.51, ex1 - 0.03)):
        ax.plot([xa, xb], [yc - bh / 2, ey1], color=ff.GREY, lw=0.5, ls=(0, (3, 2)), zorder=2)
    yphi, ypsi, h1 = 0.63, 0.29, 0.24
    ax.plot([0.24, 3.38], [yphi, yphi], color=PHI, lw=0.9, zorder=3)
    ax.plot([0.24, 3.38], [ypsi, ypsi], color=PSI, lw=0.9, zorder=3)
    ct.txt(ax, (0.14, yphi), r"$\phi$", size=7.6, color=PHI)
    ct.txt(ax, (0.14, ypsi), r"$\psi$", size=7.6, color=PSI)

    def gate(x0, w, wires, s, col):
        ylo = (ypsi if "psi" in wires else yphi) - h1 / 2
        yhi = (yphi if "phi" in wires else ypsi) + h1 / 2
        ct.box(ax, (x0, ylo), w, yhi - ylo, color=col, fc="white", lw=0.9, r=0.04, z=5)
        ct.txt(ax, (x0 + w / 2, (ylo + yhi) / 2), s, size=FS, color=col, linespacing=1.05)

    x = 0.32
    for w, wires, s, col in (
            (0.52, ("phi", "psi"), "diagonal\n" r"$\Delta t/2$", ff.INK),
            (0.36, ("psi",), "hop", PSI),
            (0.26, ("phi",), r"$F$", PHI),
            (0.36, ("phi",), r"$\pi^2$", PHI),
            (0.26, ("phi",), r"$F^{\dagger}$", PHI),
            (0.36, ("psi",), "hop", PSI),
            (0.52, ("phi", "psi"), "diagonal\n" r"$\Delta t/2$", ff.INK)):
        gate(x, w, wires, s, col)
        x += w + 0.063

    panel_label(ax, r"(b)  the circuit: one shot, and one Trotter step in blocks")


def main():
    # canvas = printed size (0.98 textwidth), so every label prints at its nominal size
    ff.setup(truetype=True, tight=False)
    W, H = 0.98 * ff.TEXTWIDTH_IN, 1.72
    fig = plt.figure(figsize=(W, H), dpi=300)
    bot, top = 0.19, 0.02
    hax = H - bot - top
    x, axes = 0.03, []
    for w in (2.70, 3.50):                       # panel widths in inches; data units are inches
        ax = fig.add_axes([x / W, bot / H, w / W, hax / H])
        ff.blank(ax)
        ax.set_aspect("auto")
        ax.set_xlim(0, w)
        ax.set_ylim(0, hax)
        axes.append(ax)
        x += w + 0.11
    model(fig, axes[0])
    circuit(axes[1])
    if len(sys.argv) > 1:
        out = Path(sys.argv[1])
        out.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(out)
        print(f"wrote {out}")
    else:
        ff.save(fig, "ch07_model_circuit")


if __name__ == "__main__":
    main()
