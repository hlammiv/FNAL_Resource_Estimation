"""Product-formula error of the 27Al sd-shell Trotter step at the model's step dt = 0.5 GeV^-1.

Card R4-ch03-N01, 2026-12-21. The model's step (Assumptions.dt_gev_inv) had no derivation and no error check.
This script supplies the check. It does not derive the step and it does not change it.

What is simulated. One first-order step is the product of one rotation per Pauli string of the USDB
Hamiltonian, 12900 strings, which is the rotation count the model charges per step. The strings are taken in
the order of commuting_schedule_sd.json (card R4-ch03-N07): class by class, and every string of a class
commutes with the rest of its class. The product of a class's string rotations is thus the exponential of the
class operator, which conserves proton number, neutron number and M (sd_classes.py). The step is applied
exactly, to machine precision, in the M = 5/2 sector of 5 valence protons and 6 valence neutrons (dimension
64299), with no synthesis error.

What is measured. U(dt) is the step. Its eigenvectors are the states a projection built on the Trotterized
evolution prepares. The Hermitian operator A = i (U - U^dag) / (2 dt) = sin(H_eff dt) / dt has the same
eigenvectors, and its lowest ones are found by Lanczos. For each run the output gives
  the shift of the ground-state energy and of the two gaps above it (the 7/2+ that sets the model's gap and
    the second 5/2+),
  the infidelity of the Trotter ground state with the exact one,
  the shift of the spin-dependent element <O_SD> and of the proton spin, the 2033 observable.

Runs: the model's step in the schedule order, in the reverse order and in two shuffled class orders, the
schedule order at 2, 4, 8, 16 and 32 times the step (the scaling), and the symmetric second-order step
S2(2 dt) = S1(dt) S1_reversed(dt), which costs the same rotations per unit time as the first-order step at dt.
The eigenphases are read about the middle of the spectrum, E_ref, so that sin((H_eff - E_ref) dt) stays
monotonic over the whole sector. A run whose step is too long for that is skipped and says so.

Usage: python3 trotter_error.py [n_workers]. About 5 minutes on 10 cores. Output trotter_error_sd.json.
"""
import json
import math
import sys
import time

import numpy as np
from scipy.sparse.linalg import LinearOperator, eigsh

import sd_classes as sc

from estimates import ch03_mu2e_0nubb as ch3  # noqa: E402

M2 = 5
K_STATES = 3


