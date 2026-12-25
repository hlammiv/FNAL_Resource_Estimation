"""Frozen Hamiltonian of ../c12_target_study (hamiltonian.json) and the tables shared by the scripts of this folder.

H = K + V, K = t sum over nucleons (6 - hops), V = c2 sum_{i<j} u(x_i - x_j) + c3 sum_{i<j<k} sum_n f3(n - x_i) f3(n - x_j) f3(n - x_k),
u(d) = sum_n f2(n) f2(n + d), f(n) = delta(n) + s (number of the six hop directions that lead from 0 to n). On 2^3 both directions of an
axis lead to the same site, so a neighbor counts twice and a hop has amplitude -2t. This is the convention of ../c12_refit_study/fn.cpp.
"""
import json
import os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
PAR = json.load(open(os.environ.get("C12_HAMILTONIAN", os.path.join(HERE, "..", "c12_target_study", "hamiltonian.json"))))["parameters"]
T, S2, S3, C2, C3 = (float(PAR[k]) for k in ("t", "s", "s3", "c2", "c3"))
TAUS = tuple(round(0.025 * j, 3) for j in range(9))                    # the chapter grid was 0.05, 0.10, 0.20 MeV^-1 (0.04 first since card R7-ch02-02)
DTS = tuple(0.05 / k for k in (8, 10, 12, 16, 20, 25))                 # 0.00625 ... 0.002, each divides 0.05
ALLOWANCE = 0.0073                                                     # absolute bias allowed on C with J = (1/Z) sum_p exp(iq x_p). The allowance of this study, a stored record.
#                                                                        The model allows a third of the tolerance, 0.02/3, since card R7-ch02-03 (2026-12-25): ../c12_momentum_study/analyze_q.py


def sites(L):
    return np.array(np.unravel_index(np.arange(L ** 3), (L,) * 3)).T


def diff(L):
    """sub[i, j] = index of x_i - x_j."""
    x = sites(L)
    return np.ravel_multi_index(np.moveaxis((x[:, None] - x[None]) % L, 2, 0), (L,) * 3)


def smear(L, s):
    f = np.zeros((L,) * 3); f[0, 0, 0] = 1
    for ax in range(3):
        for d in (1, -1):
            i = [0, 0, 0]; i[ax] = d % L; f[tuple(i)] += s
    return f.ravel()


def hop_targets(L):
    """nb[x, k] = site reached from x by hop direction k (six directions, duplicates on 2^3)."""
    x = sites(L); e = np.array([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]])
    return np.stack([np.ravel_multi_index(((x + d) % L).T, (L,) * 3) for d in e], 1)


def potential_occ(L, occ):
    """V for occupation numbers occ[..., site] (any leading shape). Normal ordering through power sums."""
    sub = diff(L); out = 0.0
    for c, s, order in ((C2, S2, 2), (C3, S3, 3)):
        F = smear(L, s)[sub]                                           # F[n, x] = f(n - x)
        p1, p2 = occ @ F.T, occ @ (F ** 2).T
        if order == 2:
            out = out + c * ((p1 ** 2 - p2) / 2).sum(-1)
        else:
            out = out + c * ((p1 ** 3 - 3 * p1 * p2 + 2 * (occ @ (F ** 3).T)) / 6).sum(-1)
    return out


def potential_positions(L, r):
    """V for nucleon positions r[..., A] (site indices)."""
    r = np.asarray(r); occ = np.zeros(r.shape[:-1] + (L ** 3,))
    for i in range(r.shape[-1]):
        np.add.at(occ, tuple(np.indices(r.shape[:-1])) + (r[..., i],), 1.0)
    return potential_occ(L, occ)


