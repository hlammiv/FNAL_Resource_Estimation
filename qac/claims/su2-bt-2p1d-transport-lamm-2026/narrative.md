# Six Trotter steps of 2+1D SU(2) gauge theory on the binary tetrahedral group

*Henry Lamm, Fermilab. Draft proposed to the Quantum Applications Center (QAC). It has not been reviewed by QAC.*
*Numbers on this page are rendered from the claim record. The record's numbers come from `reproductions/qdk-2026-12/results.json`.*

## The claim

Chapter 5 of the Fermilab report *A Program for Scientific Quantum Utility at Fermilab* takes transport in the quark-gluon plasma as an application. Its 2028 benchmark is the real-time evolution of 2+1D pure-gauge SU(2), digitized on the 24-element binary tetrahedral group, on a periodic 4x4 lattice. The [source repository]({{ links[label=Source repository].url }}) holds the resource model and a gate-level circuit for six Trotter steps. Read literally, the source claims:

> {{ headline }}

The source reports {{ reported.figures.logical_qubits.value | n }} logical qubits and
{{ reported.figures.hard_operations.value | sci }} T gates per shot. The circuit has {{ reported.figures.toffoli_count.value | n }} Toffoli gates and {{ reported.figures.t_count.value | n }} T gates.
The T count is a fold of the circuit under the source's conventions: {{ assumptions_as_reported.t_gates_per_toffoli.value }}
T gates per AND gate and none for its erasure by a measurement, the T gates written in the circuit,
and repeat-until-success synthesis of the {{ reported.figures.rotation_count.value | n }} rotations
at a total synthesis error of {{ assumptions_as_reported.synthesis_error_per_shot.value | g }} per
shot. The record's assumptions state the ruling of 2026-12-20 behind these conventions.

The source states no physical model. Its only physical figure is a wall time of
{{ reported.figures.runtime_seconds.value | g }} s per shot. It is the larger of one T gate per
microsecond, with about {{ assumptions_as_reported.magic_state_factories.value }} factories, and ten
microseconds per layer of the reaction depth, plus 0.1 ms.

## What we did

The circuit is published as an OpenQASM 3 file,
[`circuits/ch05_bt_link_step/bt_4x4_full_benchmark_6steps_measured.qasm`]({{ links[label=Circuit file].url }}). We gave that file to the
[QDK]({{ links[label=QDK (resource estimator)].url }}) (version {{ reproductions.1.results.tooling.packages.qdk }})
and did not use the source's own counting code.

**Logical counts.** The QDK finds {{ reproductions.1.results.logical.num_qubits | n }} qubits,
{{ reproductions.1.results.logical.toffoli_count | n }} Toffoli gates,
{{ reproductions.1.results.logical.t_count | n }} T gates,
{{ reproductions.1.results.logical.rotation_count | n }} rotations and
{{ reproductions.1.results.logical.measurement_count | n }} measurements over
{{ reproductions.1.results.logical.walk_steps | n }} Trotter steps. The source's fold applied
to these counts gives {{ reproductions.1.figures.hard_operations.value | n }} T gates per shot,
{{ comparisons[aspect=hard_operations].ratio | x }} the reported figure. The Toffoli count is {{ comparisons[aspect=toffoli_count].ratio | x }} the reported one, and the fold of the circuit's counts is the reported figure. The circuit has {{ comparisons[aspect=logical_qubits].ratio | pctabs }} fewer qubits than the source provisions, because the Hadamard test and the synthesis ancillas are not in the file.

**Physical resources.** We ran the QDK resource estimator on the same file for one shot. The first
two scenarios are those of QAC's
[FeMoCo record]({{ links[label=QAC record with the same two factory scenarios (femoco-low-2025)].url }}),
so that the two records can be compared. Here the estimator selects the code distance, since the
source states none.

