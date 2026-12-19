#!/usr/bin/env python3
"""Regenerate he4_ci_b10_top600.json, the classical input of the 2028 load.

The state is the 4He ground state of the chapter's schematic stand-in (Minnesota NN potential plus a
Lawson centre-of-mass term, beta = 10) in the 40-mode 0s-0p-1s0d space. It is computed by the study
script applications/ch03_mu2e_0nubb/gaps/he4D.py, which is run here unchanged in a scratch directory.
This file keeps the 600 configurations of largest |amplitude| and their amplitudes. The load at
D = 100 uses the first 100, renormalized, and the load at D = 600 uses all of them.

Mode order (the model's): p = 4 * orbital + 2 * isospin + spin, isospin 0 = proton, orbitals in the order
0s, 0p(m = -1, 0, 1), 1s, 0d(m = -2..2). A configuration is the sorted tuple of its four occupied modes.
Sign convention: |occ> = a+_{p1} a+_{p2} a+_{p3} a+_{p4} |0> with p1 < p2 < p3 < p4, which is the
Jordan-Wigner basis state with those four qubits set.

Usage:  OMP_NUM_THREADS=2 python ci_data.py     (several minutes. The study script builds a 2556 x 2556
        Hamiltonian in Python loops.)
"""
from __future__ import annotations

import contextlib
import io
import json
import os
import runpy
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
STUDY = REPO / "applications" / "ch03_mu2e_0nubb" / "gaps" / "he4D.py"
OUT = HERE / "he4_ci_b10_top600.json"
N_KEEP = 600
BETA = 10.0


def run_study(beta: float = BETA) -> dict:
    """Run the study script with (u, scale, beta) = (1, 1, beta) in a scratch directory, return its globals."""
    argv, cwd = sys.argv, os.getcwd()
    with tempfile.TemporaryDirectory() as tmp:
        try:
            sys.argv = [str(STUDY), "1.0", "1.0", str(beta)]
            os.chdir(tmp)
            with contextlib.redirect_stdout(io.StringIO()):
                g = runpy.run_path(str(STUDY), run_name="he4D_run")
        finally:
            sys.argv = argv
            os.chdir(cwd)
    return g


def main() -> None:
    g = run_study()
    psi = np.asarray(g["psi"])
    basis = g["basis"]
    k = int(np.argmax(np.abs(psi)))
    psi = psi * (abs(psi[k]) / psi[k])                 # fix the global phase: largest amplitude positive
    imag = float(np.abs(psi.imag).max())
    assert imag < 1e-10, imag
    amp = psi.real
    order = np.argsort(-np.abs(amp), kind="stable")[:N_KEEP]
    rows = []
    for i in order:
        P, Nn = basis[i]
        rows.append([sorted(int(x) for x in P + Nn), float(amp[i])])
    out = dict(
        source="applications/ch03_mu2e_0nubb/gaps/he4D.py, arguments 1.0 1.0 10.0 (u, scale, beta)",
        hamiltonian="Minnesota NN (u = 1, no Coulomb) + intrinsic kinetic energy + Lawson term, beta = 10",
        modes=40, mode_order="p = 4*orbital + 2*isospin + spin, isospin 0 = proton",
        sector_dimension=int(len(basis)), nonzero_amplitudes=int(np.sum(np.abs(amp) ** 2 > 1e-14)),
        e0_mev=float(g["w"][0] - 1.5 * BETA * g["hw"]), dipole_exact=float(g["O_ex"]),
        max_imaginary_part=imag, kept=N_KEEP,
        weight_kept=float(np.sum(amp[order] ** 2)), weight_first_100=float(np.sum(amp[order[:100]] ** 2)),
        configurations=rows)
    OUT.write_text(json.dumps(out, indent=None, separators=(",", ":")) + "\n")
    print(f"wrote {OUT.name}: {len(rows)} configurations, weight {out['weight_kept']:.8f}, "
          f"first 100 {out['weight_first_100']:.8f}, <O> exact {out['dipole_exact']:.8f}")


if __name__ == "__main__":
    main()
