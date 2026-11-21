"""2+1D two-component Wilson Hamiltonian of Kaplan-Sen 2312.04012 eq. (e1), M = r = 1,
H = gamma_0 (gamma_mu d_mu + M + (r/2) Laplacian), on an open n x n square (their case iii) or a strip.
Single-particle matrices only.  gamma_0 = s3, gamma_1 = s1, gamma_2 = s2.
chir = +1 uses (M, r); chir = -1 uses (-M, -r) (opposite Chern number, opposite edge chirality)."""
import numpy as np
s1 = np.array([[0, 1], [1, 0]], complex); s2 = np.array([[0, -1j], [1j, 0]]); s3 = np.diag([1.0, -1.0]).astype(complex)
G = [s1, s2]


def ring_index(n):
    return np.array([[min(x, y, n - 1 - x, n - 1 - y) for y in range(n)] for x in range(n)])


def flux_links(n, theta, c):
    """Phases a_x(i,j) on x-links (i,j)->(i+1,j) for total flux theta, zero in the outer c plaquette rings,
    uniform in the remaining core plaquettes (Landau gauge, a_y = 0).  c = 0 is Sen's A_phi ~ r (uniform B)."""
    P = n - 1
    phi = np.zeros((P, P))
    core = [(i, j) for i in range(P) for j in range(P) if min(i, j, P - 1 - i, P - 1 - j) >= c]
    for (i, j) in core:
        phi[i, j] = theta / len(core)
    ax = np.zeros((P, n))
    for i in range(P):
        for j in range(1, n):
            ax[i, j] = ax[i, j - 1] - phi[i, j - 1]
    return ax, len(core)


def H_square(n, M=1.0, r=1.0, chir=1, q=1.0, theta=0.0, c=0, lam=1.0, m_on=None, parts=False):
    """lam scales the hops; m_on overrides the on-site coefficient chir*(M - 2r) (for the preparation ramp)."""
    N = n * n
    idx = lambda x, y: x * n + y
    ax, _ = flux_links(n, theta, c)
    mo = chir * (M - 2 * r) if m_on is None else m_on
    Hon = np.kron(np.eye(N), mo * s3)
    layers = {"xe": np.zeros((2 * N, 2 * N), complex), "xo": np.zeros((2 * N, 2 * N), complex),
              "ye": np.zeros((2 * N, 2 * N), complex), "yo": np.zeros((2 * N, 2 * N), complex)}
    for x in range(n):
        for y in range(n):
            a = idx(x, y)
            if x + 1 < n:
                b = idx(x + 1, y)
                B = s3 @ (G[0] + chir * r * np.eye(2)) / 2 * np.exp(1j * q * ax[x, y])
                L = layers["xe" if x % 2 == 0 else "xo"]
                L[2 * a:2 * a + 2, 2 * b:2 * b + 2] += lam * B
                L[2 * b:2 * b + 2, 2 * a:2 * a + 2] += lam * B.conj().T
            if y + 1 < n:
                b = idx(x, y + 1)
                B = s3 @ (G[1] + chir * r * np.eye(2)) / 2
                L = layers["ye" if y % 2 == 0 else "yo"]
                L[2 * a:2 * a + 2, 2 * b:2 * b + 2] += lam * B
                L[2 * b:2 * b + 2, 2 * a:2 * a + 2] += lam * B.conj().T
    if parts:
        return Hon, layers
    return Hon + sum(layers.values())


def site_weights(v, n):
    """|v|^2 summed over spin, shape (n*n, nstates)."""
    return (np.abs(v) ** 2).reshape(n * n, 2, -1).sum(1)


def H_strip_k(W, k, M=1.0, r=1.0, chir=1):
    """Strip: periodic x (momentum k), open s with W rows.  2W x 2W."""
    H = np.zeros((2 * W, 2 * W), complex)
    for s in range(W):
        H[2 * s:2 * s + 2, 2 * s:2 * s + 2] += s3 @ (1j * np.sin(k) * G[0]) + chir * (M - 2 * r + r * np.cos(k)) * s3
        if s + 1 < W:
            B = s3 @ (G[1] + chir * r * np.eye(2)) / 2
            H[2 * s:2 * s + 2, 2 * s + 2:2 * s + 4] += B
            H[2 * s + 2:2 * s + 4, 2 * s:2 * s + 2] += B.conj().T
    return H
