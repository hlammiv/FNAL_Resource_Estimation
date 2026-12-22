# Bicycle trace

The scripts behind `qac/side_runs.json` "bicycle" / "trace". They feed the circuit of a record to IBM's
`bicycle_compiler` exactly as the reproduction `tour-de-gross-2026-12` does (`qac/reproduce_bicycle.py`),
and attribute every compiled instruction to the input line (one Pauli rotation or measurement) and to the
module it acts on. The reproduction reports totals only. The trace says where the in-module measurements
and the timesteps come from.

## Inputs

- The circuit and accuracy of each record: `qac/claims/<slug>/reproductions/tour-de-gross-2026-12/`
  (`circuit.qasm`, and the gridsynth accuracy from `results.json`). `QAC_CLAIMS_DIR` overrides the claims folder.
- `bicycle_compiler` and `bicycle_numerics` on `PATH`, built as `qac/reproduce_bicycle.py` says, and
  `BICYCLE_TABLES`, the folder that holds `table_two-gross`. Without it the compiler rebuilds its table on every call.
- `BICYCLE_PYTHON`: a Python with the reproduction's pinned requirements (qiskit, numpy). Default `python3`.

## Scripts

| file | what it does |
|---|---|
| `run_trace.sh <work dir> [slug ...]` | the whole run of 2026-12-19, writing into `<work dir>/{circuits,out,logs}` |
| `mk_pbc.py` | stage 1: the circuit as the rotation list the reproduction gives the compiler (functions of `reproduce_bicycle.py`) |
| `trace.py` | stage 2: compiles the list and attributes each instruction to (line, module). Writes `<prefix>.json`, `.npz`, `.patterns.json`. `--perm` permutes the qubits first |
| `busy.py` | instructions and busy timesteps per module (Ch. 3 only) |
| `tg_1e-3_t0.toml` | the two-gross 1e-3 timing model with zero injection time, for `bicycle_numerics` |
| `byblock.py` | rotations of each `// block` of the Ch. 3 file, with weight, modules touched and time share |
| `weights.py` | Pauli support of the rotations by register |
| `mk_perms.py`, `search_order.py` | the nine qubit orders of the Ch. 3 list: reversed, three random, three register orders, and a local search on modules touched |
| `trace_numbers.py <new> <old>` | the figures of `side_runs.json` from the `out/` folder of this run (`new`) and the `*.trace.json` of the four records whose circuits did not change (`old`, from the trace before the ruling of 2026-12-19, made with the same `trace.py`) |

## Fields of side_runs.json it produces

- `records.<slug>`: `lines`, `sum_pauli_weight`, `sum_modules_touched`, `in_module_on_touched`,
  `in_module_measurements` (from `<slug>.trace.json`).
- `he4-dipole-hadamard-lamm-2026`: `lines_touching_module` and `busiest_module` (trace), `busiest_module_busy_timesteps`
  (`busy.py`), `timesteps_1e-3`, `timesteps_1e-4`, `timesteps_zero_injection` (`bicycle_numerics` with the three
  models), `erase_block` (`byblock.py`, block `load.s5.erase`).
- `qubit_orders.<order>`: `in_module_measurements`, `timesteps_1e-3`, `timesteps_1e-4` (`trace.py --perm`).

The Ch. 5 circuit was rebuilt with a second-order step on 2026-12-22. Its `records` entry is from
`run_trace.sh <work dir> su2-bt-2p1d-transport-lamm-2026` on the new unitary file, read off
`<slug>.trace.json` as `trace_numbers.py` does.

On one core, `mk_pbc.py` took 3 to 9 minutes per record and `trace.py` under a minute. The 30-start
search is the longest step. The outputs (`.npz`, `.jsonl`) are not in the repository.
