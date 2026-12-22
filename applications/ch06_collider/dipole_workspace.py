"""Clean workspace of one pure-gauge Trotter step of the two 2033 dipole rows, counted from groups.py.

Card R4-ch06-N08, 2026-12-21. The dipole registers, 995 LQ (static, Sigma(216x3) with H_I on 3^3) and 912 LQ
(light-like, 2O on 3x3x5), each hold dipole_n_anc = 100 ancillas. The chapter does not state the 100 for these
rows and the model carried it without a count. This script counts the ancillas the step needs from the ancilla
column of each primitive as estimates/groups.py records it (arxiv_2611_08161 Table 11 for Sigma(216x3), clean
ancillas. arxiv_2312_10285 and arxiv_2408_00075 for 2O, taken as printed). It changes nothing in the model. The
registers stay 995 and 912.

    python applications/ch06_collider/dipole_workspace.py            # print the count
    python applications/ch06_collider/dipole_workspace.py --write    # also store dipole_workspace.json

Counting rule. Primitives on different links reuse the same ancillas when they run one after another, so
the smallest workspace is that of the widest primitive. A primitive with synthesized rotations holds one more
qubit while a rotation is in flight (common.RUS_ANCILLA), unless the source's ancilla column already has it. Both
readings are given. The source actions are U_mul and fit inside.

What the script finds. One primitive at a time, the static step needs 18 to 19 clean ancillas (U_phi) and the
light-like step 4 to 5 (U_mul and U_FFT). The 100 ancillas hold 5 U_phi, 11 U_FFT or 20 U_mul of Sigma(216x3) at
once, and 25 U_mul or U_FFT of 2O. A whole electric layer at once would need 81 x 18 = 1458 and 135 x 4 = 540.
The T-depth of the dipole circuits is not analysed in the model, so the number of primitives that must run at
once for the wall times is not derived here.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from estimates import ch06_collider as m  # noqa: E402
from estimates.common import RUS_ANCILLA  # noqa: E402
from estimates.groups import GROUPS, MAGNETIC, PRIMCOST  # noqa: E402

OUT = Path(__file__).with_name("dipole_workspace.json")
CARD = "R4-ch06-N08"
DATE = "2026-12-21"


def step_primitives(group: str, ham: str, d: int) -> dict:
    """Primitives of one pure-gauge step with their multiplicity per link, as m.pure_gauge_step reads them."""
    g = GROUPS[group]
    mult = {p: PRIMCOST[ham][p](d) for p in MAGNETIC}
    mult[m.fourier_key(group)] = PRIMCOST[ham]["U_F"](d)
    if "U_phi" in g.primitives:
        mult["U_phi"] = g.phi_mult.get(ham, 1)
    return mult


def count_row(a, name: str, group: str, ham: str, dims: tuple, src_qubits: int) -> dict:
    g = GROUPS[group]
    d = len(dims)
    links = math.prod(dims) * d
    allowance = int(a.dipole_n_anc.value)
    prims = {}
    for p, k in step_primitives(group, ham, d).items():
        pc = g.primitives[p]
        rus = RUS_ANCILLA if pc.rot else 0
        prims[p] = {"per_link_per_step": k, "clean_ancillas": pc.ancilla, "rotations": pc.rot,
                    "with_rus_ancilla": pc.ancilla + rus, "at_once_in_allowance": allowance // pc.ancilla,
                    "every_link_at_once": links * pc.ancilla, "src": pc.src}
    peak = max(v["clean_ancillas"] for v in prims.values())
    peak_rus = max(v["with_rus_ancilla"] for v in prims.values())
    widest = [p for p, v in prims.items() if v["clean_ancillas"] == peak]
    gauge = g.link_qubits * links
    lq_model = gauge + allowance + src_qubits
    return {"row": name, "group": group, "hamiltonian": ham, "dims": list(dims), "links": links,
            "link_qubits": g.link_qubits, "gauge_register": gauge, "source_qubits": src_qubits,
            "primitives": prims, "widest_primitive": widest,
            "counted_workspace_one_primitive_at_a_time": [peak, peak_rus],
            "allowance_in_model": allowance, "register_in_model": lq_model,
            "register_at_counted_workspace_not_adopted": [gauge + src_qubits + peak, gauge + src_qubits + peak_rus],
            "spare_of_allowance": [allowance - peak_rus, allowance - peak]}


def derive() -> dict:
    a = m.Assumptions()
    i = m.model(a, "2033").intermediates
    static = count_row(a, "static dipole Im V", a.group_dipole_static.value, a.hamiltonian_dipole_static.value,
                       tuple(a.static_dims.value), int(a.static_src_qubits.value))
    light = count_row(a, "light-like dipole q-hat", "2O", a.hamiltonian.value, tuple(a.lightlike_dims.value),
                      int(a.lightlike_src_qubits.value))
    for row, key in ((static, "dipole_static"), (light, "dipole_lightlike")):
        if row["register_in_model"] != i[key]["lq"]:
            raise AssertionError("the register rebuilt here is not the model's")
    return {"card": CARD, "date": DATE,
            "command": "python applications/ch06_collider/dipole_workspace.py --write",
            "rus_ancilla": RUS_ANCILLA, "static": static, "lightlike": light}


def main(write: bool) -> None:
    out = derive()
    text = json.dumps(out, indent=1)
    print(text)
    if write:
        OUT.write_text(text + "\n")


if __name__ == "__main__":
    main("--write" in sys.argv[1:])
