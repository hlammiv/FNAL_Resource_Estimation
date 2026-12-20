"""Blocks, templates, lattice geometry, full-scale diagonal phase and per-site kinetic checks."""
import sys, pickle
import os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
# templates.pkl is written by check_struct.py (not in the repository); REVIEW2_TEMPLATES overrides its path
TEMPLATES = os.environ.get("REVIEW2_TEMPLATES", "templates.pkl")
from physics import *
from scipy.linalg import expm

rng = np.random.default_rng(1)
out = {}
for inst, (dims, n_q, steps) in INST.items():
    print("=" * 20, inst)
    V = int(np.prod(dims))
    n_data = V * n_q
    d = my_digitization(dims, n_q)
    # compare my digitization with build.digitization (stated)
    sys.path.insert(0, D)
    import build
    bd = build.digitization(build.BENCHMARKS[inst])
    print(f"my dphi {d['dphi']:.12g} build {bd.dphi:.12g}; dpi {d['dpi']:.12g} vs {bd.dpi:.12g}; phic {d['phic']:.6g} vs {bd.phi_c:.6g}; "
          f"tau {d['tau']} vs {bd.tau}; grid {np.round(d['grid'],4)}")
    tmpl = {}
    for first in (False, True):
        ops, nq = load(inst, first)
        blocks, first_h = segment(ops, n_q, n_data)
        kinds = collections.Counter(k[0] for k, _ in blocks)
        order = [k[0] for k, _ in blocks]
        # order: all onsite, then all links, then all kinetic
        ok_order = order == ["onsite"] * kinds["onsite"] + ["link"] * kinds["link"] + ["kin"] * kinds["kin"]
        pairs = collections.Counter(k[1] for k, _ in blocks if k[0] == "link")
        expected = torus_pairs(dims)
        print(f"first_step={first}: blocks {dict(kinds)}, order ok {ok_order}, onsite sites {sorted(k[1] for k,_ in blocks if k[0]=='onsite')==list(range(V))}, "
              f"kin sites {sorted(k[1] for k,_ in blocks if k[0]=='kin')==list(range(V))}")
        print(f"   link pairs == periodic torus NN pairs: {set(pairs)==set(expected)}; multiplicities in circuit {set(pairs.values())}, expected {set(expected.values())}; n={len(pairs)}")
        # templates
        for kind in ("onsite", "link", "kin"):
            cs = collections.Counter()
            ancs_used = []
            for k, bops in blocks:
                if k[0] != kind:
                    continue
                c, ancs = canon(kind, k[1], bops, n_q, n_data)
                cs[c] += 1
                ancs_used.append((k[1], sorted(ancs)))
            print(f"   {kind}: {len(cs)} distinct template(s) over {sum(cs.values())} blocks")
            tmpl[(first, kind)] = list(cs)[0]
            if kind == "kin" and not first:
                al = [a for _, a in ancs_used]
                print(f"   kinetic ancillas per site (first 3 / last 3): {ancs_used[:3]} ... {ancs_used[-3:]}; max anc in use at once: 1 (blocks are sequential in the list)")
        # full-scale diagonal check: phase of the diagonal section on random bitstrings vs -tau*H_V
        diag = ops[:first_h]
        names = collections.Counter(o[0] for o in diag)
        assert set(names) <= {"cx", "rz", "t", "tdg", "s", "sdg", "z"}, names
        def circ_phase(bits):
            b = bits.copy()
            ph = np.zeros(bits.shape[0])
            for name, qs, p, cond in diag:
                if name == "cx":
                    b[:, qs[1]] ^= b[:, qs[0]]
                elif name == "rz":
                    ph += np.where(b[:, qs[0]], p / 2, -p / 2)
                else:
                    lam = {"t": PI / 4, "tdg": -PI / 4, "s": PI / 2, "sdg": -PI / 2, "z": PI}[name]
                    ph += np.where(b[:, qs[0]], lam, 0)
            assert (b == bits).all(), "CX ladders do not restore the basis state"
            return ph
        N = 400
        bits = rng.integers(0, 2, size=(N, n_data + (nq - n_data)), dtype=np.int64)
        bits[:, n_data:] = 0
        ph = circ_phase(bits)
        j = np.stack([sum(bits[:, x * n_q + q] << q for q in range(n_q)) for x in range(V)], 1)
        phi = d["grid"][j]
        HV = vpot(phi, d).sum(1) + 0.5 * sum(m * (phi[:, a] - phi[:, b]) ** 2 for (a, b), m in expected.items())
        scale = 0.5 if first else 1.0
        E = -d["tau"] * scale * HV
        if first:
            # first centering layer D = diag(exp(+-i pi (K-1) j / K)) merged in; try both signs
            K = d["K"]
            cands = {s: E + s * PI * (K - 1) / K * j.sum(1) for s in (+1, -1, 0)}
        else:
            cands = {0: E}
        for sgn, Ec in cands.items():
            diff = np.exp(1j * (ph - Ec))
            dev = np.abs(diff / diff[0] - 1).max()
            print(f"   diagonal phase vs -tau*{scale}*H_V (centering sign {sgn}): max |e^(i(dphase)) - const| = {dev:.2e} over {N} random basis states")
        # wrong-variant controls: open boundaries, link factor 2, no half angle
        if not first:
            HV_open = vpot(phi, d).sum(1) + 0.5 * sum(m * (phi[:, a] - phi[:, b]) ** 2 for (a, b), m in expected.items()
                                                      if abs(a - b) not in (dims[1] - 1, (dims[0] - 1) * dims[1]))
            HV_2 = vpot(phi, d).sum(1) + 1.0 * sum(m * (phi[:, a] - phi[:, b]) ** 2 for (a, b), m in expected.items())
            for lab, h2 in (("open bc", HV_open), ("link x2", HV_2), ("+tau sign", -HV)):
                diff = np.exp(1j * (ph + d["tau"] * h2))
                print(f"      control {lab}: dev {np.abs(diff / diff[0] - 1).max():.2e}")
    # kinetic block: simulate the template on n_q + 1 qubits, both measurement branches
    kin = tmpl[(False, "kin")]
    nloc = n_q + 1
    anc = 2 * n_q
    qmap = {i: i for i in range(n_q)}
    qmap[anc] = n_q
    K = d["K"]
    Bs = {}
    for pref in (0, 1):
        U = np.zeros((K, K), complex)
        for col in range(K):
            psi = np.zeros(2 ** nloc, complex); psi[col] = 1
            sim = Sim(nloc, psi, chooser=(lambda p1, pref=pref: pref if (p1 > 1e-9 and 1 - p1 > 1e-9) else int(p1 > 0.5)))
            for op in kin:
                name, qs, p, cond = op
                op2 = (name, tuple(qmap[q] for q in qs), p, cond)
                if name == "measure":
                    sim.c_key = 0
                sim.op(op2)
            assert np.allclose(sim.psi[2 ** n_q:], 0), "ancilla not returned to |0>"
            U[:, col] = sim.psi[:K]
        Bs[pref] = U
    print(f"kinetic block: unitary {np.allclose(Bs[0].conj().T @ Bs[0], np.eye(K))}, branch 0 == branch 1: {np.abs(Bs[0]-Bs[1]).max():.1e}")
    B = Bs[0]
    Kt = expm(-1j * d["tau"] * pi_matrix(d) @ pi_matrix(d) / 2)
    jj = np.arange(K)
    for sgn in (+1, -1):
        Dm = np.diag(np.exp(sgn * 1j * PI * (K - 1) / K * jj))
        M = Dm.conj().T @ B @ Dm   # D^dag B D, D applied first
        ph = M[0, 0] / Kt[0, 0]
        print(f"   D^dag B D vs exp(-i tau Pi^2/2), centering sign {sgn}: max dev {np.abs(M - ph * Kt).max():.2e} (|global phase|={abs(ph):.6f})")
    # uncentered (no D) control
    ph = B[0, 0] / Kt[0, 0]
    print(f"   control, B alone vs target: {np.abs(B - ph * Kt).max():.2e}")
    out[inst] = dict(tmpl=tmpl, d=d)
pickle.dump(out, open(TEMPLATES, "wb"))
