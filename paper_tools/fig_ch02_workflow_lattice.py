#!/usr/bin/env python3
"""Ch. 2 schematic of the 2028 benchmark.

(a) The workflow in the three steps of the chapter's list. Green is classical, blue is the device.
    1  Classical inputs: the eight preparation layers with their optimization loop, and the exact finite-volume
       model as a matrix and its spectrum.
    2  One shot on the device as a circuit: the four position registers and the Hadamard qubit, the eight layers,
       the controlled current, the controlled evolution in six steps, the current again, and the measurement. Below
       it the shots of one estimate in a row on one time line (one machine, in series).
    3  The comparison: Re C and Im C at the three times, exact curves and the six estimates with their +-0.02 bars.
(b) The 3^3 periodic lattice with one nucleon of each spin-isospin species, and the register that holds it: two
    bits per three-valued coordinate, 24 position qubits, then workspace, synthesis and Hadamard qubits.

Totals come from the Ch. 2 model (estimates/ch02_nu_nucleus.py). The register split is the one of the explicit
circuit (circuits/ch02_four_nucleon/README.md: 24 position, 11 clean workspace, 1 Hadamard) plus the synthesis
qubit of the model. The layers, the overlap and the correlator values of the small plots are checked against the
study files in applications/ch02_neutrino_nucleus/neutrino_feasibility. The script stops if a number drawn here
disagrees.

The small plots are to scale and carry no numeric axis. The curves pass through the study's exact values
(larger_unitary_response.json, "exact") at tau = 0, 0.005, 0.01, 0.02, 0.03 MeV^-1, joined by the polynomial that
is even in tau for Re C and odd for Im C. Against the full exact calculation on a grid of 0.001 MeV^-1 this
interpolant is off by less than 2e-4 up to 0.03 MeV^-1. The points are the study's "circuit" values (prepared
state, product formula, before synthesis and noise), and the bars are the +-0.02 statistical tolerance.

    python fig_ch02_workflow_lattice.py [out.pdf]

Without an argument the figure goes to the Figures/ folder through fnalfig.save.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc, Circle, Rectangle

import cartoon as ct
import estimates
import fnalfig as ff
import labelcheck

# The instance as the chapter states it ("Concrete instantiations" and the 2028 benchmark).
N_NUCLEONS, N_COORD, BITS = 4, 3, 2      # one nucleon per spin-isospin species, x y z, two bits per coordinate
N_WORK, N_HAD = 11, 1                    # clean workspace (the triple comparison sets it), Hadamard qubit
N_LAYERS = 8                             # optimized kinetic/contact preparation layers
OVERLAP_SQ = "0.997943"                  # of the prepared state with the exact ground state
TAUS = (0.01, 0.02, 0.03)                # MeV^-1
ETA = 0.02                               # absolute statistical error per estimate
SPECIES = ((r"$p{\uparrow}$", ff.BLUE), (r"$p{\downarrow}$", ff.SKY),
           (r"$n{\uparrow}$", ff.ORANGE), (r"$n{\downarrow}$", ff.YELLOW))

# Correlator of the study, neutrino_feasibility/larger_unitary_response.json: tau (MeV^-1), then (Re, Im).
# "exact" is the finite-volume model, "circuit" the prepared state under the budgeted product formula.
C_EXACT = {0.0: (0.659421713952246, 0.0),
           0.005: (0.654597578991848, -0.06321991060770216),
           0.01: (0.640630814052647, -0.12403954392193053),
           0.02: (0.5908471093600782, -0.231793004804837),
           0.03: (0.5222508839948885, -0.31677680957161297)}
C_CIRCUIT = {0.01: (0.6378907485779511, -0.1294812618304515),
             0.02: (0.5841560583325808, -0.24049264388059238),
             0.03: (0.5113460562095027, -0.32609293905977565)}

CLASSICAL, DEVICE = ff.GREEN, ff.BLUE
TINT_C, TINT_D = "#f1f9f6", "#f2f8fd"


def check_study():
    """The eight layers, the overlap and the correlator values against the study files, where the tree has them."""
    here = Path(__file__).resolve().parent
    for root in (here.parent, here):
        d = root / "applications/ch02_neutrino_nucleus/neutrino_feasibility"
        if d.is_dir():
            assert json.loads((d / "larger_circuit_counts_steps6.json").read_text())["preparation_layers"] == N_LAYERS
            prep = {r["layers"]: r for r in json.loads((d / "unitary_prep_results.json").read_text())}
            assert f"{prep[N_LAYERS]['fidelity']:.6f}" == OVERLAP_SQ
            rows = {r["tau_MeV_inv"]: r for r in json.loads((d / "larger_unitary_response.json").read_text())["rows"]}
            for tau, c in C_EXACT.items():
                assert np.allclose(rows[tau]["exact"], c, rtol=0, atol=1e-12), "exact correlator differs from the study"
            for tau, c in C_CIRCUIT.items():
                assert np.allclose(rows[tau]["circuit"], c, rtol=0, atol=1e-12), "circuit correlator differs"
            return


def numbers():
    """Register, shots and steps of the 2028 benchmark from the chapter model."""
    check_study()
    m = estimates.load(2)
    r = m.model(m.Assumptions(), "2028")
    i = r.intermediates
    n_pos = N_NUCLEONS * N_COORD * BITS
    n_syn = i["rus_ancilla"]
    total = n_pos + N_WORK + n_syn + N_HAD
    assert n_pos + N_WORK + N_HAD == i["register_study"], "register split does not match the study circuit"
    lq = r.lq[0] if isinstance(r.lq, tuple) else r.lq
    assert total == round(lq) == 37, "register does not match the 2028 benchmark"
    assert i["campaign_shots"] == 6 * i["shots_per_estimate"]
    assert len(i["steps"]) == len(TAUS) and len(C_CIRCUIT) == len(TAUS)
    return dict(n_pos=n_pos, n_syn=n_syn, total=total, shots=i["shots_per_estimate"],
                campaign=i["campaign_shots"], steps=i["steps"])


def exact_curve(tau):
    """Re C and Im C through the study's exact values: the even and the odd polynomial in tau."""
    t = np.array(sorted(C_EXACT))
    c = np.array([C_EXACT[k] for k in t])
    x, xq = t / t[-1], np.asarray(tau) / t[-1]
    even = np.linalg.solve(np.vander(x ** 2, len(x), increasing=True), c[:, 0])
    odd = np.linalg.solve(x[1:, None] ** (2 * np.arange(len(x) - 1)[None, :] + 1), c[1:, 1])
    re = sum(a * xq ** (2 * k) for k, a in enumerate(even))
    im = sum(a * xq ** (2 * k + 1) for k, a in enumerate(odd))
    return re, im


