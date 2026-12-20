"""Independent Hamiltonian, digitization and block extraction for the ch08 scalar-bubble circuits."""
import sys, json, math, collections
import numpy as np
import os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from qparse import *

D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "")   # circuits/ch08_scalar_bubble/
INST = {"bubble_6x6_nphi16": ((6, 6), 4, 20), "family_8x8_nphi8": ((8, 8), 3, 12)}
A_M, DT_M, ALPHA, LAM = 0.5, 0.1, 0.5, 0.194   # a m_phi, dt m_phi, alpha, lambda/m_phi (stand-ins)


def my_digitization(dims, n_q):
    """Re-derived from the stated rule: phi range holds false->true vacuum + n sigma_phi each side,
    Pi range holds n sigma_pi each side, (K dphi)(K dpi) = 2 pi K."""
    K = 2 ** n_q
    h = A_M
    s = math.sqrt(h * ALPHA / (2 * LAM))
    chi_t = (1.5 + math.sqrt(2.25 - 2 * ALPHA)) / ALPHA
    phi_t = s * chi_t
    # free lattice field in the false vacuum: omega_k^2 = h^2 + sum 4 sin^2(k/2)
    ks = np.meshgrid(*[2 * PI * np.arange(L) / L for L in dims], indexing="ij")
    w = np.sqrt(h * h + sum(4 * np.sin(k / 2) ** 2 for k in ks))
    sphi = math.sqrt(np.mean(1 / (2 * w)))
    spi = math.sqrt(np.mean(w / 2))
    # (phi_t + 2 n sphi) * (2 n spi) = 2 pi K   -> solve for n
    from scipy.optimize import brentq
    n = brentq(lambda n: (phi_t + 2 * n * sphi) * 2 * n * spi - 2 * PI * K, 1e-6, 100)
    dphi = (phi_t + 2 * n * sphi) / K
    phic = phi_t / 2
    grid = phic + dphi * (np.arange(K) - (K - 1) / 2)
    dpi = 2 * PI / (K * dphi)
    return dict(h=h, s=s, phi_t=phi_t, sphi=sphi, spi=spi, n=n, dphi=dphi, dpi=dpi, phic=phic, grid=grid, K=K,
                tau=DT_M / A_M)


def vpot(phi, d):
    chi = phi / d["s"]
    return d["h"] ** 2 * d["s"] ** 2 * (0.5 * chi ** 2 - 0.5 * chi ** 3 + ALPHA / 8 * chi ** 4)


def torus_pairs(dims):
    """nearest-neighbour links of the periodic lattice, with multiplicity (a side of 2 gives each pair twice)."""
    V = int(np.prod(dims))
    idx = np.arange(V).reshape(dims)
    out = collections.Counter()
    for ax in range(len(dims)):
        if dims[ax] == 1:
            continue
        nb = np.roll(idx, -1, axis=ax).ravel()
        for x in range(V):
            out[tuple(sorted((x, int(nb[x]))))] += 1
    return out


def pi_matrix(d):
    K = d["K"]
    c = (K - 1) / 2
    k = np.arange(K)
    F = np.exp(2j * PI * np.outer(k - c, k - c) / K) / math.sqrt(K)  # centered DFT, rows k, cols j
    return F.conj().T @ np.diag(d["dpi"] * (k - c)) @ F


# ---------------- block extraction from a step file ----------------

def site_of(q, n_q, n_data):
    return q // n_q if q < n_data else None


def segment(ops, n_q, n_data):
    """split the gate list into blocks: ('onsite', x), ('link', (x, y)), ('kin', x), in order."""
    first_h = next(i for i, o in enumerate(ops) if o[0] == "h")
    blocks = []
    cur, cur_ops = None, []
    for i, op in enumerate(ops):
        sites = frozenset(site_of(q, n_q, n_data) for q in op[1]) - {None}
        if i < first_h:
            if len(sites) == 1 and cur is not None and cur[0] == "link" and min(sites) in cur[1]:
                key = cur
            else:
                key = ("onsite", min(sites)) if len(sites) == 1 else ("link", tuple(sorted(sites)))
        else:
            assert len(sites) <= 1, (i, op)
            key = ("kin", min(sites)) if sites else cur
        if key != cur:
            if cur is not None:
                blocks.append((cur, cur_ops))
            cur, cur_ops = key, []
        cur_ops.append(op)
    blocks.append((cur, cur_ops))
    return blocks, first_h


def canon(kind, key, ops, n_q, n_data):
    """map to local labels: site qubits 0..n_q-1 (link: x 0..n-1, y n..2n-1), ancilla -> 2n (any), cbit -> 0"""
    if kind == "link":
        x, y = key
        base = {x: 0, y: n_q}
    else:
        base = {key: 0}
    out = []
    ancs = set()
    for name, qs, p, cond in ops:
        lq = []
        for q in qs:
            s = site_of(q, n_q, n_data)
            if s is None:
                lq.append(2 * n_q)
                ancs.add(q)
            else:
                lq.append(base[s] + q % n_q)
        pp = round(p, 12) if name == "rz" else (0 if name == "measure" else p)
        out.append((name, tuple(lq), pp, None if cond is None else 0))
    return tuple(out), ancs


def load(inst, first_step=False):
    dims, n_q, steps = INST[inst]
    head, body, nq, nc = read_qasm(D + f"{inst}_step.qasm")
    if first_step:
        man = json.load(open(D + "manifest.json"))
        e = [e for e in man["files"] if e["unit_file"] == f"{inst}_step.qasm"][0]
        hl = e["full_circuits"]["headline"]
        assert not hl["prologue"] and not hl["epilogue"]
        body = list(body)
        for idx, old, new in hl["first_step_replace"]:
            assert body[idx] == old
            body[idx] = new
    ops = [parse_line(l) for l in body]
    return ops, nq
