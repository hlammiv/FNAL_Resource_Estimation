#!/usr/bin/env python3
"""Ch. 8: the comparator's reflection asymmetry A_R(k), its thermal weight, and S_int across the wall profiles.

Data: applications/ch08_baryogenesis/sint/sint_results.json (scatter.py) and sint15_results.json (scatter15.py). The
chapter's comparator is the run with |y| phi = 0.5, width 2 a (= 1/m_phi), Delta theta_C = 0.1. f_eq is Fermi-Dirac at
a T = 0.5 (T_c); 0.9 T_c is a T = 0.45.

(a) The color bar ends at the amplitude-estimation prior |p0 A_R| < sin(pi/66), converted to A_R, and the dotted line
    is the largest bin. (b) The thermal weight per bin. (c) S_int for the four wall profiles at the two temperatures,
    on a two-row axis (|y| phi, width/a). Rings mark the reference and the diamond is its value on the 15-site axis.
Redrawn 2026-12-29 (card MD1229-12): labels without numbers; the numeric key and the grey band of (c) are gone.

Usage: fig_ch08_asymmetry.py [OUTDIR] [STEM]   writes OUTDIR/STEM.pdf (default: Figures/ch08_asymmetry.pdf).
The canvas is exactly 6.5 x 2.0 in (no tight bbox), so at \\textwidth every font prints at its nominal size.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
sys.path[:0] = [str(REPO / "paper_tools"), str(REPO)]

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap

import fnalfig as ff

SINT = next((r / "applications/ch08_baryogenesis/sint" for r in (REPO, HERE)
             if (r / "applications/ch08_baryogenesis/sint/sint_results.json").is_file()),
            REPO / "applications/ch08_baryogenesis/sint")
DATA = SINT / "sint_results.json"
DATA15 = SINT / "sint15_results.json"


def s_int(rows, aT):
    f = np.array([1 / (np.exp(r["E"] / aT) + 1) for r in rows])
    return float((f * np.array([r["A_R"] for r in rows])).sum() / f.sum())


def grid(rows, key):
    kz = sorted({r["kz"] for r in rows})
    ky = sorted({((r["ky"] + np.pi) % (2 * np.pi)) - np.pi for r in rows})
    z = np.full((len(ky), len(kz)), np.nan)
    for r in rows:
        y = ((r["ky"] + np.pi) % (2 * np.pi)) - np.pi
        z[min(range(len(ky)), key=lambda i: abs(ky[i] - y)), kz.index(r["kz"])] = r[key]
    dz, dy = kz[1] - kz[0], ky[1] - ky[0]
    return np.r_[kz, kz[-1] + dz] - dz / 2, np.r_[ky, ky[-1] + dy] - dy / 2, z


def main(outdir=None, stem="ch08_asymmetry"):
    ff.setup()
    plt.rcParams.update({"pdf.fonttype": 42, "ps.fonttype": 42, "savefig.bbox": None})
    runs = json.loads(DATA.read_text())
    wanted = [r for r in runs if (r["wall"], r["width"], r["dtheta"]) == (0.5, 2.0, 0.1)]
    assert len(wanted) == 1
    run = wanted[0]
    r15 = next(r for r in json.loads(DATA15.read_text()) if (r["wall"], r["width"], r["dtheta"], r["sigma"]) == (0.5, 2.0, 0.1, 1.5))
    amax = run["max_abs_A"]
    band = [r for r in runs if r["dtheta"] == 0.1]

    import estimates
    m = estimates.load(8)
    a = m.Assumptions()
    i = m.model(a, "2033").intermediates
    p0, prior = i["flag_contrast_p0"], float(a.dn_branch_prior.lo)
    assert round(i["dn_estimate_headroom"], 1) == 1.3 and round(i["dn_estimate"], 3) == 0.056
    assert i["s_int_taken"] == 1.6e-2                                                       # SR-ch8-1
    vals = [s_int(r["rows"], t) for r in band for t in (0.5, 0.45)]
    lo, hi = i["s_int_band"]
    assert lo - 5e-4 <= min(vals) and max(vals) <= hi + 5e-4

    # the values the chapter and the repository print for this run
    assert f"{s_int(run['rows'], 0.5):.1e}" == "2.1e-02" and f"{s_int(run['rows'], 0.45):.2e}"[:4] in ("2.35", "2.36", "2.34")
    assert f"{r15['S_int']:.1e}" == "1.6e-02" and f"{r15['S_int_09']:.1e}" == "1.7e-02"
    assert round(amax, 2) == 0.06 and round(p0 * amax, 3) == 0.037 and p0 * amax < prior

    W, H = 6.5 * 72, 2.0 * 72                        # canvas in points; axes placed in points

    def rect(x0, w):
        return [x0 / W, 31 / H, w / W, (H - 46) / H]

    fs = 7.5                                         # in-panel label and colorbar size (prints at 7.5 pt)
    fig = plt.figure(figsize=(W / 72, H / 72))
    axa = fig.add_axes(rect(37, 98))
    cax = fig.add_axes(rect(160, 6))
    axb = fig.add_axes(rect(225, 74))
    cbb = fig.add_axes(rect(303, 6))
    axc = fig.add_axes(rect(362, 100))
    for ax, title in ((axa, r"(a) $A_R(k)$"), (axb, r"(b) $f_{\rm eq}$ at $T_c$"), (axc, r"(c) $S_{\rm int}$")):
        ax.set_title(title, loc="left", fontsize=8, pad=3)

    # (a) A_R per bin. The color scale ends at the prior, |A_R| = prior / p0.
    cmap = LinearSegmentedColormap.from_list("div", [ff.BLUE, "#ffffff", ff.ORANGE])
    edges = prior / p0
    x, y, z = grid(run["rows"], "A_R")
    pc = axa.pcolormesh(x, y, z, cmap=cmap, vmin=-edges, vmax=edges, edgecolors="#ffffff", linewidth=0.3)
    axa.set(xlabel=r"$ak_z$", ylabel=r"$ak_y$", yticks=[-np.pi, -np.pi / 2, 0, np.pi / 2], yticklabels=[r"$-\pi$", r"$-\pi/2$", "0", r"$\pi/2$"])
    axa.xaxis.labelpad = 1; axa.yaxis.labelpad = 1
    cb = fig.colorbar(pc, cax=cax, ticks=[-0.05, 0, 0.05])
    cax.yaxis.set_ticks_position("left"); cax.yaxis.set_label_position("left")
    cb.ax.set_yticklabels(["-0.05", "0", "0.05"], fontsize=fs)
    cb.outline.set_linewidth(0.4); cax.tick_params(length=2, left=True, right=False, pad=2)
    for v in (edges, -edges):
        cax.axhline(v, color=ff.INK, lw=1.4)
    for v in (amax, -amax):
        cax.axhline(v, color=ff.INK, lw=0.7, ls=":")
    tr = cax.get_yaxis_transform()
    for v, label in ((edges, "prior"), (amax, "largest bin")):
        cax.annotate(label, (1, v), xycoords=tr, xytext=(4, 0), textcoords="offset points", fontsize=fs, va="center", ha="left",
                     color=ff.INK, annotation_clip=False)

    # (b) the Fermi-Dirac weight of each bin at T_c
    x, y, z = grid(run["rows"], "f_eq")
    pb = axb.pcolormesh(x, y, z, cmap="Greys", vmin=0, vmax=0.2, edgecolors="#ffffff", linewidth=0.3)
    axb.set(xlabel=r"$ak_z$", yticks=[-np.pi, -np.pi / 2, 0, np.pi / 2], yticklabels=[])
    axb.xaxis.labelpad = 1
    cb2 = fig.colorbar(pb, cax=cbb, ticks=[0, 0.1, 0.2])
    cb2.ax.set_yticklabels(["0", "0.1", "0.2"], fontsize=fs)
    cb2.outline.set_linewidth(0.4); cbb.tick_params(length=2, right=True, left=False, pad=2)

    # (c) S_int for the four wall profiles at the two temperatures, and the reference on the 15-site axis
    order = [(0.3, 2.0), (0.5, 2.0), (1.0, 2.0), (0.5, 1.0)]
    rows = (("0.3", "0.5", "1", "0.5"), ("2", "2", "2", "1"))          # |y| phi and width / a of each profile
    pts = {}
    for j, key in enumerate(order):
        r = next(q for q in band if (q["wall"], q["width"]) == key)
        pts[j] = (100 * s_int(r["rows"], 0.5), 100 * s_int(r["rows"], 0.45))
        axc.plot(j, pts[j][0], "o", color=ff.BLUE, ms=3.5)
        axc.plot(j, pts[j][1], "s", color=ff.ORANGE, ms=3.2)
    for v in pts[1]:
        axc.plot(1, v, "o", mfc="none", mec=ff.INK, ms=7, mew=0.7)
    axc.plot(1, 100 * r15["S_int"], "D", color=ff.INK, ms=4)
    axc.annotate("15-site axis", (1, 100 * r15["S_int"]), xytext=(6, 0), textcoords="offset points", fontsize=fs, va="center",
                 ha="left", color=ff.INK)
    axc.annotate(r"$0.9\,T_c$", (0, pts[0][1]), xytext=(0, 4), textcoords="offset points", fontsize=fs, va="bottom", ha="center",
                 color=ff.INK)
    axc.annotate(r"$T_c$", (0, pts[0][0]), xytext=(0, -4), textcoords="offset points", fontsize=fs, va="top", ha="center",
                 color=ff.INK)
    axc.set(xlim=(-0.6, 3.6), ylim=(1.3, 3.05), xticks=range(4), yticks=[1.5, 2, 2.5, 3], ylabel=r"$S_{\rm int}\;(10^{-2})$")
    axc.set_xticklabels([])
    axc.yaxis.labelpad = 1
    # the two-row axis: one row per wall parameter, the row names left of the first column
    tb = axc.get_xaxis_transform()
    for k, (name, vals) in enumerate(zip((r"$|y|\phi$", r"width$/a$"), rows)):
        dy = -10 - 9.5 * k                                               # baseline below the axis, points
        for j, v in enumerate(vals):
            axc.annotate(v, (j, 0), xycoords=tb, xytext=(0, dy), textcoords="offset points", fontsize=fs, ha="center",
                         va="baseline", color=ff.INK, annotation_clip=False)
        axc.annotate(name, (0, 0), xycoords="axes fraction", xytext=(-3, dy), textcoords="offset points", fontsize=fs,
                     ha="right", va="baseline", color=ff.INK, annotation_clip=False)

    outdir = Path(outdir) if outdir else ff.FIGDIR; outdir.mkdir(parents=True, exist_ok=True)
    out = outdir / f"{stem}.pdf"
    fig.savefig(out)
    print(f"wrote {out}")
    return fig


if __name__ == "__main__":
    main(*sys.argv[1:3])