| scenario | error rate | code cycle (ns) | code distance | factories | physical qubits | run time per shot (s) |
|---|---|---|---|---|---|---|
| Litinski T factories | {{ reproductions.1.results.physical.0.architecture.physical_error_rate | g }} | {{ reproductions.1.results.physical.0.code.cycle_time_ns | n }} | {{ reproductions.1.results.physical.0.code.distance }} | {{ reproductions.1.results.physical.0.factories }} | {{ reproductions.1.results.physical.0.physical_qubits | n }} | {{ reproductions.1.results.physical.0.runtime_seconds | g }} |
| CCX factories | {{ reproductions.1.results.physical.1.architecture.physical_error_rate | g }} | {{ reproductions.1.results.physical.1.code.cycle_time_ns | n }} | {{ reproductions.1.results.physical.1.code.distance }} | {{ reproductions.1.results.physical.1.factories }} | {{ reproductions.1.results.physical.1.physical_qubits | n }} | {{ reproductions.1.results.physical.1.runtime_seconds | g }} |
| Lower error rate | {{ reproductions.1.results.physical.2.architecture.physical_error_rate | g }} | {{ reproductions.1.results.physical.2.code.cycle_time_ns | n }} | {{ reproductions.1.results.physical.2.code.distance }} | {{ reproductions.1.results.physical.2.factories }} | {{ reproductions.1.results.physical.2.physical_qubits | n }} | {{ reproductions.1.results.physical.2.runtime_seconds | g }} |
| Slow clock | {{ reproductions.1.results.physical.3.architecture.physical_error_rate | g }} | {{ reproductions.1.results.physical.3.code.cycle_time_ns | n }} | {{ reproductions.1.results.physical.3.code.distance }} | {{ reproductions.1.results.physical.3.factories }} | {{ reproductions.1.results.physical.3.physical_qubits | n }} | {{ reproductions.1.results.physical.3.runtime_seconds | g }} |
| Source convention | {{ reproductions.1.results.physical.4.architecture.physical_error_rate | g }} | {{ reproductions.1.results.physical.4.code.cycle_time_ns | n }} | {{ reproductions.1.results.physical.4.code.distance }} | {{ reproductions.1.results.physical.4.factories }} | {{ reproductions.1.results.physical.4.physical_qubits | n }} | {{ reproductions.1.results.physical.4.runtime_seconds | g }} |
| Cultivation | {{ reproductions.1.results.physical.5.architecture.physical_error_rate | g }} | {{ reproductions.1.results.physical.5.code.cycle_time_ns | n }} | {{ reproductions.1.results.physical.5.code.distance }} | {{ reproductions.1.results.physical.5.factories }} | {{ reproductions.1.results.physical.5.physical_qubits | n }} | {{ reproductions.1.results.physical.5.runtime_seconds | g }} |
| Neutral atoms | {{ reproductions.1.results.physical.6.architecture.physical_error_rate | g }} | {{ reproductions.1.results.physical.6.code.cycle_time_ns | n }} | {{ reproductions.1.results.physical.6.code.distance }} | {{ reproductions.1.results.physical.6.factories }} | {{ reproductions.1.results.physical.6.physical_qubits | n }} | {{ reproductions.1.results.physical.6.runtime_seconds | g }} |
| Majorana qubits | {{ reproductions.1.results.physical.7.architecture.physical_error_rate | g }} | {{ reproductions.1.results.physical.7.code.cycle_time_ns | n }} | {{ reproductions.1.results.physical.7.code.distance }} | {{ reproductions.1.results.physical.7.factories }} | {{ reproductions.1.results.physical.7.physical_qubits | n }} | {{ reproductions.1.results.physical.7.runtime_seconds | g }} |
| Slow clock, lower error rate | {{ reproductions.1.results.physical.8.architecture.physical_error_rate | g }} | {{ reproductions.1.results.physical.8.code.cycle_time_ns | n }} | {{ reproductions.1.results.physical.8.code.distance }} | {{ reproductions.1.results.physical.8.factories }} | {{ reproductions.1.results.physical.8.physical_qubits | n }} | {{ reproductions.1.results.physical.8.runtime_seconds | g }} |

