"""Tests of circuits/hop_squish. The tables and the checker tools run always. The checks of arXiv:2612.19261's own
circuits need a local clone of https://github.com/luisdh2/discrete_subgroups_with_fermions (commit b09644e) at
$FP_CIRCUITS_DIR and are skipped without it. FP_FULL=1 adds the three Sigma groups' color squish (about 2 min)."""
from __future__ import annotations

import os
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import fp_circuits as F  # noqa: E402
import schedule  # noqa: E402
import tables as T  # noqa: E402
import verify  # noqa: E402

BASE = F.root()
need_fp = pytest.mark.skipif(BASE is None, reason=f"{F.ENV} not set (clone of {F.FP_REPO_URL})")
FULL = os.environ.get("FP_FULL") == "1"

# ----------------------------------------------------------------------------- tables (always)
N_CLASSES = {"Q8": 3, "2T": 5, "2O": 7, "D27": 4, "D54": 7, "S36x3": 10, "S72x3": 10, "S216x3": 22}


@pytest.mark.parametrize("key", T.GROUPS)
def test_group_order_and_classes(key):
    t = T.eig_table(key)
    assert len(t["table"]) == T.ORDER[key]
    assert len(set(t["table"].values())) == N_CLASSES[key]          # FP Tab. 8, Tab. 9


@pytest.mark.parametrize("key", ["Q8", "2T", "2O"])
def test_su2_angles_diagonalize(key):
    a = T.su2_angles(key)                                             # raises if any element is not diagonalized
    n_nonzero = len({x[0] for x in a.values()} - {"0"}) + len({x[1] for x in a.values()} - {0})
    assert n_nonzero == {"Q8": 5, "2T": 11, "2O": 13}[key]            # FP Sec. IV.A


def test_sigma72_is_y_zero():
    g = T.build_group("S72x3")
    assert all(e.fields.get("y", 0) == 0 for e in g.elements)


@pytest.mark.parametrize("key", ["D27", "D54", "S36x3"])
def test_su3_theta_in_fp_sets(key):
    a = T.su3_angles(key)
    for v in a.values():
        for i in range(3):
            assert any(abs(v[i] - w) < 1e-7 for w in T.FP_THETA[i + 1].values())


# ----------------------------------------------------------------------------- checker tools (always)
AND2 = """OPENQASM 3.0;
include "stdgates.inc";
qubit[2] g;
qubit[1] o;
qubit[1] s;
bit[1] c;
ccx g[0], g[1], s[0];
cx s[0], o[0];
h s[0];
c[0] = measure s[0];
if (c[0]) { cz g[0], g[1]; }
if (c[0]) { x s[0]; }
"""
TAB = {c: (c & 1) & (c >> 1) for c in range(4)}


def test_verify_accepts_and():
    assert verify.check(AND2, TAB, [0, 1], [2])["ok"]
    c = schedule.counts(AND2, held=[0, 1, 2])
    assert (c["and_depth"], c["meas_layers"], c["reaction_depth"], c["peak_live"]) == (1, 1, 2, 4)


@pytest.mark.parametrize("old,new", [
    ("if (c[0]) { cz g[0], g[1]; }\n", ""),                           # no fix-up: phase (-1)^(g0 g1)
    ("cz g[0], g[1]", "cz g[0], s[0]"),                               # fix-up on the wrong pair
    ("if (c[0]) { x s[0]; }\n", ""),                                  # ancilla left in |1>
    ("h s[0];\n", ""),                                                # Z-basis measurement
    ("cx s[0], o[0];", "cx s[0], o[0];\ncx g[0], s[0];"),             # ancilla holds the wrong bit at erasure
    ("ccx g[0], g[1], s[0];", "ccx g[0], g[1], s[0];\nx g[1];"),      # group register not restored
])
def test_verify_rejects_mutants(old, new):
    bad = AND2.replace(old, new, 1)
    assert bad != AND2
    assert not verify.check(bad, TAB, [0, 1], [2])["ok"]


def test_schedule_disjoint_layers():
    two = AND2.replace("qubit[1] s;", "qubit[2] s;").replace("bit[1] c;", "bit[1] c;\nqubit[2] h2;")
    two = two.replace("ccx g[0], g[1], s[0];", "ccx g[0], g[1], s[0];\nccx h2[0], h2[1], s[1];")
    assert schedule.counts(two)["and_depth"] == 1                     # disjoint qubits share a layer
    two = two.replace("ccx h2[0], h2[1], s[1];", "ccx g[0], h2[1], s[1];")
    assert schedule.counts(two)["and_depth"] == 2                     # a shared control does not


