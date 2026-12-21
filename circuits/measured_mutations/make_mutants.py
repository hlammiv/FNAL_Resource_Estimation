"""Fault injection for the measured files of Chs. 2, 4 and 5 (2026-12-20).

    python3 make_mutants.py --check          # every edit matches the current files
    python3 make_mutants.py <outdir>         # M00 (unmutated) and one copy per mutant

Each mutant is one edit of circuits/measured_erasure.py, of the measured-file code of a build.py or of a
count.py, in a private copy of circuits/, estimates/, applications/ch02_neutrino_nucleus and qac/logical.py.
run_mutant.sh runs it. The output folder must be outside the repository.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
ME = "circuits/measured_erasure.py"
B2, C2 = "circuits/ch02_four_nucleon/build.py", "circuits/ch02_four_nucleon/count.py"
B4 = "circuits/ch04_logdet_staggered/build.py"
B5 = "circuits/ch05_bt_link_step/build.py"

# (id, what it breaks, file, old text, new text). The old text must occur exactly once.
M = [
    ("M01", "erasure without the CZ fix-up", ME,
     '                f"if ({register}[{k}]) {{ cz {name[a]}, {name[b]}; }}", ', '                '),
    ("M02", "CZ fix-up on a control and the ancilla", ME,
     'f"if ({register}[{k}]) {{ cz {name[a]}, {name[b]}; }}"', 'f"if ({register}[{k}]) {{ cz {name[a]}, {name[t]}; }}"'),
    ("M03", "ancilla not reset after outcome 1", ME,
     ', f"if ({register}[{k}]) {{ x {name[t]}; }}"]', ']'),
    ("M04", "Z-basis measurement (no H before it)", ME,
     '    return [f"h {name[t]};", f"{register}', '    return [f"{register}'),
    ("M05", "CZ conditioned on the next bit of the register", ME,
     'f"if ({register}[{k}]) {{ cz', 'f"if ({register}[{(k + 1) % len(ancillas)}]) {{ cz'),
    ("M06", "in place: CNOT from the data qubit onto the AND qubit", ME,
     'f"cx {name[s]}, {name[t]};"', 'f"cx {name[t]}, {name[s]};"'),
    ("M07", "in place: the AND may go into an ancilla that holds one", ME,
     "idle = [s for s in ancillas if s not in live and s not in qs]", "idle = [s for s in ancillas if s not in qs]"),
    ("M08", "in place: the erasure acts on the data qubit", ME,
     "+ erase(a, b, s)", "+ erase(a, b, t)"),
    ("M09", "in place: the AND reads the data qubit for a control", ME,
     'out += [f"ccx {name[a]}, {name[b]}, {name[s]};"', 'out += [f"ccx {name[a]}, {name[t]}, {name[s]};"'),
    ("M10", "a computed AND is not marked as held", ME,
     "                live.add(t)\n                out.append(line)", "                out.append(line)"),
    ("M11", "an erased AND stays marked as held", ME,
     "                live.discard(t)\n                out += erase(a, b, t)", "                out += erase(a, b, t)"),
    ("M12", "erasure register one bit short", ME,
     'f"bit[{len(ancillas)}] {register};"', 'f"bit[{len(ancillas) - 1}] {register};"'),
    ("M13", "in place: always the ancilla free first (another valid choice of spare)", ME,
     "fits = [s for s in idle if free[s] <= ready]", "fits = []"),
    ("M14", "Ch. 2: the last workspace qubit not taken as an ancilla", B2,
     "qc, qasm3.dumps(qc), built.instance.work)", "qc, qasm3.dumps(qc), built.instance.work[:-1])"),
    ("M15", "Ch. 2: measured T count with 7 T per AND", C2,
     '    t = toffoli_t(c["n_toffoli"], "and") + c["n_rot"] * c_t + c["n_t_fixed"]',
     '    t = toffoli_t(c["n_toffoli"], "textbook") + c["n_rot"] * c_t + c["n_t_fixed"]'),
    ("M16", "Ch. 4: the signal qubit not taken as an ancilla", B4,
     'if r.name in ("work", "sig") for q in r]', 'if r.name in ("work",) for q in r]'),
    ("M17", "Ch. 5: the first workspace qubit taken as a link qubit", B5,
     'return list(range(LINK_QUBITS * qc.metadata["n_links"], qc.num_qubits))',
     'return list(range(LINK_QUBITS * qc.metadata["n_links"] + 1, qc.num_qubits))'),
]

COPY = ("circuits", "estimates", "applications/ch02_neutrino_nucleus")


def check() -> int:
    bad = 0
    for mid, _, path, old, new in M:
        n = open(os.path.join(REPO, path)).read().count(old)
        if n != 1:
            print(f"{mid}: the edit matches {n} times in {path}")
            bad += 1
    print(f"{len(M)} mutants, {bad} edits that do not match")
    return bad


def make(out: str) -> None:
    if os.path.abspath(out).startswith(REPO + os.sep):
        raise SystemExit("the output folder must be outside the repository")
    ignore = shutil.ignore_patterns("__pycache__", "*.pyc", "measured_mutations", "mutations", "review2")
    for mid, what, path, old, new in [("M00", "unmutated", None, None, None)] + M:
        d = os.path.join(out, mid)
        for sub in COPY:
            shutil.copytree(os.path.join(REPO, sub), os.path.join(d, sub), ignore=ignore)
        os.makedirs(os.path.join(d, "qac"))
        for f in ("__init__.py", "logical.py"):
            shutil.copy(os.path.join(REPO, "qac", f), os.path.join(d, "qac", f))
        if path:
            p = os.path.join(d, path)
            text = open(p).read()
            assert text.count(old) == 1, mid
            open(p, "w").write(text.replace(old, new))
        open(os.path.join(d, "MUTANT"), "w").write(f"{mid}\t{what}\t{path or '-'}\n")


if __name__ == "__main__":
    if sys.argv[1:] == ["--check"]:
        sys.exit(1 if check() else 0)
    make(sys.argv[1])
