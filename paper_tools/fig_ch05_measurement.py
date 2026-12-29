#!/usr/bin/env python3
"""Ch. 5: the 2033 two-time measurement design, from the Ch. 5 model (redrawn 2026-12-29, card MD1229-11).

The decay time tau of the normalized correlator C_{k_min}(t) = exp(-t / tau) is not known. The chapter assumes it lies
between 1/k (fast end, 0.0637 fm/c: the dephasing scale) and 1/(2 pi T) (slow end, 0.140 fm/c at T = 225 MeV: thermal
scattering). The figure draws that statement in one panel over the full text width, t in fm/c, C on a LOG axis:
  * on the log axis each assumed exponential is a straight line from (0, 1), and the band between the two is a wedge
    whose opening is the unknown rate. Both edges are drawn in one style and the wedge is labeled as the unknown
    decay time;
  * one small picture on each side of the wedge, inside the axes, says what sets that edge (cartoon.py): quanta
    scattering in a medium above the slow edge (thermal scattering, tau = 1/(2 pi T)) and quanta flying apart below
    the fast edge (dephasing, tau = 1/k);
  * the two measurement times are set in units of tau (t = 0.5 tau and 1.8 tau, rounded up onto the Delta t = 0.01
    fm/c grid), so each lies between its value at the fast end and its value at the slow end: 0.04 to 0.07 fm/c (20%
    of the shots) and 0.12 to 0.26 fm/c (80%). Above the frame a double-headed arrow spans each of these two windows
    under its label, and a light tint carries the window down to its two points: the measurement at the fast end
    (filled circle) and at the slow end (open circle), each with the first result's statistical error;
  * the times that the fit drops at either end (grey): every grid time before the fast end's first measurement;
  * the free-streaming correlator 3 (sin kt - kt cos kt) / (kt)^3, the actual correlator of free quanta, which is not
    an exponential (it bends on the log axis and leaves the frame toward its zero at 0.286 fm/c) and reaches 1/e only
    at kt = 2.9 (the caption's last sentence). It is NOT the fast edge: the fast edge is the exponential with the
    dephasing scale tau = 1/k. Orange is used for this curve and nothing else, the pictures are in the blue of the
    band;
  * three light dashed lines inside the wedge are possible decays at rates evenly spaced between the two edges. They
    are guides and stand for no model number.

LOG_AXIS = False draws the same content on a linear C axis that reaches below zero, where the dephasing picture sits
under the fast edge (the alternative that was not taken).

Every number is read from the model; the asserts pin the values the chapter prints. The script reads stored model
values and draws (about 2 s). FNALFIG_DIR sets the output directory (fnalfig.save); the one optional argument is the
output name without its suffix.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
sys.path[:0] = [str(REPO / "paper_tools"), str(REPO)]

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgb
from matplotlib.patches import Circle
from matplotlib.ticker import FuncFormatter, NullFormatter

import estimates
import cartoon as ct
import fnalfig as ff
import labelcheck

FS = 7.0                 # smallest label; the canvas is the printed size (full text width), so this prints at 7pt
LOG_AXIS = True          # C on a log axis (the figure); False: the linear alternative
T_MAX = 0.32             # right end of the t axis, fm/c
BAND = ff.BLUE           # the assumed band, its edges, its points and the two pictures
BAND_FILL = tuple(1 - 0.16 * (1 - np.array(to_rgb(ff.BLUE))))    # the blue at 16% on white, opaque
FREE = ff.ORANGE         # the free-streaming correlator, and nothing else
WINDOW = ff.GREEN        # the two measurement windows: tint and arrow
PIC_IN = 0.50            # side of a picture, inches
N_INSIDE = 3             # light dashed decays drawn inside the band

# where things sit, in data coordinates (t in fm/c, C), for the two axis choices
LAYOUT = {
    True: dict(ylim=(0.022, 1.06), yticks=(0.03, 0.1, 0.3, 1.0),
               slow_pic=(0.287, 0.262, "above"), fast_pic=(0.095, 0.097, "below"),
               unknown=(0.163, 0.188), dropped=0.026, free_label=(5, 1.5)),
    False: dict(ylim=(-0.23, 1.04), yticks=(0.0, 0.2, 0.4, 0.6, 0.8, 1.0),
                slow_pic=(0.287, 0.370, "above"), fast_pic=(0.095, -0.030, "right"),
                unknown=(0.165, 0.188), dropped=-0.20, free_label=(5, 1.5)),
}


def free_streaming(x):
    """Transverse momentum-density correlator of free-streaming massless quanta, x = k t (model, T1 verifier)."""
    x = np.asarray(x, dtype=float)
    out = np.ones_like(x)
    nz = x > 1e-9
    out[nz] = 3 * (np.sin(x[nz]) - x[nz] * np.cos(x[nz])) / x[nz] ** 3
    return out


def dephasing(ax):
    """Fast edge: nothing scatters, the quanta fly apart on straight lines; the scale of the dephasing is 1/k."""
    for ang, r0, length in ((18, 0.20, 0.78), (75, 0.26, 0.66), (128, 0.16, 0.84), (196, 0.28, 0.62),
                            (251, 0.20, 0.80), (318, 0.24, 0.70)):
        u = np.array([np.cos(np.deg2rad(ang)), np.sin(np.deg2rad(ang))])
        ct.arrow(ax, r0 * u, (r0 + length) * u, color=ff.INK, lw=0.7, mut=5.5, z=4)
        ax.add_patch(Circle(r0 * u, 0.085, facecolor=BAND, edgecolor="white", lw=0.3, zorder=5))


def scattering(ax):
    """Slow edge: the quanta scatter in the thermal medium and the pattern relaxes after 1/(2 pi T)."""
    ax.add_patch(Circle((0, 0), 1.0, facecolor=BAND, alpha=0.13, edgecolor="none", zorder=1))
    for path in (((-0.72, 0.30), (-0.20, 0.62), (0.02, 0.18), (0.50, 0.52)),
                 ((0.66, -0.10), (0.22, -0.36), (0.40, -0.70), (-0.08, -0.62)),
                 ((-0.56, -0.52), (-0.36, -0.08), (-0.74, -0.06))):
        xy = np.array(path)
        ax.plot(xy[:-1, 0], xy[:-1, 1], color=ff.INK, lw=0.7, zorder=4, solid_joinstyle="round")
        ct.arrow(ax, xy[-2], xy[-1], color=ff.INK, lw=0.7, mut=5.5, z=4)
        ax.add_patch(Circle(xy[0], 0.085, facecolor=BAND, edgecolor="white", lw=0.3, zorder=5))


def picture(ax, t_mid, c_mid, side, draw, label):
    """A PIC_IN square picture inside the axes `ax`, centered at (t_mid, c_mid) in data coordinates, with its
    two-line label on the given side of it (above, below or right)."""
    fig = ax.figure
    w_in, h_in = fig.get_size_inches()
    x, y = fig.transFigure.inverted().transform(ax.transData.transform((t_mid, c_mid)))
    w, h = PIC_IN / w_in, PIC_IN / h_in
    pic = fig.add_axes([x - 0.5 * w, y - 0.5 * h, w, h])
    ff.blank(pic)
    pic.patch.set_visible(False)                               # no white square over the plot
    pic.set_xlim(-1.1, 1.1)
    pic.set_ylim(-1.1, 1.1)
    draw(pic)
    gap = 0.03                                                 # picture to label, inches
    dx, dy, ha, va = {"above": (0, 0.5 * PIC_IN + gap, "center", "bottom"),
                      "below": (0, -0.5 * PIC_IN - gap, "center", "top"),
                      "right": (0.5 * PIC_IN + gap, 0, "left", "center")}[side]
    at = fig.transFigure.transform((x, y)) + fig.dpi * np.array((dx, dy))
    ax.text(*ax.transData.inverted().transform(at), label, fontsize=FS, color=ff.INK, ha=ha, va=va,
            linespacing=1.25)


def design(ax, m):
    """The band, the two windows, the dropped region and the free-streaming curve."""
    lay = LAYOUT[LOG_AXIS]
    a = m.Assumptions()
    i = m.model(a, "2033").intermediates

    tau_fast, tau_slow = i["tau_band_fm"]                     # 0.0637 (1/k), 0.1396 fm/c (1/(2 pi T) at 225 MeV)
    k_inv_fm = 1.0 / i["tau_free_streaming_fm"]               # k_min in fm^-1
    dt = a.a_t_fm.lo * a.dt_over_at_2033.lo                   # 0.01 fm/c grid
    steps_fast, steps_slow = i["fit_steps_grid"]              # (4, 12), (7, 26)
    x_fast, x_slow = i["fit_x_realized"]                      # t / tau at the grid times: (0.63, 1.88), (0.50, 1.86)
    err_fast, err_slow = i["corr_rel_err_first_at_fit_times"] # first result: 0.186, 0.328 and 0.186, 0.364
    x_cut = a.fit_x.lo                                        # the fit drops t < 0.5 tau
    frac_early = a.fit_frac_early.lo                          # 20% of the shots at the early time
    fs_kt, fs_fm = i["free_streaming_1e_kt"], i["free_streaming_1e_fm"]

    # the values the chapter prints (unchanged from the script this one replaces, less the hydrodynamic record)
    assert round(tau_fast, 2) == 0.06 and round(tau_slow, 2) == 0.14
    assert (a.fit_x.lo, a.fit_x.hi) == (0.5, 1.8) and frac_early == 0.2
    assert steps_fast == (4, 12) and steps_slow == (7, 26) and abs(dt - 0.01) < 1e-12
    assert all(abs(x - xp) < 0.15 for xs in (x_fast, x_slow) for x, xp in zip(xs, (0.5, 1.8)))
    assert round(err_fast[0], 2) == 0.19 and round(err_fast[1], 2) == 0.33
    assert round(err_slow[0], 2) == 0.19 and round(err_slow[1], 2) == 0.36
    assert round(fs_kt, 1) == 2.9 and round(fs_fm, 2) == 0.19 and fs_fm > tau_slow   # caption: free streaming
    assert round(i["design_A_over_B"], 2) == 0.37 and round(i["design_C_over_B"], 1) == 2.7
    # the window ends the plot labels, in fm/c
    t_fast, t_slow = (np.array(s) * dt for s in (steps_fast, steps_slow))
    assert [f"{t:.2f}" for t in (*t_fast, *t_slow)] == ["0.04", "0.12", "0.07", "0.26"]
    assert np.allclose(np.exp(-np.array(x_fast)), np.exp(-t_fast / tau_fast))
    assert np.allclose(np.exp(-np.array(x_slow)), np.exp(-t_slow / tau_slow))
    # the grey region ends at the first measured time of the fast end: no grid time lies between 0.5 tau and it
    assert x_cut * tau_fast <= t_fast[0] < x_cut * tau_fast + dt

    if LOG_AXIS:
        ax.set_yscale("log")
    ax.set_xlim(0, T_MAX)
    ax.set_ylim(*lay["ylim"])
    # every point and its error bar is inside the frame
    for xs, es in ((x_fast, err_fast), (x_slow, err_slow)):
        for x, e in zip(xs, es):
            assert lay["ylim"][0] < np.exp(-x) * (1 - e) and np.exp(-x) * (1 + e) < lay["ylim"][1]

    t = np.linspace(0, T_MAX, 1200)
    c_fast, c_slow = np.exp(-t / tau_fast), np.exp(-t / tau_slow)
    e_inv = np.exp(-1.0)

    # dropped at either end of the band: every grid time before the fast end's first measurement
    ax.axvspan(0, t_fast[0], color=ff.PALEGREY, alpha=0.55, lw=0, zorder=1.6).set_gid(labelcheck.UNDER)
    ax.text(0.5 * t_fast[0], lay["dropped"], "dropped\nfrom fit", fontsize=FS, color=ff.DARKGREY, ha="center",
            va="bottom", linespacing=1.15)

    # the band of the unknown decay time, both edges in one style
    # (opaque and above the window tint, so the wedge keeps one color across the windows)
    ax.fill_between(t, c_fast, c_slow, color=BAND_FILL, lw=0, zorder=1.4).set_gid(labelcheck.UNDER)
    for c in (c_fast, c_slow):
        ax.plot(t, c, color=BAND, lw=1.0)
    # a few possible decays inside the band, at rates evenly spaced between the two edges (guides, not model curves)
    for j in range(1, N_INSIDE + 1):
        rate = 1 / tau_slow + j * (1 / tau_fast - 1 / tau_slow) / (N_INSIDE + 1)
        ax.plot(t, np.exp(-rate * t), color=BAND, lw=0.5, alpha=0.5, dashes=(4, 3), zorder=1.5, gid=labelcheck.UNDER)
    # the label sits on the band's own color, so the guides stop behind it
    ax.text(*lay["unknown"], "decay time unknown", fontsize=FS, color=BAND, ha="center", va="center", zorder=3,
            bbox=dict(boxstyle="square,pad=0.15", facecolor=BAND_FILL, edgecolor="none"))

    # free streaming: the actual correlator of free quanta, with its 1/e point. On the log axis it is drawn to its
    # first zero and leaves the frame on the way
    c_free = free_streaming(k_inv_fm * t)
    keep = t < t[np.argmax(c_free <= 0)] if LOG_AXIS else t <= T_MAX
    ax.plot(t[keep], c_free[keep], color=FREE, lw=0.9)
    assert abs(free_streaming(k_inv_fm * fs_fm) - e_inv) < 1e-6
    ax.plot([fs_fm], [e_inv], "o", color=FREE, ms=3.2)
    ax.annotate(f"free streaming\n$1/e$ at $kt={fs_kt:.1f}$", xy=(fs_fm, e_inv), xytext=lay["free_label"],
                textcoords="offset points", fontsize=FS, color=FREE, ha="left", va="bottom", linespacing=1.15)

    # the two measurement windows: each time scales with tau, so it lies between its fast-end and slow-end value
    pct = int(round(100 * frac_early))
    top = ax.get_xaxis_transform()        # x in data, y in axes fraction
    for j, share in ((0, pct), (1, 100 - pct)):
        lo, hi = t_fast[j], t_slow[j]
        ax.axvspan(lo, hi, color=WINDOW, alpha=0.11, lw=0, zorder=1.2).set_gid(labelcheck.UNDER)
        # above the frame: the time is uncertain between the two ends of the window
        ct.arrow(ax, (lo, 1.045), (hi, 1.045), color=WINDOW, lw=0.9, style="<|-|>", mut=6, transform=top,
                 clip_on=False)
        ax.text(0.5 * (lo + hi), 1.085, f"{lo:.2f}\u2013{hi:.2f} fm/$c$, {share}% of shots", transform=top,
                fontsize=FS, color=ff.INK, ha="center", va="bottom", clip_on=False)
        # the measurement at the fast end (filled) and at the slow end (open), with the first result's error
        for tj, xj, ej, face in ((lo, x_fast[j], err_fast[j], BAND), (hi, x_slow[j], err_slow[j], "white")):
            cj = np.exp(-xj)
            ax.errorbar([tj], [cj], yerr=[ej * cj], fmt="o", color=BAND, mfc=face, mec=BAND, mew=0.9, ms=3.8,
                        capsize=2, lw=0.9, zorder=5)

    ax.set_yticks(lay["yticks"])
    if LOG_AXIS:
        ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}"))
        ax.yaxis.set_minor_formatter(NullFormatter())
    ax.set_xlabel("$t$ (fm/$c$)")
    ax.set_ylabel("$C_{k_{\\min}}(t)\\,/\\,C_{k_{\\min}}(0)$")
    ff.despine(ax)
    ax.tick_params(which="both", top=False, right=False)


def main(out="ch05_measurement"):
    lay = LAYOUT[LOG_AXIS]
    ff.setup(truetype=True, tight=False)
    fig = plt.figure(figsize=(ff.TEXTWIDTH_IN, 2.47))
    ax = fig.add_axes([0.083, 0.170, 0.907, 0.690])
    design(ax, estimates.load(5))
    # what sets each edge, one picture on each side of the band: thermal scattering above the slow edge, dephasing
    # below the fast edge
    picture(ax, *lay["slow_pic"], scattering, "thermal scattering\nslow, $\\tau=1/(2\\pi T)$")
    picture(ax, *lay["fast_pic"], dephasing, "dephasing\nfast, $\\tau=1/k$")
    labelcheck.check(fig)                 # no label on a line, a marker or another label, none off its panel
    ff.save(fig, out)
    return fig


if __name__ == "__main__":
    main(*sys.argv[1:2])
