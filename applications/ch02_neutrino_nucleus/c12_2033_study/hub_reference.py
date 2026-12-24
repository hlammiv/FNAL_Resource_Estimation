"""Zero-momentum product references for one alpha: nucleon 4 uniform, nucleons 1-3 placed relative to it.

rank1: phi(r1) phi(r2) phi(r3), three loaders of 2^9 amplitudes. rank2: chi(r1, r2) phi(r3), loaders of 2^18 and 2^9.
Overlap squared with the exact four-body ground state psi4 (ed4). P = 0 exactly by construction.
Usage: hub_reference.py DATADIR L [L ...]
"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
out = {}
for L in map(int, sys.argv[2:]):
    N = L ** 3
    psi = np.fromfile(os.path.join(sys.argv[1], f"psi4_L{L}.bin"), np.float32).reshape(N, N, N)
    nrm = np.sqrt(sum(float(np.vdot(p, p)) for p in psi))
    f = np.ones(N, np.float32) / np.sqrt(N)
    last = 0
    for it in range(60):
        v = ((psi.reshape(N * N, N) @ f).reshape(N, N) @ f) / nrm
        ov = float(v @ f) ** 2
        f = (v / np.linalg.norm(v)).astype(np.float32)
        if abs(ov - last) < 1e-8:
            break
        last = ov
    g = f.copy()
    for it in range(40):                                  # chi(r1,r2) phi(r3): leading singular vector of the N^2 x N unfolding
        chi = (psi.reshape(N * N, N) @ g) / nrm
        ov2 = float(chi @ chi)
        g2 = (chi @ psi.reshape(N * N, N)) / nrm
        g = (g2 / np.linalg.norm(g2)).astype(np.float32)
    f = np.abs(f)
    np.save(os.path.join(HERE, f"hub_orbital_L{L}.npy"), f)
    x = np.array(np.unravel_index(np.arange(N), (L, L, L))).T
    d2 = (np.minimum(x, L - x) ** 2).sum(1)
    out[f"L{L}"] = dict(overlap2_rank1=ov, overlap2_rank2=ov2, phi2_at_hub=float(f[0] ** 2), rms_sites=float(np.sqrt(np.sum(f ** 2 * d2))))
    print(L, out[f"L{L}"], flush=True)
json.dump(out, open(os.path.join(HERE, "hub_reference.json"), "w"), indent=1)
