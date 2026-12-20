<!-- Rendered by `qacclaims build` from narrative.md. Edit narrative.md; this file is regenerated. -->

# The four-nucleon charge correlator on a 3x3x3 lattice

*Henry Lamm, Fermilab. Draft proposed to the Quantum Applications Center (QAC). It has not been reviewed by QAC.*
*Numbers on this page are rendered from the claim record. The record's numbers come from `reproductions/qdk-2026-12/results.json`.*

## The claim

Chapter 2 of the Fermilab report *A Program for Scientific Quantum Utility at Fermilab* takes the neutrino-nucleus response as an application. Its 2028 benchmark is the real-time charge correlator of four nucleons on a periodic 3x3x3 lattice, measured by a Hadamard test. The [source repository](https://github.com/hlammiv/FNAL_Resource_Estimation) holds the resource model and a gate-level circuit of one complete shot. Read literally, the source claims:

> One shot of the real-time charge correlator of four nucleons on a 3x3x3 lattice needs about 2.8 × 10⁴ T gates on 37 logical qubits.

The source reports 37 logical qubits and
2.77 × 10⁴ T gates per shot. The circuit has 2,240 Toffoli gates and 744 T gates.
The T count is a fold of the circuit under the source's conventions: 4
T gates per AND gate and none for its erasure by a measurement, the T gates written in the circuit,
and repeat-until-success synthesis of the 1,192 rotations
at a total synthesis error of 0.01 per
shot. The record's assumptions state the ruling of 2026-12-20 behind these conventions.

The source states no physical model. Its only physical figure is a wall time of
0.102957 s per shot. It is the larger of one T gate per
microsecond, with about 10 factories, and ten
microseconds per layer of the reaction depth, plus 0.1 ms.

## What we did

The circuit is published as an OpenQASM 3 file,
[`circuits/ch02_four_nucleon/ch02_3x3x3_steps6_re_p0p0.qasm3`](https://github.com/hlammiv/FNAL_Resource_Estimation/blob/main/circuits/ch02_four_nucleon/ch02_3x3x3_steps6_re_p0p0.qasm3). We gave that file to the
[QDK](https://github.com/microsoft/qdk) (version 1.33.1)
and did not use the source's own counting code.

**Logical counts.** The QDK finds 36 qubits,
2,240 Toffoli gates,
744 T gates,
1,192 rotations and
1 measurements over
6 second-order evolution steps. The source's fold applied
to these counts gives 32,228 T gates per shot,
1.16× the reported figure. The Toffoli count is 1.00× the reported one. The fold is higher than the reported figure because the file writes the 1,120 erasures of AND ancillas as Toffoli gates, which the source counts as measurements at no T gate. The source provisions one more qubit than the file holds, the ancilla of repeat-until-success synthesis.

**Physical resources.** We ran the QDK resource estimator on the same file for one shot. The first
two scenarios are those of QAC's
[FeMoCo record](https://github.com/QuantumApplicationsCenter/qac-claims/tree/main/claims/femoco-low-2025),
so that the two records can be compared. Here the estimator selects the code distance, since the
source states none.

| scenario | error rate | code cycle (ns) | code distance | factories | physical qubits | run time per shot (s) |
|---|---|---|---|---|---|---|
| Litinski T factories | 0.001 | 1,000 | 13 | 5×T | 53,430 | 0.270686 |
| CCX factories | 0.001 | 1,000 | 17 | 8×T, 2×CCX | 137,138 | 0.381548 |
| Lower error rate | 0.0001 | 1,000 | 7 | 4×T | 11,970 | 0.140077 |
| Slow clock | 0.001 | 600,000 | 13 | 5×T | 53,430 | 162.412 |
| Source convention | 0.001 | 1,000 | 11 | 6×T | 49,410 | 0.2112 |
| Cultivation | 0.001 | 1,000 | 13 | 3×T | 31,719 | 0.270686 |
| Neutral atoms | 0.001 | 1,155,680 | 13 | 1×T | 34,950 | 312.826 |
| Majorana qubits | 1e-05 | 35,000 | 7 | 13×T | 46,802 | 0.780429 |
| Slow clock, lower error rate | 0.0001 | 600,000 | 7 | 4×T | 11,970 | 84.0462 |

Every scenario allows a failure probability of
0.01 per shot except the source convention,
which uses the source's budget of 0.11 and at
most 10 factories. The last four rows change
the hardware. Cultivation grows the T states inside surface-code patches on the device of the first
row. The neutral-atom and Majorana rows use the qubit models that ship with the QDK, each with its
own form of the surface code. The last row is the slow clock at an error rate of one in ten thousand.

**A second tool.** We also gave the file to CUDA-Q Logical (QLX), which replays it gate by gate and
schedules every operation on a surface-code device. QLX finds
2,240 Toffoli gates,
744 T gates and
1,192 rotations on
36 qubits. QLX does not choose the number of
factories, so the device has the source's 10.
Each rotation is a ladder of 19 T gates,
which is the source's synthesis rule rounded up.

| scenario | code cycle (ns) | code distance | factories | physical qubits | run time per shot (s) |
|---|---|---|---|---|---|
| Ten factories | 1,000 | 15 | 1×CCZ, 9×T | 92,476 | 0.090891 |
| Neutral atoms, tricycle CCZ blocks | 1,000,000 | 15 | 2×CCZ, 8×T | 75,824 | 87.963 |
| Neutral atoms, erasure conversion | 1,000,000 | 9 | 2×CCZ, 8×T | 55,088 | 87.963 |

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
67,247 tasks that the
circuit requires. As shipped it holds
62,559 of them,
with 25,388
of the 25,632 injections
of a magic state. As shipped the script selects code distances
15, 15 and
9 for the three rows, with
92,476,
75,824 and
55,088 physical qubits,
run times per shot of 0.090891,
87.962 and
87.962 s and failure probabilities of
0.00180399,
0.00177224 and
0.00159334. With the correction the failure
probabilities are 0.00180532,
0.00177359 and
0.00159444, and the table above gives the rest.
`results.json` holds both sets of figures for every row. NVIDIA has not reviewed the correction.

**A third tool and another code.** IBM publishes a compiler for its bicycle architecture, in which
the logical qubits sit in blocks of a bivariate bicycle code and are measured through a logical
processing unit beside each block. We gave it the same file. Qiskit first rewrites the circuit as
Pauli rotations with seven T gates per Toffoli. The compiler then synthesizes each rotation of
another angle, with about 56 T gates.

| scenario | physical error rate | modules | T injections | physical qubits | run time per shot (s) | failure probability |
|---|---|---|---|---|---|---|
| Two-gross code | 0.001 | 4 | 83,604 | 3,530 | 27.1301 | 0.00179624 |
| Two-gross code, lower error rate | 0.0001 | 4 | 83,604 | 21,687 | 10.9686 | 1.24155e-13 |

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
1,501 s per shot, with a failure estimate of
0.00279976. The run time takes the paper's rate for
its own compiled factoring circuit, and the failure estimate is our sum of the paper's error rates.

**A compiler for QLDPC codes.** The PBC compiler of Anand et al. (2026), for Pauli-based
computation, takes a Clifford+T circuit,
rewrites it as Pauli product measurements and schedules them on a QLDPC memory with code surgery,
against a periodic supply of magic states. Its gridsynth step lowers the file to
69,394 T-like rotations, about
44 T gates per rotation. Their minimum depth is
19,117 layers, and a measurement acts on
2.129 qubits on average. The file is compiled whole, just below the size at which the compiler is run on pieces.

| factories | period (cycles) | d | makespan (cycles) | run time per shot (s) | batches in the highest tier |
|---|---|---|---|---|---|
| 10 | 10 | 8 | 246,928 | 0.246928 | 1,130 of 20,734 |
| 10 | 10 | 13 | 465,563 | 0.465563 | 1,130 of 20,734 |
| 10 | 50 | 8 | 1,036,658 | 1.03666 | 1,130 of 20,734 |
| 10 | 50 | 13 | 1,093,163 | 1.09316 | 1,130 of 20,734 |
| 10 | 100 | 8 | 2,073,308 | 2.07331 | 1,130 of 20,734 |
| 10 | 100 | 13 | 2,073,313 | 2.07331 | 1,130 of 20,734 |
| 4 | 100 | 8 | 2,523,508 | 2.52351 | 925 of 25,236 |
| 4 | 100 | 13 | 2,523,513 | 2.52351 | 925 of 25,236 |
| 30 | 10 | 8 | 227,378 | 0.227378 | 1,028 of 19,118 |
| 30 | 10 | 13 | 428,833 | 0.428833 | 1,028 of 19,118 |

The scheduler runs batches of commuting measurements one after another. A batch takes d cycles in
the two lowest surgery tiers, 2d or 4d in the others, rounded up to whole factory periods. The
tool's last stage, which sizes the code-surgery space, was not run, so the rows have no physical
qubits. The run time assumes one cycle per microsecond.

## How to read the comparison

The logical counts are two readings of one file, so their agreement checks the counting and the
file. It does not check the circuit against the physics, which the source does with its own
simulations. The run time per shot is 2.6× the
source's wall time. The source's figure comes from a rate of T gates and of layers, while the
estimator schedules lattice surgery at distance 13 and uses
15 T states per rotation. After layout
the 36 qubits of the circuit become
90 logical qubits.

With ten factories QLX schedules one shot in
0.090891 s. The source's wall rule gives
0.102957 s, and the QDK with at most ten factories gives
0.2112 s. The two tools use different factory
models. In QLX a Toffoli consumes one CCZ state from a catalysed factory, while in the first QDK
scenario it is built from T states. QLX needs
92,476 physical qubits at distance
15, of which
60,148 are in the factories.

On the two-gross code the compiler needs
3,530 physical qubits at the same error rate
and 27.1301 s per shot. The architecture has
one T factory, and every T gate is a measurement across the modules that takes several thousand
physical operations. The surface-code estimates use many factories and far more qubits.

With ten factories every ten cycles at d = 13 the PBC compiler schedules one shot in
0.465563 s, against 0.270686 s
from the QDK. The makespan is 1.7 times the QDK's run time. The compiler schedules 2.50 times the T count of the source, in part because it writes each Toffoli gate as seven T gates.

## What this does not show

The record covers one current pair, one evolution time and the real part of the correlator. The instance is a finite-volume model that can be checked classically. It is not a physical cross section.

The bicycle and PBC compilers alone synthesized the rotations, and the QDK compiled no layout or
schedule of the circuit. The figures are for one shot. The source's shot counts multiply the run time and do not
change the qubit count.

## Reproducing this result

The reproduction is a script, `reproductions/qdk-2026-12/reproduce.py`, which reads the
circuit file beside it and needs only the `qdk` package. It runs in about
5 seconds in the environment pinned by
`requirements.lock.txt` (Python 3.10.22):

```bash
pip install -r claims/four-nucleon-correlator-lamm-2026/reproductions/qdk-2026-12/requirements.lock.txt
qacclaims execute claims/four-nucleon-correlator-lamm-2026/reproductions/qdk-2026-12
```

The second command reruns the script and reports any difference from the committed `results.json`.

The QLX reproduction, `reproductions/qlx-2026-12/reproduce.py`, runs on the QLX alpha
container image, which NVIDIA distributes and which is not part of the record. `results.json`
records the image id, `sha256:8e545a9292d41cb23e147dbb4bae0384d11dc4937fda917a258922776e6126bc`. This run used the files of that image outside the
container, after a check of their checksum. The script schedules every piece twice, as shipped and
corrected, and took 6.4 minutes on one core of a
32-core workstation.

The bicycle reproduction, `reproductions/tour-de-gross-2026-12/reproduce.py`, needs Qiskit and
the two binaries of IBM's compiler, built from its public source at commit `ad97e823fc40`. The
script takes about 112 seconds.

The PBC reproduction, `reproductions/pbc-2026-12/reproduce.py`, needs Python 3.13 with
the packages of the compiler's `requirements-lock.txt` and a checkout of its public source at commit
`b88d53ff0a26`. The script took 1.5 hours on a 32-core
workstation.

The cost table, `reproductions/vendor-tables-2026-12/reproduce.py`, needs the Python standard
library only.

The record uses figure keys and input fields that QAC's schema v1.0 does not have. They are listed in
`qac/schema_proposal` of the [source repository](https://github.com/hlammiv/FNAL_Resource_Estimation).
