"""Squared overlap of preparable references with the fixed-node A = 8 or 12 ground state on 8^3.

Inputs: walker dumps of gfmc (v*.bin drawn from Psi_T^2, m*.bin from Psi_T Psi_0), the pair-function file, psi4.
With Phi a reference and unnormalized Psi_T:
  O(Phi) = |<Phi|Psi_0>|^2 / (<Phi|Phi><Psi_0|Psi_0>) = E_m[Phi/Psi_T]^2 * (<Psi_T|Psi_T>/<Phi|Phi>) * w_T,
  w_T    = |<Psi_T|Psi_0>|^2/norms, from the decay of ln Z(beta) (projection amplitudes against Euclidean time),
  <Psi_T|Psi_T>/<Phi|Phi> = E_Phi[Psi_T/Phi] / E_v[Phi/Psi_T], E_Phi over samples of Phi^2.
References
  hub_clusters : antisymmetrized product of n alphas, each phi(r1-r4)phi(r2-r4)phi(r3-r4), nucleon 4 uniform (P = 0)
  hf_det, hf_det_P0, brink_det(_P0), planewave_det : determinants per species, without and with total-momentum projection
Usage: overlaps.py DATADIR n pars tag w_T w_T_err     -> overlaps_A{4n}.json
"""
import itertools, json, os, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
L, N = 8, 512
X = np.array(np.unravel_index(np.arange(N), (L, L, L))).T
DIF = np.ravel_multi_index(((X[:, None] - X[None]) % L).transpose(2, 0, 1), (L, L, L))
ADD = np.ravel_multi_index(((X[:, None] + X[None]) % L).transpose(2, 0, 1), (L, L, L))
rng = np.random.default_rng(5)


def read(path):
    r = np.fromfile(path, np.dtype([("lp", "f8"), ("s", "f8"), ("w", "f8"), ("p", "i2", 12)]))
    return r["lp"], r["s"], r["w"], r["p"].astype(int)


def perm_sign(p):
    return (-1) ** sum(p[i] > p[j] for i in range(len(p)) for j in range(i + 1, len(p)))


def hub(phi, p, n):
    """Antisymmetrized hub product P_A Phi_prod (projector normalization), and Phi_prod itself. p: (M, 4n) sites."""
    q = p[:, :4 * n].reshape(-1, 4, n)
    perms = list(itertools.permutations(range(n)))
    A = [phi[DIF[q[:, s][:, :, None], q[:, 3][:, None, :]]] for s in range(3)]       # (M, i, l)
    dets = [np.linalg.det(a) for a in A]
    prod = np.prod([np.einsum("mii->mi", a).prod(1) for a in A], axis=0)
    f = float(len(perms))
    # sum over permutations of species 1-3 relative to species 4 factorizes into three determinants
    return dets[0] * dets[1] * dets[2] / f ** 3, prod


def dets(orb, p, n, shifts=None):
    """prod_species det[phi_a(r_i)], optionally averaged over the lattice translations. orb: (n, N)."""
    q = p[:, :4 * n].reshape(-1, 4, n)
    if shifts is None:
        return np.prod([np.linalg.det(orb.T[q[:, s]]) for s in range(4)], axis=0)
    out = np.zeros(len(q))
    for a in shifts:
        qa = DIF[q, a]
        out += np.prod([np.linalg.det(orb.T[qa[:, s]]) for s in range(4)], axis=0)
    return out / len(shifts)


def sample_det(orb, n, M):
    """Exact samples of |det|^2 for orthonormal orbitals (projection determinantal process), four species."""
    out = np.zeros((M, 12), np.int16)
    for m in range(M):
        for s in range(4):
            V = orb.T.copy()                                       # (N, n)
            for i in range(n):
                pr = np.clip((V ** 2).sum(1), 0, None); pr /= pr.sum()
                k = rng.choice(N, p=pr)
                out[m, s * n + i] = k
                u = V[k] / np.linalg.norm(V[k])
                V -= np.outer(V @ u, u)
            q = out[m, s * n:(s + 1) * n]
            out[m, s * n:(s + 1) * n] = rng.permutation(q)
    return out


def psiT(data, pars, n, conf, tag):
    a, b = os.path.join(data, f"ev_{tag}.in"), os.path.join(data, f"ev_{tag}.out")
    conf.astype(np.int16).tofile(a)
    subprocess.run([os.path.join(data, "gfmc"), f"L={L}", f"n={n}", f"psi4={data}/psi4_L{L}.bin", f"pars={pars}", f"eval={a}", f"out={b}"], check=True)
    z = np.fromfile(b).reshape(-1, 2)
    os.remove(a); os.remove(b)
    return z[:, 0], z[:, 1]


def mean_err(x, w=None, nb=20):
    k = len(x) // nb * nb
    b = x[:k].reshape(nb, -1).mean(1)
    return b.mean(), b.std(ddof=1) / np.sqrt(nb)


