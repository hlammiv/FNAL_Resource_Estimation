"""Truth tables of the hop's classical subroutines, built from the group definitions of arXiv:2612.19261.

Each table maps the group register |g> (the paper's bit encoding) to an output register:

  eig      the eigen-class squish U_Eig.Squish (FP Sec. VI, Tab. 8 SU(2), Tab. 9 SU(3)): the class code of the
           spectrum of D(g), as the paper's tables list it (codes not relabeled).
  colour   the color squish U_sq. in the base-angle code (FP Sec. IV.C, Tab. 5). SU(2): the p and q registers
           hold the indicator bits of the base angles of theta_g and beta_g of FP Tab. 16 (App. A). SU(3): the
           Euler angles theta_1..3, phi_2, phi_4, phi_5 of a diagonalizer of g computed here (FP prints no
           per-element SU(3) angles); phi_2 as k mod 72 in 7 bits (base angles 2^j pi/36), phi_4 and phi_5 as
           k/2 mod 36 in 6 bits (2^j pi/18); theta per value (Sigma(216x3) all three, Sigma(36x3) and
           Sigma(72x3) theta_1 and theta_2; their theta_3 per value too, see README). Codes in order of first
           appearance in FP's own code tables where the value is listed there.

Group encodings (FP Eq. 6 and Eq. 26):
  SU(2): g = (-1)^x1 j^x2 k^x3 u^(x4 + 2 x5) t^x6, bits x1..x6 = register bits 0..5 (x4 = x5 = 1 forbidden).
  SU(3): g = w^p C^q E^r V^(2s+t) X^u D^y, register bits p0 p1 q0 q1 r0 r1 s t u y0 y1 (index 0..10), each
         3-level index x = x0 + 2 x1 with x0 = x1 = 1 forbidden. The group's register keeps only the bits it uses:
         Delta(27) p q r, Delta(54) + s, Sigma(36x3) + s t, Sigma(72x3) + s t u, Sigma(216x3) + s t u y.
         FP Sec. IV.B states u = 0 for Sigma(72x3); the 216 products with u = 0 (y free) are not closed,
         the 216 with y = 0 (u free) are, so Sigma(72x3) here has y = 0.
"""
from __future__ import annotations

import cmath
import itertools
import math
from dataclasses import dataclass, field

import numpy as np

# ----------------------------------------------------------------------------- SU(2)
_J = np.array([[0, 1], [-1, 0]], complex)
_K = np.array([[1j, 0], [0, -1j]], complex)
_U = 0.5 * np.array([[-1 - 1j, -1 + 1j], [1 + 1j, -1 + 1j]], complex)
_T = np.array([[1, -1j], [-1j, 1]], complex) / math.sqrt(2)
_SU2_BITS = {"Q8": 3, "2T": 5, "2O": 6}

# ----------------------------------------------------------------------------- SU(3)
_W = cmath.exp(2j * math.pi / 3)
_EPS = cmath.exp(4j * math.pi / 9)
_C3 = np.diag([1, _W, _W * _W])
_D3 = np.diag([_EPS, _EPS, _EPS * _W])
_E3 = np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0]], complex)
_V3 = -1j / math.sqrt(3) * np.array([[1, 1, 1], [1, _W, _W * _W], [1, _W * _W, _W]])
_X3 = -1j / math.sqrt(3) * np.array([[1, 1, _W * _W], [1, _W, _W], [_W, 1, _W]])
# fields of the SU(3) register: (name, levels, register bits)
_SU3_FIELDS = {"p": (3, 2), "q": (3, 2), "r": (3, 2), "s": (2, 1), "t": (2, 1), "u": (2, 1), "y": (3, 2)}
_SU3_FREE = {"D27": "pqr", "D54": "pqrs", "S36x3": "pqrst", "S72x3": "pqrstu", "S216x3": "pqrstuy"}

GROUPS = ("Q8", "2T", "2O", "D27", "D54", "S36x3", "S72x3", "S216x3")
ORDER = {"Q8": 8, "2T": 24, "2O": 48, "D27": 27, "D54": 54, "S36x3": 108, "S72x3": 216, "S216x3": 648}


@dataclass
class Element:
    code: int                  # the group register value (bit i = register qubit i)
    mat: np.ndarray
    fields: dict = field(default_factory=dict)   # field name -> level (SU(3)) or x_i (SU(2))


