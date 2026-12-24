"""Hartree-Fock for A = 4, 8, 12, 16 with the SU(4)-averaged chapter couplings on L^3 (same orbitals for all four species).

E[phi] = 4 sum_i <phi_i|K|phi_i> + 6 C sum_x rho^2 + 4 D sum_x rho^3, rho = density of one species.
For an SU(4) singlet (A = 4n) the first-order spin term dC sum SWAP vanishes, so this is also the energy with C_t, C_s.
Minimized by preconditioned gradient flow from localized, cluster and random starts. Writes hartree_fock.json and
the lowest localized orbitals (hf_orbitals.npz).
"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
T, C, D3 = 10.5794, (-93.62603676576626 - 82.19588249227264) / 2, 126.95408872270792


def kinetic(L):
    k = 2 * np.pi * np.arange(L) / L
    e = 2 * T * (1 - np.cos(k))
    return e[:, None, None] + e[None, :, None] + e[None, None, :]


def apply_k(phi, ek, L):
    return np.fft.ifftn(np.fft.fftn(phi.reshape(-1, L, L, L), axes=(1, 2, 3)) * ek, axes=(1, 2, 3)).real.reshape(phi.shape)


def energy(phi, ek, L):
    rho = (phi ** 2).sum(0)
    kin = 4 * np.sum(phi * apply_k(phi, ek, L))
    return kin + 6 * C * np.sum(rho ** 2) + 4 * D3 * np.sum(rho ** 3), kin


def relax(phi, L, nit=20000, dt=0.004):
    ek = kinetic(L)
    prop = np.exp(-dt * ek)
    last = 1e9
    for it in range(nit):
        rho = (phi ** 2).sum(0)
        u = 3 * C * rho + 3 * D3 * rho ** 2                       # dE/d(4 rho)
        phi = phi * np.exp(-dt * u / 2)
        phi = np.fft.ifftn(np.fft.fftn(phi.reshape(-1, L, L, L), axes=(1, 2, 3)) * prop, axes=(1, 2, 3)).real.reshape(phi.shape)
        phi = phi * np.exp(-dt * u / 2)
        q, r = np.linalg.qr(phi.T)
        phi = (q * np.sign(np.diag(r))).T
        if it % 200 == 199:
            e = energy(phi, ek, L)[0]
            if abs(e - last) < 1e-9:
                break
            last = e
    return phi, energy(phi, ek, L), it


def gauss(L, centre, b2):
    x = np.array(np.unravel_index(np.arange(L ** 3), (L, L, L))).T
    d = np.abs(x - np.asarray(centre))
    d = np.minimum(d, L - d)
    return np.exp(-(d ** 2).sum(1) / (2 * b2)), (x - np.asarray(centre) + L / 2) % L - L / 2


if __name__ == "__main__":
    rng = np.random.default_rng(12)
    out, orb = {}, {}
    for L in (4, 6, 8):
        ek = np.sort(kinetic(L).ravel())
        for n in (1, 2, 3, 4):
            starts = {}
            for b2 in (0.5, 1.0, 2.0):
                g, d = gauss(L, (L // 2,) * 3, b2)
                starts[f"compact b2={b2}"] = np.array([g] + [g * d[:, a] for a in range(n - 1)])
                cs = [(1, 1, 1), (1 + L // 2, 1, 1), (1, 1 + L // 2, 1 + L // 2), (1 + L // 2, 1 + L // 2, 1)][:n]
                starts[f"clusters b2={b2}"] = np.array([gauss(L, c, b2)[0] for c in cs])
            for s in range(3):
                starts[f"random {s}"] = rng.normal(size=(n, L ** 3))
            res = {}
            best = None
            for name, p in starts.items():
                q, _ = np.linalg.qr(p.T)
                phi, (e, kin), it = relax(q.T, L)
                rho = (phi ** 2).sum(0)
                res[name] = dict(E=float(e), kinetic=float(kin), max_density=float(rho.max()), iterations=it + 1)
                if best is None or e < best[0]:
                    best = (e, phi, name)
            free = 4 * ek[:n].sum()
            rho0 = n / L ** 3
            unif = free + L ** 3 * (6 * C * rho0 ** 2 + 4 * D3 * rho0 ** 3)
            out[f"A{4*n}_L{L}"] = dict(best=float(best[0]), best_start=best[2], plane_wave_uniform_density=float(unif), runs=res)
            orb[f"A{4*n}_L{L}"] = best[1]
            print(f"A={4*n} L={L}: HF {best[0]:.4f} ({best[2]}), max rho {np.max((best[1]**2).sum(0)):.3f}; plane waves {unif:.4f};",
                  {k: round(v['E'], 3) for k, v in res.items()}, flush=True)
    json.dump(out, open(os.path.join(HERE, "hartree_fock.json"), "w"), indent=1)
    np.savez_compressed(os.path.join(HERE, "hf_orbitals.npz"), **orb)
