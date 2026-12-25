"""Tests of the built circuits. Run: python3 -m pytest -q test_c12_circuit.py   (about 80 s, 0.2 GB)
C12_SLOW=1 adds the 18-qubit state-vector tests (two nucleons in three dimensions, three nucleons in two) and all translations."""
import itertools
import json
import math
import os
import sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np                                                     # noqa: E402
import pytest                                                          # noqa: E402
import potential as pot                                                # noqa: E402
import prep as pr                                                      # noqa: E402
from circ import Circ, lf, counts, run_classical                       # noqa: E402
from hand_layer import hand_layer                                      # noqa: E402
from kinetic import append, kinetic_layer, momentum_phase, qft8        # noqa: E402
from statevector import State                                          # noqa: E402

A, P = 12, dict(pot.PARAMS)
SLOW = os.environ.get("C12_SLOW") == "1"
OTHER = dict(s=0.217, s3=0.451, c2=-28.7, c3=33.3, dt=0.0071)
TARGET = dict(s=0.3, s3=0.44, c2=-35.56, c3=19.35, dt=0.003)             # c12_target_study/hamiltonian.json, frozen 2026-12-24
LAYOUTS = {"hand": lambda p: hand_layer(A, p)[0], "one pair": lambda p: pot.counter_layer(A, p, 1), "two pairs": lambda p: pot.counter_layer(A, p, 2),
           "four pairs": lambda p: pot.counter_layer(A, p, 4), "one nucleon": lambda p: pot.stored_layer(A, p, [[i] for i in range(A)]),
           "batches": lambda p: pot.stored_layer(A, p, [[0], [1, 2], [3, 4], [5, 6, 7], [8, 9, 10, 11]]), "all": lambda p: pot.stored_layer(A, p, [list(range(A))])}


@pytest.fixture(scope="module")
def configs():
    r = pot.random_configurations(np.random.default_rng(11), 4000)
    return r, pot.to_bits(r)


@pytest.mark.parametrize("params", [P, TARGET, OTHER], ids=["refit", "target", "other"])
@pytest.mark.parametrize("name", LAYOUTS)
def test_potential_against_site_sum(name, params, configs):
    """Phase, unchanged positions and clean ancillas. run_classical also checks every AND target and every erasure."""
    r, bits = configs; c = LAYOUTS[name](params)
    q, ph = run_classical(c.ops, c.n, bits)
    v = np.array([pot.site_sum(x, params) for x in r])
    assert abs(ph - params['dt'] * v).max() < 1e-12
    assert (q[:9 * A] == bits).all() and not q[9 * A:].any()


def test_configurations_are_dense(configs):
    r, _ = configs
    on = np.array([max(np.unique(x, axis=0, return_counts=True)[1]) for x in r])
    assert (on == 4).sum() > 800 and (on == 1).sum() > 200


@pytest.mark.parametrize("name", LAYOUTS)
def test_counts_do_not_depend_on_the_couplings(name):
    assert counts(LAYOUTS[name](P).ops) == counts(LAYOUTS[name](OTHER).ops) == counts(LAYOUTS[name](TARGET).ops)


def test_sign_control(configs):
    """The control qubit turns the phase phi(r) into +phi or -phi up to a constant per branch."""
    _, bits = configs; c = pot.stored_layer(A, P, [[i] for i in range(A)], control=True); d = pot.stored_layer(A, P, [[i] for i in range(A)])
    ref = run_classical(d.ops, d.n, bits)[1]; n = bits.shape[1]
    for v, sg in ((0, 1), (1, -1)):
        ph = run_classical(c.ops, c.n, np.vstack([bits, np.full((1, n), bool(v))]))[1] - sg * ref
        assert np.ptp(ph) < 1e-12
    assert counts(c.ops) == counts(d.ops)


