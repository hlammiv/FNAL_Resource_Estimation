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
| `su2-bt-2p1d-transport-lamm-2026` | 5 | `circuits/ch05_bt_link_step/bt_4x4_full_benchmark_6steps_measured.qasm` | 6 Trotter steps |
| `four-nucleon-correlator-lamm-2026` | 2 | `circuits/ch02_four_nucleon/ch02_3x3x3_steps6_re_p0p0_measured.qasm3` | 6 evolution steps |
| `scalar-de-sitter-step-lamm-2026` | 7 | `circuits/ch07_scalar_ds_step/ch07_scalar_ds_step_4x4x4_K8.qasm` | 1 time step |
| `logdet-staggered-lamm-2026` | 4 | `circuits/ch04_logdet_staggered/logdet_4x4x4x4_d84_literal_measured.qasm` | polynomial of degree 84 |
| `he4-dipole-hadamard-lamm-2026` | 3 | `circuits/ch03_he4_dipole_hadamard/he4_dipole_D600_measured_noprepdag.qasm` | 1 shot, state loaded from 600 configurations |
| `scalar-bubble-6x6-lamm-2026` | 8 | `circuits/ch08_scalar_bubble/bubble_6x6_nphi16_step.qasm` and `manifest.json` | 20 Trotter steps |
| `scalar-bubble-8x8-lamm-2026` | 8 | `circuits/ch08_scalar_bubble/family_8x8_nphi16_step.qasm` and `manifest.json` | 12 Trotter steps, family row |

The Ch. 3 record is the upper end of the range the chapter gives, 100 to 600 configurations. The
Ch. 8 circuits are published as one Trotter step and a manifest. `instances.py` assembles the full
circuit from the two and checks it against the checksum the manifest gives.

The records of Chs. 3 and 8 follow the ruling of the chapters' author of 2026-12-19, made after
the circuits were built. The Ch. 3 circuit is the Hadamard-test shot without the inverse of the
coefficient preparation, which the model counts since the ruling. The two Ch. 8 circuits are the
`headline` assembly of the manifest: the second-order product (K V)^(n-1) K V^(1/2) with no last
centering layer, which assumes a readout in the field basis. Each equals its model on every
Toffoli, and the Ch. 8 circuits on every line item.

The source's conventions follow a second ruling, of 2026-12-20. An AND gate into a fresh ancilla
costs 4 T gates and its erasure by a measurement costs none. A Toffoli gate with no spare qubit
costs 7, and no Toffoli gate of these circuits is of that kind. A shot takes the longer of one
microsecond per T gate and ten microseconds per layer of its reaction depth, which is the T depth
and the layers of mid-circuit measurements on its longest path, plus 0.1 ms. The Ch. 3 register
is the one of the circuit. The records of Chs. 2, 4 and 5 read measured files written after that
ruling. In them each AND ancilla is erased by a measurement, and an AND gate that acts in place
on a data qubit goes into an idle ancilla, which a CNOT copies onto the data qubit. Each file
equals its model on every line item.

The QDK and cost-table reproductions of all seven records were rerun on 2026-12-20 with the fold
of that ruling. Those of Chs. 2, 4 and 5 were rerun again on the measured files, and their
bicycle, PBC and QLX reproductions with the scripts of today. In the bicycle, PBC and QLX scripts
the fold enters no physical figure, so those of the other four records were not rerun. Their
`results.json` keep a fold at 7 T per Toffoli. Where the circuit has
Toffoli gates that fold is not mapped onto the reported T count, and a note of the reproduction
says so.

Each record has five reproductions. In all of them the circuit file is the only input. Three run
a tool that counts the logical resources itself, one compiles a logical schedule, and one applies
published tables.

