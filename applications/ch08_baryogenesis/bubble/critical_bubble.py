"""Critical bubble of the Ch. 8 scalar on the 2033 lattice (card RV1118-8a rev 3, 2026-11-20).

Potential (2+1D, false vacuum at phi = 0 with mass m = m_phi):
    V(phi) = m^2 phi^2 / 2 - delta phi^3 + lambda phi^4 / 4.
With phi = (m^2 / 2 delta) chi and x = y / m,
    V = (m^6 / 4 delta^2) U(chi),   U = chi^2/2 - chi^3/2 + (alpha/8) chi^4,   alpha = lambda m^2 / (2 delta^2).
alpha = 1 is the degenerate double well (T_c), where U = chi^2 (1 - chi/2)^2 / 2 and the wall tension is
sigma = m^3 / (3 lambda), the model's thin-wall formula. alpha -> 0 is deep supercooling (thick wall).
An energy in scaled units e converts as E = (alpha m^2 / 2 lambda) e, so
    E_c / T = alpha e / (2 (lambda/m) (T/m)).
The bubble's size in units of 1/m_phi depends on alpha only. lambda sets E_c/T and nothing else.

Part A: continuum 2D critical droplet by shooting, 1D droplet (stripe) and its negative mode.
Part B: saddles of the lattice energy on the actual lattices (gradient-flow bisection, Newton polish, Hessian).
Part C: the coupling point: lambda/m that gives the chapter's assumed decrement, and the field range it needs.

Part D: the 2028 lattice (vacuum decay on 6^2): O(3) bounce against the spatially uniform path.

Run: OMP_NUM_THREADS=2 nice python3 critical_bubble.py  (a few minutes on one core; writes bubble_results.json
next to it). Needs numpy and scipy.
"""
import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq


# ----------------------------------------------------------------------------------------------------------
# potential
# ----------------------------------------------------------------------------------------------------------
def U(c, al):
    return 0.5 * c ** 2 - 0.5 * c ** 3 + al / 8.0 * c ** 4


def dU(c, al):
    return c - 1.5 * c ** 2 + al / 2.0 * c ** 3


def d2U(c, al):
    return 1.0 - 3.0 * c + 1.5 * al * c ** 2


def stationary(al):
    """(barrier top, true vacuum) of U; the true vacuum is at infinity for alpha = 0."""
    if al == 0:
        return 2.0 / 3.0, math.inf
    disc = math.sqrt(2.25 - 2.0 * al)
    return (1.5 - disc) / al, (1.5 + disc) / al


def release_point(al):
    """chi_0 > 0 with U = 0: 1/2 - chi/2 + alpha chi^2/8 = 0."""
    if al == 0:
        return 1.0
    return (0.5 - math.sqrt(0.25 - al / 4.0)) / (al / 4.0)


# ----------------------------------------------------------------------------------------------------------
# Part A: continuum
# ----------------------------------------------------------------------------------------------------------
def _shoot(c0, al, rmax):
    r0 = 1e-6
    y0 = [c0 + dU(c0, al) * r0 ** 2 / 4.0, dU(c0, al) * r0 / 2.0]
    under = lambda r, y: y[1] - 1e-13       # turns around: undershoot
    under.terminal, under.direction = True, 1
    over = lambda r, y: y[0]                # crosses zero: overshoot
    over.terminal, over.direction = True, -1
    sol = solve_ivp(lambda r, y: [y[1], dU(y[0], al) - y[1] / r], (r0, rmax), y0, events=(under, over),
                    rtol=1e-11, atol=1e-13, dense_output=True, max_step=0.05)
    return sol


def droplet_2d(al, rmax=80.0):
    """2D radial critical droplet: chi'' + chi'/r = U'(chi)."""
    _, ct = stationary(al)
    lo = release_point(al)
    hi = ct if math.isfinite(ct) else 20.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        sol = _shoot(mid, al, rmax)
        if len(sol.t_events[1]) > 0:     # overshoot: start lower
            hi = mid
        else:
            lo = mid
        if hi - lo < 1e-15 * max(1.0, hi):
            break
    c0 = 0.5 * (lo + hi)
    sol = _shoot(lo, al, rmax)
    rend = sol.t[-1]
    # cut the profile where the tail is smallest and continue it with K_0
    rr = np.linspace(1e-6, rend, 40001)
    cc = sol.sol(rr)[0]
    dd = sol.sol(rr)[1]
    icut = int(np.argmin(np.abs(cc) + (dd > 0) * 1e3 + (rr < 3.0) * 1e3))
    rr, cc, dd = rr[: icut + 1], cc[: icut + 1], dd[: icut + 1]
    e_grad = float(np.trapezoid(2 * math.pi * rr * 0.5 * dd ** 2, rr))
    e_pot = float(np.trapezoid(2 * math.pi * rr * U(cc, al), rr))
    half = float(np.interp(0.5 * c0, cc[::-1], rr[::-1]))
    r10 = float(np.interp(0.1 * c0, cc[::-1], rr[::-1]))
    r90 = float(np.interp(0.9 * c0, cc[::-1], rr[::-1]))
    edens = rr * (0.5 * dd ** 2 + np.abs(U(cc, al)))
    return {"chi0": c0, "e": e_grad + e_pot, "e_grad": e_grad, "derrick_residual": e_pot / e_grad,
            "r_half": half, "r10": r10, "r90": r90, "wall_10_90": r10 - r90, "r": rr, "chi": cc}


