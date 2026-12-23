#!/usr/bin/env python3
"""Rebuild of the overview qubit-budget figure, in house style.

Contours of constant logical-qubit count in the (sites per dimension, qubits
per link) plane, for 2D and 3D lattices. Where a group's qubits-per-link line
crosses a contour is the largest lattice that fits that budget. Rebuilt from
the previous Figures/lattice_qubits.png, which had no source script and counted
qubits per site.

A lattice of N^D sites has D N^D links, so n_lq = D * q_link * N^D, and at fixed
n_lq the contour is q_link = n_lq / (D N^D).

The per-link register widths are read from estimates/groups.py (the compiled
registers the chapter models use): Z2 and Z3 for themselves, SU(2) through its
discrete subgroups 2T and 2O, SU(3) through Sigma(36x3), Sigma(72x3) and
Sigma(216x3).
"""

import numpy as np

import cartoon as ct
import fnalfig as ff
import matplotlib.pyplot as plt
from estimates.groups import GROUPS

# target theory -> the digitizations of it the report uses, as (label, key in estimates.groups.GROUPS).
# The qubits per link of each is GROUPS[key].link_qubits; nothing is hand-set here.
THEORIES = [
    (r"$\mathbb{Z}_2$", [(r"$\mathbb{Z}_2$", "Z2")]),
    (r"$\mathbb{Z}_3$", [(r"$\mathbb{Z}_3$", "Z3")]),
    ("SU(2)", [("2T", "2T"), ("2O", "2O")]),
    ("SU(3)", [(r"$\Sigma(36{\times}3)$", "S36x3"), (r"$\Sigma(72{\times}3)$", "S72x3"),
               (r"$\Sigma(216{\times}3)$", "S216x3")]),
]
ARROW_GROUP = "S36x3"   # the "x10 logical qubits" arrow runs along this group's line
# Sigma(36x3) and Sigma(72x3) are one qubit apart, about 8pt on this axis: their 7pt
# labels are eased apart by this many points so they do not touch.
LABEL_DY = {"S36x3": -1.2, "S72x3": 0.6}

NMIN, NMAX = 2.0, 10.0
QMIN, QMAX = 1.0, 20.0
X_GROUP = 10.15         # group labels, just right of the frame (data x)
X_BRACKET = 11.42       # bracket tying a theory's subgroups together
X_THEORY = 11.56        # theory label right of the bracket


def q_link(nlq, D, N):
    """Qubits per link that n_lq logical qubits allow on N^D sites (D N^D links)."""
    return nlq / (D * N ** D)


def n_max(nlq, D, q):
    """Largest linear extent N with D q N^D <= n_lq."""
    return (nlq / (D * q)) ** (1.0 / D)


def main():
    # Canvas = printed size (0.78 textwidth), so font sizes print as set (>= 7pt).
    ff.setup(truetype=True, tight=False)
    fig, ax = plt.subplots(figsize=(ff.TEXTWIDTH_IN * 0.78, 3.25), dpi=300)

    N = np.linspace(NMIN, NMAX, 400)

    # logical-qubit contours: solid 2D, dashed 3D
    for nlq, alpha in ((1e2, 1.0), (1e3, 0.45)):
        ax.plot(N, q_link(nlq, 2, N), color=ff.BLUE, lw=1.5, alpha=alpha, zorder=4)
        ax.plot(N, q_link(nlq, 3, N), color=ff.ORANGE, lw=1.5, alpha=alpha,
                ls=(0, (4, 2)), zorder=4)

    # the region n_lq = 10^2 opens, in 2D
    edge = q_link(1e2, 2, N)
    ax.fill_between(N, QMIN, np.minimum(edge, QMAX), where=edge >= QMIN,
                    color=ff.BLUE, alpha=0.07, lw=0, zorder=1)

    # qubits-per-link lines, one per group, and the largest lattice each admits
    for theory, groups in THEORIES:
        qs = [GROUPS[key].link_qubits for _, key in groups]
        for (lab, key), q in zip(groups, qs):
            ax.plot([NMIN, NMAX], [q, q], color=ff.MIDGREY, lw=0.6, ls=":", zorder=3)
            ax.annotate(lab, xy=(X_GROUP, q), xytext=(0, LABEL_DY.get(key, 0.0)),
                        textcoords="offset points", fontsize=7, color=ff.INK,
                        ha="left", va="center", annotation_clip=False, zorder=7)
            for nlq, D, mcol in ((1e2, 2, ff.BLUE), (1e2, 3, ff.ORANGE)):
                n = n_max(nlq, D, q)
                if NMIN <= n <= NMAX:
                    ax.plot([n], [q], "o", ms=4.0, color=mcol, mec="white", mew=0.5,
                            zorder=6)
        if len(groups) > 1:
            # one target theory, several discrete subgroups: a band over their
            # widths, and a bracket in the margin carrying the theory's name
            lo, hi = min(qs), max(qs)
            ax.axhspan(lo, hi, color=ff.MIDGREY, alpha=0.09, lw=0, zorder=0.5)
            tick = X_BRACKET - 0.10
            ax.plot([tick, X_BRACKET, X_BRACKET, tick], [lo, lo, hi, hi],
                    color=ff.MIDGREY, lw=0.6, clip_on=False, zorder=3,
                    solid_joinstyle="miter")
            ct.txt(ax, (X_THEORY, np.sqrt(lo * hi)), theory, size=7, color=ff.INK,
                   ha="left")

    ax.set_xscale("linear")
    ax.set_yscale("log")
    ax.set_xlim(NMIN, NMAX)
    ax.set_ylim(QMIN, QMAX)
    ax.set_xlabel("sites per dimension $N$")
    ax.set_ylabel("qubits per link")
    ax.set_yticks([1, 2, 5, 10, 20])
    ax.set_yticklabels(["1", "2", "5", "10", "20"])
    ax.minorticks_off()

    # Curve labels tangent to the contours, house style: no boxed legend.
    fig.tight_layout(pad=0.2)
    fig.canvas.draw()
    ff.label_along(ax, 4.2, lambda n: q_link(1e2, 2, n), r"$n_{lq}=10^{2}$, 2D",
                   ff.BLUE, side=1, pad=6)
    ff.label_along(ax, 5.9, lambda n: q_link(1e3, 2, n), r"$10^{3}$, 2D",
                   ff.BLUE, side=1, pad=6)
    ff.label_along(ax, 2.28, lambda n: q_link(1e2, 3, n), r"$10^{2}$, 3D",
                   ff.ORANGE, side=1, pad=6)
    ff.label_along(ax, 4.6, lambda n: q_link(1e3, 3, n), r"$10^{3}$, 3D",
                   ff.ORANGE, side=1, pad=6)

    ct.txt(ax, (4.7, 1.28), "opens by 2028 (2D)", size=7, color=ff.BLUE)

    # what another decade of logical qubits buys, at fixed qubits per link
    q_arrow = GROUPS[ARROW_GROUP].link_qubits
    ax.annotate("", xy=(n_max(1e3, 2, q_arrow), q_arrow),
                xytext=(n_max(1e2, 2, q_arrow) + 0.16, q_arrow),
                arrowprops=dict(arrowstyle="-|>", color=ff.DARKGREY, lw=0.9,
                                mutation_scale=7), zorder=7)
    ct.txt(ax, (5.4, 6.93), r"$\times 10$ logical qubits", size=7,
           color=ff.DARKGREY)

    ff.save(fig, "qubit_budget")


if __name__ == "__main__":
    main()
