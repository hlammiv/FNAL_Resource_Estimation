"""Gate-level Hadamard test for six nucleons (2 p up, 1 p down, 2 n up, 1 n down) on 3^dim.

Reuses the emitter and the kinetic, contact and current blocks of circuits/ch02_four_nucleon/build.py unchanged.  New here:
  - the antisymmetric start state (emit_start),
  - the contact list: 13 pairs and 12 triples of different species.  Equal-species contacts vanish on the antisymmetric
    state and are left out.
Nucleon order: 0,1 = p up, 2 = p down, 3,4 = n up, 5 = n down.
"""
import itertools, math, os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path[:0] = [REPO, os.path.join(REPO, "circuits", "ch02_four_nucleon")]
import build as b                                                    # noqa: E402
import count as cnt                                                  # noqa: E402

SPECIES = (0, 0, 1, 2, 2, 3)
PROTONS = (0, 1, 2)
PAIRS = [p for p in itertools.combinations(range(6), 2) if len({SPECIES[i] for i in p}) == 2]
TRIPLES = [t for t in itertools.combinations(range(6), 3) if len({SPECIES[i] for i in t}) == 3]


def ch(em, c, t):
    """controlled Hadamard, two T gates."""
    em.ry_pi4(t, +1); em.cx(c, t); em.ry_pi4(t, -1)


def fourier3(em, lo, hi):
    """|p> -> 3^(-1/2) sum_x exp(2 pi i p x/3) |x> on the legal states of one coordinate.  2 rz, 4 T.
    The pair (|1>, |2>) is rotated to even/odd, the even part mixes with |0> by a reflection, the odd part gets i."""
    th = 2 * math.acos(1 / math.sqrt(3)) / 2                         # reflection with cos = 1/sqrt 3
    em.cx(lo, hi); ch(em, hi, lo)
    em.ry(-th, hi)
    em.x(lo); em.h(hi); em.cx(lo, hi); em.h(hi); em.x(lo)            # CZ on lo = 0
    em.ry(th, hi)
    em.s(lo)
    ch(em, hi, lo); em.cx(lo, hi)


def emit_start(em, inst):
    """sum_k A|0,k>_(p up) A|0,-k>_(n up) |0>_(p down) |0>_(n down) over the 2 dim lowest momenta k.
    The legal momentum k = +-1 on one axis is a one-hot pattern on the 2 dim coordinate bits (01 = +1, 10 = -1)."""
    d = inst.dim
    bits = [inst.particle_bits(f) for f in range(6)]
    A, A2, B, B2 = bits[0], bits[1], bits[3], bits[4]
    lo = [A[2 * k] for k in range(d)]; hi = [A[2 * k + 1] for k in range(d)]
    with em.block("init/momentum"):
        if d == 1:
            em.x(lo[0])
        elif d == 2:
            em.h(lo[0]); em.x(lo[1]); em.cx(lo[0], lo[1])
        else:
            b.prepare3(em, lo[0], lo[1])
            em.x(lo[2]); em.cx(lo[0], lo[2]); em.cx(lo[1], lo[2])
        for k in range(d):                                           # sign of k
            ch(em, lo[k], hi[k]); em.cx(hi[k], lo[k])
        for k in range(d):                                           # opposite momentum on the n up register
            em.cx(lo[k], B[2 * k + 1]); em.cx(hi[k], B[2 * k])
    with em.block("init/antisymmetrize"):
        for X, Y in ((A, A2), (B, B2)):
            for x, y in zip(X, Y):
                ch(em, x, y); em.cx(y, x); em.h(y); em.x(y); em.h(y)  # (|1,0> - |0,1>)/sqrt 2, H X H = Z
    with em.block("init/fourier"):
        for f in (0, 1, 3, 4):
            for ax in range(d):
                fourier3(em, *inst.coord_bits(f, ax))
        for f in (2, 5):
            for ax in range(d):
                b.prepare3(em, *inst.coord_bits(f, ax))


def potential(em, inst, dt, control=None, angles=None):
    bits = [inst.particle_bits(f) for f in range(6)]
    a2, a3 = angles or (dt, dt)
    for p in PAIRS:
        b.contact(em, [bits[f] for f in p], -inst.C0 * a2, inst.work, control)
    for t in TRIPLES:
        b.contact(em, [bits[f] for f in t], -inst.D0 * a3, inst.work, control)


def build_li6(inst, layers, measure=True):
    """layers: (pair angle, triple angle, kinetic angle) in MeV^-1."""
    qc = b.new_circuit(inst, measure)
    em = b.Emitter(qc)
    anc = inst.anc
    emit_start(em, inst)
    for j, (a2, a3, dk) in enumerate(layers):
        with em.block(f"prep/{j}/potential"):
            potential(em, inst, None, angles=(a2, a3))
        with em.block(f"prep/{j}/kinetic"):
            b.kinetic_layer(em, inst, dk)
    with em.block("test/open"):
        em.h(anc)
    pa, pb = inst.current_pair
    with em.block("current/in"):
        b.current(em, inst, pb, +1, anc)
    dt = inst.tau / inst.steps
    with em.block("evolve/first_half/kinetic"):
        b.kinetic_layer(em, inst, dt / 2, anc)
    for j in range(inst.steps):
        with em.block(f"evolve/{j}/potential"):
            potential(em, inst, dt, anc)
        with em.block(f"evolve/{j}/kinetic"):
            b.kinetic_layer(em, inst, dt if j < inst.steps - 1 else dt / 2, anc)
    with em.block("current/out"):
        b.current(em, inst, pa, -1, anc)
    with em.block("energy_phase"):
        em.phase((inst.E0 - inst.hop_constant) * inst.tau, anc)
    with em.block("test/close"):
        if inst.component == "im":
            em.sdg(anc)
        em.h(anc)
        if measure:
            qc.measure(anc, 0)
    return b.Built(qc, em.blocks, inst)
