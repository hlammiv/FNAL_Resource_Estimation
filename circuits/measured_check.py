"""Checks of the measured files of Chs. 2, 4 and 5 against their unitary files.

    python circuits/measured_check.py            # all three, writes <dir>/measured_check.json (about 10 min)
    python circuits/measured_check.py ch04       # one directory

Two checks per file. Neither uses circuits/measured_erasure.py, which wrote the measured files.

Structure, at full size. `unmeasure` reads a measured file back into a unitary one: each block
    h t; c[k] = measure t; if (c[k]) { cz a, b; } if (c[k]) { x t; }
becomes `ccx a, b, t`, and each block
    ccx a, b, s; cx s, d; h s; c[k] = measure s; if (c[k]) { cz a, b; } if (c[k]) { x s; }
becomes `ccx a, b, d`. Any other use of the register c stops it. The result must be the committed unitary
file byte for byte. So the measured file differs from the unitary file only in these blocks.

Statevector, from the text (circuits/qasm_statevector.py, which reads the files with qac/logical.py). The
measured and the unitary circuit are run from the same state, the measured one with sampled outcomes, with
every outcome forced to 0 and with every outcome forced to 1, and every amplitude of the final state is
compared, ancillas included, with no global phase removed. Every mid-circuit outcome must have probability
1/2. Sizes:
    Ch. 2   build.py instances small enough to run: one and two dimensions, the committed file is 36 qubits
    Ch. 4   the committed files themselves, 18 qubits, from the site-0 input of the shot; and a random state
            of the site, column and flag qubits on a circuit of four phases
    Ch. 5   the committed single-plaquette file, 22 qubits, from a random state of the gauge register, against
            the reference of verify_independent.py as well; the 4x4 files are 176 qubits
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
for p in (str(REPO), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)

import qasm_statevector as qs  # noqa: E402

TOL = 1e-9
_H = re.compile(r"^h (\S+);$")
_M = re.compile(r"^c\[(\d+)\] = measure (\S+);$")
_CZ = re.compile(r"^if \(c\[(\d+)\]\) \{ cz (\S+), (\S+); \}$")
_X = re.compile(r"^if \(c\[(\d+)\]\) \{ x (\S+); \}$")
_CCX = re.compile(r"^ccx (\S+), (\S+), (\S+);$")
_CX = re.compile(r"^cx (\S+), (\S+);$")


def unmeasure(text: str) -> str:
    """The unitary text a measured file was written from (see the module docstring)."""
    lines = text.split("\n")
    assert lines[-1] == ""
    lines = lines[:-1]
    out, i = [], 0

    def erase_at(j: int, t: str):
        """(a, b) if lines[j:j+4] erase t, else None."""
        if j + 4 > len(lines):
            return None
        h, m, cz, x = (_H.match(lines[j]), _M.match(lines[j + 1]), _CZ.match(lines[j + 2]), _X.match(lines[j + 3]))
        if not (h and m and cz and x) or not (h.group(1) == m.group(2) == x.group(2) == t):
            return None
        if not (m.group(1) == cz.group(1) == x.group(1)):
            return None
        return cz.group(2), cz.group(3)

    while i < len(lines):
        line = lines[i]
        if re.match(r"^bit\[\d+\] c;$", line):
            i += 1
            continue
        ccx = _CCX.match(line)
        cx = _CX.match(lines[i + 1]) if ccx and i + 1 < len(lines) else None
        if ccx and cx and cx.group(1) == ccx.group(3):
            ab = erase_at(i + 2, ccx.group(3))
            if ab == (ccx.group(1), ccx.group(2)):
                out.append(f"ccx {ccx.group(1)}, {ccx.group(2)}, {cx.group(2)};")
                i += 6
                continue
        h = _H.match(line)
        if h:
            ab = erase_at(i, h.group(1))
            if ab is not None:
                out.append(f"ccx {ab[0]}, {ab[1]}, {h.group(1)};")
                i += 4
                continue
        if re.search(r"(?<![\w])c\[", line):
            raise ValueError(f"line {i}: {line!r} uses the erasure register outside an erasure block")
        out.append(line)
        i += 1
    return "\n".join(out) + "\n"


def compare_texts(measured: str, unitary: str, psi=None, seed: int = 7) -> dict:
    r = qs.compare(measured, unitary, psi, seed=seed)
    r["ok"] = r["max_error"] < TOL and r["max_prob_minus_half"] < TOL
    return r


def _random_state(n: int, qubits, seed: int) -> np.ndarray:
    """A random state of `qubits`, every other qubit in |0>."""
    rng = np.random.default_rng(seed)
    amp = rng.normal(size=2 ** len(qubits)) + 1j * rng.normal(size=2 ** len(qubits))
    amp /= np.linalg.norm(amp)
    idx = np.zeros(2 ** len(qubits), dtype=np.int64)
    for k, q in enumerate(qubits):
        idx |= ((np.arange(2 ** len(qubits)) >> k) & 1) << q
    psi = np.zeros(2 ** n, dtype=complex)
    psi[idx] = amp
    return psi


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


# --------------------------------------------------------------------------------------------------

def check_ch02() -> dict:
    d = HERE / "ch02_four_nucleon"
    sys.path.insert(0, str(d))
    import build as b2
    from qiskit import qasm3
    out = {"structure": {}, "statevector": {}}
    m, u = d / b2.MEASURED_FILE, d / "ch02_3x3x3_steps6_re_p0p0.qasm3"
    out["structure"][m.name] = dict(unitary=u.name, sha256=sha(m), unitary_sha256=sha(u),
                                    unmeasure_equals_unitary=unmeasure(m.read_text()) == u.read_text())
    cases = {"dim1_4particles_2steps": dict(dim=1, steps=2), "dim2_3particles_1step": dict(dim=2, n_particles=3, steps=1),
             "dim1_4particles_1step_im_p0p1": dict(dim=1, steps=1, component="im", current_pair=(0, 1))}
    for name, kw in cases.items():
        steps = kw.pop("steps")
        inst = b2.benchmark_instance(steps, **kw)
        built = b2.build_circuit(inst, measure=False)
        qc = built.circuit.copy()
        qc.global_phase = 0.0
        unitary = qasm3.dumps(qc)
        measured, rec = b2.measured_qasm3(built)
        psi = _random_state(qc.num_qubits, list(range(inst.n_pos)) + [inst.anc], seed=11)
        t0 = time.time()
        r = compare_texts(measured, unitary, psi)
        r.update(qubits=qc.num_qubits, ands=rec["and"], seconds=round(time.time() - t0, 1),
                 unmeasure_equals_unitary=unmeasure(measured) == unitary)
        out["statevector"][name] = r
    sys.path.remove(str(d))
    for k in ("build",):
        sys.modules.pop(k, None)
    return out


def check_ch04() -> dict:
    d = HERE / "ch04_logdet_staggered"
    sys.path.insert(0, str(d))
    import build as b4
    from qiskit import qasm3
    out = {"structure": {}, "statevector": {}}
    for v in b4.MEASURED_VARIANTS:
        m, u = d / b4.qasm_file(v, True), d / b4.qasm_file(v)
        out["structure"][m.name] = dict(unitary=u.name, sha256=sha(m), unitary_sha256=sha(u),
                                        unmeasure_equals_unitary=unmeasure(m.read_text()) == u.read_text())
        t0 = time.time()
        r = compare_texts(m.read_text(), u.read_text())
        r.update(qubits=18, input="site 0 (the input of the shot)", seconds=round(time.time() - t0, 1))
        out["statevector"][m.name] = r
    phases = b4.benchmark_polynomial()["phases_reflection"][:4]
    for v in b4.MEASURED_VARIANTS:
        inst = b4.Instance(**b4.BENCHMARK, variant=v)
        qc = b4.hadamard_test_circuit(inst, phases)
        unitary = qasm3.dumps(qc)
        measured, rec = b4.measured_text(qc)
        data = [qc.find_bit(q).index for r_ in qc.qregs if r_.name in ("site", "col", "flag", "had") for q in r_]
        psi = _random_state(qc.num_qubits, data, seed=5)
        r = compare_texts(measured, unitary, psi)
        r.update(qubits=qc.num_qubits, input="random state of site, col, flag and had", phases=4, ands=rec["toffoli"],
                 unmeasure_equals_unitary=unmeasure(measured) == unitary)
        out["statevector"][f"{v}, four phases, random input"] = r
    sys.path.remove(str(d))
    sys.modules.pop("build", None)
    return out


def check_ch05() -> dict:
    d = HERE / "ch05_bt_link_step"
    sys.path.insert(0, str(d))
    import build as b5
    import verify_independent as vi
    out = {"structure": {}, "statevector": {}}
    for u_name, m_name in b5.MEASURED_FILES.items():
        m, u = d / m_name, d / u_name
        out["structure"][m_name] = dict(unitary=u_name, sha256=sha(m), unitary_sha256=sha(u),
                                        unmeasure_equals_unitary=unmeasure(m.read_text()) == u.read_text())
    m, u = d / b5.MEASURED_FILES["bt_single_plaquette_1step.qasm"], d / "bt_single_plaquette_1step.qasm"
    t0 = time.time()
    r = vi.check_single_plaquette_measured(str(m), *vi.angles(0.045))
    r["vs_unitary"] = compare_texts(m.read_text(), u.read_text(), r.pop("input_state"))
    r.update(qubits=22, seconds=round(time.time() - t0, 1))
    r["ok"] = r["vs_unitary"]["ok"] and r["error"] < TOL and r["norm_outside"] < TOL
    out["statevector"][m.name] = r
    sys.path.remove(str(d))
    for k in ("build", "verify_independent"):
        sys.modules.pop(k, None)
    return out


CHECKS = {"ch02": ("ch02_four_nucleon", check_ch02), "ch04": ("ch04_logdet_staggered", check_ch04),
          "ch05": ("ch05_bt_link_step", check_ch05)}


def main(argv: list[str]) -> int:
    which = argv or list(CHECKS)
    bad = 0
    for key in which:
        folder, fn = CHECKS[key]
        res = fn()
        for kind in ("structure", "statevector"):
            for name, r in res[kind].items():
                ok = r.get("unmeasure_equals_unitary", True) and r.get("ok", True)
                bad += not ok
                print(f"{key} {kind:11s} {name}: {'ok' if ok else 'FAILED'} "
                      f"{'' if kind == 'structure' else 'max error %.2e' % r.get('max_error', r.get('error', 0.0))}")
        (HERE / folder / "measured_check.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
