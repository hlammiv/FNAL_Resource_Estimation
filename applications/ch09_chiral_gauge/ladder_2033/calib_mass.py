"""Calibration of the instrument with a SOLVABLE gapped mirror (vector-like content, used only to learn how the stiffness
count responds to a mirror gap; this is not the target).  Two flavors of charge q = 1 with opposite Chern number on the
ladder, coupled by a bilinear mass m on row B only: m sum_x s_x (a^dag_{x,B} b_{x,B} + h.c.), s_x = 1 or (-1)^x.
Static count R = 2 pi Lx E0''(0) / v (v = 2): 2 per gapless Dirac pair (edge A pair + edge B pair = 4 at m = 0).
Dynamic count from the Ehrenfest frequency of E(t) at gauge coupling e2: R_dyn = 2 pi omega^2 / (e2 v)."""
import numpy as np, sys
sys.dont_write_bytecode = True
from ladder import hmat
from scipy.optimize import curve_fit
np.set_printoptions(precision=4, suppress=True, linewidth=170)

def H2(Lx, Ly, th, m, stag):
    N = Lx * Ly
    ha = hmat(Lx, Ly, q=1.0, theta=th, conj=False); hb = hmat(Lx, Ly, q=1.0, theta=th, conj=True)
    H = np.zeros((2 * N, 2 * N), complex); H[:N, :N] = ha; H[N:, N:] = hb
    for x in range(Lx):
        i = x * Ly + Ly - 1; s = (-1) ** x if stag else 1.0
        H[i, N + i] += m * s; H[N + i, i] += m * s
    return H

def static(Lx, Ly, m, stag, d=0.02):
    E = lambda th: np.linalg.eigvalsh(H2(Lx, Ly, th, m, stag))[:Lx * Ly].sum()
    e = np.linalg.eigvalsh(H2(Lx, Ly, 0.0, m, stag))
    # mirror gap: lowest |E| among states with weight on row B
    w, v = np.linalg.eigh(H2(Lx, Ly, 0.0, m, stag)); N = Lx * Ly
    wB = (np.abs(v[:N]) ** 2).reshape(Lx, Ly, -1)[:, Ly - 1].sum(0) + (np.abs(v[N:]) ** 2).reshape(Lx, Ly, -1)[:, Ly - 1].sum(0)
    wA = (np.abs(v[:N]) ** 2).reshape(Lx, Ly, -1)[:, 0].sum(0) + (np.abs(v[N:]) ** 2).reshape(Lx, Ly, -1)[:, 0].sum(0)
    gB = np.min(np.abs(w[wB > 0.3])) if np.any(wB > 0.3) else np.nan
    gA = np.min(np.abs(w[wA > 0.5]))
    return 2 * np.pi * Lx * (E(d) + E(-d) - 2 * E(0)) / d ** 2 / 2, gB, gA

def dynamic(Lx, Ly, m, stag, e2, kick=1.0, T=None, dt=0.05):
    N = Lx * Ly
    w, v = np.linalg.eigh(H2(Lx, Ly, 0.0, m, stag)); rho = v[:, :N] @ v[:, :N].conj().T
    dH = lambda th: (H2(Lx, Ly, th + 1e-4, m, stag) - H2(Lx, Ly, th - 1e-4, m, stag)) / 2e-4
    force = lambda th: -np.real(np.sum(dH(th) * rho.T))
    th, E = 0.0, kick; rec = []
    w0 = np.sqrt(e2 * 3 * 2 / (2 * np.pi)); T = T or 3 * 2 * np.pi / w0
    for n in range(int(T / dt) + 1):
        if n % 5 == 0: rec.append((n * dt, E))
        E += dt / 2 * force(th); thm = th + dt / 2 * e2 * Lx * E
        w, V = np.linalg.eigh(H2(Lx, Ly, thm, m, stag)); U = (V * np.exp(-1j * dt * w)) @ V.conj().T
        rho = U @ rho @ U.conj().T
        th += dt * e2 * Lx * E; E += dt / 2 * force(th)
    rec = np.array(rec)
    f = lambda t, A, w, ph, gam, c: A * np.cos(w * t + ph) * np.exp(-gam * t) + c
    po, _ = curve_fit(f, rec[:, 0], rec[:, 1], p0=[kick, w0, 0, 0, 0])
    return abs(po[1]), po[3], 2 * np.pi * po[1] ** 2 / (e2 * 2)

for stag in (False, True):
    print(f"--- mass on row B, {'staggered' if stag else 'uniform'}; static count R (4 = both edges, 2 = edge A only), mirror gap, edge-A lowest level")
    for Lx in (16, 32, 48):
        for m in (0.0, 0.1, 0.2, 0.4, 0.8, 1.6, 3.2, 6.4, 20.0):
            R, gB, gA = static(Lx, 4, m, stag)
            print(f"   Lx={Lx:3d} m={m:5.2f}: R={R:.3f}  mirror gap {gB:.3f}  edge-A level {gA:.3f}  (level spacing 2 pi v/Lx = {4*np.pi/Lx:.3f})")
