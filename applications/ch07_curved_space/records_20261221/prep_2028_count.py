"""A counted candidate for the 2028 in-vacuum preparation, from the model's primitives
(card R4-ch07-N01, 2026-12-21).

The model takes 3e4 T for the Gaussian-state preparation of the Bunch-Davies vacuum on 4^3 at K = 8. The value is
stated and has no circuit. This script counts the smallest circuit that the model's own primitives give for a
correlated, translation-invariant Gaussian state, fits it to the target covariance, and compares the count.
It does not change the model.

Circuit, in the register frame of the benchmark step (circuits/ch07_scalar_ds_step):
  1. A product state: every site in the same real Gaussian on its K-point grid. The state is even under
     x -> -x, which on the centered grid flips every bit, so it is a state of n_q - 1 qubits copied by CNOTs
     from a sign qubit in |+>: 2^(n_q - 1) - 1 rotations per site (3 at K = 8).
  2. Layer l = 1..n: a diagonal phase exp(-i x^T (q0 + q1 Lap) x / 2) with the lattice Laplacian Lap. Its link
     part is the model's gradient primitive, n_q^2 ZZ on each of the 3V links. Its site part is C(n_q, 2) ZZ per
     site. Then a kinetic block exp(-i R p^2 / 2) on every site, the model's pi^2 block between a QFT pair.
  3. The site phase of the first layer merges with the first frame shear, which the model already counts
     (frame_shear_rotations). The kinetic block of the last layer merges with the first kinetic half-step of the
     evolution. Both change angles only.
In momentum space each layer acts on every lattice mode as the shear p -> p - Q(k) x, Q = q0 + q1 khat^2, and the
shear x -> x + R p. The fit minimizes the largest relative error of <xx>, <pp> and <xp> over the shells with
khat != 0, the error measure of _shell_err in the model. The k = 0 mode is one of 64. The model sets it by
convention to the a = 1 ground state, and the fit leaves it out.

What is not checked here: the digitization error of the preparation on the K = 8 grid, and whether another
circuit family does better. The fit is at the level of continuum Gaussian states.

Command, from this folder, about two minutes:
    python3 prep_2028_count.py > prep_2028_count.txt
Writes prep_2028_count.json.
"""
import itertools
import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares
from scipy.special import hankel1, h1vp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))   # repository root
from estimates import ch07_curved_space as c   # noqa: E402
from estimates.common import Stated, T_PER_AND, eps_rot_for, hwp_synth_rotations, hwp_toffolis, t_per_rotation   # noqa: E402

MASSES = (1.0, 1.4)          # the chapter's range, in units of H_inf
N_STARTS = 80
SEED = 20261221


def target(m, L=4):
    """Covariance (<xx>, <xp>, <pp>) of the in-state on the L^3 lattice at the 2028 spacing, per shell of
    khat^2 = (4/b^2) sum_i sin^2(pi n_i / L). The mode functions are those of _ds2028_setup in the model."""
    b = math.sqrt(12.0 / (4.0 - m * m))
    nu = math.sqrt(9 / 4 - m * m)
    ph = np.exp(1j * math.pi * (nu + 0.5) / 2)
    shells = {}
    for n in itertools.product(range(L), repeat=3):
        kap = round((4 / b ** 2) * sum(math.sin(math.pi * ni / L) ** 2 for ni in n), 10)
        if kap in shells:
            shells[kap][3] += 1
            continue
        if kap < 1e-12:
            shells[kap] = [1 / (2 * m), 0.0, m / 2, 1]
            continue
        z = math.sqrt(kap)
        q = math.sqrt(math.pi) / 2 * hankel1(nu, z) * ph
        p = math.sqrt(math.pi) / 2 * ph * (-1.5 * hankel1(nu, z) - z * h1vp(nu, z))
        shells[kap] = [abs(q) ** 2, float(np.real(q * np.conj(p))), abs(p) ** 2, 1]
    kaps = np.array(sorted(shells))
    return b, kaps, np.array([shells[k][:3] for k in kaps]), [shells[k][3] for k in kaps]


