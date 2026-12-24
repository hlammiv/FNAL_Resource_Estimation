"""Scans of families A (on-site C, D) and B (smeared C, s, with D = 0). At each spacing C is set by 3H = -8.48 MeV on a
large lattice, and the 4He energy is then read. Every point is appended to scan_fits.jsonl.
Usage: scan_fits.py path/to/ed4s A|B a ..."""
import json, subprocess, sys
from scipy.optimize import brentq
from fewbody import hop, two, three

EXE = sys.argv[1]
LBIG = {1.2: 12, 1.4: 10, 1.64: 10, 1.97: 8, 2.3: 8}


def he4(L, t, C, s, D):
    o = subprocess.run([EXE, str(L), repr(t), repr(C), repr(s), repr(D), "200"], capture_output=True, text=True).stdout
    return json.loads(o)["E0"]


def point(a, s=0.0, D=0.0, L4=6):
    t, L = hop(a), LBIG[a]
    lo, hi = -30 * t, -0.5 * t
    f = lambda C: three(L, t, C, s, D) + 8.48                       # noqa: E731
    C = brentq(f, lo, hi, xtol=1e-4)
    r = dict(a=a, t=t, s=s, C=C, D=D, L3=L, E3=f(C) - 8.48, E3_L8=three(8, t, C, s, D), E2_L16=two(16, t, C, s), L4=L4, E4=he4(L4, t, C, s, D))
    open("scan_fits.jsonl", "a").write(json.dumps(r) + "\n")
    print(json.dumps({k: round(v, 4) for k, v in r.items()}), flush=True)
    return r


if __name__ == "__main__":
    for a in map(float, sys.argv[3:]):
        if sys.argv[2] == "B":
            for s in (0.0, 0.05, 0.1, 0.2, 0.4):
                point(a, s=s)
        else:
            for D in (-40.0, 40.0, 126.954):
                point(a, D=D)
