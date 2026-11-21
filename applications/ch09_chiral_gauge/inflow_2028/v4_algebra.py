"""Circuit-structure checks by explicit algebra: rank-1 hop, frames and their T cost, Pauli strings per link,
commutation/independence of every layer's strings under Jordan-Wigner on the 16 x 4 lattice, momentum-space preparation."""
import numpy as np, sys, itertools
sys.dont_write_bytecode = True
from scipy.linalg import expm, logm
from slabv import *
np.set_printoptions(linewidth=200, precision=4, suppress=True)
X = s1; Y = s2; Z = s3; I2 = s0

print("== 1. hop matrices and frames")
frames = {}
for name, g in (("x", s1), ("y", s2)):
    for r in (1.0, -1.0):
        B = s3 @ (g + r * s0) / 2
        sv = np.linalg.svd(B, compute_uv=False)
        w, v = np.linalg.eigh(g)                 # columns: |-> (w=-1), |+> (w=+1)
        V = v[:, ::-1]                           # columns |+>, |->
        Bf = V.conj().T @ B @ V
        print(f"  mu={name} r={r:+.0f}: singular values {sv}, in the s_mu eigenbasis (order +,-) V^dag B V =\n{Bf}")
        if r == 1.0:
            frames[name] = V
print("  => r=+1: B = |-><+| (coefficient 1): psi^dag(n) B psi(n+mu) = a^dag_{n,-} a_{n+mu,+}; the same frame at both ends.")

print("\n== 2. T cost of the frame changes (mode-space 2x2 unitary -> two JW qubits)")
# JW on two modes
a1 = np.kron((X + 1j * Y) / 2, I2); a2 = np.kron(Z, (X + 1j * Y) / 2)      # annihilators
ad = [a1.conj().T, a2.conj().T]; aa = [a1, a2]


def gaussian(u):
    h = -1j * logm(u)
    G = sum(h[i, j] * ad[i] @ aa[j] for i in range(2) for j in range(2))
    return expm(1j * G)


def check_mode_rotation(U, u):
    """U a_j U^dag = sum_i conj(u)_{ij}... verify the defining property U^dag a_i U = sum_j u_ij a_j."""
    return max(np.abs(U.conj().T @ aa[i] @ U - sum(u[i, j] * aa[j] for j in range(2))).max() for i in range(2))


Giv = np.array([[1, -1], [1, 1]]) / np.sqrt(2)          # real pi/4 Givens
ph = [1, 1j, -1, -1j]
Vx, Vy = frames["x"], frames["y"]
for label, u in (("computational -> x frame (V_x^dag)", Vx.conj().T), ("x frame -> y frame (V_y^dag V_x)", Vy.conj().T @ Vx),
                 ("y frame -> computational (V_y)", Vy), ("x frame -> computational (V_x)", Vx)):
    found = None
    for d1 in itertools.product(ph, repeat=2):
        for d2 in itertools.product(ph, repeat=2):
            cand = np.diag(d1) @ Giv @ np.diag(d2)
            # allow a global phase
            k = np.argmax(np.abs(cand))
            phase = u.flat[k] / cand.flat[k]
            if abs(abs(phase) - 1) < 1e-9 and np.abs(u - phase * cand).max() < 1e-9:
                found = (d1, d2, phase); break
        if found: break
    print(f"  {label}: = (global phase) x diag{found[0] if found else None} . Givens(pi/4) . diag{found[1] if found else None}  -> {'pi/4 Givens with Clifford phases' if found else 'NOT of this form'}")
UG = gaussian(Giv)
print("  JW unitary of the real pi/4 Givens implements the mode rotation:", check_mode_rotation(UG, Giv) < 1e-9)
XY = np.kron(X, Y); YX = np.kron(Y, X)
best = None
for sa in (1, -1):
    for sb in (1, -1):
        cand = expm(1j * sa * np.pi / 8 * XY) @ expm(1j * sb * np.pi / 8 * YX)
        k = np.argmax(np.abs(cand)); phase = UG.flat[k] / cand.flat[k]
        if np.abs(UG - phase * cand).max() < 1e-9:
            best = (sa, sb)
print(f"  JW Givens(pi/4) = exp({best[0]:+d} i pi/8 XY) exp({best[1]:+d} i pi/8 YX): two commuting pi/8 Pauli rotations = 2 T (each Clifford-equivalent to T)")
print("  mode-space phases i^m are S^m on one qubit (Clifford).  So each frame change costs 2 T per site.")

print("\n== 3. strings per link and layer structure under JW on 16 x 4 (row-major, mode = 2*(s*L+x)+alpha)")
L, W = 16, 4
nq = 2 * L * W


