import numpy as np, sys
sys.dont_write_bytecode = True
from ladder import *
np.set_printoptions(precision=4, suppress=True, linewidth=160)
# band structure via large ring: spectrum, edge velocity, gap
for Ly in (2, 4, 6):
    Lx = 64
    e, v = np.linalg.eigh(hmat(Lx, Ly, bc=1))
    w = row_weights(v, Lx, Ly)
    ingap = np.where(np.abs(e) < 1.0)[0]
    # momentum of each state per 2-column cell: use translation by 2 columns
    T = np.zeros((Lx * Ly, Lx * Ly)); 
    for x in range(Lx):
        for y in range(Ly):
            T[((x + 2) % Lx) * Ly + y, x * Ly + y] = 1
    ks = []
    for i in ingap:
        ks.append(np.angle(v[:, i].conj() @ T @ v[:, i]))
    ks = np.array(ks)
    A = [i for i in ingap if w[0, i] > 0.5]; B = [i for i in ingap if w[Ly - 1, i] > 0.5]
    print(f"Ly={Ly}: bulk band edge min|E| among non-edge states = {np.min(np.abs([e[i] for i in range(len(e)) if w[0,i]<0.5 and w[Ly-1,i]<0.5])) if Ly>2 else float('nan'):.3f}; "
          f"in-gap(|E|<1) states: {len(ingap)}, on A {len(A)}, on B {len(B)}; edge-A weight on row0 of the lowest |E| A state {max(w[0,A]):.4f}")
    # velocity from level spacing near zero: |dE/dk_col|, k_col spacing 2pi/Lx, but states come at spacing 2pi/Lx in unit-cell momentum /2
    eA = np.sort(e[A]); d = np.diff(eA)
    print(f"      edge-A level spacing near 0: {d[len(d)//2-2:len(d)//2+2]},  v = dE / (2 pi / Lx) = {np.median(d) * Lx / (2 * np.pi):.4f} (if one level per 2pi/Lx)")
# stiffness count at theta -> 0, APBC, uniform link:  R = 2 pi Lx E''(theta) / v  -> sum over gapless Weyl modes of q^2
for Ly in (2, 4):
    for Lx in (4, 8, 16, 32):
        def E(th, q=1.0, **kw):
            e = np.linalg.eigvalsh(hmat(Lx, Ly, q=q, theta=th, **kw)); return e[:Lx * Ly // 2].sum()
        d = 0.02
        k2 = (E(d) + E(-d) - 2 * E(0)) / d ** 2
        gapmin = np.min(np.abs(np.linalg.eigvalsh(hmat(Lx, Ly))))
        row = f"Ly={Ly} Lx={Lx}: min|E|={gapmin:.4f}  2 pi Lx E''(0) = {2*np.pi*Lx*k2:.4f}"
        if Ly == 4:
            k2c = (E(d, rowmask=[1, 1, 0, 0]) + E(-d, rowmask=[1, 1, 0, 0]) - 2 * E(0)) / d ** 2
            row += f"   copy rule rows 0-1 only: {2*np.pi*Lx*k2c:.4f}"
        print(row)