Every scenario allows a failure probability of
{{ reproductions.1.results.physical.0.error_budget | g }} per shot except the source convention,
which uses the source's budget of {{ reproductions.1.results.physical.4.error_budget | g }} and at
most {{ assumptions_as_reported.magic_state_factories.value }} factories. The last four rows change
the hardware. Cultivation grows the T states inside surface-code patches on the device of the first
row. The neutral-atom and Majorana rows use the qubit models that ship with the QDK, each with its
own form of the surface code. The last row is the slow clock at an error rate of one in ten thousand.

**A second tool.** We also gave the file to CUDA-Q Logical (QLX), which replays it gate by gate and
schedules every operation on a surface-code device. QLX finds
{{ reproductions.2.results.logical.toffoli_count | n }} Toffoli gates,
{{ reproductions.2.results.logical.t_count | n }} T gates and
{{ reproductions.2.results.logical.rotation_count | n }} rotations on
{{ reproductions.2.results.logical.num_qubits | n }} qubits. QLX does not choose the number of
factories, so the device has the source's {{ assumptions_as_reported.magic_state_factories.value }}.
Each rotation is a ladder of {{ reproductions.2.results.physical.0.t_states_per_rotation }} T gates,
which is the source's synthesis rule rounded up.

| scenario | code cycle (ns) | code distance | factories | physical qubits | run time per shot (s) |
|---|---|---|---|---|---|
| Ten factories | {{ reproductions.2.results.physical.0.code.cycle_time_ns | n }} | {{ reproductions.2.results.physical.0.code.distance }} | {{ reproductions.2.results.physical.0.factories }} | {{ reproductions.2.results.physical.0.physical_qubits | n }} | {{ reproductions.2.results.physical.0.runtime_seconds | g }} |
| Neutral atoms, tricycle CCZ blocks | {{ reproductions.2.results.physical.1.code.cycle_time_ns | n }} | {{ reproductions.2.results.physical.1.code.distance }} | {{ reproductions.2.results.physical.1.factories }} | {{ reproductions.2.results.physical.1.physical_qubits | n }} | {{ reproductions.2.results.physical.1.runtime_seconds | g }} |
| Neutral atoms, erasure conversion | {{ reproductions.2.results.physical.2.code.cycle_time_ns | n }} | {{ reproductions.2.results.physical.2.code.distance }} | {{ reproductions.2.results.physical.2.factories }} | {{ reproductions.2.results.physical.2.physical_qubits | n }} | {{ reproductions.2.results.physical.2.runtime_seconds | g }} |

Every QLX scenario allows a failure probability of
{{ reproductions.2.results.physical.0.error_budget | g }} per shot at a physical error rate of
{{ reproductions.2.results.physical.0.architecture.physical_error_rate | g }}. The second and third
rows move the device to a neutral-atom array with a code cycle of one millisecond. There the CCZ
states come from blocks of a tricycle code, whose checks need qubits that can be moved. In the
third row most errors are converted to erasures, which raises the threshold of the surface code.

