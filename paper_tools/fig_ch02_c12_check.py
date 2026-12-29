#!/usr/bin/env python3
"""Ch. 2, the 12C target: where its signal is and how the step was chosen.

(a) Imaginary-time charge correlator of 12C on 8^3 from the fixed-node Monte Carlo, at one to four units of
    lattice momentum. At one unit it is the elastic line, which decays slowly. At three units, the momentum of
    the 2033 target, it decays to zero: no elastic line.
(b) The static strength at each momentum, split into its elastic and inelastic parts, against the 1/6 of
    uncorrelated protons and the +-0.02 tolerance of the campaign. Where no elastic line is seen the hatched part
    is the upper limit of the elastic strength.
(c) Largest error of the product formula for times up to 0.2 MeV^-1, at the step of the target, for the eighteen
    exact cases with the 12C couplings, and the estimate for 12C, against the allowance.

Every number is read from applications/ch02_neutrino_nucleus/c12_momentum_study/momentum_result.json.
"""
import json
from pathlib import Path

import numpy as np

import fnalfig as ff
import matplotlib.pyplot as plt

TARGET_UNITS = 3            # lattice momentum of the 2033 target, q = 3 pi / (4 a)
STEP = 0.004                # MeV^-1, step of the 2033 target
TARGET, EXACT = ff.ORANGE, ff.BLUE


def study():
    here = Path(__file__).resolve().parent
    for root in (here.parent, here):
        f = root / "applications/ch02_neutrino_nucleus/c12_momentum_study/momentum_result.json"
        if f.is_file():
            return json.loads(f.read_text())
    raise FileNotFoundError("momentum_result.json of the 12C momentum study")


def on_axis(m):
    return [x for x in m["c12"]["momenta"] if x["vector"][1:] == [0, 0]]


def correlator(ax, m):
    for x in on_axis(m)[:TARGET_UNITS]:
        n = x["vector"][0]
        g = np.array(x["G_forward_40"])
        col = TARGET if n == TARGET_UNITS else ff.GREY
        ax.fill_between(g[:, 0], g[:, 1] - g[:, 2], g[:, 1] + g[:, 2], color=col, alpha=0.25, lw=0)
        ax.plot(g[:, 0], g[:, 1], "-o", ms=2.2, lw=1.0 if n == TARGET_UNITS else 0.8, color=col,
                mec="white", mew=0.25, zorder=4 if n == TARGET_UNITS else 3, clip_on=False)
        at, dy = (0.62, -0.075) if n == TARGET_UNITS else (0.80, 0.032)
        ax.text(at, np.interp(at, g[:, 0], g[:, 1]) + dy, f"{x['q_MeV']:.0f} MeV", fontsize=7,
                color=TARGET if n == TARGET_UNITS else ff.MIDGREY, ha="center")
    ax.axhline(0, color=ff.INK, lw=0.4, zorder=1)
    ax.set_xlim(0, 1.0)
    ax.set_ylim(-0.1, 0.7)
    ax.set_xlabel(r"imaginary time (MeV$^{-1}$)")
    ax.set_ylabel(r"$^{12}$C correlator")
    ax.text(0.36, 0.445, "elastic line", fontsize=7, color=ff.MIDGREY, ha="center", rotation=-14)


def strength(ax, m):
    xs = sorted(m["c12"]["momenta"], key=lambda x: x["q_MeV"])
    for k, x in enumerate(xs):
        seen = x["elastic_line_seen"]
        # where a line is seen the elastic part is its fitted strength. Where none is seen the hatched part is the
        # upper limit of the elastic strength, so the solid bar is the least inelastic strength
        el = x["S"] - x["S_inel"] if seen else x["A_el_upper"]
        inel = x["S"] - el
        target = x["vector"] == [TARGET_UNITS, 0, 0]
        ax.bar(k, inel, width=0.66, color=TARGET if target else EXACT, lw=0, zorder=3)
        ax.bar(k, el, bottom=inel, width=0.66, color=ff.PALEGREY if seen else "white", lw=0.5,
               edgecolor=ff.GREY, hatch=None if seen else "////", zorder=3)
    ax.axhline(1 / 6, color=ff.INK, lw=0.6, ls=(0, (4, 3)), zorder=5)
    ax.axhspan(0, m["tolerance"], color=ff.YELLOW, alpha=0.45, lw=0, zorder=4)
    ax.set_xticks(range(len(xs)))
    ax.set_xticklabels([f"{x['q_MeV']:.0f}" for x in xs])
    ax.tick_params(axis="x", length=0)
    ax.set_xlim(-0.6, len(xs) - 0.4)
    ax.set_ylim(0, 0.7)
    ax.set_xlabel(r"momentum transfer (MeV)")
    ax.set_ylabel("static strength")
    ax.text(0.55, 0.56, "elastic", fontsize=7, color=ff.MIDGREY, ha="left")
    ax.text(4.0, 0.275, "inelastic", fontsize=7, color=TARGET, ha="center")


def step_bias(ax, m):
    allow = m["allowance"]
    for f in m["few_body"]:
        ax.plot([f["A"] + 0.22 * (f["L"] - 6) / 2], [f["c_max"] * STEP ** 2], "o", ms=3.0, color=EXACT,
                mec="white", mew=0.3, zorder=3)
    for b in m["step_study"]["boxes"]:
        ax.plot([b["A"] + (0.0 if b["A"] > 4 else 0.45)], [b["c_max"] * STEP ** 2], "D", ms=2.8, mfc="white",
                mec=EXACT, mew=0.8, zorder=3)
    e = m["c12_step"][str(100 * TARGET_UNITS)]
    lo, hi = e["central"]["c_max"] * STEP ** 2, e["unfavorable"]["c_max"] * STEP ** 2
    ax.plot([12, 12], [lo, hi], color=TARGET, lw=1.0, zorder=3)
    ax.plot([12], [lo], "s", ms=3.6, color=TARGET, mec="white", mew=0.3, zorder=4)
    ax.axhline(allow, color=ff.INK, lw=0.6, ls=(0, (4, 3)), zorder=2)
    ax.text(12.45, allow * 1.13, "allowance", fontsize=7, color=ff.INK, ha="right")
    ax.text(11.45, lo, r"$^{12}$C", fontsize=7, color=TARGET, ha="right", va="center")
    ax.text(7.2, 1.25e-3, "exact", fontsize=7, color=EXACT, ha="center")
    ax.set_yscale("log")
    ax.set_ylim(1e-4, 2e-2)
    ax.set_xlim(2, 13)
    ax.set_xticks([3, 4, 6, 8, 10, 12])
    ax.set_xlabel(r"nucleons $A$")
    ax.set_ylabel(rf"largest error, $\Delta\tau={STEP}$")


def main():
    m = study()
    ff.setup(truetype=True, tight=False)
    fig, axes = plt.subplots(1, 3, figsize=(ff.TEXTWIDTH_IN, 2.05), dpi=300)
    correlator(axes[0], m)
    strength(axes[1], m)
    step_bias(axes[2], m)
    for ax, s in zip(axes, "abc"):
        ax.text(0.955 if s != "c" else 0.12, 0.93 if s != "c" else 0.09, f"({s})", transform=ax.transAxes, fontsize=8, ha="right", va="center")
        ax.tick_params(labelsize=7)
        ax.xaxis.label.set_size(7.5)
        ax.yaxis.label.set_size(7.5)
    fig.subplots_adjust(left=0.075, right=0.995, top=0.975, bottom=0.185, wspace=0.42)
    ff.save(fig, "ch02_c12_check")


if __name__ == "__main__":
    main()
