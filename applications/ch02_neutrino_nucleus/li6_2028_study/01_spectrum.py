"""Ground energies of the clusters on 3^3 (P = 0 and other momenta) and the 6Li ground state."""
import json, os, time, sys
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
out = {}
def run(name, occ, Q=(0, 0, 0), group="little", k=3):
    t0 = time.time()
    s = Sector(occ, Q, group)
    k = min(k, s.n - 2)
    e, v, res = s.lanczos(k)
    out[name] = dict(occ=occ, Q=Q, group=group, ops=s.nops, dim_after_translations=s.N, dim_reduced=s.n, E_MeV=e.tolist(), residual=res,
                     hermiticity=s.herm, seconds=time.time() - t0)
    print(name, out[name], flush=True)
    json.dump(out, open(HERE + "/spectrum.json", "w"), indent=1)
    return s, e, v
for nm, occ in dict(d=(1, 0, 0, 1), t=(1, 1, 0, 1), He4=HE4, He5=(2, 1, 1, 1)).items():
    run(nm + "_P0_trivial", occ)
    if nm != "d": run(nm + "_P0_allreps", occ, group="none")
    run(nm + "_P100_little", occ, (1, 0, 0))
s, e, v = run("Li6_P0_trivial", LI6)
np.savez_compressed(HERE + "/li6_ground.npz", E=e[0], psi=v[:, 0])
psi0 = start_state(s)
print("start overlap^2", abs(np.vdot(psi0, v[:, 0])) ** 2, "E start", np.vdot(psi0, s.H(psi0)).real)
for Q in ((1, 0, 0), (1, 1, 0), (1, 1, 1)):
    run("Li6_P%d%d%d_little" % Q, LI6, Q)