QLX ran with a correction that the script of the record applies while it runs. The alpha release
hands a logical qubit to a gate as a patch and its syndrome record. After a gate on two or three
qubits its scheduler and its count of gates lose the later qubits of that gate, and later gates on
them get no task. The script pairs the values by type, and the schedule then holds all
{{ reproductions.2.results.physical.0.tool_counts.required_tasks | n }} tasks that the
circuit requires. As shipped it holds
{{ reproductions.2.results.physical.0.tool_counts.as_shipped_scheduled_tasks | n }} of them,
with {{ reproductions.2.results.physical.0.tool_counts.as_shipped_scheduled_state_injections | n }}
of the {{ reproductions.2.results.physical.0.tool_counts.magic_state_count | n }} injections
of a magic state. As shipped the script selects code distances
{{ reproductions.2.results.physical.0.tool_counts.as_shipped_code_distance }}, {{ reproductions.2.results.physical.1.tool_counts.as_shipped_code_distance }} and
{{ reproductions.2.results.physical.2.tool_counts.as_shipped_code_distance }} for the three rows, with
{{ reproductions.2.results.physical.0.tool_counts.as_shipped_physical_qubits | n }},
{{ reproductions.2.results.physical.1.tool_counts.as_shipped_physical_qubits | n }} and
{{ reproductions.2.results.physical.2.tool_counts.as_shipped_physical_qubits | n }} physical qubits,
run times per shot of {{ reproductions.2.results.physical.0.tool_counts.as_shipped_runtime_seconds | g }},
{{ reproductions.2.results.physical.1.tool_counts.as_shipped_runtime_seconds | g }} and
{{ reproductions.2.results.physical.2.tool_counts.as_shipped_runtime_seconds | g }} s and failure probabilities of
{{ reproductions.2.results.physical.0.tool_counts.as_shipped_achieved_error | g }},
{{ reproductions.2.results.physical.1.tool_counts.as_shipped_achieved_error | g }} and
{{ reproductions.2.results.physical.2.tool_counts.as_shipped_achieved_error | g }}. With the correction the failure
probabilities are {{ reproductions.2.results.physical.0.achieved_error | g }},
{{ reproductions.2.results.physical.1.achieved_error | g }} and
{{ reproductions.2.results.physical.2.achieved_error | g }}, and the table above gives the rest.
`results.json` holds both sets of figures for every row. NVIDIA has not reviewed the correction.

**A third tool and another code.** IBM publishes a compiler for its bicycle architecture, in which
the logical qubits sit in blocks of a bivariate bicycle code and are measured through a logical
processing unit beside each block. We gave it the same file. Qiskit first rewrites the circuit as
Pauli rotations with seven T gates per Toffoli. The compiler then synthesizes each rotation of
another angle, with about {{ reproductions.3.results.physical.0.t_states_per_rotation }} T gates.

| scenario | physical error rate | modules | T injections | physical qubits | run time per shot (s) | failure probability |
|---|---|---|---|---|---|---|
| Two-gross code | {{ reproductions.3.results.physical.0.architecture.physical_error_rate | g }} | {{ reproductions.3.results.physical.0.tool_counts.modules | n }} | {{ reproductions.3.results.physical.0.tool_counts.t_injections | n }} | {{ reproductions.3.results.physical.0.physical_qubits | n }} | {{ reproductions.3.results.physical.0.runtime_seconds | g }} | {{ reproductions.3.results.physical.0.achieved_error | g }} |
| Two-gross code, lower error rate | {{ reproductions.3.results.physical.1.architecture.physical_error_rate | g }} | {{ reproductions.3.results.physical.1.tool_counts.modules | n }} | {{ reproductions.3.results.physical.1.tool_counts.t_injections | n }} | {{ reproductions.3.results.physical.1.physical_qubits | n }} | {{ reproductions.3.results.physical.1.runtime_seconds | g }} | {{ reproductions.3.results.physical.1.achieved_error | g }} |

Both rows use the two-gross code, which holds twelve logical qubits in 288 data qubits at distance
18. The physical qubits are those of Table 1 of Yoder et al. (2025) for the modules and one T
factory. The paper counts time in physical operations and gives no duration, so the run time
assumes one syndrome cycle per microsecond. The gross code is absent because the circuit fails on
it with a probability above the budget at both error rates.

**A cost table for trapped ions.** For the walking cat architecture of Tripier et al. (2026) we
found no tool that takes a circuit, so this row applies the tables of the paper to the gate counts.
The machine has {{ reproductions.4.results.physical.0.tool_counts.memory_blocks | n }} code blocks
and {{ reproductions.4.results.physical.0.logical_qubits | n }} logical qubits at a physical error
rate of {{ reproductions.4.results.physical.0.architecture.physical_error_rate | g }}. It needs
{{ reproductions.4.results.physical.0.physical_qubits | n }} physical qubits and
{{ reproductions.4.results.physical.0.runtime_seconds | n }} s per shot, with a failure estimate of
{{ reproductions.4.results.physical.0.achieved_error | g }}. The run time takes the paper's rate for
its own compiled factoring circuit, and the failure estimate is our sum of the paper's error rates.

