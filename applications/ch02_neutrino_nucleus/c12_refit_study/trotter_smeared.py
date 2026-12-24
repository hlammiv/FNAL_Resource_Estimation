"""Product-formula bias of the charge correlator for exact A = 3 and 4 in the smeared model (SU(4) symmetric states).
Filtered definition of stage 1: the start state is the ground state of S(dt) = e^{-iVdt/2} e^{-iKdt} e^{-iVdt/2} and its own
phase is the reference. Also <W> = -<[V,[V,K]]>/24, H_eff = H + dt^2 W. Usage: trotter_smeared.py A L sigma dt [dt ...]"""
import json, os, sys
import numpy as np
import scipy.fft as sf
from scipy.sparse.linalg import LinearOperator, eigsh
from fewbody import pair_table
T, S2, S3, C2, C3 = 10.5794, 0.3, 0.4, -35.52, 21.59
NW = int(os.environ.get("OMP_NUM_THREADS", 2)); TAUS = (0.05, 0.1, 0.2)
A, L, SIG = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]); N = L ** 3
x = np.array(np.unravel_index(np.arange(N), (L,) * 3)).T
sub = np.ravel_multi_index(np.moveaxis((x[:, None] - x[None]) % L, 2, 0), (L,) * 3)
f3 = np.zeros((L,) * 3); f3[0, 0, 0] = 1
for ax in range(3):
    for d in (1, -1):
        i = [0, 0, 0]; i[ax] = d % L; f3[tuple(i)] += S3
f3 = f3.ravel(); F = f3[sub]; T3 = np.einsum("n,na,nb->ab", f3, F, F, optimize=True)
u = pair_table(L, 1.0, S2).ravel(); ud = u[sub]
if A == 3:
    V = C2 * (u[:, None] + u[None] + ud) + C3 * T3
else:
    V = np.empty((N, N, N))
    for a in range(N):
        V[a] = C2 * (u[a] + u[:, None] + u[None] + ud[a][:, None] + ud[a][None] + ud) + C3 * (T3[a][:, None] + T3[a][None] + T3 + T3[np.ix_(sub[:, a], sub[:, a])])
V = V.ravel(); shape = (L,) * (3 * (A - 1)); k = 2 * np.pi * np.arange(L) / L


def ek(q):
    e = np.zeros(shape)
    for ax in range(3):
        tot = np.zeros(shape, dtype=np.int64)
        for p in range(A - 1):
            s = [1] * len(shape); s[3 * p + ax] = L
            e += (2 * T * (1 - np.cos(k))).reshape(s); tot = tot + np.arange(L).reshape(s)
        e += 2 * T * (1 - np.cos(2 * np.pi * ((q if ax == 0 else 0) - tot) / L))
    return e


def K(v, g):
    f = sf.fftn(v.reshape(shape), workers=NW); f *= g
    return sf.ifftn(f, workers=NW, overwrite_x=True).ravel()


g0, g1 = ek(0), ek(1); M = V.size
r = np.exp(-0.7 * np.sqrt((np.minimum(x, L - x) ** 2).sum(1)))
v0 = (r[:, None] * r[None]).ravel() if A == 3 else np.einsum("a,b,c->abc", r, r, r).ravel()
e, psi = eigsh(LinearOperator((M, M), matvec=lambda v: K(v.ravel(), g0).real + V * v.ravel(), dtype=float), k=1, which="SA", v0=v0, tol=1e-7, ncv=12)
E0, psi = float(e[0]), psi[:, 0].astype(complex)
Kp = K(psi, g0); W = -(2 * np.vdot(V * V * psi, Kp).real - 2 * np.vdot(V * psi, K(V * psi, g0)).real) / 24
if A == 3:
    J = lambda v: v                                                                       # noqa: E731    proton is the origin
else:
    ph = np.exp(2j * np.pi * x[:, 0] / L); w = 0.5 * (ph[:, None, None] + ph[None, :, None]) * np.ones(N); J = lambda v: v * w.ravel()    # noqa: E731
phi = J(psi); nr = np.vdot(phi, phi).real
al, be, prev, v, b = [], [], np.zeros_like(phi), phi / np.sqrt(nr), 0.0
for j in range(60):
    y = K(v, g1) + V * v; a = np.vdot(v, y).real; y -= a * v + b * prev; b = np.linalg.norm(y); al.append(a); be.append(b); prev, v = v, y / b
    if b < 1e-6:
        break
en, U = np.linalg.eigh(np.diag(al) + np.diag(be[:-1], 1) + np.diag(be[:-1], -1))
C = {t: nr * np.sum(U[0] ** 2 * np.exp(-1j * (en - E0) * t)) for t in TAUS}
out = dict(A=A, L=L, E0=E0, W_ground=W, static_strength=nr, rows=[])
print(json.dumps(out), flush=True)
for dt in map(float, sys.argv[4:]):
    hv, p0, p1 = np.exp(-0.5j * dt * V), np.exp(-1j * dt * g0), np.exp(-1j * dt * g1)
    st = lambda v, p: hv * K(hv * v, p)                                                    # noqa: E731
    X = psi.copy(); th = -np.angle(np.vdot(X, st(X, p0))); n = int(3.2 * SIG / dt)
    for _ in range(2):
        acc, v = 0.5 * X, X
        for q in range(1, n + 1):
            v = st(v, p0); acc = acc + np.exp(-(q * dt / SIG) ** 2 / 2 + 1j * th * q) * v
        X = acc / np.linalg.norm(acc); y = st(X, p0); ov = np.vdot(X, y); th = -np.angle(ov)
    res = float(np.linalg.norm(y - ov * X)); f = J(X); a = f.copy()
    for q in range(1, round(0.2 / dt) + 1):
        a = st(a, p1)
        for t in TAUS:
            if abs(q * dt - t) < 1e-9:
                c = np.vdot(f, a) * np.exp(1j * th * q)
                out["rows"].append(dict(tau=t, dt=dt, bias=float(abs(c - C[t])), C_abs=float(abs(C[t])), E0_shift=float(th / dt - E0), first_order_shift=dt * dt * W, eigen_residual=res))
                print(json.dumps(out["rows"][-1]), flush=True)
p = "trotter_smeared.json"; d = json.load(open(p)) if os.path.exists(p) else {}
d[f"A{A}_L{L}"] = out; json.dump(d, open(p, "w"), indent=1)
