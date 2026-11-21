"""Ch. 9 emulations small enough to run inside the tests (numpy, imported inside the functions).

Not a chapter model: estimates/ch09_chiral_gauge.py carries the emulated values as Stated constants with the script and
output file they come from, and tests/test_ch09_chiral_gauge.py reruns these functions and compares. Two calculations:

  SLAB (2028 benchmark). The free 2+1D Wilson Hamiltonian of Kaplan-Sen (arxiv_2312_04012 eq. (e1)),
      H = gamma_0 ( sum_mu gamma_mu nabla_mu + M + (r/2) nabla^2 ),  gamma_0 = s3, gamma_1 = s1, gamma_2 = s2,
  on a ring of L sites (antiperiodic) times W open rows; the classical U(1) field is the phase exp(i q theta / L) on the
  ring links of chosen rows. The counted circuit is emulated exactly: a Slater determinant (2 L W modes, L W fermions)
  evolved by n sweeps of five layers of commuting terms (on-site, x-even, x-odd, y-even, y-odd), the order alternating
  from sweep to sweep (second order), theta held at its sweep-midpoint value of a sin^2 ramp. Ported from
  applications/ch09_chiral_gauge/inflow_2028/slabv.py (the verifyS check, 2026-11-21) without change of method.

  LADDER CALIBRATION (2033 target). The single-particle hops of the 3-4-5-0 ladder (NEWREF arXiv:2202.12355,
  arxiv_2610_42103: t1 e^{i pi/4} nearest neighbour along the arrows, +-t2 diagonals) on Lx x Ly, from
  applications/ch09_chiral_gauge/ladder_2033/ladder.py. Two calculations of the stiffness count R = 2 pi omega^2 / (e^2 v):
    calib_static   two q = 1 flavors of opposite Chern number, a bilinear mass m on row B (a solvable gapped mirror),
                   R from the curvature of the ground-state energy in the holonomy (calib_mass.py)
    ehrenfest      three flavors (3, 4, 5) with a classical holonomy theta(t) and Gaussian fermions, R from the fitted
                   frequency of E(t) (ehrenfest.py)
"""

from __future__ import annotations

import math
from functools import lru_cache

# --------------------------------------------------------------------------- #
# Slab (2028)
# --------------------------------------------------------------------------- #

ORDER = ("on", "xe", "xo", "ye", "yo")
TWO_PI = 2 * math.pi


def _pauli():
    import numpy as np
    s0 = np.eye(2, dtype=complex)
    s1 = np.array([[0, 1], [1, 0]], complex)
    s2 = np.array([[0, -1j], [1j, 0]], complex)
    s3 = np.array([[1, 0], [0, -1]], complex)
    return s0, s1, s2, s3


def _shift_ring(L, W, a_rows, parity=None, bc=-1.0):
    """T1: (T1 psi)(x, s) = U_1(x, s) psi(x+1, s); site n = s L + x; parity keeps links from even / odd x."""
    import numpy as np
    T = np.zeros((L * W, L * W), complex)
    for s in range(W):
        for x in range(L):
            if parity is not None and x % 2 != parity:
                continue
            T[s * L + x, s * L + (x + 1) % L] = np.exp(1j * a_rows[s]) * (bc if x == L - 1 else 1.0)
    return T


def _shift_rows(L, W, parity=None):
    """T2: (T2 psi)(x, s) = psi(x, s+1), open."""
    import numpy as np
    T = np.zeros((L * W, L * W), complex)
    for s in range(W - 1):
        if parity is not None and s % 2 != parity:
            continue
        for x in range(L):
            T[s * L + x, (s + 1) * L + x] = 1.0
    return T


def slab_pieces(L, W, a_rows, M=1.0, r=1.0, hop=1.0):
    """The five commuting layers: forward hop s3 (s_mu + r)/2, on-site s3 (M - 2r); mode index 2 n + alpha."""
    import numpy as np
    s0, s1, s2, s3 = _pauli()
    out = {"on": np.kron(np.eye(L * W), (M - 2 * r) * s3)}
    for name, T, g in (("xe", _shift_ring(L, W, a_rows, 0), s1), ("xo", _shift_ring(L, W, a_rows, 1), s1),
                       ("ye", _shift_rows(L, W, 0), s2), ("yo", _shift_rows(L, W, 1), s2)):
        K = hop * np.kron(T, s3 @ (g + r * s0) / 2)
        out[name] = K + K.conj().T
    return out


