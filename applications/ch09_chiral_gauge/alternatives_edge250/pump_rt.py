"""Real-time emulation of the circuit for the background-field inflow test (free fermions, one species).
Product state -> ramp of the hopping (state preparation) -> ramp of the rim holonomy (pump) -> read site occupations.
Each sweep applies the five layers (on-site, x-even, x-odd, y-even, y-odd) once, exactly, in alternating order,
which is what the counted circuit does.  Reports the fermion number that leaves the readout region (site rings < c)."""
import numpy as np, sys, itertools
from wil import H_square, site_weights, ring_index
np.set_printoptions(linewidth=220, precision=3, suppress=True)


def expl(h, dt):
    e, v = np.linalg.eigh(h)
    return (v * np.exp(-1j * dt * e)) @ v.conj().T


def sched(x):          # smooth 0 -> 1
    return np.sin(0.5 * np.pi * np.clip(x, 0, 1)) ** 2


def run(n, c, qtheta_max, chir=1, M=1.0, dt=0.7, n_prep=20, n_pump=10, n_hold=0, hop=True, pump=True):
    N = n * n
    phi = np.zeros((2 * N, N), complex)
    # product state: fill the on-site level of energy -|M-2r| (the lam=0 ground state)
    mo = chir * (M - 2.0)
    comp = 0 if mo < 0 else 1
    for a in range(N):
        phi[2 * a + comp, a] = 1.0
    order = ["on", "xe", "xo", "ye", "yo"]
    k = 0
    total = n_prep + n_pump + n_hold
    for sweep in range(total):
        if sweep < n_prep:
            lam = sched((sweep + 0.5) / n_prep) if hop else 0.0
            th = 0.0
        else:
            lam = 1.0 if hop else 0.0
            th = qtheta_max * sched((sweep - n_prep + 0.5) / n_pump) if (pump and n_pump > 0) else 0.0
        Hon, layers = H_square(n, M=M, chir=chir, q=1.0, theta=th, c=c, lam=lam, parts=True)
        mats = {"on": Hon, **layers}
        seq = order if k % 2 == 0 else order[::-1]
        for name in seq:
            phi = expl(mats[name], dt) @ phi
        k += 1
    w = (np.abs(phi) ** 2).reshape(N, 2, -1).sum(1).sum(1)
    # correlation matrix for variance of region number
    return phi, w


def region_stats(phi, n, region_sites):
    N = n * n
    P = phi @ phi.conj().T                               # <c_a^dag c_b>^* single-particle density matrix
    idx = np.array([2 * a + s for a in region_sites for s in (0, 1)])
    PR = P[np.ix_(idx, idx)]
    mean = np.trace(PR).real
    var = (np.trace(PR) - np.trace(PR @ PR)).real        # Gaussian state: Var(N_R) = tr P_R (1 - P_R)
    return mean, var


def bulk_excitations(phi, n, c, qth, chir=1, M=1.0):
    """particles left above +0.9 and holes below -0.9 in the final Hamiltonian (bulk excitations of the prep)."""
    H = H_square(n, M=M, chir=chir, theta=qth, c=c)
    e, v = np.linalg.eigh(H)
    occ = (np.abs(v.conj().T @ phi) ** 2).sum(1)
    return occ[e > 0.9].sum(), (1 - occ[e < -0.9]).sum()


if __name__ == "__main__":
    for n, c in [(6, 1), (8, 1), (8, 2)]:
        ring = ring_index(n).ravel()
        reg = [a for a in range(n * n) if ring[a] < c]
        # static reference: fixed-N ground state
        def stat(qth, chir=1, M=1.0):
            e, v = np.linalg.eigh(H_square(n, M=M, chir=chir, theta=qth, c=c))
            return region_stats(v[:, :n * n], n, reg)
        s0, v0 = stat(0.0); s1, v1 = stat(2 * np.pi)
        print(f"\n==== n={n} c={c}: readout region = site rings < {c} ({len(reg)} sites); static dN at q*theta=2pi: {s1-s0:+.3f}, Var(N_reg)={v0:.2f}")
        print("  dt   prep pump | dN(pump - no pump) chir=+1   chir=-1 | Var(N_reg) | bulk particles, holes left by the prep | T-sweeps")
        for dt, n_prep, n_pump in [(0.5, 20, 10), (0.5, 30, 14), (0.7, 12, 8), (0.7, 16, 8), (0.7, 20, 10), (0.7, 30, 14),
                                   (1.0, 10, 6), (1.0, 14, 8), (1.0, 20, 10), (1.2, 12, 6), (1.2, 16, 8)]:
            res = []
            for chir in (+1, -1):
                phi1, _ = run(n, c, 2 * np.pi, chir=chir, dt=dt, n_prep=n_prep, n_pump=n_pump)
                phi0, _ = run(n, c, 2 * np.pi, chir=chir, dt=dt, n_prep=n_prep, n_pump=n_pump, pump=False)
                m1, va1 = region_stats(phi1, n, reg); m0, va0 = region_stats(phi0, n, reg)
                res.append((m1 - m0, va1, va0))
            bp, bh = bulk_excitations(phi0, n, c, 0.0, chir=-1)
            print(f"  {dt:.1f}  {n_prep:3d}  {n_pump:3d}  |   {res[0][0]:+.3f}                  {res[1][0]:+.3f} | {res[0][1]:.2f} {res[0][2]:.2f} | {bp:.3f} {bh:.3f} | {n_prep+n_pump}")
        # controls at one setting
        dt, n_prep, n_pump = 0.7, 20, 10
        for name, kw in [("trivial insulator M=-1", dict(M=-1.0)), ("hopping removed", dict(hop=False))]:
            phi1, _ = run(n, c, 2 * np.pi, dt=dt, n_prep=n_prep, n_pump=n_pump, **kw)
            phi0, _ = run(n, c, 2 * np.pi, dt=dt, n_prep=n_prep, n_pump=n_pump, pump=False, **kw)
            m1, va1 = region_stats(phi1, n, reg); m0, va0 = region_stats(phi0, n, reg)
            print(f"  CONTROL {name}: dN = {m1-m0:+.4f}, Var = {va1:.3f}")
        # common field for charges 3,4,5: theta_max = 2 pi / 5  -> q*theta = 2 pi q / 5
        for q, chir in [(3, 1), (4, 1), (5, -1), (5, 1)]:
            phi1, _ = run(n, c, 2 * np.pi * q / 5, chir=chir, dt=dt, n_prep=n_prep, n_pump=n_pump)
            phi0, _ = run(n, c, 0.0, chir=chir, dt=dt, n_prep=n_prep, n_pump=n_pump, pump=False)
            m1, va1 = region_stats(phi1, n, reg); m0, va0 = region_stats(phi0, n, reg)
            print(f"  common field theta_max=2pi/5: q={q} chir={chir:+d}: dN = {m1-m0:+.3f} (continuum {-chir*q/5:+.2f}), Var={va1:.2f}")
