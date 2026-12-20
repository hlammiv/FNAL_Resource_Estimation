<!-- Rendered by `qacclaims build` from narrative.md. Edit narrative.md; this file is regenerated. -->

# One shot of the Hadamard test for a 4He matrix element

*Henry Lamm, Fermilab. Draft proposed to the Quantum Applications Center (QAC). It has not been reviewed by QAC.*
*Numbers on this page are rendered from the claim record. The record's numbers come from `reproductions/qdk-2026-12/results.json`.*

## The claim

Chapter 3 of the Fermilab report *A Program for Scientific Quantum Utility at Fermilab* takes nuclear matrix elements for muon conversion and neutrinoless double beta decay as an application. Its 2028 benchmark is a Hadamard test for a ground-state matrix element of 4He in a space of 40 single-particle modes. One shot loads the ground state from D classical configurations and applies one controlled query of a block encoding of the operator. The source gives a range for D = 100 to 600, and this record is the D = 600 end. The [source repository](https://github.com/hlammiv/FNAL_Resource_Estimation) holds the resource model and a gate-level circuit of one shot. Read literally, the source claims:

> One shot of a Hadamard test for a ground-state matrix element of 4He, with the state loaded from 600 configurations, needs about 5.1 × 10⁴ T gates on 91 to 106 logical qubits.

The source reports 106 logical qubits at the upper end of its range and 5.14 × 10⁴ T gates per shot. That T count is the chapter model's at 600 configurations, as it stands since a ruling of the chapter's author on 2026-12-19, made after the circuit was built. The model counts the operator's 24 Pauli strings, the load as the circuit builds it and each AND ancilla erased by a measurement, and its Hadamard-test shot has no inverse of the coefficient preparation. That shot has 12,691 Toffoli gates and 41 rotations. The circuit has 12,691 Toffoli gates, 29 rotations and 1 T gate, which the record reports as the source's counts. Under the source's conventions they fold to 51,224 T gates, 0.996 of the model's figure. The conventions are 4 T gates per AND gate and none for its erasure by a measurement, the T gates written in the circuit, and repeat-until-success synthesis of the rotations at a total synthesis error of 0.01 per shot. The Toffoli gates agree line by line. The model keeps a generic tree of 31 rotation angles for the coefficient preparation, where the circuit has 19. The reported counts thus do not fold exactly to the reported T count.

The source states no physical model. Its only physical figure is a wall time of
0.098341 s per shot. It is the larger of one T gate per
microsecond, with about 10 factories, and ten
microseconds per layer of the reaction depth, plus 0.1 ms.

## What we did

The circuit is published as an OpenQASM 3 file, [`circuits/ch03_he4_dipole_hadamard/he4_dipole_D600_measured_noprepdag.qasm`](https://github.com/hlammiv/FNAL_Resource_Estimation/blob/main/circuits/ch03_he4_dipole_hadamard/he4_dipole_D600_measured_noprepdag.qasm). It is the shot without the inverse of the coefficient preparation, which the model counts since the ruling. The source's other exported files keep that block, and the record's file is one of them with the block removed. It erases each AND ancilla by a measurement and classically controlled Clifford gates, the chapter's stated convention. The source also publishes a unitary variant, in which a second Toffoli erases each ancilla. A tool that cannot take feed-forward ran that variant, and the record says so where it did. The source's circuit directory records how the circuit was checked. The builder's checker and a checker by a reviewer who did not write the generator each ran the 106-qubit file with the block whole from the QASM text as a sparse statevector, with four records of measurement outcomes, to a deviation of 4.7e-13 or less. The record's file was recounted and compared with the generator, and it was not run whole. At D = 100 the file with the block removed was run whole and gave the same expectation value to 1e-12. The files were run on the one input state they are built for, and their rotation synthesis was not simulated. We gave the file to the [QDK](https://github.com/microsoft/qdk) (version 1.33.1) and did not use the source's own counting code.

**Logical counts.** The QDK finds 106 qubits,
12,691 Toffoli gates,
1 T gate,
29 rotations and
12,692 measurements over
1 controlled query of the block encoding. The source's fold applied
to these counts gives 51,224 T gates per shot,
1.00× the reported figure. The fold is the circuit's own T count, and the reported figure is the model's. The two have the same Toffoli gates. The model counts 31 angles in the rotation tree of the coefficient preparation where the circuit has 19. The Toffoli count is 1.00× the reported one. The file holds the 106 qubits that the source states for the shot at this end of its range.

**Physical resources.** We ran the QDK resource estimator on the same file for one shot. The first
two scenarios are those of QAC's
[FeMoCo record](https://github.com/QuantumApplicationsCenter/qac-claims/tree/main/claims/femoco-low-2025),
so that the two records can be compared. Here the estimator selects the code distance, since the
source states none.

| scenario | error rate | code cycle (ns) | code distance | factories | physical qubits | run time per shot (s) |
|---|---|---|---|---|---|---|
| Litinski T factories | 0.001 | 1,000 | 15 | 3×T | 122,967 | 0.764625 |
| CCX factories | 0.001 | 1,000 | 15 | 1×T, 13×CCX | 168,119 | 0.764625 |
| Lower error rate | 0.0001 | 1,000 | 7 | 3×T | 26,001 | 0.356825 |
| Slow clock | 0.001 | 600,000 | 15 | 3×T | 122,967 | 458.775 |
| Source convention | 0.001 | 1,000 | 13 | 4×T | 100,371 | 0.662285 |
| Cultivation | 0.001 | 1,000 | 15 | 2×T | 110,033 | 0.764625 |
| Neutral atoms | 0.001 | 1,317,920 | 15 | 1×T | 113,727 | 1007.71 |
| Majorana qubits | 1e-05 | 25,000 | 5 | 13×T | 53,003 | 1.47828 |
| Slow clock, lower error rate | 0.0001 | 600,000 | 7 | 3×T | 26,001 | 214.095 |

Every scenario allows a failure probability of
0.01 per shot except the source convention,
which uses the source's budget of 0.11 and at
most 10 factories. The last four rows change
the hardware. Cultivation grows the T states inside surface-code patches on the device of the first
row. The neutral-atom and Majorana rows use the qubit models that ship with the QDK, each with its
own form of the surface code. The last row is the slow clock at an error rate of one in ten thousand.

The estimator counts each of the 12,692 measurements as one logical step, which is about a quarter of the steps of this circuit. The source counts ten microseconds per layer of them on the longest path. The classically controlled gates are Clifford gates and add no count.

**A second tool.** We also gave the file to CUDA-Q Logical (QLX), which replays it gate by gate and
schedules every operation on a surface-code device. QLX finds
12,691 Toffoli gates,
1 T gate and
29 rotations on
106 qubits. QLX does not choose the number of
factories, so the device has the source's 10.
Each rotation is a ladder of 16 T gates,
which is the source's synthesis rule rounded up.

| scenario | code cycle (ns) | code distance | factories | physical qubits | run time per shot (s) |
|---|---|---|---|---|---|
| Ten factories | 1,000 | 15 | 9×CCZ, 1×T | 205,480 | 0.065023 |
| Neutral atoms, tricycle CCZ blocks | 1,000,000 | 15 | 9×CCZ, 1×T | 102,340 | 95.086 |
| Neutral atoms, erasure conversion | 1,000,000 | 9 | 9×CCZ, 1×T | 41,284 | 95.086 |

Every QLX scenario allows a failure probability of
0.01 per shot at a physical error rate of
0.001. The second and third
rows move the device to a neutral-atom array with a code cycle of one millisecond. There the CCZ
states come from blocks of a tricycle code, whose checks need qubits that can be moved. In the
third row most errors are converted to erasures, which raises the threshold of the surface code.

QLX ran with a correction that the script of the record applies while it runs. The alpha release
hands a logical qubit to a gate as a patch and its syndrome record. After a gate on two or three
qubits its scheduler and its count of gates lose the later qubits of that gate, and later gates on
them get no task. The script pairs the values by type, and the schedule then holds all
149,641 tasks that the
circuit requires. As shipped it holds
134,513 of them,
with 12,159
of the 13,156 injections
of a magic state. As shipped the script selects code distances
15, 15 and
9 for the three rows, with
205,480,
102,340 and
41,284 physical qubits,
run times per shot of 0.063208,
93.404 and
93.404 s and failure probabilities of
0.00205995,
0.00301952 and
0.00245606. With the correction the failure
probabilities are 0.0021222,
0.00307755 and
0.0025032, and the table above gives the rest.
`results.json` holds both sets of figures for every row. NVIDIA has not reviewed the correction.

The file has mid-circuit measurements with feed-forward. QLX takes them as non-destructive measurements and schedules each classically controlled gate on every outcome, with no wait for the outcome. Its run time is thus a lower figure for a machine that must wait.

**A third tool and another code.** IBM publishes a compiler for its bicycle architecture, in which the logical qubits sit in blocks of a bivariate bicycle code and are measured through a logical processing unit beside each block. Its input has no classical condition, and Qiskit's rewriting into Pauli rotations stops at a classically controlled gate. This reproduction thus ran the unitary variant of the circuit. That file has 25,382 Toffoli gates and folds to 101,988 T gates, 1.99 times the record's circuit. Nothing was scaled back to the measured circuit. Qiskit rewrites the file as Pauli rotations with seven T gates per Toffoli. The compiler then synthesizes each rotation of another angle, with about 36 T gates.

| scenario | physical error rate | modules | T injections | physical qubits | run time per shot (s) | failure probability |
|---|---|---|---|---|---|---|
| Two-gross code | 0.001 | 10 | 178,731 | 8,138 | 83.8961 | 0.00509465 |
| Two-gross code, lower error rate | 0.0001 | 10 | 178,731 | 26,295 | 82.0818 | 1.51999e-12 |

Both rows use the two-gross code, which holds twelve logical qubits in 288 data qubits at distance 18. The physical qubits are those of Table 1 of Yoder et al. (2025) for the modules and one T factory. The paper counts time in physical operations and gives no duration, so the run time assumes one syndrome cycle per microsecond. The gross code was not run on this circuit.

**A cost table for trapped ions.** For the walking cat architecture of Tripier et al. (2026) we found no tool that takes a circuit, so this row applies the tables of the paper to the gate counts of the record's circuit. The machine has 34 code blocks and 204 logical qubits at a physical error rate of 0.0001. It needs 13,264 physical qubits and 2,385 s per shot, with a failure estimate of 0.00445001. The run time takes the paper's rate for its own compiled factoring circuit, and the failure estimate is our sum of the paper's error rates. The 12,691 measurements with feed-forward add no time and no failure term in the table. Whether the paper's rate already contains such time was not checked.

**A compiler for QLDPC codes.** The PBC compiler of Anand et al. (2026), for Pauli-based computation, takes a unitary Clifford+T circuit and stops at a classically controlled gate. This reproduction thus also ran the unitary variant. The compiler rewrites it as Pauli product measurements and schedules them on a QLDPC memory with code surgery, against a periodic supply of magic states. Its lowering gives 172,781 T-like rotations, 1.69 times the source's fold of the same file. Their minimum depth is 20,849 layers, and a measurement acts on 3.827 qubits on average. That count is above the size at which the compiler is run on pieces. The file is one shot, so the lowered circuit was cut into nine consecutive pieces of equal T count, each compiled on its own. The depth and the makespans are sums over the pieces. The tool's merge of rotations about the same axis leaves 47,337 measurements, fewer than the T count of the measured circuit. The factor of 1.99 between the two variants thus does not carry into the schedule.

| factories | period (cycles) | d | makespan (cycles) | run time per shot (s) | batches in the highest tier |
|---|---|---|---|---|---|
| 10 | 10 | 8 | 222,542 | 0.222542 | 238 of 20,890 |
| 10 | 10 | 13 | 433,777 | 0.433777 | 238 of 20,890 |
| 10 | 50 | 8 | 1,044,122 | 1.04412 | 238 of 20,890 |
| 10 | 50 | 13 | 1,056,067 | 1.05607 | 238 of 20,890 |
| 10 | 100 | 8 | 2,088,172 | 2.08817 | 238 of 20,890 |
| 10 | 100 | 13 | 2,088,217 | 2.08822 | 238 of 20,890 |
| 4 | 100 | 8 | 2,136,272 | 2.13627 | 232 of 21,371 |
| 4 | 100 | 13 | 2,136,317 | 2.13632 | 232 of 21,371 |
| 30 | 10 | 8 | 222,192 | 0.222192 | 238 of 20,856 |
| 30 | 10 | 13 | 433,087 | 0.433087 | 238 of 20,856 |

The scheduler runs batches of commuting measurements one after another. A batch takes d cycles in
the two lowest surgery tiers, 2d or 4d in the others, rounded up to whole factory periods. The
tool's last stage, which sizes the code-surgery space, was not run, so the rows have no physical
qubits. The run time assumes one cycle per microsecond.

## How to read the comparison

The logical counts are two readings of one file, so their agreement checks the counting and the
file. It does not check the circuit against the physics, which the source does with its own
simulations. The run time per shot is 7.8× the
source's wall time. The source's figure comes from a rate of T gates and of layers, while the
estimator schedules lattice surgery at distance 15 and uses
12 T states per rotation. After layout
the 106 qubits of the circuit become
243 logical qubits.

With ten factories QLX schedules one shot in
0.065023 s. The source's wall rule gives
0.098341 s, and the QDK with at most ten factories gives
0.662285 s. The two tools use different factory
models. In QLX a Toffoli consumes one CCZ state from a catalysed factory, while in the first QDK
scenario it is built from T states. QLX needs
205,480 physical qubits at distance
15, of which
110,292 are in the factories.

On the two-gross code the compiler needs 8,138 physical qubits at the same error rate and 83.8961 s per shot, for the unitary variant of the circuit. The architecture has one T factory, and every T gate is a measurement across the modules that takes several thousand physical operations. The surface-code estimates use many factories and far more qubits. For this circuit the run time is nearly the same at the two error rates, where every other record of this set is 1.9 to 3.7 times faster at the lower one. The compiled circuit has 58 measurements inside a module per T injection, and the other records have at most 11. A trace of the compiled instructions gives the cause. Qiskit moves the Clifford gates to the end of the circuit, and the rotations of the Toffoli gates then carry the CNOT gates before them. They act on 12 qubits on average and touch 3.9 of the 10 modules, where the rotations of the other records act on 1.7 to 3.6 qubits and touch 1.3 to 2.2 modules. The compiler measures every touched module, with 13 measurements per module here. The presets of the tool shorten only the T injection at the lower rate. The injection is made on the module beside the factory while the other modules measure, so it does not set the run time. One module, which holds ten qubits of the ancilla pool, is in 82 percent of the rotations, and its instructions take 87 percent of the run time. Eight other orders of the qubits gave no run that was faster at both error rates. These are figures of side runs and are in no record.

With ten factories every ten cycles at d = 13 the PBC compiler schedules one shot in
0.433777 s, against 0.764625 s
from the QDK. The two tools ran different variants of the circuit. Tripling the factories changes the makespan by 0.2 percent, so the number of factories does not set it. The factory period does, because each batch is rounded up to whole periods. A period of 50 cycles gives 2.4 times the makespan and a period of 100 cycles 4.8 times. Of the batches, 96 percent are in the second of the four surgery tiers, at d cycles.

## What this does not show

The loaded state is the study's stand-in for the 4He ground state and not a chiral one. The circuit's rotation tree has 19 angles where the model counts 31, and that is the whole difference between the two T counts. The circuit leaves out the inverse of the coefficient preparation, as the model's Hadamard-test shot does. A circuit that reuses the block encoding needs it. The shot is under 100,000 T gates only with measured erasure, the chapter's stated convention. With a second Toffoli per ancilla it has 101,988 T gates, and that is the variant the bicycle and PBC compilers ran. The model's T depth assumes a tree of AND gates that is not built. The circuit builds a ladder of 12,666 layers, 25,321 with the erasure measurements, and the model records that depth with a shot time of 0.253 s. The record's file was not run whole as a statevector. The counts are upper bounds and were not minimized. The cut at 600 configurations falls inside a group of equal amplitudes, so the loaded state and the checksum of the file depend on the data file.

The bicycle and PBC compilers alone synthesized the rotations, and the QDK compiled no layout or
schedule of the circuit. The figures are for one shot. The source's shot counts multiply the run time and do not
change the qubit count.

## Reproducing this result

The reproduction is a script, `reproductions/qdk-2026-12/reproduce.py`, which reads the
circuit file beside it and needs only the `qdk` package. It runs in about
8 seconds in the environment pinned by
`requirements.lock.txt` (Python 3.10.22):

```bash
pip install -r claims/he4-dipole-hadamard-lamm-2026/reproductions/qdk-2026-12/requirements.lock.txt
qacclaims execute claims/he4-dipole-hadamard-lamm-2026/reproductions/qdk-2026-12
```

The second command reruns the script and reports any difference from the committed `results.json`.

The QLX reproduction, `reproductions/qlx-2026-12/reproduce.py`, runs on the QLX alpha
container image, which NVIDIA distributes and which is not part of the record. `results.json`
records the image id, `sha256:8e545a9292d41cb23e147dbb4bae0384d11dc4937fda917a258922776e6126bc`. This run used the files of that image outside the
container, after a check of their checksum. The script schedules every piece twice, as shipped and
corrected, and took 3.8 hours on one core of a
32-core workstation.

The bicycle reproduction, `reproductions/tour-de-gross-2026-12/reproduce.py`, needs Qiskit and
the two binaries of IBM's compiler, built from its public source at commit `ad97e823fc40`. The
script takes about 266 seconds.

The PBC reproduction, `reproductions/pbc-2026-12/reproduce.py`, needs Python 3.13 with the packages of the compiler's `requirements-lock.txt` and a checkout of its public source at commit `b88d53ff0a26`. The run in `run.json` compiled three pieces at a time and took 44.5 minutes on a 32-core workstation. The stage times of that run add up to 2.2 hours, which is the serial time on one machine. The sum is from the timing log of the run. It is in `qac/side_runs.json` of the source repository and not in the record.

The cost table, `reproductions/vendor-tables-2026-12/reproduce.py`, needs the Python standard
library only.

The record uses figure keys and input fields that QAC's schema v1.0 does not have. They are listed in
`qac/schema_proposal` of the [source repository](https://github.com/hlammiv/FNAL_Resource_Estimation).
