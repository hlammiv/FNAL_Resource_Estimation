# Records for the QAC claims registry

This directory prepares four of the report's 2028 benchmarks as records for the
[claims registry](https://github.com/QuantumApplicationsCenter/qac-claims) of the Quantum
Applications Center (QAC) at UW-Madison. A record states what a source claims, lists the figures it
reports, and holds a reproduction that anyone can rerun. The four benchmarks are those with an
explicit gate-level circuit under `circuits/`. Nothing here has been submitted to QAC.

## The four records

| record | chapter | circuit file | steps |
|---|---|---|---|
| `su2-bt-2p1d-transport-lamm-2026` | 5 | `circuits/ch05_bt_link_step/bt_4x4_full_benchmark_6steps.qasm` | 6 Trotter steps |
| `four-nucleon-correlator-lamm-2026` | 2 | `circuits/ch02_four_nucleon/ch02_3x3x3_steps6_re_p0p0.qasm3` | 6 evolution steps |
| `scalar-de-sitter-step-lamm-2026` | 7 | `circuits/ch07_scalar_ds_step/ch07_scalar_ds_step_4x4x4_K8.qasm` | 1 time step |
| `logdet-staggered-lamm-2026` | 4 | `circuits/ch04_logdet_staggered/logdet_4x4x4x4_d84_literal.qasm` | polynomial of degree 84 |

Each record has five reproductions. In all of them the circuit file is the only input. Three run
a tool that counts the logical resources itself, one compiles a logical schedule, and one applies
published tables.

- `qdk-2026-12` uses the resource estimator of the [QDK](https://github.com/microsoft/qdk) at the
  version QAC pins. Its first two scenarios are those of QAC's FeMoCo record. Four further scenarios
  change the hardware: magic state cultivation, a neutral-atom array, Majorana qubits, and a slow
  clock at a lower error rate.
- `qlx-2026-12` uses CUDA-Q Logical (QLX), which schedules the circuit gate by gate on a surface-code
  device with the ten factories the report assumes. It runs inside NVIDIA's alpha container image,
  which is not in this repository. The image id is recorded in each `results.json`. Two further
  scenarios put the device on a neutral-atom array with CCZ states from tricycle-code blocks, one of
  them with erasure conversion.
- `tour-de-gross-2026-12` uses IBM's public
  [compiler](https://github.com/qiskit-community/bicycle-architecture-compiler) for the bicycle
  architecture of Yoder et al. (arXiv:2506.03094), after Qiskit has rewritten the circuit as Pauli
  rotations. The code is the two-gross code at two physical error rates. The compiler is built from
  source and is not in this repository. The commit is recorded in each `results.json`.
- `pbc-2026-12` uses the open compiler of Anand et al. (arXiv:2612.14103) for Pauli-based
  computation on QLDPC codes. It lowers the circuit with gridsynth, rewrites it as Pauli product
  measurements and schedules them against a supply of magic states. Its last stage, which sizes
  the code-surgery space, is not run, so it gives T-like count, depth and makespan in code cycles
  and no physical qubits. A circuit above 70,000 T-like rotations after lowering is compiled in
  consecutive pieces. The compiler runs from its public source, which is not in this repository.
  The commit is recorded in each `results.json`.
- `vendor-tables-2026-12` is a cost table and no tool run. It applies the published numbers of the
  walking cat architecture for trapped ions (arXiv:2604.19481) to the gate counts. Its assumptions
  are listed in `table_scenarios.py`.

## What is here

| path | purpose |
|---|---|
| `instances.py` | the four instances, the checksum of each circuit file, and the figures the report gives |
| `logical.py` | our own count of a circuit file, used to check the tools |
| `scenarios.py`, `qlx_scenarios.py`, `bicycle_scenarios.py`, `pbc_scenarios.py`, `table_scenarios.py` | the scenarios of the five reproductions |
| `reproduce_qdk.py`, `reproduce_qlx.py`, `reproduce_bicycle.py`, `reproduce_pbc.py`, `reproduce_tables.py` | the reproduction scripts, copied unchanged into every record |
| `bin/` | wrappers that start a reproduction in its own interpreter |
| `build_records.py` | writes the record files from the models, the circuits and `text/` |
| `registry.py` | runs QAC's own tools (`qacclaims validate`, `build`, `execute`) on `claims/` |
| `schema_proposal/` | the changes to QAC's schema v1.0 that these records need |
| `text/` | every sentence of the records |
| `claims/` | the records, in QAC's layout. Generated, never edited by hand |
| `tests/` | checks of the counts, the committed results and the schemas |

## How to rebuild and check

QAC's repository is not copied here. Clone it at the commit named in `instances.py` and point
`QAC_CLAIMS_DIR` at it. The generator and the validator need `PyYAML` and `jsonschema`.

```bash
python -m qac.build_records                 # write claims/ from the models and text/
python -m qac.registry validate             # QAC's validator, with the schema proposal applied
python -m qac.registry validate --stock     # the same against QAC's schema v1.0 as it is
python -m qac.registry build                # render each README.md from narrative.md
python -m qac.registry execute              # rerun every reproduction and compare with results.json
python -m pytest qac/tests -q
```

`execute` runs a QDK reproduction with the `python` on the path, which must be the environment of
that reproduction's `requirements.lock.txt` (Python 3.10). It runs a QLX reproduction through
`bin/qlx-python`, which needs `docker` and the QLX image loaded locally. It runs a bicycle
reproduction through `bin/bicycle-python`. That one needs a Python with Qiskit in `BICYCLE_PYTHON`
and, in `BICYCLE_BIN`, the binaries `bicycle_compiler` and `bicycle_numerics` built with
`cargo build --release --locked` at the commit named in `bicycle_scenarios.py`. It runs a PBC
reproduction through `bin/pbc-python`, which needs in `PBC_PYTHON` a Python 3.13 with the packages
of the compiler's `requirements-lock.txt` and in `PBC_SRC` a clean checkout of the compiler at the
commit named in `pbc_scenarios.py`. The four PBC runs took a few hours on a 32-core workstation.
The cost table runs through `bin/tables-python` with the standard library.

## Not yet done

- Benchmarks without an explicit circuit. Their records need an unfolded count from each chapter model.
- The one-step Ch. 5 circuit, and the logical error budget and T depth of the models as reported figures.
- The lifted-product architecture for neutral atoms (arXiv:2603.28627). That paper covers circuits
  of Clifford and Toffoli gates, and its T states are too noisy for three of the four circuits.
- A compiled schedule on the walking cat architecture. Its row is a cost table.

## Licenses

The records under `claims/` are licensed under CC BY 4.0 and the code under the MIT License, as in
QAC's registry. See `LICENSE-DATA.md` and `LICENSE` at the top of the repository.
