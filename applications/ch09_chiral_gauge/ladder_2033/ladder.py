"""Single-particle hopping matrix of the Wang-Wen / Zeng et al. 2202.12355 / Chi et al. 2610.42103 ladder
(Fig. 1 of 2610.42103): one orbital per site, sites (x, y), x = 0..Lx-1 (ring), y = 0..Ly-1 (y = 0 edge A,
y = Ly-1 edge B).  H = sum t_{r'r} c^dag_{r'} c_r + h.c.
  NN: t1 e^{i pi/4} c^dag_{r'} c_r along the arrow r -> r'.  x-bond (x,y)-(x+1,y): arrow +x if (x+y) even, else -x.
      y-bond (x,y)-(x,y+1): arrow +y if (x+y) odd, else -y.
  NNN: both diagonals of the plaquette with corner (x,y): -t2 if (x+y) even, +t2 if odd (real).
conj=True complex-conjugates the hops (flavors 3, 4: opposite Chern number).
Link phases: every hop from column x to column x+1 (x-bonds and diagonals) is multiplied by exp(i q a_x) for the
term c^dag_{x+1} c_x.  a = uniform theta/Lx by default, or all on the wrap bond (tree=True).
rowmask[y] (default all ones) multiplies the phase of a hop between rows y and y' by (rowmask[y]+rowmask[y'])/2:
the 'copy rule' of candidate (1) is rowmask = [1,1,0,0].  bc = -1 antiperiodic."""
import numpy as np
T1, T2 = 1.0, 0.5


def bonds(Lx, Ly):
    """list of (x, y, x', y', amplitude for c^dag_{x'y'} c_{xy}, dx) with dx = +1 if the bond goes column x -> x+1."""
    out = []
    ph = np.exp(1j * np.pi / 4)
    for x in range(Lx):
        for y in range(Ly):
            xp = (x + 1) % Lx
            # x-bond
            if (x + y) % 2 == 0:
                out.append((x, y, xp, y, T1 * ph, 1))            # arrow (x,y) -> (x+1,y)
            else:
                out.append((x, y, xp, y, T1 * np.conj(ph), 1))   # arrow (x+1,y) -> (x,y): c^dag_x c_{x+1} e^{i pi/4}
            if y + 1 < Ly:
                if (x + y) % 2 == 1:
                    out.append((x, y, x, y + 1, T1 * ph, 0))
                else:
                    out.append((x, y, x, y + 1, T1 * np.conj(ph), 0))
                s = -T2 if (x + y) % 2 == 0 else T2
                out.append((x, y, xp, y + 1, s, 1))
                out.append((x, y + 1, xp, y, s, 1))
    return out


def hmat(Lx, Ly, q=1.0, theta=0.0, conj=False, bc=-1, tree=False, rowmask=None):
    N = Lx * Ly
    idx = lambda x, y: x * Ly + y
    H = np.zeros((N, N), complex)
    rm = np.ones(Ly) if rowmask is None else np.asarray(rowmask, float)
    for (x, y, xp, yp, amp, dx) in bonds(Lx, Ly):
        a = np.conj(amp) if conj else amp
        if dx:
            w = 0.5 * (rm[y] + rm[yp])
            if tree:
                phase = np.exp(1j * q * theta * w) if x == Lx - 1 else 1.0
            else:
                phase = np.exp(1j * q * theta * w / Lx)
            if x == Lx - 1:
                phase = phase * bc
            a = a * phase
        H[idx(xp, yp), idx(x, y)] += a
        H[idx(x, y), idx(xp, yp)] += np.conj(a)
    return H


def row_weights(v, Lx, Ly):
    return (np.abs(v) ** 2).reshape(Lx, Ly, -1).sum(0)
