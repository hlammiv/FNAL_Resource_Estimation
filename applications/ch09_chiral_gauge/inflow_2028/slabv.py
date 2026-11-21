"""Independent checker code for instance S.  Written from Kaplan-Sen 2312.04012 eq. (e1):
    H = gamma_0 ( sum_mu gamma_mu d_mu + M + (r/2) Laplacian ),  gamma_0 = s3, gamma_1 = s1, gamma_2 = s2,
with d_mu the symmetric covariant difference and the Laplacian the covariant nearest-neighbour one.
Built operator-wise (difference operators as matrices, then kron with spin), not hop-by-hop, so that it shares no
construction with the designer's wil.py / strip.py.  Geometry: direction 1 = ring of L sites (antiperiodic),
direction 2 = W open rows.  Ring links of row s carry the U(1) phase exp(i a_s), a_s = q*theta/L on the chosen rows."""
import numpy as np
from scipy.linalg import expm

s0 = np.eye(2, dtype=complex)
s1 = np.array([[0, 1], [1, 0]], complex)
s2 = np.array([[0, -1j], [1j, 0]], complex)
s3 = np.array([[1, 0], [0, -1]], complex)


def shift_ring(L, W, a_rows, parity=None, bc=-1.0):
    """T1: (T1 psi)(x, s) = U_1(x, s) psi(x+1, s).  Site index n = s*L + x (rows are contiguous blocks).
    parity = 0/1 keeps only links starting at even/odd x.  bc = -1 antiperiodic."""
    T = np.zeros((L * W, L * W), complex)
    for s in range(W):
        for x in range(L):
            if parity is not None and x % 2 != parity:
                continue
            ph = np.exp(1j * a_rows[s]) * (bc if x == L - 1 else 1.0)
            T[s * L + x, s * L + (x + 1) % L] = ph
    return T


def shift_rows(L, W, parity=None):
    """T2: (T2 psi)(x, s) = psi(x, s+1), open."""
    T = np.zeros((L * W, L * W), complex)
    for s in range(W - 1):
        if parity is not None and s % 2 != parity:
            continue
        for x in range(L):
            T[s * L + x, (s + 1) * L + x] = 1.0
    return T


def pieces(L, W, a_rows, M=1.0, r=1.0, hop=1.0):
    """Five commuting-term layers.  From (e1): forward-hop matrix on psi^dag(n) ... psi(n+mu) is
    s3 (s_mu + r)/2, on-site s3 (M - 2 r).  Returned as dict of Hermitian 2LW x 2LW matrices, mode index 2 n + alpha."""
    out = {}
    out["on"] = np.kron(np.eye(L * W), (M - 2 * r) * s3)
    for name, T, g in (("xe", shift_ring(L, W, a_rows, 0), s1), ("xo", shift_ring(L, W, a_rows, 1), s1),
                       ("ye", shift_rows(L, W, 0), s2), ("yo", shift_rows(L, W, 1), s2)):
        K = hop * np.kron(T, s3 @ (g + r * s0) / 2)
        out[name] = K + K.conj().T
    return out


def H_full(L, W, a_rows, M=1.0, r=1.0, hop=1.0):
    return sum(pieces(L, W, a_rows, M, r, hop).values())


def H_e1_direct(L, W, a_rows, M=1.0, r=1.0):
    """The same Hamiltonian assembled literally as s3 (s_mu d_mu + M + r/2 Lap) for a cross-check."""
    T1 = shift_ring(L, W, a_rows); T2 = shift_rows(L, W)
    N = L * W
    d1 = (T1 - T1.conj().T) / 2; d2 = (T2 - T2.conj().T) / 2
    lap = T1 + T1.conj().T + T2 + T2.conj().T - 4 * np.eye(N)
    D = np.kron(d1, s1) + np.kron(d2, s2) + np.kron(M * np.eye(N) + 0.5 * r * lap, s0)
    return np.kron(np.eye(N), s3) @ D


def ground(L, W, M=1.0, r=1.0, hop=1.0, a_rows=None):
    a_rows = np.zeros(W) if a_rows is None else a_rows
    e, v = np.linalg.eigh(H_full(L, W, a_rows, M, r, hop))
    return v[:, :L * W].astype(complex), e