def label(ax, s):
    ax.annotate(s, xy=(0.5, 0.012), xycoords=("axes fraction", "figure fraction"), ha="center", va="bottom",
                fontsize=7.5, color=ff.INK, annotation_clip=False)


# --- small drawing elements of panel (a) -------------------------------------------------------------------------

def under(artist):
    """Mark a shape that holds its own label, so that the label check does not count the pair as a collision."""
    artist.set_gid(labelcheck.UNDER)
    return artist


def frame(ax, x0, x1, y0, y1, color, tint):
    under(ct.box(ax, (x0, y0), x1 - x0, y1 - y0, color=color, fc=tint, lw=1.0, r=0.07, z=1))


def header(ax, x, y, k, s, color):
    """Step number of the chapter's workflow list on a disc, and the name of the step."""
    under(ax.add_patch(Circle((x, y), 0.068, facecolor=color, edgecolor="none", zorder=6)))
    ct.txt(ax, (x, y - 0.004), str(k), size=7, color="white", weight="bold")
    ct.txt(ax, (x + 0.105, y), s, size=7, color=color, ha="left")


def layers(ax, x0, ys, n=N_LAYERS, bar=0.036, pitch=0.058, pad=0.045):
    """The preparation as n thin layers across the wires at heights ys. Returns the right edge."""
    for k in range(n):
        ax.add_patch(Rectangle((x0 + k * pitch, min(ys) - pad), bar, max(ys) - min(ys) + 2 * pad,
                               facecolor=CLASSICAL, edgecolor="none", zorder=5))
    return x0 + (n - 1) * pitch + bar


