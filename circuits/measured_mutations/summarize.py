"""Rows of the mutation run: python3 summarize.py <mutants dir>. A mutant is caught in (b) when a regeneration
stops or a test fails after the files were rewritten with the mutated code, and in (a) when a test fails on the
files as committed."""
import json
import os
import sys

CIRCUITS = ("ch02_four_nucleon", "ch04_logdet_staggered", "ch05_bt_link_step")


def failed(path):
    if not os.path.exists(path):
        return None
    lines = open(path).read().strip().splitlines()
    return lines[-1] != "exit 0" if lines else True


rows = []
root = sys.argv[1]
for mid in sorted(os.listdir(root)):
    d = os.path.join(root, mid)
    if not os.path.exists(os.path.join(d, "MUTANT")):
        continue
    _, what, path = open(os.path.join(d, "MUTANT")).read().rstrip("\n").split("\t")
    a = {c: failed(os.path.join(d, f"a_{c}.log")) for c in CIRCUITS}
    regen = {c: failed(os.path.join(d, f"regen_{c[:4]}.log")) for c in CIRCUITS}
    b = {c: failed(os.path.join(d, f"b_{c}.log")) for c in CIRCUITS}
    rows.append(dict(id=mid, what=what, file=path, a_failed=a, regeneration_failed=regen, b_failed=b,
                     caught_a=any(a.values()), caught_b=any(regen.values()) or any(b.values())))
print(json.dumps(rows, indent=1))
