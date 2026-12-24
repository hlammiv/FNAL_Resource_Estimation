"""Bias of the charge correlator when the prepared state is the ground state of the product formula itself.

A filter built from S(dt) = exp(-iV dt/2) exp(-iK dt) exp(-iV dt/2) converges to the eigenstate psi' of S(dt), not of H.
psi' is obtained here by the same kind of filter (Gaussian window in time, applied to the exact ground state), its phase
gives E0'. Then C'(tau) = <psi'|J+ S^n J|psi'> exp(i E0' tau) is compared with the exact C(tau). This is the total
product-formula error of a filtered preparation plus evolution, with the measured reference energy.
Usage: trotter_filtered.py A L dt [dt ...]    appends to trotter_filtered.json
"""
import json, os, sys
sys.dont_write_bytecode = True
import numpy as np
import trotter_fewbody as tf
HERE = os.path.dirname(os.path.abspath(__file__))


def step(M, A, v, pk, dt):
    if A == 4:
        M.expV(v, dt / 2)
        return M.expV(M.applyK(v, pk), dt / 2)
    return M.expV(M.applyK(M.expV(v, dt / 2), pk), dt / 2)


def main():
    A, L = int(sys.argv[1]), int(sys.argv[2])
    M = tf.Tri(L) if A == 3 else tf.Alpha(L)
    e0, psi, res, g0 = tf.ground(M, A, L)
    gq = M.ek(1)
    phi = M.insertion(psi); nr = np.vdot(phi, phi).real
    al, be, e, u = tf.lanczos(lambda v: M.applyK(v, gq) + M.V(v), phi / np.sqrt(nr), 70)
    C = {t: nr * np.sum(u[0] ** 2 * np.exp(-1j * (e - e0) * t)) for t in tf.TAUS}
    out = dict(A=A, L=L, E0=e0, rows=[])
    for dt in map(float, sys.argv[3:]):
        p0, pk = np.exp(-1j * dt * g0), np.exp(-1j * dt * gq)
        th = -np.angle(np.vdot(psi, step(M, A, psi.copy(), p0, dt)))       # phase per step
        x = psi.copy()
        sig = 0.6                                                          # MeV^-1, against excitations above about 6 MeV at P = 0
        n = int(3.2 * sig / dt)
        for rnd in range(2):
            acc, v = 0.5 * x, x
            for k in range(1, n + 1):
                v = step(M, A, v.copy(), p0, dt)
                acc = acc + np.exp(-(k * dt / sig) ** 2 / 2) * np.exp(1j * th * k) * v
            x = acc / np.linalg.norm(acc)
            y = step(M, A, x.copy(), p0, dt); ov = np.vdot(x, y); th = -np.angle(ov)
        resid = float(np.linalg.norm(y - ov * x))
        f = M.insertion(x); a = f.copy()
        for k in range(1, round(0.2 / dt) + 1):
            a = step(M, A, a.copy(), pk, dt)
            for t in tf.TAUS:
                if abs(k * dt - t) < 1e-9:
                    c = np.vdot(f, a) * np.exp(1j * th * k)
                    out["rows"].append(dict(tau=t, dt=dt, bias=float(abs(c - C[t])), C_abs=float(abs(C[t])), E0_shift=float(th / dt - e0),
                                            infidelity=float(1 - abs(np.vdot(x, psi)) ** 2), eigen_residual=resid))
        print(json.dumps(out["rows"][-1]), flush=True)
        p = os.path.join(HERE, "trotter_filtered.json")
        d = json.load(open(p)) if os.path.exists(p) else {}
        d[f"A{A}_L{L}"] = out
        json.dump(d, open(p, "w"), indent=1)


if __name__ == "__main__":
    main()