def loop(ax, cx, y, rx, ry, color):
    """Half an ellipse over a block, from its right end back to its left end, with an arrow head."""
    ax.add_patch(Arc((cx, y), 2 * rx, 2 * ry, theta1=0, theta2=172, color=color, lw=0.9, zorder=5))
    a = np.radians(172)
    ct.arrow(ax, (cx + rx * np.cos(a), y + ry * np.sin(a)), (cx - rx, y - 0.012), color=color, lw=0.9, mut=6)


def gate(ax, xc, yc, w, h, s, color=ff.INK):
    under(ct.box(ax, (xc - w / 2, yc - h / 2), w, h, color=color, fc="white", lw=0.8, r=0.025, z=6))
    under(ct.txt(ax, (xc, yc - 0.003), s, size=7, color=color, z=8))    # the letter sits in its gate, wires end there


def control(ax, x, y_anc, y_to, color):
    ax.plot([x, x], [y_anc, y_to], color=color, lw=0.8, zorder=4)
    ax.add_patch(Circle((x, y_anc), 0.022, facecolor=color, edgecolor="none", zorder=7))


def wire(ax, y, x0, x1, color, gaps=()):
    """A wire from x0 to x1 that stops at the sides of its gates (gaps are (left, right) pairs)."""
    x = x0
    for a, b in sorted(gaps):
        ax.plot([x, a], [y, y], color=color, lw=0.8, zorder=3, solid_capstyle="butt")
        x = b
    ax.plot([x, x1], [y, y], color=color, lw=0.8, zorder=3, solid_capstyle="butt")


def matrix_icon(ax, x, y, s, n=5):
    """A sparse symmetric matrix in square brackets, its diagonal from the upper left."""
    t = 0.15 * s
    for xx, sg in ((x, 1), (x + s, -1)):
        ax.plot([xx + sg * t, xx, xx, xx + sg * t], [y, y, y + s, y + s], color=ff.INK, lw=0.9, zorder=5,
                solid_joinstyle="miter")
    d = 0.84 * s / n
    far = {(0, 3), (3, 0), (1, 4), (4, 1)}
    for i in range(n):
        for j in range(n):
            if abs(i - j) <= 1 or (i, j) in far:
                a = 0.85 if i == j else 0.40 if abs(i - j) == 1 else 0.22
                ax.add_patch(Rectangle((x + 0.08 * s + j * d + 0.12 * d, y + s - 0.08 * s - (i + 1) * d + 0.12 * d),
                                       0.76 * d, 0.76 * d, facecolor=CLASSICAL, alpha=a, edgecolor="none", zorder=5))


def meter(ax, xc, yc, w=0.15, h=0.13, color=ff.INK):
    ct.box(ax, (xc - w / 2, yc - h / 2), w, h, color=color, fc="white", lw=0.8, r=0.025, z=6)
    ax.add_patch(Arc((xc, yc - 0.028), 0.092, 0.092, theta1=0, theta2=180, color=color, lw=0.7, zorder=7))
    ax.plot([xc, xc + 0.036], [yc - 0.028, yc + 0.040], color=color, lw=0.7, zorder=7)


