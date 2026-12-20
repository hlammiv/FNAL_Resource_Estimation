"""Per module: the instructions the compiler emits on it and the time they occupy, for one rotation
list. usage: busy.py <pbc.jsonl> <accuracy>"""
import sys, json, subprocess, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # qac/
import reproduce_bicycle as repro                    # the compiler is found as the reproduction finds it
# bicycle_compiler on PATH; BICYCLE_TABLES names the directory of table_two-gross (as in reproduce_bicycle.py)
TABLE = os.path.join(os.environ["BICYCLE_TABLES"], "table_two-gross") if os.environ.get("BICYCLE_TABLES") else ""
src, acc = sys.argv[1], sys.argv[2]
nq = len(json.loads(open(src).readline()).popitem()[1]["basis"]); n = -(-nq // 11)
cmd = [repro.binary("bicycle_compiler"), "two-gross", "--accuracy", acc]
if os.path.exists(TABLE): cmd += ["--measurement-table", TABLE]   # else the compiler rebuilds it
proc = subprocess.Popen(cmd, stdin=open(src, "rb"), stdout=subprocess.PIPE, env=dict(os.environ, RUST_LOG="error"))
cnt = np.zeros((n, 4), dtype=np.int64)       # M, A instructions, J, T
col = {"Measure": 0, "Automorphism": 1, "JointMeasure": 2, "TGate": 3}
for raw in proc.stdout:
    for op in json.loads(raw):
        for b, ins in op:
            cnt[b, col[next(iter(ins))]] += 1
proc.wait()
print("module  M  A_instr  J  T  busy timesteps without T  (M*216 + A*24 + J*216)")
for b in range(n):
    busy = cnt[b, 0] * 216 + cnt[b, 1] * 24 + cnt[b, 2] * 216
    print(b, cnt[b].tolist(), int(busy))
print("totals", cnt.sum(0).tolist(), "(J counted once per module of the pair)")
