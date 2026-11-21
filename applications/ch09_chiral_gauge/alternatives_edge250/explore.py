"""How long must the preparation ramp and the pump be?  Separates the two and the Trotter step.
(1) pump alone from the exact ground state (what a Givens-network preparation would give), Trotterized
(2) preparation ramp alone, Trotterized, bulk excitations measured in the final Hamiltonian
(3) trivial-insulator control for the pump."""
import numpy as np, sys
from wil import H_square, ring_index
from pump_rt import expl, sched, region_stats
np.set_printoptions(linewidth=220, precision=3, suppress=True)
ORDER = ["on", "xe", "xo", "ye", "yo"]


def sweep(phi, n, c, th, lam, dt, k, M=1.0, chir=1):
    Hon, layers = H_square(n, M=M, chir=chir, theta=th, c=c, lam=lam, parts=True)
    mats = {"on": Hon, **layers}
    for name in (ORDER if k % 2 == 0 else ORDER[::-1]):
        phi = expl(mats[name], dt) @ phi
    return phi


def gs(n, c, M=1.0, chir=1, th=0.0):
    e, v = np.linalg.eigh(H_square(n, M=M, chir=chir, theta=th, c=c))
    return v[:, :n * n].astype(complex)


def pump_only(n, c, dt, n_pump, M=1.0, chir=1, qth=2 * np.pi, n_settle=0):
    ring = ring_index(n).ravel(); reg = [a for a in range(n * n) if ring[a] < c]
    out = []
    for on in (True, False):
        phi = gs(n, c, M=M, chir=chir)
        for k in range(n_pump + n_settle):
            th = qth * sched((k + 0.5) / n_pump) if on else 0.0
            phi = sweep(phi, n, c, th, 1.0, dt, k, M=M, chir=chir)
        out.append(region_stats(phi, n, reg))
    return out[0][0] - out[1][0], out[0][1]


def prep_only(n, dt, n_prep, M=1.0, chir=1, power=1):
    N = n * n
    phi = np.zeros((2 * N, N), complex)
    comp = 0 if chir * (M - 2.0) < 0 else 1
    for a in range(N):
        phi[2 * a + comp, a] = 1.0
    for k in range(n_prep):
        x = (k + 0.5) / n_prep
        lam = sched(x) if power == 1 else 0.5 + 0.5 * np.sign(2 * x - 1) * abs(2 * x - 1) ** power   # slow near lam=1/2
        phi = sweep(phi, n, 0, 0.0, lam, dt, k, M=M, chir=chir)
    e, v = np.linalg.eigh(H_square(n, M=M, chir=chir))
    occ = (np.abs(v.conj().T @ phi) ** 2).sum(1)
    return occ[e > 0.9].sum() + (1 - occ[e < -0.9]).sum(), phi


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    c = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    ring = ring_index(n).ravel(); reg = [a for a in range(n * n) if ring[a] < c]
    e0 = np.linalg.eigvalsh(H_square(n, lam=0.5))
    print(f"n={n} c={c}: lowest |E| at the critical point lam=1/2: {np.abs(e0).min():.3f}; final rim spacing {np.diff(np.sort(np.linalg.eigvalsh(H_square(n))))[n*n-1]:.3f}")
    print("-- (1) pump alone from the exact ground state: dN(region) [static -0.96..-0.98], Var; trivial control dN")
    for dt, n_pump in [(0.25, 16), (0.25, 32), (0.35, 12), (0.35, 24), (0.5, 8), (0.5, 12), (0.5, 16), (0.5, 24), (0.7, 8), (0.7, 12), (0.7, 16), (1.0, 8), (1.0, 12)]:
        d, v = pump_only(n, c, dt, n_pump)
        dtv, _ = pump_only(n, c, dt, n_pump, M=-1.0)
        print(f"   dt={dt:.2f} sweeps={n_pump:3d} T={dt*n_pump:5.1f}: dN={d:+.3f} Var={v:.2f}   trivial control dN={dtv:+.4f}")
    print("-- (2) preparation ramp alone: bulk particles+holes left (|E|>0.9 of the final H)")
    for dt, n_prep, p in [(0.25, 40, 1), (0.25, 80, 1), (0.35, 30, 1), (0.35, 60, 1), (0.5, 20, 1), (0.5, 40, 1), (0.5, 80, 1),
                          (0.25, 40, 3), (0.25, 80, 3), (0.35, 30, 3), (0.35, 60, 3), (0.5, 20, 3), (0.5, 40, 3)]:
        ex, _ = prep_only(n, dt, n_prep, power=p)
        print(f"   dt={dt:.2f} sweeps={n_prep:3d} T={dt*n_prep:5.1f} schedule={'sin^2' if p==1 else 'cubic-slow'}: bulk excitations={ex:.3f}")
    print("-- (3) Trotter step alone: holding the exact ground state for 10 sweeps, apparent excitations")
    for dt in (0.25, 0.35, 0.5, 0.7):
        phi = gs(n, c)
        for k in range(10):
            phi = sweep(phi, n, c, 0.0, 1.0, dt, k)
        e, v = np.linalg.eigh(H_square(n))
        occ = (np.abs(v.conj().T @ phi) ** 2).sum(1)
        print(f"   dt={dt:.2f}: apparent bulk excitations {occ[e > 0.9].sum() + (1 - occ[e < -0.9]).sum():.4f}")