def shot_tile(ax, x, yc, w=0.125, h=0.088):
    """One shot, small: a tile with its wires."""
    ct.box(ax, (x, yc - h / 2), w, h, color=DEVICE, fc="white", lw=0.7, r=0.02, z=6)
    for dy in (-0.022, 0.0, 0.022):
        ax.plot([x + 0.022, x + w - 0.022], [yc + dy, yc + dy], color=DEVICE, lw=0.45, zorder=7)


def small_plot(ax, x0, y0, w, h, part, ylo, scale, name):
    """Exact curve and the three estimates of one part of C, to scale, on bare axes with ticks at the three times."""
    t0, t1 = 0.0025, 0.0335

    def X(t):
        return x0 + (np.asarray(t) - t0) / (t1 - t0) * w

    def Y(c):
        return y0 + (np.asarray(c) - ylo) * scale

    ax.plot([x0, x0, x0 + w], [y0 + h, y0, y0], color=ff.INK, lw=0.6, zorder=3, solid_joinstyle="miter")
    for t in TAUS:
        ax.plot([X(t), X(t)], [y0 - 0.032, y0], color=ff.INK, lw=0.6, zorder=3)
    tt = np.linspace(0.005, 0.03, 80)
    ax.plot(X(tt), Y(exact_curve(tt)[part]), color=CLASSICAL, lw=1.1, zorder=4, solid_capstyle="round")
    for t in TAUS:
        c, x = C_CIRCUIT[t][part], X(t)
        ax.plot([x, x], [Y(c - ETA), Y(c + ETA)], color=DEVICE, lw=0.8, zorder=5)
        for e in (-ETA, ETA):
            ax.plot([x - 0.022, x + 0.022], [Y(c + e), Y(c + e)], color=DEVICE, lw=0.8, zorder=5)
        ax.plot([x], [Y(c)], "o", ms=2.7, color=DEVICE, mec="white", mew=0.3, zorder=6)
    ct.txt(ax, (x0 + w - 0.02, y0 + h - 0.065), name, size=7, color=ff.INK, ha="right")


