<!-- Rendered by `qacclaims build` from narrative.md. Edit narrative.md; this file is regenerated. -->

# One time step of a free scalar field on de Sitter space

*Henry Lamm, Fermilab. Draft proposed to the Quantum Applications Center (QAC). It has not been reviewed by QAC.*
*Numbers on this page are rendered from the claim record. The record's numbers come from `reproductions/qdk-2026-12/results.json`.*

## The claim

Chapter 7 of the Fermilab report *A Program for Scientific Quantum Utility at Fermilab* takes particle production in an expanding universe as an application. Its 2028 benchmark is a free real scalar field on de Sitter space, on a periodic 4x4x4 lattice with the field amplitude on an eight-point grid per site. The [source repository](https://github.com/hlammiv/FNAL_Resource_Estimation) holds the resource model and a gate-level circuit of one time step. Read literally, the source claims:

> One shot of a free scalar field on an expanding 4x4x4 lattice needs about 9.9 × 10⁴ T gates on 222 to 242 logical qubits.

The source reports 242 logical qubits and
9.87 × 10⁴ T gates per shot. The circuit of the time step has 1,664 T gates and no Toffoli gates.
The T count is a fold of the circuit under the source's conventions: 4
T gates per AND gate and none for its erasure by a measurement, the T gates written in the circuit,
and repeat-until-success synthesis of the 3,584 rotations
at a total synthesis error of 0.01 per
shot. The record's assumptions state the ruling of 2026-12-20 behind these conventions.

The source states no physical model. Its only physical figure is a wall time of
0.0988027 s per shot. It is the larger of one T gate per
microsecond, with about 10 factories, and ten
microseconds per layer of the reaction depth, plus 0.1 ms.

## What we did

The circuit is published as an OpenQASM 3 file,
[`circuits/ch07_scalar_ds_step/ch07_scalar_ds_step_4x4x4_K8.qasm`](https://github.com/hlammiv/FNAL_Resource_Estimation/blob/main/circuits/ch07_scalar_ds_step/ch07_scalar_ds_step_4x4x4_K8.qasm). We gave that file to the
[QDK](https://github.com/microsoft/qdk) (version 1.33.1)
and did not use the source's own counting code.

**Logical counts.** The QDK finds 192 qubits,
0 Toffoli gates,
1,664 T gates,
3,584 rotations and
0 measurements over
1 second-order time steps. The source's fold applied
to these counts gives 72,661 T gates per shot,
0.7× the reported figure. The reported figure is larger because it is the full shot. It adds a state preparation that the source states at 30,000 T gates without a circuit, and it leaves out the last frame shear that the file contains. The file holds the 192 system qubits, and the source adds an allowance of 30 to 50 ancillas.

**Physical resources.** We ran the QDK resource estimator on the same file for one shot. The first
two scenarios are those of QAC's
[FeMoCo record](https://github.com/QuantumApplicationsCenter/qac-claims/tree/main/claims/femoco-low-2025),
so that the two records can be compared. Here the estimator selects the code distance, since the
source states none.

| scenario | error rate | code cycle (ns) | code distance | factories | physical qubits | run time per shot (s) |
|---|---|---|---|---|---|---|
| Litinski T factories | 0.001 | 1,000 | 15 | 27×T | 315,565 | 0.08907 |
| CCX factories | 0.001 | 1,000 | 23 | 69×T | 1,379,345 | 0.136574 |
| Lower error rate | 0.0001 | 1,000 | 7 | 25×T | 61,475 | 0.041566 |
| Slow clock | 0.001 | 600,000 | 15 | 27×T | 315,565 | 53.442 |
| Source convention | 0.001 | 1,000 | 13 | 8×T | 180,185 | 0.306384 |
| Cultivation | 0.001 | 1,000 | 13 | 23×T | 153,874 | 0.07839 |
| Neutral atoms | 0.001 | 1,155,680 | 13 | 2×T | 164,875 | 89.9027 |
| Majorana qubits | 1e-05 | 35,000 | 7 | 86×T | 276,729 | 0.231582 |
| Slow clock, lower error rate | 0.0001 | 600,000 | 7 | 25×T | 61,475 | 24.9396 |

Every scenario allows a failure probability of
0.01 per shot except the source convention,
which uses the source's budget of 0.11 and at
most 10 factories. The last four rows change
the hardware. Cultivation grows the T states inside surface-code patches on the device of the first
row. The neutral-atom and Majorana rows use the qubit models that ship with the QDK, each with its
own form of the surface code. The last row is the slow clock at an error rate of one in ten thousand.

**A second tool.** We also gave the file to CUDA-Q Logical (QLX), which replays it gate by gate and
schedules every operation on a surface-code device. QLX finds
0 Toffoli gates,
1,664 T gates and
3,584 rotations on
192 qubits. QLX does not choose the number of
factories, so the device has the source's 10.
Each rotation is a ladder of 20 T gates,
which is the source's synthesis rule rounded up.

| scenario | code cycle (ns) | code distance | factories | physical qubits | run time per shot (s) |
|---|---|---|---|---|---|
| Ten factories | 1,000 | 17 | 10×T | 275,448 | 0.22033 |
| Neutral atoms, tricycle CCZ blocks | 1,000,000 | 17 | 10×T | 275,448 | 220.33 |
| Neutral atoms, erasure conversion | 1,000,000 | 11 | 10×T | 146,424 | 220.33 |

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
154,368 tasks that the
circuit requires. As shipped it holds
116,586 of them,
with 36,447
of the 73,344 injections
of a magic state. As shipped the script selects code distances
17, 17 and
9 for the three rows, with
275,448,
275,448 and
115,704 physical qubits,
run times per shot of 0.220328,
220.328 and
220.328 s and failure probabilities of
0.00333583,
0.00333583 and
0.00881257. With the correction the failure
probabilities are 0.00383644,
0.00383644 and
0.00281553, and the table above gives the rest.
`results.json` holds both sets of figures for every row. NVIDIA has not reviewed the correction.

**A third tool and another code.** IBM publishes a compiler for its bicycle architecture, in which
the logical qubits sit in blocks of a bivariate bicycle code and are measured through a logical
processing unit beside each block. We gave it the same file. Qiskit first rewrites the circuit as
Pauli rotations with seven T gates per Toffoli. The compiler then synthesizes each rotation of
another angle, with about 58 T gates.

| scenario | physical error rate | modules | T injections | physical qubits | run time per shot (s) | failure probability |
|---|---|---|---|---|---|---|
| Two-gross code | 0.001 | 18 | 207,936 | 14,282 | 62.3976 | 0.00441654 |
| Two-gross code, lower error rate | 0.0001 | 18 | 207,936 | 32,439 | 16.6779 | 2.57818e-13 |

Both rows use the two-gross code, which holds twelve logical qubits in 288 data qubits at distance
18. The physical qubits are those of Table 1 of Yoder et al. (2025) for the modules and one T
factory. The paper counts time in physical operations and gives no duration, so the run time
assumes one syndrome cycle per microsecond. The gross code is absent because the circuit fails on
it with a probability above the budget at both error rates.

**A cost table for trapped ions.** For the walking cat architecture of Tripier et al. (2026) we
found no tool that takes a circuit, so this row applies the tables of the paper to the gate counts.
The machine has 34 code blocks
and 204 logical qubits at a physical error
rate of 0.0001. It needs
13,264 physical qubits and
3,384 s per shot, with a failure estimate of
0.00631235. The run time takes the paper's rate for
its own compiled factoring circuit, and the failure estimate is our sum of the paper's error rates.

**A compiler for QLDPC codes.** The PBC compiler of Anand et al. (2026), for Pauli-based
computation, takes a Clifford+T circuit,
rewrites it as Pauli product measurements and schedules them on a QLDPC memory with code surgery,
against a periodic supply of magic states. Its gridsynth step lowers the file to
165,696 T-like rotations, about
46 T gates per rotation. Their minimum depth is
8,315 layers, and a measurement acts on
5.033 qubits on average. That is above the size at which the compiler is run on pieces. The file is one time step, so the lowered circuit was cut into eight consecutive pieces of equal T count, each compiled on its own. The depth and the makespans are sums over the pieces.

| factories | period (cycles) | d | makespan (cycles) | run time per shot (s) | batches in the highest tier |
|---|---|---|---|---|---|
| 10 | 10 | 8 | 588,372 | 0.588372 | 12,279 of 20,178 |
| 10 | 10 | 13 | 912,907 | 0.912907 | 12,279 of 20,178 |
| 10 | 50 | 8 | 1,008,572 | 1.00857 | 12,279 of 20,178 |
| 10 | 50 | 13 | 1,622,567 | 1.62257 | 12,279 of 20,178 |
| 10 | 100 | 8 | 2,017,072 | 2.01707 | 12,279 of 20,178 |
| 10 | 100 | 13 | 2,017,117 | 2.01712 | 12,279 of 20,178 |
| 4 | 100 | 8 | 4,393,072 | 4.39307 | 20,799 of 43,938 |
| 4 | 100 | 13 | 4,393,117 | 4.39312 | 20,799 of 43,938 |
| 30 | 10 | 8 | 290,292 | 0.290292 | 6,250 of 9,514 |
| 30 | 10 | 13 | 447,897 | 0.447897 | 6,250 of 9,514 |

The scheduler runs batches of commuting measurements one after another. A batch takes d cycles in
the two lowest surgery tiers, 2d or 4d in the others, rounded up to whole factory periods. The
tool's last stage, which sizes the code-surgery space, was not run, so the rows have no physical
qubits. The run time assumes one cycle per microsecond.

## How to read the comparison

The logical counts are two readings of one file, so their agreement checks the counting and the
file. It does not check the circuit against the physics, which the source does with its own
simulations. The run time per shot is 0.90× the
source's wall time. The source's figure comes from a rate of T gates and of layers, while the
estimator schedules lattice surgery at distance 15 and uses
15 T states per rotation. After layout
the 192 qubits of the circuit become
425 logical qubits.

With ten factories QLX schedules one shot in
0.22033 s. The source's wall rule gives
0.0988027 s, and the QDK with at most ten factories gives
0.306384 s. The two tools use different factory
models. In QLX a Toffoli consumes one CCZ state from a catalysed factory, while in the first QDK
scenario it is built from T states. QLX needs
275,448 physical qubits at distance
17, of which
53,880 are in the factories.

On the two-gross code the compiler needs
14,282 physical qubits at the same error rate
and 62.3976 s per shot. The architecture has
one T factory, and every T gate is a measurement across the modules that takes several thousand
physical operations. The surface-code estimates use many factories and far more qubits.

With ten factories every ten cycles at d = 13 the PBC compiler schedules one shot in
0.912907 s, against 0.08907 s
from the QDK. The makespan is ten times the QDK's run time. A factor of three is the T count, since gridsynth spends 46 T gates per rotation and the QDK 15. Another factor of three is the time per batch. Of the batches, 61 percent are in the highest surgery tier at 4d cycles, so a batch takes 45 cycles on average, where the QDK charges one logical cycle of 15 code cycles per step. The rest comes from batches that hold fewer than ten measurements. The supply of magic states does not limit this makespan, and thirty factories halve it only because a batch can then hold more measurements.

## What this does not show

The file is the time step only. The state preparation, about a third of the reported T gates, and the readout are not built. The field is free, so the instance can be checked classically.

The bicycle and PBC compilers alone synthesized the rotations, and the QDK compiled no layout or
schedule of the circuit. The figures are for one shot. The source's shot counts multiply the run time and do not
change the qubit count.

## Reproducing this result

The reproduction is a script, `reproductions/qdk-2026-12/reproduce.py`, which reads the
circuit file beside it and needs only the `qdk` package. It runs in about
4 seconds in the environment pinned by
`requirements.lock.txt` (Python 3.10.22):

```bash
pip install -r claims/scalar-de-sitter-step-lamm-2026/reproductions/qdk-2026-12/requirements.lock.txt
qacclaims execute claims/scalar-de-sitter-step-lamm-2026/reproductions/qdk-2026-12
```

The second command reruns the script and reports any difference from the committed `results.json`.

The QLX reproduction, `reproductions/qlx-2026-12/reproduce.py`, runs on the QLX alpha
container image, which NVIDIA distributes and which is not part of the record. `results.json`
records the image id, `sha256:8e545a9292d41cb23e147dbb4bae0384d11dc4937fda917a258922776e6126bc`. This run used the files of that image outside the
container, after a check of their checksum. The script schedules every piece twice, as shipped and
corrected, and took 3.6 hours on one core of a
32-core workstation.

The bicycle reproduction, `reproductions/tour-de-gross-2026-12/reproduce.py`, needs Qiskit and
the two binaries of IBM's compiler, built from its public source at commit `ad97e823fc40`. The
script takes about 100 seconds.

The PBC reproduction, `reproductions/pbc-2026-12/reproduce.py`, needs Python 3.13 with
the packages of the compiler's `requirements-lock.txt` and a checkout of its public source at commit
`b88d53ff0a26`. The script took 1.6 hours on a 32-core
workstation.

The cost table, `reproductions/vendor-tables-2026-12/reproduce.py`, needs the Python standard
library only.

The record uses figure keys and input fields that QAC's schema v1.0 does not have. They are listed in
`qac/schema_proposal` of the [source repository](https://github.com/hlammiv/FNAL_Resource_Estimation).