class Sector:
    """The M = 5/2 sector, the class operators in it, and the exact low states."""

    def __init__(self):
        m = sc.load_model()
        m.penalty = None
        m.setup_sector(M2)
        self.m = m
        terms = sc.sort_terms(m)
        self.terms = terms
        g = terms["g"]
        self.inv_g = {v: k for k, v in g.items()}
        mask = m.mask
        self.dim = int(mask.sum())
        pos = -np.ones(mask.shape, dtype=np.int64)
        pos[mask] = np.arange(self.dim)
        self.pos = pos
        Np, Nn = mask.shape
        occ = {t: np.array([((m.dets[t] >> np.uint64(i)) & np.uint64(1)).astype(float)
                            for i in range(len(m.sps[t]))]) for t in (-1, 1)}          # occ[t][mode, det]
        self.occ = occ
        # ---- diagonal class
        Ep = sum(m.spe[o] * occ[-1][i] for i, (o, _) in enumerate(m.sps[-1]))
        En = sum(m.spe[o] * occ[1][i] for i, (o, _) in enumerate(m.sps[1]))
        for (a_, b_), c in terms["diag_same"][-1].items():
            Ep = Ep + c * occ[-1][a_] * occ[-1][b_]
        for (a_, b_), c in terms["diag_same"][1].items():
            En = En + c * occ[1][a_] * occ[1][b_]
        C = np.zeros((len(m.sps[-1]), len(m.sps[1])))
        for (a_, b_), c in terms["diag_pn"].items():
            C[a_, b_] += c
        E2 = Ep[:, None] + En[None, :] + occ[-1].T @ C @ occ[1]
        self.diag = E2[mask]
        # ---- off-diagonal classes: name -> list of (src, dst, sign, strength)
        ident = {-1: (np.arange(Np), np.arange(Np), np.ones(Np)), 1: (np.arange(Nn), np.arange(Nn), np.ones(Nn))}
        self.ops = {}

        def pairs(p_part, n_part):
            sp, dp, gp = p_part
            sn, dn, gn = n_part
            I = pos[sp[:, None], sn[None, :]]
            J = pos[dp[:, None], dn[None, :]]
            sel = I >= 0
            assert (J[sel] >= 0).all()                              # M is conserved
            sgn = (gp[:, None] * gn[None, :])[sel]
            return I[sel].astype(np.int32), J[sel].astype(np.int32), sgn.astype(float), sel

        for (t, x, y), spect in terms["hops"].items():
            part = m._apply(t, [(x, True), (y, False)])
            part = (part[0], part[1], part[2].astype(float))
            p_part, n_part = (part, ident[1]) if t == -1 else (ident[-1], part)
            src, dst, sgn, sel = pairs(p_part, n_part)
            # the diagonal factor sum_q c_q n_q on the source states (the hop leaves the spectators alone)
            Dp = np.zeros(len(p_part[0]))
            Dn = np.zeros(len(n_part[0]))
            for (tq, q), c in spect.items():
                if tq == -1:
                    Dp += c * occ[-1][q][p_part[0]]
                else:
                    Dn += c * occ[1][q][n_part[0]]
            D = (Dp[:, None] + Dn[None, :])[sel]
            self.ops[("hop", g[(t, x)], g[(t, y)])] = [(src, dst, sgn, D)]
        for sup, lst in terms["quads"].items():
            ops = []
            for c, p_ops, n_ops in lst:
                def part(t, o):
                    if o is None:
                        return ident[t]
                    s_, d_, g_ = m._apply(t, o)
                    return s_, d_, g_.astype(float)
                src, dst, sgn, _ = pairs(part(-1, p_ops), part(1, n_ops))
                if len(src):
                    ops.append((src, dst, sgn, float(c)))
            self.ops[("quad", *sup)] = ops

    # ---- H from the classes, for the self check
    def h_from_classes(self, v):
        out = self.diag * v
        for lst in self.ops.values():
            for src, dst, sgn, w in lst:
                out[dst] += w * sgn * v[src]
                out[src] += w * sgn * v[dst]
        return out

    def h_exact(self, v):
        Psi = np.zeros(self.m.mask.shape)
        Psi[self.m.mask] = v
        return self.m.matvec_full(Psi)[self.m.mask]

    def step(self, v, dt, order, reverse=False):
        """One first-order step exp(-i dt G_last) ... exp(-i dt G_first) v for the classes in `order`
        (reverse=True applies them in the opposite order). v is complex and is changed in place."""
        seq = order[::-1] if reverse else order
        for name in seq:
            if name == ("diag",):
                v *= np.exp(-1j * dt * self.diag)
                continue
            for src, dst, sgn, w in self.ops[name]:
                th = dt * w
                a_ = v[src]
                b_ = v[dst]
                c_, s_ = np.cos(th), -1j * np.sin(th) * sgn
                v[src] = c_ * a_ + s_ * b_
                v[dst] = c_ * b_ + s_ * a_
        return v

    def unitary(self, kind, dt, order):
        """kind 'first': U = S1(dt). kind 'second': U = S1(dt/2) S1_reversed(dt/2), one symmetric step of dt."""
        if kind == "first":
            fwd = lambda v: self.step(v, dt, order)                              # noqa: E731
            inv = lambda v: self.step(v, -dt, order, reverse=True)               # noqa: E731
        else:
            fwd = lambda v: self.step(self.step(v, dt / 2, order, reverse=True), dt / 2, order)        # noqa: E731
            inv = lambda v: self.step(self.step(v, -dt / 2, order, reverse=True), -dt / 2, order)      # noqa: E731
        return fwd, inv


def proton_operators(S):
    """O_SD and sigma_z of the valence protons, as in ../gaps/al27_sd.py, as matrices on the proton determinants."""
    import scipy.sparse as sp
    from sm import cg
    m = S.m
    d = ch3.al27_dipole_sd(ch3.Assumptions())
    o_l = {2: d["o_0d"], 0: d["o_1s"]}

    def sigz_me(l, j2a, j2b, m2):
        tot = 0.0
        for ms2 in (-1, 1):
            ml2 = m2 - ms2
            if abs(ml2) > 2 * l:
                continue
            tot += cg(2 * l, ml2, 1, ms2, j2a, m2) * cg(2 * l, ml2, 1, ms2, j2b, m2) * ms2
        return tot

    Np = len(m.dets[-1])
    op_spin = sp.csr_matrix((Np, Np))
    op_sd = sp.csr_matrix((Np, Np))
    for (oa, ma), ia in m.idx[-1].items():
        na, la, j2a, _ = m.orbs[oa]
        for (ob, mb), ib in m.idx[-1].items():
            nb, lb, j2b, _ = m.orbs[ob]
            if (na, la, ma) != (nb, lb, mb):
                continue
            c = sigz_me(la, j2a, j2b, ma)
            if abs(c) < 1e-14:
                continue
            ob_ = m.one_body(-1, ia, ib)
            op_spin = op_spin + c * ob_
            op_sd = op_sd + c * o_l[la] * ob_
    return op_spin.tocsr(), op_sd.tocsr()


