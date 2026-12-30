"""Error of the degree-501 polynomial on P on quenched gauge configurations (second referee report, 2026-12-29).

One configuration per call, from its own chain: SU(3) Wilson action at beta = 5.85 on 8^3 x 16, thermalized from a cold
start, with the update and the staggered matrix of ../condensate/quenched_condensate.py. For Z4 noise vectors v on the
even sites, v^dag p(M)^2 v by the Chebyshev recurrence and v^dag f(M)^2 v by conjugate gradient, with the same v for
both, so the noise largely cancels in the ratio. The even and odd blocks have the same spectrum.

Run: python3 poly_error_gauge.py SEED    (a few minutes, writes poly_error_gauge_SEED.json)"""
import json
import sys
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "condensate")]
import poly_error as pe  # noqa: E402
import quenched_condensate as qc  # noqa: E402

DIMS, BETA, THERM, N_OR, NOISE = (8, 8, 8, 16), 5.85, 150, 3, 32


def error(u, coef, rng, n_noise=NOISE):
    B = qc.hopping_sparse(u)
    Bh = B.conj().T.tocsr()
    v = rng.choice(np.array([1, 1j, -1, -1j]), (B.shape[0], n_noise))
    def m2(w):                                                         # (am^2 + B B^dag) w = sigma^2 w
        return pe.AM ** 2 * w + B @ (Bh @ w)
    a2 = pe.ALPHA ** 2
    # T_(2j+1)(x) / x: S_0 = S_-1 = 1, S_(j+1) = 2 (2 x^2 - 1) S_j - S_(j-1)
    prev, cur, y = v.copy(), v.copy(), coef[0] * v
    for c in coef[1:]:
        prev, cur = cur, 2 * (2 * m2(cur) / a2 - cur) - prev
        y += c * cur
    p2 = np.sum(np.conj(y) * m2(y), 0).real / a2
    f2 = pe.AM ** 2 / 4 * np.sum(np.conj(v) * qc.cg(B, Bh, pe.AM, v, 1e-10), 0).real
    r = p2.mean() / f2.mean()
    err = np.std(p2 - r * f2, ddof=1) / np.sqrt(n_noise) / f2.mean()
    return float(r - 1), float(err), float(f2.mean() / B.shape[0])


if __name__ == "__main__":
    seed = int(sys.argv[1])
    rng = np.random.default_rng(seed)
    coef = np.array(json.loads((HERE / "poly_error.json").read_text())["coefficients"])
    u = qc.cold(DIMS)
    free = error(u, coef, rng)
    par = qc.parity_mask(DIMS)
    for _ in range(THERM):
        qc.sweep(u, BETA, rng, par, True)
        for _ in range(N_OR):
            qc.sweep(u, BETA, rng, par, False)
        qc.reunitarize(u)
    e, de, P = error(u, coef, rng)
    out = dict(seed=seed, beta=BETA, plaquette=float(qc.plaquette(u)), noise_vectors=NOISE, error_on_P=e,
               noise_error=de, P=P, condensate=4 * P / pe.AM, free_check=free)
    (HERE / f"poly_error_gauge_{seed}.json").write_text(json.dumps(out, indent=1) + "\n")
    print(out)