def family(p, kap, n_layers):
    """Covariance per shell after the product state (site <xx> = p[0]) and n_layers of [shear by Q(k), shear by R]."""
    sxx = np.full_like(kap, p[0])
    sxp = np.zeros_like(kap)
    spp = np.full_like(kap, 1 / (4 * p[0]))
    for l in range(n_layers):
        q0, q1, R = p[1 + 3 * l:4 + 3 * l]
        Q = q0 + q1 * kap
        spp = spp - 2 * Q * sxp + Q * Q * sxx
        sxp = sxp - Q * sxx
        sxx = sxx + 2 * R * sxp + R * R * spp
        sxp = sxp + R * spp
    return sxx, sxp, spp


def shell_err(p, kap, tv, n_layers):
    sxx, sxp, spp = family(p, kap, n_layers)
    return np.stack([sxx / tv[:, 0] - 1, spp / tv[:, 2] - 1, (sxp - tv[:, 1]) / np.sqrt(tv[:, 0] * tv[:, 2])])


def fit(kap, tv, n_layers, rng):
    sel = kap > 1e-9
    res = lambda p: shell_err(p, kap[sel], tv[sel], n_layers).ravel()
    best = None
    for _ in range(N_STARTS):
        p0 = np.concatenate([[rng.uniform(0.1, 1.5)], rng.uniform(-1.5, 1.5, 3 * n_layers)])
        r = least_squares(res, p0, bounds=([1e-3] + [-10] * 3 * n_layers, [10] + [10] * 3 * n_layers))
        if best is None or np.abs(r.fun).max() < np.abs(best.fun).max():
            best = r
    e = np.abs(shell_err(best.x, kap, tv, n_layers)).max(0)
    return best.x, e


def counts(a, n_layers):
    """Rotations and T the preparation adds to the 2028 shot, from the model's primitives."""
    s = c.step_terms(a, "2028")
    V, n = s["V"], s["n_q"]
    sc0 = c.shot_counts(a, "2028", a.n_steps_2028.lo)
    has_shear = sc0["rot"]["in_shear"] > 0
    product = V * (2 ** (n - 1) - 1)
    link = s["links"] * s["gradient_link_strings"]
    site = s["pi2_block"]                                   # V x C(n_q, 2) ZZ, the count of one site x^2 phase
    kin_rot = s["pi2_block"] + s["qft_pair_rot"]
    kin_t = s["qft_pair_cs"] * a.t_per_controlled_s.lo
    rot = product + n_layers * link + (n_layers - 1) * (site + kin_rot) + (0 if has_shear else site)
    exact = (n_layers - 1) * kin_t
    n_rot = sc0["n_rot"] + rot
    t_rot = t_per_rotation(eps_rot_for(n_rot, a.eps_syn.lo))
    shot = n_rot * t_rot + sum(sc0["t_exact"].values()) + exact
    # the same shot in phasing groups of 32: every rotation is in a set of V = 64 equal angles (two groups of 32)
    groups = n_rot / 32
    synth = groups * hwp_synth_rotations(32)
    t_rot_h = t_per_rotation(eps_rot_for(synth, a.eps_syn.lo))
    shot_h = synth * t_rot_h + groups * hwp_toffolis(32) * T_PER_AND + sum(sc0["t_exact"].values()) + exact
    return dict(rotations_product_state=product, rotations_per_link_layer=link, rotations_site_phase=site,
                rotations_kinetic_block=kin_rot, exact_t_kinetic_block=kin_t,
                first_site_phase_merges_with_counted_frame_shear=has_shear,
                rotations_added=rot, exact_t_added=exact, n_rot_shot=n_rot, t_per_rotation=t_rot, shot_t=shot,
                evolution_t_model=sc0["t_total"], prep_t_equivalent=shot - sc0["t_total"],
                shot_t_with_phasing_groups_of_32=shot_h, phasing_needs_qubits=31 + 6)