@dataclass
class Group:
    key: str
    n_bits: int
    elements: list[Element]
    fields: list[tuple[str, int, tuple[int, ...]]]   # (name, levels, register bits) for the field structure


def _mp(m, k):
    return np.linalg.matrix_power(m, k)


def build_group(key: str) -> Group:
    if key in _SU2_BITS:
        nb = _SU2_BITS[key]
        els = []
        for bits in itertools.product(range(2), repeat=nb):
            x = dict(zip(range(1, nb + 1), bits))
            x4, x5, x6 = x.get(4, 0), x.get(5, 0), x.get(6, 0)
            if x4 and x5:
                continue
            g = (-1) ** x[1] * _mp(_J, x[2]) @ _mp(_K, x[3]) @ _mp(_U, x4 + 2 * x5) @ _mp(_T, x6)
            code = sum(b << i for i, b in enumerate(bits))
            els.append(Element(code, g, {f"x{i}": v for i, v in x.items()}))
        flds = [("x1", 2, (0,)), ("x2", 2, (1,)), ("x3", 2, (2,))]
        if nb >= 5:
            flds.append(("u", 3, (3, 4)))
        if nb == 6:
            flds.append(("x6", 2, (5,)))
        return Group(key, nb, els, flds)
    free = _SU3_FREE[key]
    flds, pos = [], 0
    for name in "pqrstuy":
        if name in free:
            lev, w = _SU3_FIELDS[name]
            flds.append((name, lev, tuple(range(pos, pos + w))))
            pos += w
    els = []
    for vals in itertools.product(*[range(f[1]) for f in flds]):
        f = dict(zip([x[0] for x in flds], vals))
        p, q, r, s, t, u, y = (f.get(k, 0) for k in "pqrstuy")
        g = _W ** p * _mp(_C3, q) @ _mp(_E3, r) @ _mp(_V3, 2 * s + t) @ _mp(_X3, u) @ _mp(_D3, y)
        code = 0
        for (name, lev, bits), v in zip(flds, vals):
            if lev == 3:
                code |= (v & 1) << bits[0] | (v >> 1) << bits[1]
            else:
                code |= v << bits[0]
        els.append(Element(code, g, f))
    return Group(key, pos, els, flds)


# ----------------------------------------------------------------------------- eigen-classes
# FP Tab. 8: SU(2) classes by lambda_1 (lambda_2 = conj), FP Tab. 9: SU(3) multisets, exponents of e^(2 pi i/36)
def _k36(z: complex) -> int:
    k = round(cmath.phase(z) / (2 * math.pi) * 36) % 36
    if abs(cmath.exp(2j * math.pi * k / 36) - z) > 1e-8:
        raise ValueError(f"eigenvalue {z} is not a 36th root of unity")
    return k


def _ms(*ks):
    return tuple(sorted(k % 36 for k in ks))


W3, W18 = 12, 2            # omega_3 = k 12, omega_18 = e^(i pi/9) = k 2 (36ths)
# SU(2) classes as {lambda, conj} in 72ths (BO has eighth roots): FP Tab. 8
SU2_CLASSES = {0b000: (0, 0), 0b001: (36, 36), 0b010: (18, 54), 0b100: (24, 48), 0b110: (12, 60),
               0b101: (9, 63), 0b111: (27, 45)}
SU3_CLASSES = {
    0b00000: _ms(0, 0, 0), 0b00001: _ms(W3, W3, W3), 0b00010: _ms(2 * W3, 2 * W3, 2 * W3),
    0b00011: _ms(2 * W3, W3, 0),
    0b00100: _ms(18, 18, 0), 0b00101: _ms(W3, W3 + 18, W3 + 18), 0b00110: _ms(2 * W3, -W3 + 18, -W3 + 18),
    0b01000: _ms(15, 2 * W3, -3), 0b10000: _ms(-15, W3, 3), 0b11000: _ms(-9, 9, 0),
    0b01001: _ms(8, -4, -4), 0b01010: _ms(-8, 4, 4), 0b01101: _ms(10, -8, -2), 0b01110: _ms(-10, 8, 2),
    0b10001: _ms(14, -10, -4), 0b10010: _ms(-14, 10, 4), 0b10101: _ms(16, -8, -8), 0b10110: _ms(-16, 8, 8),
    0b11001: _ms(16, -14, -2), 0b11010: _ms(-16, 14, 2), 0b11101: _ms(16, 16, 4), 0b11110: _ms(-16, -16, -4),
}
# eigenorderings of FP Tab. 9 (36ths), used for the color diagonalizer columns
SU3_ORDER = {
    0b00000: (0, 0, 0), 0b00001: (W3, W3, W3), 0b00010: (2 * W3, 2 * W3, 2 * W3), 0b00011: (2 * W3, W3, 0),
    0b00100: (18, 18, 0), 0b00101: (W3, W3 + 18, W3 + 18), 0b00110: (2 * W3, -W3 + 18, -W3 + 18),
    0b01000: (15, 2 * W3, -3), 0b10000: (-15, W3, 3), 0b11000: (-9, 9, 0),
    0b01001: (8, -4, -4), 0b01010: (-8, 4, 4), 0b01101: (10, -8, -2), 0b01110: (-10, 8, 2),
    0b10001: (14, -10, -4), 0b10010: (-14, 10, 4), 0b10101: (16, -8, -8), 0b10110: (-16, 8, 8),
    0b11001: (16, -14, -2), 0b11010: (-16, 14, 2), 0b11101: (16, 16, 4), 0b11110: (-16, -16, -4),
}


