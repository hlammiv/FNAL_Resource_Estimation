"""The reproduction scripts before the ruling of 2026-12-20 (4 T per AND gate).

A reproduction run before the ruling keeps the script it was run with. That script folds the
counts at 7 T per Toffoli and differs from the script of today in nothing else. `before_ruling`
turns the text of today's script back into the text of that script, so a test can check that the
two differ only in the fold.
"""

import hashlib
import json
import re

FOLD_BLOCK = re.compile(
    r"T_PER_AND = 4 +# the source's fold: a Toffoli is an AND gate into a fresh ancilla\n"
    r" +# at 4 T \(ruling of 2026-12-20\)\. A tool sees no erasure by measurement\n"
    r" +# in a Toffoli of the file, so every Toffoli is folded at 4 T\n"
    r"(QISKIT_CCX_T = 7 +# T gates of Qiskit's own decomposition of a ccx, checked below\n)?")


def before_ruling(text: str) -> str:
    text, n = FOLD_BLOCK.subn("T_PER_TOFFOLI = 7                    # the source's convention for a Toffoli\n", text)
    assert n == 1
    text = text.replace("    fixed = QISKIT_CCX_T * toffoli + t_count     # the lowering writes each ccx as seven T gates\n",
                        "    fixed = T_PER_TOFFOLI * toffoli + t_count\n")
    text = text.replace("T_PER_AND", "T_PER_TOFFOLI").replace("QISKIT_CCX_T", "T_PER_TOFFOLI")
    return text.replace('"4 T per Toffoli (AND gate) + explicit', '"7 T per Toffoli + explicit')


def folded_at_and(results: dict) -> bool:
    return results["derived"]["hard_operations_convention"].startswith("4 T per Toffoli")


def t_per_toffoli(results: dict) -> int:
    """The T gates per Toffoli of the fold in a results.json."""
    return 4 if folded_at_and(results) else 7


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def check_script(directory, today, older=()) -> None:
    """The script of a reproduction directory is the one run.json pins, if there is one. A run
    with the fold of today has today's script. A run made before the ruling has today's script
    less the fold, or one of the `older` checksums. A directory without a run has today's."""
    script = (directory / "reproduce.py").read_bytes()
    now = today.read_bytes()
    run = directory / "run.json"
    if not run.exists():
        assert script == now
        return
    assert sha(script) == json.loads(run.read_text())["entrypoint_sha256"]
    if folded_at_and(json.loads((directory / "results.json").read_text())):
        assert script == now
    else:
        assert script == before_ruling(now.decode("utf-8")).encode("utf-8") or sha(script) in older


# AND gates of a measured file that act in place on a data qubit: the AND goes into an idle
# ancilla, a CNOT copies it onto the data qubit, and a measurement erases the ancilla. In the
# unitary file each stays one Toffoli gate on the data qubit, so the unitary file has a second
# Toffoli gate only for the other measured erasures (counts.json, measured, rewritten).
IN_PLACE_ANDS = {"logdet-staggered-lamm-2026": 672, "su2-bt-2p1d-transport-lamm-2026": 8064}
