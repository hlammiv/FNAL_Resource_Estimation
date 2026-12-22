"""Stored runs behind two 2033 rows of the field-grid table of the chapter (card R4-ch07-N04, 2026-12-21).

Both rows use the reduced instance of the step check, estimates.ch07_curved_space.exact_reduced_step: a ring of
three sites at b = 3.46/m_phi, one Wilson fermion, Phi0 = 0.31 m_phi, m_psi = 0.1 m_phi, a(t) = (1 + 1.5 H t)^(2/3)
with H = 0.01 m_phi, step m_phi dt = 0.05, coupling sets (lambda, g) = (1, 1), (3, 0.5), (1, 2).

  squeeze <lam> <g> <enc>   the row "2033 chi register, K = 16, m_phi t <= 1e3". enc = chi applies the squeeze of
                            the comoving register as its own block. enc = shear applies it as phases on rotations
                            the step already has, which is the counted circuit. K = 16, read at eight times to
                            m_phi t = 1000. Writes squeeze_<enc>_l<lam>_g<g>.json.
  fixed32 <lam> <g>         the row "2033 fixed, K = 32, m_phi t = 100". The grid is fixed at a = 1 and K = 32.
                            Read at m_phi t = 12.5, 25, 50, 100. Writes fixed32_l<lam>_g<g>.json.

Each job is serial apart from the BLAS threads. run.sh holds the commands of the stored run.
"""
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))   # repository root
from estimates import ch07_curved_space as c   # noqa: E402

DT = 0.05
REC_LONG = (12.5, 25.0, 50.0, 100.0, 200.0, 400.0, 700.0, 1000.0)
REC_SHORT = (12.5, 25.0, 50.0, 100.0)

if __name__ == "__main__":
    job, lam, g = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
    t0 = time.time()
    if job == "squeeze":
        enc = sys.argv[4]
        out = c.exact_reduced_step(lam, g, [DT], enc, T_m=1000.0, rec=REC_LONG)[DT]
        res = dict(job=job, lam=lam, g=g, enc=enc, K=16, dt=DT, T_m=1000.0, runs=out)
        name = f"squeeze_{enc}_l{lam}_g{g}.json"
    elif job == "fixed32":
        out = c.exact_reduced_step(lam, g, [DT], "fixed", T_m=100.0, rec=REC_SHORT, K=32)[DT]
        res = dict(job=job, lam=lam, g=g, enc="fixed", K=32, dt=DT, T_m=100.0, runs=out)
        name = f"fixed32_l{lam}_g{g}.json"
    else:
        raise SystemExit(f"unknown job {job!r}")
    res["seconds"] = time.time() - t0
    json.dump(res, open(HERE / name, "w"), indent=1)
    print(name, f"{res['seconds']:.0f} s", out[-1], flush=True)