if __name__ == "__main__":
    a = c.Assumptions()
    r28 = c.model(a, "2028").intermediates
    cap, t_evol, t_prep = r28["hard_op_cap"], r28["t_evolution"], r28["t_prep"]
    out = dict(card="R4-ch07-N01", date="2026-12-21",
               model=dict(t_prep_2028=t_prep, t_evolution=t_evol, hard_op_cap=cap, room_for_prep=cap - t_evol,
                          t_per_shot=r28["t_per_shot"][0]),
               layers={}, fit={})
    # the ring of the model's grid check shares its shells with the lattice: same mode functions
    for m in MASSES:
        b, E, C, lap = c._ds2028_setup(m, 4)
        _, kap, tv, _ = target(m)
        ring_xx = [float(E[:, n_] @ C[:4, :4] @ E[:, n_]) for n_ in range(4)]
        for n_ in (1, 2):
            kk = (4 / b ** 2) * math.sin(math.pi * n_ / 4) ** 2
            i = int(np.argmin(abs(kap - kk)))
            assert abs(kap[i] - kk) < 1e-9 and abs(tv[i, 0] - ring_xx[n_]) < 1e-12
    print("2028 in-vacuum preparation: counted candidate against the model's 3e4 T")
    print(f"  model: evolution {t_evol:.0f} T, preparation {t_prep:.0f} T (stated), room under the 1e5 target "
          f"{cap - t_evol:.0f} T")
    rng = np.random.default_rng(SEED)
    print("\n  layers  rotations added  exact T added  T/rotation  shot T    preparation T  over 3e4   worst shell error (khat != 0)")
    for n_layers in (1, 2, 3):
        cn = counts(a, n_layers)
        errs = {}
        for m in MASSES:
            _, kap, tv, mult = target(m)
            p, e = fit(kap, tv, n_layers, rng)
            errs[f"{m:g}"] = dict(params=[float(x) for x in p], khat2=[float(k) for k in kap], modes=mult,
                                  err_per_shell=[float(x) for x in e], worst_nonzero=float(e[1:].max()),
                                  ir_shell=float(e[1]), k0_against_model_convention=float(e[0]))
        cn["ratio_to_model_prep"] = cn["prep_t_equivalent"] / t_prep
        cn["fits_under_target"] = bool(cn["shot_t"] <= cap)
        out["layers"][str(n_layers)] = cn
        out["fit"][str(n_layers)] = errs
        print(f"  {n_layers}       {cn['rotations_added']:6d}           {cn['exact_t_added']:5.0f}          "
              f"{cn['t_per_rotation']:.2f}       {cn['shot_t']:8.0f}  {cn['prep_t_equivalent']:8.0f}       "
              f"{cn['ratio_to_model_prep']:.2f}       "
              + ", ".join(f"m = {m}: {v['worst_nonzero']:.3f} (IR {v['ir_shell']:.3f})" for m, v in errs.items()))
    print("\n  the same shots with every rotation in phasing groups of 32 (31 carry and 6 synthesis qubits, more than")
    print("  the low end of N_anc holds):", ", ".join(
        f"{n_} layer(s) {v['shot_t_with_phasing_groups_of_32']:.0f} T" for n_, v in out["layers"].items()))
    # the same one-layer circuit on the retired K = 4 register, beside the earlier stated 2e4
    a4 = c.Assumptions(K_2028=Stated(4, "record"), n_steps_2028=Stated(4, "record"), t_prep_2028=Stated(2e4, "record"))
    c4 = counts(a4, 1)
    out["k4_record"] = dict(c4, t_prep_stated=2e4, note="one link layer on the retired K = 4, four-step benchmark")
    print(f"\n  K = 4 record (four steps, stated preparation 2e4 T): one link layer adds {c4['rotations_added']} "
          f"rotations, {c4['prep_t_equivalent']:.0f} T")
    print("  The link layer grows as n_q^2 (4 to 9 ZZ per link from K = 4 to 8). The model scaled 2e4 by the "
          "qubit ratio 192/128.")
    json.dump(out, open(HERE / "prep_2028_count.json", "w"), indent=1)