def droplet_radial(al, dim, rmax=60.0):
    """O(dim) droplet chi'' + (dim-1) chi'/r = U'(chi): action, half-maximum radius, s-wave negative eigenvalue."""
    from scipy.linalg import eigh

    def shoot(c0):
        r0 = 1e-6
        y0 = [c0 + dU(c0, al) * r0 ** 2 / (2 * dim), dU(c0, al) * r0 / dim]
        under = lambda r, y: y[1] - 1e-13
        under.terminal, under.direction = True, 1
        over = lambda r, y: y[0]
        over.terminal, over.direction = True, -1
        return solve_ivp(lambda r, y: [y[1], dU(y[0], al) - (dim - 1) * y[1] / r], (r0, rmax), y0, events=(under, over),
                         rtol=1e-11, atol=1e-13, dense_output=True, max_step=0.05)

    _, ct = stationary(al)
    lo, hi = release_point(al), (ct if math.isfinite(ct) else 30.0)
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if len(shoot(mid).t_events[1]) > 0:
            hi = mid
        else:
            lo = mid
        if hi - lo < 1e-15 * hi:
            break
    sol = shoot(lo)
    rr = np.linspace(1e-6, sol.t[-1], 40001)
    cc, dd = sol.sol(rr)[0], sol.sol(rr)[1]
    icut = int(np.argmin(np.abs(cc) + (dd > 0) * 1e3 + (rr < 3.0) * 1e3))
    rr, cc, dd = rr[: icut + 1], cc[: icut + 1], dd[: icut + 1]
    meas = {2: 2 * math.pi * rr, 3: 4 * math.pi * rr ** 2}[dim]
    e = float(np.trapezoid(meas * (0.5 * dd ** 2 + U(cc, al)), rr))
    # -(1/r^{d-1}) (r^{d-1} u')' + U'' u = w u as a symmetric generalized problem with measure r^{d-1}
    n, big = 1500, 30.0
    dx = big / n
    x, xe = (np.arange(n) + 0.5) * dx, np.arange(1, n) * dx
    mm = np.diag(x ** (dim - 1) * dx)
    kk = np.zeros((n, n))
    we = xe ** (dim - 1) / dx
    i = np.arange(n - 1)
    kk[i, i] += we; kk[i + 1, i + 1] += we; kk[i, i + 1] -= we; kk[i + 1, i] -= we
    kk += np.diag(d2U(np.interp(x, rr, cc, right=0.0), al) * x ** (dim - 1) * dx)
    w = eigh(kk, mm, eigvals_only=True, subset_by_index=[0, 0])[0]
    return {"chi0": lo, "e": e, "r_half": float(np.interp(0.5 * lo, cc[::-1], rr[::-1])), "omega2_neg": float(w)}


def droplet_1d(al, n=4001, xmax=40.0):
    """1D critical droplet (the stripe's cross-section): energy per unit length, negative eigenvalue."""
    c0 = release_point(al)
    e1 = 2.0 * quad(lambda c: math.sqrt(max(2.0 * U(c, al), 0.0)), 0.0, c0, limit=400)[0]
    # profile from the first integral chi' = -sqrt(2U), started just inside the turning point
    eps = 1e-9
    xs = np.linspace(0.0, xmax, n)
    sol = solve_ivp(lambda x, y: [y[1], dU(y[0], al)], (0.0, xmax), [c0, 0.0], t_eval=xs, rtol=1e-12, atol=1e-14)
    c = sol.y[0]
    # stop where the numerical tail turns around
    bad = np.where((np.diff(c) > 0) | (c[1:] < 0))[0]
    if len(bad):
        k = bad[0]
        c[k:] = c[k] * np.exp(-(xs[k:] - xs[k]))
    x = np.concatenate([-xs[:0:-1], xs])
    prof = np.concatenate([c[:0:-1], c])
    dx = xs[1] - xs[0]
    w = eigh_tridiagonal(2.0 / dx ** 2 + d2U(prof, al), -np.ones(len(x) - 1) / dx ** 2, select="i", select_range=(0, 1))[0]
    half = float(np.interp(0.5 * c0, c[::-1], xs[::-1]))
    return {"e_per_length": e1, "omega2_neg": float(w[0]), "omega2_next": float(w[1]), "chi0": c0,
            "half_width": half, "l_star": 2 * math.pi / math.sqrt(-w[0]), "x": xs, "chi": c}


