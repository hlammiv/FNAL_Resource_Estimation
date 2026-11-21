"""Exact emulation of the smallest gauged ladder with a QUANTUM holonomy and free fermions (g_SMG = 0):
Lx = 4, Ly = 2, flavors of charge (3, 4, 5) with Chern signs (+,+,-) [anomaly-free arm] or (+,+,+) [control].
Uniform link phase theta/Lx, antiperiodic.  Fermion number per flavor and per cell momentum is conserved, so the
fermion space is prod_{flavor,k} C(4,2) = 6^6 = 46656; the rotor is a 128-point grid.  Split-step (rotor kinetic by FFT,
fermion blocks exactly).  Compared with (a) Ehrenfest: classical theta(t), Gaussian fermions; (b) Born-Oppenheimer rotor.
H = (g2 Lx / 2) E^2 + sum_I H_I(q_I theta),  [theta, E] = i."""
import numpy as np, sys, itertools, time
from scipy.linalg import expm, eigh
sys.dont_write_bytecode = True
from ladder import hmat
np.set_printoptions(precision=4, suppress=True, linewidth=170)
Lx, Ly = 4, 2
Nc = Lx // 2
ks = 2 * np.pi * np.arange(Nc) / Nc
norb = 2 * Ly


def bloch(q, theta, conj):
    """list over k of (norb x norb) Bloch matrices; APBC put in as a uniform pi/Lx phase."""
    H = hmat(Lx, Ly, q=1.0, theta=q * theta + np.pi, conj=conj, bc=1)
    out = []
    for k in ks:
        P = np.zeros((Lx * Ly, norb), complex)
        for m in range(Nc):
            for c in range(2):
                for y in range(Ly):
                    P[(2 * m + c) * Ly + y, c * Ly + y] = np.exp(1j * k * m) / np.sqrt(Nc)
        out.append(P.conj().T @ H @ P)
    return out


# two-particle (half-filled) Fock basis of one k block
pairs = [s for s in range(1 << norb) if bin(s).count("1") == Ly]
pidx = {s: i for i, s in enumerate(pairs)}
D = len(pairs)


def cdc(a, b):
    """matrix of c^dag_a c_b in the half-filled block basis."""
    M = np.zeros((D, D))
    for s in pairs:
        if not (s >> b) & 1:
            continue
        s1 = s ^ (1 << b)
        sg = (-1) ** bin(s1 & ((1 << b) - 1)).count("1")
        if (s1 >> a) & 1:
            continue
        s2 = s1 | (1 << a)
        sg *= (-1) ** bin(s1 & ((1 << a) - 1)).count("1")
        M[pidx[s2], pidx[s]] += sg
    return M


OPS = [[cdc(a, b) for b in range(norb)] for a in range(norb)]


def mb(h):
    return sum(h[a, b] * OPS[a][b] for a in range(norb) for b in range(norb))


NROW = [sum(OPS[c * Ly + y][c * Ly + y] for c in range(2)) for y in range(Ly)]   # row occupation in one block


