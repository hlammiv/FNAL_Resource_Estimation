#!/usr/bin/env python3
"""Ch. 6: the lattices of the three 2033 observables (card MD1223-56-F, second draft: less text, more drawing).

(a) Species counting on the periodic 4 x 8 lattice, drawn as a sheet at two times. Below, the source: a quark and an
    antiquark joined by one flux link. Above, one possible record: two mesons (quark and antiquark on one flux link)
    and a baryon pair (three quarks or antiquarks on one site). Between them the flux string stretches and breaks.
    The quark content balances: one s-sbar and three light pairs are made, so baryon number and strangeness are zero.
    The labels M and B hold at strong coupling only, which the LaTeX caption says.
(b) Static dipole: a color-singlet pair fixed one link apart on 3^3, in a thermal medium (glow and lit plaquettes).
(c) Light-like dipole: the pair on 3 x 3 x 5, moving along the long axis. It started at site 1 and is drawn at site 3.
    The wave fronts it sent backward from site 1 have left through the periodic boundary and come in at the far side
    (the same arcs about the periodic image of site 1), just before they meet the pair.

Color code: blue light quarks, green strange quarks, orange flux, yellow medium and its wake. A filled dot is a quark,
an open dot an antiquark. The brightness of the lit plaquettes is random (fixed seed) and stands for no data. The
lattice sizes are read from the Ch. 6 model (estimates/ch06_collider.py). Each panel is drawn in inches.

    python fig_ch06_lattice_observables.py [out.pdf]

Without an argument the figure goes to the Figures/ folder through fnalfig.save.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import to_rgb
from matplotlib.patches import Circle, Polygon

import cartoon as ct
import estimates
import fnalfig as ff
import labelcheck

LIGHT, STRANGE, FLUX, MEDIUM = ff.BLUE, ff.GREEN, ff.ORANGE, ff.YELLOW
W, H, BOT = ff.TEXTWIDTH_IN, 1.62, 0.17        # canvas and the strip of the panel captions (in)


def numbers():
    """Lattice sizes of the three 2033 instances, from the chapter model."""
    a = estimates.load(6).Assumptions()
    n = {"Lperp": int(a.L_perp.value), "Lpar": int(a.L_par_priced.value),
         "static": tuple(a.static_dims.value), "light": tuple(a.lightlike_dims.value)}
    # what the drawing assumes: a cube, a long third axis, eight sites for the four hadrons of panel (a)
    assert len(set(n["static"])) == 1 and n["light"] == (3, 3, 5) and n["Lpar"] == 8
    return n


def mix(color, t, other="#ffffff"):
    """color blended with a fraction t of another."""
    return tuple((1 - t) * np.array(to_rgb(color)) + t * np.array(to_rgb(other)))


def quark(ax, xy, color=LIGHT, anti=False, r=0.036, z=12):
    """Filled ball for a quark, open one for an antiquark."""
    ax.add_patch(Circle(xy, r, facecolor="white" if anti else color, edgecolor=color if anti else "white",
                        lw=1.1 if anti else 0.5, zorder=z))
    if not anti:
        ax.add_patch(Circle((xy[0] - 0.32 * r, xy[1] + 0.34 * r), 0.26 * r, facecolor="white", alpha=0.75, lw=0,
                            zorder=z + 0.1))


def flux(ax, p0, p1, alpha=1.0, z=10):
    """A flux link as a glowing tube."""
    for lw, al in ((7.5, 0.13), (5.0, 0.22), (2.6, 1.0)):
        ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=FLUX, lw=lw, alpha=al * alpha, zorder=z,
                solid_capstyle="round")
    ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=mix(FLUX, 0.6), lw=0.7, alpha=alpha, zorder=z + 0.1)


def glow(ax, xy, rx, ry, color, peak, z=0, power=1.0):
    """Soft elliptical glow that falls to zero at its rim."""
    u = np.linspace(-1, 1, 161)
    rr = np.hypot(*np.meshgrid(u, u))
    img = np.zeros(rr.shape + (4,))
    img[..., :3] = to_rgb(color)
    img[..., 3] = peak * np.clip(np.cos(0.5 * np.pi * np.clip(rr, 0, 1)), 0, 1) ** (2 * power)
    ax.imshow(img, extent=(xy[0] - rx, xy[0] + rx, xy[1] - ry, xy[1] + ry), origin="lower", zorder=z,
              interpolation="bilinear", aspect="auto")


def canvas(ax, w, h):
    ff.blank(ax)
    ax.set_autoscale_on(False)
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)


def caption(ax, s):
    ax.annotate(s, xy=(0.5, 0.032), xycoords=("axes fraction", "figure fraction"), ha="center", va="baseline",
                fontsize=7, color=ff.INK, annotation_clip=False)


def stub(ax, p, q, color, lw=0.5, z=2):
    """Short dashed link that leaves the drawing through the periodic boundary."""
    ax.plot([p[0], q[0]], [p[1], q[1]], color=color, lw=lw, ls=(0, (1.5, 1.3)), zorder=z)


# --- panel (a) -----------------------------------------------------------------------------------------------------

def sheet(ax, x0, y0, nx, ny, d, skew, z):
    """The nx x ny periodic lattice seen as a sheet, darker toward the reader. Returns site -> page."""
    P = lambda l, k: (x0 + l * d + k * skew[0], y0 + k * skew[1])
    s = 0.36
    ax.add_patch(Polygon([P(-s, -s), P(nx - 1 + s, -s), P(nx - 1 + s, ny - 1 + s), P(-s, ny - 1 + s)],
                         facecolor=ff.SKY, alpha=0.13, lw=0, zorder=z, gid=labelcheck.UNDER))
    tone = lambda k: mix(ff.DARKGREY, 0.16 + 0.42 * k / (ny - 1))
    for k in range(ny - 1, -1, -1):
        c = tone(k)
        ax.plot(*zip(P(0, k), P(nx - 1, k)), color=c, lw=0.75 - 0.08 * k, zorder=z + 0.1)
        stub(ax, P(-s, k), P(0, k), c, z=z + 0.1)
        stub(ax, P(nx - 1, k), P(nx - 1 + s, k), c, z=z + 0.1)
        for l in range(nx):
            if k < ny - 1:
                ax.plot(*zip(P(l, k), P(l, k + 1)), color=c, lw=0.65 - 0.08 * k, zorder=z + 0.1)
            if k in (0, ny - 1):
                stub(ax, P(l, k), P(l, k - s if k == 0 else k + s), c, z=z + 0.1)
        ax.plot(*zip(*[P(l, k) for l in range(nx)]), "o", ms=2.5 - 0.25 * k, color=c, mew=0, zorder=z + 0.2)
    return P


def baryon(ax, xy, colors, anti):
    glow(ax, xy, 0.15, 0.15, FLUX, 0.55, z=9)
    for (dx, dy), c in zip(((0, 0.038), (-0.036, -0.026), (0.036, -0.026)), colors):
        quark(ax, (xy[0] + dx, xy[1] + dy), c, anti, r=0.033)


def species(ax, w, h, n):
    canvas(ax, w, h)
    nx, ny, d, skew = n["Lpar"], n["Lperp"], 0.310, (0.115, 0.106)
    x0, row = 0.36, ny - 1                       # the string runs along the back row
    lo = sheet(ax, x0, 0.055, nx, ny, d, skew, z=1)
    hi = sheet(ax, x0, 0.865, nx, ny, d, skew, z=6)

    # the world sheet of the string: it opens from the source link, tears between the hadrons, and ends on them
    ends = [(0, 1), (3, 3), (4, 4), (6, 7)]      # sites of M, Bbar, B, M on the long axis
    y_lo, y_hi = lo(0, row)[1], hi(0, row)[1]
    X = lambda l: lo(l, row)[0]
    breaks = [(2.05, 0.60), (3.5, 0.44), (4.95, 0.60)]    # site and height (fraction) where the string breaks
    top = []
    for i, (l0, l1) in enumerate(ends):
        top += [(X(l0), y_hi), (X(l1), y_hi)]
        if i < len(breaks):
            top.append((X(breaks[i][0]), y_lo + breaks[i][1] * (y_hi - y_lo)))
    outline = Polygon([(X(3), y_lo)] + top + [(X(4), y_lo)], facecolor="none", edgecolor="none", zorder=3)
    ax.add_patch(outline)
    ramp = np.zeros((200, 2, 4))
    ramp[..., :3] = to_rgb(FLUX)
    ramp[..., 3] = np.linspace(0.62, 0.10, 200)[:, None]
    im = ax.imshow(ramp, extent=(X(0), X(nx - 1), y_lo, y_hi), origin="lower", aspect="auto", zorder=3,
                   interpolation="bilinear")
    im.set_clip_path(outline)
    # world lines of the first pair
    for a, b in ((3, 0), (4, 7)):
        ax.plot([X(a), X(b)], [y_lo, y_hi], color=LIGHT, lw=0.9, alpha=0.8, zorder=4)

    # the source
    flux(ax, lo(3, row), lo(4, row))
    quark(ax, lo(3, row), anti=True)
    quark(ax, lo(4, row))
    ct.txt(ax, (X(3) - 0.37, y_lo + 0.125), r"$\bar q$", size=8, color=LIGHT)
    ct.txt(ax, (X(4) + 0.37, y_lo + 0.115), r"$q$", size=8, color=LIGHT)

    # the record: M (qbar s), Bbar (sbar qbar qbar), B (q q q), M (qbar q)
    for (l0, l1), c1 in ((ends[0], STRANGE), (ends[3], LIGHT)):
        flux(ax, hi(l0, row), hi(l1, row))
        quark(ax, hi(l0, row), anti=True)
        quark(ax, hi(l1, row), c1)
        ct.txt(ax, (X(0.5 * (l0 + l1)), y_hi + 0.150), "$M$", size=8, color=ff.INK)
    baryon(ax, hi(3, row), (STRANGE, LIGHT, LIGHT), True)
    baryon(ax, hi(4, row), (LIGHT, LIGHT, LIGHT), False)
    ct.txt(ax, (X(3), y_hi + 0.158), r"$\bar B$", size=8, color=ff.INK)
    ct.txt(ax, (X(4), y_hi + 0.150), r"$B$", size=8, color=ff.INK)

    # time
    ct.arrow(ax, (0.12, 0.13), (0.12, 1.02), color=ff.MIDGREY, lw=0.8, mut=7)
    ct.txt(ax, (0.12, 1.10), "$t$", size=8, color=ff.MIDGREY)
    caption(ax, rf"(a)  species counting, ${ny}\times{nx}$")


# --- panels (b) and (c) --------------------------------------------------------------------------------------------

def lattice3d(ax, origin, d, dims, skew, z=3):
    """Oblique nx x ny x nz lattice, long axis across the page, fading and thinning with depth."""
    nv, nk, nl = dims
    P = lambda l, v, k: (origin[0] + l * d + k * skew[0], origin[1] + v * d + k * skew[1])
    for k in range(nk - 1, -1, -1):
        c, lw, zz = mix(ff.DARKGREY, 0.05 + 0.33 * k), 0.95 - 0.2 * k, z + 2 * (nk - 1 - k)
        for v in range(nv):
            ax.plot(*zip(P(0, v, k), P(nl - 1, v, k)), color=c, lw=lw, zorder=zz)
        for l in range(nl):
            ax.plot(*zip(P(l, 0, k), P(l, nv - 1, k)), color=c, lw=lw, zorder=zz)
            for v in range(nv):
                if k < nk - 1:
                    ax.plot(*zip(P(l, v, k), P(l, v, k + 1)), color=mix(ff.DARKGREY, 0.25 + 0.3 * k), lw=lw - 0.1,
                            zorder=zz - 0.5)
        ax.plot(*zip(*[P(l, v, k) for l in range(nl) for v in range(nv)]), "o", ms=3.1 - 0.6 * k, mew=0, color=c,
                zorder=zz + 0.1)
    return P


def hot_plaquettes(ax, P, dims, seed, z=3, top=0.60, cut=0.62):
    """Thermal fluctuations: plaquettes of all three orientations lit at random."""
    nv, nk, nl = dims
    rng = np.random.default_rng(seed)
    faces = []
    for k in range(nk):
        for l in range(nl):
            for v in range(nv):
                if l < nl - 1 and v < nv - 1:
                    faces.append((k, [P(l, v, k), P(l + 1, v, k), P(l + 1, v + 1, k), P(l, v + 1, k)]))
                if l < nl - 1 and k < nk - 1:
                    faces.append((k + 0.5, [P(l, v, k), P(l + 1, v, k), P(l + 1, v, k + 1), P(l, v, k + 1)]))
                if v < nv - 1 and k < nk - 1:
                    faces.append((k + 0.5, [P(l, v, k), P(l, v + 1, k), P(l, v + 1, k + 1), P(l, v, k + 1)]))
    for k, pts in faces:
        e = rng.random()
        if e > cut:
            ax.add_patch(Polygon(pts, facecolor=mix(MEDIUM, 0.35 * rng.random(), ff.ORANGE), lw=0,
                                 alpha=top * (0.25 + 0.75 * (e - cut) / (1 - cut)), zorder=z + 2 * (nk - 1 - k) - 0.6))


def static_dipole(ax, w, h, n):
    canvas(ax, w, h)
    d, skew, dims = 0.355, (0.165, 0.135), n["static"]
    ow, oh = 2 * d + 2 * skew[0], 2 * d + 2 * skew[1]
    o = (0.5 * (w - ow), 0.5 * (h - oh) + 0.01)
    glow(ax, (0.5 * w, 0.5 * h), 0.5 * w, 0.5 * h, MEDIUM, 0.42, power=0.6)
    P = lattice3d(ax, o, d, dims, skew)
    hot_plaquettes(ax, P, dims, seed=5)
    flux(ax, P(1, 1, 0), P(1, 2, 0))
    quark(ax, P(1, 2, 0), r=0.046)
    quark(ax, P(1, 1, 0), anti=True, r=0.046)
    caption(ax, rf"(b)  static dipole, ${dims[0]}^3$")


def lightlike_dipole(ax, w, h, n):
    canvas(ax, w, h)
    d, skew, dims = 0.292, (0.125, 0.105), n["light"]
    nl = dims[2]
    ow, oh = (nl - 1) * d + 2 * skew[0], 2 * d + 2 * skew[1]
    o = (0.5 * (w - ow), h - oh - 0.16)
    glow(ax, (0.5 * w, o[1] + 0.5 * oh), 0.5 * w, 0.5 * oh + 0.24, MEDIUM, 0.40, power=0.6)
    P = lattice3d(ax, o, d, dims, skew)
    hot_plaquettes(ax, P, dims, seed=11, top=0.38)

    start, now = 1, 3
    mid = P(0, 1.5, 0)[1]                        # height of the middle of the pair, which sits on rows 1 and 2
    # backward wave fronts about the starting site; those past the left side are drawn about its periodic image
    wake = mix(MEDIUM, 0.22, "#000000")
    th = np.radians(np.linspace(180 - 40, 180 + 40, 60))
    for r, al in ((now - start, 1.0), (now - start - 0.4, 0.75), (now - start - 0.8, 0.55), (now - start - 1.2, 0.35)):
        c = start if start - r > -0.5 else start + nl
        ax.plot(P(c, 0, 0)[0] + r * d * np.cos(th), mid + r * d * np.sin(th), color=wake, lw=1.7, alpha=al, zorder=9,
                solid_capstyle="round")
    # the pair, the Wilson lines behind it, and its motion
    for v in (1, 2):
        xs = np.linspace(P(start, v, 0)[0], P(now, v, 0)[0], 25)
        for i in range(24):
            ax.plot(xs[i:i + 2], [P(0, v, 0)[1]] * 2, color=FLUX, lw=2.2, alpha=0.08 + 0.75 * i / 23, zorder=10,
                    solid_capstyle="butt")
        ct.arrow(ax, (P(now, v, 0)[0] + 0.05, P(now, v, 0)[1]), (P(now + 0.82, v, 0)[0], P(now, v, 0)[1]),
                 color=ff.INK, lw=1.1, mut=7, z=13)
    flux(ax, P(now, 1, 0), P(now, 2, 0))
    quark(ax, P(now, 2, 0), r=0.042)
    quark(ax, P(now, 1, 0), anti=True, r=0.042)
    # the way round through the boundary: out at the left, in at the right
    xl, xr, y1, y0 = P(-0.42, 0, 0)[0], P(nl - 1 + 0.42, 0, 0)[0], P(0, 0, 0)[1] - 0.02, 0.13
    xm, gap = 0.5 * (xl + xr), 0.19
    ax.plot([xl, xl, xm - gap], [y1, y0, y0], color=wake, lw=1.0, ls=(0, (3, 1.6)), zorder=8)
    ax.plot([xm + gap, xr, xr], [y0, y0, y1 - 0.08], color=wake, lw=1.0, ls=(0, (3, 1.6)), zorder=8)
    ct.arrow(ax, (xr, y1 - 0.09), (xr, y1 + 0.02), color=wake, lw=1.0, mut=7, z=8)
    ct.txt(ax, (xm, y0 + 0.005), "wake", size=7.5, color=wake)
    caption(ax, rf"(c)  light-like dipole, ${dims[0]}\times{dims[1]}\times{dims[2]}$")


def main(out=None):
    n = numbers()
    ff.setup(truetype=True, tight=False)   # canvas = printed size (full textwidth), labels print at 7 pt or more
    widths = (3.12, 1.42, 1.86)
    gap = (W - sum(widths)) / 2
    fig = plt.figure(figsize=(W, H), dpi=300)
    x = 0.0
    for w, panel in zip(widths, (species, static_dipole, lightlike_dipole)):
        panel(fig.add_axes([x / W, BOT / H, w / W, (H - BOT) / H]), w, H - BOT, n)
        x += w + gap
    labelcheck.check(fig)
    if out is None:
        ff.save(fig, "ch06_lattice_observables")
        return
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out)
    print(f"wrote {out}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