def expect(S, op_p, v):
    Psi = np.zeros(S.m.mask.shape, dtype=complex)
    Psi[S.m.mask] = v
    return float(np.real(np.vdot(Psi, op_p @ Psi)))


def run_one(args):
    kind, dt_gev_inv, order_name, order, exact, tol = args
    S = _S
    dt = dt_gev_inv * 1e-3                                   # GeV^-1 -> MeV^-1
    e_ref = exact["E_ref"]
    half_width_phase = (exact["E_top"] - exact["E"][0]) / 2 * dt
    if half_width_phase >= 0.9 * math.pi / 2:
        return dict(formula=kind, dt_gev_inv=dt_gev_inv, order=order_name, skipped=True,
                    reason="half the spectral width times dt is %.2f rad, too close to pi/2 to read the "
                           "eigenphases by this method" % half_width_phase)
    fwd, inv = S.unitary(kind, dt, order)
    ph = np.exp(1j * e_ref * dt)
    n_mv = [0]

    def mv(x):
        n_mv[0] += 1
        x = np.asarray(x, dtype=complex).ravel()
        return (1j / (2 * dt)) * (ph * fwd(x.copy()) - np.conj(ph) * inv(x.copy()))

    A = LinearOperator((S.dim, S.dim), matvec=mv, dtype=complex)
    v0 = exact["vecs"].sum(axis=1).astype(complex)
    t0 = time.time()
    w, v = eigsh(A, k=K_STATES, which="SA", tol=tol, ncv=40, v0=v0)
    o = np.argsort(w)
    w, v = w[o], v[:, o]
    e_eff = e_ref + np.arcsin(w * dt) / dt
    resid = [float(np.linalg.norm(mv(v[:, k]) - w[k] * v[:, k])) for k in range(K_STATES)]
    ov = np.abs(exact["vecs"].T @ v) ** 2                    # [exact j, trotter k]
    op_spin, op_sd = _OPS
    e0 = exact["E"]
    res = dict(
        formula=kind, dt_gev_inv=dt_gev_inv, order=order_name,
        rotations_per_unit_time_over_model=(2 if kind == "second" else 1) * ch3.Assumptions().dt_gev_inv.value / dt_gev_inv,
        E_trotter_mev=[float(x) for x in e_eff],
        ground_energy_shift_mev=float(e_eff[0] - e0[0]),
        gap_shift_mev=[float((e_eff[k] - e_eff[0]) - (e0[k] - e0[0])) for k in (1, 2)],
        gap_shift_relative=[float(((e_eff[k] - e_eff[0]) - (e0[k] - e0[0])) / (e0[k] - e0[0])) for k in (1, 2)],
        ground_state_infidelity=float(1 - ov[0, 0]),
        overlap_exact_with_trotter=[[float(x) for x in row] for row in ov],
        O_SD=expect(S, op_sd, v[:, 0]), sigma_z_p=expect(S, op_spin, v[:, 0]),
        residual_mev=resid, matvecs=n_mv[0], seconds=round(time.time() - t0, 1))
    res["O_SD_shift_relative"] = res["O_SD"] / exact["O_SD"] - 1
    res["sigma_z_p_shift_relative"] = res["sigma_z_p"] / exact["sigma_z_p"] - 1
    print(json.dumps({k: res[k] for k in ("formula", "dt_gev_inv", "order", "ground_energy_shift_mev",
                                           "gap_shift_mev", "ground_state_infidelity", "O_SD_shift_relative",
                                           "matvecs", "seconds")}), flush=True)
    return res


_S = None
_OPS = None


