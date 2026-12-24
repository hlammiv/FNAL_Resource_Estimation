"""Checks of circuit_li6.py.
1. fourier3 as a matrix.  2. The 3^3 start state, all 2^24 amplitudes of the four entangled registers.
3. The potential layer on basis states (phases, workspace returned), control on and off.
4. The complete circuit on 3^1 (16 qubits, statevector), all nine proton pairs, Re and Im, against engine.py."""
import json
import numpy as np
from circuit_li6 import *
from engine import *
from engine import T as THOP
from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator, Statevector
from dataclasses import replace
out = {}
qc = QuantumCircuit(2); fourier3(b.Emitter(qc), 0, 1)
U = Operator(qc).data[:3, :3]
F = np.exp(2j * np.pi * np.outer(range(3), range(3)) / 3) / np.sqrt(3)
out["fourier3_error"] = float(np.abs(U - F).max())

inst = b.Instance(n_particles=6)
qc = b.new_circuit(inst, False); em = b.Emitter(qc); emit_start(em, inst)
# keep nucleons 0,1,3,4 (24 qubits); 2 and 5 are product states checked by the 4He suite
remap = {q: i for i, q in enumerate(q for f in (0, 1, 3, 4) for q in inst.particle_bits(f))}
sub = QuantumCircuit(24)
for ci in qc.data:
    qs = [qc.find_bit(q).index for q in ci.qubits]
    if all(q in remap for q in qs):
        sub.append(ci.operation, [remap[q] for q in qs])
    else:
        assert not any(q in remap for q in qs)
@nb.njit(parallel=True)
def g1(v, q, a, b_, c, d):
    m = 1 << q
    for i in nb.prange(len(v) >> 1):
        j = ((i >> q) << (q + 1)) | (i & (m - 1))
        x, y = v[j], v[j | m]
        v[j], v[j | m] = a * x + b_ * y, c * x + d * y
@nb.njit(parallel=True)
def gcx(v, c, t):
    for i in nb.prange(len(v)):
        if (i >> c) & 1 and not (i >> t) & 1:
            j = i | (1 << t)
            v[i], v[j] = v[j], v[i]
def simulate(qc):
    v = np.zeros(2 ** qc.num_qubits, complex); v[0] = np.exp(1j * qc.global_phase)
    for ci in qc.data:
        q = [qc.find_bit(z).index for z in ci.qubits]
        if ci.operation.name == "cx": gcx(v, *q)
        else: g1(v, q[0], *(complex(z) for z in ci.operation.to_matrix().ravel()))
    return v
chk = QuantumCircuit(5); em5 = b.Emitter(chk); b.prepare3(em5, 0, 1); ch(em5, 1, 3); fourier3(em5, 2, 3); chk.cx(3, 4)
out["own_simulator_error_against_qiskit"] = float(np.abs(simulate(chk) - Statevector(chk).data).max())
v = simulate(sub)
xyz = np.array([[(s // 3 ** k) % 3 for k in range(3)] for s in range(27)])
code = np.array([sum(int(c) << (2 * k) for k, c in enumerate(r)) for r in xyz])
ks = [s * np.eye(3, dtype=int)[a] for a in range(3) for s in (1, -1)]
def slater(k): return (np.exp(2j * np.pi * (xyz @ k) / 3)[None, :] - np.exp(2j * np.pi * (xyz @ k) / 3)[:, None]) / (27 * np.sqrt(2))
ref = sum(np.einsum("ab,cd->abcd", slater(k), slater(-k)) for k in ks) / np.sqrt(6)
ix = code[:, None, None, None] + 64 * code[None, :, None, None] + 4096 * code[None, None, :, None] + 64 ** 3 * code[None, None, None, :]
got = v[ix]
ov = np.vdot(ref, got)
out["start_state"] = dict(norm_reference=float(np.linalg.norm(ref)), weight_outside_legal=float(1 - np.linalg.norm(got) ** 2), max_error=float(np.abs(got * np.exp(-1j * np.angle(ov)) - ref).max()), overlap=float(abs(ov)),
                          counts=cnt.walk(qc))
print(out, flush=True)
del v, got, ref

def basis_run(qc, bits, phase=0.0):
    x = list(bits); ph = qc.global_phase + phase
    for ci in qc.data:
        q = [qc.find_bit(z).index for z in ci.qubits]; n = ci.operation.name
        if n == "x": x[q[0]] ^= 1
        elif n == "cx": x[q[1]] ^= x[q[0]]
        elif n == "ccx": x[q[2]] ^= x[q[0]] & x[q[1]]
        elif n == "rz": ph += (x[q[0]] - .5) * float(ci.operation.params[0])
        else: raise ValueError(n)
    return x, ph
rng = np.random.default_rng(0); worst = 0; n = 0
for ctl in (False, True):
    qc = b.new_circuit(inst, False); em = b.Emitter(qc)
    potential(em, inst, .004, inst.anc if ctl else None)
    for trial in range(400):
        pool = rng.choice(27, size=rng.integers(2, 8), replace=False)
        while True:
            pos = rng.choice(pool, 6)
            if pos[0] != pos[1] and pos[3] != pos[4]: break
        occn = np.bincount(pos, minlength=27)
        V = C0 * (occn * (occn - 1) / 2).sum() + D0 * (occn * (occn - 1) * (occn - 2) / 6).sum()
        bits = [int(code[p] >> k & 1) for p in pos for k in range(6)] + [0] * inst.n_work
        for a in ((0, 1) if ctl else (0,)):
            x, ph = basis_run(qc, bits + [a])
            assert x == bits + [a]
            want = -V * .004 * (a if ctl else 1)
            worst = max(worst, abs(np.exp(1j * ph) - np.exp(1j * want))); n += 1
out["potential_layer"] = dict(configurations=n, max_phase_error=float(worst), pairs=len(PAIRS), triples=len(TRIPLES), counts_controlled=cnt.walk(qc))
print(out["potential_layer"], flush=True)

# complete circuit on 3^1
P, S = Sector(LI6, (0,), dim=1), Sector(LI6, (1,), dim=1)
e, w = np.linalg.eigh(P.K.toarray() + np.diag(P.V)); E0 = float(e[0])
layers = [(.003, .002, .011), (.006, .005, .007)]
s = start_state(P)
for a2, a3, dk in layers:
    s = P.expK(np.exp(-1j * (a2 * C0 * P.f2 + a3 * D0 * P.f3)) * s, dk)
g = current(P, S, s); tau, N = .03, 3; dt = tau / N
z = S.expK(g, dt / 2)
for j in range(N):
    z = S.expK(np.exp(-1j * dt * S.V) * z, dt if j < N - 1 else dt / 2)
want = np.vdot(g, z) * np.exp(1j * E0 * tau)
base = b.Instance(dim=1, n_particles=6, tau=tau, steps=N, E0=E0)
got = 0
for pair in itertools.product(PROTONS, repeat=2):
    for comp in ("re", "im"):
        bt = build_li6(replace(base, current_pair=pair, component=comp), layers, measure=False)
        p = np.abs(Statevector(bt.circuit).data) ** 2
        got += (p[: len(p) // 2].sum() - p[len(p) // 2:].sum()) * (1 if comp == "re" else 1j) / 9
out["complete_circuit_3^1"] = dict(qubits=base.n_qubits, circuit=[got.real, got.imag], engine=[want.real, want.imag], error=float(abs(got - want)), circuits_run=18)
print(out["complete_circuit_3^1"])
json.dump(out, open(HERE + "/circuit_checks.json", "w"), indent=1)