def test_pair_flags_exhaustive():
    """All 2^18 pairs of sites."""
    n = np.arange(1 << 18); bits = np.array([(n >> k) & 1 for k in range(18)], bool)
    r = np.array([sum(((n >> (3 * a + k)) & 1) << k for k in range(3)) for a in range(6)]); d = (r[3:] - r[:3]) % 8
    l1 = lambda d: np.minimum(d % 8, -d % 8).sum(0)                                                            # noqa: E731
    for heavy in (True, False):
        R, nq = pot.register(2); c = Circ(nq); f = (pot.pair_heavy if heavy else pot.pair_light)(c, R[0], R[1])
        forms = list(f[:2]) + (f[2] if heavy else [])
        assert counts(c.ops)['ands'] == (29 if heavy else 11)
        for i, x in enumerate(forms):
            c.phase(x, float(16 ** (i % 8)))
        ph = run_classical(c.ops, c.n, bits)[1].astype(np.int64)
        want = [l1(d) == 0, l1(d) == 1]
        if heavy:
            want += [l1(d - sg * np.eye(3, dtype=int)[a][:, None]) == 1 for a in range(3) for sg in (1, -1)]
        assert (ph == sum(w.astype(np.int64) * 16 ** i for i, w in enumerate(want))).all()


def exact_step(A, dims, p, t):
    n = 3 * A * dims; b = np.arange(1 << n); r = np.zeros((1 << n, A, 3), int)
    for i in range(A):
        for a in range(dims):
            r[:, i, a] = (b >> (3 * (i * dims + a))) & 7
    key, inv = np.unique((r - r[:, :1]) % 8, axis=0, return_inverse=True)   # V depends on relative positions only
    v = np.array([pot.site_sum(x, p) for x in key])[inv.reshape(-1)]
    x = np.arange(8); F = np.exp(2j * np.pi * np.outer(x, x) / 8) / math.sqrt(8); E = -2 * t * np.cos(2 * np.pi * x / 8)

    def step(psi, sg):
        k = F.conj().T @ np.diag(np.exp(-1j * sg * p['dt'] * E)) @ F; ph = np.exp(-0.5j * sg * p['dt'] * v)
        z = (ph * psi).reshape((8,) * (A * dims))
        for ax in range(A * dims):
            z = np.moveaxis(np.tensordot(k, z, (1, ax)), 0, ax)
        return ph * z.reshape(-1)
    return step


@pytest.mark.parametrize("nuc,dims", [(3, 1), (2, 2)] + ([(4, 1), (2, 3), (3, 2)] if SLOW else []))
@pytest.mark.parametrize("layout", ["counter", "stored"])
def test_state_vector_controlled_step(nuc, dims, layout):
    """One symmetric step, gate by gate, on a random state with the control in |+>: forward in one branch, backward in the other."""
    rng = np.random.default_rng(5); p = dict(P, dt=0.02); h = dict(p, dt=0.01); t = 10.5794; n = 3 * nuc * dims
    V = pot.counter_layer(nuc, h, 1, dims, True) if layout == "counter" else pot.stored_layer(nuc, h, [[i] for i in range(nuc)], dims, True)
    K = Circ(n + 1); kinetic_layer(K, [[3 * i + k for k in range(3)] for i in range(nuc * dims)], t * p['dt'], lf(n), 3)
    c = Circ(n + 1); [append(c, x) for x in (V, K, V)]
    if c.n > 62:
        pytest.skip(f"{c.n} qubits, the simulator labels at most 62")
    psi = rng.normal(size=1 << n) + 1j * rng.normal(size=1 << n); psi /= np.linalg.norm(psi)
    s = State(c.n, np.concatenate([psi, psi]) / math.sqrt(2), rng).run(c.ops); v = s.dense(n + 1); step = exact_step(nuc, dims, p, t)
    for out, sg in ((v[:1 << n], 1), (v[1 << n:], -1)):
        assert abs(abs(np.vdot(step(psi, sg), out)) * math.sqrt(2) - 1) < 1e-10
    k = counts(c.ops); assert s.t == 4 * k['ands'] + k['t'] and s.meas == k['ands']


def test_fourier_transform():
    F = np.exp(2j * np.pi * np.outer(np.arange(8), np.arange(8)) / 8) / math.sqrt(8); rev = [int(f"{k:03b}"[::-1], 2) for k in range(8)]
    for x in range(8):
        c = Circ(3); qft8(c, [0, 1, 2]); s = State(c.n, np.eye(8)[x], np.random.default_rng(x)).run(c.ops)
        assert abs(s.dense(3)[rev] - F[:, x]).max() < 1e-12 and s.t == 11