def slab_h(L, W, a_rows, M=1.0, r=1.0, hop=1.0):
    return sum(slab_pieces(L, W, a_rows, M, r, hop).values())


def slab_h_literal(L, W, a_rows, M=1.0, r=1.0):
    """The same Hamiltonian assembled literally as s3 (s_mu d_mu + M + r/2 Lap), for a cross-check."""
    import numpy as np
    s0, s1, s2, s3 = _pauli()
    T1, T2 = _shift_ring(L, W, a_rows), _shift_rows(L, W)
    N = L * W
    d1, d2 = (T1 - T1.conj().T) / 2, (T2 - T2.conj().T) / 2
    lap = T1 + T1.conj().T + T2 + T2.conj().T - 4 * np.eye(N)
    D = np.kron(d1, s1) + np.kron(d2, s2) + np.kron(M * np.eye(N) + 0.5 * r * lap, s0)
    return np.kron(np.eye(N), s3) @ D


def slab_ground(L, W, M=1.0, r=1.0, hop=1.0):
    """The filled lower band at theta = 0: L W fermions in 2 L W modes."""
    import numpy as np
    e, v = np.linalg.eigh(slab_h(L, W, np.zeros(W), M, r, hop))
    return v[:, :L * W].astype(complex), e


def _uexp(h, t):
    import numpy as np
    e, v = np.linalg.eigh(h)
    return (v * np.exp(-1j * t * e)) @ v.conj().T


def ramp(x, shape="sin2"):
    x = min(max(x, 0.0), 1.0)
    if shape == "sin2":
        return math.sin(0.5 * math.pi * x) ** 2
    if shape == "linear":
        return x
    if shape == "smooth":
        return x ** 3 * (10 - 15 * x + 6 * x ** 2)
    raise ValueError(shape)


def _a_of(qtheta, L, W, rows):
    import numpy as np
    a = np.zeros(W)
    a[list(rows)] = qtheta / L
    return a


def slab_trotter(phi, L, W, qth_max, rows, n, dt, M=1.0, r=1.0, hop=1.0, shape="sin2", alternate=True, hold=0,
                 order=ORDER):
    """The counted circuit: n sweeps of the five layers, alternating order, theta at the sweep midpoint; then `hold`
    sweeps at the final theta."""
    cache = {}
    for k in range(n + hold):
        th = qth_max * ramp((k + 0.5) / n, shape) if k < n else qth_max
        P = slab_pieces(L, W, _a_of(th, L, W, rows), M, r, hop)
        seq = order if (k % 2 == 0 or not alternate) else order[::-1]
        for name in seq:
            key = (name, round(th, 12)) if name in ("xe", "xo") else name
            if key not in cache:
                cache[key] = _uexp(P[name], dt)
            phi = cache[key] @ phi
    return phi


def slab_exact(phi, L, W, qth_max, rows, n, dt, M=1.0, r=1.0, shape="sin2", sub=40, piecewise=False, hold=0):
    """Reference evolution with the full H: piecewise=True holds theta over each sweep (the circuit's schedule), so the
    difference to slab_trotter is the splitting error alone; piecewise=False ramps theta(t) with `sub` substeps."""
    T = n * dt
    for k in range(n + hold):
        if piecewise or k >= n:
            th = qth_max * ramp((k + 0.5) / n, shape) if k < n else qth_max
            phi = _uexp(slab_h(L, W, _a_of(th, L, W, rows), M, r), dt) @ phi
        else:
            h = dt / sub
            for j in range(sub):
                th = qth_max * ramp((k * dt + (j + 0.5) * h) / T, shape)
                phi = _uexp(slab_h(L, W, _a_of(th, L, W, rows), M, r), h) @ phi
    return phi


def slab_rows(phi, L, W):
    """<N_s> for each row."""
    import numpy as np
    return (np.abs(phi) ** 2).reshape(W, L, 2, -1).sum((1, 2, 3))


def slab_row_variance(phi, L, W, weights):
    """Variance of sum_s w_s N_s in the Slater determinant (Wick): sum_ab w_a w_b (C_ab delta_ab - |C_ab|^2)."""
    import numpy as np
    C = phi @ phi.conj().T
    w = np.repeat(np.repeat(np.asarray(weights, float), L), 2)
    return float((w ** 2 * np.diag(C).real).sum() - (w[:, None] * w[None, :] * np.abs(C) ** 2).sum())