def main():
    global _S, _OPS
    n_workers = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    quick = len(sys.argv) > 2 and sys.argv[2] == "quick"
    a = ch3.Assumptions()
    dt0 = a.dt_gev_inv.value
    t0 = time.time()
    S = Sector()
    _S = S
    _OPS = proton_operators(S)
    sched = json.loads((sc.HERE / "commuting_schedule_sd.json").read_text())
    order = [tuple(n) for n in sched["class_order"]]
    assert set(order) == set(S.ops) | {("diag",)} and len(order) == len(S.ops) + 1
    # self check 1: the classes sum to the Hamiltonian of ../gaps/sm.py
    rng = np.random.default_rng(1)
    x = rng.standard_normal(S.dim)
    h_diff = float(np.max(np.abs(S.h_from_classes(x) - S.h_exact(x))))
    # self check 2: the step is unitary and its generator at small dt is H
    xc = x.astype(complex) / np.linalg.norm(x)
    y = S.step(xc.copy(), 1e-7, order)
    gen_diff = float(np.max(np.abs((y - xc) / (-1e-7j) - S.h_exact(np.real(xc)))))
    norm_diff = float(abs(np.linalg.norm(S.step(xc.copy(), dt0 * 1e-3, order)) - 1))
    print(f"sector dim {S.dim}, classes {len(order)}, class-sum check {h_diff:.2e}, generator check {gen_diff:.2e}, "
          f"norm check {norm_diff:.2e}, setup {time.time() - t0:.0f} s", flush=True)
    assert h_diff < 1e-10 and gen_diff < 1e-3 and norm_diff < 1e-12
    # exact low states of the sector
    op = LinearOperator((S.dim, S.dim), matvec=S.h_exact, dtype=float)
    w, v = eigsh(op, k=K_STATES, which="SA", tol=1e-12, ncv=40)
    o = np.argsort(w)
    w, v = w[o], v[:, o]
    Js = [(-1 + math.sqrt(1 + 4 * S.m.J2(v[:, k]))) / 2 for k in range(K_STATES)]
    op_spin, op_sd = _OPS
    e_top = float(eigsh(op, k=1, which="LA", tol=1e-8, return_eigenvectors=False)[0])
    exact = dict(E=[float(e) for e in w], J=Js, vecs=v, E_top=e_top, E_ref=(float(w[0]) + e_top) / 2,
                 O_SD=expect(S, op_sd, v[:, 0].astype(complex)), sigma_z_p=expect(S, op_spin, v[:, 0].astype(complex)))
    print("exact", exact["E"], Js, exact["O_SD"], exact["sigma_z_p"], f"{time.time() - t0:.0f} s", flush=True)
    rest = [n for n in order if n != ("diag",)]
    shuffles = {}
    for seed in (1, 2):
        r = np.random.default_rng(seed)
        perm = [("diag",)] + [rest[i] for i in r.permutation(len(rest))]
        shuffles[f"shuffled classes, seed {seed}"] = perm
    tol = 1e-9
    jobs = [("first", dt0, "schedule", order, exact, tol)]
    if not quick:
        jobs += [("first", dt0, "schedule reversed", order[::-1], exact, tol)]
        jobs += [("first", dt0, name, perm, exact, tol) for name, perm in shuffles.items()]
        jobs += [("first", dt0 * f, "schedule", order, exact, tol) for f in (2, 4, 8, 16, 32)]
        jobs += [("second", 2 * dt0, "schedule", order, exact, tol)]
    if n_workers > 1:
        import multiprocessing as mp
        with mp.get_context("fork").Pool(n_workers) as pool:
            runs = pool.map(run_one, jobs, chunksize=1)
    else:
        runs = [run_one(j) for j in jobs]
    head = runs[0]
    gap = exact["E"][1] - exact["E"][0]
    out = dict(
        card="R4-ch03-N01", date="2026-12-21", nucleus="27Al", space="sd", interaction="USDB", M2=M2, dim=S.dim,
        strings_per_step=sched["strings_per_step"], classes=len(order),
        dt_model_gev_inv=dt0, dt_model_mev_inv=dt0 * 1e-3,
        checks=dict(class_sum_vs_sm_matvec=h_diff, generator_at_small_dt=gen_diff, norm_after_one_step=norm_diff),
        exact=dict(E_mev=exact["E"], J=Js, gap_mev=[exact["E"][k] - exact["E"][0] for k in (1, 2)],
                   E_top_mev=exact["E_top"], E_ref_mev=exact["E_ref"],
                   O_SD=exact["O_SD"], sigma_z_p=exact["sigma_z_p"]),
        model=dict(gap_al27_usdb_mev=a.gap_al27_usdb_mev.value, eps_mu2e=a.eps_mu2e.value,
                   sd_element_expectation=a.sd_element_expectation.value,
                   steps_per_shot=ch3.n_trotter(a, (a.gap_al27_usdb_mev.value, a.gap_al27_usdb_mev.value))),
        at_model_step=dict(
            ground_energy_shift_mev=head["ground_energy_shift_mev"],
            gap_shift_mev=head["gap_shift_mev"][0], gap_shift_relative=head["gap_shift_relative"][0],
            ground_state_infidelity=head["ground_state_infidelity"],
            O_SD_shift_relative=head["O_SD_shift_relative"],
            O_SD_shift_over_eps_mu2e=abs(head["O_SD_shift_relative"]) / a.eps_mu2e.value,
            gap_shift_over_gap=abs(head["gap_shift_mev"][0]) / gap),
        runs=runs, seconds=round(time.time() - t0, 1))
    name = "trotter_error_sd_quick.json" if quick else "trotter_error_sd.json"
    (sc.HERE / name).write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out["at_model_step"], indent=1))


if __name__ == "__main__":
    main()
