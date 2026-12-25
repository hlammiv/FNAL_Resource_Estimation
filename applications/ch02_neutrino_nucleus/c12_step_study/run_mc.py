"""Run wmc for one case and store its lines. Usage: run_mc.py binary trialdir tag trial key=value ...
trial: c12ref, c12b1, be8b1 or he4_L{L} (see make_trials.py). Writes mc_runs/tag.jsonl (raw lines, the command line first)."""
import json
import os
import subprocess
import sys
import mc_tools as mt
import model as md
binary, tdir, tag, trial = sys.argv[1:5]; kw = dict(a.split("=") for a in sys.argv[5:])
n = {"c12": 3, "be8": 2, "he4": 1}[trial[:3]]; K = os.path.getsize(os.path.join(tdir, trial + ".coef")) // 8
a = dict(L=8, n=n, K=K, orb=os.path.join(tdir, trial + ".orb"), coef=os.path.join(tdir, trial + ".coef"), Ns=64 if n > 1 else 512)
a.update(kw)
if n == 1 and "Ns" not in kw:
    a["Ns"] = int(a["L"]) ** 3
cmd = [binary] + mt.model_args() + [f"{k}={v}" for k, v in a.items()]
out = subprocess.run(cmd, capture_output=True, text=True).stdout
os.makedirs(os.path.join(md.HERE, "mc_runs"), exist_ok=True)
with open(os.path.join(md.HERE, "mc_runs", tag + ".jsonl"), "w") as f:
    f.write(json.dumps(dict(kind="command", tag=tag, trial=trial, args=[c if "=" not in c or not c.split("=")[1].startswith(("/", ".")) else c.split("=")[0] + "=" + os.path.basename(c) for c in cmd[1:]])) + "\n")
    f.write(out)
print(tag, "done", len(out.splitlines()), "lines")
