"""Surrogate for the preparation ramp (free fermions, NOT the six-fermion model): two q = 1 flavors of opposite Chern number
on the ladder Lx x 4, mirror mass on row B ramped linearly 0 -> 0.8 (final mirror gap 0.54) in time T.  Reports the energy
above the final ground state and the number of quasi-particle excitations left by the ramp."""
import numpy as np, sys, io, contextlib
sys.dont_write_bytecode = True
with contextlib.redirect_stdout(io.StringIO()):
    import calib_mass as cm
Ly = 4; mf = 0.8; dt = 0.1
for Lx in (16, 48):
    N = Lx * Ly
    w, v = np.linalg.eigh(cm.H2(Lx, Ly, 0.0, 0.0, False)); rho0 = v[:, :N] @ v[:, :N].conj().T
    wf, vf = np.linalg.eigh(cm.H2(Lx, Ly, 0.0, mf, False)); Egs = wf[:N].sum()
    for T in (12.5, 25, 50, 100, 200, 400):
        if Lx == 48 and T > 250: continue
        rho = rho0.copy(); n = int(T / dt)
        for k in range(n):
            m = mf * (k + 0.5) / n
            ww, V = np.linalg.eigh(cm.H2(Lx, Ly, 0.0, m, False)); U = (V * np.exp(-1j * dt * ww)) @ V.conj().T
            rho = U @ rho @ U.conj().T
        occ = np.real(np.einsum("ij,ji->i", vf.conj().T @ rho, vf))
        nex = occ[N:].sum()
        print(f"Lx={Lx} ramp T={T:6.1f} (T x level spacing 4 pi/Lx = {T*4*np.pi/Lx:6.1f}): energy above ground state {np.real(np.sum(cm.H2(Lx, Ly, 0.0, mf, False) * rho.T)) - Egs:.4f}, excited quasi-particles {nex:.4f}", flush=True)