def eig_class(key: str, g: np.ndarray) -> int:
    ev = np.linalg.eigvals(g)
    if key in _SU2_BITS:
        ks = []
        for z in ev:
            k = round(cmath.phase(z) / (2 * math.pi) * 72) % 72
            assert abs(cmath.exp(2j * math.pi * k / 72) - z) < 1e-8
            ks.append(k)
        ms = tuple(sorted(ks))
        hits = [c for c, v in SU2_CLASSES.items() if v == ms]
    else:
        ms = tuple(sorted(_k36(z) for z in ev))
        hits = [c for c, v in SU3_CLASSES.items() if v == ms]
    if len(hits) != 1:
        raise ValueError(f"{key}: spectrum {ms} matches {hits}")
    return hits[0]


def eig_table(key: str) -> dict:
    grp = build_group(key)
    out_bits = 3 if key in _SU2_BITS else 5
    return {"n_in": grp.n_bits, "n_out": out_bits,
            "table": {e.code: eig_class(key, e.mat) for e in grp.elements}}


# ----------------------------------------------------------------------------- SU(2) angles (FP App. A)
# The words of FP Tab. 16 do not follow Eq. 6 with the matrices of Eq. 7 (e.g. its row u fits the element u^(x4)
# of Eq. 6 only after a relabeling of the words), so the per-element angles are taken from the register polynomials
# of FP Eqs. 58-60, which are written in the bits x_i of Eq. 6, and the codes of FP Tab. 1. su2_angles checks
# that every resulting (theta, beta) diagonalizes D(g). The check passes for all 48 elements of BO with
# V^dag = e^(+i beta Z) e^(+i theta Y), and fails for 24 of them with the signs of FP Eq. 19 (e^(-i beta Z)
# e^(-i theta Y)); the sign is a convention of the rotation stage and does not change the squish table.
_A_P = math.atan(math.sqrt(2 + math.sqrt(3)))
_A_M = math.atan(math.sqrt(2 - math.sqrt(3)))
_PI = math.pi
P_CODE = {0b000: "0", 0b001: "pi/4", 0b010: "pi/2", 0b100: "a+", 0b101: "a-", 0b110: "pi/8", 0b111: "3pi/8"}
Q_CODE = {0b000: 0, 0b001: 2, 0b010: 4, 0b011: -2, 0b100: 1, 0b101: -1, 0b110: 3, 0b111: -3}   # beta in pi/8
THETA_VALUE = {"0": 0.0, "pi/8": _PI / 8, "pi/4": _PI / 4, "3pi/8": 3 * _PI / 8, "pi/2": _PI / 2,
               "a+": _A_P, "a-": _A_M}


