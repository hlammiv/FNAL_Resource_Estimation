import sys
sys.dont_write_bytecode = True
from v6_count import *
plans = {16: dict(first=(20, 20, 9), camp=(179, 179, 75, 65, 86, 179)),
         20: dict(first=(21, 20, 8), camp=(181, 180, 65, 65, 87, 181)),
         24: dict(first=(21, 21, 8), camp=(186, 186, 72, 67, 89, 186))}
for n in (16, 20, 24):
    for lab, kw in (("R0", dict(merged=False, frame="ch8")), ("R1", dict(merged=True, frame="ch8"))):
        c = cost(n, **kw); cdw = cost(n, dressed_rows=4, **kw)
        for gps, rus in ((1, 1), (1, 6), (2, 12)):
            lo, hi, peak, _ = depth(c, gps, rus); lod, hid, _, _ = depth(cdw, gps, rus)
            m, md = meas_layers(c, gps), meas_layers(cdw, gps)     # D_R = D_T + D_M (ruling 2026-12-20)
            lo, hi, lod, hid = lo + m[0], hi + m[1], lod + md[0], hid + md[1]
            w = (wall(c["T"], lo), wall(c["T"], hi)); wd = (wall(cdw["T"], lod), wall(cdw["T"], hid))
            f = plans[n]["first"]; k = plans[n]["camp"]
            first = [f[0] * w[i] + f[1] * wd[i] + f[2] * w[i] for i in (0, 1)]
            camp = [(k[0] + k[2] + k[3] + k[4] + k[5]) * w[i] + k[1] * wd[i] for i in (0, 1)]
            print(f"n={n} {lab} LQ {128+peak}: N_T {c['T']:.3e} (DW arm {cdw['T']:.3e}), D_T {lo-m[0]:.0f}-{hi-m[1]:.0f}, F* {c['T']/(hi-m[1]):.1f}-{c['T']/(lo-m[0]):.1f}, D_R {lo:.0f}-{hi:.0f}, "
                  f"shot {w[0]*1e3:.0f}-{w[1]*1e3:.0f} ms; first result {sum(f)} shots {first[0]:.1f}-{first[1]:.1f} s; campaign {sum(k)} shots {camp[0]:.0f}-{camp[1]:.0f} s = {camp[0]/60:.1f}-{camp[1]/60:.1f} min; "
                  f"designer's 181/4800 shots: {181*w[0]:.0f}-{181*w[1]:.0f} s / {4800*w[0]/60:.1f}-{4800*w[1]/60:.1f} min")
