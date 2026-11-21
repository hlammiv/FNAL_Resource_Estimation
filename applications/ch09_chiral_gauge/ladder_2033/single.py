import sys, time, numpy as np
sys.dont_write_bytecode = True
from ed_smg import *
Lx = 4; arm = sys.argv[1]; g = float(sys.argv[2]); th = float(sys.argv[3])
m = Model(Lx, 2, arm); t0 = time.time(); mats = m.hop_mats(th)
E, E1, nit = lanczos_ground(m, mats, g, th, tol=2e-8, maxit=220)
print(f"single arm={arm} g={g} theta={th:+.3f} E0={E:.9f} E1est={E1:.5f} its={nit} time={time.time()-t0:.0f}s", flush=True)