- `qdk-2026-12` uses the resource estimator of the [QDK](https://github.com/microsoft/qdk) at the
  version QAC pins. Its first two scenarios are those of QAC's FeMoCo record. Four further scenarios
  change the hardware: magic state cultivation, a neutral-atom array, Majorana qubits, and a slow
  clock at a lower error rate.
- `qlx-2026-12` uses CUDA-Q Logical (QLX), which schedules the circuit gate by gate on a surface-code
  device with the ten factories the report assumes. It runs on NVIDIA's alpha container image,
  which is not in this repository. The image id is recorded in each `results.json`. Two further
  scenarios put the device on a neutral-atom array with CCZ states from tricycle-code blocks, one of
  them with erasure conversion. QLX takes a mid-circuit measurement as a non-destructive measurement
  and schedules each classically controlled gate on every outcome, with no wait for the outcome. A
  circuit assembled from one step is cut at its step boundaries, and identical steps are scheduled
  once. The alpha release loses qubits after a gate on two or three qubits. The script corrects
  that while it runs, and every `results.json` holds the corrected figures and those of the tool as
  shipped (see "The correction of QLX" below). The two Ch. 8 records have no QLX result.
- `tour-de-gross-2026-12` uses IBM's public
  [compiler](https://github.com/qiskit-community/bicycle-architecture-compiler) for the bicycle
  architecture of Yoder et al. (arXiv:2506.03094), after Qiskit has rewritten the circuit as Pauli
  rotations. The code is the two-gross code at two physical error rates. The compiler is built from
  source and is not in this repository. The commit is recorded in each `results.json`. For the
  circuits of Chs. 2, 3, 4, 5 and 8 it runs the unitary file.
- `pbc-2026-12` uses the open compiler of Anand et al. (arXiv:2612.14103) for Pauli-based
  computation on QLDPC codes. It lowers the circuit with gridsynth, rewrites it as Pauli product
  measurements and schedules them against a supply of magic states. Its last stage, which sizes
  the code-surgery space, is not run, so it gives T-like count, depth and makespan in code cycles
  and no physical qubits. A circuit above 70,000 T-like rotations after lowering is compiled in
  consecutive pieces. A circuit assembled from one Trotter step is compiled as that step, counted
  once per step, and the epilogue if it has one. Its first step differs in some angles and is
  lowered and counted but not compiled. The compiler runs from its public source, which is not in this repository.
  The commit is recorded in each `results.json`. For the circuits of Chs. 2, 3, 4, 5 and 8 it
  runs the unitary file.
- `vendor-tables-2026-12` is a cost table and no tool run. It applies the published numbers of the
  walking cat architecture for trapped ions (arXiv:2604.19481) to the gate counts. Its assumptions
  are listed in `table_scenarios.py`. The measurements with feed-forward add no
  time and no failure term in the table. The 8x8 circuit of Ch. 8 has more qubits than the
  tabulated machine and has no row.

## Measured and unitary files

The circuits of Chs. 2, 3, 4, 5 and 8 each come as two files. The measured file erases each AND ancilla by a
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

In Chs. 4 and 5 an AND gate that acts in place stays one Toffoli gate in the unitary file. The
unitary file has 1.16 times the T count of the measured one for the Ch. 2 circuit, 1.99 times for
Ch. 3, 1.41 times for Ch. 4, 1.04 times for Ch. 5 and 1.02 times for each Ch. 8 circuit. A reproduction that ran the unitary file does not map its Toffoli
count, its fold and its run time onto the reported figures, since they are figures of another
file. Its `results.json` holds them, and its deviations state them.

## Information cutoff

`review.information_cutoff` of every record is 2026-12-20, the day of the ruling and of the last
runs in the time of `run.json` (UTC). The records of Chs. 2, 4 and 5 have 2026-12-21, since their
reruns on the measured files ended after midnight UTC.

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

## The correction of QLX

QLX 0.1.0 hands a logical qubit to a gate as two values, a patch and its syndrome record. The gates
of its surface-code library take patches only. After a gate on two or three qubits the scheduler
pairs the values with the arguments of the gate by position and loses the later qubits of the gate:
the target of a CX, the second qubit of a CZ, the second and third qubit of a CCZ. A later gate on
a lost qubit gets no task. The state of a T gate on such a qubit is still produced and is never
injected. The run time and the idling term of the failure probability come from the tasks, so both
can come out too low. The gate term comes from a count of gates that QLX makes in compiled code,
and that count leaves out gates on such qubits as well. The smallest circuit that shows the defect
is a CX and then a T gate on its target.

`reproduce_qlx.py` corrects both while it runs. It holds no source of QLX and changes no file of
the image, so `bin/qlx-python` still checks the checksum of the image as shipped.

- Tasks. Before the scheduler walks a gate call, the script pairs the values of the call with the
  arguments of the gate by type. QLX's own code then walks the gate. The script counts from the
  circuit file the tasks that the gates require, and it stops unless the schedule holds exactly
  those.
- Gate term. The script checks that the gate term of QLX is its gate count times the error of one
  gate. It then takes that error times the gates the circuit has.
- Both sets of figures. Every piece is lowered once and scheduled twice. The figures of
  `results.json` are the corrected ones, and its tool version says so. `tool_counts` of every
  scenario holds, under names that begin with `as_shipped`, what the tool as shipped schedules and
  what the script then selects.

How the correction was checked. `tests/test_qlx_scheduler.py` runs on QLX itself and is skipped
without it. In small circuits with gates on two and three qubits the schedule is written out by
hand. In forty random circuits over the whole gate set, with swaps and feed-forward, every task of
the corrected schedule depends on the last task of each qubit it acts on and on the production of
its state, and on nothing else. The rule is walked from our own reading of the circuit. The same
comparison fails for the tool as shipped on most of these circuits. For circuits with gates on one
qubit only, as shipped and corrected give the same schedule task by task. Exchanging the two qubits
of a CZ does not change the corrected schedule and changes the one as shipped. The same rule was
walked on the circuits of all seven records as they were before the measured files of Chs. 2, 4
and 5, on each of their 33 distinct pieces at the first distance of the first scenario, 843,739
tasks in all. The corrected schedule follows it in every piece. The schedule as shipped follows it
in two pieces only, the ends of the two Ch. 8 circuits, which hold gates on one qubit only. That
check is no reproduction and is in no record. For the four first records the figures that the
corrected runs recorded for the tool as shipped equal the results the records held before, to the
last digit. Those of Chs. 2, 4 and 5 were run again on their measured files on 2026-12-20. These
runs, and the run of the Ch. 3 circuit, which changed with the ruling of 2026-12-19, have no
earlier result to compare with.

What was not checked. The durations QLX gives a task, its placement on the device and its failure
terms are taken as they are. NVIDIA has not seen the correction. No other release of QLX was run.

As shipped against corrected, for every scenario of the five records with a QLX result:

| record | scenario | code cycles as shipped | corrected | distance as shipped | corrected | physical qubits as shipped | corrected | failure probability as shipped | corrected | tasks as shipped | state injections as shipped |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `su2-bt-2p1d-transport-lamm-2026` | `qlx-surface-ten-factories` | 227,844 | 227,880 | 17 | 17 | 269,520 | 269,520 | 0.00309 | 0.00309 | 188,943 of 218,304 | 51,474 of 61,440 |
| `su2-bt-2p1d-transport-lamm-2026` | `qlx-atoms-tricycle-ccz` | 276,492 | 276,516 | 17 | 17 | 246,600 | 246,600 | 0.00334 | 0.00334 | 188,943 of 218,304 | 51,474 of 61,440 |
| `su2-bt-2p1d-transport-lamm-2026` | `qlx-atoms-erasure-tricycle-ccz` | 276,492 | 276,516 | 11 | 11 | 128,328 | 128,328 | 0.00217 | 0.00217 | 188,943 of 218,304 | 51,474 of 61,440 |
| `four-nucleon-correlator-lamm-2026` | `qlx-surface-ten-factories` | 78,125 | 78,126 | 13 | 13 | 84,412 | 84,412 | 0.0093 | 0.00931 | 62,560 of 66,127 | 24,268 of 24,512 |
| `four-nucleon-correlator-lamm-2026` | `qlx-atoms-tricycle-ccz` | 79,375 | 79,381 | 13 | 13 | 72,952 | 72,952 | 0.00943 | 0.00944 | 62,560 of 66,127 | 24,268 of 24,512 |
| `four-nucleon-correlator-lamm-2026` | `qlx-atoms-erasure-tricycle-ccz` | 79,375 | 79,381 | 9 | 9 | 60,280 | 60,280 | 0.00152 | 0.00152 | 62,560 of 66,127 | 24,268 of 24,512 |
| `scalar-de-sitter-step-lamm-2026` | `qlx-surface-ten-factories` | 220,328 | 220,330 | 17 | 17 | 275,448 | 275,448 | 0.00334 | 0.00384 | 116,586 of 154,368 | 36,447 of 73,344 |
| `scalar-de-sitter-step-lamm-2026` | `qlx-atoms-tricycle-ccz` | 220,328 | 220,330 | 17 | 17 | 275,448 | 275,448 | 0.00334 | 0.00384 | 116,586 of 154,368 | 36,447 of 73,344 |
| `scalar-de-sitter-step-lamm-2026` | `qlx-atoms-erasure-tricycle-ccz` | 220,328 | 220,330 | 9 | 11 | 115,704 | 146,424 | 0.00881 | 0.00282 | 116,586 of 154,368 | 36,447 of 73,344 |
| `logdet-staggered-lamm-2026` | `qlx-surface-ten-factories` | 31,774 | 31,784 | 13 | 13 | 84,816 | 84,816 | 0.00203 | 0.00204 | 37,467 of 40,155 | 9,660 of 9,744 |
| `logdet-staggered-lamm-2026` | `qlx-atoms-tricycle-ccz` | 38,236 | 38,242 | 13 | 13 | 45,244 | 45,244 | 0.00238 | 0.00239 | 37,467 of 40,155 | 9,660 of 9,744 |
| `logdet-staggered-lamm-2026` | `qlx-atoms-erasure-tricycle-ccz` | 38,236 | 38,242 | 7 | 7 | 36,604 | 36,604 | 0.0074 | 0.00743 | 37,467 of 40,155 | 9,660 of 9,744 |
| `he4-dipole-hadamard-lamm-2026` | `qlx-surface-ten-factories` | 63,208 | 65,023 | 15 | 15 | 205,480 | 205,480 | 0.00206 | 0.00212 | 134,513 of 149,641 | 12,159 of 13,156 |
| `he4-dipole-hadamard-lamm-2026` | `qlx-atoms-tricycle-ccz` | 93,404 | 95,086 | 15 | 15 | 102,340 | 102,340 | 0.00302 | 0.00308 | 134,513 of 149,641 | 12,159 of 13,156 |
| `he4-dipole-hadamard-lamm-2026` | `qlx-atoms-erasure-tricycle-ccz` | 93,404 | 95,086 | 9 | 9 | 41,284 | 41,284 | 0.00246 | 0.0025 | 134,513 of 149,641 | 12,159 of 13,156 |

The correction moves the code distance in one scenario. In the erasure row of the de Sitter
record distance 9 is above the budget with the correction, and the script selects distance 11
with 146,424 physical qubits, against 115,704 as shipped. Every other scenario keeps its distance
and its physical qubits. There the code cycles grow by at most 2.9 percent, for the Ch. 3 circuit,
and the failure probability by 0.01 to 15 percent. Every scenario still meets its budget of 0.01. As shipped the schedules leave out 0.9 to 50
percent of the state injections and 5 to 24 percent of all tasks.

The QLX runs of the two Ch. 8 circuits used the corrected script from start to stop. They stop on
the factory term, which QLX sums over the state productions of the lowered circuit before it
schedules. The correction acts on the tasks and on the gate term and cannot change that sum. The
scheduling part of the script was also run on both circuits up to the stop, at distance 7 in the
first scenario. The factory term is 0.031 for the 6x6 circuit and 0.033 for the 8x8 circuit, as
shipped and corrected alike, against the budget of 0.01. The corrected schedules hold all
1,906,560 and 2,033,664 tasks the circuits require, against 1,420,940 and 1,621,824 as shipped.
These figures are in `side_runs.json`.

## What is here

| path | purpose |
|---|---|
| `instances.py` | the seven instances, the checksum of each circuit file, and the figures the report gives |
| `logical.py` | our own count of a circuit file, used to check the tools |
| `scenarios.py`, `qlx_scenarios.py`, `bicycle_scenarios.py`, `pbc_scenarios.py`, `table_scenarios.py` | the scenarios of the five reproductions |
| `reproduce_qdk.py`, `reproduce_qlx.py`, `reproduce_bicycle.py`, `reproduce_pbc.py`, `reproduce_tables.py` | the reproduction scripts, copied unchanged into a record before it is run |
| `bin/` | wrappers that start a reproduction in its own interpreter |
| `build_records.py` | writes the record files from the models, the circuits and `text/` |
| `stage.py` | lays out the inputs of one reproduction directory. A circuit of Chs. 2, 3, 4, 5 and 8 has a measured and a unitary file, and each tool's scenario module names the one it is given. A script that `run.json` pins is left alone. The QLX directory of every record holds the script of today |
| `registry.py` | runs QAC's own tools (`qacclaims validate`, `build`, `execute`) on `claims/` |
| `stale.py` | says for each reproduction whether its committed results still answer the inputs of today |
| `run_inputs.json` | the inputs of every committed run that `results.json` and `run.json` do not pin: the fields of `instance.json` the scripts compute with and the checksum of `scenarios.json` |
| `qlx_precheck.py` | the factory check of the QLX script, made from the circuit and the scenarios before the scheduler runs |
| `schema_proposal/` | the changes to QAC's schema v1.0 that these records need |
| `text/` | every sentence of the records |
| `side_runs.json` | figures the sentences of the records of Chs. 3 and 8 quote from runs that are no reproduction: the stopped QLX runs, the scheduling part of the corrected QLX script on the two Ch. 8 circuits, the stage times of the PBC runs, a depth diagnostic of the QDK, the presets of the bicycle compiler and a trace of its compiled instructions |
| `bicycle_trace/` | the scripts of that trace of the bicycle compiler |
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

A reproduction keeps the script it was run with. The scripts of the bicycle compiler, the PBC
compiler and the cost table were extended for the circuits with measured and unitary files. The
Ch. 7 record was not rerun with the bicycle and PBC scripts, and its directories hold the earlier
scripts, whose checksums its `run.json` pins. `build_records` does not replace a script that
`run.json` pins. To rerun it with the script of today, remove its `run.json` and results and run
`build_records`, which then copies the script of today. For a record with two files,
`python -m qac.stage <slug> <reproduction>` lays out the inputs of one reproduction again. The QLX
script is the exception. It corrects a defect of the tool, so all five QLX reproductions were run
again with it, and `python -m qac.stage <slug> qlx-2026-12` restages the QLX directory of any
record.

`execute` runs a QDK reproduction with the `python` on the path, which must be the environment of
that reproduction's `requirements.lock.txt` (Python 3.10). It runs a QLX reproduction through
`bin/qlx-python`, which needs `docker` and the QLX image loaded locally. On a machine without
`docker` the wrapper runs the Python files of the image outside the container, after it has checked
their checksum, and `results.json` then says so. All five QLX runs were made that way. It runs a bicycle
reproduction through `bin/bicycle-python`. That one needs a Python with Qiskit in `BICYCLE_PYTHON`
and, in `BICYCLE_BIN`, the binaries `bicycle_compiler` and `bicycle_numerics` built with
`cargo build --release --locked` at the commit named in `bicycle_scenarios.py`. It runs a PBC
reproduction through `bin/pbc-python`, which needs in `PBC_PYTHON` a Python 3.13 with the packages
of the compiler's `requirements-lock.txt` and in `PBC_SRC` a clean checkout of the compiler at the
commit named in `pbc_scenarios.py`. The cost table runs through `bin/tables-python` with the
standard library.

The long runs were made on a 32-core workstation. A PBC run compiles one to four pieces at a time,
and its `run.json` holds the wall time of that run: 0.3 to 1.6 hours for each of the four first
records (1.4, 0.3 and 0.9 hours for the reruns of Chs. 2, 4 and 5 on 2026-12-20), 0.7 hours for Ch. 3, 2.5 hours for the 6x6 circuit and 2.5 hours for the 8x8 circuit. The
6x6 run compiled one piece at a time. The stage times of the three new runs add up to 2.2, 2.5 and
6.8 hours, which are the serial times on one machine. Those sums are from the timing logs of the runs. They are in `side_runs.json` and in
the notes of the three PBC reproductions. With the corrected script, which schedules every piece
twice, the QLX runs took 3.8 hours for Ch. 3, 5.5 hours for the SU(2) transport record, 5.5 minutes
for the four-nucleon correlator, 3.6 hours for the de Sitter step and 3.4 minutes for the
log-determinant, each on one core. The runs of Chs. 2, 4 and 5 are those on the measured files. The runs of the two Ch. 8 circuits stopped after 2.1 and 3.6
hours on one core.

## Which results are current

```bash
python -m qac.stale                         # current, stale, unpinned or attempt, per reproduction
python -m qac.stale --pin <slug>/<id>       # pin a run made elsewhere and copied in
python -m qac.qlx_precheck                  # the QLX factory check of every record, in seconds
```

The physical figures of a run depend on its circuit file, on the fields of `instance.json` the
scripts compute with, on `scenarios.json`, on the tool and on the script. `results.json` pins the
circuit and the tool, `run.json` the script, and `run_inputs.json` the rest. `stale` compares
these with what `stage.py` would write today and lists the input that changed. A change of the
text, of the descriptive fields of `instance.json` or of the fold of Toffoli gates into T gates
does not make a result stale. The cost table is the exception, since it prices the folded T
count. A run made before the ruling of 2026-12-20 folds at 7 T per Toffoli. `stale` prints its
fold at 4 T, which is its `hard_operations` less 3 per Toffoli. The record cannot use that number:
it would have to be written into `results.json`, whose checksum `run.json` pins and which QAC's
`execute` compares with a rerun of the pinned script. Such a run needs a rerun to carry the fold
of today. `execute --write` pins every run it writes.

Before it runs a QLX reproduction, `execute` makes the factory check of the script from the
circuit and the scenarios. The factory term of QLX is the states each factory makes times the
error of one state, so it needs no schedule. When the check stops the run, the scheduler is not
started, and with `--write` the directory gets `attempt.json` with the line the script would stop
with and `decided_by: pre-check`. The build checks that line against the record's text. The check
gives the stops of the two Ch. 8 runs, at their factory terms, and passes the five records that
ran. `--no-precheck` runs the tool anyway.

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
- A rerun of the bicycle, PBC and QLX reproductions of Chs. 3, 7 and 8 with the scripts of today.
  These records keep the scripts they were run with, which fold at 7 T per Toffoli. The Ch. 7
  record also keeps bicycle and PBC scripts older than that.
- The serial times of the PBC runs and the times of the stopped QLX runs in a `run.json`. They are
  in `side_runs.json` and in the sentences of the records.
- A run on a release of QLX in which the defect is fixed.
- The round that the QLX device declares for an S gate and the injection times it declares. They
  do not enter the run time of the schedule, in which an S gate has no task and an injection takes
  no code cycle. The deviations of the QLX reproductions state what the device declares.
- A rewriting of the Ch. 3 circuit that keeps its Pauli rotations light on the bicycle
  architecture. A trace of the compiled instructions gives the cause of the Clifford load, and no
  order of the qubits that was tried lowered the run time at both error rates. The trace is in
  `side_runs.json`.
- The lifted-product architecture for neutral atoms (arXiv:2603.28627). That paper covers circuits
  of Clifford and Toffoli gates, and its T states are too noisy for three of the four circuits of
  Chs. 2, 4, 5 and 7. The circuits of Chs. 3 and 8 were not checked against it.
- A compiled schedule on the walking cat architecture. Its row is a cost table.

## Licenses

The records under `claims/` are licensed under CC BY 4.0 and the code under the MIT License, as in
QAC's registry. See `LICENSE-DATA.md` and `LICENSE` at the top of the repository.