**A compiler for QLDPC codes.** The PBC compiler of Anand et al. (2026), for Pauli-based
computation, takes a Clifford+T circuit,
rewrites it as Pauli product measurements and schedules them on a QLDPC memory with code surgery,
against a periodic supply of magic states. Its gridsynth step lowers the file to
{{ reproductions.0.results.physical.1.tool_counts.t_like | n }} T-like rotations, about
{{ reproductions.0.results.physical.1.t_states_per_rotation }} T gates per rotation. Their minimum depth is
{{ reproductions.0.results.physical.1.tool_counts.depth | n }} layers, and a measurement acts on
{{ reproductions.0.results.physical.1.tool_counts.mean_pauli_weight }} qubits on average. That is above the size at which the compiler is run on pieces. The file is six identical Trotter steps, so one step was lowered with a sixth of the synthesis budget and compiled. The depth and the makespans are six times those of the step. The six lowered steps hold exactly the T-like rotations of the whole file.

| factories | period (cycles) | d | makespan (cycles) | run time per shot (s) | batches in the highest tier |
|---|---|---|---|---|---|
| {{ reproductions.0.results.physical.0.tool_counts.factories }} | {{ reproductions.0.results.physical.0.tool_counts.period_cycles }} | {{ reproductions.0.results.physical.0.code.distance }} | {{ reproductions.0.results.physical.0.tool_counts.makespan_cycles | n }} | {{ reproductions.0.results.physical.0.runtime_seconds | g }} | {{ reproductions.0.results.physical.0.tool_counts.batches_tier3 | n }} of {{ reproductions.0.results.physical.0.tool_counts.batches | n }} |
| {{ reproductions.0.results.physical.1.tool_counts.factories }} | {{ reproductions.0.results.physical.1.tool_counts.period_cycles }} | {{ reproductions.0.results.physical.1.code.distance }} | {{ reproductions.0.results.physical.1.tool_counts.makespan_cycles | n }} | {{ reproductions.0.results.physical.1.runtime_seconds | g }} | {{ reproductions.0.results.physical.1.tool_counts.batches_tier3 | n }} of {{ reproductions.0.results.physical.1.tool_counts.batches | n }} |
| {{ reproductions.0.results.physical.2.tool_counts.factories }} | {{ reproductions.0.results.physical.2.tool_counts.period_cycles }} | {{ reproductions.0.results.physical.2.code.distance }} | {{ reproductions.0.results.physical.2.tool_counts.makespan_cycles | n }} | {{ reproductions.0.results.physical.2.runtime_seconds | g }} | {{ reproductions.0.results.physical.2.tool_counts.batches_tier3 | n }} of {{ reproductions.0.results.physical.2.tool_counts.batches | n }} |
| {{ reproductions.0.results.physical.3.tool_counts.factories }} | {{ reproductions.0.results.physical.3.tool_counts.period_cycles }} | {{ reproductions.0.results.physical.3.code.distance }} | {{ reproductions.0.results.physical.3.tool_counts.makespan_cycles | n }} | {{ reproductions.0.results.physical.3.runtime_seconds | g }} | {{ reproductions.0.results.physical.3.tool_counts.batches_tier3 | n }} of {{ reproductions.0.results.physical.3.tool_counts.batches | n }} |
| {{ reproductions.0.results.physical.4.tool_counts.factories }} | {{ reproductions.0.results.physical.4.tool_counts.period_cycles }} | {{ reproductions.0.results.physical.4.code.distance }} | {{ reproductions.0.results.physical.4.tool_counts.makespan_cycles | n }} | {{ reproductions.0.results.physical.4.runtime_seconds | g }} | {{ reproductions.0.results.physical.4.tool_counts.batches_tier3 | n }} of {{ reproductions.0.results.physical.4.tool_counts.batches | n }} |
| {{ reproductions.0.results.physical.5.tool_counts.factories }} | {{ reproductions.0.results.physical.5.tool_counts.period_cycles }} | {{ reproductions.0.results.physical.5.code.distance }} | {{ reproductions.0.results.physical.5.tool_counts.makespan_cycles | n }} | {{ reproductions.0.results.physical.5.runtime_seconds | g }} | {{ reproductions.0.results.physical.5.tool_counts.batches_tier3 | n }} of {{ reproductions.0.results.physical.5.tool_counts.batches | n }} |
| {{ reproductions.0.results.physical.6.tool_counts.factories }} | {{ reproductions.0.results.physical.6.tool_counts.period_cycles }} | {{ reproductions.0.results.physical.6.code.distance }} | {{ reproductions.0.results.physical.6.tool_counts.makespan_cycles | n }} | {{ reproductions.0.results.physical.6.runtime_seconds | g }} | {{ reproductions.0.results.physical.6.tool_counts.batches_tier3 | n }} of {{ reproductions.0.results.physical.6.tool_counts.batches | n }} |
| {{ reproductions.0.results.physical.7.tool_counts.factories }} | {{ reproductions.0.results.physical.7.tool_counts.period_cycles }} | {{ reproductions.0.results.physical.7.code.distance }} | {{ reproductions.0.results.physical.7.tool_counts.makespan_cycles | n }} | {{ reproductions.0.results.physical.7.runtime_seconds | g }} | {{ reproductions.0.results.physical.7.tool_counts.batches_tier3 | n }} of {{ reproductions.0.results.physical.7.tool_counts.batches | n }} |
| {{ reproductions.0.results.physical.8.tool_counts.factories }} | {{ reproductions.0.results.physical.8.tool_counts.period_cycles }} | {{ reproductions.0.results.physical.8.code.distance }} | {{ reproductions.0.results.physical.8.tool_counts.makespan_cycles | n }} | {{ reproductions.0.results.physical.8.runtime_seconds | g }} | {{ reproductions.0.results.physical.8.tool_counts.batches_tier3 | n }} of {{ reproductions.0.results.physical.8.tool_counts.batches | n }} |
| {{ reproductions.0.results.physical.9.tool_counts.factories }} | {{ reproductions.0.results.physical.9.tool_counts.period_cycles }} | {{ reproductions.0.results.physical.9.code.distance }} | {{ reproductions.0.results.physical.9.tool_counts.makespan_cycles | n }} | {{ reproductions.0.results.physical.9.runtime_seconds | g }} | {{ reproductions.0.results.physical.9.tool_counts.batches_tier3 | n }} of {{ reproductions.0.results.physical.9.tool_counts.batches | n }} |

