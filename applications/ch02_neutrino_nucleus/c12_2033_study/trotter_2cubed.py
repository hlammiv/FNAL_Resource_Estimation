"""A scaling of the product-formula bias at fixed volume: A = 4, 8, 12 on 2^3, SU(4)-averaged couplings, exact states.

Charge correlator with q = pi/a, J = (1/Z) sum_p (-1)^x_p, tau = 0.2 MeV^-1. Same two biases as trotter_fewbody.py.
The 2^3 box is far denser than a nucleus on 8^3 (A = 12 fills 12 of 32 modes), so this tests the A scaling and not the size.
Writes trotter_2cubed.json.
"""
import itertools, json, os
import numpy as np
from scipy.linalg import expm
HERE = os.path.dirname(os.path.abspath(__file__))
T, C, D3 = 10.5794, (-93.62603676576626 - 82.19588249227264) / 2, 126.95408872270792
TAUS = (0.05, 0.1, 0.2)
out = {}


def species(n):
    st = list(itertools.combinations(range(8), n)); ix = {s: i for i, s in enumerate(st)}; d = len(st)
    K = np.zeros((d, d)); occ = np.zeros((d, 8), int)
    for s in st:
        K[ix[s], ix[s]] = 6 * T * n; occ[ix[s], list(s)] = 1
        for p, a in enumerate(s):
            for ax in range(3):
                b = a ^ (1 << ax)
                if b in s:
                    continue
                new = list(s); new[p] = b
                perm = sorted(range(n), key=lambda i: new[i])
                sg = (-1) ** sum(perm[i] > perm[j] for i in range(n) for j in range(i + 1, n))
                K[ix[tuple(sorted(new))], ix[s]] -= 2 * T * sg
    return K, occ, d


def on_all(M, v):
    for ax in range(4):
        v = np.moveaxis(np.tensordot(M, v, axes=(1, ax)), 0, ax)
    return v


def lz(H, v, n, vec=False):
    al, be, pr, b, start = [], [], np.zeros_like(v), 0.0, v
    for j in range(n):
        w = H(v); a = np.vdot(v, w).real; w = w - a * v - b * pr; b = np.linalg.norm(w)
        al.append(a); be.append(b); pr, v = v, w / b
        if b < 1e-9:
            break
    m = len(al); e, u = np.linalg.eigh(np.diag(al) + np.diag(be[:m - 1], 1) + np.diag(be[:m - 1], -1))
    if not vec:
        return e, u
    psi, pr, v = np.zeros_like(start), np.zeros_like(start), start
    for j in range(m):
        psi = psi + u[j, 0] * v
        if j < m - 1:
            w = H(v) - al[j] * v - (be[j - 1] if j else 0) * pr; pr, v = v, w / be[j]
    return e, psi / np.linalg.norm(psi)


for n in (1, 2, 3):
    K, occ, d = species(n)
    o2 = (occ[:, None] + occ[None]).reshape(d * d, 8)
    vs = np.array([C * m * (m - 1) / 2 + D3 * m * (m - 1) * (m - 2) / 6 for m in range(5)])
    V = np.stack([vs[o + o2].sum(1) for o in o2]).reshape((d,) * 4)
    sgn = np.array([(-1) ** (s >> 2) for s in range(8)])
    j1 = occ @ sgn
    J = (j1[:, None] + j1[None, :])[:, :, None, None] / (2 * n)

    def H(v):
        y = V * v
        for ax in range(4):
            y = y + np.moveaxis(np.tensordot(K, v, axes=(1, ax)), 0, ax)
        return y
    v = np.random.default_rng(1).normal(size=(d,) * 4)
    e, psi = lz(H, v / np.linalg.norm(v), 140, vec=True)
    e0 = float(np.vdot(psi, H(psi)).real); res = float(np.linalg.norm(H(psi) - e0 * psi))
    phi = J * psi; nr = float(np.vdot(phi, phi).real)
    en, u = lz(H, phi / np.sqrt(nr), 90)
    Cx = {t: nr * np.sum(u[0] ** 2 * np.exp(-1j * (en - e0) * t)) for t in TAUS}
    rows = []
    for dt in (0.005, 0.002, 0.001):
        g, half, fullv = expm(-1j * dt * K), np.exp(-0.5j * dt * V), np.exp(-1j * dt * V)
        a, b = phi * half, psi * half
        for k in range(1, round(0.2 / dt) + 1):
            a, b = on_all(g, a), on_all(g, b)
            hit = [t for t in TAUS if abs(k * dt - t) < 1e-9]
            if hit:
                t = hit[0]
                c = np.vdot(phi, a * half) * np.exp(1j * e0 * t); s0 = np.vdot(psi, b * half) * np.exp(1j * e0 * t)
                rows.append(dict(tau=t, dt=dt, C_abs=float(abs(Cx[t])), bias=float(abs(c - Cx[t])),
                                 bias_shifted=float(abs(c / (s0 / abs(s0)) - Cx[t])), energy_shift=float(-np.angle(s0) / t)))
            a, b = a * fullv, b * fullv
        print(4 * n, rows[-1], flush=True)
    out[f"A{4*n}"] = dict(E0=e0, residual=res, static_strength=nr, rows=rows)
    json.dump(out, open(os.path.join(HERE, "trotter_2cubed.json"), "w"), indent=1)