def main():
    data, n, pars, tag, wT, wTe = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4], float(sys.argv[5]), float(sys.argv[6])
    lv, sv, _, pv = read(os.path.join(data, f"v{tag}.bin"))
    lm, sm, _, pm = read(os.path.join(data, f"m{tag}.bin"))
    sel = lambda k, M: rng.permutation(k)[:M]                                                        # noqa: E731
    off = lv.max()
    out = dict(A=4 * n, w_T=[wT, wTe], refs={})
    MV, MM, MP = 20000, 40000, 40000
    iv, im = sel(len(lv), MV), sel(len(lm), MM)
    lv, sv, pv, lm, sm, pm = lv[iv], sv[iv], pv[iv], lm[im], sm[im], pm[im]

    def record(name, fv, fm, r, extra):
        """fv, fm = <x|Phi>/Psi_T on the two samples, r = Psi_T/Phi on samples of Phi^2 (Phi normalized to 1)."""
        a, ae = mean_err(fm); b, be = mean_err(fv); c, ce = mean_err(r)
        with_T = c * b
        o = a * a * (c / b) * wT
        oe = abs(o) * np.sqrt((2 * ae / a) ** 2 + (be / b) ** 2 + (ce / c) ** 2 + (wTe / wT) ** 2)
        out["refs"][name] = dict(overlap2=float(o), err=float(oe), overlap2_with_trial=float(with_T),
                                 err_trial=float(abs(with_T) * np.hypot(be / b, ce / c)), **extra)
        print(name, out["refs"][name], flush=True)

    # hub clusters
    phi = np.load(os.path.join(HERE, "hub_orbital_L8.npy")).astype(float)
    phi /= np.linalg.norm(phi)
    c4 = rng.integers(N, size=(MP, n))
    conf = np.zeros((MP, 12), int)
    conf[:, 3 * n:4 * n] = c4
    for s in range(3):
        conf[:, s * n:(s + 1) * n] = ADD[c4, rng.choice(N, size=(MP, n), p=phi ** 2)]
    lt, st = psiT(data, pars, n, conf, tag)
    pa, pr = hub(phi, conf, n)
    norm = N ** (-n / 2)
    NA, NAe = mean_err(pa / pr)
    # <Phi_A|Psi_T> = <Phi_prod|Psi_T> since Psi_T is antisymmetric; Phi_A = P_A Phi_prod / sqrt(NA)
    r = np.where(lt > -1e200, st * np.exp(lt - off), 0) / (pr * norm) / np.sqrt(NA)
    fv = hub(phi, pv, n)[0] * norm / np.sqrt(NA) * sv * np.exp(off - lv)
    fm = hub(phi, pm, n)[0] * norm / np.sqrt(NA) * sm * np.exp(off - lm)
    record("hub_clusters", fv, fm, r, dict(antisymmetrization_weight=[float(NA), float(NAe)], dilute_value=1 / float(np.prod(range(1, n + 1))) ** 3,
                                           zero_momentum_weight=1.0))

    # determinants
    refs = {}
    refs["hf_det"] = np.load(os.path.join(HERE, "hf_orbitals.npz"))[f"A{4*n}_L8"]
    k = 2 * np.pi * X[:, 0] / L
    refs["planewave_det"] = np.array([np.ones(N), np.cos(k), np.sin(k)][:n])
    cs = [(0, 0, 0), (4, 4, 0), (4, 0, 4)][:n]
    for b2 in (0.5, 0.8, 1.2):
        g = []
        for c in cs:
            d = np.abs(X - np.array(c)); d = np.minimum(d, L - d)
            g.append(np.exp(-(d ** 2).sum(1) / (2 * b2)))
        refs[f"brink_det_b2_{b2}"] = np.array(g)
    allsh = np.arange(N)
    for name, orb in refs.items():
        q, _ = np.linalg.qr(orb.T); orb = q.T
        ov = np.array([np.linalg.det(orb @ orb.T[DIF[:, a]]) for a in range(N)])       # <Phi|T_a|Phi> per species
        w0 = float(np.mean(ov ** 4))
        c = sample_det(orb, n, 4000)
        lt, st = psiT(data, pars, n, c, tag)
        d = dets(orb, c.astype(int), n)
        # normalized amplitude per labeled configuration: prod det / sqrt(n!)^4
        nf = np.prod(range(1, n + 1)) ** 2
        r = np.where(lt > -1e200, st * np.exp(lt - off), 0) / (d / nf)
        # Psi_T has P = 0, so the projected determinant gives the same amplitude with smaller variance
        nsv, nsm = 1500, 3000
        fv = dets(orb, pv[:nsv], n, allsh) / nf * sv[:nsv] * np.exp(off - lv[:nsv])
        fm = dets(orb, pm[:nsm], n, allsh) / nf * sm[:nsm] * np.exp(off - lm[:nsm])
        record(name, fv, fm, r, dict(zero_momentum_weight=w0))
        x = out["refs"][name]
        x["overlap2_after_P0"] = x["overlap2"] / w0
    json.dump(out, open(os.path.join(HERE, f"overlaps_A{4*n}.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
