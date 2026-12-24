"""Static strength S(q) = <|J|^2>, J = (1/Z) sum_p exp(i q x_p), q = 2 pi/(8a), and pair distances from the gfmc walker dumps.

2 x mixed - variational (extrapolated estimator). The elastic pole is not computed, so S(q) is only an upper bound on the
inelastic strength. Usage: structure.py DATADIR
"""
import json, os, sys
import numpy as np
from overlaps import read, X, HERE, mean_err
out = {}
for n, tag in ((1, "4"), (2, "8"), (3, "12")):
    r = {}
    for kind in "vm":
        p = read(os.path.join(sys.argv[1], f"{kind}{tag}.bin"))[3][:, :4 * n].reshape(-1, 4, n)
        x = X[p]                                                      # (M, species, i, 3)
        s = 0
        for ax in range(3):
            J = np.exp(2j * np.pi * x[:, :2, :, ax] / 8).reshape(len(p), -1).mean(1)
            s = s + np.abs(J) ** 2 / 3
        d = np.abs(p[:, 0][:, :, None, None] * 0 + 1)
        occ = [np.mean([(p.reshape(len(p), -1) == k).sum(1) for k in range(0, 512, 37)], axis=0)]
        q = np.sort(p.reshape(len(p), -1), axis=1)
        full = ((q[:, 3:] == q[:, :-3]).sum(1)) if q.shape[1] > 3 else 0
        r[kind] = [*mean_err(s), *mean_err(full.astype(float))]
    out[f"A{4*n}"] = dict(S_q=2 * r["m"][0] - r["v"][0], S_q_err=float(np.hypot(2 * r["m"][1], r["v"][1])), S_q_mixed=r["m"][0], S_q_vmc=r["v"][0],
                          quadruply_occupied_sites=2 * r["m"][2] - r["v"][2])
    print(4 * n, out[f"A{4*n}"])
json.dump(out, open(os.path.join(HERE, "structure.json"), "w"), indent=1, default=float)