def slab_run(L=16, W=4, rows=(0, 1), n=20, dt=0.25, M=1.0, r=1.0, qth=TWO_PI, mode="trotter", shape="sin2", hold=0,
             alternate=True, hop=1.0):
    """(row changes from the theta = 0 ground state, final determinant). mode: trotter | pw (exact, theta piecewise) |
    ex (exact, continuous ramp)."""
    p0, _ = slab_ground(L, W, M, r, hop)
    if mode == "trotter":
        p = slab_trotter(p0, L, W, qth, rows, n, dt, M, r, hop, shape, alternate=alternate, hold=hold)
    elif mode == "pw":
        p = slab_exact(p0, L, W, qth, rows, n, dt, M, r, shape, piecewise=True, hold=hold)
    elif mode == "ex":
        p = slab_exact(p0, L, W, qth, rows, n, dt, M, r, shape, sub=20, hold=hold)
    else:
        raise ValueError(mode)
    return slab_rows(p, L, W) - L, p


@lru_cache(maxsize=None)
def slab_benchmark(n=20, dt=0.25):
    """Every emulated number of the 2028 benchmark at n sweeps (verifyS v3, v5, v8, v9). Plain floats."""
    import numpy as np
    L, W = 16, 4
    out = {}
    sig, p = slab_run(n=n, dt=dt)
    out["signal_rows"] = tuple(float(x) for x in sig)
    out["var_signal_wall"] = slab_row_variance(p, L, W, [1, 0, 0, 0])
    dw, pdw = slab_run(rows=(0, 1, 2, 3), n=n, dt=dt)
    out["dw_rows"] = tuple(float(x) for x in dw)
    out["var_dw_far"] = slab_row_variance(pdw, L, W, [0, 0, 0, 1])
    tr, ptr = slab_run(n=n, dt=dt, M=-1.0)
    out["trivial_rows"] = tuple(float(x) for x in tr)
    out["var_trivial_wall"] = slab_row_variance(ptr, L, W, [1, 0, 0, 0])
    r5, pr5 = slab_run(n=n, dt=dt, M=-1.0, r=-1.0)
    out["r5_rows"] = tuple(float(x) for x in r5)
    out["var_r5_wall"] = slab_row_variance(pr5, L, W, [1, 0, 0, 0])
    for q in (3, 4):
        lq, plq = slab_run(n=n, dt=dt, qth=TWO_PI * q / 5)
        out[f"l{q}_rows"] = tuple(float(x) for x in lq)
        out[f"var_l{q}_wall"] = slab_row_variance(plq, L, W, [1, 0, 0, 0])
    out["l5_rows"] = out["signal_rows"]                      # q theta = 2 pi at the common field 2 pi / 5
    row0, _ = slab_run(rows=(0,), n=n, dt=dt)
    out["row0_only_rows"] = tuple(float(x) for x in row0)
    pw, _ = slab_run(n=n, dt=dt, mode="pw")
    out["exact_pw_rows"] = tuple(float(x) for x in pw)
    off, poff = slab_run(n=n, dt=dt, qth=0.0)
    out["ramp_off_rows"] = tuple(float(x) for x in off)
    out["ramp_off_var_wall"] = slab_row_variance(poff, L, W, [1, 0, 0, 0])
    out["trivial_dt030_max"] = float(np.abs(slab_run(n=n, dt=0.30, M=-1.0)[0]).max())
    return out


def slab_schedule_spread(n):
    """rms deviation from -1 of the wall-row change over 18 schedules: ramp shape (sin2, linear, smooth) x dt (0.2,
    0.25, 0.3) x hold (0, 2 sweeps) (verifyS v5_stab.py)."""
    vals = [slab_run(n=n, dt=dt, shape=shape, hold=hold)[0][0]
            for shape in ("sin2", "linear", "smooth") for dt in (0.2, 0.25, 0.3) for hold in (0, 2)]
    return math.sqrt(sum((v + 1) ** 2 for v in vals) / len(vals))


# --------------------------------------------------------------------------- #
# Ladder (2033): single-particle hops of the 3-4-5-0 ladder and the stiffness count
# --------------------------------------------------------------------------- #

LADDER_T1, LADDER_T2 = 1.0, 0.5
EDGE_VELOCITY = 2.0      # v = 2.00 t1 (target2033/free_spec.out: 1.94 from the level spacing at 64 x 4; 2 in the count)


