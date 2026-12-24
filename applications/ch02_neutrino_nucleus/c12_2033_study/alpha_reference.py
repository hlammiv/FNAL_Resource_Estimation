"""Best product-of-orbitals reference for the exact 4He ground state (one species each, so a product is a determinant).

Input: psi4_L{L}.bin from ed4 (float32 amplitude in the coordinates of particles 1-3 relative to particle 4).
Psi(r1..r4) = psi(r1-r4, r2-r4, r3-r4)/sqrt(V). Maximizes |<phi phi phi phi|Psi>|^2 by the power method on
v(r4) = sum phi phi phi psi, started from Gaussians and from the uniform orbital. Also the zero-momentum weight w0 of phi^4.
Usage: alpha_reference.py DATADIR L [L ...]   -> alpha_reference.json
"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))


def run(path, L):
    N = L ** 3
    psi = np.fromfile(path, np.float32).reshape(N, N, N)
    psi *= 1 / np.sqrt(np.sum(psi.astype(np.float32).ravel() @ psi.ravel()))
    if psi[0, 0, 1] < 0:
        psi = -psi
    x = np.array(np.unravel_index(np.arange(N), (L, L, L))).T
    cp = np.minimum(x, L - x)
    r2 = (cp ** 2).sum(1)
    def shift(f, s):                                   # f(r + s) as a function of r
        return np.roll(f.reshape(L, L, L), tuple(-x[s]), axis=(0, 1, 2)).ravel()
    def contract(f):                                   # v(r4) = sum_{r1 r2 r3} phi phi phi Psi
        v = np.empty(N)
        # use cubic symmetry of phi about the origin: only irreducible r4 are evaluated
        key = {}
        for s in range(N):
            k = tuple(sorted(cp[s]))
            if k not in key:
                g = shift(f, s).astype(np.float32)
                key[k] = float(g @ ((psi.reshape(N * N, N) @ g).reshape(N, N) @ g))
            v[s] = key[k]
        return v / np.sqrt(N)
    out = {}
    for name, f in {"uniform": np.ones(N), "gauss b2=0.7": np.exp(-r2 / 1.4), "gauss b2=1.5": np.exp(-r2 / 3.0),
                    "gauss b2=3": np.exp(-r2 / 6.0)}.items():
        f = f / np.linalg.norm(f)
        hist = []
        for it in range(1 if name == "uniform" else 60):
            v = contract(f)
            ov = float(f @ v)
            hist.append(ov ** 2)
            if name == "uniform":
                break
            if it > 3 and abs(hist[-1] - hist[-2]) < 1e-6 * hist[-1]:
                break
            f = v / np.linalg.norm(v)
        ac = np.array([f @ shift(f, s) for s in range(N)])
        w0 = float(np.mean(ac ** 4))
        out[name] = dict(overlap2_first=hist[0], overlap2=hist[-1], iterations=len(hist), zero_momentum_weight=w0,
                         overlap2_after_P0_projection=hist[-1] / w0, central_density=float(f.max() ** 2),
                         rms_sites=float(np.sqrt(np.sum(f ** 2 * r2))))
        print(L, name, out[name], flush=True)
    return out


if __name__ == "__main__":
    res = {f"L{L}": run(os.path.join(sys.argv[1], f"psi4_L{L}.bin"), int(L)) for L in sys.argv[2:]}
    json.dump(res, open(os.path.join(HERE, "alpha_reference.json"), "w"), indent=1)