def uexp(h, t):
    e, v = np.linalg.eigh(h)
    return (v * np.exp(-1j * t * e)) @ v.conj().T


def ramp(x, shape="sin2"):
    x = np.clip(x, 0.0, 1.0)
    if shape == "sin2":
        return np.sin(0.5 * np.pi * x) ** 2
    if shape == "linear":
        return x
    if shape == "smooth":      # C2 smoothstep
        return x ** 3 * (10 - 15 * x + 6 * x ** 2)
    raise ValueError(shape)


def a_of(qtheta, L, W, rows):
    a = np.zeros(W)
    a[list(rows)] = qtheta / L
    return a


ORDER = ["on", "xe", "xo", "ye", "yo"]


def trotter(phi, L, W, qth_max, rows, n, dt, M=1.0, r=1.0, hop=1.0, shape="sin2", alternate=True, hold=0,
            order=ORDER):
    """The counted circuit: n sweeps, each of the five layers once, alternating order; theta at the sweep midpoint."""
    cache = {}
    for k in range(n + hold):
        th = qth_max * ramp((k + 0.5) / n, shape) if k < n else qth_max
        P = pieces(L, W, a_of(th, L, W, rows), M, r, hop)
        seq = order if (k % 2 == 0 or not alternate) else order[::-1]
        for name in seq:
            key = (name, round(th, 12)) if name in ("xe", "xo") else name
            if key not in cache:
                cache[key] = uexp(P[name], dt)
            phi = cache[key] @ phi
    return phi


def exact(phi, L, W, qth_max, rows, n, dt, M=1.0, r=1.0, shape="sin2", sub=40, piecewise=False, hold=0):
    """Reference evolution with the full H.  piecewise=False: continuous ramp theta(t), midpoint rule with `sub`
    substeps per sweep (error ~ (dt/sub)^2).  piecewise=True: theta constant over each sweep (the circuit's schedule),
    so the difference to trotter() is the splitting error alone."""
    T = n * dt
    for k in range(n + hold):
        if piecewise or k >= n:
            th = qth_max * ramp((k + 0.5) / n, shape) if k < n else qth_max
            phi = uexp(H_full(L, W, a_of(th, L, W, rows), M, r), dt) @ phi
        else:
            h = dt / sub
            for j in range(sub):
                t = k * dt + (j + 0.5) * h
                th = qth_max * ramp(t / T, shape)
                phi = uexp(H_full(L, W, a_of(th, L, W, rows), M, r), h) @ phi
    return phi


def rows_occ(phi, L, W):
    """<N_s> for each row."""
    return (np.abs(phi) ** 2).reshape(W, L, 2, -1).sum((1, 2, 3))


def corr(phi):
    return phi @ phi.conj().T          # C_ab = <c_b^dag c_a>


def lin_var(phi, L, W, weights):
    """Variance of O = sum_s weights[s] N_s in the Slater determinant (Wick): Var = sum_ab w_a w_b (C_ab delta_ab - |C_ab|^2)."""
    C = corr(phi)
    w = np.repeat(np.repeat(np.asarray(weights, float), L), 2)
    return float((w ** 2 * np.diag(C).real).sum() - (w[:, None] * w[None, :] * np.abs(C) ** 2).sum())


def strip_k(W, k, M=1.0, r=1.0):
    """Bloch Hamiltonian of the strip at ring momentum k (2W x 2W), from the same hop matrices."""
    H = np.zeros((2 * W, 2 * W), complex)
    Bx = s3 @ (s1 + r * s0) / 2; By = s3 @ (s2 + r * s0) / 2
    for s in range(W):
        blk = (M - 2 * r) * s3 + Bx * np.exp(1j * k) + Bx.conj().T * np.exp(-1j * k)
        H[2 * s:2 * s + 2, 2 * s:2 * s + 2] = blk
        if s + 1 < W:
            H[2 * s:2 * s + 2, 2 * s + 2:2 * s + 4] = By
            H[2 * s + 2:2 * s + 4, 2 * s:2 * s + 2] = By.conj().T
    return H