def _su2_pq(key: str, c: int) -> tuple[int, int]:
    x = lambda i: (c >> (i - 1)) & 1
    n = lambda i: 1 - x(i)
    if key == "Q8":
        p = (x(2), x(1) * n(2) * x(3), 0)
        q = (x(2) * n(3), x(1) * x(2), 0)
    else:
        bt_p = ((n(5) * n(4) * x(2)) ^ (x(5) * (1 ^ x(1) ^ x(2) ^ x(3))) ^ (x(4) * (x(1) ^ (n(3) * x(2)))),
                n(5) * n(4) * x(3) * n(2) * x(1), x(5) ^ x(4))
        bt_q = ((n(5) * n(4) * n(3) * x(2)) ^ (x(4) * (n(1) ^ (x(3) * x(2)))) ^ (x(5) * (x(2) ^ x(1))),
                (n(5) * n(4) * x(2) * x(1)) ^ (x(4) * (n(1) ^ (x(3) * n(2)))) ^ (x(5) * (x(3) ^ x(1))),
                x(5) ^ x(4))
        if key == "2T":
            p, q = bt_p, bt_q
        else:
            o6, n6 = x(6), n(6)
            p = ((n6 * bt_p[0]) ^ (o6 * ((n(5) * n(4) * (1 ^ (x(3) * n(2) * n(1)) ^ (n(3) * x(2) * x(1))))
                                        ^ (x(5) * (1 ^ (x(3) * (n(2) ^ n(1))))) ^ (x(4) * n(2)))),
                 (n6 * bt_p[1]) ^ (o6 * ((n(5) * n(4) * (n(3) ^ n(2))) ^ (x(5) * x(3)) ^ (x(4) * x(2) * (n(3) ^ n(1))))),
                 (n6 * bt_p[2]) ^ (o6 * n(4) * (x(3) ^ (x(2) * n(5)))))
            q = ((n6 * bt_q[0]) ^ (o6 * (1 ^ x(3) ^ (n(2) * (n(5) ^ (x(3) * x(4)))) ^ (n(1) * x(4)))),
                 (n6 * bt_q[1]) ^ (o6 * ((n(5) * n(4) * x(1)) ^ (x(5) * (n(1) ^ (n(3) * n(2))))
                                        ^ (x(4) * (n(3) ^ n(2) ^ n(1))))),
                 (n6 * bt_q[2]) ^ (o6 * x(4) * n(2)))
    return p[0] | p[1] << 1 | p[2] << 2, q[0] | q[1] << 1 | q[2] << 2


def su2_angles(key: str) -> dict:
    """code -> (theta symbol, beta in pi/8 units) for every element, from FP Eqs. 58-60 and Tab. 1, checked to
    diagonalize D(g)."""
    grp = build_group(key)
    Z = np.diag([1, -1]).astype(complex)
    Y = np.array([[0, -1j], [1j, 0]])
    out = {}
    for e in grp.elements:
        pc, qc = _su2_pq(key, e.code)
        th, be = P_CODE[pc], Q_CODE[qc]
        vd = (math.cos(be * _PI / 8) * np.eye(2) + 1j * math.sin(be * _PI / 8) * Z) @ \
             (math.cos(THETA_VALUE[th]) * np.eye(2) + 1j * math.sin(THETA_VALUE[th]) * Y)
        m = vd.conj().T @ e.mat @ vd
        if abs(m[0, 1]) > 1e-9 or abs(m[1, 0]) > 1e-9:
            raise ValueError(f"{key}: element {e.code} with (theta, beta) = ({th}, {be} pi/8) is not diagonalized")
        out[e.code] = (th, be)
    return out


# ----------------------------------------------------------------------------- SU(3) Euler angles (reconstructed)
# FP prints the value sets of each angle (Tab. 6) but not the angles of each element, so they are computed here.
# V^dag has the eigenvectors of D(g) as columns, in the eigenordering of FP Tab. 9. It is scaled on the right so
# that phi_1 = phi_3 = 0, and V^dag = e^(i l3 phi5) e^(i l2 th3) e^(i l3 phi4) e^(i l5 th1) e^(i l3 phi2)
# e^(i l2 th2) (FP Eq. 28). Within a degenerate eigenspace the basis is a Gram-Schmidt of the projected unit
# vectors, and the sign and center phases of the columns are free. Of these options the one with the most angles
# in FP's value sets (Tab. 6) is taken. The authors' per-element choice is in their circuit repository.
_S3 = math.sqrt(3)
_C18 = math.cos(_PI / 18)
_ETA = [math.acos(2 * math.sin(2 * _PI / 9) / math.sqrt(9 + 6 * _S3 * _C18)),
        math.acos(2 * _C18 / math.sqrt(9 - 6 * _S3 * math.sin(_PI / 9))),
        math.acos(2 * _C18 / math.sqrt(9 + 6 * _S3 * _C18))]
