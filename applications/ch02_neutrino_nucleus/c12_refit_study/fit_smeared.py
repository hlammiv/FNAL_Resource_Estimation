"""Family C: V = sum_n [c2/2 :rt^2: + c3/6 :rt3^3: + c4/24 :rt3^4:], rt = rho + s sum_nn rho', rt3 with s3.
(c2, c3) fitted to 3H = -8.48 and 4He = -28.3 MeV at each (a, s), continuing in s. Appends to fits_smeared.jsonl.
Usage: fit_smeared.py ed4t a rule s1[:s3] s2[:s3] ...    rule: none (c4 = 0) or positive (c4 = -c3^2/|c2|, sign-free edge)"""
import json, os, subprocess, sys
import numpy as np
from fewbody import hop, three_smeared

E3, E4 = -8.48, float(os.environ.get("E4_TARGET", "-28.30"))      # -29.04 on 6^3 gives -28.30 on 8^3 at a = 1.4 fm


def he4(exe, L, t, s, c2, c3, c4, s3, out=None):
    a = [exe, str(L)] + [repr(float(x)) for x in (t, c2, s, c3, c4)] + ["400", repr(float(s3))] + ([out] if out else [])
    return json.loads(subprocess.run(a, capture_output=True, text=True).stdout)


def fit(exe, a, s, rule, x0, s3=None, L3=8, L4=6):
    s3 = s if s3 is None else s3
    t = hop(a); c2, c3 = x0; ok = False
    for it in range(15):
        c4 = 0.0 if rule == "none" else -c3 * c3 / abs(c2)
        e3, g2, g3, r3 = three_smeared(L3, t, c2, s, c3, s3)
        r = he4(exe, L4, t, s, c2, c3, c4, s3); F = np.array([e3 - E3, r["E0"] - E4])
        if abs(F).max() < 3e-3:
            ok = True
            break
        d = (0, 0) if rule == "none" else (-c3 * c3 / c2 ** 2, -2 * c3 / abs(c2))
        J = np.array([[g2, g3], [r["dE_dC"] + r["dE_dQ"] * d[0], r["dE_dD"] + r["dE_dQ"] * d[1]]])
        st = np.linalg.solve(J, -F); st *= min(1, 0.3 * abs(c2) / max(abs(st[0]), 1e-9))
        c2, c3 = c2 + st[0], c3 + st[1]
        if c2 > 0 or abs(c3) > 100 * abs(c2):
            break
    o = dict(a=a, t=t, s=s, s3=s3, rule=rule, c2=c2, c3=c3, c4=c4, L3=L3, L4=L4, E3=e3, E4=r["E0"], r3_fm=a * r3 ** .5, r4_fm=a * max(r["r2_lattice_units"], 0) ** .5, P_quad=r["P_quad"], converged=ok)
    open("fits_smeared.jsonl", "a").write(json.dumps(o) + "\n")
    print(json.dumps({k: round(v, 4) if isinstance(v, float) else v for k, v in o.items()}), flush=True)
    return o


if __name__ == "__main__":
    exe, a, rule = sys.argv[1], float(sys.argv[2]), sys.argv[3]; t = hop(a); x = (-7.0 * t, 3.5 * t)
    for w in sys.argv[4:]:
        s, s3 = (list(map(float, w.split(":"))) * 2)[:2]
        if s > 0.25 and x[0] < -6 * t:
            x = (-35.0 * t / 10.58, 23.0 * t / 10.58)
        elif s > 0.15 and x[0] < -6 * t:                                # rough scaling of the couplings with the smearing
            x = (x[0] * 0.7, x[1] * 0.7)
        f = fit(exe, a, s, rule, x, s3)
        if f["converged"]:
            x = (f["c2"], f["c3"])
