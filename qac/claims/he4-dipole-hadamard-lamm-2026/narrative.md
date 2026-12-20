# One shot of the Hadamard test for a 4He matrix element

*Henry Lamm, Fermilab. Draft proposed to the Quantum Applications Center (QAC). It has not been reviewed by QAC.*
*Numbers on this page are rendered from the claim record. The record's numbers come from `reproductions/qdk-2026-12/results.json`.*

## The claim

Chapter 3 of the Fermilab report *A Program for Scientific Quantum Utility at Fermilab* takes nuclear matrix elements for muon conversion and neutrinoless double beta decay as an application. Its 2028 benchmark is a Hadamard test for a ground-state matrix element of 4He in a space of 40 single-particle modes. One shot loads the ground state from D classical configurations and applies one controlled query of a block encoding of the operator. The source gives a range for D = 100 to 600, and this record is the D = 600 end. The [source repository]({{ links[label=Source repository].url }}) holds the resource model and a gate-level circuit of one shot. Read literally, the source claims:

> {{ headline }}

The source reports {{ reported.figures.logical_qubits.value | n }} logical qubits at the upper end of its range and {{ reported.figures.hard_operations.value | sci }} T gates per shot. That T count is the chapter model's at 600 configurations, as it stands since a ruling of the chapter's author on 2026-12-19, made after the circuit was built. The model counts the operator's 24 Pauli strings, the load as the circuit builds it and each AND ancilla erased by a measurement, and its Hadamard-test shot has no inverse of the coefficient preparation. That shot has 12,691 Toffoli gates and 41 rotations. The circuit has {{ reported.figures.toffoli_count.value | n }} Toffoli gates, {{ reported.figures.rotation_count.value | n }} rotations and {{ reported.figures.t_count.value | n }} T gate, which the record reports as the source's counts. Under the source's conventions they fold to 51,224 T gates, 0.996 of the model's figure. The conventions are {{ assumptions_as_reported.t_gates_per_toffoli.value }} T gates per AND gate and none for its erasure by a measurement, the T gates written in the circuit, and repeat-until-success synthesis of the rotations at a total synthesis error of {{ assumptions_as_reported.synthesis_error_per_shot.value | g }} per shot. The Toffoli gates agree line by line. The model keeps a generic tree of 31 rotation angles for the coefficient preparation, where the circuit has 19. The reported counts thus do not fold exactly to the reported T count.

The source states no physical model. Its only physical figure is a wall time of
{{ reported.figures.runtime_seconds.value | g }} s per shot. It is the larger of one T gate per
microsecond, with about {{ assumptions_as_reported.magic_state_factories.value }} factories, and ten
microseconds per layer of the reaction depth, plus 0.1 ms.

## What we did

The circuit is published as an OpenQASM 3 file, [`circuits/ch03_he4_dipole_hadamard/he4_dipole_D600_measured_noprepdag.qasm`]({{ links[label=Circuit file].url }}). It is the shot without the inverse of the coefficient preparation, which the model counts since the ruling. The source's other exported files keep that block, and the record's file is one of them with the block removed. It erases each AND ancilla by a measurement and classically controlled Clifford gates, the chapter's stated convention. The source also publishes a unitary variant, in which a second Toffoli erases each ancilla. A tool that cannot take feed-forward ran that variant, and the record says so where it did. The source's circuit directory records how the circuit was checked. The builder's checker and a checker by a reviewer who did not write the generator each ran the 106-qubit file with the block whole from the QASM text as a sparse statevector, with four records of measurement outcomes, to a deviation of 4.7e-13 or less. The record's file was recounted and compared with the generator, and it was not run whole. At D = 100 the file with the block removed was run whole and gave the same expectation value to 1e-12. The files were run on the one input state they are built for, and their rotation synthesis was not simulated. We gave the file to the [QDK]({{ links[label=QDK (resource estimator)].url }}) (version {{ reproductions.1.results.tooling.packages.qdk }}) and did not use the source's own counting code.

**Logical counts.** The QDK finds {{ reproductions.1.results.logical.num_qubits | n }} qubits,
{{ reproductions.1.results.logical.toffoli_count | n }} Toffoli gates,
{{ reproductions.1.results.logical.t_count | n }} T gate,
{{ reproductions.1.results.logical.rotation_count | n }} rotations and
{{ reproductions.1.results.logical.measurement_count | n }} measurements over
{{ reproductions.1.results.logical.walk_steps | n }} controlled query of the block encoding. The source's fold applied
to these counts gives {{ reproductions.1.figures.hard_operations.value | n }} T gates per shot,
{{ comparisons[aspect=hard_operations].ratio | x }} the reported figure. The fold is the circuit's own T count, and the reported figure is the model's. The two have the same Toffoli gates. The model counts 31 angles in the rotation tree of the coefficient preparation where the circuit has 19. The Toffoli count is {{ comparisons[aspect=toffoli_count].ratio | x }} the reported one. The file holds the {{ reported.figures.logical_qubits.value | n }} qubits that the source states for the shot at this end of its range.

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

