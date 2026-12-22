#!/usr/bin/env python3
"""Interacting condensate c = (1/V_F) Re Tr M^-1 of the Ch. 4 2033 row, computed on quenched SU(3) links.

Card R4-ch04-N10, item 2, 2026-12-21. The model carried condensate_interacting_2033 = 0.08 from a shot audit
that is no longer on disk. This script computes c in the model's own units on the model's own lattice.
Since card R4-ch04-N10-F2 (accepted 2026-12-22) the model takes c_mean of the beta = 5.85 output for that field.

What is computed
    Gauge field   SU(3) Wilson plaquette action, quenched, 8^3 x 16, periodic. Cabibbo-Marinari heatbath
                  (Kennedy-Pendleton) with overrelaxation, cold start.
    Spacing       set by beta through the r0 interpolation of Necco and Sommer (hep-lat/0108008, Eq. 2.6),
                  r0 = 0.5 fm: beta = 5.85 is a = 0.123 fm, beta = 5.75 is a = 0.152 fm.
    Fermions      the model's matrix, M = am + A, A = (1/2) sum_mu eta_mu(x) [U_mu(x) d(x+mu,y) - U_mu(x-mu)^dag
                  d(x-mu,y)], thin links, antiperiodic in time. This is the matrix the chapter block-encodes
                  (estimates/ch04_hybrid_lqcd.py, free_condensate and staggered_M of the tests, with links).
    Spectrum      A is anti-Hermitian and couples even to odd sites, A = [[0, B], [-B^dag, 0]]. The singular
                  values s_i of B give every eigenvalue of M, am +- i s_i, and every singular value of M,
                  sigma_i = sqrt(am^2 + s_i^2), each twice. B is 12288 x 12288 and sparse (24 entries per row).
    Condensate    c = (am / n) Tr (am^2 + B B^dag)^-1 with n = 12288. The lowest modes of B B^dag are found by
                  Chebyshev-filtered subspace iteration and summed exactly. The rest of the
                  trace is a noise estimate (Z4 noise projected off the low modes), with its statistical error
                  stored per configuration.
    Outputs       c, the largest singular value of M (against the norm bound 4 + am the model uses), and the
                  number of singular values of M below Lambda (the Banks-Casher mode number), which is exact.

What it is not
    The 2033 row names an N_f = 2+1 ensemble. These links are quenched. Sea quarks are absent, so the result is
    an estimate of the interacting value, not the value on the ensemble the row names. The links are thin, as
    in the model's matrix. The cited MILC ensembles use the HISQ operator.

Run (one thread each. The two stored runs took about 13 minutes each on a loaded workstation)
    python quenched_condensate.py --selftest
    OMP_NUM_THREADS=1 python quenched_condensate.py --beta 5.85 --low 128 --seed 20261221 --out quenched_condensate_b585.json
    OMP_NUM_THREADS=1 python quenched_condensate.py --beta 5.75 --low 192 --seed 20261222 --out quenched_condensate_b575.json
The selftest compares the sparse path with the dense singular value decomposition on 4^3 x 8.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
import time

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl

DIMS = (8, 8, 8, 16)            # x0, x1, x2 spatial, x3 time
SUBGROUPS = ((0, 1), (0, 2), (1, 2))
CUT = 1.3                       # filter cut of the low-mode solver, in units of the largest singular value needed


# --------------------------------------------------------------------------- gauge field
def cold(dims):
    u = np.zeros((4,) + tuple(dims) + (3, 3), complex)
    u[..., 0, 0] = u[..., 1, 1] = u[..., 2, 2] = 1.0
    return u


def dag(m):
    return np.conj(np.swapaxes(m, -1, -2))


def staples(u, mu):
    """Sum over nu != mu of the two staples of U_mu(x), so that S = -(beta/3) Re Tr [U_mu(x) A(x)]."""
    a = np.zeros_like(u[mu])
    for nu in range(4):
        if nu == mu:
            continue
        u_nu_xpmu = np.roll(u[nu], -1, axis=mu)
        u_mu_xpnu = np.roll(u[mu], -1, axis=nu)
        a += u_nu_xpmu @ dag(u_mu_xpnu) @ dag(u[nu])
        u_nu_xmnu = np.roll(u[nu], 1, axis=nu)
        u_mu_xmnu = np.roll(u[mu], 1, axis=nu)
        u_nu_xmnu_pmu = np.roll(u_nu_xmnu, -1, axis=mu)
        a += dag(u_nu_xmnu_pmu) @ dag(u_mu_xmnu) @ u_nu_xmnu
    return a


def parity_mask(dims):
    idx = np.indices(dims)
    return idx.sum(axis=0) % 2


def kp_x0(alpha, rng):
    """Kennedy-Pendleton: x0 with density sqrt(1 - x0^2) exp(alpha x0) on [-1, 1]."""
    x0 = np.empty_like(alpha)
    todo = np.ones(alpha.shape, bool)
    while todo.any():
        n = int(todo.sum())
        al = alpha[todo]
        r1, r2, r3, r4 = (1.0 - rng.random(n) for _ in range(4))
        delta = -(np.log(r1) + np.cos(2 * np.pi * r2) ** 2 * np.log(r3)) / al
        ok = r4 * r4 <= 1.0 - 0.5 * delta
        pos = np.flatnonzero(todo)
        x0[pos[ok]] = 1.0 - delta[ok]
        todo[pos[ok]] = False
    return x0


def su2_update(w, i, j, beta, rng, heatbath):
    """SU(2) element g (as a0..a3) for the (i, j) subgroup of W = U A, heatbath or overrelaxation."""
    a0 = 0.5 * (w[:, i, i] + w[:, j, j]).real
    a3 = 0.5 * (w[:, i, i] - w[:, j, j]).imag
    a1 = 0.5 * (w[:, i, j] + w[:, j, i]).imag
    a2 = 0.5 * (w[:, i, j] - w[:, j, i]).real
    k = np.sqrt(a0 * a0 + a1 * a1 + a2 * a2 + a3 * a3)
    v0, v1, v2, v3 = a0 / k, -a1 / k, -a2 / k, -a3 / k          # v^-1
    if heatbath:
        x0 = kp_x0(2.0 * beta * k / 3.0, rng)
        r = np.sqrt(np.maximum(0.0, 1.0 - x0 * x0))
        ct = 2.0 * rng.random(len(k)) - 1.0
        st = np.sqrt(np.maximum(0.0, 1.0 - ct * ct))
        ph = 2.0 * np.pi * rng.random(len(k))
        x1, x2, x3 = r * st * np.cos(ph), r * st * np.sin(ph), r * ct
    else:
        x0, x1, x2, x3 = v0, v1, v2, v3                             # g = v^-1 v^-1
    # g = x v^-1 as 2x2 matrices [[a0 + i a3, a2 + i a1], [-a2 + i a1, a0 - i a3]]
    xa, xb = x0 + 1j * x3, x2 + 1j * x1
    va, vb = v0 + 1j * v3, v2 + 1j * v1
    g11 = xa * va - xb * np.conj(vb)
    g12 = xa * vb + xb * np.conj(va)
    return g11, g12


def apply_left(m, i, j, g11, g12):
    """m -> G m with G the SU(2) element embedded in rows (i, j)."""
    ri, rj = m[:, i, :].copy(), m[:, j, :].copy()
    m[:, i, :] = g11[:, None] * ri + g12[:, None] * rj
    m[:, j, :] = -np.conj(g12)[:, None] * ri + np.conj(g11)[:, None] * rj


def sweep(u, beta, rng, par, heatbath):
    for mu in range(4):
        for p in (0, 1):
            sel = par == p
            a = staples(u, mu)[sel]
            um = u[mu][sel]
            w = um @ a
            for i, j in SUBGROUPS:
                g11, g12 = su2_update(w, i, j, beta, rng, heatbath)
                apply_left(um, i, j, g11, g12)
                apply_left(w, i, j, g11, g12)
            u[mu][sel] = um


def reunitarize(u):
    a, b = u[..., 0, :], u[..., 1, :]
    a = a / np.linalg.norm(a, axis=-1, keepdims=True)
    b = b - np.sum(np.conj(a) * b, axis=-1, keepdims=True) * a
    b = b / np.linalg.norm(b, axis=-1, keepdims=True)
    u[..., 0, :], u[..., 1, :] = a, b
    u[..., 2, :] = np.conj(np.cross(a, b))


def plaquette(u):
    tot, n = 0.0, 0
    for mu in range(4):
        for nu in range(mu + 1, 4):
            p = u[mu] @ np.roll(u[nu], -1, axis=mu) @ dag(np.roll(u[mu], -1, axis=nu)) @ dag(u[nu])
            tot += np.trace(p, axis1=-2, axis2=-1).real.mean() / 3.0
            n += 1
    return tot / n


def a_fm(beta, r0_fm=0.5):
    """Necco and Sommer, hep-lat/0108008 Eq. 2.6, valid for 5.7 <= beta <= 6.92."""
    x = beta - 6.0
    return r0_fm * math.exp(-1.6804 - 1.7331 * x + 0.7849 * x * x - 0.4428 * x ** 3)


# --------------------------------------------------------------------------- staggered matrix
def hopping_sparse(u, row_parity=0):
    """B: rows even sites, columns odd sites, of A = (1/2) sum_mu eta_mu [U d(x+mu) - U^dag(x-mu) d(x-mu)],
    antiperiodic in x3, as a sparse (n_even 3) x (n_odd 3) matrix. row_parity = 1 gives the odd-even block,
    which the selftest checks to be -B^dag."""
    dims = u.shape[1:5]
    idx = np.indices(dims)
    par = idx.sum(axis=0) % 2
    rank = np.zeros(dims, int)
    rank[par == 0] = np.arange(int((par == 0).sum()))
    rank[par == 1] = np.arange(int((par == 1).sum()))
    n = int((par == 0).sum())
    ev = par == row_parity
    rows = rank[ev]
    col3 = np.arange(3)
    ri, ci, data = [], [], []
    for mu in range(4):
        eta = (-1.0) ** idx[:mu].sum(axis=0) if mu else np.ones(dims)
        fwd_sign = np.ones(dims)
        bwd_sign = np.ones(dims)
        if mu == 3:
            fwd_sign[..., dims[3] - 1] = -1.0          # the hop x3 = Lt-1 -> 0 crosses the boundary
            bwd_sign[..., 0] = -1.0                    # the hop x3 = 0 -> Lt-1 crosses it too
        col_f = np.roll(rank, -1, axis=mu)             # rank of x + mu
        col_b = np.roll(rank, 1, axis=mu)              # rank of x - mu
        u_b = dag(np.roll(u[mu], 1, axis=mu))          # U_mu(x - mu)^dag
        cf = (0.5 * eta * fwd_sign)[ev]
        cb = (0.5 * eta * bwd_sign)[ev]
        for cols, blocks in ((col_f[ev], cf[:, None, None] * u[mu][ev]), (col_b[ev], -cb[:, None, None] * u_b[ev])):
            ri.append(np.broadcast_to(3 * rows[:, None, None] + col3[None, :, None], blocks.shape).ravel())
            ci.append(np.broadcast_to(3 * cols[:, None, None] + col3[None, None, :], blocks.shape).ravel())
            data.append(blocks.ravel())
    return sp.csr_matrix((np.concatenate(data), (np.concatenate(ri), np.concatenate(ci))), shape=(3 * n, 3 * n))


def hopping_block(u, row_parity=0):
    """The same block as a dense matrix (small lattices, selftest)."""
    return hopping_sparse(u, row_parity).toarray()


def cg(bs, bh, am, rhs, tol):
    """Conjugate gradient for (am^2 + B B^dag) x = rhs, one system per column of rhs."""
    x = np.zeros_like(rhs)
    r = rhs.copy()
    p = r.copy()
    rr = np.sum(np.abs(r) ** 2, axis=0)
    stop = tol * tol * rr
    for it in range(20000):
        ap = am * am * p + bs @ (bh @ p)
        alpha = rr / np.maximum(np.sum(np.conj(p) * ap, axis=0).real, 1e-300)
        x += alpha * p
        r -= alpha * ap
        rr_new = np.sum(np.abs(r) ** 2, axis=0)
        if np.all(rr_new <= stop):
            return x
        p = r + (rr_new / np.maximum(rr, 1e-300)) * p
        rr = rr_new
    raise RuntimeError("conjugate gradient did not converge")


def low_modes(bs, k, s_need, start=None, sweeps=8, tol=1e-9):
    """Eigenpairs of H = B B^dag at the bottom of its spectrum, by Chebyshev-filtered subspace iteration on a
    block of k vectors. The filter is T_degree of the map that sends [cut^2, top of the spectrum] to [-1, 1],
    cut = CUT s_need. The degree is set so that an eigenvalue at zero is amplified by 1e10 per sweep, which
    leaves more than 1e5 at s_need^2. Each sweep ends with a Rayleigh-Ritz step. Returns the Ritz values,
    vectors and residual norms, ascending. The caller grows the block until it reaches past the cut."""
    n = bs.shape[0]
    bh = bs.conj().T.tocsr()
    h = spl.LinearOperator((n, n), matvec=lambda z: bs @ (bh @ z), dtype=complex)
    top = 1.05 * float(spl.eigsh(h, k=1, which="LA", tol=1e-3, return_eigenvectors=False)[0])
    lo = (CUT * s_need) ** 2
    c0, c1 = 2.0 / (top - lo), (top + lo) / (top - lo)
    degree = max(2, int(math.acosh(1e10) / math.acosh(c1)))
    rng = np.random.default_rng(7)
    v = rng.normal(size=(n, k)) + 1j * rng.normal(size=(n, k))
    if start is not None:                                        # a smaller block from an earlier call
        v[:, :start.shape[1]] = start
    for it in range(sweeps):
        v, _ = np.linalg.qr(v)
        t0, t1 = v, c0 * (bs @ (bh @ v)) - c1 * v
        for _ in range(degree - 1):
            t0, t1 = t1, 2.0 * (c0 * (bs @ (bh @ t1)) - c1 * t1) - t0
        v, _ = np.linalg.qr(t1)
        hv = bs @ (bh @ v)
        w, y = np.linalg.eigh(v.conj().T @ hv)
        v, hv = v @ y, hv @ y
        res = np.linalg.norm(hv - v * w, axis=0)
        need = np.sqrt(np.maximum(w, 0.0)) < s_need
        if it >= 1 and (not need.any() or res[need].max() < tol):
            break
    return np.maximum(w, 0.0), v, res


def sparse_summary(bs, am, lambdas, k, n_noise, rng):
    """c, the mode numbers and the largest singular value of M from the sparse block B."""
    n = bs.shape[0]
    bh = bs.conj().T.tocsr()
    s_need = 1.05 * max(lambdas)
    v = None
    while True:
        w, v, res = low_modes(bs, k, s_need, v)
        if math.sqrt(w[-1]) > CUT * s_need or k >= n // 4:       # the block reaches past the filter cut
            break
        k *= 2
    need = np.sqrt(w) < s_need
    if need.any() and res[need].max() > 1e-8:
        raise RuntimeError("low modes did not converge")
    keep = res < 1e-7                                            # only converged vectors are deflated
    w, v = w[keep], v[:, keep]
    sig = np.sqrt(am * am + w)
    s = np.sqrt(w)
    eta = (rng.integers(0, 2, (n, n_noise)) * 2 - 1 + 1j * (rng.integers(0, 2, (n, n_noise)) * 2 - 1)) / math.sqrt(2.0)
    eta = eta - v @ (v.conj().T @ eta)                           # noise off the low modes
    x = cg(bs, bh, am, eta, 1e-9)
    t = np.sum(np.conj(eta) * x, axis=0).real                    # each estimates the trace off the low modes
    low = float(np.sum(1.0 / (am * am + w)))
    h = spl.LinearOperator((n, n), matvec=lambda z: bs @ (bh @ z), dtype=complex)
    w_max = float(spl.eigsh(h, k=1, which="LA", tol=1e-8, return_eigenvectors=False)[0])
    return {
        "c": float(am / n * (low + t.mean())),
        "c_noise_error": float(am / n * t.std(ddof=1) / math.sqrt(n_noise)),
        "c_low_mode_part": float(am / n * low),
        "low_modes_deflated": int(keep.sum()), "block_size": int(k),
        "low_mode_residual": float(res[need].max()) if need.any() else 0.0, "noise_vectors": int(n_noise),
        "sigma_max": float(math.sqrt(am * am + w_max)),
        "s_min": float(s[0]), "mode_numbers_exact_below": float(s_need),
        "lowest_singular_values_of_B": [float(z) for z in s[s < s_need]],
        "modes_below": {f"{lam:g}": int(2 * np.count_nonzero(sig < lam)) for lam in lambdas},
        "modes_below_hopping_only": {f"{lam:g}": int(2 * np.count_nonzero(s < lam)) for lam in lambdas},
    }


def spectrum_summary(s, am, lambdas):
    sig2 = am * am + s * s
    sig = np.sqrt(sig2)
    out = {
        "c": float(np.mean(am / sig2)),
        "mean_am_over_sigma": float(np.mean(am / sig)),
        "sigma_max": float(sig.max()),
        "s_min": float(s.min()),
        "s_max": float(s.max()),
        "modes_below": {f"{lam:g}": int(2 * np.count_nonzero(sig < lam)) for lam in lambdas},
        "modes_below_hopping_only": {f"{lam:g}": int(2 * np.count_nonzero(s < lam)) for lam in lambdas},
    }
    return out


def free_c(dims, am):
    """Free value by plane waves, as estimates.ch04_hybrid_lqcd.free_condensate."""
    ls, lt = dims[0], dims[3]
    sp = np.sin(2 * np.pi * np.arange(ls) / ls) ** 2
    st = np.sin(np.pi * (2 * np.arange(lt) + 1) / lt) ** 2
    q = sp[:, None, None, None] + sp[None, :, None, None] + sp[None, None, :, None] + st[None, None, None, :]
    return float(np.mean(am / (am * am + q)))


# --------------------------------------------------------------------------- drivers
def selftest():
    """Free field through the full fermion path on a small lattice, and the plaquette at beta = 6.0."""
    dims = (4, 4, 4, 8)
    u = cold(dims)
    s = np.linalg.svd(hopping_block(u), compute_uv=False)
    c = spectrum_summary(s, 0.04, (0.1,))["c"]
    ref = free_c(dims, 0.04)
    print(f"free field {dims}: c from the SVD of B = {c:.10f}, plane waves = {ref:.10f}")
    assert abs(c - ref) < 1e-10
    rng = np.random.default_rng(1)
    par = parity_mask(dims)
    for it in range(60):
        sweep(u, 6.0, rng, par, True)
        sweep(u, 6.0, rng, par, False)
    reunitarize(u)
    ps = []
    for it in range(40):
        sweep(u, 6.0, rng, par, True)
        sweep(u, 6.0, rng, par, False)
        ps.append(plaquette(u))
    p = float(np.mean(ps))
    print(f"plaquette at beta = 6.0 on {dims}: {p:.4f} (the check is 0.584 to 0.604, about the commonly quoted "
          f"0.594, which was not checked against a source for this record)")
    assert abs(p - 0.5937) < 0.01
    # on the thermalized links: A is anti-Hermitian, and the spectrum of B is gauge invariant
    b = hopping_block(u)
    assert np.abs(hopping_block(u, 1) + dag(b)).max() < 1e-12
    s0 = np.linalg.svd(b, compute_uv=False)
    g = cold(dims)[0]
    h = rng.normal(size=dims + (3, 3)) + 1j * rng.normal(size=dims + (3, 3))
    q, r = np.linalg.qr(h)
    q = q * (np.diagonal(r, axis1=-2, axis2=-1) / np.abs(np.diagonal(r, axis1=-2, axis2=-1)))[..., None, :]
    g = q / np.linalg.det(q)[..., None, None] ** (1.0 / 3.0)
    ug = np.array([g @ u[mu] @ dag(np.roll(g, -1, axis=mu)) for mu in range(4)])
    s1 = np.linalg.svd(hopping_block(ug), compute_uv=False)
    print(f"gauge invariance of the singular values of B: max change {np.abs(s0 - s1).max():.1e}, "
          f"plaquette change {abs(plaquette(ug) - plaquette(u)):.1e}")
    assert np.abs(s0 - s1).max() < 1e-10
    # the sparse path of the stored run against the dense singular values, on the same links
    am, lams = 0.04, (0.15, 0.25)
    ref = spectrum_summary(s0, am, lams)
    got = sparse_summary(hopping_sparse(u), am, lams, 24, 48, np.random.default_rng(3))
    low = np.array(got["lowest_singular_values_of_B"])
    d_low = float(np.abs(low - np.sort(s0)[:len(low)]).max())
    print(f"sparse path: lowest {len(low)} singular values agree with the dense ones to {d_low:.1e}, c = {got['c']:.5f} "
          f"+- {got['c_noise_error']:.5f} against the exact {ref['c']:.5f}, sigma_max {got['sigma_max']:.6f} against "
          f"{ref['sigma_max']:.6f}, modes {got['modes_below']} against {ref['modes_below']}")
    assert d_low < 1e-7 and abs(got["sigma_max"] - ref["sigma_max"]) < 1e-6
    assert len(low) == int(np.count_nonzero(s0 < got["mode_numbers_exact_below"]))
    assert abs(got["c"] - ref["c"]) < 5 * got["c_noise_error"] + 1e-12
    assert got["modes_below"] == ref["modes_below"]
    dev = np.abs(u @ dag(u) - np.eye(3)).max()
    det = np.abs(np.linalg.det(u) - 1.0).max()
    print(f"unitarity defect {dev:.1e}, determinant defect {det:.1e}")
    assert dev < 1e-10 and det < 1e-10
    print("selftest passed")


def run(betas, ncfg, n_therm, n_sep, n_or, am, lambdas, seed, out, k_low, n_noise):
    res = {"card": "R4-ch04-N10 item 2, 2026-12-21",
           "command": "OMP_NUM_THREADS=1 python quenched_condensate.py " + " ".join(sys.argv[1:]),
           "lattice": list(DIMS), "am": am, "action": "SU(3) Wilson plaquette, quenched",
           "update": f"1 heatbath + {n_or} overrelaxation per sweep, cold start, {n_therm} thermalization sweeps, "
                     f"{n_sep} sweeps between configurations", "seed": seed,
           "fermion_matrix": "M = am + (1/2) sum_mu eta_mu [U d(x+mu) - U^dag(x-mu) d(x-mu)], thin links, "
                             "antiperiodic in time",
           "method": f"c = (am / n) Tr (am^2 + B B^dag)^-1: the lowest modes exactly (Chebyshev-filtered subspace iteration, block of "
                     f"{k_low}), the rest from {n_noise} Z4 noise vectors projected off them. Mode numbers are exact.",
           "scale": "a from r0 = 0.5 fm and hep-lat/0108008 Eq. 2.6",
           "free_c": free_c(DIMS, am), "ensembles": []}
    par = parity_mask(DIMS)
    for ib, beta in enumerate(betas):
        rng = np.random.default_rng(seed + ib)
        u = cold(DIMS)
        t0 = time.time()
        for it in range(n_therm):
            sweep(u, beta, rng, par, True)
            for _ in range(n_or):
                sweep(u, beta, rng, par, False)
            if it % 50 == 49:
                reunitarize(u)
        print(f"beta {beta}: thermalized, plaquette {plaquette(u):.4f} ({time.time() - t0:.0f} s)", flush=True)
        ens = {"beta": beta, "a_fm_r0": a_fm(beta), "configurations": []}
        for k in range(ncfg):
            for it in range(n_sep):
                sweep(u, beta, rng, par, True)
                for _ in range(n_or):
                    sweep(u, beta, rng, par, False)
            reunitarize(u)
            plq = plaquette(u)
            row = {"plaquette": float(plq), **sparse_summary(hopping_sparse(u), am, lambdas, k_low, n_noise, rng)}
            ens["configurations"].append(row)
            print(f"beta {beta} cfg {k}: plaq {plq:.4f} c {row['c']:.5f} +- {row['c_noise_error']:.5f} sigma_max "
                  f"{row['sigma_max']:.4f} modes {row['modes_below']} deflated {row['low_modes_deflated']} "
                  f"({time.time() - t0:.0f} s)", flush=True)
        cs = np.array([r["c"] for r in ens["configurations"]])
        ens["c_mean"] = float(cs.mean())
        ens["c_std_over_configurations"] = float(cs.std(ddof=1)) if ncfg > 1 else None
        ens["c_error_of_mean"] = float(cs.std(ddof=1) / math.sqrt(ncfg)) if ncfg > 1 else None
        ens["c_over_free_c"] = float(cs.mean() / res["free_c"])
        ens["plaquette_mean"] = float(np.mean([r["plaquette"] for r in ens["configurations"]]))
        ens["sigma_max_mean"] = float(np.mean([r["sigma_max"] for r in ens["configurations"]]))
        ens["sigma_max_largest"] = float(np.max([r["sigma_max"] for r in ens["configurations"]]))
        for key in ("modes_below", "modes_below_hopping_only"):
            ens[key + "_mean"] = {f"{lam:g}": float(np.mean([r[key][f"{lam:g}"] for r in ens["configurations"]]))
                                  for lam in lambdas}
        ens["seconds"] = round(time.time() - t0)
        res["ensembles"].append(ens)
        with open(out, "w") as f:
            json.dump(res, f, indent=1)
    print("wrote", out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--beta", type=float, nargs="+", default=[5.85])
    ap.add_argument("--ncfg", type=int, default=3)
    ap.add_argument("--therm", type=int, default=150)
    ap.add_argument("--sep", type=int, default=40)
    ap.add_argument("--n-or", type=int, default=3)
    ap.add_argument("--am", type=float, default=0.04)
    ap.add_argument("--lambdas", type=float, nargs="+", default=[0.10, 0.15])
    ap.add_argument("--seed", type=int, default=20261221)
    ap.add_argument("--low", type=int, default=48, help="low modes treated exactly (doubled until past every Lambda)")
    ap.add_argument("--noise", type=int, default=32, help="noise vectors for the rest of the trace")
    ap.add_argument("--out", default="quenched_condensate_b585.json")
    a = ap.parse_args()
    if a.selftest:
        selftest()
    else:
        run(a.beta, a.ncfg, a.therm, a.sep, a.n_or, a.am, a.lambdas, a.seed, a.out, a.low, a.noise)
