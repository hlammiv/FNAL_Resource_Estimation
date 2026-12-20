"""Qubit orders of the Ch. 3 rotation list (106 qubits) for trace.py --perm, written to out/ of the work folder."""
import json, random
n = 106
json.dump(list(range(n))[::-1], open("out/perm_reversed.json", "w"))
for seed in (1, 2, 3):
    p = list(range(n)); random.Random(seed).shuffle(p)
    json.dump(p, open(f"out/perm_random{seed}.json", "w"))
# registers in another order: sys 0-39, enum 40-49, pool 50-86, fou 87-99, test 100, addr 101-105
reg = {"sys": list(range(0, 40)), "enum": list(range(40, 50)), "pool": list(range(50, 87)), "fou": list(range(87, 100)),
       "test": [100], "addr": list(range(101, 106))}
for name, order in (("pool_first", ["pool", "enum", "sys", "fou", "test", "addr"]),
                    ("sys_last", ["enum", "pool", "fou", "test", "addr", "sys"]),
                    ("addr_first", ["addr", "test", "fou", "enum", "pool", "sys"])):
    json.dump(sum((reg[r] for r in order), []), open(f"out/perm_{name}.json", "w"))
