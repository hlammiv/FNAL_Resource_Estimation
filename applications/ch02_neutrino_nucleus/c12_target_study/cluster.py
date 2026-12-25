"""Adds 8Be + 4He configurations at every inequivalent separation to a basis (no optimization), to resolve the breakup channel.
Each 8Be determinant of the list and the 4He orbital are placed at relative displacement d. The 48 images follow in mix.py.
Usage: cluster.py basis.npz be8.npz ndet8 he4.orb out.npz cap    prints the spectrum before and after, and the 8Be and 4He energies at the same level"""
import sys, json
import numpy as np
from mix import Mix
z = np.load(sys.argv[1]); h = json.loads(str(z["h"])); L = 8; M = Mix(".", 3, L, h); M.load(sys.argv[1]); print("before", len(M.D), np.round(M.solve()[0][:5], 3), flush=True)
z8 = np.load(sys.argv[2]); M8 = Mix(".", 2, L, h); sel = []; k8 = int(sys.argv[3])
while len(sel) < k8:
    sel.append(min((i for i in range(len(z8["D"])) if i not in sel), key=lambda i: M8.solve(z8["H"][np.ix_(sel + [i], sel + [i])], z8["S"][np.ix_(sel + [i], sel + [i])])[0][0]))
e8 = [float(M8.solve(z8["H"][np.ix_(sel[:k], sel[:k])], z8["S"][np.ix_(sel[:k], sel[:k])])[0][0]) for k in range(1, k8 + 1)]
al = np.fromfile(sys.argv[4]).reshape(1, -1); M4 = Mix(".", 1, L, h); e4 = M4.add(al, 0, 0); print("E(8Be) at this level", np.round(e8, 3), "all", round(float(M8.solve(z8["H"], z8["S"])[0][0]), 3), "E(4He)", round(e4, 3), flush=True)


def centered(o):
    """Shift the density maximum of the smoothed density to the origin."""
    r = (o ** 2).sum(0).reshape(L, L, L); k = np.stack(np.meshgrid(*[2 * np.pi * np.arange(L) / L] * 3, indexing="ij")); g = np.fft.ifftn(np.fft.fftn(r) * np.exp(-2 * (6 - 2 * np.cos(k).sum(0)))).real
    s = np.unravel_index(g.argmax(), g.shape); return np.stack([np.roll(q.reshape(L, L, L), [-v for v in s], (0, 1, 2)).ravel() for q in o])


al = centered(al); C = []; cap = int(sys.argv[6]); rng = np.random.default_rng(5)
for i in sel:
    b = centered(z8["D"][i]); rho = (b ** 2).sum(0)
    keep = [o for o in M.ops if np.abs(rho[o] - rho).max() < 0.1 * rho.max()]; seen = set()        # symmetries of the 8Be density
    x = M.x
    for d in np.argsort((np.minimum(x, L - x) ** 2).sum(1)):
        if d in seen:
            continue
        seen |= {int(o[d]) for o in keep} | {int(np.nonzero(o == d)[0][0]) for o in keep}
        a = np.roll(al[0].reshape(L, L, L), tuple(x[d]), (0, 1, 2)).ravel(); D = np.stack([a, *b]); g = np.linalg.svd(D / np.linalg.norm(D, axis=1)[:, None])[1]
        if g[-1] > 0.25:
            C.append(M.norm(D))
tot = len(C); C = [C[i] for i in sorted(rng.choice(tot, min(cap, tot), replace=False))]          # a random subset of the separations if there are too many
print("8Be + 4He configurations", tot, "kept", len(C), flush=True)
m0 = len(M.D); D = list(M.D) + C; k = [M.images(x) for x in C]; M.D = np.array(D); M.Y = np.concatenate([M.Y, np.stack([q[0] for q in k])]); M.Yh = np.concatenate([M.Yh, np.stack([q[1] for q in k])])
m = len(D); H, S = np.zeros((m, m)), np.zeros((m, m)); H[:m0, :m0], S[:m0, :m0] = M.H, M.S
for i in range(m0, m):
    hh, ss, _, _ = M.kern(M.D[i], M.Y[:i + 1], M.Yh[:i + 1], 0); H[i, :i + 1] = H[:i + 1, i] = hh; S[i, :i + 1] = S[:i + 1, i] = ss
    if i % 20 == 0 or i == m - 1:
        print(i + 1, np.round(M.solve(H[:i + 1, :i + 1], S[:i + 1, :i + 1])[0][:5], 3), flush=True)
M.H, M.S = H, S; M.save(sys.argv[5])
e, u = M.solve(H[m0:, m0:], S[m0:, m0:]); print("8Be + 4He configurations alone", np.round(e[:6], 3))