def workflow(ax, w, h, n):
    ff.blank(ax)
    ax.set_aspect("auto")
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    top = h - 0.02
    xl0, xl1, xr0, xr1 = 0.02, 1.08, 1.24, w - 0.02
    yd0, yc1 = 1.12, 0.93                       # bottom of the device frame, top of the comparison frame
    ys = (1.90, 1.82, 1.74, 1.66)               # the four position registers, in the species order of panel (b)
    y_anc = 2.04

    # --- step 1, classical inputs --------------------------------------------------------------------------------
    frame(ax, xl0, xl1, 0.03, top, CLASSICAL, TINT_C)
    header(ax, xl0 + 0.11, top - 0.11, 1, "classical", CLASSICAL)
    xa = 0.33
    for y in ys:
        ax.plot([xa - 0.09, xa + 0.53], [y, y], color=ff.GREY, lw=0.6, zorder=3)
    xb = layers(ax, xa, ys)
    loop(ax, 0.5 * (xa + xb), max(ys) + 0.075, 0.5 * (xb - xa) + 0.05, 0.115, CLASSICAL)
    xm = 0.5 * (xl0 + xl1)
    ct.txt(ax, (xm, 1.435), f"optimize the {N_LAYERS}\npreparation layers", size=7, color=ff.INK, linespacing=1.15)
    ct.txt(ax, (xm, 1.165), f"overlap squared\n{OVERLAP_SQ}", size=7, color=ff.MIDGREY, linespacing=1.15)

    # the exact model: its matrix and its spectrum, the ground state marked
    my0, ms = 0.52, 0.34
    matrix_icon(ax, 0.16, my0, ms)
    ct.arrow(ax, (0.56, my0 + ms / 2), (0.69, my0 + ms / 2), color=ff.INK, lw=0.8, mut=5)
    for f in (0.30, 0.50, 0.62, 0.80, 0.88, 1.0):
        ax.plot([0.74, 0.98], [my0 + f * ms] * 2, color=ff.GREY, lw=0.7, zorder=4)
    ax.plot([0.74, 0.98], [my0, my0], color=CLASSICAL, lw=1.8, zorder=5, solid_capstyle="butt")
    ct.txt(ax, (xm, 0.285), "exact finite-volume\nmodel", size=7, color=ff.INK, linespacing=1.15)

    # --- step 2, the device: one shot as a circuit, then the shots of one estimate in series -------------------------
    frame(ax, xr0, xr1, yd0, top, DEVICE, TINT_D)
    header(ax, xr0 + 0.11, top - 0.11, 2, "device, one shot", DEVICE)
    xw0, xw1, xmeter, bh, jw = 1.33, 3.045, 3.235, 0.13, 0.19
    xh, xj = (1.935, 3.055), (2.115, 2.875)     # the two Hadamard gates, the current in and out
    xe0, xe1 = 2.275, 2.715                     # the controlled evolution
    for k, (y, (_, col)) in enumerate(zip(ys, SPECIES)):
        # the current acts on the two proton registers only
        wire(ax, y, xw0, xw1, col, [(xe0, xe1)] + ([(x - jw / 2, x + jw / 2) for x in xj] if k < 2 else []))
        ax.plot([xw0], [y], "o", ms=2.6, color=col, zorder=4)
    wire(ax, y_anc, xw0, xmeter - 0.075, ff.PURPLE, [(x - bh / 2, x + bh / 2) for x in xh])
    ax.plot([xw0], [y_anc], "s", ms=2.8, color=ff.PURPLE, zorder=4)

    xp0 = 1.41
    xp1 = layers(ax, xp0, ys)
    gate(ax, xh[0], y_anc, bh, bh, r"$H$")
    y_block = max(ys) + 0.045
    for xc, s in zip(xj, (r"$J$", r"$J^{\dagger}$")):
        control(ax, xc, y_anc, y_block, ff.INK)
        gate(ax, xc, 0.5 * (ys[0] + ys[1]), jw, ys[0] - ys[1] + 0.09, s)
    nstep = max(n["steps"])
    control(ax, 0.5 * (xe0 + xe1), y_anc, y_block, DEVICE)
    ct.box(ax, (xe0, min(ys) - 0.045), xe1 - xe0, max(ys) - min(ys) + 0.09, color=DEVICE, fc="white", lw=0.8,
           r=0.025, z=6)
    for k in range(1, nstep):
        xk = xe0 + k * (xe1 - xe0) / nstep
        ax.plot([xk, xk], [min(ys) - 0.045, max(ys) + 0.045], color=DEVICE, lw=0.6, zorder=7)
    gate(ax, xh[1], y_anc, bh, bh, r"$H$")
    meter(ax, xmeter, y_anc)

    y_lab = 1.525
    steps = ", ".join(str(s) for s in n["steps"])
    ct.txt(ax, (0.5 * (xp0 + xp1), y_lab), "prepare", size=7, color=ff.INK)
    ct.txt(ax, (0.5 * (xe0 + xe1), y_lab), f"evolve in {steps} steps", size=7, color=ff.INK)
    ct.txt(ax, (xmeter - 0.012, y_anc - 0.165), r"$\pm1$", size=7, color=ff.INK)

    y_row = 1.275
    tw, tp = 0.105, 0.128
    xt = [xr0 + 0.07 + k * tp for k in range(3)]
    x_last = xt[-1] + tw + 0.115
    x_end = x_last + tw + 0.085
    ax.plot([xt[0], xt[-1] + tw + 0.02], [y_row, y_row], color=DEVICE, lw=0.7, zorder=3)
    ax.plot([x_last - 0.02, x_last], [y_row, y_row], color=DEVICE, lw=0.7, zorder=3)
    ct.arrow(ax, (x_last + tw, y_row), (x_end, y_row), color=DEVICE, lw=0.7, mut=5, z=3)
    for x in xt + [x_last]:
        shot_tile(ax, x, y_row, w=tw)
    for k in range(3):                           # the shots not drawn, on the same time line
        ax.add_patch(Circle((xt[-1] + tw + 0.0375 + k * 0.02, y_row), 0.007, facecolor=DEVICE,
                            edgecolor="none", zorder=7))
    ct.txt(ax, (x_end + 0.025, y_row), f"{n['shots']:,} shots per estimate\nin series on one machine",
           size=7, color=DEVICE, ha="left", linespacing=1.15)

    # --- step 3, the comparison --------------------------------------------------------------------------------------
    frame(ax, xr0, xr1, 0.03, yc1, CLASSICAL, TINT_C)
    y_head = yc1 - 0.11
    header(ax, xr0 + 0.11, y_head, 3, "compare", CLASSICAL)
    xg = 2.165
    ax.plot([xg, xg], [y_head - 0.045, y_head + 0.045], color=DEVICE, lw=0.8, zorder=5)
    for dy in (-0.045, 0.045):
        ax.plot([xg - 0.022, xg + 0.022], [y_head + dy, y_head + dy], color=DEVICE, lw=0.8, zorder=5)
    ax.plot([xg], [y_head], "o", ms=2.7, color=DEVICE, mec="white", mew=0.3, zorder=6)
    ct.txt(ax, (xg + 0.06, y_head), rf"six estimates to $\pm{ETA}$", size=7, color=DEVICE, ha="left")

    pw, ph, py0 = 0.80, 0.50, 0.225
    span = 0.345                                 # of C, the same in both plots, so the bars have one length
    scale = ph / span
    xq = (1.40, 2.42)
    small_plot(ax, xq[0], py0, pw, ph, 0, 0.405, scale, r"Re $C$")
    small_plot(ax, xq[1], py0, pw, ph, 1, -0.378, scale, r"Im $C$")
    ct.txt(ax, (xq[0] + 0.30, py0 + 0.10), "exact", size=7, color=CLASSICAL)
    taus = ", ".join(f"{t:g}" for t in TAUS)
    ct.txt(ax, (0.5 * (xr0 + xr1), 0.107), rf"$\tau={taus}\ \mathrm{{MeV}}^{{-1}}$", size=7, color=ff.INK)

    # --- the flow ----------------------------------------------------------------------------------------------------
    y_in = 0.5 * (ys[1] + ys[2])
    ct.arrow(ax, (xl1 + 0.015, y_in), (xr0 - 0.015, y_in), color=CLASSICAL, lw=0.9, mut=6)
    ct.arrow(ax, (xl1 + 0.015, my0 + ms / 2), (xr0 - 0.015, my0 + ms / 2), color=CLASSICAL, lw=0.9, mut=6)
    xs = xr0 + 0.22
    ct.arrow(ax, (xs, yd0 - 0.012), (xs, yc1 + 0.012), color=DEVICE, lw=0.9, mut=6)
    ct.txt(ax, (xs + 0.08, 0.5 * (yd0 + yc1)), f"{n['campaign']:,} shots in all", size=7, color=ff.MIDGREY, ha="left")

    label(ax, "(a)  workflow of the 2028 benchmark")


