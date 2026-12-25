"""Combined count of ../c12_circuit with the step of this study and nothing else changed.

Writes inputs/c12_target_inputs.json (the committed inputs of ../c12_target_study with the dt entry replaced by step_result.json) and
calls ../c12_circuit/c12_circuit_counts.py on that folder. That script writes its output next to itself, so its output folder is
redirected here before the call. The committed files of ../c12_circuit are checked to be unchanged afterwards.
Three passes. 'inputs': dt = [central, unfavorable, favorable] of this study, so that the count script's 'unfavorable ends' row moves the
step together with the gap and the overlap, as in the committed table. 'inputs_step_unfavorable' and 'inputs_step_favorable': all three dt
entries set to one end, so that the 'central' row of that pass is the central case with only the step moved.
Usage: rerun_counts.py [check]   'check' runs the committed inputs unchanged instead (must reproduce ../c12_circuit numbers).
Writes c12_circuit_counts_target.json (full output of the count script for 'inputs'), counts_step.json (the rows quoted in the README)
and the three input folders.
"""
import hashlib
import json
import os
import shutil
import sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); TS = os.path.join(HERE, "..", "c12_target_study"); CC = os.path.join(HERE, "..", "c12_circuit")
check = len(sys.argv) > 1 and sys.argv[1] == "check"
committed = [os.path.join(CC, f) for f in sorted(os.listdir(CC)) if f.endswith(".json")]
md5 = lambda f: hashlib.md5(open(f, "rb").read()).hexdigest()           # noqa: E731
before = {f: md5(f) for f in committed}
old = json.load(open(os.path.join(TS, "c12_target_inputs.json")))
sys.path.insert(0, CC)
import c12_circuit_counts as cc                                         # noqa: E402
KEYS = ("LQ", "T_step", "T_shot", "T_expected", "first_d", "campaign_yr", "filter_steps", "eps_l")


def one(name, dt, keep):
    """Run the count script on a copy of the committed inputs with the dt entry replaced. Returns (inputs, full output)."""
    folder = os.path.join(HERE, name); os.makedirs(folder, exist_ok=True); inp = dict(old)
    if dt is not None:
        inp["dt"] = list(dt)
        inp["_note"] = old["_note"] + ". dt replaced by step_result.json of c12_step_study, everything else as in ../c12_target_study/c12_target_inputs.json"
    json.dump(inp, open(os.path.join(folder, "c12_target_inputs.json"), "w"), indent=1)
    shutil.copy(os.path.join(TS, "reference_orbitals_A12.npy"), folder)
    cc.HERE = folder                                                    # used by the count script only for its output path
    sys.argv = ["c12_circuit_counts.py", os.path.join(TS, "hamiltonian.json"), folder]
    cc.main()
    produced = os.path.join(folder, "c12_circuit_counts_target.json"); r = json.load(open(produced))
    if keep:
        shutil.move(produced, os.path.join(HERE, "c12_circuit_counts_target.json"))
    else:
        os.remove(produced)
    os.remove(os.path.join(folder, "reference_orbitals_A12.npy"))
    return inp, r


def rows_of(r):
    rows = {}
    for point in ("best", "compact", "best, one gate per qubit and layer"):
        for case, v in r["table"][point].items():
            rows[f"{point} | {case}"] = {k: v[k] for k in KEYS}
    for case, v in r["hand_table"].items():
        rows[f"hand count | {case}"] = {k: v[k] for k in KEYS}
    return rows


if check:
    inp, r = one("inputs_check", None, False); rows = rows_of(r); out = dict(inputs=inp, rows=rows)
else:
    res = json.load(open(os.path.join(HERE, "step_result.json")))["dt"]; c, u, f = res["central"], res["unfavorable"], res["favorable"]
    inp, r = one("inputs", [c, u, f], True); rows = rows_of(r)
    inp_u, r_u = one("inputs_step_unfavorable", [u, u, u], False); inp_f, r_f = one("inputs_step_favorable", [f, f, f], False)
    rows["best | central, unfavorable step only"] = rows_of(r_u)["best | central"]; rows["best | central, favorable step only"] = rows_of(r_f)["best | central"]
    out = dict(inputs=inp, previous_dt=old["dt"], rows=rows)
assert all(md5(f) == before[f] for f in committed), "a committed file of ../c12_circuit changed"
if not check:
    json.dump(out, open(os.path.join(HERE, "counts_step.json"), "w"), indent=1)
for k, v in rows.items():
    if k.startswith("best |"):
        print(f"{k:40s} T/shot {v['T_shot']:.3g} first {v['first_d']:.2f} d campaign {v['campaign_yr']:.3f} yr filter steps {v['filter_steps']}")