@pytest.mark.parametrize("group", [None, 36])
def test_momentum_phase_36_coordinates(group):
    rng = np.random.default_rng(2); b = rng.integers(0, 2, (108, 3000)).astype(bool); c = Circ(108)
    momentum_phase(c, [[3 * i + k for k in range(3)] for i in range(36)], 0.0317, 0, group)
    q, ph = run_classical(c.ops, c.n, b); mom = (b[2::3].astype(int) + 2 * b[1::3] + 4 * b[0::3].astype(int))
    want = -2 * 0.0317 * np.cos(2 * np.pi * mom / 8).sum(0)
    assert np.ptp(ph - want) < 1e-12 and not q[108:].any()


def gradient(b):
    return np.exp(-2j * np.pi * np.arange(2 ** b) / 2 ** b) / 2 ** (b / 2)


@pytest.mark.parametrize("cap", [0, 8, 10 ** 9])
def test_loader(cap):
    rng = np.random.default_rng(1); o = rng.normal(size=16); o /= np.linalg.norm(o); b = 5; c = Circ(4 + b)
    pr.loader(c, [3, 2, 1, 0], pr.angle_tables(o, b), list(range(4, 4 + b)), math.atan2(*np.linalg.norm(o.reshape(2, -1), axis=1)[::-1]), cap)
    v = State(c.n, np.outer(gradient(b), np.eye(16)[0]).reshape(-1), rng).run(c.ops).dense(4 + b)
    assert abs(abs(np.vdot(np.outer(gradient(b), pr.loaded_state(o, b)), v)) - 1) < 1e-10


def orbitals():
    return np.load(os.path.join(HERE, "..", "c12_refit_study", "reference_orbitals_A12.npy")).reshape(3, -1)


def test_lookup_real_tables():
    """Every address of every table of the three orbitals, with the splits used in the counts and serially."""
    for o in orbitals():
        for k, tab in enumerate(pr.angle_tables(o, 12)):
            if k == 0:
                continue
            a = np.arange(2 ** k); bits = np.array([(a >> (k - 1 - i)) & 1 for i in range(k)], bool); addr = [lf(i) for i in range(k)]
            c = Circ(k); lo = min((pr.split_cost(k, 12, l), l) for l in range(k + 1))[1]; w = pr.lookup(c, addr, tab, 12, lo)
            d = Circ(k); out = [d.alloc() for _ in range(12)]; pr.serial_lookup(d, addr, tab, out)
            for e, f in ((c, w), (d, [lf(q) for q in out])):
                for i, x in enumerate(f):
                    e.phase(x, float(2 ** i))
                fixed = sum(2 ** i for i, x in enumerate(f) if x == 1)     # phase() skips bits that are constant
                assert (run_classical(e.ops, e.n, bits)[1].astype(int) + fixed == tab).all()


def test_loaded_orbitals_are_accurate():
    o = orbitals(); L = np.array([pr.loaded_state(x, 12) for x in o])
    assert np.linalg.det(L @ o.T) ** 2 > 0.99999 and abs(L @ L.T - np.eye(3)).max() < 1e-3


def test_slater_three():
    """Three nucleons on three qubits each, 5-bit angles. The overlap is limited by the rounding of the angles, which spoils orthogonality."""
    rng = np.random.default_rng(0); o = np.linalg.qr(rng.normal(size=(8, 3)))[0].T; b = 5; c, *_ = pr.species(o, b, k=3)
    start = np.outer(gradient(b), np.eye(1 << 11)[0]).reshape(-1); s = State(c.n, start, rng).run(c.ops); v = s.dense(11 + b)
    L = [pr.loaded_state(x, b) for x in o]; d = np.zeros((8, 8, 8))
    for q in itertools.permutations(range(3)):
        d += np.linalg.det(np.eye(3)[list(q)]) * np.einsum('i,j,k->kji', *[L[i] for i in q]) / math.sqrt(6)
    full = np.outer(gradient(b), np.kron(np.eye(4)[0], d.reshape(-1))).reshape(-1)
    leak = max(abs(L[i] @ L[j]) for i in range(3) for j in range(i))
    assert abs(np.vdot(full, v)) > 1 - 6 * leak ** 2 and leak < 0.05


def group_elements(use):
    g = [(q, np.array(s)) for q in itertools.permutations(range(3)) for s in itertools.product((1, -1), repeat=3)] if 'C' in use else [((0, 1, 2), 1)]
    t = list(itertools.product(range(8), repeat=3)) if 'T' in use else [(0, 0, 0)]
    return [(q, s, np.array(x)) for q, s in g for x in t]


