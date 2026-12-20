<!-- Rendered by `qacclaims build` from narrative.md. Edit narrative.md; this file is regenerated. -->

# Twelve Trotter steps of a scalar field with a biased double well on an 8x8 lattice

*Henry Lamm, Fermilab. Draft proposed to the Quantum Applications Center (QAC). It has not been reviewed by QAC.*
*Numbers on this page are rendered from the claim record. The record's numbers come from `reproductions/qdk-2026-12/results.json`.*

## The claim

Chapter 8 of the Fermilab report *A Program for Scientific Quantum Utility at Fermilab* takes baryogenesis and the dynamics of bubbles at a first-order phase transition as an application. Its 2028 benchmark is the decay of the false vacuum of a real scalar field with a biased double well, on a periodic 6x6 lattice with the field amplitude on 16 points per site. The chapter model also has a family row on a periodic 8x8 lattice with 12 Trotter steps, which it marks as not printed in the chapter. This record is that row. The [source repository](https://github.com/hlammiv/FNAL_Resource_Estimation) holds the resource model and a gate-level circuit of the 12 Trotter steps. Read literally, the source claims:

> Twelve Trotter steps of a real scalar field with a biased double well on an 8x8 lattice need about 9.6 × 10⁵ T gates on 286 logical qubits.

The source reports 286 logical qubits and 9.59 × 10⁵ T gates per shot, from the family row of the chapter model. The circuit has 4,608 Toffoli gates, 42,240 rotations and 16,896 T gates, which the record reports as the source's counts. Under the source's conventions they fold to 958,519 T gates, the model's figure. The conventions are 4 T gates per Toffoli, the T gates written in the circuit, and repeat-until-success synthesis of the rotations at a total synthesis error of 0.01 per shot. The circuit and the model agree on every line item since a ruling of the chapter's author on 2026-12-19, made after the circuit was built. The ruling fixed the product formula as (K V)^11 K V^(1/2), with V the diagonal layer and K the kinetic layer of a step, under the assumption that the readout is in the field basis. Under that assumption the last half diagonal layer of the second-order product and the last centering layer of the Fourier transform change no outcome probability, and neither is built or counted.

The source states no physical model and no wall time for this row. Its wall rule takes the larger of one T gate per microsecond, with about 10 factories, and ten microseconds per layer of the reaction depth, and adds 0.0001 s per shot. For the T count of the row and the reaction depth of the circuit it gives 0.958619 s, which the T gates set. The record reports that value as the source's wall time.

## What we did

The source publishes one Trotter step as an OpenQASM 3 file, [`circuits/ch08_scalar_bubble/family_8x8_nphi16_step.qasm`](https://github.com/hlammiv/FNAL_Resource_Estimation/blob/main/circuits/ch08_scalar_bubble/family_8x8_nphi16_step.qasm), and a manifest that states how 12 steps make the full circuit. Step 1 differs from the other steps in the angles of 3,008 rotations, its diagonal layer at half angle, and no layer follows the last step. The record's circuit is that assembly, the manifest's `headline`, and its checksum is the one the manifest gives. It erases each AND ancilla by a measurement and classically controlled Clifford gates, which is what the model counts. The source also publishes a unitary variant, in which a second Toffoli erases each ancilla. A tool that cannot take feed-forward ran that variant, and the record says so where it did. The source checked the full circuit block by block from the QASM text, in 780 contiguous pieces that exhaust the gate list: each site on all 16 field values, each link on all 256 pairs, and each kinetic block as a dense matrix for all 64 records of measurement outcomes, with errors at or below 7.3e-15. A reviewer checked the first-order circuit of before the ruling with a second parser and reference. The pass that built the circuit's form extended that checker to it and ran it again, and the form was then reviewed independently, with a third parser, simulator and Hamiltonian, on the 6^2 circuit at 16 points per site and the 8^2 circuit at 8, and found sound, but not on this circuit. Complete circuits were run as statevectors up to 28 qubits in both forms. The 286-qubit circuit was not run as one statevector. We gave the assembled file to the [QDK](https://github.com/microsoft/qdk) (version 1.33.1) and did not use the source's own counting code.

**Logical counts.** The QDK finds 286 qubits,
4,608 Toffoli gates,
16,896 T gates,
42,240 rotations and
4,608 measurements over
12 Trotter steps of (K V)^(n-1) K V^(1/2), the second-order product without its last half diagonal layer. The source's fold applied
to these counts gives 958,519 T gates per shot,
1.00× the reported figure. The fold is the circuit's own T count and equals the reported figure. The Toffoli count is 1.00× the reported one, and the qubits agree with the source by allocation. The rotation depth of the QDK, 935 layers, is below the 978 of our own walk of the file. Our walk makes a classically controlled gate wait for its measurement, and the counter of the QDK does not.

**Physical resources.** We ran the QDK resource estimator on the same file for one shot. The first
two scenarios are those of QAC's
[FeMoCo record](https://github.com/QuantumApplicationsCenter/qac-claims/tree/main/claims/femoco-low-2025),
so that the two records can be compared. Here the estimator selects the code distance, since the
source states none.

| scenario | error rate | code cycle (ns) | code distance | factories | physical qubits | run time per shot (s) |
|---|---|---|---|---|---|---|
| Litinski T factories | 0.001 | 1,000 | 17 | 62×T | 1,029,467 | 1.58887 |
| CCX factories | 0.001 | 1,000 | 25 | 82×T, 2×CCX | 2,966,557 | 2.33657 |
| Lower error rate | 0.0001 | 1,000 | 9 | 17×T | 119,531 | 0.841167 |
| Slow clock | 0.001 | 600,000 | 17 | 62×T | 1,029,467 | 953.323 |
| Source convention | 0.001 | 1,000 | 15 | 6×T | 306,549 | 5.60778 |
| Cultivation | 0.001 | 1,000 | 17 | 20×T | 367,577 | 1.60477 |
| Neutral atoms | 0.001 | 1,480,160 | 17 | 1×T | 369,142 | 2351.78 |
| Majorana qubits | 1e-05 | 35,000 | 7 | 74×T | 287,389 | 3.64506 |
| Slow clock, lower error rate | 0.0001 | 600,000 | 9 | 17×T | 119,531 | 504.7 |

Every scenario allows a failure probability of
0.01 per shot except the source convention,
which uses the source's budget of 0.11 and at
most 10 factories. The last four rows change
the hardware. Cultivation grows the T states inside surface-code patches on the device of the first
row. The neutral-atom and Majorana rows use the qubit models that ship with the QDK, each with its
own form of the surface code. The last row is the slow clock at an error rate of one in ten thousand.

The estimator counts each of the 4,608 measurements as one logical step, which is about five percent of the steps of this circuit. The source counts ten microseconds per layer of them on the longest path. With at most ten factories the estimator stretches the circuit fourfold.

**A second tool.** We also gave the file to CUDA-Q Logical (QLX), which replays it gate by gate and schedules every operation on a surface-code device with the source's 10 factories. That run gave no result. The script scheduled the whole circuit at the first listed code distance and then stopped on its own check, with the message that the factories alone exceed the failure budget. With a ladder of 22 T gates per rotation the circuit needs 946,176 T states. QLX assigns each T state of its stock 15-to-1 factory a failure of 3.5e-8, a value from a side run on the 6x6 circuit, so the factories give 0.033 against a budget of 0.01 at any code distance. The scenarios are the same in all records of this set and were not changed for this circuit. The run used the script with the correction of the qubits that QLX loses after a gate on two or three qubits. The factory term does not depend on that correction. The record holds the script and its inputs, and no results.

**A third tool and another code.** IBM publishes a compiler for its bicycle architecture, in which the logical qubits sit in blocks of a bivariate bicycle code and are measured through a logical processing unit beside each block. Its input has no classical condition, and Qiskit's rewriting into Pauli rotations stops at a classically controlled gate. This reproduction thus ran the unitary variant of the circuit. That file has 9,216 Toffoli gates and folds to 976,951 T gates, 1.02 times the record's circuit. Nothing was scaled back to the measured circuit. Qiskit rewrites the file as Pauli rotations with seven T gates per Toffoli. The compiler then synthesizes each rotation of another angle, with about 69 T gates.

| scenario | physical error rate | modules | T injections | physical qubits | run time per shot (s) | failure probability |
|---|---|---|---|---|---|---|
| Two-gross code | 0.001 | 26 | 2,978,624 | 20,426 | 900.398 | 0.0641604 |
| Two-gross code, lower error rate | 0.0001 | 26 | 2,978,624 | 38,583 | 249.391 | 4.5879e-12 |

Both rows use the two-gross code, which holds twelve logical qubits in 288 data qubits at distance 18. The physical qubits are those of Table 1 of Yoder et al. (2025) for the modules and one T factory. The paper counts time in physical operations and gives no duration, so the run time assumes one syndrome cycle per microsecond. The first row does not meet the failure budget of 0.01. Its 2,978,624 T injections alone give about 0.063. The row is kept and marked in `results.json`. The second row meets the budget and is the headline scenario of this reproduction. The gross code was not run on this circuit.

**A cost table for trapped ions.** For the walking cat architecture of Tripier et al. (2026) we found no tool that takes a circuit, so the other records of this set apply the tables of the paper to the gate counts. This record has no such row. The machine of the scenario holds 204 logical qubits and the circuit has 286, so the script counts the circuit and stops. The paper also tabulates a machine with 300 logical qubits. It is not a scenario here, because the paper compiles circuits only on its two smaller machines. The circuit's T count is also 8.3 times the 115,109 T gates at which the fixed code and factories reach the failure budget by the script's own sum. The record holds the script and its inputs, and no results.

**A compiler for QLDPC codes.** The PBC compiler of Anand et al. (2026), for Pauli-based computation, takes a unitary Clifford+T circuit and stops at a classically controlled gate. This reproduction thus also ran the unitary variant. The compiler rewrites it as Pauli product measurements and schedules them on a QLDPC memory with code surgery, against a periodic supply of magic states. Its gridsynth step lowers the whole circuit to 2,572,032 T-like rotations, about 59 T gates per rotation. That is above the size at which the compiler is run on pieces. The circuit is 12 steps and no epilogue, and steps 2 to 12 are identical. The script compiled that step once, in eleven pieces, and counted it 12 times. Step 1 differs in the angles of 3,008 rotations. It was lowered and counted but not compiled. The compiled total is 2,572,800 T-like rotations, 768 above the whole circuit. The minimum depth, summed over the pieces, is 153,396 layers, and a measurement acts on 4.444 qubits on average.

| factories | period (cycles) | d | makespan (cycles) | run time per shot (s) | batches in the highest tier |
|---|---|---|---|---|---|
| 10 | 10 | 8 | 8,210,880 | 8.21088 | 161,196 of 318,744 |
| 10 | 10 | 13 | 13,009,980 | 13.01 | 161,196 of 318,744 |
| 10 | 50 | 8 | 15,933,000 | 15.933 | 161,196 of 318,744 |
| 10 | 50 | 13 | 23,991,900 | 23.9919 | 161,196 of 318,744 |
| 10 | 100 | 8 | 31,863,600 | 31.8636 | 161,196 of 318,744 |
| 10 | 100 | 13 | 31,865,100 | 31.8651 | 161,196 of 318,744 |
| 4 | 100 | 8 | 66,588,000 | 66.588 | 261,684 of 665,988 |
| 4 | 100 | 13 | 66,589,500 | 66.5895 | 261,684 of 665,988 |
| 30 | 10 | 8 | 4,743,600 | 4.7436 | 99,936 of 166,932 |
| 30 | 10 | 13 | 7,411,980 | 7.41198 | 99,936 of 166,932 |

The scheduler runs batches of commuting measurements one after another. A batch takes d cycles in
the two lowest surgery tiers, 2d or 4d in the others, rounded up to whole factory periods. The
tool's last stage, which sizes the code-surgery space, was not run, so the rows have no physical
qubits. The run time assumes one cycle per microsecond.

## How to read the comparison

The logical counts are two readings of one file, so their agreement checks the counting and the
file. It does not check the circuit against the physics, which the source does with its own
simulations. The run time per shot is 1.7× the
source's wall time. The source's figure comes from a rate of T gates and of layers, while the
estimator schedules lattice surgery at distance 17 and uses
17 T states per rotation. After layout
the 286 qubits of the circuit become
621 logical qubits.

QLX gave no schedule of this circuit under the shared scenarios, so the record has no second surface-code figure. The source's wall rule gives 0.958619 s, and the QDK with at most ten factories gives 5.60778 s.

On the two-gross code at a physical error rate of one in ten thousand the compiler needs 38,583 physical qubits and 249.391 s per shot, for the unitary variant of the circuit. Most of those qubits are the factory that distils the T states. The architecture has one T factory, and every T gate is a measurement across the modules that takes several thousand physical operations. The surface-code estimates use many factories and far more qubits.

With ten factories every ten cycles at d = 13 the PBC compiler schedules one shot in
13.01 s, against 1.58887 s
from the QDK. The two tools ran different variants of the circuit. The makespan is 8.2 times the QDK's run time. The compiler schedules 2.6 times the T gates of the source's fold, since gridsynth spends 59 T gates per rotation where the source's rule spends about 22. Of its batches, 51 percent are in the highest surgery tier at 4d cycles. Thirty factories shorten the makespan by 43 percent, so the supply of magic states limits it.

## What this does not show

The couplings and the field grid are stand-ins, and the counts do not depend on them. The 286 qubits match the model by allocation of 30 workspace qubits. The file is the evolution only. The ramp, the false-vacuum projector and the readout are not built. The circuit's form assumes a readout in the field basis, which nothing checks while the projector is not built. On a 2x2 toy lattice with the same step the slope of a false-vacuum probability between 10 and 20 steps is 8 percent too high in that form and 30 percent at first order. No such check was made at 12 steps or on this lattice. A second independent review found the form sound on the 6^2 circuit and the 8^2 circuit at 8 points per site, not on this one. Whether the stand-in couplings give a decay within the 12 steps was not tested, and the counts were not minimized. QLX gave no result, the machine of the cost table is too small, and the bicycle and PBC compilers ran the unitary variant.

The bicycle and PBC compilers alone synthesized the rotations, and the QDK compiled no layout or
schedule of the circuit. The figures are for one shot. The source's shot counts multiply the run time and do not
change the qubit count.

## Reproducing this result

The reproduction is a script, `reproductions/qdk-2026-12/reproduce.py`, which reads the
circuit file beside it and needs only the `qdk` package. It runs in about
14 seconds in the environment pinned by
`requirements.lock.txt` (Python 3.10.22):

```bash
pip install -r claims/scalar-bubble-8x8-lamm-2026/reproductions/qdk-2026-12/requirements.lock.txt
qacclaims execute claims/scalar-bubble-8x8-lamm-2026/reproductions/qdk-2026-12
```

The second command reruns the script and reports any difference from the committed `results.json`.

The QLX reproduction, `reproductions/qlx-2026-12/reproduce.py`, stops for this circuit with the message given above. The run took about 3.6 hours on one core of a 32-core workstation, from start to stop.

The bicycle reproduction, `reproductions/tour-de-gross-2026-12/reproduce.py`, needs Qiskit and
the two binaries of IBM's compiler, built from its public source at commit `ad97e823fc40`. The
script takes about 648 seconds.

The PBC reproduction, `reproductions/pbc-2026-12/reproduce.py`, needs Python 3.13 with the packages of the compiler's `requirements-lock.txt` and a checkout of its public source at commit `b88d53ff0a26`. The run in `run.json` compiled three pieces at a time and took 2.5 hours on a 32-core workstation. The stage times of that run add up to 6.8 hours, which is the serial time on one machine. The sum is from the timing log of the run. It is in `qac/side_runs.json` of the source repository and not in the record.

The cost table, `reproductions/vendor-tables-2026-12/reproduce.py`, needs the Python standard library only. For this circuit it prints its counts and stops, because the circuit does not fit the machine.

The record uses figure keys and input fields that QAC's schema v1.0 does not have. They are listed in
`qac/schema_proposal` of the [source repository](https://github.com/hlammiv/FNAL_Resource_Estimation).
