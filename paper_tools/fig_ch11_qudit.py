#!/usr/bin/env python3
"""Ch. 11 cartoon (Fig. 11.1): one 2T link on a cavity and on qubits, and the stack by objective.

(a) One 2T gauge link on the two registers the chapter compares. Left: a two-cell SRF cavity in
    cross-section with its transmon, and the Fock ladder of one of its modes, d = 32. The lowest
    24 levels are the elements of 2T, the top 8 are unused and flag leakage. The width of a level
    grows with n because T_1(n) = T_1(1)/n. The lens shows single-photon loss, which takes an
    occupied level to the level below, another group element. Right: the same link on five
    qubits, 32 bit strings of which 8 are not group elements.
(b) The stack above the cavity as layers, with a bracket for each of the three objectives.

Every number is from applications/app02_qudit_platform.tex: d = 32, |2T| = 24 with the top level
n = 23, 5 qubits per 2T link (Table 11.1), eps_q <= 1e-4, and the layers named in Objectives 1-3.

Usage: fig_ch11_qudit.py [OUT.pdf]
"""

import sys
from pathlib import Path

import numpy as np
from matplotlib.colors import to_rgb
from matplotlib.patches import Circle, Ellipse, Polygon, Rectangle

import cartoon as ct
import fnalfig as ff
import matplotlib.pyplot as plt

D = 32            # Fock levels of the target register
G = 24            # |2T|
QUBITS = 5        # ceil(log2 24), the qubit register of one 2T link
assert 2 ** QUBITS == D and D - G == 8

LOSS = ff.ORANGE
TINT_BLUE = "#e6f0f8"


def panel(fig, x, w, h, bottom=0.20):
    """Bare axes whose data units are inches, lower-left corner at (x, bottom) inches."""
    W, H = fig.get_size_inches()
    ax = fig.add_axes([x / W, bottom / H, w / W, h / H])
    ff.blank(ax)
    ax.set_aspect("auto")
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    return ax


def label(ax, w, s):
    ax.text(w / 2, -0.105, s, ha="center", va="center", fontsize=7.5, color=ff.INK, clip_on=False)


def cavity(ax, cx, y0, ncell=2, cell=0.60, r_eq=0.34, r_iris=0.10, pipe=0.24):
    """Elliptical multi-cell cavity in cross-section, axis vertical, with the stored field."""
    s, r = [0.0, pipe], [r_iris, r_iris]
    for k in range(ncell):
        t = np.linspace(0, 1, 80)[1:]
        s += list(pipe + (k + t) * cell)
        r += list(r_iris + (r_eq - r_iris) * np.sin(np.pi * t) ** 1.6)
    s.append(2 * pipe + ncell * cell)
    r.append(r_iris)
    s, r = np.array(s), np.array(r)
    pts = np.concatenate([np.c_[cx + r, y0 + s], np.c_[cx - r[::-1], y0 + s[::-1]]])
    ax.add_patch(Polygon(pts, closed=True, facecolor=TINT_BLUE, edgecolor=ff.BLUE, lw=1.5,
                         joinstyle="round", zorder=3))
    for y in (y0, y0 + s[-1]):                       # flanges
        ax.plot([cx - r_iris - 0.045, cx + r_iris + 0.045], [y, y], color=ff.BLUE, lw=2.4,
                solid_capstyle="butt", zorder=4)
    for k in range(ncell):                           # the stored field of the mode
        yc = y0 + pipe + (k + 0.5) * cell
        for f, a in ((1.0, 0.20), (0.62, 0.30), (0.30, 0.45)):
            ax.add_patch(Ellipse((cx, yc), 1.30 * r_eq * f, 0.66 * cell * f, facecolor=ff.SKY,
                                 edgecolor="none", alpha=a, zorder=4))
    return s[-1]


def transmon(ax, cx, y0, length):
    """The control transmon: a chip in the beam pipe with its junction at the tip."""
    ax.add_patch(Rectangle((cx - 0.024, y0), 0.048, length, facecolor="#e2e2e2",
                           edgecolor=ff.DARKGREY, lw=0.5, zorder=6))
    for dy in (0.05, 0.16):
        ax.add_patch(Rectangle((cx - 0.016, y0 + length - dy - 0.07), 0.032, 0.07,
                               facecolor=ff.INK, edgecolor="none", zorder=7))
    ax.plot([cx], [y0 + length - 0.045], marker="x", ms=2.6, mew=0.7, color=LOSS, zorder=8)


