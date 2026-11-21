"""Classical holonomy theta(t) + Gaussian fermions (Ehrenfest) for the gauged free ladder (g_SMG = 0) at target scale.
H = (e2 Lx/2) E^2 + sum_I H_I(q_I theta), uniform link phase theta/Lx, antiperiodic.  Flavors (3,4,5); arm 'af' has Chern
signs (+,+,-), arm 'ctl' (+,+,+).  Variant 'A-only' multiplies the link phase by rowmask [1,1,0,0] (the copy rule of
candidate (1): the far rows do not see the holonomy).  Outputs the frequency of E(t), the stiffness count
R = 2 pi omega^2 / (e2 v) with v = 2, the flavor-resolved changes on rows 0-1 and rows 2-3 and their gauge charge."""
import numpy as np, sys
sys.dont_write_bytecode = True
from ladder import hmat
from scipy.optimize import curve_fit
np.set_printoptions(precision=4, suppress=True, linewidth=170)


def run(Lx, Ly, arm, e2, kick, T, dt=0.05, rowmask=None, quiet=False):
    qs = (3, 4, 5); conj = (False, False, True) if arm == "af" else (False, False, False)
    N = Lx * Ly
    parts = []
    for I in range(3):
        H0 = hmat(Lx, Ly, q=1.0, theta=0.0, conj=conj[I], bc=-1, rowmask=rowmask)
        # forward part with weights: H(theta) = Hc + sum_w exp(i q w theta / Lx) F_w + h.c.
        Fs = {}
        for w in (0.5, 1.0):
            rm = rowmask if rowmask is not None else [1] * Ly
            Fs[w] = None
        # numerical decomposition: H(theta) - H(0) known through hmat; use two masks
        parts.append(conj[I])
    def h(I, th):
        return hmat(Lx, Ly, q=qs[I], theta=th, conj=conj[I], bc=-1, rowmask=rowmask)
    def dh(I, th, eps=1e-4):
        return (h(I, th + eps) - h(I, th - eps)) / (2 * eps)
    rho = []
    for I in range(3):
        e, v = np.linalg.eigh(h(I, 0.0)); rho.append(v[:, :N // 2] @ v[:, :N // 2].conj().T)
    def rows(r):
        return np.real(np.diag(r)).reshape(Lx, Ly).sum(0)
    r0 = [rows(r) for r in rho]
    def force(th):
        return -sum(np.real(np.sum(dh(I, th) * rho[I].T)) for I in range(3))
    def energy(th):
        return sum(np.real(np.sum(h(I, th) * rho[I].T)) for I in range(3))
    th, E = 0.0, float(kick); rec = []
    en0 = energy(0.0)
    nst = int(T / dt)
    for n in range(nst + 1):
        if n % 10 == 0:
            d = [rows(rho[I]) - r0[I] for I in range(3)]
            rec.append([n * dt, th, E, energy(th) - en0] + [x for dd in d for x in dd])
        E += dt / 2 * force(th)
        thm = th + dt / 2 * e2 * Lx * E
        for I in range(3):
            w, V = np.linalg.eigh(h(I, thm)); U = (V * np.exp(-1j * dt * w)) @ V.conj().T
            rho[I] = U @ rho[I] @ U.conj().T
        th += dt * e2 * Lx * E
        E += dt / 2 * force(th)
    rec = np.array(rec)
    f = lambda t, A, w, ph, gam, c: A * np.cos(w * t + ph) * np.exp(-gam * t) + c
    w0 = np.sqrt(e2 * 100 * 2 / (2 * np.pi)) if rowmask is None else np.sqrt(e2 * 70 * 2 / (2 * np.pi))
    try:
        po, _ = curve_fit(f, rec[:, 0], rec[:, 2], p0=[kick, w0, 0, 0, 0])
    except Exception:
        po = [np.nan] * 5
    om = abs(po[1]); R = 2 * np.pi * om ** 2 / (e2 * 2)
    dN = rec[:, 4:].reshape(len(rec), 3, Ly)
    A = dN[:, :, :Ly // 2].sum(2); B = dN[:, :, Ly // 2:].sum(2)
    q = np.array(qs, float)
    # slopes of dN_A vs theta/2pi by least squares
    x = rec[:, 1] / (2 * np.pi)
    slA = [np.dot(x, A[:, I]) / np.dot(x, x) for I in range(3)]
    slB = [np.dot(x, B[:, I]) / np.dot(x, x) for I in range(3)]
    QA = A @ q; QB = B @ q
    print(f"{Lx}x{Ly} arm={arm} mask={'all rows' if rowmask is None else rowmask} e2={e2} kick={kick}: omega={om:.4f} damping={po[3]:+.5f} R={R:.2f} "
          f"theta_max={np.max(np.abs(rec[:,1])):.3f} ({np.max(np.abs(rec[:,1]))/(2*np.pi):.2f} windings) fermion energy max {np.max(rec[:,3]):.3f}")
    print(f"     slopes dN/(theta/2pi): near rows {np.array(slA)}, far rows {np.array(slB)};  gauge charge slope near {np.dot(q, slA):+.3f}, far {np.dot(q, slB):+.3f};"
          f"  max|sum q dN_far| = {np.max(np.abs(QB)):.4f}")
    return rec


if __name__ == "__main__":
    for Lx in (16, 32):
        for arm in ("af", "ctl"):
            run(Lx, 4, arm, 0.01, 2, 60.0)
    run(32, 4, "af", 0.01, 2, 60.0, rowmask=[1, 1, 0, 0])
    run(32, 4, "ctl", 0.01, 2, 60.0, rowmask=[1, 1, 0, 0])
    run(32, 4, "af", 0.01, 12, 60.0)
    run(32, 4, "af", 0.0025, 2, 100.0)
