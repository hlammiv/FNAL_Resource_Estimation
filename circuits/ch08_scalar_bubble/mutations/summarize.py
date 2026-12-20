"""Parse a.log/b.log of each mutant into a record like mutation_rerun.json."""
import json, os, re, sys
D = sys.argv[1]
idx = json.load(open(os.path.join(D, "index.json")))
def parse(path):
    t = open(path).read() if os.path.exists(path) else ""
    r = {}
    for k in ("failed", "passed", "skipped", "error", "errors"):
        m = re.search(r"(\d+) " + k + r"\b", t.splitlines()[-2] if len(t.splitlines()) > 1 else "")
        r[k] = int(m.group(1)) if m else 0
    r["errors"] = r.pop("error") + r.pop("errors")
    fns = sorted({m.group(1) for m in re.finditer(r"^(?:FAILED|ERROR) \S*::(\w+)", t, re.M)})
    r["failing_test_functions"] = fns
    m = re.search(r"exit (\d+)\s*$", t)
    r["exit"] = int(m.group(1)) if m else None
    return r
out = []
for e in idx:
    d = os.path.join(D, e["id"])
    a, b = parse(os.path.join(d, "a.log")), parse(os.path.join(d, "b.log"))
    for k in ("regen_build", "regen_count"):
        t = open(os.path.join(d, k + ".log")).read() if os.path.exists(os.path.join(d, k + ".log")) else ""
        m = re.findall(r"exit (\d+)", t)
        b[k.replace("regen_", "") + "_py"] = "exit " + m[-1] if m else "missing"
    out.append(dict(e, exports_as_committed=a, exports_rewritten_by_the_mutant=b))
json.dump(out, sys.stdout, indent=1)