def encoding(ax, w):
    y0, dy = 0.14, 0.055

    def y(n):
        return y0 + n * dy

    # --- the cavity and its transmon
    cx, cav_y0 = 0.42, 0.16
    cavity(ax, cx, cav_y0)
    transmon(ax, cx, cav_y0 - 0.06, 0.36)
    ct.txt(ax, (cx, 2.02), "two-cell\nSRF cavity", size=7, color=ff.BLUE, linespacing=1.05)
    ct.txt(ax, (0.60, 0.32), "transmon", size=7, color=ff.INK, ha="left")

    y_iris = cav_y0 + 0.24 + 0.60
    ct.arrow(ax, (0.60, y_iris), (1.37, y_iris), color=ff.INK, lw=0.9)
    ct.txt(ax, (1.07, y_iris + 0.105), "one mode", size=7)

    # --- the Fock ladder of that mode: width of a level grows with n, T_1(n) = T_1(1)/n
    xl, xr = 1.42, 1.98
    for n in range(D):
        ax.plot([xl, xr], [y(n), y(n)], color=ff.BLUE if n < G else ff.LIGHTGREY,
                lw=0.45 + 0.055 * n, solid_capstyle="butt", zorder=5)
    for n, s in ((0, r"$n\!=\!0$"), (G - 1, f"${G - 1}$"), (D - 1, f"${D - 1}$")):
        ct.txt(ax, (xl - 0.045, y(n)), s, size=7, color=ff.BLUE if n < G else ff.MIDGREY, ha="right")
    ct.txt(ax, (0.5 * (xl + xr), 2.04), f"{D} Fock levels", size=7, color=ff.BLUE)

    xm = xr + 0.08
    ct.txt(ax, (xm, y(27.5)), f"{D - G} unused levels\nflag leakage", size=7, color=ff.MIDGREY,
           ha="left", linespacing=1.1)
    ct.txt(ax, (xm, y(1.2)), f"{G} elements of $2T$", size=7, color=ff.BLUE, ha="left")

    # --- the lens: single-photon loss takes |n> to |n-1>, another element
    lx, ly, lr = 2.50, y(15.5) - 0.01, 0.34
    ax.add_patch(Circle((lx, ly), lr, facecolor="#fbfdff", edgecolor=ff.DARKGREY, lw=0.8, zorder=3))
    bx0, bx1, by0, by1 = xr - 0.17, xr + 0.025, y(15) - 0.024, y(16) + 0.026
    ax.add_patch(Rectangle((bx0, by0), bx1 - bx0, by1 - by0, facecolor="none",
                           edgecolor=ff.DARKGREY, lw=0.5, zorder=6))
    for (px, py), ang in (((bx1, by1), 132), ((bx1, by0), 228)):
        qx, qy = lx + lr * np.cos(np.radians(ang)), ly + lr * np.sin(np.radians(ang))
        ax.plot([px, qx], [py, qy], color=ff.DARKGREY, lw=0.5, zorder=2)
    up, lo = ly + 0.115, ly - 0.115
    for yy in (up, lo):
        ax.plot([lx - 0.04, lx + 0.26], [yy, yy], color=ff.BLUE, lw=1.6, solid_capstyle="butt", zorder=5)
    ct.txt(ax, (lx - 0.07, up), r"$n$", size=7, color=ff.BLUE, ha="right")
    ct.txt(ax, (lx - 0.07, lo), r"$n{-}1$", size=7, color=ff.BLUE, ha="right")
    ax.add_patch(Circle((lx + 0.03, up), 0.034, facecolor="white", edgecolor=LOSS, lw=0.8,
                        ls=(0, (1.5, 1.2)), zorder=7))
    ax.add_patch(Circle((lx + 0.03, lo), 0.034, facecolor=LOSS, edgecolor="white", lw=0.4, zorder=7))
    ct.arrow(ax, (lx + 0.03, up - 0.045), (lx + 0.03, lo + 0.045), color=LOSS, lw=0.9, mut=5, z=6)
    ct.wavy(ax, (lx + 0.09, ly), (lx + 0.235, ly), n=3, amp=0.028, color=LOSS, lw=0.9, z=6)
    ct.arrow(ax, (lx + 0.235, ly), (lx + 0.295, ly), color=LOSS, lw=0.9, mut=5, z=6)
    ct.txt(ax, (lx, ly + lr + 0.10), r"$T_1(n)\simeq T_1(1)/n$", size=7, color=LOSS)
    ct.txt(ax, (lx + 0.03, ly - lr - 0.135), "photon loss lands\non another element", size=7, color=LOSS,
           linespacing=1.1)

    # --- the same link on five qubits: 32 bit strings, 8 of them not group elements
    bx, cw, ch, pitch = 3.08, 0.062, 0.040, 0.078
    for n in range(D):
        col = ff.BLUE if n < G else ff.LIGHTGREY
        for b in range(QUBITS):
            on = (n >> (QUBITS - 1 - b)) & 1
            ax.add_patch(Rectangle((bx + b * pitch, y(n) - ch / 2), cw, ch,
                                   facecolor=col if on else "white", edgecolor=col, lw=0.45, zorder=5))
    ax.add_patch(Rectangle((bx, y(G) - ch / 2), (QUBITS - 1) * pitch + cw, (D - G - 1) * dy + ch,
                           facecolor="none", edgecolor=ff.DARKGREY, lw=0, hatch="////////", zorder=6))
    for b in range(QUBITS):
        ax.add_patch(Circle((bx + b * pitch + cw / 2, y(D - 1) + 0.085), 0.026, facecolor="white",
                            edgecolor=ff.INK, lw=0.7, zorder=5))
    bmid = bx + (QUBITS * pitch - (pitch - cw)) / 2
    ct.txt(ax, (bmid, 2.04), f"{QUBITS} qubits, {D} bit strings", size=7, color=ff.INK)
    xq = bx + QUBITS * pitch + 0.05
    ct.txt(ax, (xq, y(27.5)), f"{D - G} are not\ngroup\nelements", size=7, color=ff.MIDGREY,
           ha="left", linespacing=1.1)

    label(ax, w, r"(a)  one $2T$ link on a cavity mode and on five qubits")


