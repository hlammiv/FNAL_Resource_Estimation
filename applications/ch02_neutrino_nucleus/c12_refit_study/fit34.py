"""Fit (C, D) to 3H = -8.48 and 4He = -28.3 MeV at fixed spacing a, smearing s, nearest-neighbor coupling C1 and rule for Q.
Newton iteration with Hellmann-Feynman derivatives. Every converged or failed point is appended to fits.jsonl.
Usage: fit34.py ed4s '{"a":1.97,"s":0.1,"C1r":0,"Qrule":"none"}' ...      (C1 = C1r * t)
Qrule: none (Q = 0) or positive (Q = -D^2/|C_site|, the edge of the sign-free region, C_site = C(1+6s^2) + 6|C1|)."""
import json, subprocess, sys
import numpy as np
from fewbody import hop, two, three

E3, E4 = -8.48, -28.30


def he4(exe, L, t, C, s, C1, D, Q, out=None):
    a = [exe, str(L)] + [repr(float(x)) for x in (t, C, s, C1, D, Q)] + ["300"] + ([out] if out else [])
    return json.loads(subprocess.run(a, capture_output=True, text=True).stdout)


def qval(rule, C, s, C1, D):
    return 0.0 if rule == "none" else -D * D / abs(C - 6 * C1)


def fit(exe, a, s=0.0, C1r=0.0, Qrule="none", L3=8, L4=6, x0=None):
    t = hop(a); C1 = C1r * t
    C, D = x0 if x0 else (-6.5 * t, 3.0 * t)
    ok = False
    for it in range(14):
        Q = qval(Qrule, C, s, C1, D)
        e3, a3, b3 = three(L3, t, C, s, C1, D, grad=True)
        r = he4(exe, L4, t, C, s, C1, D, Q)
        e4 = r["E0"]; pq = r["P_quad"]
        dq = np.array([0, 0]) if Qrule == "none" else np.array([-D * D / (C - 6 * C1) ** 2, -2 * D / abs(C - 6 * C1)])
        J = np.array([[a3, b3], [r["dE_dC"] + pq * dq[0], r["dE_dD"] + pq * dq[1]]])
        F = np.array([e3 - E3, e4 - E4])
        if abs(F).max() < 3e-3:
            ok = True
            break
        st = np.linalg.solve(J, -F)
        st *= min(1, 0.35 * abs(C) / max(abs(st[0]), 1e-9), 6 * t / max(abs(st[1]), 1e-9))
        C, D = C + st[0], D + st[1]
        if C > 0 or abs(D) > 400 * t:
            break
    o = dict(a=a, t=t, s=s, C1=C1, Qrule=Qrule, C=C, D=D, Q=Q, L3=L3, L4=L4, E3=e3, E4=e4, E2_L16=two(16, t, C, s, C1), converged=ok, iterations=it)
    open("fits.jsonl", "a").write(json.dumps(o) + "\n")
    print(json.dumps({k: round(v, 4) if isinstance(v, float) else v for k, v in o.items()}), flush=True)
    return o


if __name__ == "__main__":
    for j in sys.argv[2:]:
        fit(sys.argv[1], **json.loads(j))