def run(charges, conjs, g2, E0, label, Nth=64, dt=0.04, T=26.0):
    th = -np.pi / 2 + np.pi * np.arange(Nth) / Nth      # box [-pi/2, pi/2): E in even integers on this grid
    p = 2 * np.fft.fftfreq(Nth, d=1.0 / Nth)
    nF = len(charges)
    blocks = [(I, ik) for I in range(nF) for ik in range(Nc)]
    Hb = np.zeros((len(blocks), Nth, D, D), complex)
    for it, t in enumerate(th):
        for I in range(nF):
            hk = bloch(charges[I], t, conjs[I])
            for ik in range(Nc):
                Hb[I * Nc + ik, it] = mb(hk[ik])
    # Born-Oppenheimer potential and stiffness
    i0 = Nth // 2
    ev = np.zeros((len(blocks), Nth)); gs = [np.zeros((Nth, D), complex) for _ in blocks]
    for b in range(len(blocks)):          # diabatic continuation from theta = 0: follow the state by maximal overlap
        e, v = np.linalg.eigh(Hb[b, i0]); ev[b, i0] = e[0]; gs[b][i0] = v[:, 0]
        for rng_ in (range(i0 + 1, Nth), range(i0 - 1, -1, -1)):
            prev = gs[b][i0]
            for it in rng_:
                e, v = np.linalg.eigh(Hb[b, it]); ov = v.conj().T @ prev; j = np.argmax(np.abs(ov))
                ev[b, it] = e[j]; gs[b][it] = v[:, j] * ov[j] / abs(ov[j]); prev = gs[b][it]
    V = ev.sum(0)
    dth = th[1] - th[0]
    K = (V[i0 + 1] + V[i0 - 1] - 2 * V[i0]) / dth ** 2
    w_bo = np.sqrt(g2 * Lx * K)
    Hrot = np.diag(V - V[i0]).astype(complex)
    F = np.fft.fft(np.eye(Nth), axis=0) / np.sqrt(Nth)
    Hkin = F.conj().T @ np.diag(g2 * Lx / 2 * p ** 2) @ F
    eb, vb = eigh(Hkin + Hrot)
    print(f"\n=== {label}: charges {charges}, Chern signs {['-' if c else '+' for c in conjs]}, g2 = {g2}, kick E0 = {E0}")
    print(f"  BO: K = V''(0) = {K:.4f}; 2 pi Lx K / v(=2) = {2*np.pi*Lx*K/2:.3f} (continuum count sum q^2 x 2 edges = {2*sum(q*q for q in charges)});"
          f" omega_harm = {w_bo:.4f}; BO rotor levels E1-E0 = {eb[1]-eb[0]:.4f}, E2-E1 = {eb[2]-eb[1]:.4f}")
    # exact ground state of the coupled problem by imaginary-time split-step, then real time
    shape = (Nth,) + (D,) * len(blocks)
    def loc(psi, b, M):
        x = np.moveaxis(psi, b + 1, 1); sh = x.shape
        y = np.matmul(M, x.reshape(Nth, D, -1)).reshape(sh)
        return np.moveaxis(y, 1, b + 1)
    def apply_blocks(psi, U):
        for b in range(len(blocks)):
            psi = loc(psi, b, U[b])
        return psi
    def kin(psi, ph):
        return np.fft.ifft(ph.reshape((Nth,) + (1,) * len(blocks)) * np.fft.fft(psi, axis=0), axis=0)
    # start: BO ground state
    letters = "abcdefghij"[:len(blocks)]
    psi = np.einsum("t," + ",".join("t" + l for l in letters) + "->t" + letters, vb[:, 0], *gs)
    tau = 0.05
    Ui = np.array([[expm(-tau * Hb[b, it]) for it in range(Nth)] for b in range(len(blocks))])
    tau = 0.1
    Ui = np.array([[expm(-tau * Hb[b, it]) for it in range(Nth)] for b in range(len(blocks))])
    for n in range(120):
        psi = kin(psi, np.exp(-tau / 2 * g2 * Lx / 2 * p ** 2)); psi = apply_blocks(psi, Ui); psi = kin(psi, np.exp(-tau / 2 * g2 * Lx / 2 * p ** 2))
        psi /= np.linalg.norm(psi)
    def meas(psi):
        rho_th = (np.abs(psi) ** 2).reshape(Nth, -1).sum(1)
        mth = (rho_th * th).sum(); vth = (rho_th * th ** 2).sum() - mth ** 2
        pk = np.fft.fft(psi, axis=0) / np.sqrt(Nth); rho_p = (np.abs(pk) ** 2).reshape(Nth, -1).sum(1)
        mE = (rho_p * p).sum(); vE = (rho_p * p ** 2).sum() - mE ** 2
        nrow = np.zeros((nF, Ly))
        for b, (I, ik) in enumerate(blocks):
            for y in range(Ly):
                nrow[I, y] += np.vdot(psi, loc(psi, b, NROW[y])).real
        return mth, vth, mE, vE, nrow
    m0 = meas(psi)
    # rotor-fermion entanglement entropy of the ground state
    M = psi.reshape(Nth, -1); s = np.linalg.svd(M, compute_uv=False); pr = s ** 2; pr = pr[pr > 1e-14]
    Sent = -(pr * np.log(pr)).sum()
    # covariance of edge-A numbers of the first two flavors in the ground state
    def cov01(psi, lc):
        vecs = []
        for I in (0, 1):
            vec = np.zeros_like(psi)
            for b, (J, ik) in enumerate(blocks):
                if J == I:
                    vec += lc(psi, b, NROW[0])
            vecs.append(vec)
        n0 = np.vdot(psi, vecs[0]).real; n1 = np.vdot(psi, vecs[1]).real
        return np.vdot(vecs[0], vecs[1]).real - n0 * n1, np.vdot(vecs[0], vecs[0]).real - n0 ** 2
    c01, c00 = cov01(psi, loc)
    psi_cl = np.einsum(",".join(l for l in letters) + "->" + letters, *[gs[b][i0] for b in range(len(blocks))])
    def loc1(psi, b, M):
        x = np.moveaxis(psi, b, 0); sh = x.shape
        return np.moveaxis((M @ x.reshape(D, -1)).reshape(sh), 0, b)
    k01, k00 = cov01(psi_cl, loc1)
    print(f"  exact ground state: <theta^2> = {m0[1]:.4f} (harmonic g2 Lx/(2 omega) = {g2*Lx/(2*w_bo):.4f}), <E^2> = {m0[3]:.4f}, "
          f"rotor-fermion entanglement entropy = {Sent:.4f} nats")
    print(f"  edge-A number covariance, flavors q={charges[0]},{charges[1]}: quantum holonomy {c01:+.5f}, c-number theta=0 {k01:+.5f}, "
          f"prediction q1 q2 C1 C2 <theta^2>/(2 pi)^2 x slope^2;  Var(N_A, q={charges[0]}): {c00:.5f} vs {k00:.5f}")
    # kick and evolve
    psi = psi * np.exp(1j * E0 * th).reshape((Nth,) + (1,) * len(blocks))
    Ur = np.array([[expm(-1j * dt * Hb[b, it]) for it in range(Nth)] for b in range(len(blocks))])
    phk = np.exp(-1j * dt / 2 * g2 * Lx / 2 * p ** 2)
    nst = int(T / dt); rec = []
    for n in range(nst + 1):
        if n % 20 == 0:
            m = meas(psi); rec.append((n * dt, m[0], m[2], m[1]) + tuple((m[4] - m0[4]).ravel()))
        psi = kin(psi, phk); psi = apply_blocks(psi, Ur); psi = kin(psi, phk)
    rec = np.array(rec)
    # Ehrenfest: classical theta, Gaussian fermions (single-particle density matrices per block)
    def dH(q, t, cj, eps=1e-5):
        a = bloch(q, t + eps, cj); b_ = bloch(q, t - eps, cj); return [(x - y) / (2 * eps) for x, y in zip(a, b_)]
    rho = []
    for I in range(nF):
        hk = bloch(charges[I], 0.0, conjs[I])
        for ik in range(Nc):
            e, v = np.linalg.eigh(hk[ik]); rho.append(v[:, :Ly] @ v[:, :Ly].conj().T)
    thc, Ec = 0.0, float(E0); rec2 = []
    n0row = None
    def rows(rho):
        out = np.zeros((nF, Ly))
        for I in range(nF):
            for ik in range(Nc):
                d = np.real(np.diag(rho[I * Nc + ik]))
                for y in range(Ly):
                    out[I, y] += d[y] + d[Ly + y]
        return out
    n0row = rows(rho)
    for n in range(nst + 1):
        if n % 20 == 0:
            rec2.append((n * dt, thc, Ec) + tuple((rows(rho) - n0row).ravel()))
        # leapfrog: half kick E, drift theta + fermions, half kick E
        def force(thc):
            f = 0.0
            for I in range(nF):
                dh = dH(charges[I], thc, conjs[I])
                for ik in range(Nc):
                    f += np.real(np.trace(dh[ik] @ rho[I * Nc + ik].T.conj().T.T)) if False else np.real(np.sum(dh[ik] * rho[I * Nc + ik].T))
            return -f
        Ec += dt / 2 * force(thc)
        thc += dt * g2 * Lx * Ec
        for I in range(nF):
            hk = bloch(charges[I], thc - dt * g2 * Lx * Ec / 2, conjs[I])
            for ik in range(Nc):
                U = expm(-1j * dt * hk[ik]); rho[I * Nc + ik] = U @ rho[I * Nc + ik] @ U.conj().T
        Ec += dt / 2 * force(thc)
    rec2 = np.array(rec2)
    # frequency from <E>(t): fit cos
    from scipy.optimize import curve_fit
    f = lambda t, A, w, ph, gam: A * np.cos(w * t + ph) * np.exp(-gam * t)
    po, _ = curve_fit(f, rec[:, 0], rec[:, 2], p0=[E0, w_bo, 0, 0]); po2, _ = curve_fit(f, rec2[:, 0], rec2[:, 2], p0=[E0, w_bo, 0, 0])
    print(f"  <E>(t) fit: quantum rotor omega = {po[1]:.4f} (damping {po[3]:+.4f}); Ehrenfest omega = {po2[1]:.4f}; harmonic {w_bo:.4f}")
    print(f"  max |<E>_quantum - E_Ehrenfest| over the run = {np.max(np.abs(rec[:,2]-rec2[:,2])):.4f} (kick {E0});  max |<theta> diff| = {np.max(np.abs(rec[:,1]-rec2[:,1])):.4f}")
    # edge-A row changes vs theta: slope
    qs = np.array(charges, float)
    print("  t      <theta>  <E>     " + "  ".join(f"dN_A(q={q})" for q in charges) + "   sum q dN_A   [Ehrenfest sum q dN_A]   dN_A / (theta/2pi) per flavor")
    for i in range(0, len(rec), max(1, len(rec) // 12)):
        dNA = rec[i, 4::Ly][:nF]; dNA2 = rec2[i, 3::Ly][:nF]
        ratio = dNA / (rec[i, 1] / (2 * np.pi)) if abs(rec[i, 1]) > 0.02 else np.full(nF, np.nan)
        print(f"  {rec[i,0]:5.2f}  {rec[i,1]:+.4f}  {rec[i,2]:+.4f}  " + "  ".join(f"{x:+.5f}" for x in dNA) + f"   {np.dot(qs, dNA):+.5f}      [{np.dot(qs, dNA2):+.5f}]      " + " ".join(f"{x:+.3f}" for x in ratio))
    return rec, rec2


t0 = time.time()
g2 = 0.01
run((3, 4, 5), (False, False, True), g2, 3, "anomaly-free arm, mirror gapless (uniform-link domain wall)")
run((3, 4, 5), (False, False, False), g2, 3, "anomalous control (flavor of charge 5 with its hops conjugated back)")
print("time", time.time() - t0)
