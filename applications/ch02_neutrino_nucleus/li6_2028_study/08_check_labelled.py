"""The chosen 6Li circuit replayed on six labelled nucleons (27^5 relative positions, FFT kinetic term, no Fock basis,
no point group): start state, 12 preparation layers, current, product formula.  Compares with 03_prep.py and
04_correlator.py.  Uses none of the operators of engine.py, only its lifted exact ground state for the overlap."""
import json, os, sys, itertools
import numpy as np
import scipy.fft as sfft
from engine import Sector, LI6, T, C0, D0
HERE = os.path.dirname(os.path.abspath(__file__))
LAY, STEPS = (int(x) for x in (sys.argv[1:] or (12, 6)))
W = int(os.environ.get("NUMBA_NUM_THREADS", 4))
M, sh5, sh = 27, (27,) * 5, (3,) * 15
ax = lambda v, k: np.asarray(v).reshape([M if a == k else 1 for a in range(5)])
x = [ax(np.arange(M), k) for k in range(5)] + [np.zeros((1,) * 5, int)]
f2, f3 = np.zeros(sh5, np.int8), np.zeros(sh5, np.int8)
for a, b in itertools.combinations(range(6), 2): f2 += (x[a] == x[b])
for a, b, c in itertools.combinations(range(6), 3): f3 += ((x[a] == x[b]) & (x[b] == x[c]))
dig = [[(m // 3 ** k) % 3 for m in range(M)] for k in range(3)]
def kin(Q):
    K = np.full(sh5, 36 * T)
    for k in range(3):
        p = [ax(dig[k], n) for n in range(5)]
        for q in p: K -= 2 * T * np.cos(2 * np.pi * q / 3)
        K -= 2 * T * np.cos(2 * np.pi * ((Q if k == 0 else 0) - sum(p)) / 3)
    return K
def ek(v, K, dt):
    h = sfft.fftn(v.reshape(sh), norm="ortho", workers=W, overwrite_x=True).reshape(sh5)
    h *= np.exp(-1j * dt * K)
    return sfft.ifftn(h.reshape(sh), norm="ortho", workers=W, overwrite_x=True).reshape(sh5)
tab2 = lambda a: np.exp(-1j * a * C0 * np.arange(16))[f2]
tab3 = lambda a: np.exp(-1j * a * D0 * np.arange(21))[f3]
run = next(r for r in json.load(open(HERE + "/prep_li6_mode3.json"))["runs"] if r["layers"] == LAY)
v = np.zeros(sh5, complex)
for k in range(3):
    for s in (1, -1):
        w = np.exp(2j * np.pi * s * np.array(dig[k]) / 3)
        v += (ax(w, 1) - ax(w, 0)) * (ax(w.conj(), 4) - ax(w.conj(), 3))
v /= np.linalg.norm(v)
K = kin(0)
for a2, a3, dk in np.array(run["theta"]).reshape(-1, 3) / 100:
    v *= tab2(a2); v *= tab3(a3); v = ek(v, K, dk)
h = sfft.fftn(v.reshape(sh), norm="ortho", workers=W).reshape(sh5)
E = float((np.abs(h) ** 2 * K).sum() + (np.abs(v) ** 2 * (C0 * f2 + D0 * f3)).sum()); del h, K
G = np.load(HERE + "/li6_ground.npz"); P = Sector(LI6, build=False)
full = P.to_full(G["psi"]).reshape(351, 27, 351); i, j = P.pairs.T
g = v[i[:, None, None], j[:, None, None], np.arange(27)[None, :, None], i[None, None, :], j[None, None, :]] * 2
F = float(abs(np.vdot(full, g)) ** 2); del full, g
out = dict(layers=LAY, steps=STEPS, E_MeV=E, overlap2=F, difference_E=E - run["E_MeV"], difference_overlap2=F - run["overlap2"])
q = np.exp(2j * np.pi * np.array(dig[0]) / 3)
v *= (ax(q, 0) + ax(q, 1) + ax(q, 2)) / 3
K = kin(1); tau = .005 * STEPS; dt = .005
u = ek(v.copy(), K, dt / 2)
for n in range(STEPS):
    u *= tab2(dt); u *= tab3(dt); u = ek(u, K, dt if n < STEPS - 1 else dt / 2)
C = np.vdot(v, u) * np.exp(1j * float(G["E"]) * tau)
row = next(r for r in json.load(open(HERE + "/correlator_li6.json"))[f"prep_mode3_{LAY}"]["rows"] if r["tau"] == round(tau, 3) and r["steps"] == STEPS)
out.update(C=[C.real, C.imag], C_engine=row["C"], difference_C=float(abs(C - complex(*row["C"]))), static_strength=float(np.vdot(v, v).real))
print(json.dumps(out, indent=1)); json.dump(out, open(HERE + "/check_labelled.json", "w"), indent=1)
