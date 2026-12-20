"""Stage 1 of the trace: the circuit as the Pauli-rotation list the reproduction gives the compiler.
Uses the functions of the record's own reproduce.py, which is qac/reproduce_bicycle.py.
usage: mk_pbc.py <circuit.qasm> <out pbc.jsonl>"""
import sys, time, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))   # qac/
import reproduce_bicycle as repro
t0 = time.time()
src, out = Path(sys.argv[1]), Path(sys.argv[2])
circuit = repro.load(src.read_text(encoding="utf-8"))
ops = circuit.count_ops()
flat, pbc = repro.pauli_rotations(circuit)
kinds = repro.write_lines(pbc, out)
names = []
for reg in circuit.qregs:
    names += [f"{reg.name}[{i}]" for i in range(reg.size)]
meta = {"num_qubits": circuit.num_qubits, "ops": {k: int(v) for k, v in ops.items()}, "kinds": kinds,
        "qubit_names": names, "seconds": round(time.time() - t0, 1)}
Path(str(out) + ".meta.json").write_text(json.dumps(meta))
print(json.dumps({k: v for k, v in meta.items() if k != "qubit_names"}))
