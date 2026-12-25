"""Exact product-formula bias of the charge correlator of 3H and 4He at the lattice momentum q = n 2 pi/(L a) along x.

The few-body code and the elastic split of ../c12_step_study are reused unchanged. Only the momentum of the sector after the
insertion and the phase of the insertion change: total momentum n units along x, J = exp(i q x_p) (3H) or (exp(i q x_1) + exp(i q x_2))/2 (4He).
The output line holds the exact study (static strength, elastic line, filtered bias on the grid tau <= 0.2) and the split of the bias
into the elastic line and the rest (fixed-current and current parts of a_el, dw_el, the norm of j1 psi, the static rotation term).
Usage: fewbody_q.py A L n [dt ...]     appends one line to fewbody_q.jsonl (default steps 0.005 and 0.003125)
"""
import json
import os
import sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
STEP = os.path.join(HERE, "..", "c12_step_study")
sys.path.insert(0, STEP)
import elastic_shift as es          # noqa: E402
import fewbody_exact as fe          # noqa: E402
import model as md                  # noqa: E402
BASE = fe.Few
Q1 = float(np.sqrt(2 * 938.92 * md.T))          # hbar c / a in MeV from t = hbar^2/(2 m a^2)


def q_mev(n, L):
    """|q| in MeV for n = integer (along an axis) or a vector of integers."""
    return float(2 * np.pi * np.linalg.norm(np.atleast_1d(n)) / L * Q1)


class FewQ(BASE):
    def __init__(s, A, L, n):
        super().__init__(A, L); s.n = n
        s.g[1] = s.ek(n).ravel()
        ph = np.exp(2j * np.pi * n * s.x[:, 0] / L)
        s.w = None if A == 3 else (0.5 * (ph[:, None, None] + ph[None, :, None]) * np.ones(L ** 3)).ravel()


def known_gap(A, L):
    """Gap of the zero-momentum sector from the step study (it does not depend on q). None if that case was not run there."""
    g = None
    for line in open(os.path.join(STEP, "fewbody_exact.jsonl")):
        r = json.loads(line)
        if (r["A"], r["L"]) == (A, L):
            g = r["gap"]
    return g


def run(A, L, n, dts=(0.005, 0.003125), log=print, split=True):
    fe.Few = lambda a, l: FewQ(a, l, n)         # noqa: E731   the two imported run functions build their model through this name
    try:
        r = fe.run(A, L, list(dts), gap=known_gap(A, L), log=log, parts=("filtered",))
        sp = es.run(A, L, r, log=log) if split else None
    finally:
        fe.Few = BASE
    if sp is not None:
        sp["boost"] = float(1 - np.cos(2 * np.pi * n / L / A))
    return dict(A=A, L=L, n=n, q_MeV=q_mev(n, L), exact=r, split=sp)


if __name__ == "__main__":
    A, L, n = map(int, sys.argv[1:4]); dts = [float(x) for x in sys.argv[4:]] or (0.005, 0.003125)
    out = run(A, L, n, dts, log=lambda s: print(s[:300], flush=True))
    open(os.path.join(HERE, os.environ.get("OUT", "fewbody_q.jsonl")), "a").write(json.dumps(out) + "\n")
