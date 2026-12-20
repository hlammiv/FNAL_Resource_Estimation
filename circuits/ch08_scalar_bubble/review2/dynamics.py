"""Small lattices rebuilt from the QASM templates; headline product vs independent Strang, first order, exact.
usage: dynamics.py INST LX LY NSTEPS"""
import sys, pickle, time
import os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
# templates.pkl is written by check_struct.py (not in the repository); REVIEW2_TEMPLATES overrides its path
TEMPLATES = os.environ.get("REVIEW2_TEMPLATES", "templates.pkl")
from physics import *
import scipy.sparse as sp
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import expm

inst, LX, LY, NST = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
T = pickle.load(open(TEMPLATES, "rb"))[inst]
tmpl, d = T["tmpl"], T["d"]
n_q, K, tau = int(math.log2(d["K"])), d["K"], d["tau"]
dims = (LX, LY)
V = LX * LY
n_data = V * n_q
N = n_data + 1
pairs = torus_pairs(dims)
print(inst, "on", dims, "periodic; pairs", dict(pairs), "qubits", N, "steps", NST, flush=True)
rng = np.random.default_rng(7)


def place(ops, kind, key):
    out = []
    for name, qs, p, cond in ops:
        g = []
        for q in qs:
            if q == 2 * n_q:
                g.append(n_data)
            elif kind == "link":
                x, y = key
                g.append((x if q < n_q else y) * n_q + q % n_q)
            else:
                g.append(key * n_q + q)
        out.append((name, tuple(g), p, cond))
    return out


def step_ops(first):
    ops = []
    for x in range(V):
        ops += place(tmpl[(first, "onsite")], "onsite", x)
    for (x, y), m in pairs.items():
        for _ in range(m):
            ops += place(tmpl[(first, "link")], "link", (x, y))
    for x in range(V):
        ops += place(tmpl[(first, "kin")], "kin", x)
    return ops


# ---------- independent operators on the data register (no ancilla) ----------
idx = np.arange(2 ** n_data)
j = np.stack([(idx >> (x * n_q)) & (K - 1) for x in range(V)], 1)
phi = d["grid"][j]
HV = vpot(phi, d).sum(1) + 0.5 * sum(m * (phi[:, a] - phi[:, b]) ** 2 for (a, b), m in pairs.items())
Pi = pi_matrix(d)
Pi2h = (Pi @ Pi / 2)
UK1 = expm(-1j * tau * Pi2h)


def apply_site(psi, M, x):
    t = psi.reshape([2 ** n_q] * V)        # axis 0 = most significant site = site V-1
    ax = V - 1 - x
    return np.moveaxis(np.tensordot(M, t, axes=([1], [ax])), 0, ax).reshape(-1)


def kin(psi, U=UK1):
    for x in range(V):
        psi = apply_site(psi, U, x)
    return psi


def vstep(psi, f):
    return psi * np.exp(-1j * f * tau * HV)


def strang(psi, n, sub=1):
    UKs = expm(-1j * tau / sub * Pi2h)
    for _ in range(n * sub):
        psi = vstep(psi, 0.5 / sub)
        psi = kin(psi, UKs)
        psi = vstep(psi, 0.5 / sub)
    return psi


def first_order(psi, n):
    for _ in range(n):
        psi = kin(vstep(psi, 1.0))
    return psi


# exact
rows, cols, vals = [], [], []
for x in range(V):
    jx = j[:, x]
    base = idx & ~((K - 1) << (x * n_q))
    for kk in range(K):
        rows.append(idx); cols.append(base | (kk << (x * n_q))); vals.append(Pi2h[jx, kk])
Hk = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(2 ** n_data,) * 2)
Hfull = Hk + sp.diags(HV)
print("hermitian:", abs(Hfull - Hfull.conj().T).max(), flush=True)

# initial states
g = np.exp(-(d["grid"]) ** 2 / (4 * d["sphi"] ** 2)); g /= np.linalg.norm(g)
psi_g = g
for _ in range(V - 1):
    psi_g = np.kron(psi_g, g)
psi_r = rng.normal(size=2 ** n_data) + 1j * rng.normal(size=2 ** n_data); psi_r /= np.linalg.norm(psi_r)

phib = d["s"] * (1.5 - math.sqrt(2.25 - 2 * ALPHA)) / ALPHA
below = (phi < phib).all(1)

S1, Sn = step_ops(True), step_ops(False)
for lab, psi0 in (("gaussian FV", psi_g), ("random", psi_r)):
    t0 = time.time()
    full = np.zeros(2 ** N, complex); full[:2 ** n_data] = psi0
    sim = Sim(N, full, chooser=lambda p1: int(rng.random() < p1))
    nmeas = 0
    for s in range(NST):
        for op in (S1 if s == 0 else Sn):
            sim.op(op)
            nmeas += op[0] == "measure"
    assert np.abs(sim.psi[2 ** n_data:]).max() < 1e-12
    pc = sim.psi[:2 ** n_data]
    P_c = np.abs(pc) ** 2
    P_s = np.abs(strang(psi0, NST)) ** 2
    P_s2 = np.abs(strang(psi0, NST, 2)) ** 2
    P_s4 = np.abs(strang(psi0, NST, 4)) ** 2
    P_f = np.abs(first_order(psi0, NST)) ** 2
    P_f2 = np.abs(first_order_sub := None) if False else None
    pe = expm_multiply(-1j * NST * tau * Hfull, psi0)
    P_e = np.abs(pe) ** 2
    tv = lambda a, b: 0.5 * np.abs(a - b).sum()
    # amplitude-level: circuit vs D * strang-without-last-V/2  (D unknown diag -> compare |amp| and phase-insensitive)
    amp_s_nolast = strang(psi0, NST) * np.exp(+1j * 0.5 * tau * HV)  # remove the last V/2
    ratio = pc / np.where(np.abs(amp_s_nolast) > 1e-8, amp_s_nolast, 1)
    print(f"[{lab}] {nmeas} mid-circuit measurements sampled at random, {time.time()-t0:.0f}s", flush=True)
    print(f"   circuit vs Strang(tau):            max|dP| {np.abs(P_c-P_s).max():.2e}  TV {tv(P_c,P_s):.2e}")
    print(f"   circuit amp / (Strang w/o last V/2) amp: modulus range [{np.abs(ratio[np.abs(amp_s_nolast)>1e-6]).min():.12f}, {np.abs(ratio[np.abs(amp_s_nolast)>1e-6]).max():.12f}] (diagonal phase only if 1)")
    print(f"   circuit vs exact:                  TV {tv(P_c,P_e):.3e}   P(all below barrier) circuit {P_c[below].sum():.6f} exact {P_e[below].sum():.6f}")
    print(f"   first order (K V)^n vs exact:      TV {tv(P_f,P_e):.3e}   P(below) {P_f[below].sum():.6f}")
    print(f"   Strang tau/2 vs exact:             TV {tv(P_s2,P_e):.3e}   Strang tau/4: {tv(P_s4,P_e):.3e}  (ratios {tv(P_c,P_e)/tv(P_s2,P_e):.2f}, {tv(P_s2,P_e)/tv(P_s4,P_e):.2f})")
    print(f"   state fidelity vs exact: circuit-with-last-V/2 {abs(np.vdot(pe, strang(psi0,NST)))**2:.6f}, first order {abs(np.vdot(pe, first_order(psi0,NST)))**2:.6f}", flush=True)