def thin_wall(al):
    """Thin-wall estimates from the same potential: sigma = int sqrt(2U) to the release point, Delta F = -U(chi_t)."""
    c0 = release_point(al)
    sig = quad(lambda c: math.sqrt(max(2.0 * U(c, al), 0.0)), 0.0, c0, limit=400)[0]
    _, ct = stationary(al)
    if not math.isfinite(ct):
        return {"sigma": sig, "dF": math.inf, "R": 0.0, "e": 0.0}
    dF = -U(ct, al)
    return {"sigma": sig, "dF": dF, "R": sig / dF, "e": math.pi * sig ** 2 / dF}


# ----------------------------------------------------------------------------------------------------------
# Part B: lattice
# ----------------------------------------------------------------------------------------------------------
class Lattice:
    """nz x ny sites, spacing h = a m_phi, y periodic, z periodic ('p') or open with free ends ('f').
    Scaled energy: E = sum_links (chi_x - chi_y)^2 / 2 + h^2 sum_x U(chi_x)   (2D: h^2 (grad)^2 = differences^2)."""

    def __init__(self, nz, ny, h, bcz):
        self.nz, self.ny, self.h, self.bcz = nz, ny, h, bcz
        n = nz * ny
        lap = np.zeros((n, n))
        idx = lambda z, y: z * ny + y
        for z in range(nz):
            for y in range(ny):
                i = idx(z, y)
                for (zz, yy) in ((z + 1, y), (z, y + 1)):
                    if zz == nz:
                        if bcz != "p":
                            continue
                        zz = 0
                    yy %= ny
                    j = idx(zz, yy)
                    if i == j:
                        continue
                    lap[i, i] -= 1; lap[j, j] -= 1; lap[i, j] += 1; lap[j, i] += 1
        self.lap = lap
        self.n = n

    def energy(self, c, al):
        return float(-0.5 * c @ self.lap @ c + self.h ** 2 * U(c, al).sum())

    def grad(self, c, al):
        return -self.lap @ c + self.h ** 2 * dU(c, al)

    def hess(self, c, al):
        return -self.lap + self.h ** 2 * np.diag(d2U(c, al))

    def coords(self):
        z, y = np.divmod(np.arange(self.n), self.ny)
        return z.astype(float), y.astype(float)

    def radial_guess(self, prof_r, prof_c, zc, yc):
        """Continuum droplet sampled on the sites, centre (zc, yc) in site units, minimum image where periodic."""
        z, y = self.coords()
        dz = z - zc
        if self.bcz == "p":
            dz = (dz + self.nz / 2) % self.nz - self.nz / 2
        dy = (y - yc + self.ny / 2) % self.ny - self.ny / 2
        r = self.h * np.sqrt(dz ** 2 + dy ** 2)
        return np.interp(r, prof_r, prof_c, right=0.0)

    def stripe_guess(self, prof_x, prof_c, zc):
        z, _ = self.coords()
        dz = z - zc
        if self.bcz == "p":
            dz = (dz + self.nz / 2) % self.nz - self.nz / 2
        return np.interp(self.h * np.abs(dz), prof_x, prof_c, right=0.0)

    def _newton(self, c, al, nit=80):
        c = c.copy()
        for _ in range(nit):
            g = self.grad(c, al)
            if np.abs(g).max() < 1e-13:
                break
            try:
                step = np.linalg.solve(self.hess(c, al), g)
            except np.linalg.LinAlgError:
                return None
            c = c - step
            if not np.isfinite(c).all() or np.abs(c).max() > 1e3:
                return None
        if np.abs(self.grad(c, al)).max() < 1e-10 and c.max() > 1e-3:
            return c
        return None

    def saddle(self, guess, al, bisect=False, dt=0.2, nstep=4000, nbis=28):
        """Newton from the guess (any index is kept and reported). With bisect=True, or when Newton fails, the
        fallback is a gradient-flow bisection on the amplitude of `guess`: the flow on the separatrix between the
        false vacuum and the runaway ends on an index-1 saddle (within the symmetry class of the guess)."""
        cb, _ = stationary(al)
        out = None if bisect else self._newton(guess, al)
        if out is not None and self.energy(out, al) <= 1e-9:      # the false or the true vacuum
            out = None
        if out is None and bisect:
            def fate(s, record=False):
                c = s * guess.copy()
                best = (math.inf, None)
                for k in range(nstep):
                    g = self.grad(c, al)
                    if record and k > 20:
                        gn = float(np.abs(g).max())
                        if gn < best[0]:
                            best = (gn, c.copy())
                    c = c - dt * g
                    if k % 10 == 0:
                        if not np.isfinite(c).all() or self.energy(c, al) < -1e-9:
                            return (+1, best)
                        if c.max() < 0.3 * cb:
                            return (-1, best)
                return (0, best)

            lo, hi = 0.0, 4.0
            if fate(hi)[0] != +1:
                return None
            for _ in range(nbis):
                mid = 0.5 * (lo + hi)
                if fate(mid)[0] >= 0:
                    hi = mid
                else:
                    lo = mid
            for s_ in (lo, hi):
                c = fate(s_, record=True)[1][1]
                if c is None:
                    continue
                out = self._newton(c, al)
                if out is not None and self.energy(out, al) > 1e-9:
                    break
                out = None
        if out is None:
            return None
        w = np.linalg.eigvalsh(self.hess(out, al))
        cz = out.reshape(self.nz, self.ny)
        yvar = float((cz.max(axis=1) - cz.min(axis=1)).max())      # 0 for a stripe wrapping y
        thr = 0.5 * out.max()
        iz, iy = np.unravel_index(int(out.argmax()), cz.shape)
        return {"e": self.energy(out, al), "n_neg": int((w < -1e-9).sum()), "eig_low": [float(v) for v in w[:4]],
                "chi_max": float(out.max()), "y_variation": yvar, "is_stripe": bool(yvar < 1e-6 * max(1.0, out.max())),
                "is_uniform": bool(out.max() - out.min() < 1e-6 * max(1.0, out.max())),
                "sites_above_half": int((out > thr).sum()),
                "extent_z_sites": int((cz.max(axis=1) > thr).sum()), "extent_y_sites": int((cz.max(axis=0) > thr).sum()),
                "chi_far_y": float(cz[iz, (iy + self.ny // 2) % self.ny]),   # value half a period away in y
                "chi_edge_frac": float(cz[iz, (iy + self.ny // 2) % self.ny] / out.max()),
                "center": (int(iz), int(iy)), "field": cz}


def lattice_scan(nz, ny, h, bcz, al, cont, cont1, robust=True):
    """Bubble saddles (site-, bond- and plaquette-centred), the stripe, and for open ends the edge saddles.
    If Newton finds no bubble from the site-centred guess and robust=True, the flow bisection decides."""
    lat = Lattice(nz, ny, h, bcz)
    zc = (nz - 1) // 2
    res = {}
    for name, (dzc, dyc) in {"site": (0.0, 0.0), "bond_y": (0.0, 0.5), "bond_z": (0.5, 0.0), "plaq": (0.5, 0.5)}.items():
        g = lat.radial_guess(cont["r"], cont["chi"], zc + dzc, ny // 2 - 1 + dyc)
        v = lat.saddle(g, al)
        if (v is None or v["is_stripe"]) and name == "site" and robust:
            v = lat.saddle(g, al, bisect=True)
        res["bubble_" + name] = v
    for name, dzc in {"site": 0.0, "bond": 0.5}.items():
        g = lat.stripe_guess(cont1["x"], cont1["chi"], zc + dzc)
        res["stripe_" + name] = lat.saddle(g, al)
    if bcz == "f":
        g = lat.radial_guess(cont["r"], cont["chi"], -0.5, ny // 2 - 1)
        res["edge_bubble"] = lat.saddle(g, al) or lat.saddle(g, al, bisect=True)
        g = lat.stripe_guess(cont1["x"], cont1["chi"], -0.5)
        res["edge_stripe"] = lat.saddle(g, al) or lat.saddle(g, al, bisect=True)
    return res


def lowest(res, kind):
    """Lowest-energy index-1 saddle of a kind ('bubble' means not a stripe)."""
    best = None
    for k, v in res.items():
        if v is None or v["n_neg"] != 1:
            continue
        if kind == "bubble" and (v["is_stripe"] or k.startswith("edge")):
            continue
        if kind == "stripe" and not (v["is_stripe"] and not k.startswith("edge")):
            continue
        if kind == "edge" and not k.startswith("edge"):
            continue
        if v["e"] <= 0:
            continue
        if best is None or v["e"] < best[1]["e"]:
            best = (k, v)
    return best


# ----------------------------------------------------------------------------------------------------------
# Part C: rates, coupling point, field range
# ----------------------------------------------------------------------------------------------------------
def decrement_bubble(s, area_m2, t_m):
    """The model's slab convention with one more zero mode: Gamma t = (V m^2) (S / 2 pi) e^{-S} (m t)."""
    return area_m2 * (s / (2 * math.pi)) * math.exp(-s) * t_m


def action_for_decrement(delta, area_m2, t_m):
    return brentq(lambda s: decrement_bubble(s, area_m2, t_m) - delta, 2.0, 60.0)


def site_widths(nz, ny, h, t_over_m, bcz="p"):
    """Free-field site variances in lattice units (a = 1): <phi^2> = mean_k coth(w/2T)/(2w), <pi^2> = mean_k w coth/2."""
    kz = 2 * math.pi * np.arange(nz) / nz if bcz == "p" else math.pi * np.arange(nz) / nz
    ky = 2 * math.pi * np.arange(ny) / ny
    w = np.sqrt(h ** 2 + 4 * np.sin(kz[:, None] / 2) ** 2 + 4 * np.sin(ky[None, :] / 2) ** 2)
    tl = t_over_m * h
    coth = 1.0 / np.tanh(w / (2 * tl)) if tl > 0 else np.ones_like(w)
    return float(np.sqrt((coth / (2 * w)).mean())), float(np.sqrt((w * coth / 2).mean())), float(w.max())


def n_sigma_supported(n_phi, excursion, s_phi, s_pi):
    """Sampling theorem for a digitized site: (range in phi) x (range in pi) = 2 pi N_phi. The phi range must hold
    the excursion plus n sigma on both sides and the pi range n sigma on both sides. Returns n."""
    f = lambda n: (excursion + 2 * n * s_phi) * (2 * n * s_pi) - 2 * math.pi * n_phi
    return brentq(f, 0.01, 50.0)


def main():
    out = {"potential": "U = chi^2/2 - chi^3/2 + alpha chi^4/8; E = (alpha m^2 / 2 lambda) e; lengths in 1/m_phi"}

    # ---- A: continuum table -------------------------------------------------------------------------------
    alphas = [0.0, 0.2, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.975]
    cont, cont1 = {}, {}
    rows = []
    print("A. continuum (lengths in 1/m_phi, energies in alpha m^2/(2 lambda))")
    print(" alpha  chi0   chi_t   r_half  r10    wall   e_2D    e_tw    R_tw   e_1D/L  w2_neg  L*=2pi/k  e2D/e1D")
    for al in alphas:
        d2 = droplet_2d(al)
        d1 = droplet_1d(al)
        tw = thin_wall(al)
        cont[al], cont1[al] = d2, d1
        _, ct = stationary(al)
        row = {"alpha": al, "chi0": d2["chi0"], "chi_true": ct if math.isfinite(ct) else None, "r_half": d2["r_half"],
               "r10": d2["r10"], "wall_10_90": d2["wall_10_90"], "e_2d": d2["e"], "derrick_residual": d2["derrick_residual"],
               "e_thin_wall": tw["e"], "r_thin_wall": tw["R"], "sigma_scaled": tw["sigma"],
               "dF_scaled": tw["dF"] if math.isfinite(tw["dF"]) else None,
               "e_1d_per_length": d1["e_per_length"], "omega2_neg_1d": d1["omega2_neg"], "l_star": d1["l_star"],
               "l_cross": d2["e"] / d1["e_per_length"], "stripe_half_width": d1["half_width"]}
        rows.append(row)
        print(f" {al:5.3f} {d2['chi0']:6.3f} {ct:6.2f}  {d2['r_half']:6.2f} {d2['r10']:6.2f} {d2['wall_10_90']:6.2f} "
              f"{d2['e']:7.3f} {tw['e']:7.3f} {tw['R']:6.2f}  {d1['e_per_length']:6.3f} {d1['omega2_neg']:7.3f} "
              f"{d1['l_star']:7.2f}  {d2['e'] / d1['e_per_length']:6.2f}   (Derrick {d2['derrick_residual']:+.1e})")
    out["continuum"] = rows
    # check against the closed forms at alpha = 0: 1D droplet sech^2(x/2), e = 8/15, omega^2 = -5/4
    assert abs(cont1[0.0]["e_per_length"] - 8 / 15) < 1e-6 and abs(cont1[0.0]["omega2_neg"] + 1.25) < 2e-3
    # alpha = 1 wall tension 2/3 (sigma = m^3 / 3 lambda)
    assert abs(quad(lambda c: math.sqrt(2 * U(c, 1.0)), 0, 2)[0] - 2 / 3) < 1e-9

    # ---- B: lattice saddles -------------------------------------------------------------------------------
    geoms = [("15x8 cylinder", 15, 8, "f", (0.5, 0.75, 1.0)), ("15x8 torus", 15, 8, "p", (0.5, 0.75, 1.0)),
             ("12x10 torus", 12, 10, "p", (0.5, 0.75, 1.0)), ("11x11 torus", 11, 11, "p", (0.5, 0.75, 1.0)),
             ("12x12 torus", 12, 12, "p", (0.5,)), ("16x16 torus", 16, 16, "p", (0.5,)), ("20x20 torus", 20, 20, "p", (0.5,))]
    lat_alphas = [0.0, 0.2, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]
    out["lattice"] = []
    print("\nB. lattice saddles: lowest index-1 saddle of each kind (energies in alpha m^2/(2 lambda))")
    print(" (stripe column: lowest y-uniform saddle away from an open end; U marks the uniform barrier-top state)")
    print(" geometry        a m  alpha | bubble: e   e/e_cont  chi_max  ext(z,y) far/max  w2_neg  pin    | stripe: e  n_neg | edge: e    kind")
    for (gname, nz, ny, bcz, hs) in geoms:
        for h in hs:
            for al in lat_alphas:
                res = lattice_scan(nz, ny, h, bcz, al, cont[al], cont1[al])
                b, s, e = lowest(res, "bubble"), lowest(res, "stripe"), lowest(res, "edge")
                # any stripe saddle, even if not index 1, for the record
                s_any = min((v for k, v in res.items() if v is not None and v["is_stripe"] and not k.startswith("edge")
                             and v["n_neg"] >= 1 and v["e"] > 0), key=lambda v: v["e"], default=None)
                b_all = {k: (v["e"], v["n_neg"]) for k, v in res.items()
                         if v is not None and not v["is_stripe"] and not k.startswith("edge")}
                rec = {"geometry": gname, "nz": nz, "ny": ny, "bcz": bcz, "a_mphi": h, "alpha": al,
                       "bubble": None, "stripe": None, "edge": None, "bubble_centerings": b_all}
                line = f" {gname:14s} {h:4.2f} {al:5.2f} | "
                if b is not None:
                    v = b[1]
                    rec["bubble"] = {"centering": b[0], "e": v["e"], "e_over_continuum": v["e"] / cont[al]["e"],
                                     "chi_max": v["chi_max"], "extent_z_sites": v["extent_z_sites"],
                                     "extent_y_sites": v["extent_y_sites"], "sites_above_half": v["sites_above_half"],
                                     "chi_far_over_max": v["chi_edge_frac"], "omega2_neg": v["eig_low"][0],
                                     "pinning_eig": v["eig_low"][1],
                                     "pn_barrier": (max(x[0] for x in b_all.values()) - v["e"])}
                    line += (f"{v['e']:8.3f}  {v['e'] / cont[al]['e']:6.3f}  {v['chi_max']:6.3f}   ({v['extent_z_sites']},"
                             f"{v['extent_y_sites']})   {v['chi_edge_frac']:6.3f} {v['eig_low'][0] / h ** 2:7.3f} "
                             f"{v['eig_low'][1] / h ** 2:6.3f} | ")
                else:
                    line += "   none" + " " * 52 + "| "
                if s_any is not None:
                    rec["stripe"] = {"e": s_any["e"], "n_neg": s_any["n_neg"], "chi_max": s_any["chi_max"],
                                     "uniform": s_any["is_uniform"]}
                    line += f"{s_any['e']:8.3f}   {s_any['n_neg']} {'U' if s_any['is_uniform'] else ' '} | "
                else:
                    line += "   none        | "
                if e is not None:
                    v = e[1]
                    rec["edge"] = {"kind": e[0], "e": v["e"], "is_stripe": v["is_stripe"]}
                    line += f"{v['e']:7.3f}  {e[0]}"
                out["lattice"].append(rec)
                print(line)
                sys.stdout.flush()

    # ---- B2: the 12 x 10 torus against a 24 x 24 torus at the same spacing (finite volume vs discretization) ----
    print("\nB2. 12x10 torus against a 24x24 torus at the same a m_phi (finite-volume and discretization parts)")
    print("  a m  alpha   e(12x10)  e(24x24)  e_cont   finite-vol  discretization  PN barrier/e   stripe e (index)")
    out["reference"] = []
    by_key = {(r["geometry"], r["a_mphi"], r["alpha"]): r for r in out["lattice"]}
    for h in (0.75, 1.0):
        for al in lat_alphas:
            r = by_key[("12x10 torus", h, al)]
            if r["bubble"] is None:
                continue
            big = lowest(lattice_scan(24, 24, h, "p", al, cont[al], cont1[al], robust=False), "bubble")
            eb = big[1]["e"]
            rec = {"a_mphi": h, "alpha": al, "e_12x10": r["bubble"]["e"], "e_24x24": eb, "e_cont": cont[al]["e"],
                   "finite_volume": r["bubble"]["e"] / eb - 1, "discretization": eb / cont[al]["e"] - 1,
                   "pn_over_e": r["bubble"]["pn_barrier"] / r["bubble"]["e"]}
            out["reference"].append(rec)
            print(f"  {h:4.2f} {al:5.2f}  {rec['e_12x10']:8.4f}  {eb:8.4f}  {cont[al]['e']:7.4f}   {rec['finite_volume']:+8.4f}"
                  f"    {rec['discretization']:+8.4f}      {rec['pn_over_e']:8.4f}     {r['stripe']['e']:.3f} ({r['stripe']['n_neg']})")

    # ---- C: coupling points ----------------------------------------------------------------------------------
    delta2, t_m, t_over_m, n_phi = 2.5e-3, 10.0, 1.0, 16
    print("\nC. coupling points on the periodic 12x10 lattice (T = m_phi, t = 10/m_phi, assumed decrement 2.5e-3)")
    out["points"] = []
    for (h, al) in ((1.0, 0.5), (1.0, 0.7), (1.0, 0.4), (0.75, 0.2), (0.75, 0.4)):
        r = by_key[("12x10 torus", h, al)]["bubble"]
        area = 120 * h ** 2
        s_need = action_for_decrement(delta2, area, t_m)
        lam = al * r["e"] / (2 * s_need * t_over_m)                    # lambda / m_phi
        cubic = math.sqrt(lam / (2 * al))                              # delta / m_phi^{3/2}
        scale = math.sqrt(al * h / (2 * lam))                          # lattice-unit field per unit chi
        cbar, ct = stationary(al)
        s_phi, s_pi, wmax = site_widths(12, 10, h, t_over_m)
        d = cont[al]
        m_true = math.sqrt(d2U(ct, al))
        rec = {"a_mphi": h, "alpha": al, "e_lattice": r["e"], "e_over_continuum": r["e_over_continuum"],
               "action_over_t": s_need, "lambda_over_m": lam, "cubic_over_m32": cubic,
               "sigma_tc_over_m2": 1 / (3 * lam), "decrement": decrement_bubble(s_need, area, t_m),
               "shots_factor_10pct": decrement_bubble(s_need, area, t_m) / decrement_bubble(1.1 * s_need, area, t_m),
               "decrement_at_minus_10pct": decrement_bubble(0.9 * s_need, area, t_m),
               "r_half_over_m": d["r_half"], "diameter_half_sites": 2 * d["r_half"] / h,
               "diameter_10pct_sites": 2 * d["r10"] / h, "wall_10_90_sites": d["wall_10_90"] / h,
               "short_side_sites": 10, "short_side_over_m": 10 * h,
               "sites_above_half": r["sites_above_half"], "chi_far_over_max": r["chi_far_over_max"],
               "kappa_over_m": math.sqrt(-r["omega2_neg"]) / h, "t_crossover_over_m": math.sqrt(-r["omega2_neg"]) / h / (2 * math.pi),
               "pn_barrier_over_t": by_key[("12x10 torus", h, al)]["bubble"]["pn_barrier"] / r["e"] * s_need,
               "omega_max_dt": wmax / h * 0.1, "omega_max_dt_true_vacuum": math.sqrt(wmax ** 2 - h ** 2 + (m_true * h) ** 2) / h * 0.1,
               "m_true_over_m_false": m_true,
               "phi_barrier_lat": scale * cbar, "phi_bubble_lat": scale * d["chi0"], "phi_true_lat": scale * ct,
               "site_rms_phi": s_phi, "site_rms_pi": s_pi,
               "n_sigma_bubble": n_sigma_supported(n_phi, scale * d["chi0"], s_phi, s_pi),
               "n_sigma_true_vacuum": n_sigma_supported(n_phi, scale * ct, s_phi, s_pi),
               "bubble_area_fraction": math.pi * d["r_half"] ** 2 / area}
        out["points"].append(rec)
        print(f"  a m = {h}, alpha = {al}: E_c/T = {s_need:.2f}, lambda/m = {lam:.4f}, cubic = {cubic:.3f} m^1.5, "
              f"sigma(T_c) = {rec['sigma_tc_over_m2']:.2f} m^2; e_lat/e_cont = {r['e_over_continuum']:.3f}\n"
              f"     bubble: r_half {d['r_half']:.2f}/m, diameter {rec['diameter_half_sites']:.1f} sites at half maximum, "
              f"{rec['diameter_10pct_sites']:.1f} at 10%, wall 10-90% {rec['wall_10_90_sites']:.1f} sites, short side 10 sites; "
              f"{r['sites_above_half']} sites above half; field half a period away {r['chi_far_over_max']:.3f} of the centre\n"
              f"     10% shift in E_c/T: decrement / {rec['shots_factor_10pct']:.2f}; kappa = {rec['kappa_over_m']:.2f} m, "
              f"crossover T = {rec['t_crossover_over_m']:.2f} m; PN barrier {rec['pn_barrier_over_t']:.3f} T; "
              f"omega_max dt = {rec['omega_max_dt']:.2f} ({rec['omega_max_dt_true_vacuum']:.2f} in the true vacuum, m_true = {m_true:.2f} m)\n"
              f"     field (lattice units): barrier {rec['phi_barrier_lat']:.2f}, bubble centre {rec['phi_bubble_lat']:.2f}, true vacuum "
              f"{rec['phi_true_lat']:.2f}; site rms phi {s_phi:.3f}, pi {s_pi:.3f}; N_phi = 16 holds the bubble at "
              f"{rec['n_sigma_bubble']:.1f} sigma, the true vacuum at {rec['n_sigma_true_vacuum']:.1f} sigma")
    # the current point for comparison: 15x8 cylinder, a m = 0.5, sigma = 1.32 m^2 (lambda/m = 1/(3 sigma)), wells 2 apart in chi
    lam0 = 1 / (3 * 1.32)
    s_phi, s_pi, wmax = site_widths(15, 8, 0.5, 1.0, "f")
    sc0 = math.sqrt(0.5 / (2 * lam0))
    cur = {"lambda_over_m": lam0, "phi_true_lat": 2 * sc0, "site_rms_phi": s_phi, "site_rms_pi": s_pi,
           "n_sigma_true_vacuum": n_sigma_supported(n_phi, 2 * sc0, s_phi, s_pi), "omega_max_dt": wmax / 0.5 * 0.1,
           "bubble_0p9tc_action_over_t": 0.975 * cont[0.975]["e"] / (2 * lam0 * 0.9), "bubble_0p9tc_r_half": cont[0.975]["r_half"],
           "bubble_0p9tc_thin_wall_action_over_t": math.pi * 1.32 ** 2 / (0.1 * 0.9), "bubble_0p9tc_thin_wall_radius": 1.32 / 0.1,
           "alpha_0p9tc": 1 - 0.1 * lam0}
    out["current_point"] = cur
    print(f"  current point (15x8, a m = 0.5, lambda/m = {lam0:.4f}): wells {2 * sc0:.2f} apart, site rms phi {s_phi:.3f}, pi {s_pi:.3f}, "
          f"N_phi = 16 holds both at {cur['n_sigma_true_vacuum']:.1f} sigma; omega_max dt = {cur['omega_max_dt']:.2f}; at 0.9 T_c "
          f"(alpha = {cur['alpha_0p9tc']:.3f}, table row 0.975) the droplet has r_half = {cur['bubble_0p9tc_r_half']:.1f}/m and "
          f"E_c/T = {cur['bubble_0p9tc_action_over_t']:.0f} at T = 0.9 m_phi "
          f"(thin wall: {cur['bubble_0p9tc_thin_wall_radius']:.0f}/m and {cur['bubble_0p9tc_thin_wall_action_over_t']:.0f})")
    # smallest periodic length at which a bubble exists as a saddle distinct from the stripe
    out["l_star_min_over_m"] = min(r["l_star"] for r in rows)
    print(f"\nsmallest L* over the family: {out['l_star_min_over_m']:.2f}/m_phi (alpha = 0; exact 2 pi / sqrt(5/4) = {2 * math.pi / math.sqrt(1.25):.3f})")
    # ---- D: the 2028 lattice (6^2 at a m_phi = 0.5, 3/m_phi a side): vacuum decay, three Euclidean dimensions ----
    print("\nD. 2028 check: vacuum-decay actions in units of alpha m / (2 lambda) on a periodic L x L lattice")
    out["vacuum_2028"] = []
    for al in (0.0, 0.5, 0.8):
        b3 = droplet_radial(al, 3)
        b2 = droplet_radial(al, 2)
        e1 = cont1[al]["e_per_length"]
        mu_b = math.sqrt(-d2U(stationary(al)[0], al))
        rec = {"alpha": al, "s_o3": b3["e"], "r_half_o3": b3["r_half"], "tube_per_length": b2["e"],
               "tube_omega2_neg": b2["omega2_neg"], "l_localized_exists": cont1[al]["l_star"],
               "l_uniform_is_index1_below": 2 * math.pi / mu_b, "uniform_per_area": e1}
        for L in (3.0, 6.0):
            rec[f"L{L:g}"] = {"uniform": L * L * e1, "tube": L * b2["e"], "o3": b3["e"]}
        out["vacuum_2028"].append(rec)
        print(f"  alpha {al}: below L = {rec['l_localized_exists']:.2f}/m the spatially uniform path is the only saddle, "
              f"action {e1:.3f} L^2. O(3) bounce {b3['e']:.2f} (r_half {b3['r_half']:.2f}/m), tube {b2['e']:.3f} L. "
              f"At L = 3/m: uniform {9 * e1:.2f} against O(3) {b3['e']:.2f}; at 6/m: uniform {36 * e1:.2f}, tube "
              f"{6 * b2['e']:.2f}, O(3) {b3['e']:.2f}")
    Path(__file__).with_name("bubble_results.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