def sheet(ax, x0, yb, w, skew, h, t, color, text, dashed=False, tint=0.16):
    """One layer of the stack: a slab seen from above its front edge."""
    rgb = np.array(to_rgb(color))
    top = [(x0, yb), (x0 + w, yb), (x0 + w + skew, yb + h), (x0 + skew, yb + h)]
    front = [(x0, yb - t), (x0 + w, yb - t), (x0 + w, yb), (x0, yb)]
    side = [(x0 + w, yb - t), (x0 + w + skew, yb + h - t), (x0 + w + skew, yb + h), (x0 + w, yb)]
    for pts, a in ((top, tint), (front, 0.55), (side, 0.38)):
        fc = "white" if dashed else tuple(1 - a * (1 - rgb))
        ax.add_patch(Polygon(pts, closed=True, facecolor=fc, edgecolor="none", zorder=4))
    # each edge once, so that the dashes of the planned layer do not double up
    outline = [front[0], front[1], side[1], side[2], top[3], front[3], front[0]]
    inner = [[front[3], front[2]], [front[2], front[1]], [front[2], side[2]]]
    kw = dict(color=color, lw=0.7, zorder=5, solid_joinstyle="round",
              linestyle=(0, (3, 2)) if dashed else "-")
    ax.plot(*zip(*outline), **kw)
    for seg in inner:
        ax.plot(*zip(*seg), **kw)
    ct.txt(ax, (x0 + (w + skew) / 2, yb + h / 2 - 0.004), text, size=7,
           color=ff.DARKGREY if dashed else ff.INK)


def bracket(ax, x, ya, yb, color, side=1, tick=0.04, lw=0.9, ls="-"):
    ax.plot([x - side * tick, x, x, x - side * tick], [ya, ya, yb, yb], color=color, lw=lw,
            linestyle=ls, solid_joinstyle="miter", zorder=5)


def stack(ax, w):
    x0, sw, skew, h, t, pitch, base = 0.27, 1.12, 0.16, 0.165, 0.042, 0.272, 0.10
    OBJ1, OBJ2, OBJ3, SPEC = ff.BLUE, ff.GREEN, ff.DARKGREY, ff.GREY
    layers = [
        (r"SRF qudits, $\epsilon_q\!\leq\!10^{-4}$", OBJ1, False),
        ("calibration", OBJ2, False),
        ("FT architecture", OBJ3, True),
        ("compiler", OBJ2, False),
        ("simulators", OBJ2, False),
        ("middleware", OBJ2, False),
        ("physics specification", SPEC, False),
    ]
    yb = [base + k * pitch for k in range(len(layers))]
    for k, (text, col, dashed) in enumerate(layers):
        sheet(ax, x0, yb[k], sw, skew, h, t, col, text, dashed=dashed,
              tint=0.10 if col == SPEC else 0.16)

    # Objectives 1 and 3 on the right, Objective 2 on the left around the dashed layer
    xr = x0 + sw + skew + 0.07
    for k, col, s in ((0, OBJ1, "Objective 1"), (2, OBJ3, "Objective 3")):
        bracket(ax, xr, yb[k] - t, yb[k] + h, col)
        ct.txt(ax, (xr + 0.05, yb[k] + (h - t) / 2), s, size=7, color=col, ha="left")
    xl = x0 - 0.07
    bracket(ax, xl, yb[1] - t, yb[1] + h, OBJ2, side=-1)
    bracket(ax, xl, yb[3] - t, yb[5] + h, OBJ2, side=-1)
    ax.plot([xl, xl], [yb[1] + h, yb[3] - t], color=OBJ2, lw=0.9, ls=(0, (1, 1.6)), zorder=5)
    ct.txt(ax, (xl - 0.09, 0.5 * (yb[3] - t + yb[5] + h)), "Objective 2", size=7, color=OBJ2,
           rotation=90)

    label(ax, w, "(b)  the stack and its three objectives")


def main(out=None):
    ff.setup(truetype=True, tight=False)   # canvas = printed size (0.98 textwidth)
    plt.rcParams["hatch.linewidth"] = 0.3
    W, H = 0.98 * ff.TEXTWIDTH_IN, 2.35      # the size of the present Fig. 11.1
    fig = plt.figure(figsize=(W, H), dpi=300)
    wa, wb, gap, x = 4.00, 2.25, 0.07, 0.025
    encoding(panel(fig, x, wa, H - 0.22), wa)
    stack(panel(fig, x + wa + gap, wb, H - 0.22), wb)
    if out is None:
        ff.save(fig, "ch11_qudit")
        return
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out)
    print(f"wrote {out}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