@lru_cache(maxsize=None)
def ladder_bonds(Lx, Ly):
    """(x, y, x', y', amplitude for c^dag_{x'y'} c_{xy}, dx): NN t1 e^{+-i pi/4} along the arrows, NNN -+t2 (ladder.py)."""
    ph = complex(math.cos(math.pi / 4), math.sin(math.pi / 4))
    out = []
    for x in range(Lx):
        for y in range(Ly):
            xp = (x + 1) % Lx
            out.append((x, y, xp, y, LADDER_T1 * (ph if (x + y) % 2 == 0 else ph.conjugate()), 1))
            if y + 1 < Ly:
                out.append((x, y, x, y + 1, LADDER_T1 * (ph if (x + y) % 2 == 1 else ph.conjugate()), 0))
                s = -LADDER_T2 if (x + y) % 2 == 0 else LADDER_T2
                out.append((x, y, xp, y + 1, s, 1))
                out.append((x, y + 1, xp, y, s, 1))
    return tuple(out)


def ladder_h(Lx, Ly, q=1.0, theta=0.0, conj=False, bc=-1, rowmask=None, derivative=False):
    """Hopping matrix with the uniform link phase exp(i q theta w / Lx) on every hop from column x to x+1 (w = the copy
    rule weight (rowmask[y] + rowmask[y']) / 2, 1 by default); bc = -1 antiperiodic. derivative=True returns dH/dtheta."""
    import numpy as np
    Hc, F = _ladder_parts(Lx, Ly, bool(conj), float(bc), None if rowmask is None else tuple(float(v) for v in rowmask))
    H = np.zeros_like(Hc) if derivative else Hc.copy()
    for w, Fw in F.items():
        ph = np.exp(1j * q * theta * w / Lx)
        f = (1j * q * w / Lx) * ph * Fw if derivative else ph * Fw
        H += f + f.conj().T
    return H


@lru_cache(maxsize=None)
def _ladder_parts(Lx, Ly, conj, bc, rowmask):
    """H(theta) = Hc + sum_w (exp(i q theta w / Lx) F_w + h.c.): Hc the bonds inside a column (with h.c.), F_w the forward
    hops c^dag_{x+1} c_x of link weight w = (rowmask[y] + rowmask[y']) / 2, the wrap bond carrying bc."""
    import numpy as np
    N = Lx * Ly
    rm = [1.0] * Ly if rowmask is None else list(rowmask)
    Hc = np.zeros((N, N), complex)
    F: dict = {}
    for (x, y, xp, yp, amp, dx) in ladder_bonds(Lx, Ly):
        a = amp.conjugate() if conj else amp
        i, j = xp * Ly + yp, x * Ly + y
        if not dx:
            Hc[i, j] += a
            Hc[j, i] += a.conjugate()
            continue
        w = 0.5 * (rm[y] + rm[yp])
        Fw = F.setdefault(w, np.zeros((N, N), complex))
        Fw[i, j] += a * (bc if x == Lx - 1 else 1.0)
    return Hc, F


def _calib_h2(Lx, Ly, th, m):
    """Two q = 1 flavors of opposite Chern number, bilinear mass m sum_x (a^dag_{x,B} b_{x,B} + h.c.) on row B."""
    import numpy as np
    N = Lx * Ly
    H = np.zeros((2 * N, 2 * N), complex)
    H[:N, :N] = ladder_h(Lx, Ly, 1.0, th, conj=False)
    H[N:, N:] = ladder_h(Lx, Ly, 1.0, th, conj=True)
    for x in range(Lx):
        i = x * Ly + Ly - 1
        H[i, N + i] += m
        H[N + i, i] += m
    return H


