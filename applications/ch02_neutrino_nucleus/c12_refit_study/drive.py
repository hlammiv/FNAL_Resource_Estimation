"""Best momentum-projected determinant (vap_scan.best) as trial and start, then AFMC. Appends to energies.jsonl.
Usage: drive.py bindir tag '{"t":..,"C0":..,...}' L "4,8,12" dt walkers beta eqbeta [seed] [orbital file to use instead]"""
import json, os, subprocess, sys, time
import numpy as np
from vap_scan import best


def run(bindir, tag, p, L, A, dt, walkers, beta, eqbeta, seed=1, orb=None):
    n = A // 4; t0 = time.time(); E = None
    if orb is None:
        orb = f"{bindir}/{tag}_L{L}_A{A}.orb"
        if not os.path.exists(orb):
            E, x, al = best(bindir, n, L, p, m=4 if n == 1 else 40)
            q = np.linalg.qr(x.reshape(n, -1).T)[0].T
            np.ascontiguousarray(q).tofile(orb)
    k = dict(p, n=n, L=L, orb=orb, dt=dt, walkers=walkers, beta=beta, eqbeta=eqbeta, seed=seed, meas=max(1, round(0.02 / dt)), out=f"{bindir}/{tag}_L{L}_A{A}_dt{dt}_w{walkers}_s{seed}.tr")
    o = subprocess.run([bindir + "/afmc"] + [f"{x}={y}" for x, y in k.items()], capture_output=True, text=True)
    r = json.loads(o.stdout); r.update(tag=tag, seed=seed, seconds=round(time.time() - t0), orb=os.path.basename(orb))
    open("energies.jsonl", "a").write(json.dumps(r) + "\n")
    print(tag, "L", L, "A", A, "dt", dt, "w", walkers, "VAP %.3f P0 %.4f E %.3f(%.3f) growth %.3f(%.3f) %d s" % (r["E_trial"], r["P0_weight"], r["E_mix"], r["err"], r["E_growth"], r["err_growth"], r["seconds"]), flush=True)
    return r


if __name__ == "__main__":
    b, tag, p, L, As, dt, w, beta, eq = sys.argv[1:10]
    for A in map(int, As.split(",")):
        run(b, tag, json.loads(p), int(L), A, float(dt), int(w), float(beta), float(eq), int(sys.argv[10]) if len(sys.argv) > 10 else 1, sys.argv[11] if len(sys.argv) > 11 else None)