The scheduler runs batches of commuting measurements one after another. A batch takes d cycles in
the two lowest surgery tiers, 2d or 4d in the others, rounded up to whole factory periods. The
tool's last stage, which sizes the code-surgery space, was not run, so the rows have no physical
qubits. The run time assumes one cycle per microsecond.

## How to read the comparison

The logical counts are two readings of one file, so their agreement checks the counting and the
file. It does not check the circuit against the physics, which the source does with its own
simulations. The run time per shot is {{ comparisons[aspect=runtime_seconds].ratio | x }} the
source's wall time. The source's figure comes from a rate of T gates and of layers, while the
estimator schedules lattice surgery at distance {{ reproductions.1.results.physical.0.code.distance }} and uses
{{ reproductions.1.results.physical.0.t_states_per_rotation }} T states per rotation. After layout
the {{ reproductions.1.results.logical.num_qubits | n }} qubits of the circuit become
{{ reproductions.1.results.physical.0.logical_qubits | n }} logical qubits.

With ten factories QLX schedules one shot in
{{ reproductions.2.results.physical.0.runtime_seconds | g }} s. The source's wall rule gives
{{ reported.figures.runtime_seconds.value | g }} s, and the QDK with at most ten factories gives
{{ reproductions.1.results.physical.4.runtime_seconds | g }} s. The two tools use different factory
models. In QLX a Toffoli consumes one CCZ state from a catalysed factory, while in the first QDK
scenario it is built from T states. QLX needs
{{ reproductions.2.results.physical.0.physical_qubits | n }} physical qubits at distance
{{ reproductions.2.results.physical.0.code.distance }}, of which
{{ reproductions.2.results.physical.0.factory_qubits | n }} are in the factories.