def lattice_register(ax, w, h, n):
    ff.blank(ax)
    ax.set_aspect("auto")
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)

    # the lattice, with one nucleon of each species
    P = ct.cube(ax, (0.05, 0.96), 0.70, nx=3, color=ff.GREY, lw=0.5, site_ms=1.6)
    for (lab, col), site in zip(SPECIES, ((0, 2, 0), (2, 1, 0), (1, 1, 1), (1, 0, 2))):
        ax.plot(*P(*site), "o", ms=5.4, color=col, mec="white", mew=0.5, zorder=6)
    xm = 0.05 + 0.5 * 0.70 * 1.36
    ct.txt(ax, (xm, 2.12), r"$3^3$ periodic lattice", size=7, color=ff.INK)
    ct.txt(ax, (xm, 0.72), "one nucleon of each", size=7, color=ff.MIDGREY)
    ct.txt(ax, (xm, 0.58), "spin\u2013isospin species", size=7, color=ff.MIDGREY)

    # the register
    xw, cell, pitch, pair_gap = 1.18, 0.098, 0.118, 0.075
    x0 = xw + 0.36
    xs = [x0 + (2 * c + b) * pitch + c * pair_gap for c in range(N_COORD) for b in range(BITS)]
    xr = xs[-1] + cell
    ct.txt(ax, (xw, 2.12), rf"position, ${N_NUCLEONS}\times{N_COORD}\times{BITS}={n['n_pos']}$",
           size=7, color=ff.INK, ha="left")
    for c, name in enumerate("xyz"):
        ct.txt(ax, (0.5 * (xs[2 * c] + xs[2 * c + 1] + cell), 1.965), f"${name}$", size=7, color=ff.MIDGREY)
    for r, (lab, col) in enumerate(SPECIES):
        y = 1.77 - r * 0.145
        ax.plot([xw + 0.045], [y + cell / 2], "o", ms=4.2, color=col, mec="white", mew=0.4, zorder=6)
        ct.txt(ax, (xw + 0.12, y + cell / 2), lab, size=7, color=ff.INK, ha="left")
        for xx in xs:
            ax.add_patch(Rectangle((xx, y), cell, cell, facecolor=col, edgecolor="none", alpha=0.85, zorder=4))
    ct.txt(ax, (0.5 * (x0 + xr), 1.225), "2 bits per coordinate", size=7, color=ff.MIDGREY)

    def cells(x, y, count, col):
        for k in range(count):
            ax.add_patch(Rectangle((x + k * pitch, y), cell, cell, facecolor=col, edgecolor="none", zorder=4))
        return x + (count - 1) * pitch + cell

    ct.txt(ax, (xw, 0.98), f"clean workspace, {N_WORK}", size=7, color=ff.INK, ha="left")
    cells(xw, 0.80, N_WORK, ff.GREY)
    xe = cells(xw, 0.58, n["n_syn"], ff.GREEN)
    ct.txt(ax, (xe + 0.06, 0.58 + cell / 2), f"synthesis, {n['n_syn']}", size=7, color=ff.INK, ha="left")
    xh = xw + 0.82
    xe = cells(xh, 0.58, N_HAD, ff.PURPLE)
    ct.txt(ax, (xe + 0.06, 0.58 + cell / 2), f"Hadamard, {N_HAD}", size=7, color=ff.INK, ha="left")
    ax.plot([xw, w - 0.08], [0.45, 0.45], color=ff.GREY, lw=0.6)
    ct.txt(ax, (xw, 0.32), f"total, {n['total']} logical qubits", size=7, color=ff.INK, ha="left")

    label(ax, rf"(b)  lattice and the {n['total']}-qubit register")


def main(out=None):
    n = numbers()
    ff.setup(truetype=True, tight=False)   # canvas = printed size (0.98 textwidth)
    W, H = 0.98 * ff.TEXTWIDTH_IN, 2.60
    wa, wb, gap, bot = 3.36, 2.86, 0.11, 0.20
    left = 0.5 * (W - wa - wb - gap)
    fig = plt.figure(figsize=(W, H), dpi=300)
    ha = H - bot - 0.02
    hb = 2.23  # panel (b), centred beside the taller panel (a)
    axa = fig.add_axes([left / W, bot / H, wa / W, ha / H])
    axb = fig.add_axes([(left + wa + gap) / W, (bot + 0.5 * (ha - hb)) / H, wb / W, hb / H])
    workflow(axa, wa, ha, n)
    lattice_register(axb, wb, hb, n)
    labelcheck.check(fig)
    if out is None:
        ff.save(fig, "ch02_workflow_lattice")
        return
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out)
    print(f"wrote {out}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
