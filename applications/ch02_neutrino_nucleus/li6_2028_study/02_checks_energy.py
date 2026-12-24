"""Independent checks of the 6Li energy.
a. All cubic representations at P = 0 and at the three other momentum classes: structured H (351 x 27 x 351 array), no point group.
b. First-quantized 27^5 array (all six nucleons labelled, no Fock basis), kinetic term by FFT: residual of the lifted
   eigenvector, its antisymmetry, and a Lanczos run of its own from a random antisymmetric vector.
c. Second-quantized Jordan-Wigner matrices on 3^1 (dense, all momenta) and 3^2 (sparse) against engine.py.
d. Spin and isospin of the ground state: S = 1, T = 0.
"""
import json, os, time, itertools, sys
from engine import *
import scipy.fft as sfft
from scipy.sparse.linalg import eigsh, LinearOperator
from scipy.sparse import coo_matrix, diags
HERE = os.path.dirname(os.path.abspath(__file__))
fn = HERE + "/checks_energy.json"
out = json.load(open(fn)) if os.path.exists(fn) else {}
def save(k, v):
    out[k] = v
    print(k, v, flush=True)
    json.dump(out, open(fn, "w"), indent=1)
what = sys.argv[1:] or ["a", "b", "c"]
G = np.load(HERE + "/li6_ground.npz")
E0, psi = float(G["E"]), G["psi"]

