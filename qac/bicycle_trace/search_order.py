"""Local search for a qubit order of the Ch. 3 rotation list that lowers the number of modules a
rotation touches. Proxy objective only: sum over rotations of modules touched. The result is then
recompiled with the tool by trace.py --perm. usage: search_order.py <pbc.jsonl> <out perm.json> <seed>"""
import sys, json, numpy as np, time
src, out, seed = sys.argv[1], sys.argv[2], int(sys.argv[3])
rng = np.random.default_rng(seed)
rows = {}
with open(src) as f:
    for line in f:
        (kind, body), = json.loads(line).items()
        key = "".join("0" if c == "I" else "1" for c in body["basis"])
        rows[key] = rows.get(key, 0) + 1
keys = list(rows); mult = np.array([rows[k] for k in keys], dtype=np.int64)
S = np.array([[c == "1" for c in k] for k in keys], dtype=np.int16)          # distinct supports x qubits
nq = S.shape[1]; n = -(-nq // 11); slots = n * 11
S = np.concatenate([S, np.zeros((S.shape[0], slots - nq), dtype=np.int16)], axis=1)   # idle slots as empty qubits
print("distinct supports", len(keys), "rotations", int(mult.sum()), "slots", slots, flush=True)
def counts(pos):
    return np.stack([S[:, pos[11 * b:11 * b + 11]].sum(1) for b in range(n)], axis=1)
def objective(cnt):
    return int(((cnt > 0).sum(1) * mult).sum())
def climb(pos):
    cnt = counts(pos); best = objective(cnt)
    for sweep in range(40):
        improved = 0
        pairs = [(i, j) for i in range(slots) for j in range(i + 1, slots) if i // 11 != j // 11]
        rng.shuffle(pairs)
        for i, j in pairs:
            a, b = i // 11, j // 11
            d = S[:, pos[j]] - S[:, pos[i]]
            na, nb = cnt[:, a] + d, cnt[:, b] - d
            delta = int((((na > 0).astype(np.int8) - (cnt[:, a] > 0) + (nb > 0).astype(np.int8) - (cnt[:, b] > 0)) * mult).sum())
            if delta < 0:
                cnt[:, a], cnt[:, b] = na, nb
                pos[i], pos[j] = pos[j], pos[i]
                best += delta; improved += 1
        if improved == 0: break
    assert best == objective(counts(pos))
    return best
results = []
pos = np.arange(slots)
print("file order: modules touched per rotation %.3f" % (objective(counts(pos)) / mult.sum()), flush=True)
b = climb(pos); results.append((b, pos.copy(), "file order")); print("from the file order: %.3f" % (b / mult.sum()), flush=True)
for r in range(int(sys.argv[4]) if len(sys.argv) > 4 else 0):
    pos = rng.permutation(slots)
    start = objective(counts(pos))
    b = climb(pos); results.append((b, pos.copy(), f"random start {r}"))
    print("random start %d: %.3f -> %.3f" % (r, start / mult.sum(), b / mult.sum()), flush=True)
best, pos, label = min(results, key=lambda t: t[0])
print("best:", label, "%.3f" % (best / mult.sum()))
json.dump({"slot_to_qubit": [int(p) if p < nq else None for p in pos], "modules_touched_per_rotation": best / int(mult.sum()), "from": label,
           "all": [[t[2], t[0] / int(mult.sum())] for t in results]}, open(out, "w"))
