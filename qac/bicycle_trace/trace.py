"""Stage 2 of the trace: compile a Pauli-rotation list with bicycle_compiler and attribute every
instruction of its output to (rotation, module). Writes <out>.npz and <out>.json.

usage: trace.py <pbc.jsonl> <out prefix> <accuracy> [--perm perm.json]
The optional permutation is a list p with new_basis[j] = old_basis[p[j]].
"""
import sys, json, subprocess, os, time
from collections import defaultdict
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # qac/
import reproduce_bicycle as repro                    # the compiler is found as the reproduction finds it
# bicycle_compiler on PATH; BICYCLE_TABLES names the directory of table_two-gross (as in reproduce_bicycle.py)
TABLE = os.path.join(os.environ["BICYCLE_TABLES"], "table_two-gross") if os.environ.get("BICYCLE_TABLES") else ""
# timing models in timesteps: (t_inj, in-module measurement, inter-module, automorphism instruction)
MODELS = {"1e-3": (2383, 216, 216, 24), "1e-4": (623, 216, 216, 24), "t0": (0, 216, 216, 24)}
GEN = {}
for x in range(6):
    for y in range(6):
        if (x, y) == (0, 0): g = 0
        elif (x, y) in ((1, 0), (0, 1), (5, 0), (0, 5)): g = 1
        elif (x, y) in ((3, 3), (0, 3), (3, 0)): g = 2
        elif x == 3 or y == 3: g = 1
        else: g = 2
        GEN[(x, y)] = g

def count_rotations(tok):
    """Rotations in the tokens that follow the uncompute measurement of a module. A rotation is
    M(p0) [A] M(L) [A'] M(p1). The optimizer may have removed M(p0) when it repeats the measurement
    before it, and removes both A when the automorphism is trivial. p0 and p1 act on the pivot only."""
    j, R, L = 0, 0, len(tok)
    def is_m(x): return x < L and tok[x][0] == "M"
    def is_a(x): return x < L and tok[x][0] == "A"
    while j < L:
        if is_m(j) and tok[j][1] == "I" and (is_a(j + 1) or (is_m(j + 1) and tok[j + 1][1] != "I")):
            j += 1                                   # M(p0) kept
        if is_a(j) and is_m(j + 1) and is_a(j + 2) and is_m(j + 3) and tok[j + 3][1] == "I":
            j += 4
        elif is_m(j) and tok[j][1] != "I" and is_m(j + 1) and tok[j + 1][1] == "I":
            j += 2
        else:
            return R, False
        R += 1
    return R, True

src, prefix, accuracy = sys.argv[1], sys.argv[2], sys.argv[3]
perm = None
if "--perm" in sys.argv:
    perm = json.load(open(sys.argv[sys.argv.index("--perm") + 1]))

t0 = time.time()
# ---- the input list
lines = []
with open(src) as f:
    for line in f:
        d = json.loads(line)
        (kind, body), = d.items()
        basis = body["basis"]
        if perm is not None:
            basis = [basis[p] if p is not None else "I" for p in perm]
            body["basis"] = basis
        lines.append((kind, "".join(basis), body.get("angle")))
        if perm is not None:
            pass
