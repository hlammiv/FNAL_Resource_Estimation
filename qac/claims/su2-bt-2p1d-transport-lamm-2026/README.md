<!-- Rendered by `qacclaims build` from narrative.md. Edit narrative.md; this file is regenerated. -->

# Six Trotter steps of 2+1D SU(2) gauge theory on the binary tetrahedral group

*Henry Lamm, Fermilab. Draft proposed to the Quantum Applications Center (QAC). It has not been reviewed by QAC.*
*Numbers on this page are rendered from the claim record. The record's numbers come from `reproductions/qdk-2026-12/results.json`.*

## The claim

Chapter 5 of the Fermilab report *A Program for Scientific Quantum Utility at Fermilab* takes transport in the quark-gluon plasma as an application. Its 2028 benchmark is the real-time evolution of 2+1D pure-gauge SU(2), digitized on the 24-element binary tetrahedral group, on a periodic 4x4 lattice. The [source repository](https://github.com/hlammiv/FNAL_Resource_Estimation) holds the resource model and a gate-level circuit for six Trotter steps. Read literally, the source claims:

> Six Trotter steps of 2+1D SU(2) lattice gauge theory on a 4x4 lattice need about 9.0 × 10⁴ T gates on 185 to 186 logical qubits.

The source reports 186 logical qubits and
9.05 × 10⁴ T gates per shot. The circuit has 8,832 Toffoli gates and 3,840 T gates.
The T count is a fold of the circuit under the source's conventions: 4
T gates per AND gate and none for its erasure by a measurement, the T gates written in the circuit,
and repeat-until-success synthesis of the 2,624 rotations
at a total synthesis error of 0.01 per
shot. The record's assumptions state the ruling of 2026-12-20 behind these conventions.

The source states no physical model. Its only physical figure is a wall time of
0.0905693 s per shot. It is the larger of one T gate per
microsecond, with about 10 factories, and ten
microseconds per layer of the reaction depth, plus 0.1 ms.

## What we did

The circuit is published as an OpenQASM 3 file,
[`circuits/ch05_bt_link_step/bt_4x4_full_benchmark_6steps_measured.qasm`](https://github.com/hlammiv/FNAL_Resource_Estimation/blob/main/circuits/ch05_bt_link_step/bt_4x4_full_benchmark_6steps_measured.qasm). We gave that file to the
[QDK](https://github.com/microsoft/qdk) (version 1.33.1)
and did not use the source's own counting code.

**Logical counts.** The QDK finds 176 qubits,
8,832 Toffoli gates,
3,840 T gates,
2,624 rotations and
8,832 measurements over
6 Trotter steps. The source's fold applied
to these counts gives 90,469 T gates per shot,
1.00× the reported figure. The Toffoli count is 1.00× the reported one, and the fold of the circuit's counts is the reported figure. The circuit has 5% fewer qubits than the source provisions, because the Hadamard test and the synthesis ancillas are not in the file.

**Physical resources.** We ran the QDK resource estimator on the same file for one shot. The first
two scenarios are those of QAC's
[FeMoCo record](https://github.com/QuantumApplicationsCenter/qac-claims/tree/main/claims/femoco-low-2025),
so that the two records can be compared. Here the estimator selects the code distance, since the
source states none.

| scenario | error rate | code cycle (ns) | code distance | factories | physical qubits | run time per shot (s) |
|---|---|---|---|---|---|---|
| Litinski T factories | 0.001 | 1,000 | 17 | 4×T | 244,087 | 1.02513 |
| CCX factories | 0.001 | 1,000 | 17 | 8×T, 5×CCX | 360,387 | 1.08807 |
| Lower error rate | 0.0001 | 1,000 | 7 | 4×T | 42,527 | 0.430752 |
| Slow clock | 0.001 | 600,000 | 17 | 4×T | 244,087 | 615.08 |
| Source convention | 0.001 | 1,000 | 13 | 5×T | 154,867 | 0.767884 |
| Cultivation | 0.001 | 1,000 | 15 | 3×T | 176,948 | 0.92304 |
| Neutral atoms | 0.001 | 1,317,920 | 15 | 1×T | 186,384 | 1216.49 |
| Majorana qubits | 1e-05 | 25,000 | 5 | 17×T | 76,415 | 1.82033 |
| Slow clock, lower error rate | 0.0001 | 600,000 | 7 | 4×T | 42,527 | 258.451 |

Every scenario allows a failure probability of
0.01 per shot except the source convention,
which uses the source's budget of 0.11 and at
most 10 factories. The last four rows change
the hardware. Cultivation grows the T states inside surface-code patches on the device of the first
row. The neutral-atom and Majorana rows use the qubit models that ship with the QDK, each with its
own form of the surface code. The last row is the slow clock at an error rate of one in ten thousand.

**A second tool.** We also gave the file to CUDA-Q Logical (QLX), which replays it gate by gate and
schedules every operation on a surface-code device. QLX finds
8,832 Toffoli gates,
3,840 T gates and
2,624 rotations on
176 qubits. QLX does not choose the number of
factories, so the device has the source's 10.
Each rotation is a ladder of 20 T gates,
which is the source's synthesis rule rounded up.

| scenario | code cycle (ns) | code distance | factories | physical qubits | run time per shot (s) |
|---|---|---|---|---|---|
| Ten factories | 1,000 | 17 | 2×CCZ, 8×T | 269,520 | 0.24901 |
| Neutral atoms, tricycle CCZ blocks | 1,000,000 | 17 | 3×CCZ, 7×T | 241,408 | 277.379 |
| Neutral atoms, erasure conversion | 1,000,000 | 11 | 3×CCZ, 7×T | 123,136 | 277.379 |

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
236,960 tasks that the
circuit requires. As shipped it holds 202,769 of them, with
52,431 of the
65,152 injections of a
magic state. The figures of this record are the corrected ones. Those the script selects with QLX
as shipped are in `qac/side_runs.json` of the source repository, from a run of the same script.
NVIDIA has not reviewed the correction.

**A third tool and another code.** IBM publishes a compiler for its bicycle architecture, in which
the logical qubits sit in blocks of a bivariate bicycle code and are measured through a logical
processing unit beside each block. We gave it the same file. Qiskit first rewrites the circuit as
Pauli rotations with seven T gates per Toffoli. The compiler then synthesizes each rotation of
another angle, with about 57 T gates.

| scenario | physical error rate | modules | T injections | physical qubits | run time per shot (s) | failure probability |
|---|---|---|---|---|---|---|
| Two-gross code | 0.001 | 16 | 219,984 | 12,746 | 75.8441 | 0.00531751 |
| Two-gross code, lower error rate | 0.0001 | 16 | 219,984 | 30,903 | 40.0152 | 9.17819e-13 |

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
4,213 s per shot, with a failure estimate of
0.00785939. The run time takes the paper's rate for
its own compiled factoring circuit, and the failure estimate is our sum of the paper's error rates.

**A compiler for QLDPC codes.** The PBC compiler of Anand et al. (2026), for Pauli-based
computation, takes a Clifford+T circuit,
rewrites it as Pauli product measurements and schedules them on a QLDPC memory with code surgery,
against a periodic supply of magic states. Its gridsynth step lowers the file to
194,080 T-like rotations, about
47 T gates per rotation. Their minimum depth is
13,591 layers, and a measurement acts on
13.589 qubits on average. That is above the size at which the compiler is run on pieces. The file is six Trotter steps and the closing magnetic half layer. Steps 2 to 6 are identical, and step 1 differs from them in the angles of its 128 magnetic rotations. One step and the half layer were lowered at the tolerance of the whole file and compiled, each as one piece. The depth and the makespans are six times those of the step plus those of the half layer. The lowered pieces hold exactly the T-like rotations of the whole file.

| factories | period (cycles) | d | makespan (cycles) | run time per shot (s) | batches in the highest tier |
|---|---|---|---|---|---|
| 10 | 10 | 8 | 462,074 | 0.462074 | 7,104 of 20,302 |
| 10 | 10 | 13 | 736,129 | 0.736129 | 7,104 of 20,302 |
| 10 | 50 | 8 | 1,014,854 | 1.01485 | 7,104 of 20,302 |
| 10 | 50 | 13 | 1,370,119 | 1.37012 | 7,104 of 20,302 |
| 10 | 100 | 8 | 2,029,604 | 2.0296 | 7,104 of 20,302 |
| 10 | 100 | 13 | 2,029,669 | 2.02967 | 7,104 of 20,302 |
| 4 | 100 | 8 | 4,310,300 | 4.3103 | 9,288 of 43,108 |
| 4 | 100 | 13 | 4,310,425 | 4.31043 | 9,288 of 43,108 |
| 30 | 10 | 8 | 362,170 | 0.36217 | 5,934 of 14,848 |
| 30 | 10 | 13 | 569,985 | 0.569985 | 5,934 of 14,848 |

The scheduler runs batches of commuting measurements one after another. A batch takes d cycles in
the two lowest surgery tiers, 2d or 4d in the others, rounded up to whole factory periods. The
tool's last stage, which sizes the code-surgery space, was not run, so the rows have no physical
qubits. The run time assumes one cycle per microsecond.

## How to read the comparison

The logical counts are two readings of one file, so their agreement checks the counting and the
file. It does not check the circuit against the physics, which the source does with its own
simulations. The run time per shot is 11.3× the
source's wall time. The source's figure comes from a rate of T gates and of layers, while the
estimator schedules lattice surgery at distance 17 and uses
15 T states per rotation. After layout
the 176 qubits of the circuit become
391 logical qubits.

With ten factories QLX schedules one shot in
0.24901 s. The source's wall rule gives
0.0905693 s, and the QDK with at most ten factories gives
0.767884 s. The two tools use different factory
models. In QLX a Toffoli consumes one CCZ state from a catalysed factory, while in the first QDK
scenario it is built from T states. QLX needs
269,520 physical qubits at distance
17, of which
66,416 are in the factories.

On the two-gross code the compiler needs
12,746 physical qubits at the same error rate
and 75.8441 s per shot. The architecture has
one T factory, and every T gate is a measurement across the modules that takes several thousand
physical operations. The surface-code estimates use many factories and far more qubits.

With ten factories every ten cycles at d = 13 the PBC compiler schedules one shot in
0.736129 s, against 1.02513 s
from the QDK. The makespan of the unitary variant is 0.72 times the QDK's run time for the record's circuit, although the compiler schedules 2.07 times as many T gates as the fold of that variant. The QDK's run time follows the rotation depth of the record's circuit, which is 2.0 times that of the unitary variant. Of the compiler's batches, 35 percent are in the highest surgery tier.

## What this does not show

The file holds the six evolution steps and the closing magnetic half layer only. The initial state, the Hadamard test and the observable are not built, so a full shot of the benchmark has more qubits and gates than this record. The source verified the circuit block by block and did not run it as one statevector.

The bicycle and PBC compilers alone synthesized the rotations, and the QDK compiled no layout or
schedule of the circuit. The figures are for one shot. The source's shot counts multiply the run time and do not
change the qubit count.

## Reproducing this result

The reproduction is a script, `reproductions/qdk-2026-12/reproduce.py`, which reads the
circuit file beside it and needs only the `qdk` package. It runs in about
9 seconds in the environment pinned by
`requirements.lock.txt` (Python 3.10.22):

```bash
pip install -r claims/su2-bt-2p1d-transport-lamm-2026/reproductions/qdk-2026-12/requirements.lock.txt
qacclaims execute claims/su2-bt-2p1d-transport-lamm-2026/reproductions/qdk-2026-12
```

The second command reruns the script and reports any difference from the committed `results.json`.

The QLX reproduction, `reproductions/qlx-2026-12/reproduce.py`, runs on the QLX alpha
container image, which NVIDIA distributes and which is not part of the record. `results.json`
records the image id, `sha256:8e545a9292d41cb23e147dbb4bae0384d11dc4937fda917a258922776e6126bc`. This run used the files of that image outside the
container, after a check of their checksum. The script took
12.3 minutes on a 32-core workstation.

The bicycle reproduction, `reproductions/tour-de-gross-2026-12/reproduce.py`, needs Qiskit and
the two binaries of IBM's compiler, built from its public source at commit `ad97e823fc40`. The
script takes about 249 seconds.

The PBC reproduction, `reproductions/pbc-2026-12/reproduce.py`, needs Python 3.13 with
the packages of the compiler's `requirements-lock.txt` and a checkout of its public source at commit
`b88d53ff0a26`. The script took 4.8 minutes on a 32-core
workstation.

The cost table, `reproductions/vendor-tables-2026-12/reproduce.py`, needs the Python standard
library only.

The record uses figure keys and input fields that QAC's schema v1.0 does not have. They are listed in
`qac/schema_proposal` of the [source repository](https://github.com/hlammiv/FNAL_Resource_Estimation).