def calib_static(Lx, m, Ly=4, d=0.02):
    """Static count of the solvable calibration, scaled to the 3-4-5-0 content: returns (R, mirror level, edge-A level,
    mirror gap). R_pair = 2 pi Lx E0''(0) / v counts 2 per gapless Dirac pair (4 at m = 0, 2 once the mirror is gapped);
    x 25 (= 50 / 2) gives the 3-4-5-0 scale, 100 with surviving mirrors and 50 with only edge A light. The mirror gap is
    the mass gap of the mirror branch, sqrt(E_B^2 - E_A^2), with E_B the lowest row-B level and E_A the lowest edge-A
    level (the finite-size momentum offset, equal for both branches)."""
    import numpy as np
    N = Lx * Ly

    def E(th):
        return np.linalg.eigvalsh(_calib_h2(Lx, Ly, th, m))[:N].sum()

    R_pair = 2 * math.pi * Lx * (E(d) + E(-d) - 2 * E(0.0)) / d ** 2 / EDGE_VELOCITY
    w, v = np.linalg.eigh(_calib_h2(Lx, Ly, 0.0, m))
    wt = (np.abs(v[:N]) ** 2).reshape(Lx, Ly, -1) + (np.abs(v[N:]) ** 2).reshape(Lx, Ly, -1)
    wB, wA = wt[:, Ly - 1].sum(0), wt[:, 0].sum(0)
    gB = float(np.min(np.abs(w[wB > 0.3])))
    gA = float(np.min(np.abs(w[wA > 0.5])))
    gap = math.sqrt(max(gB ** 2 - gA ** 2, 0.0))
    return 25.0 * R_pair, gB, gA, gap


def ehrenfest(Lx, arm, e2, kick, T, dt=0.05, Ly=4, rowmask=None):
    """Classical holonomy + Gaussian fermions for flavors (3, 4, 5), H = (e2 Lx / 2) E^2 + sum_I H_I(q_I theta); arm 'af'
    has Chern signs (+, +, -), 'ctl' (+, +, +). Velocity-Verlet in (theta, E), fermions evolved exactly over each step at
    the midpoint theta (ehrenfest.py). Returns omega, R = 2 pi omega^2 / (e2 v), and the least-squares slopes of the
    near-row (rows < Ly/2) and far-row flavor numbers against theta / 2 pi, with the gauge-charge slopes."""
    import numpy as np
    from scipy.optimize import curve_fit
    qs = (3, 4, 5)
    conj = (False, False, True) if arm == "af" else (False, False, False)
    N = Lx * Ly
    rho = []
    for I in range(3):
        e, v = np.linalg.eigh(ladder_h(Lx, Ly, qs[I], 0.0, conj[I], rowmask=rowmask))
        rho.append(v[:, :N // 2] @ v[:, :N // 2].conj().T)

    def rows(r):
        return np.real(np.diag(r)).reshape(Lx, Ly).sum(0)

    r0 = [rows(r) for r in rho]

    def force(th):
        return -sum(float(np.real(np.sum(ladder_h(Lx, Ly, qs[I], th, conj[I], rowmask=rowmask, derivative=True)
                                         * rho[I].T))) for I in range(3))

    th, E = 0.0, float(kick)
    rec = []
    for n in range(int(T / dt) + 1):
        if n % 10 == 0:
            d = [rows(rho[I]) - r0[I] for I in range(3)]
            rec.append([n * dt, th, E] + [x for dd in d for x in dd])
        E += dt / 2 * force(th)
        thm = th + dt / 2 * e2 * Lx * E
        for I in range(3):
            w, V = np.linalg.eigh(ladder_h(Lx, Ly, qs[I], thm, conj[I], rowmask=rowmask))
            U = (V * np.exp(-1j * dt * w)) @ V.conj().T
            rho[I] = U @ rho[I] @ U.conj().T
        th += dt * e2 * Lx * E
        E += dt / 2 * force(th)
    rec = np.array(rec)
    w0 = math.sqrt(e2 * (100 if rowmask is None else 70) * 2 / (2 * math.pi))
    po, _ = curve_fit(lambda t, A, w, ph, gam, c: A * np.cos(w * t + ph) * np.exp(-gam * t) + c,
                      rec[:, 0], rec[:, 2], p0=[kick, w0, 0, 0, 0])
    om = abs(po[1])
    dN = rec[:, 3:].reshape(len(rec), 3, Ly)
    A, B = dN[:, :, :Ly // 2].sum(2), dN[:, :, Ly // 2:].sum(2)
    x = rec[:, 1] / (2 * math.pi)
    slA = [float(np.dot(x, A[:, I]) / np.dot(x, x)) for I in range(3)]
    slB = [float(np.dot(x, B[:, I]) / np.dot(x, x)) for I in range(3)]
    return {"omega": om, "R": 2 * math.pi * om ** 2 / (e2 * EDGE_VELOCITY), "damping": float(po[3]),
            "slopes_near": tuple(slA), "slopes_far": tuple(slB),
            "charge_slope_near": float(np.dot(qs, slA)), "charge_slope_far": float(np.dot(qs, slB))}