def string(i, j, kind):
    """symplectic vector (x|z) of X_i Z.. X_j (kind 'XX') or Y_i Z.. Y_j ('YY'), i<j"""
    if i > j: i, j = j, i
    x = np.zeros(nq, np.uint8); z = np.zeros(nq, np.uint8)
    x[i] = x[j] = 1
    if kind == "YY": z[i] = z[j] = 1
    z[i + 1:j] = 1
    return np.concatenate([x, z])


def commute(a, b):
    return (int(a[:nq] @ b[nq:]) + int(a[nq:] @ b[:nq])) % 2 == 0


def gf2_rank(Mx):
    Mx = Mx.copy() % 2; rnk = 0
    rows, cols = Mx.shape
    for c in range(cols):
        piv = None
        for r_ in range(rnk, rows):
            if Mx[r_, c]: piv = r_; break
        if piv is None: continue
        Mx[[rnk, piv]] = Mx[[piv, rnk]]
        for r_ in range(rows):
            if r_ != rnk and Mx[r_, c]: Mx[r_] ^= Mx[rnk]
        rnk += 1
        if rnk == rows: break
    return rnk


def mode(x, s, alpha):       # alpha: 0 = '+', 1 = '-' in the current frame
    return 2 * (s * L + x) + alpha


layers = {"xe": [], "xo": [], "ye": [], "yo": []}
for s in range(W):
    for x in range(L):
        layers["xe" if x % 2 == 0 else "xo"].append((mode(x, s, 1), mode((x + 1) % L, s, 0)))
        if s + 1 < W:
            layers["ye" if s % 2 == 0 else "yo"].append((mode(x, s, 1), mode(x, s + 1, 0)))
for name, links in layers.items():
    S = np.array([string(i, j, k) for (i, j) in links for k in ("XX", "YY")])
    ok = all(commute(S[a], S[b]) for a in range(len(S)) for b in range(a))
    lens = [abs(i - j) - 1 for i, j in links]
    print(f"  layer {name}: {len(links)} links, {len(S)} strings, all commute: {ok}, GF(2) rank {gf2_rank(S)} (independent: {gf2_rank(S) == len(S)}), "
          f"JW string lengths min/max {min(lens)}/{max(lens)}")
print("  => each layer is a set of commuting independent strings: one Clifford maps them to distinct single-qubit Z, so the phasing groups do not depend on string length.")
print("     (T count unchanged; the Clifford cost of 30-qubit strings on y-links and 30 on the wrap links is not counted in the repo convention.)")

print("\n== 4. momentum-space preparation")
N = L * W
phi0, e = ground(L, W)
Pg = phi0 @ phi0.conj().T
ks = (np.arange(L) + 0.5) * 2 * np.pi / L
cols = []
real_ok = True
nneg = []
D = np.kron(np.eye(W), np.diag([1, 1j]))       # S on the lower spin mode of each row
for k in ks:
    Hk = strip_k(W, k)
    Hr = D @ Hk @ D.conj().T
    real_ok &= np.abs(Hr.imag).max() < 1e-12
    ek, vk = np.linalg.eigh(Hk)
    nneg.append(int((ek < 0).sum()))
    for b in range(W):
        full = np.zeros(2 * N, complex)
        for s in range(W):
            for x in range(L):
                full[2 * (s * L + x):2 * (s * L + x) + 2] = vk[2 * s:2 * s + 2, b] * np.exp(1j * k * x) / np.sqrt(L)
        cols.append(full)
Pk = np.array(cols).T @ np.array(cols).conj()
print(f"  filled levels per momentum: {set(nneg)} (W = {W});  D H(k) D^dag real for every k (D = S on one mode per site): {real_ok}")
print(f"  projector from per-momentum Slater determinants + antiperiodic plane waves vs direct ground state: max diff {np.abs(Pk - Pg).max():.2e}")
print(f"  Givens per momentum: eta (n - eta) = {W}*{W} = {W*W}, real -> 2 equal-angle Pauli rotations each; total {L*W*W} Givens, {2*L*W*W} rotations")
print("  antiperiodic plane waves = exp(i pi x / L) x periodic FFFT: phases pi x/16, x=1..15: exact for x=4,8,12 (T,S,TS), synthesized for the other 12 per chain")
for Mtest, rtest, nm in ((-1.0, 1.0, "trivial M=-1"), (-1.0, -1.0, "R species")):
    print(f"  {nm}: filled per momentum:", set(int((np.linalg.eigvalsh(strip_k(W, k, Mtest, rtest)) < 0).sum()) for k in ks))