@pytest.mark.parametrize("use", ["C"] + (["T"] if SLOW else []))
def test_reflection_state_vector(use):
    """(1 - 2 P) psi against the explicit group average, two nucleons, cubic group and translations separately."""
    idx = lambda r: sum(int(v) << (3 * i) for i, v in enumerate(np.asarray(r).reshape(-1)))                    # noqa: E731
    c = pr.symmetric_reflection(2, use); psi = np.zeros(1 << 18, complex); want = psi.copy(); els = group_elements(use)
    for r, a in ((np.array([[1, 2, 3], [4, 4, 0]]), .6), (np.array([[0, 0, 0], [1, 0, 0]]), .48j), (np.array([[2, 1, 3], [4, 4, 0]]), -.64)):
        psi[idx(r)] += a; want[idx(r)] += a
        for q, s, t in els:
            want[idx((r[:, q] * s + t) % 8)] -= 2 * a / len(els)
    v = State(c.n, psi, np.random.default_rng(3)).run(c.ops).dense(18)
    assert abs(np.vdot(want, v) - 1) < 1e-10


def test_group_action_twelve_nucleons():
    """Every control value gives a different element of the 24,576-element group, the same one for all nucleons."""
    q = list(range(108, 123)); c = Circ(123); coords = [[[9 * i + 3 * a + k for k in range(3)] for a in range(3)] for i in range(12)]
    pr.group_action(c, coords, dict(T=[q[0:3], q[3:6], q[6:9]], N=q[9:12], s=q[12], q=q[13:15]))
    r = np.random.default_rng(8).integers(0, 8, (1, 12, 3)); r[0, :2] = [[0, 0, 0], [1, 2, 3]]
    u = np.array([x for x in range(1 << 15) if x >> 13 != 3]); n = len(u)
    b = np.vstack([np.repeat(pot.to_bits(r), n, 1), np.array([(u >> k) & 1 for k in range(15)], bool)])
    out = run_classical(c.ops, c.n, b)[0][:108]; got = sum(out[k::3].astype(int) << k for k in range(3)).T
    want = {tuple(((r[0][:, p] * s + t) % 8).reshape(-1)) for p, s, t in group_elements("TC")}
    assert len(want) == 24576 and {tuple(x) for x in got} == want


def test_hand_table_reproduced():
    a = json.load(open(os.path.join(HERE, "c12_circuit_counts.json")))["hand_table"]
    b = json.load(open(os.path.join(HERE, "..", "c12_refit_study", "c12_refit_counts.json")))["rows"]
    for x, y in (("central", "central"), ("unfavorable ends", "unfavorable ends"), ("gap 1.1 MeV", "central, gap 1.1 MeV")):
        assert abs(a[x]["T_shot"] / b[y]["T_per_shot"] - 1) < 1e-3 and abs(a[x]["campaign_yr"] / b[y]["campaign_yr"] - 1) < 1e-3


def test_a_broken_circuit_fails(configs):
    r, bits = configs; c = pot.stored_layer(A, P, [[i] for i in range(A)]); i = next(i for i, o in enumerate(c.ops) if o[0] == 'P')
    c.ops[i] = ('P', c.ops[i][1] ^ 1, c.ops[i][2]); v = np.array([pot.site_sum(x, P) for x in r[:200]])
    assert abs(run_classical(c.ops, c.n, bits[:, :200])[1] - P['dt'] * v).max() > 1e-6


def test_rounds_follow_the_reference_weight():
    """The amplification rounds come from the weight in the inputs: 56 for the refit study, 84 for the target study."""
    import c12_circuit_counts as cc
    refit = json.load(open(os.path.join(HERE, "..", "c12_refit_study", "c12_refit_inputs.json")))["w"]
    target = json.load(open(os.path.join(HERE, "..", "c12_target_study", "c12_target_inputs.json")))["w"]
    assert cc.W == refit and pr.rounds(refit)[0] == 56 and pr.rounds(target)[0] == 84
    d = json.load(open(os.path.join(HERE, "c12_circuit_counts_target.json")))
    assert all(i["amplification"]["rounds"] == 84 for i in d["points"].values())
    worst = d["table"]["best"]["step 0.001, unfavorable overlap and gap"]
    assert worst["LQ"] == 600 and worst["campaign_yr"] < 5 < d["hand_table"]["step 0.001, unfavorable overlap and gap"]["campaign_yr"]
