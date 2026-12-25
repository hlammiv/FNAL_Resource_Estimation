"""Run wmcq for one case and store its lines. Usage: run_q.py binary trialdir tag trial key=value ...
trial: c12ref, c12b1 or he4_L{L} (the trial files of ../c12_step_study/make_trials.py).
Writes mc_runs/tag.jsonl (the command line first, then the raw lines of wmcq)."""
import json
import os
import subprocess
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "c12_step_study"))
import mc_tools as mt
binary, tdir, tag, trial = sys.argv[1:5]; kw = dict(a.split("=") for a in sys.argv[5:])
n = {"c12": 3, "be8": 2, "he4": 1}[trial[:3]]; K = os.path.getsize(os.path.join(tdir, trial + ".coef")) // 8
a = dict(L=8, n=n, K=K, orb=os.path.join(tdir, trial + ".orb"), coef=os.path.join(tdir, trial + ".coef"), Ns=64)
a.update(kw)
if n == 1 and "Ns" not in kw:
    a["Ns"] = int(a["L"]) ** 3
cmd = [binary] + mt.model_args() + [f"{k}={v}" for k, v in a.items()]
out = subprocess.run(cmd, capture_output=True, text=True).stdout
os.makedirs(os.path.join(HERE, "mc_runs"), exist_ok=True)
short = [c if "=" not in c or not c.split("=")[1].startswith(("/", ".")) else c.split("=")[0] + "=" + os.path.basename(c) for c in cmd[1:]]
with open(os.path.join(HERE, "mc_runs", tag + ".jsonl"), "w") as f:
    f.write(json.dumps(dict(kind="command", tag=tag, trial=trial, args=short)) + "\n")
    f.write(out)
print(tag, "done", len(out.splitlines()), "lines")
