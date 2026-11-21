import numpy as np, sys
sys.dont_write_bytecode = True
from slabv import *
np.set_printoptions(linewidth=220, precision=3, suppress=True)
L, W = 16, 4
TWO_PI = 2 * np.pi


def final(rows, n, dt=0.25, M=1.0, r=1.0, qth=TWO_PI, shape="sin2", hop=1.0, mode="trotter"):
    p0, _ = ground(L, W, M, r, hop)
    if mode == "trotter":
        return trotter(p0, L, W, qth, rows, n, dt, M, r, hop, shape)
    return exact(p0, L, W, qth, rows, n, dt, M, r, shape, piecewise=True)


OBS = {"N0 (wall)": [1, 0, 0, 0], "N1+N2": [0, 1, 1, 0], "N3 (far)": [0, 0, 0, 1], "N0-N3": [1, 0, 0, -1],
       "N0+N1": [1, 1, 0, 0], "(N1+N2-N0)/2": [-0.5, 0.5, 0.5, 0]}

for n in (16, 20, 24):
    print(f"\n==== n = {n} sweeps, dt = 0.25: per-shot mean change and variance (exact, Wick) of each estimator")
    arms = [("signal q theta=2pi rows 0,1", dict(rows=(0, 1))), ("L3 at 2pi/5 (q theta=6pi/5)", dict(rows=(0, 1), qth=TWO_PI * 3 / 5)),
            ("L4 at 2pi/5 (q theta=8pi/5)", dict(rows=(0, 1), qth=TWO_PI * 4 / 5)), ("R5 at 2pi/5", dict(rows=(0, 1), M=-1.0, r=-1.0)),
            ("DW control (all rows)", dict(rows=(0, 1, 2, 3))), ("trivial M=-1", dict(rows=(0, 1), M=-1.0)),
            ("hopping off", dict(rows=(0, 1), hop=0.0)), ("theta = 0 (no pump)", dict(rows=(0, 1), qth=0.0))]
    store = {}
    for name, kw in arms:
        p = final(n=n, **kw)
        occ = rows_occ(p, L, W) - L
        line = f"  {name:30s}"
        for o, w in OBS.items():
            m = float(np.dot(w, occ)); v = lin_var(p, L, W, w)
            line += f" | {o}: {m:+.3f} var {v:.2f}"
        store[name] = (occ, lin_var(p, L, W, [1, 0, 0, 0]), lin_var(p, L, W, [0, 0, 0, 1]), lin_var(p, L, W, [0, 1, 1, 0]))
        print(line)
    c = abs(store["signal q theta=2pi rows 0,1"][0][0])
    print(f"  contrast (wall row) = {c:.3f}")
    print("  shots for a standard error of 30% / 10% of the wall contrast on each quantity (no reference run needed: <N_s> = 16 exactly at theta=0):")
    tot30 = tot10 = 0
    for name, key, idx in [("signal: wall row", "signal q theta=2pi rows 0,1", 1), ("signal: rows 1+2", "signal q theta=2pi rows 0,1", 3),
                           ("signal: far wall", "signal q theta=2pi rows 0,1", 2), ("DW control: far wall", "DW control (all rows)", 2),
                           ("DW control: wall row", "DW control (all rows)", 1),
                           ("trivial: wall row", "trivial M=-1", 1), ("R5: wall row", "R5 at 2pi/5", 1)]:
        v = store[key][idx]
        print(f"    {name:22s} var {v:.2f}: 30% -> {int(np.ceil(v/(0.3*c)**2)):4d} shots, 10% -> {int(np.ceil(v/(0.1*c)**2)):4d} shots")
    # anomaly sum: S = 3 dN3 + 4 dN4 + 5 dN5 on the wall row, three circuits
    q = np.array([3, 4, 5.0])
    v = np.array([store["L3 at 2pi/5 (q theta=6pi/5)"][1], store["L4 at 2pi/5 (q theta=8pi/5)"][1], store["signal q theta=2pi rows 0,1"][1]])
    vR = np.array([v[0], v[1], store["R5 at 2pi/5"][1]])
    S_an = 3 * store["L3 at 2pi/5 (q theta=6pi/5)"][0][0] + 4 * store["L4 at 2pi/5 (q theta=8pi/5)"][0][0] + 5 * store["signal q theta=2pi rows 0,1"][0][0]
    S_af = 3 * store["L3 at 2pi/5 (q theta=6pi/5)"][0][0] + 4 * store["L4 at 2pi/5 (q theta=8pi/5)"][0][0] + 5 * store["R5 at 2pi/5"][0][0]
    print(f"  anomaly sums on the wall row: anomalous {S_an:+.3f}, anomaly-free {S_af:+.3f}")
    for frac in (0.3, 0.1):
        sig = frac * abs(S_an)
        # optimal allocation n_i proportional to q_i sqrt(v_i): total = (sum q_i sqrt v_i)^2 / sig^2
        tot = (q * np.sqrt(v)).sum() ** 2 / sig ** 2
        ni = np.ceil(tot * q * np.sqrt(v) / (q * np.sqrt(v)).sum()).astype(int)
        eq = int(np.ceil((q ** 2 * v).sum() / sig ** 2))
        print(f"    standard error {frac:.0%} of {abs(S_an):.1f} on the sum: shots per species L3,L4,L5 = {ni} (optimal, total {ni.sum()}), or {eq} each (equal)")

print("\n== piecewise-exact DW control and signal at long ramps (slow-limit values)")
for n in (24, 32, 48, 64):
    p = final((0, 1, 2, 3), n, mode="pw"); p2 = final((0, 1), n, mode="pw")
    print(f"  n={n}: DW {rows_occ(p, L, W) - L}   signal {rows_occ(p2, L, W) - L}")