if "c" in what:
    def jw(occ, dim):
        M = 3 ** dim
        lists = [list(itertools.combinations(range(M), n)) for n in occ]
        basis = [sum((1 << (f * M + s)) for f, c in enumerate(b) for s in c) for b in itertools.product(*lists)]
        ix = {b: i for i, b in enumerate(basis)}
        xyz = [[(s // 3 ** k) % 3 for k in range(dim)] for s in range(M)]
        nbr = [[r for r in range(M) if sum(a != b for a, b in zip(xyz[r], xyz[s])) == 1] for s in range(M)]
        ro, co, va = [], [], []
        for b, i in ix.items():
            occs = [[(b >> (f * M + s)) & 1 for s in range(M)] for f in range(4)]
            ns = [sum(o[s] for o in occs) for s in range(M)]
            ro.append(i); co.append(i)
            va.append(2 * dim * T * sum(occ) + sum(C0 * n * (n - 1) / 2 + D0 * n * (n - 1) * (n - 2) / 6 for n in ns))
            for f in range(4):
                for s in range(M):
                    if occs[f][s]:
                        for r in nbr[s]:
                            if not occs[f][r]:
                                m1 = b ^ (1 << (f * M + s))
                                sg = (-1) ** (bin(b & ((1 << (f * M + s)) - 1)).count("1") + bin(m1 & ((1 << (f * M + r)) - 1)).count("1"))
                                ro.append(ix[m1 | (1 << (f * M + r))]); co.append(i); va.append(-T * sg)
        return coo_matrix((va, (ro, co)), shape=(len(basis),) * 2).tocsr()
    H = jw(LI6, 1).toarray()
    a = np.linalg.eigvalsh(H)
    b = np.sort(np.concatenate([np.linalg.eigvalsh(s.K.toarray() + np.diag(s.V)) for s in (Sector(LI6, (q,), "none", 1) for q in range(3))]))
    save("c_dense_3^1_all_eigenvalues", dict(dim=len(a), max_difference=float(np.abs(a - b).max()), E0=float(a[0])))
    H = jw(LI6, 2)
    a = np.sort(eigsh(H, k=6, which="SA", tol=1e-10)[0])
    b = []
    for q in itertools.product(range(3), repeat=2):
        b += Sector(LI6, q, "none", 2).lanczos(4)[0].tolist()
    # Lanczos does not resolve multiplicities, so distinct levels are compared
    ds = lambda z: np.array(sorted(set(np.round(z, 7))))[:3]
    save("c_jw_3^2_lowest_distinct", dict(dim=H.shape[0], jw=ds(a).tolist(), engine=ds(b).tolist(), max_difference=float(np.abs(ds(a) - ds(b)).max())))

if "b" in what:
    P = Sector(LI6, build=False)
    M = 27
    full = P.to_full(psi).reshape(351, 27, 351)
    i, j = P.pairs.T
    f = np.zeros((M,) * 5)
    ii, bb, kk = np.ix_(np.arange(351), np.arange(27), np.arange(351))
    for s1, a1, b1 in ((1, i, j), (-1, j, i)):
        for s2, a2, b2 in ((1, i, j), (-1, j, i)):
            f[a1[ii], b1[ii], bb, a2[kk], b2[kk]] = s1 * s2 * full / 2
    # V from labelled positions, K from FFT over the 15 relative coordinates
    x = [np.arange(M).reshape([M if a == k else 1 for a in range(5)]) for k in range(5)] + [np.zeros((1,) * 5, int)]
    V = np.zeros((M,) * 5)
    for a, b in itertools.combinations(range(6), 2):
        V += C0 * (x[a] == x[b])
    for a, b, c in itertools.combinations(range(6), 3):
        V += D0 * ((x[a] == x[b]) & (x[b] == x[c]))
    pm = [[(m // 3 ** k) % 3 for m in range(M)] for k in range(3)]
    K = np.full((M,) * 5, 36 * T)
    for k in range(3):
        p = [np.array(pm[k]).reshape([M if a == n else 1 for a in range(5)]) for n in range(5)]
        for q in p:
            K -= 2 * T * np.cos(2 * np.pi * q / 3)
        K -= 2 * T * np.cos(2 * np.pi * sum(p) / 3)
    sh = (3,) * 15
    kr = K.reshape(sh)[..., :2]
    def ap(v):
        h = sfft.rfftn(v.reshape(sh), norm="ortho", workers=2)
        h *= kr
        return sfft.irfftn(h, s=sh, norm="ortho", workers=2).reshape((M,) * 5) + V * v
    save("b_lift_norm", float(np.linalg.norm(f)))
    h = ap(f)
    save("b_fft_energy_of_lifted_state", float(np.vdot(f, h)))
    save("b_fft_residual", float(np.linalg.norm(h - E0 * f)))
    del h, full
    rng = np.random.default_rng(5)
    v = rng.normal(size=(M,) * 5)
    v = v - v.transpose(1, 0, 2, 3, 4)
    v = v - v.transpose(0, 1, 2, 4, 3)
    v /= np.linalg.norm(v)
    al, be, u, hist, t0 = [], [], np.zeros_like(v), [], time.time()
    for it in range(110):
        w = ap(v)
        a = float(np.vdot(v, w))
        w -= a * v
        if be: w -= be[-1] * u
        w = (w - w.transpose(1, 0, 2, 3, 4)) / 2      # roundoff would otherwise grow towards the bosonic ground state
        w = (w - w.transpose(0, 1, 2, 4, 3)) / 2
        al.append(a)
        b = float(np.linalg.norm(w))
        be.append(b)
        u, v = v, w / b
        if it % 10 == 9:
            from scipy.linalg import eigh_tridiagonal
            hist.append(float(eigh_tridiagonal(al, be[:-1], select="i", select_range=(0, 0))[0][0]))
            print(it, hist[-1], round(time.time() - t0), flush=True)
            if len(hist) > 1 and abs(hist[-1] - hist[-2]) < 1e-9: break
    anti = max(float(np.abs(v + v.transpose(1, 0, 2, 3, 4)).max()), float(np.abs(v + v.transpose(0, 1, 2, 4, 3)).max())) / float(np.abs(v).max())
    save("b_fft_lanczos_energy", dict(E=hist[-1], minus_engine=hist[-1] - E0, iterations=len(al), history=hist, relative_symmetric_admixture_of_last_vector=anti))
    del f, V, K, u, v, w

if "a" in what:
    P = Sector(LI6, build=False, group="none")
    f2, f3 = P.features(np.arange(P.N))
    V = (C0 * f2 + D0 * f3).reshape(351, 27, 351)
    del f2, f3
    nb1 = np.zeros((27, 27))
    for s in range(27):
        for r in range(27):
            nb1[s, r] = -T * (np.count_nonzero(P.xyz[s] != P.xyz[r]) == 1)
    k2 = np.zeros((351, 351))
    for n, (a, b) in enumerate(P.pairs):
        for r in range(27):
            for q, s0, o in ((a, 1, b), (b, 1, a)):
                if nb1[r, q] and r != o:
                    new = (r, b) if q == a else (a, r)
                    k2[P.pid[new], n] += nb1[r, q] * P.psg[new]
    k2 = csr_matrix(k2)
    for Q in ((0, 0, 0), (1, 0, 0), (1, 1, 0), (1, 1, 1)):
        q = np.array(Q); real = not q.any(); dt = float if real else complex
        moves = []
        for ax in range(3):
            for e in (1, 2):
                st = np.zeros(3, int); st[ax] = e
                idx, sg = P._image(P.site(P.xyz - st))
                ph = np.exp(2j * np.pi * (q @ st) / 3)
                moves.append((idx, sg, 1.0 if real else ph))
        def mv(x):
            v = x.reshape(351, 27, 351)
            y = (k2 @ v.reshape(351, -1)).reshape(v.shape)
            y += (k2 @ v.reshape(-1, 351).T).T.reshape(v.shape)
            y += np.einsum("ab,xbz->xaz", nb1, v, optimize=True)
            y += (V + 36 * T) * v
            y = y.ravel()
            for idx, sg, ph in moves:
                y += (-T * ph) * (sg * x.ravel()[idx])
            return y
        t0 = time.time()
        rng = np.random.default_rng(3)
        e, w = eigsh(LinearOperator((P.N,) * 2, matvec=mv, dtype=dt), k=2, which="SA", tol=1e-9, v0=rng.normal(size=P.N).astype(dt), ncv=14)
        o = np.argsort(e); e = e[o]; w = w[:, o]
        r = dict(E=e.tolist(), residual=[float(np.linalg.norm(mv(w[:, j]) - e[j] * w[:, j])) for j in range(2)], seconds=time.time() - t0)
        if real:
            r["overlap2_with_cubic_invariant_state"] = float(abs(w[:, 0] @ Sector(LI6, build=False).to_full(psi)) ** 2)
        save("a_all_representations_P%d%d%d" % Q, r)

if "d" in what:
    # spin and isospin.  S = 1 and T = 0 at S_z = 1, T_z = 0 hold when S+ and T+ annihilate the state.  Each of the
    # four one-body moves lands in a different species sector, so each antisymmetrized amplitude must vanish alone.
    P = Sector(LI6, build=False)
    full = P.to_full(psi).reshape(351, 27, 351)
    sg, pi = P.psg.astype(float), P.pid
    f = np.empty((27,) * 5)
    for a in range(27):
        for b_ in range(27):
            f[a, b_] = sg[a, b_] * sg[None] * full[pi[a, b_]][:, pi] / 2
    diff = np.array([[P.site(P.xyz[s] - P.xyz[r]) for r in range(27)] for s in range(27)])     # s - r
    cyc = lambda g, i, j, k: np.linalg.norm(g + np.moveaxis(g, (i, j, k), (j, k, i)) + np.moveaxis(g, (i, j, k), (k, i, j)))
    r = dict(p_down_to_p_up=float(cyc(f, 0, 1, 2)), n_up_to_p_up=float(cyc(f, 0, 1, 3)))
    i = np.ix_(*[np.arange(27)] * 5)
    a1, a2, b1, c1, c2 = i
    zero = diff[0]                                                       # -r
    ex = f[diff[a1, b1], diff[a2, b1], zero[b1], diff[c1, b1], diff[c2, b1]]        # p down and n down exchanged
    r["n_down_to_p_down"] = float(np.linalg.norm(f - ex))
    e1 = f[diff[a1, c1], diff[a2, c1], diff[b1, c1], diff[c2, c1], zero[c1]]        # cyclic images of (c1, c2, n down)
    e2 = f[diff[a1, c2], diff[a2, c2], diff[b1, c2], zero[c2], diff[c1, c2]]
    r["n_down_to_n_up"] = float(np.linalg.norm(f + e1 + e2))
    save("d_norm_after_raising_operators", r)