# ----------------------------------------------------------------------------- FP's circuits (need the clone)
SMALL = ["Q8", "BT", "BO", "D27", "D54", "S108"]
EIG_ALL = list(F.FP_TAB10)


@need_fp
@pytest.mark.parametrize("g", EIG_ALL)
def test_fp_eig_circuit(g):
    e = F.fp_tables(BASE)[g]["eig"]
    m = F.measure_circuit(F.load(BASE, *e, f"{g}-eig-full"))
    assert m["unitary_ok"] and m["fp"]["verified"] and m["fresh"]["verified"]
    t, ns = F.FP_TAB10[g]
    assert m["qubits_fp"] - m["n_in"] - m["n_out"] == ns                # FP Tab. 10 n_s
    if g == "S216":
        assert m["t_clifford_t"] == 637                                 # the file at b09644e; Tab. 10 and the
    else:                                                               # repository manifest print 343
        assert m["t_clifford_t"] == t


@need_fp
@pytest.mark.parametrize("g", SMALL + (["S216", "S648"] if FULL else []))
def test_fp_colour_squish(g):
    tot = 0
    for ang, (q, ct, pla, scheme, sq) in F.fp_tables(BASE)[g]["colour"].items():
        m = F.measure_circuit(F.load(BASE, q, ct, pla, f"{g}-{ang}"))
        assert m["unitary_ok"] and m["fp"]["verified"] and m["fresh"]["verified"], (ang, m.get("message"))
        assert m["t_clifford_t"] == sq
        tot += m["t_clifford_t"]
    assert tot == F.FP_TAB5[g][0]                                       # FP Tab. 5 squish (base-angle codes)


@need_fp
@pytest.mark.parametrize("key", list(F.NAMES))
def test_eig_tables_agree_with_fp(key):
    """Our eigen-class table equals FP's spec.pla after FP's register conventions: t on bit 6 and s on bit 7 of
    the SU(3) register, and the relabelings of FP Tab. 17 (BO, Delta(54))."""
    g = F.NAMES[key]
    _, _, rows = F.read_pla(BASE / "squish_synthesis/circuits" / f"{g}-eig-full/spec.pla")
    mine = T.eig_table(key)["table"]
    relabel = {"2O": {5: 6, 6: 5}, "D54": {0: 4, 2: 3, 3: 0, 4: 7, 5: 2, 6: 5}}.get(key, {})
    swap = key in ("S36x3", "S72x3", "S216x3")
    for c, (v, m) in rows.items():
        mc = (c & ~0b11000000) | ((c >> 6) & 1) << 7 | ((c >> 7) & 1) << 6 if swap else c
        assert (relabel.get(mine[mc], mine[mc]) ^ v) & m == 0, (key, c)


@need_fp
def test_fp_mutant_rejected():
    """One gate removed from FP's Q8 eig circuit in its measured form is caught by the bit run."""
    e = F.fp_tables(BASE)["Q8"]["eig"]
    c = F.load(BASE, *e, "Q8-eig-full")
    u = F.check_unitary(c)
    text, info = F.measured_text(c, u["roles"], u["out_msb_low"])
    table = {k: v for k, (v, _) in c.rows.items()}
    assert verify.check(text, table, info["in"], info["out"])["ok"]
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if line.startswith(("cx", "ccx", "if")):
            bad = "\n".join(lines[:i] + lines[i + 1:]) + "\n"
            assert not verify.check(bad, table, info["in"], info["out"])["ok"], line


def test_model_squish_layers_equal_counts_json():
    """groups.SQUISH_LAYERS_MEASURED (what the Ch. 5 and Ch. 6 models use) equals counts.json's fp_serial layers."""
    import json
    import pathlib
    from estimates.groups import SQUISH_LAYERS_MEASURED
    c = json.loads((pathlib.Path(__file__).with_name("counts.json")).read_text())["per_squish_layers"]
    for g, m in SQUISH_LAYERS_MEASURED.items():
        assert tuple(c[g]["fp_serial"]["colour"]) == m["colour"]
        assert tuple(c[g]["fp_serial"]["eig"]) == m["eig"]