nq = len(lines[0][1])
n = -(-nq // 11)
N = len(lines)

if perm is not None:
    tmp = prefix + ".perm.pbc.jsonl"
    with open(tmp, "w") as out:
        for kind, basis, angle in lines:
            body = {"basis": list(basis)}
            if kind == "Rotation": body["angle"] = angle
            else: body["flip_result"] = False
            out.write(json.dumps({kind: body}, separators=(",", ":")) + "\n")
    feed = tmp
else:
    feed = src

cmd = [repro.binary("bicycle_compiler"), "two-gross", "--accuracy", accuracy]
if os.path.exists(TABLE): cmd += ["--measurement-table", TABLE]   # else the compiler rebuilds it
proc = subprocess.Popen(cmd, stdin=open(feed, "rb"), stdout=subprocess.PIPE, env=dict(os.environ, RUST_LOG="error"))

cols = ["is_rot", "weight", "k", "first", "last", "nT", "M", "Ainst", "Agen", "J", "sumR", "maxR", "Rlast",
        "M_touched", "M_untouched", "maxR_notlast", "parse_bad"]
A = {c: np.zeros(N, dtype=np.int32) for c in cols}
end = {m: np.zeros(N, dtype=np.int64) for m in MODELS}
times = {m: [0] * n for m in MODELS}
# pattern -> [count, set of R, sum M on block, sum Agen on block, min M, max M]
pat = {}
block_tot = np.zeros((n, 4), dtype=np.int64)   # per module: touched count, M, Agen, sumR
hist_k = defaultdict(int)
i = -1
for i, raw in enumerate(proc.stdout):
    chunk = json.loads(raw)
    kind, basis, angle = lines[i]
    blocks = [basis[11 * b:11 * b + 11].ljust(11, "I") for b in range(n)]
    touched = [b for b in range(n) if blocks[b] != "IIIIIIIIIII"]
    A["is_rot"][i] = kind == "Rotation"
    A["weight"][i] = nq - basis.count("I")
    A["k"][i] = len(touched)
    A["first"][i] = touched[0] if touched else n - 1
    A["last"][i] = touched[-1] if touched else n - 1
    per = [[] for _ in range(n)]          # per module, the sequence of tokens
    nT = J = 0
    for op in chunk:
        b0, ins0 = op[0]
        (name, data), = ins0.items()
        if name == "JointMeasure":
            J += 1
            for b, _ in op: per[b].append(("J", None))
            for m, (ti, tm, tj, ta) in MODELS.items():
                tt = times[m]; mx = max(tt[b] for b, _ in op)
                for b, _ in op: tt[b] = mx + tj
        else:
            if name == "TGate":
                nT += 1; per[b0].append(("T", None)); k = 0
            elif name == "Measure":
                per[b0].append(("M", data["p7"])); k = 1
            elif name == "Automorphism":
                per[b0].append(("A", GEN[(data["x"], data["y"])])); k = 3
            else:
                raise SystemExit(f"unknown instruction {name}")
            for m, mod in MODELS.items():
                times[m][b0] += mod[k]
    for m in MODELS:
        end[m][i] = max(times[m])
    A["nT"][i] = nT; A["J"][i] = J
    Mt = Mu = Ai = Ag = sumR = maxR = maxRn = 0
    bad = 0
    for b in range(n):
        seq = per[b]
        mb = sum(1 for t in seq if t[0] == "M")
        if blocks[b] == "IIIIIIIIIII":
            Mu += mb
            if any(t[0] == "A" for t in seq): bad += 1
            continue
        ab = sum(1 for t in seq if t[0] == "A"); gb = sum(t[1] for t in seq if t[0] == "A")
        # post section: after the last J or T on the module comes the uncompute measurement, then the
        # reversed rotations. A rotation is [M, (A), M, (A), M]; its middle M is flanked by A, or has p7 != I.
        cut = max(j for j, t in enumerate(seq) if t[0] in ("J", "T")) if any(t[0] in ("J", "T") for t in seq) else None
        if cut is None:
            # single-module machine without T: cannot happen for a rotation
            bad += 1; R = 0
        else:
            post = seq[cut + 1:]
            R, ok = count_rotations(post[1:]) if post and post[0][0] == "M" else (0, False)
            if not ok: bad += 1
        Mt += mb; Ai += ab; Ag += gb; sumR += R
        if R > maxR: maxR = R
        if b == n - 1: A["Rlast"][i] = R
        elif R > maxRn: maxRn = R
        key = blocks[b] + ("*" if b == n - 1 else "")
        e = pat.get(key)
        if e is None:
            pat[key] = [1, {R}, mb, gb, mb, mb]
        else:
            e[0] += 1; e[1].add(R); e[2] += mb; e[3] += gb
            if mb < e[4]: e[4] = mb
            if mb > e[5]: e[5] = mb
        block_tot[b] += (1, mb, gb, R)
    A["M"][i] = Mt + Mu; A["M_touched"][i] = Mt; A["M_untouched"][i] = Mu
    A["Ainst"][i] = Ai; A["Agen"][i] = Ag; A["sumR"][i] = sumR; A["maxR"][i] = maxR
    A["maxR_notlast"][i] = maxRn; A["parse_bad"][i] = bad
rc = proc.wait()
if rc != 0 or i + 1 != N:
    raise SystemExit(f"compiler rc={rc}, {i + 1} chunks for {N} lines")

np.savez_compressed(prefix + ".npz", **A, **{"end_" + m: v for m, v in end.items()}, block_tot=block_tot)
rot = A["is_rot"] == 1
def tot(c): return int(A[c].sum())
ambiguous = {k: sorted(v[1]) for k, v in pat.items() if len(v[1]) > 1}
summary = {
    "source": src, "accuracy": accuracy, "permuted": perm is not None, "qubits": nq, "modules": n, "lines": N,
    "rotations": int(rot.sum()), "measurements_ppm": int((~rot).sum()),
    "totals": {"t_injections": tot("nT"), "in_module_measurements": tot("M"), "inter_module_measurements": tot("J"),
               "automorphisms": tot("Agen"), "automorphism_instructions": tot("Ainst"),
               "in_module_on_touched": tot("M_touched"), "in_module_on_untouched": tot("M_untouched"),
               "sum_R": tot("sumR"), "touched_modules": tot("k")},
    "model": {"measures_no_dedup": int((3 * A["k"] + 6 * A["sumR"] + 2 * (n - A["k"])).sum()),
              "measures_touched_no_dedup": int((3 * A["k"] + 6 * A["sumR"]).sum()),
              "joint": int((n - 1 - A["first"])[rot].sum() + (A["last"] - A["first"])[~rot].sum())},
    "timesteps": {m: int(end[m][-1]) for m in MODELS},
    "means_per_line": {c: float(A[c].mean()) for c in cols},
    "hist_k": np.bincount(A["k"], minlength=n + 1).tolist(),
    "hist_first": np.bincount(A["first"], minlength=n).tolist(),
    "hist_maxR": np.bincount(A["maxR"]).tolist(),
    "hist_maxR_notlast": np.bincount(A["maxR_notlast"]).tolist(),
    "hist_sumR": np.bincount(A["sumR"]).tolist(),
    "hist_weight_q": np.percentile(A["weight"], [0, 10, 25, 50, 75, 90, 100]).tolist(),
    "block_tot": block_tot.tolist(),
    "distinct_patterns": len(pat), "patterns_with_ambiguous_R": len(ambiguous), "parse_bad": tot("parse_bad"),
    "seconds": round(time.time() - t0, 1),
}
# R against in-module weight of the pattern, weighted by occurrences
byw = defaultdict(lambda: [0, 0, 0, 0])
for k, v in pat.items():
    w = 11 - k.rstrip("*").count("I")
    e = byw[w]; e[0] += v[0]; e[1] += v[0] * min(v[1]); e[2] += v[2]; e[3] += v[3]
summary["by_in_module_weight"] = {str(w): {"occurrences": e[0], "mean_R": e[1] / e[0], "mean_M": e[2] / e[0], "mean_Agen": e[3] / e[0]}
                                  for w, e in sorted(byw.items())}
json.dump(summary, open(prefix + ".json", "w"), indent=1)
json.dump({k: [v[0], sorted(v[1]), v[2], v[3], v[4], v[5]] for k, v in pat.items()}, open(prefix + ".patterns.json", "w"))
print(json.dumps({k: summary[k] for k in ("qubits", "modules", "lines", "totals", "model", "timesteps", "distinct_patterns", "patterns_with_ambiguous_R", "parse_bad", "seconds")}, indent=1))
