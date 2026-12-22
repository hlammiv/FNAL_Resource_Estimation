"""The 2028 state-preparation load re-counted with the published improvement of its isometry, as a record.

Card R4-ch03-L01, accepted option "Re-count the load in the model first", 2026-12-21.

Reference, read in its arXiv source (v2) on 2026-12-21: F. Rupprecht and S. Woelk, "Sparse quantum state
preparation with improved Toffoli cost", arXiv:2601.09388, Quantum 10, 2208 (2026). Its Table 1 lists the
isometry of arXiv:2310.18410, the load this chapter built, at 2s(ceil(log2 s) - 1) + s~ Toffolis and
n + 5 ceil(log2 s) - 3 qubits, and its own at the bound of Eq. (1), about 2s, with ceil(log2 s) - 1 ancillae.

What this script does. It calls estimates.ch03_mu2e_0nubb.load_recount_rw, which keeps step 1 of the built
load and replaces steps 2 to 6 by the bound, and writes load_recount_rw.json beside the built values.

What it does not do. It does not change the 2028 headline or any exported value. The headline is the walked
count of the built circuit (ruling 2026-12-19, R3). The published isometry is a different circuit. It puts the
dense state on index qubits inside the system register, it has no index register outside the modes and no
identifier, and a classical tableau algorithm compiles it for each state. The reference gives a worst-case
Toffoli bound and a qubit count. It gives no depth, thus the T-depth, the measurement layers and the wall
time of the 2028 benchmark cannot be re-counted from it. Adopting the bound as the headline needs either that
circuit built for the 4He state or a ruling that the headline may be a bound.

Usage (repository root): python3 applications/ch03_mu2e_0nubb/load_recount/recount.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
from estimates import ch03_mu2e_0nubb as ch3  # noqa: E402

a = ch3.Assumptions()
rec = ch3.load_recount_rw(a)
r28 = ch3.model(a, "2028")
out = dict(card="R4-ch03-L01", date="2026-12-21",
           reference="arXiv:2601.09388v2, Quantum 10, 2208 (2026), Eq. (1) and Table 1",
           bound_at={str(d): ch3.rw_isometry_bound(d, rec["n_qubits"]) for d in (100, 600, 1978, 2801)},
           exported_headline_unchanged=dict(hard_ops=r28.hard_ops, d_break=r28.intermediates["d_break"]),
           record=rec)
(HERE / "load_recount_rw.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps({k: rec[k] for k in ("he4_t_per_shot_built", "he4_t_per_shot", "d_break", "li7_t_per_shot_built",
                                      "li7_t_per_shot", "li7_fid999_t_per_shot", "li7_fid999_fits",
                                      "register_by_rule", "register_built")}, indent=1))
print("step 1 over the full index space:", json.dumps(rec["step1_full_index_space"]))
