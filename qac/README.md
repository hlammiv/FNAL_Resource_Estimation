# Records for the QAC claims registry

This directory prepares seven circuits of the report as records for the
[claims registry](https://github.com/QuantumApplicationsCenter/qac-claims) of the Quantum
Applications Center (QAC) at UW-Madison. A record states what a source claims, lists the figures it
reports, and holds a reproduction that anyone can rerun. Six of the seven are 2028 benchmarks with
an explicit gate-level circuit under `circuits/`. The seventh is a family row of the Ch. 8 model on
a larger lattice, which the chapter does not print. Nothing here has been submitted to QAC.

## The seven records

| record | chapter | circuit file | steps |
|---|---|---|---|
| `su2-bt-2p1d-transport-lamm-2026` | 5 | `circuits/ch05_bt_link_step/bt_4x4_full_benchmark_6steps.qasm` | 6 Trotter steps |
| `four-nucleon-correlator-lamm-2026` | 2 | `circuits/ch02_four_nucleon/ch02_3x3x3_steps6_re_p0p0.qasm3` | 6 evolution steps |
| `scalar-de-sitter-step-lamm-2026` | 7 | `circuits/ch07_scalar_ds_step/ch07_scalar_ds_step_4x4x4_K8.qasm` | 1 time step |
| `logdet-staggered-lamm-2026` | 4 | `circuits/ch04_logdet_staggered/logdet_4x4x4x4_d84_literal.qasm` | polynomial of degree 84 |
| `he4-dipole-hadamard-lamm-2026` | 3 | `circuits/ch03_he4_dipole_hadamard/he4_dipole_D600_measured.qasm` | 1 shot, state loaded from 600 configurations |
| `scalar-bubble-6x6-lamm-2026` | 8 | `circuits/ch08_scalar_bubble/bubble_6x6_nphi16_step.qasm` and `manifest.json` | 20 Trotter steps |
| `scalar-bubble-8x8-lamm-2026` | 8 | `circuits/ch08_scalar_bubble/family_8x8_nphi16_step.qasm` and `manifest.json` | 12 Trotter steps, family row |

The Ch. 3 record is the upper end of the range the chapter gives, 100 to 600 configurations. The
Ch. 8 circuits are published as one Trotter step and a manifest. `instances.py` assembles the full
circuit from the two and checks it against the checksum the manifest gives.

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
  them with erasure conversion. QLX takes a mid-circuit measurement as a non-destructive measurement
  and schedules each classically controlled gate on every outcome, with no wait for the outcome. A
  circuit assembled from one step is cut at its step boundaries, and identical steps are scheduled
  once. The scheduler of QLX leaves some injections of a magic state without a task. This is a
  defect of the tool, it was there for the four first records as well, and the run times are not
  corrected for it. The Ch. 3 record states the count. The two Ch. 8 records have no QLX result.
- `tour-de-gross-2026-12` uses IBM's public
  [compiler](https://github.com/qiskit-community/bicycle-architecture-compiler) for the bicycle
  architecture of Yoder et al. (arXiv:2506.03094), after Qiskit has rewritten the circuit as Pauli
  rotations. The code is the two-gross code at two physical error rates. The compiler is built from
  source and is not in this repository. The commit is recorded in each `results.json`. For the
  circuits of Chs. 3 and 8 it runs the unitary file.
- `pbc-2026-12` uses the open compiler of Anand et al. (arXiv:2612.14103) for Pauli-based
  computation on QLDPC codes. It lowers the circuit with gridsynth, rewrites it as Pauli product
  measurements and schedules them against a supply of magic states. Its last stage, which sizes
  the code-surgery space, is not run, so it gives T-like count, depth and makespan in code cycles
  and no physical qubits. A circuit above 70,000 T-like rotations after lowering is compiled in
  consecutive pieces. A circuit assembled from one Trotter step is compiled as that step, counted
  once per step, and the epilogue. Its first step differs in some angles and is lowered and counted
  but not compiled. The compiler runs from its public source, which is not in this repository.
  The commit is recorded in each `results.json`. For the circuits of Chs. 3 and 8 it runs the
  unitary file.
- `vendor-tables-2026-12` is a cost table and no tool run. It applies the published numbers of the
  walking cat architecture for trapped ions (arXiv:2604.19481) to the gate counts. Its assumptions
  are listed in `table_scenarios.py`. The measurements with feed-forward of Chs. 3 and 8 add no
  time and no failure term in the table. The 8x8 circuit of Ch. 8 has more qubits than the
  tabulated machine and has no row.

## Measured and unitary files

The circuits of Chs. 3 and 8 each come as two files. The measured file erases each AND ancilla by a
measurement and classically controlled Clifford gates. That is what the chapter model counts, and
it is the record's circuit. The unitary file erases each ancilla with a second Toffoli.

A tool that takes mid-circuit measurement with feed-forward is given the measured file. A tool that
cannot is given the unitary file. Its record then states the variant and the ratio of the T counts
of the two files under the report's fold. Nothing is scaled back to the measured circuit. Each
scenario module names the file of its tool in `CIRCUIT_VARIANT`, and `stage.py` lays it out.

| reproduction | file | why |
|---|---|---|
| `qdk-2026-12` | measured | The QDK reads the measurements and the conditioned gates and counts each measurement as one logical step |
| `qlx-2026-12` | measured | QLX schedules a conditioned block on every outcome |
| `vendor-tables-2026-12` | measured | The table needs gate counts only |
| `tour-de-gross-2026-12` | unitary | Qiskit's rewriting into Pauli rotations stops at a classically controlled gate |
| `pbc-2026-12` | unitary | The compiler takes a unitary Clifford+T circuit |

The unitary file has 1.99 times the T count of the measured one for the Ch. 3 circuit and 1.03
times for each Ch. 8 circuit. A reproduction that ran the unitary file does not map its Toffoli
count, its fold and its run time onto the reported figures, since they are figures of another
file. Its `results.json` holds them, and its deviations state them.

## Information cutoff

`review.information_cutoff` of a record of Chs. 3 and 8 is 2026-12-19, the day of its last run and
of the last read of its sources. The four first records keep 2026-12-11, the day of their first
four reproductions. Their PBC reproductions were run on 2026-12-18 and did not move the date.

## Reproductions without a result

Three of the 35 reproductions stopped and have no `results.json`. Each is recorded in
`estimates/attempt-<id>.yaml` with the line the script stopped with and the reason, and its
directory holds the script and its inputs. The scenarios are the same in all seven records and were
not changed for one circuit.

| record | reproduction | why it stopped |
|---|---|---|
| `scalar-bubble-6x6-lamm-2026` | `qlx-2026-12` | With the stock T factory of the scenario the factories alone exceed the failure budget of the shot |
| `scalar-bubble-8x8-lamm-2026` | `qlx-2026-12` | The same |
| `scalar-bubble-8x8-lamm-2026` | `vendor-tables-2026-12` | The circuit has 286 qubits and the tabulated machine holds 204 |

Three rows have results above their failure budget. They are kept and marked. The first bicycle
scenario, at a physical error rate of one in a thousand, is above the budget for both Ch. 8
circuits, so the headline scenario of that reproduction is the second one in those two records.
The cost table is above the budget for the 6x6 circuit.

## What is here

| path | purpose |
|---|---|
| `instances.py` | the seven instances, the checksum of each circuit file, and the figures the report gives |
| `logical.py` | our own count of a circuit file, used to check the tools |
| `scenarios.py`, `qlx_scenarios.py`, `bicycle_scenarios.py`, `pbc_scenarios.py`, `table_scenarios.py` | the scenarios of the five reproductions |
| `reproduce_qdk.py`, `reproduce_qlx.py`, `reproduce_bicycle.py`, `reproduce_pbc.py`, `reproduce_tables.py` | the reproduction scripts, copied unchanged into a record before it is run |
| `bin/` | wrappers that start a reproduction in its own interpreter |
| `build_records.py` | writes the record files from the models, the circuits and `text/` |
| `stage.py` | lays out the inputs of one reproduction directory. A circuit of Chs. 3 and 8 has a measured and a unitary file, and each tool's scenario module names the one it is given. A script that `run.json` pins is left alone |
| `registry.py` | runs QAC's own tools (`qacclaims validate`, `build`, `execute`) on `claims/` |
| `schema_proposal/` | the changes to QAC's schema v1.0 that these records need |
| `text/` | every sentence of the records |
| `side_runs.json` | figures the sentences of the records of Chs. 3 and 8 quote from runs that are no reproduction: the stopped QLX runs, a patched scheduler, the stage times of the PBC runs, a depth diagnostic of the QDK, and the presets of the bicycle compiler |
| `claims/` | the records, in QAC's layout. Generated, never edited by hand |
| `tests/` | checks of the counts, the committed results and the schemas |

## How to rebuild and check

QAC's repository is not copied here. Clone it at the commit named in `instances.py` and point
`QAC_CLAIMS_DIR` at it. The generator and the validator need `PyYAML` and `jsonschema`.

```bash
python -m qac.build_records                 # write claims/ from the models and text/
python -m qac.build_records --layout <slug> # only the inputs of the reproductions, needs no text/
python -m qac.registry validate             # QAC's validator, with the schema proposal applied
python -m qac.registry validate --stock     # the same against QAC's schema v1.0 as it is
python -m qac.registry build                # render each README.md from narrative.md
python -m qac.registry execute              # rerun every reproduction and compare with results.json
python -m pytest qac/tests -q
```

A reproduction keeps the script it was run with. The scripts of QLX, the bicycle compiler, the PBC
compiler and the cost table were extended for the circuits of Chs. 3 and 8. The four first records
were not rerun, and their directories hold the earlier scripts, whose checksums their `run.json`
pins. `build_records` does not replace a script that `run.json` pins. To rerun one of the four
with the script of today, remove its `run.json` and results and run `build_records`, which then
copies the script of today. For a record of Chs. 3 and 8,
`python -m qac.stage <slug> <reproduction>` lays out the inputs of one reproduction again.

`execute` runs a QDK reproduction with the `python` on the path, which must be the environment of
that reproduction's `requirements.lock.txt` (Python 3.10). It runs a QLX reproduction through
`bin/qlx-python`, which needs `docker` and the QLX image loaded locally. On a machine without
`docker` the wrapper runs the Python files of the image outside the container, after it has checked
their checksum, and `results.json` then says so. The Ch. 3 run was made that way. It runs a bicycle
reproduction through `bin/bicycle-python`. That one needs a Python with Qiskit in `BICYCLE_PYTHON`
and, in `BICYCLE_BIN`, the binaries `bicycle_compiler` and `bicycle_numerics` built with
`cargo build --release --locked` at the commit named in `bicycle_scenarios.py`. It runs a PBC
reproduction through `bin/pbc-python`, which needs in `PBC_PYTHON` a Python 3.13 with the packages
of the compiler's `requirements-lock.txt` and in `PBC_SRC` a clean checkout of the compiler at the
commit named in `pbc_scenarios.py`. The cost table runs through `bin/tables-python` with the
standard library.

The long runs were made on a 32-core workstation. A PBC run compiles two to four pieces at a time,
and its `run.json` holds the wall time of that run: 0.4 to 1.6 hours for each of the four first
records, 0.7 hours for Ch. 3, 1.2 hours for the 6x6 circuit and 1.8 hours for the 8x8 circuit. The
stage times of the three new runs add up to 2.2, 2.4 and 6.7 hours, which are the serial times on
one machine. Those sums are from the timing logs of the runs. They are in `side_runs.json` and in
the notes of the three PBC reproductions. The QLX run of Ch. 3 took 1.5 hours on one core.

## Not yet done

- Benchmarks without an explicit circuit. Their records need an unfolded count from each chapter model.
- The one-step Ch. 5 circuit, and the logical error budget and T depth of the models as reported figures.
- The other circuits of the two new directories: the Ch. 3 circuit at 100 configurations and the
  8x8 circuit of Ch. 8 with four field points per site.
- A QLX result for the two Ch. 8 circuits. It needs a scenario with a T factory of lower output
  error, which would be a new scenario for all seven records.
- A cost-table row for the 8x8 circuit. The paper tabulates a machine of 300 logical qubits and
  compiles no circuit on it.
- The measured files on the bicycle and PBC compilers. Neither tool takes a classically controlled
  gate, so both ran the unitary files.
- A rerun of the four first records with the scripts of today. The records keep the scripts they
  were run with. In scratch copies the scripts of today gave the committed results for all four
  with QLX and the cost table and for two of the four with the PBC compiler. The bicycle script
  was not rerun on them.
- The serial times of the PBC runs and the times of the stopped QLX runs in a `run.json`. They are
  in `side_runs.json` and in the sentences of the records.
- The defect of the QLX scheduler stated in the QLX reproductions of the four first records. It is
  stated here and in the Ch. 3 record.
- The cause of the Clifford load of the Ch. 3 circuit on the bicycle architecture. The compiled
  circuit has 58 measurements inside a module per T injection, against at most 11 in the other six
  records, and its run time is nearly the same at the two error rates. The compiled instructions
  were not traced.
- The lifted-product architecture for neutral atoms (arXiv:2603.28627). That paper covers circuits
  of Clifford and Toffoli gates, and its T states are too noisy for three of the four circuits of
  Chs. 2, 4, 5 and 7. The circuits of Chs. 3 and 8 were not checked against it.
- A compiled schedule on the walking cat architecture. Its row is a cost table.

## Licenses

The records under `claims/` are licensed under CC BY 4.0 and the code under the MIT License, as in
QAC's registry. See `LICENSE-DATA.md` and `LICENSE` at the top of the repository.
