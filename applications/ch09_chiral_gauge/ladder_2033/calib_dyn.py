import numpy as np, sys
sys.dont_write_bytecode = True
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import calib_mass as cm
Lx, Ly = 32, 4
print("Dynamic count R_dyn = 2 pi omega^2/(e2 v) from the Ehrenfest frequency, ladder 32x4, two q=1 flavors, mass m on row B (mirror gap ~0.69 m).")
for m, e2s in ((0.0, (0.02,)), (0.8, (0.02, 0.15, 0.4, 1.0)), (0.2, (0.02, 0.15))):
    for e2 in e2s:
        w0 = np.sqrt(e2 * 2 * 2 / (2 * np.pi))
        om, gam, R = cm.dynamic(Lx, Ly, m, False, e2, kick=0.5, T=2.5 * 2 * np.pi / w0, dt=0.1)
        print(f"   m={m:.1f} e2={e2:5.2f}: omega={om:.4f} damping={gam:+.4f} R_dyn={R:.3f}", flush=True)