The estimator counts each of the {{ reproductions.1.results.logical.measurement_count | n }} measurements as one logical step, which is about a quarter of the steps of this circuit. The source counts ten microseconds per layer of them on the longest path. The classically controlled gates are Clifford gates and add no count.

**A second tool.** We also gave the file to CUDA-Q Logical (QLX), which replays it gate by gate and
schedules every operation on a surface-code device. QLX finds
{{ reproductions.2.results.logical.toffoli_count | n }} Toffoli gates,
{{ reproductions.2.results.logical.t_count | n }} T gate and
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

The file has mid-circuit measurements with feed-forward. QLX takes them as non-destructive measurements and schedules each classically controlled gate on every outcome, with no wait for the outcome. Its run time is thus a lower figure for a machine that must wait.

**A third tool and another code.** IBM publishes a compiler for its bicycle architecture, in which the logical qubits sit in blocks of a bivariate bicycle code and are measured through a logical processing unit beside each block. Its input has no classical condition, and Qiskit's rewriting into Pauli rotations stops at a classically controlled gate. This reproduction thus ran the unitary variant of the circuit. That file has {{ reproductions.3.results.logical.toffoli_count | n }} Toffoli gates and folds to 101,988 T gates, 1.99 times the record's circuit. Nothing was scaled back to the measured circuit. Qiskit rewrites the file as Pauli rotations with seven T gates per Toffoli. The compiler then synthesizes each rotation of another angle, with about {{ reproductions.3.results.physical.0.t_states_per_rotation }} T gates.

| scenario | physical error rate | modules | T injections | physical qubits | run time per shot (s) | failure probability |
|---|---|---|---|---|---|---|
| Two-gross code | {{ reproductions.3.results.physical.0.architecture.physical_error_rate | g }} | {{ reproductions.3.results.physical.0.tool_counts.modules | n }} | {{ reproductions.3.results.physical.0.tool_counts.t_injections | n }} | {{ reproductions.3.results.physical.0.physical_qubits | n }} | {{ reproductions.3.results.physical.0.runtime_seconds | g }} | {{ reproductions.3.results.physical.0.achieved_error | g }} |
| Two-gross code, lower error rate | {{ reproductions.3.results.physical.1.architecture.physical_error_rate | g }} | {{ reproductions.3.results.physical.1.tool_counts.modules | n }} | {{ reproductions.3.results.physical.1.tool_counts.t_injections | n }} | {{ reproductions.3.results.physical.1.physical_qubits | n }} | {{ reproductions.3.results.physical.1.runtime_seconds | g }} | {{ reproductions.3.results.physical.1.achieved_error | g }} |

Both rows use the two-gross code, which holds twelve logical qubits in 288 data qubits at distance 18. The physical qubits are those of Table 1 of Yoder et al. (2025) for the modules and one T factory. The paper counts time in physical operations and gives no duration, so the run time assumes one syndrome cycle per microsecond. The gross code was not run on this circuit.

**A cost table for trapped ions.** For the walking cat architecture of Tripier et al. (2026) we found no tool that takes a circuit, so this row applies the tables of the paper to the gate counts of the record's circuit. The machine has {{ reproductions.4.results.physical.0.tool_counts.memory_blocks | n }} code blocks and {{ reproductions.4.results.physical.0.logical_qubits | n }} logical qubits at a physical error rate of {{ reproductions.4.results.physical.0.architecture.physical_error_rate | g }}. It needs {{ reproductions.4.results.physical.0.physical_qubits | n }} physical qubits and {{ reproductions.4.results.physical.0.runtime_seconds | n }} s per shot, with a failure estimate of {{ reproductions.4.results.physical.0.achieved_error | g }}. The run time takes the paper's rate for its own compiled factoring circuit, and the failure estimate is our sum of the paper's error rates. The {{ reproductions.4.results.physical.0.tool_counts.feed_forward_measurement_count | n }} measurements with feed-forward add no time and no failure term in the table. Whether the paper's rate already contains such time was not checked.

**A compiler for QLDPC codes.** The PBC compiler of Anand et al. (2026), for Pauli-based computation, takes a unitary Clifford+T circuit and stops at a classically controlled gate. This reproduction thus also ran the unitary variant. The compiler rewrites it as Pauli product measurements and schedules them on a QLDPC memory with code surgery, against a periodic supply of magic states. Its lowering gives {{ reproductions.0.results.physical.1.tool_counts.t_like | n }} T-like rotations, 1.69 times the source's fold of the same file. Their minimum depth is {{ reproductions.0.results.physical.1.tool_counts.depth | n }} layers, and a measurement acts on {{ reproductions.0.results.physical.1.tool_counts.mean_pauli_weight }} qubits on average. That count is above the size at which the compiler is run on pieces. The file is one shot, so the lowered circuit was cut into nine consecutive pieces of equal T count, each compiled on its own. The depth and the makespans are sums over the pieces. The tool's merge of rotations about the same axis leaves {{ reproductions.0.results.physical.1.tool_counts.t_like_simplified | n }} measurements, fewer than the T count of the measured circuit. The factor of 1.99 between the two variants thus does not carry into the schedule.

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

