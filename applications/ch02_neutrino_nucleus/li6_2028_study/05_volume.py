"""Cluster energies on a periodic L^3 lattice at fixed couplings, P = 0, cubic-invariant sector.  usage: NL=4 05_volume.py
Asks whether 6Li lies below 4He + d in the same box.  L = 3 repeats 01_spectrum.py."""
import json, os, time
from engine import *
from engine import L
HERE = os.path.dirname(os.path.abspath(__file__))
out = dict(L=L)
for nm, occ in dict(d=(1, 0, 0, 1), t=(1, 1, 0, 1), He4=HE4, Li6=LI6).items():
    t0 = time.time()
    s = Sector(occ)
    e, v, res = s.lanczos(1, tol=1e-9, ncv=12)
    st = float(abs(np.vdot(start_state(s), v[:, 0])) ** 2)
    out[nm] = dict(E_MeV=float(e[0]), residual=res[0], states_after_translations=s.N, dim_reduced=s.n, start_state_overlap2=st, seconds=time.time() - t0)
    print(nm, out[nm], flush=True)
    out["Li6_minus_He4_minus_d_MeV"] = out["Li6"]["E_MeV"] - out["He4"]["E_MeV"] - out["d"]["E_MeV"] if "Li6" in out else None
    json.dump(out, open(f"{HERE}/volume_L{L}.json", "w"), indent=1)