On the two-gross code the compiler needs
{{ reproductions.3.results.physical.0.physical_qubits | n }} physical qubits at the same error rate
and {{ reproductions.3.results.physical.0.runtime_seconds | g }} s per shot. The architecture has
one T factory, and every T gate is a measurement across the modules that takes several thousand
physical operations. The surface-code estimates use many factories and far more qubits.

With ten factories every ten cycles at d = 13 the PBC compiler schedules one shot in
{{ reproductions.0.results.physical.1.runtime_seconds | g }} s, against {{ reproductions.1.results.physical.0.runtime_seconds | g }} s
from the QDK. The makespan of the unitary variant is 0.75 times the QDK's run time for the record's circuit, although the compiler schedules 2.05 times as many T gates as the fold of that variant. The QDK's run time follows the rotation depth of the record's circuit, which is 1.9 times that of the unitary variant. Of the compiler's batches, 38 percent are in the highest surgery tier.

## What this does not show

The file holds the six evolution steps only. The initial state, the Hadamard test and the observable are not built, so a full shot of the benchmark has more qubits and gates than this record. The source verified the circuit block by block and did not run it as one statevector.

The bicycle and PBC compilers alone synthesized the rotations, and the QDK compiled no layout or
schedule of the circuit. The figures are for one shot. The source's shot counts multiply the run time and do not
change the qubit count.

## Reproducing this result

The reproduction is a script, `reproductions/qdk-2026-12/reproduce.py`, which reads the
circuit file beside it and needs only the `qdk` package. It runs in about
{{ reproductions.1.run.duration_seconds | n }} seconds in the environment pinned by
`requirements.lock.txt` (Python {{ reproductions.1.results.tooling.python }}):

```bash
pip install -r claims/su2-bt-2p1d-transport-lamm-2026/reproductions/qdk-2026-12/requirements.lock.txt
qacclaims execute claims/su2-bt-2p1d-transport-lamm-2026/reproductions/qdk-2026-12
```

The second command reruns the script and reports any difference from the committed `results.json`.

The QLX reproduction, `reproductions/qlx-2026-12/reproduce.py`, runs on the QLX alpha
container image, which NVIDIA distributes and which is not part of the record. `results.json`
records the image id, `sha256:8e545a9292d41cb23e147dbb4bae0384d11dc4937fda917a258922776e6126bc`. This run used the files of that image outside the
container, after a check of their checksum. The script schedules every piece twice, as shipped and
corrected, and took {{ reproductions.2.run.duration_seconds | hours }} on one core of a
32-core workstation.

The bicycle reproduction, `reproductions/tour-de-gross-2026-12/reproduce.py`, needs Qiskit and
the two binaries of IBM's compiler, built from its public source at commit `ad97e823fc40`. The
script takes about {{ reproductions.3.run.duration_seconds | n }} seconds.

The PBC reproduction, `reproductions/pbc-2026-12/reproduce.py`, needs Python 3.13 with
the packages of the compiler's `requirements-lock.txt` and a checkout of its public source at commit
`b88d53ff0a26`. The script took {{ reproductions.0.run.duration_seconds | hours }} on a 32-core
workstation.

The cost table, `reproductions/vendor-tables-2026-12/reproduce.py`, needs the Python standard
library only.

The record uses figure keys and input fields that QAC's schema v1.0 does not have. They are listed in
`qac/schema_proposal` of the [source repository]({{ links[label=Source repository].url }}).