On the two-gross code the compiler needs {{ reproductions.3.results.physical.0.physical_qubits | n }} physical qubits at the same error rate and {{ reproductions.3.results.physical.0.runtime_seconds | g }} s per shot, for the unitary variant of the circuit. The architecture has one T factory, and every T gate is a measurement across the modules that takes several thousand physical operations. The surface-code estimates use many factories and far more qubits. For this circuit the run time is nearly the same at the two error rates, where every other record of this set is 1.9 to 3.7 times faster at the lower one. The compiled circuit has 58 measurements inside a module per T injection, and the other records have at most 11. A trace of the compiled instructions gives the cause. Qiskit moves the Clifford gates to the end of the circuit, and the rotations of the Toffoli gates then carry the CNOT gates before them. They act on 12 qubits on average and touch 3.9 of the 10 modules, where the rotations of the other records act on 1.7 to 3.6 qubits and touch 1.3 to 2.2 modules. The compiler measures every touched module, with 13 measurements per module here. The presets of the tool shorten only the T injection at the lower rate. The injection is made on the module beside the factory while the other modules measure, so it does not set the run time. One module, which holds ten qubits of the ancilla pool, is in 82 percent of the rotations, and its instructions take 87 percent of the run time. Eight other orders of the qubits gave no run that was faster at both error rates. These are figures of side runs and are in no record.

With ten factories every ten cycles at d = 13 the PBC compiler schedules one shot in
{{ reproductions.0.results.physical.1.runtime_seconds | g }} s, against {{ reproductions.1.results.physical.0.runtime_seconds | g }} s
from the QDK. The two tools ran different variants of the circuit. Tripling the factories changes the makespan by 0.2 percent, so the number of factories does not set it. The factory period does, because each batch is rounded up to whole periods. A period of 50 cycles gives 2.4 times the makespan and a period of 100 cycles 4.8 times. Of the batches, 96 percent are in the second of the four surgery tiers, at d cycles.

## What this does not show

The loaded state is the study's stand-in for the 4He ground state and not a chiral one. The circuit's rotation tree has 19 angles where the model counts 31, and that is the whole difference between the two T counts. The circuit leaves out the inverse of the coefficient preparation, as the model's Hadamard-test shot does. A circuit that reuses the block encoding needs it. The shot is under 100,000 T gates only with measured erasure, the chapter's stated convention. With a second Toffoli per ancilla it has 101,988 T gates, and that is the variant the bicycle and PBC compilers ran. The model's T depth assumes a tree of AND gates that is not built. The circuit builds a ladder of 12,666 layers, 25,321 with the erasure measurements, and the model records that depth with a shot time of 0.253 s. The record's file was not run whole as a statevector. The counts are upper bounds and were not minimized. The cut at 600 configurations falls inside a group of equal amplitudes, so the loaded state and the checksum of the file depend on the data file.

The bicycle and PBC compilers alone synthesized the rotations, and the QDK compiled no layout or
schedule of the circuit. The figures are for one shot. The source's shot counts multiply the run time and do not
change the qubit count.

## Reproducing this result

The reproduction is a script, `reproductions/qdk-2026-12/reproduce.py`, which reads the
circuit file beside it and needs only the `qdk` package. It runs in about
{{ reproductions.1.run.duration_seconds | n }} seconds in the environment pinned by
`requirements.lock.txt` (Python {{ reproductions.1.results.tooling.python }}):

```bash
pip install -r claims/he4-dipole-hadamard-lamm-2026/reproductions/qdk-2026-12/requirements.lock.txt
qacclaims execute claims/he4-dipole-hadamard-lamm-2026/reproductions/qdk-2026-12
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

The PBC reproduction, `reproductions/pbc-2026-12/reproduce.py`, needs Python 3.13 with the packages of the compiler's `requirements-lock.txt` and a checkout of its public source at commit `b88d53ff0a26`. The run in `run.json` compiled three pieces at a time and took {{ reproductions.0.run.duration_seconds | hours }} on a 32-core workstation. The stage times of that run add up to 2.2 hours, which is the serial time on one machine. The sum is from the timing log of the run. It is in `qac/side_runs.json` of the source repository and not in the record.

The cost table, `reproductions/vendor-tables-2026-12/reproduce.py`, needs the Python standard
library only.

The record uses figure keys and input fields that QAC's schema v1.0 does not have. They are listed in
`qac/schema_proposal` of the [source repository]({{ links[label=Source repository].url }}).
