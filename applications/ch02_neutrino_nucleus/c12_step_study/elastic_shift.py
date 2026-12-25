"""Exact elastic line of 3H and 4He and its first-order change under the product formula, and the split of the exact bias.

To first order the filtered correlator is that of H(lam) = K + V + lam W_a at lam = dt^2, W_a = -[V,[V,K]]/24, with the current
J' = J - lam [[K,V],J]/12 (README section 1). With C(tau) = sum_m A_m exp(-i omega_m tau) the bias per dt^2 is
    D(tau) = sum_m (a_m - i tau A_m dw_m) exp(-i omega_m tau),      a_m = d A_m/d lam,  dw_m = d omega_m/d lam.
This script computes the elastic term exactly from the ground states of the sectors P = 0 and P = q at lam = 0, +-LAM:
    omega_el = E_q - E_0,   A_el = |<q|J|0>|^2,
    dw_el    = <W_a>_q - <W_a>_0            (Hellmann-Feynman, checked against the central difference of omega_el),
    a_el     = central difference of A_el at fixed current  +  2 Re <q|J|0>* <q|j1|0>,  j1 = -[[K,V],J]/12.
The second part is bounded by 2 sqrt(A_el) |j1 psi|, the norm that the Monte Carlo measures (j1_norm). boost = 1 - cos(q/A).
D_el(tau) = (a_el - i tau A_el dw_el) exp(-i omega_el tau) is subtracted from the exact bias of fewbody_exact.jsonl, what is left is the
inelastic part R(tau). dw_el is the change of the recoil energy, that is of the mass of the nucleus on the lattice, per dt^2.
Usage: elastic_shift.py A L     appends one line to elastic_shift.jsonl (needs the A, L entry of fewbody_exact.jsonl)
"""
import json
import os
import sys
import time
import numpy as np
from scipy.sparse.linalg import LinearOperator, eigsh
import fewbody_exact as fe
import model as md
LAM = 2e-5


def run(A, L, exact=None, log=print):
    t0 = time.time(); m = fe.Few(A, L); V = m.V; M = V.size
    Wa = lambda v, q: -(V * V * m.K(v, q) - 2 * V * m.K(V * v, q) + m.K(V * V * v, q)) / 24      # noqa: E731
    com = lambda v, q: m.K(V * v, q) - V * m.K(v, q)                                               # noqa: E731   [K,V] v

    def lowest(q, lam, v0):
        def mv(v):
            v = v.ravel().astype(complex); y = m.K(v, q) + V * v
            if lam:
                y = y + lam * Wa(v, q)
            return y.real if q == 0 else y
        op = LinearOperator((M, M), matvec=mv, dtype=float if q == 0 else complex)
        e, v = eigsh(op, k=1, which="SA", v0=v0.real if q == 0 else v0, tol=1e-11, ncv=16)
        return float(e[0]), v[:, 0].astype(complex)
    e0, psi, res, ev = m.ground(1); st = {}
    for lam in (0.0, LAM, -LAM):
        E0, p0 = lowest(0, lam, psi); Eq, pq = lowest(1, lam, st[0.0]["pq"] if st else m.J(p0)); f = np.vdot(pq, m.J(p0))
        st[lam] = dict(E0=E0, Eq=Eq, f=f, p0=p0 if lam == 0 else None, pq=pq if lam == 0 else None); log(f"lam {lam:g} E0 {E0:.8f} Eq {Eq:.8f} A_el {abs(f) ** 2:.8f}")
    z = st[0.0]; p0, pq, f = z["p0"], z["pq"], z["f"]; A_el = abs(f) ** 2; om = z["Eq"] - z["E0"]
    w0 = -md.expect_W(p0, lambda v: m.K(v, 0), V)[0] / 24; wq = -md.expect_W(pq, lambda v: m.K(v, 1), V)[0] / 24
    dw_fd = ((st[LAM]["Eq"] - st[LAM]["E0"]) - (st[-LAM]["Eq"] - st[-LAM]["E0"])) / 2 / LAM
    a_fixed = (abs(st[LAM]["f"]) ** 2 - abs(st[-LAM]["f"]) ** 2) / 2 / LAM
    j1 = -(com(m.J(p0), 1) - m.J(com(p0, 0))) / 12; a_rot = float(2 * (np.conj(f) * np.vdot(pq, j1)).real); j1n = float(np.linalg.norm(j1))
    phi = m.J(p0); S = float(np.vdot(phi, phi).real)
    rot = 0.0 if m.w is None else float(np.vdot(np.abs(m.w) ** 2 * p0, com(p0, 0)).real) / 6      # d<J+J>/d lam from the current part
    out = dict(A=A, L=L, lam=LAM, E0=z["E0"], omega_el=om, A_el=A_el, S=S, S_inel=S - A_el, W0=w0, W0_elastic=wq, dw_el=wq - w0, dw_el_difference=dw_fd,
               a_el_fixed_current=a_fixed, a_el_current=a_rot, a_el=a_fixed + a_rot, j1_norm=j1n, a_el_current_bound=2 * abs(f) * j1n, static_rotation=rot,
               boost=float(1 - np.cos(2 * np.pi / L / A)), seconds=time.time() - t0)
    if exact is not None:
        dt = min(r["dt"] for r in exact["rows"]); rows = [r for r in exact["rows"] if r["dt"] == dt]; split = []
        for r in rows:
            D = complex(*r["d_filtered"]) / dt ** 2; t = r["tau"]; Del = (out["a_el"] - 1j * t * A_el * out["dw_el"]) * np.exp(-1j * om * t)
            split.append(dict(tau=t, total=abs(D), elastic=abs(Del), inelastic=abs(D - Del), elastic_static=abs(out["a_el"]), elastic_shift=t * A_el * abs(out["dw_el"])))
        out.update(dt=dt, split=split, static_total=rows[0]["d_filtered"][0] / dt ** 2, check_recoil=exact["recoil_energy"], check_elastic_weight=exact["elastic_weight"])
    return out


if __name__ == "__main__":
    A, L = int(sys.argv[1]), int(sys.argv[2])
    ex = [r for r in map(json.loads, open(os.path.join(md.HERE, "fewbody_exact.jsonl"))) if r["A"] == A and r["L"] == L]
    r = run(A, L, ex[-1] if ex else None, log=lambda s: print(s, flush=True))
    print(json.dumps(r, indent=1)); open(os.path.join(md.HERE, os.environ.get("OUT", "elastic_shift.jsonl")), "a").write(json.dumps(r) + "\n")