_TAU = [math.atan(2 * math.cos(2 ** (i - 1) * _PI / 9)) for i in (1, 2, 3)]
_KAP = [math.atan(1 / (2 * math.cos(2 ** (i - 1) * _PI / 9))) for i in (1, 2, 3)]
_AL = [math.sqrt(3 + _S3), math.sqrt(3 - _S3), math.sqrt(6 + 2 * _S3), math.sqrt(6 - 2 * _S3)]
_asec = lambda x: math.acos(1 / x)
_acot = lambda x: math.atan(1 / x)
FP_THETA = {   # FP Tab. 6 theta codes (code -> value), before the relabelings of Tab. 17
    1: {0: 0, 1: math.atan(math.sqrt(2)), 2: _PI / 2, 3: _PI / 4, 4: _A_P, 5: _A_M, 6: _asec(_AL[2]), 7: _asec(_AL[3]),
        8: _ETA[0], 9: _ETA[1], 10: _ETA[2], 11: _acot(math.sqrt(2)), 12: _asec(math.sqrt(6))},
    2: {0: 0, 1: _PI / 2, 2: _PI / 4, 4: _A_P, 5: _A_M, 6: math.atan(_AL[0]), 7: math.atan(_AL[1]),
        8: math.atan(math.sqrt(1.5)), 9: math.atan(math.sqrt(2 / 3)), 10: math.atan(math.sqrt(2)),
        11: _acot(math.sqrt(2)), 12: _TAU[0], 13: _TAU[1], 14: _TAU[2], 15: _PI / 3, 28: _KAP[0], 29: _KAP[1],
        30: _KAP[2], 31: _PI / 6},
    3: {0: 0, 1: _PI / 2, 2: _PI / 4, 3: math.atan(_S3 + 1), 4: math.atan(_S3 - 1), 6: _acot(_S3 + 1),
        7: _acot(_S3 - 1), 8: _TAU[0], 9: _TAU[1], 10: _TAU[2], 11: math.atan(2), 12: _KAP[0], 13: _KAP[1],
        14: _KAP[2], 15: _acot(2)},
}
FP_PHI = {   # FP Tab. 6 phi values, k in phi = k pi/36, all groups together
    2: {0, -27, -21, 21, -18, -33, 33, 18, 12, 27, -15, 24, -12, -32, 9, 14, 15, -28, 28, 36, -14, 32, -30, -24,
        30, -16, 16, -48, 48, -36},
    4: {0, -18, 6, 18, -6, -30, 12, 30, 22, -12, 4, 2, -2, 14, 36, -14, -4, -22, 8, -16, 24, -8, 16, -20, 20,
        -24, -32, 28, -28, 32, 48, -42, -48, 42},
    5: {0, -12, -18, 6, 18, -6, -30, 30, 24, -24, 2, -2, 14, 12, -14, -16, 22, 10, 4, -26, 26, -10, 16, -4, -22}}
_FP_PHI72 = {k: {v % 72 for v in s} for k, s in FP_PHI.items()}


def _r2(th):
    c, s = math.cos(th), math.sin(th)
    return np.array([[c, s, 0], [-s, c, 0], [0, 0, 1]], complex)


def _r5(th):
    c, s = math.cos(th), math.sin(th)
    return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]], complex)


def _l3(ph):
    return np.diag([cmath.exp(1j * ph), cmath.exp(-1j * ph), 1])


def euler_matrix(a) -> np.ndarray:
    th1, th2, th3, ph2, ph4, ph5 = a
    return _l3(ph5) @ _r2(th3) @ _l3(ph4) @ _r5(th1) @ _l3(ph2) @ _r2(th2)