def lanczos_spectrum(H, v, m):
    """Ritz values and squared first components of m Lanczos steps from the unit vector v."""
    al, be, prev, b = [], [], None, 0.0
    for _ in range(m):
        w = H(v); a = np.vdot(v, w).real; w -= a * v
        if prev is not None:
            w -= b * prev
        b = float(np.linalg.norm(w)); al.append(a); be.append(b)
        if b < 1e-9:
            break
        prev, v = v, w / b
    out = []
    for k in (len(al) - min(30, len(al) // 4), len(al)):                # a shorter recursion as a convergence check
        e, u = np.linalg.eigh(np.diag(al[:k]) + np.diag(be[:k - 1], 1) + np.diag(be[:k - 1], -1)); out.append((e, u[0] ** 2))
    return out


def gauss_filter(step, psi, sigma, theta, n):
    """Eigenvector of the product-formula step next to psi: two-sided Gaussian window of rms sigma (in steps) over 2n + 1 powers.
    step(v) applies S(dt) in the zero-momentum sector, where S is symmetric, so its inverse is conj(S conj(v)).
    theta is the phase per step, S x = exp(-i theta) x. Returns the unit vector, its phase per step and its residual."""
    acc = psi.copy()
    for sg in (1, -1):
        v = psi.copy()
        if sg < 0:
            np.conjugate(v, out=v)
        for k in range(1, n + 1):
            v = step(v); c = np.exp(-(k / sigma) ** 2 / 2) * np.exp(1j * theta * k)       # for the inverse, conj(v) carries conj(c)
            acc += c * v if sg > 0 else np.conjugate(c * v)
    acc /= np.linalg.norm(acc); y = step(acc.copy()); ov = np.vdot(acc, y)
    y -= ov * acc
    return acc, -float(np.angle(ov)), float(np.linalg.norm(y))


def expect_W(v, K, V):
    """<v|[V,[V,K]]|v> and <v|[K,[K,V]]|v> for a vector v, K a function and V the diagonal."""
    Kv, Vv = K(v), V * v
    vvk = 2 * np.vdot(V * Vv, Kv).real - 2 * np.vdot(Vv, K(Vv)).real
    kkv = 2 * np.vdot(K(Kv), Vv).real - 2 * np.vdot(Kv, V * Kv).real
    return float(vvk), float(kkv)


def study(out, psi, E0, gap, V, K0, Kq, J, make_steps, dts, lanczos_m, taus=TAUS, log=print, parts=("chapter", "shifted", "filtered"), J2=None):
    """Everything that is computed from one exact ground state. psi: unit ground state in the zero-momentum sector. K0, Kq: kinetic
    energy in the sectors of psi and of J psi. V: diagonal. make_steps(dt) returns the two step functions (they may overwrite their input).
    Fills out with the exact correlator, the W moments and the three biases on the grid of taus."""
    phi = J(psi); S0 = float(np.vdot(phi, phi).real)
    (es, ws), (e, w) = lanczos_spectrum(lambda v: Kq(v) + V * v, phi / np.sqrt(S0), lanczos_m)
    C = {t: complex(S0 * np.sum(w * np.exp(-1j * (e - E0) * t))) for t in taus}
    el = int(np.argmax(w > 1e-9))                                        # lowest state with weight (round-off copies of lower states have none)
    chk = max(abs(C[t] - S0 * np.sum(ws * np.exp(-1j * (es - E0) * t))) for t in taus)
    # moments of W = [V,[V,K]]/24 - [K,[K,V]]/12
    vvk0, kkv0 = expect_W(psi, K0, V); vvkq, kkvq = expect_W(phi, Kq, V)
    chi = Kq(phi) - J(K0(psi))                                           # [K, J] psi
    wb = float(np.vdot(phi, Kq(V * chi) - V * Kq(chi)).real) / 6 / S0     # <J+ W_b J>/<J+ J> = Re <J+ [K,V] [K,J]>/6, eigenstate form
    del chi
    Kp = K0(psi); Wa = -(V * V * Kp - 2 * V * K0(V * psi) + K0(V * V * psi)) / 24; su = 0.0 if J2 is None else float(np.vdot(J2 * psi, K0(V * psi) - V * Kp).real) / 6     # d<J+J>/d dt^2 from exp(dt^2 [K,V]/12)
    out.update(E0=float(E0), gap=float(gap), static_strength=S0, lanczos_steps=len(e), lanczos_check=float(chk),
               recoil_energy=float(e[el] - E0), elastic_weight=float(S0 * w[(e > e[el] - 1e-4) & (e < e[el] + 1e-4)].sum()), kinetic=float(np.vdot(psi, Kp).real), exact={f"{t:g}": [C[t].real, C[t].imag] for t in taus}, first_moment=float(S0 * np.sum(w * (e - E0))),
               W=dict(ground_full=vvk0 / 24 - kkv0 / 12, ground_local=-vvk0 / 24, inserted_full=(vvkq / 24 - kkvq / 12) / S0,
                      inserted_a=-vvkq / 24 / S0, inserted_b=wb, static_rotation=su,
                      ground_rms=float(np.sqrt(max(np.vdot(Wa, Wa).real - (vvk0 / 24) ** 2, 0.0)))), rows=[])
    W = out["W"]; W["moment"] = W["inserted_full"] - W["ground_full"]; W["moment_local"] = W["inserted_a"] + W["inserted_b"] - W["ground_local"]
    log(json.dumps({k: v for k, v in out.items() if k != "rows"}))
    for dt in dts:
        step0, stepq = make_steps(dt); nmax = round(max(taus) / dt)
        hit = {k: t for t in taus for k in [round(t / dt)] if abs(k * dt - t) < 1e-9}
        row = dict(dt=dt)
        if "filtered" in parts:
            th = -float(np.angle(np.vdot(psi, step0(psi.copy())))); sig = 4.0 / gap / dt; n = int(np.ceil(3.5 * sig))
            X, th, res = gauss_filter(step0, psi, sig, th, n)
            row.update(filter_steps=2 * n, eigen_residual=res, E0_shift=th / dt - E0, first_order_shift=dt * dt * W["ground_full"],
                       infidelity=float(1 - abs(np.vdot(X, psi)) ** 2))
            fc = J(X); c = fc.copy()
        if "chapter" in parts or "shifted" in parts:
            a, b = phi.copy(), psi.copy()
        for k in range(nmax + 1):
            if k in hit:
                t = hit[k]; r = dict(row, tau=t, C_abs=abs(C[t]))
                if "filtered" in parts:
                    d = complex(np.vdot(fc, c) * np.exp(1j * th * k)) - C[t]; r.update(filtered=abs(d), d_filtered=[d.real, d.imag])
                if "chapter" in parts or "shifted" in parts:
                    ca = complex(np.vdot(phi, a) * np.exp(1j * E0 * t)); s0 = complex(np.vdot(psi, b) * np.exp(1j * E0 * t))
                    r.update(chapter=abs(ca - C[t]), shifted=abs(ca / (s0 / abs(s0)) - C[t]), ground_survival=abs(s0))
                out["rows"].append(r); log(json.dumps(r))
            if k < nmax:
                if "filtered" in parts:
                    c = stepq(c)
                if "chapter" in parts or "shifted" in parts:
                    a, b = stepq(a), step0(b)
    return out