def _euler(vd: np.ndarray):
    """(th1, th2, th3, ph2, ph4, ph5) with vd diag(d) = euler_matrix(angles), d diagonal of det 1; and a flag."""
    tol = 1e-9
    v31, v32, v33 = vd[2]
    s1, c1 = math.hypot(abs(v31), abs(v32)), abs(v33)
    th1 = math.atan2(s1, c1)
    th2 = math.atan2(abs(v32), abs(v31)) if s1 > tol else 0.0
    d3 = cmath.exp(-1j * cmath.phase(v33)) if c1 > tol else 1
    if s1 > tol:
        if abs(v31) > tol and abs(v32) > tol:
            d1 = cmath.exp(1j * (cmath.phase(v32) - cmath.phase(v31) - cmath.phase(d3)) / 2)
        elif abs(v31) > tol:
            d1 = 1
        else:
            d1 = cmath.exp(-1j * cmath.phase(d3))
        d2 = 1 / (d1 * d3)
        w = (vd @ np.diag([d1, d2, d3]))[2]
        ph2 = cmath.phase(-(w[0] if abs(w[0]) > tol else w[1]))
    else:
        d1, d2, ph2 = 1, 1 / d3, 0.0
    wm = vd @ np.diag([d1, d2, d3])
    u = (wm @ (_r5(th1) @ _l3(ph2) @ _r2(th2)).conj().T)[:2, :2]
    th3 = math.atan2(abs(u[0, 1]), abs(u[0, 0]))
    if abs(u[0, 0]) > tol and abs(u[0, 1]) > tol:
        sp, sm = cmath.phase(u[0, 0]), cmath.phase(u[0, 1])
        ph5, ph4 = (sp + sm) / 2, (sp - sm) / 2
    elif abs(u[0, 0]) > tol:
        ph5, ph4 = cmath.phase(u[0, 0]), 0.0
    else:
        ph5, ph4 = cmath.phase(u[0, 1]), 0.0
    ang = (th1, th2, th3, ph2, ph4, ph5)
    ok = np.max(np.abs(euler_matrix(ang).conj().T @ wm - np.eye(3))) < 1e-8
    return ang, ok


def _bases_of(p):
    k = int(round(np.trace(p).real))
    vecs = [p[:, i] for i in range(3)]
    out = []
    for perm in itertools.permutations(range(3), k):
        bs = []
        for i in perm:
            v = vecs[i].copy()
            for b in bs:
                v = v - (b.conj() @ v) * b
            nv = np.linalg.norm(v)
            if nv < 1e-8:
                break
            bs.append(v / nv)
        if len(bs) == k:
            out.append(bs)
    return out


def _diagonalizers(g, order):
    lam = [cmath.exp(2j * _PI * k / 36) for k in order]
    keys = list(dict.fromkeys(lam))
    choice = []
    for l in keys:
        _, s, vh = np.linalg.svd(g - l * np.eye(3))
        null = [vh[i].conj() for i in range(3) if s[i] < 1e-8]
        choice.append(_bases_of(sum(np.outer(v, v.conj()) for v in null)))
    for combo in itertools.product(*choice):
        cols = {l: list(bs) for l, bs in zip(keys, combo)}
        used = {l: 0 for l in keys}
        c = []
        for l in lam:
            c.append(cols[l][used[l]])
            used[l] += 1
        vd = np.array(c).T
        vd = vd / np.linalg.det(vd) ** (1 / 3)
        for sg in ([1, 1, 1], [-1, -1, 1], [-1, 1, -1], [1, -1, -1]):
            for k in range(3):
                yield vd @ np.diag(sg) * _W ** k


def _phi_k(ph):
    k = ph / _PI * 36
    if abs(k - round(k)) > 1e-6:
        raise ValueError(f"phi = {ph} is not a multiple of pi/36")
    return int(round(k))


def in_fp_sets(a) -> int:
    """How many of the six angles of a (radians) lie in FP Tab. 6's value sets (phi mod 2 pi)."""
    th = sum(any(abs(a[i] - v) < 1e-7 for v in FP_THETA[i + 1].values()) for i in range(3))
    ph = sum(_phi_k(a[3 + i]) % 72 in _FP_PHI72[k] for i, k in enumerate((2, 4, 5)))
    return th + ph


def su3_angles(key: str) -> dict:
    """code -> (th1, th2, th3 in radians, k2, k4, k5) with phi_i = k_i pi/36 mod 2 pi, checked against D(g)."""
    grp = build_group(key)
    out = {}
    for e in grp.elements:
        order = SU3_ORDER[eig_class(key, e.mat)]
        best = None
        for vd in _diagonalizers(e.mat, order):
            ang, ok = _euler(vd)
            if ok and (best is None or in_fp_sets(ang) > in_fp_sets(best)):
                best = ang
            if best is not None and in_fp_sets(best) == 6:
                break
        m = euler_matrix(best)
        lam = np.diag([cmath.exp(2j * _PI * k / 36) for k in order])
        if not np.allclose(m.conj().T @ e.mat @ m, lam, atol=1e-8):
            raise ValueError(f"{key}: element {e.code} is not diagonalized")
        out[e.code] = tuple(best[:3]) + tuple(_phi_k(x) % 72 for x in best[3:])
    return out
