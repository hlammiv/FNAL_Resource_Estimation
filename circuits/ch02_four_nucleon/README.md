# Ch. 2, 2028 benchmark: gate-level circuit of the four-nucleon charge correlator on 3^3

This folder holds an explicit logical-level circuit for the 2028 benchmark of Chapter 2 (neutrino-nucleus response),
a generator for other sizes, tests against an independent numpy reference, and counts obtained by walking the circuit.
The chapter model is `estimates/ch02_nu_nucleus.py`. The physics instance is defined in
`applications/app01_neutrino_nucleus.tex` of the paper ("Concrete instantiations").

Result in one line: the walked counts equal the model's three line items exactly at 2, 4 and 6 steps
(1,192 rotations, 2,240 Toffolis, 744 other T, 36 qubits, 27,748 T at 6 steps). The circuit also gives two things the
model does not have: a T-depth, and the number of qubits once the rotations are synthesized by repeat-until-success.

Toffoli convention (ruling R1, H. Lamm, 2026-12-20). Every ccx in the circuit either writes into a clean workspace
qubit or erases what an earlier ccx wrote there. The first is a temporary AND at 4 T (arXiv:1709.06648), the second
its uncompute by measurement and a CZ on the controls, 0 T. So the 2,240 ccx are 1,120 ANDs at 4,480 T. The unitary
QASM files keep the ccx gates. Before this ruling every ccx counted 7 T (38,948 T at 6 steps). Since 2026-12-20 the
measured file `ch02_3x3x3_steps6_re_p0p0_measured.qasm3` writes each erasure as a measurement with feed-forward, so a
tool that reads it finds the model's count (see "Measured file" below).

## Files

| file | content |
|---|---|
| `build.py` | `Instance`, `benchmark_instance(steps)`, `build_circuit(inst)`, and the block emitters. `python build.py` writes the QASM files. |
| `count.py` | walks the circuit, counts per block, compares with the model, computes depth. `python count.py` writes `counts.json`. |
| `counts.json` | all counts, per block and total, the model values and the ratios |
| `test_circuit.py` | pytest suite against the numpy reference. `python test_circuit.py` writes `verification.json`. |
| `verification.json` | the errors observed in the complete-circuit checks |
| `ch02_3x3x3_steps6_re_p0p0.qasm3` | OpenQASM 3 of the deepest benchmark circuit (0.27 MB, 15,671 gates) |
| `ch02_3x3x3_steps6_re_p0p0_merged.qasm3` | the same circuit with the ancilla phase gates merged (variant, see below) |
| `ch02_3x3x3_steps6_re_p0p0_measured.qasm3` | the benchmark circuit with each AND erased by a measurement with feed-forward (0.34 MB, 1,120 mid-circuit measurements). The circuit of the QAC record |
| `measured_check.json` | the checks of the measured file against the unitary one (`../measured_check.py`) |
| `independent_check.py` | second check, added in the verification pass: its own QASM parser, recount and depth, an exact simulation of the full 36-qubit file, and its own reference. It imports neither `count.py` nor `test_circuit.py`. |
| `independent_check.json` | what that check found for the 6-step circuits (`independent_check_steps2.json` and `independent_check_steps4.json` for the shorter ones) |

```
python build.py                 # QASM 3 exports
python count.py                 # counts.json and the comparison table
python -m pytest test_circuit.py -q    # 45 tests, 6 to 7 min on one machine at 2 threads beside other jobs
python test_circuit.py          # verification.json
python independent_check.py --count    # recount of the QASM text, seconds
python independent_check.py --pairs    # full 36-qubit check of all four current pairs, 6 to 7 min, 1.5 GB
```

Other instances come from the same generator, for example

```python
from build import benchmark_instance, build_circuit
from dataclasses import replace
built = build_circuit(benchmark_instance(steps=4, current_pair=(0, 1), component="im"))
small = build_circuit(replace(benchmark_instance(6), dim=2, n_particles=3))   # 3 nucleons on 3^2, 20 qubits
```

`Instance` takes the dimension, the number of nucleons, the couplings, the preparation layers, the time, the number of
steps, the momentum, the reference energy, the current pair, and the component. Only L = 3 sites per axis is
implemented, because the kinetic block uses the three-site identity below.

## What the circuit is

One Hadamard test of

    C_ab(tau) = <psi| U_a(q)^dagger exp(-i (H - E0) tau) U_b(q) |psi>,   U_f(q) = exp(i q x_f),

for one nucleon of each of four species on a periodic 3^3 lattice with

    H = sum_f [6 t - t (hops to the two other sites of each axis)] + C0 sum_pairs delta + D0 sum_triples delta.

The chapter's correlator is the average of the four C_ab over the two protons (species 0 and 1), real and imaginary
parts, so one estimate uses eight circuits that differ only in which coordinate carries the current and in one S gate.
All eight have the same counts (`counts.json`, `all_eight_tests_same_count`).

Gate set: h, s, sdg, x, cx, t, tdg, ccx, rz, and one measurement of the ancilla. Every arbitrary rotation is an rz
with its angle. None of the 1,192 rz angles is a multiple of pi/4 (tested).

Register: 24 position qubits (two per three-valued coordinate, x = bit0 + 2 bit1), 11 clean workspace qubits, one
Hadamard ancilla. All 36 are used.

| chapter statement | block in `build.py` | one instance: rz / Toffoli / T |
|---|---|---|
| product of four uniform one-particle states | `prepare3` on 12 coordinates | 12 / 0 / 24 |
| contact terms as phases through reversible position comparisons | `potential_layer` (6 pairs, 4 triples) | 10 / 148 / 0 |
| the same, controlled on the Hadamard ancilla | `potential_layer(control)` | 30 / 148 / 0 |
| kinetic term in its eigenbasis: basis change, phase, inverse | `kinetic_layer` (12 coordinates) | 60 / 0 / 48 |
| the same, controlled | `kinetic_layer(control)` | 61 / 24 / 48 |
| charge insertion exp(i q x_p) | `current` | 6 / 0 / 0 |
| reference-energy phase | one rz on the ancilla | 1 / 0 / 0 |

The kinetic block uses K_coord = t I - 3t |s><s| on three sites, with |s> the uniform state. `prepare3` maps |00> to
|s> with one rz and a controlled Hadamard (two T). A pair comparison uses 6 comparison bits and a chain of 5
Toffolis, a triple comparison 12 bits and 11 Toffolis, each chain computed and uncomputed. The triple chain sets the
11 workspace qubits. The sequence is eight preparation layers exp(-i dt_V V) exp(-i dt_K K), then the controlled
second-order evolution K/2, (V, K) x (n-1), V, K/2.

## Count comparison

Counts are from `count.py`, which walks `circuit.data`. T totals use `estimates/common.py`: `toffoli_t(N_Toff / 2, "and")` and
`t_per_rotation(eps_rot_for(N_rot))` with eps_synth = 1e-2. Model values are `counts('2028', n)` and
`circuit(Assumptions(), '2028', n)` in `estimates/ch02_nu_nucleus.py`.

| steps | item | circuit | model | circuit / model |
|---|---|---|---|---|
| 6 | logical qubits | 36 | 36 (`model(a,'2028').lq`) | 1.000 |
| 6 | N_rot | 1,192 | 1,192 | 1.000 |
| 6 | N_Toff | 2,240 | 2,240 | 1.000 |
| 6 | N_T fixed | 744 | 744 | 1.000 |
| 6 | T total, c_T = 18.896 | 27,748.3 | 27,748.3 | 1.0000 |
| 4 | N_rot / N_Toff / N_T fixed | 1,010 / 1,896 / 648 | 1,010 / 1,896 / 648 | 1.000 |
| 4 | T total | 23,386.4 | 23,386.4 | 1.0000 |
| 2 | N_rot / N_Toff / N_T fixed | 828 / 1,552 / 552 | 828 / 1,552 / 552 | 1.000 |
| 2 | T total | 19,051.8 | 19,051.8 | 1.0000 |
| per step | N_rot / N_Toff / N_T fixed | 91 / 172 / 48 | 91 / 172 / 48 | 1.000 |

Per block family at 6 steps (T at the whole circuit's c_T):

| family | blocks | N_rot | N_Toff | N_T fixed | Clifford | T | share |
|---|---|---|---|---|---|---|---|
| uniform initial state | 1 | 12 | 0 | 24 | 180 | 250.8 | 0.9% |
| preparation, potential | 8 | 80 | 1,184 | 0 | 2,688 | 3,879.7 | 14.0% |
| preparation, kinetic | 8 | 480 | 0 | 384 | 3,456 | 9,454.2 | 34.1% |
| current in and out | 2 | 12 | 0 | 0 | 8 | 226.8 | 0.8% |
| controlled kinetic | 7 | 427 | 168 | 336 | 3,024 | 8,740.7 | 31.5% |
| controlled potential | 6 | 180 | 888 | 0 | 2,136 | 5,177.3 | 18.7% |
| energy phase, H, measurement | 3 | 1 | 0 | 0 | 2 | 18.9 | 0.1% |
| total | | 1,192 | 2,240 | 744 | 11,494 | 27,748.3 | |

The study's own recount file (`neutrino_feasibility/larger_circuit_counts_steps6.json`) lists the same numbers after
the initial state (12 / 0 / 24), after preparation (572 / 1,184 / 408) and for the complete circuit.

No line item differs from the model. That is expected. The model's literals were tallied from the study's
`larger_circuit.py`, and this circuit is the same construction written out gate by gate. The agreement confirms that
the tally rules (three rotations per controlled phase, one T per Ry(pi/4)) are what an explicit decomposition gives.
It is not an independent derivation of the construction. The circuit was not adjusted to reach it.

## T-depth

The chapter model defines no T-depth (`depth_status = serial_t_count_bound`). `count.py` computes the longest path
through the circuit counting non-Clifford gates only. A ccx onto a clean qubit is an AND, a ccx onto a qubit holding an
AND is its measured erasure (ruling 2026-12-20). The reaction depth adds one layer per measured erasure on the path;
independent erasures in one layer count once.

| convention | T-depth | reaction depth |
|---|---|---|
| non-Clifford layers: each T, AND or arbitrary rz is one layer | 1,538 | |
| rz = c_T sequential T, AND = Gidney's 4-T circuit (T-depth 2 with the T\|+> preparation) | 9,184 | 10,286 |
| rz = c_T sequential T, AND = one layer | 8,976 | 10,078 |

The path holds 1,120 measurement layers (`measurement_layers_alone`): every erasure lies on it. With the report's
wall rule, shots x (max(N_T x 1 us, D_R x 10 us) + 0.1 ms), the campaign takes 16,587-16,929 s, or 4.6-4.7 h, on one
machine. F* = N_T / D_T = 3.0-3.1 is below the 10 factories the 1 us per T convention assumes. The model's serial bound
is 4,579 s, or 1.3 h. The model carries the two walls as `CIRCUIT_DEPTH_WALL_2028_S` and the chapter prints them. At
7 T per Toffoli with no measurement layers (before 2026-12-20) the T-depth was 15,757 with Qiskit's 7-T Toffoli and
10,078 with the Toffoli as one layer, walls 4.6-7.2 h.

The depth depends slightly on which proton carries the incoming current: at 7 T per Toffoli it was 15,757 for proton 0
and 15,831 for proton 1, with the same counts (`independent_check.json`, recorded before the ruling).

| check on the 6-step circuits | result |
|---|---|
| prepared state against the reference, all 2^24 amplitudes | max error 1.4e-15, weight outside the legal coordinates 3e-15 |
| energy and ground-state overlap of the state the circuit prepares | -52.45933 MeV and 0.997943 |
| ancilla = 0 branch against the prepared state | 2.6e-15 |
| ancilla = 1 branch against U_a^dagger S(tau) U_b psi | 3.1e-15 (the nearest wrong pair is off by 1.2e-2) |
| C_00 from the exported file | 0.653018430 - 0.608951249i, error below 4e-13 |
| merged-variant file | the same C_00, error below 4e-13 |
| average of the four pairs, from four gate-level circuits | 0.511346 - 0.326093i, equal to the study's value to 3e-13 |
| bias against the recomputed exact correlator 0.522251 - 0.316777i | 0.01434, 2.35% of abs(C) |

The other three pairs are written by `build.py` and read back as QASM text. The same check on the 2-step and 4-step
circuits (`--steps 2`, `--steps 4`, all generated) gives 0.637891 - 0.129481i and 0.584156 - 0.240493i with biases
0.00609 and 0.01098, the chapter's table. The reference also recomputes the preparation-only bias 0.00414 and the
static strength 0.65942. The recount in the same script reads the QASM text with its own parser and its own typed-out
4-T AND, and gives the same counts and depths as `count.py`.

A mutation pass on a scratch copy of `build.py` changed one sign, angle, term or ordering at a time (22 cases).
Twenty were caught by the tests against the reference. A wrong tau in `benchmark_instance` was caught only by the
comparison with the stored QASM file, so it passed once the file was regenerated. `test_benchmark_instance_is_the_chapters`
now pins the benchmark's parameters to the chapter's values.

## What was not verified

- The pytest suite itself stops at 24 qubits. The full 36-qubit circuit is covered by `independent_check.py` only,
  which is exact but is not a 2^36 statevector run.
- The exact correlator in the pytest suite is the study's. It is recomputed in `independent_check.py`.
- Rotation synthesis. The 1,192 rz are not compiled to Clifford+T. The T total uses the fit in `common.py`, so it
  is an expected count, not a compiled one. The synthesis error budget of 1e-2 per shot was not simulated.
- Any layout, routing, lattice-surgery schedule, factory count or logical-noise effect.
- The shot counts and the estimator.
- Lattices other than L = 3 per axis. A larger L needs a different kinetic block.

## Choices the circuit forced

1. Ry(theta) is written S H Rz(theta) H Sdg. The controlled Hadamard in `prepare3` is Ry(pi/4) CX Ry(-pi/4), two T.
2. A controlled phase is three rz and two cx. The model's tally assumes this.
3. A phase gate P(theta) is emitted as rz(theta), and the circuit's global phase is tracked so each block equals its
   target exactly.
4. The controlled kinetic block computes the |s> flag into a workspace qubit with a Toffoli pair and puts a
   controlled phase on it. The chapter says only "a basis change, a phase, and the inverse basis change".
5. The identity part of the kinetic term is a separate rz on the ancilla in every controlled kinetic layer, and the
   reference-energy phase is one more. They are not merged in the baseline circuit.
6. Workspace is taken from the lowest index, and the ten contacts of a layer run one after another. Two disjoint
   pair contacts would fit side by side in the 11 workspace qubits. That changes the depth and not the count.
7. Pairs and triples are applied in lexicographic order. They commute.
8. The momentum is along axis 0, the protons are species 0 and 1, and the exported file is the (p0, p0) real part.
9. E0 is read from the study's eigensolve (-52.67220268742125 MeV) and the ancilla phase is (E0 - 24 t) tau, because
   the circuit evolves the hopping part without the constant 6 t per nucleon.
10. The preparation angles are read at full double precision from `unitary_prep_results.json`.
11. Only the ancilla is measured. The study's QASM 2 files measure all 36 qubits.
12. Toffolis stay as ccx. Each compute ccx counts as a 4-T AND and each erasing ccx as a measurement at 0 T (ruling
    2026-12-20). The weighted depth uses Gidney's AND, T-depth 2, and the erasure is one measurement layer.
13. eps_rot is set from this circuit's own N_rot: 2.90e-3 at 6 steps, c_T = 18.896.

## Where the circuit and the model differ

Counts: nowhere. The three line items and the T total agree exactly.

Qubits once rotations are synthesized. The model and the circuit both have 36. The report's rotation cost is the
repeat-until-success fit, which holds one clean ancilla per rotation in flight (`common.RUS_ANCILLA = 1`, itemized in
the registers of Chs. 6, 9 and 10). `count.py` finds 104 rotations that are applied while all 11 workspace qubits are
busy, inside the triple contacts: 80 on the workspace flag and 24 on the Hadamard ancilla. The 24 commute out of the
comparison. The 80 do not. So with repeat-until-success synthesis the register is 37, or the 80 flag rotations
need ancilla-free synthesis at a higher T cost. The circuit is the side to believe here. 36 is right for the
unsynthesized circuit, and the chapter should say 37 if it keeps the report's synthesis convention, or state that
those rotations use ancilla-free synthesis.

Wall time. See the T-depth section. The serial 1.3 h assumes ten factories are kept busy. With F* = 3.0 they are
not, and the campaign takes 4.6-4.7 h on one machine with the measurement layers. The chapter prints both.

## Measured file

`ch02_3x3x3_steps6_re_p0p0_measured.qasm3` is the unitary benchmark file with each erasing ccx replaced by

    h t;  c[k] = measure t;  if (c[k]) { cz a, b; }  if (c[k]) { x t; }

on the same three qubits, the construction and the text of the Ch. 8 file (arXiv:1709.06648 Fig. 3). The register `c`
has one bit per workspace qubit. Every other line is the line of the unitary file. `build.py` writes it with
`../measured_erasure.py`, which takes the roles of the ccx gates from the circuit as `count.py` does and stops if a
gate touches a workspace qubit that holds no AND. The unitary files did not change.

Counted from its text with `qac/logical.py` (`count.py`, `counts.json` key `measured`):

| item | measured file | model | ratio |
|---|---|---|---|
| ccx, each an AND into a clean workspace qubit | 1,120 | 1,120 (2,240 / 2) | 1 |
| measurements with feed-forward / conditioned gates | 1,120 / 2,240 | 1,120 erasures | 1 |
| rotations / other T | 1,192 / 744 | 1,192 / 744 | 1 |
| T per shot at 4 T per ccx | 27,748.3 | 27,748.3 | 1 |
| reaction depth, AND as Gidney's gadget / as one layer | 10,285.7 / 10,077.7 | 10,285.7 / 10,077.7 | 1 |
| qubits | 36 | 37 | 0.97 |

The T-depths and the 1,120 measurement layers on the longest path are those of the walk of the unitary file. A tool
that folds the unitary file at 4 T per ccx gets 32,228.3 T, 1.16 times the model. On the measured file it gets the
model's count. The qubit difference is the repeat-until-success ancilla (see below).

What was checked (`python ../measured_check.py ch02`, `measured_check.json`, and the tests named `measured`):

- Structure, at full size. Read back with a parser that shares no code with the generator, the measured file turns
  into the unitary file byte for byte when each measurement block is replaced by a ccx on its three qubits.
- Statevector. On three smaller instances from `build.py`, the measured and the unitary circuit were run from one
  random state of the position and ancilla qubits. Two are in one dimension with four nucleons on 12 qubits, one with
  two steps and one with one step, the imaginary part and another current pair. The third is in two dimensions with
  three nucleons and one step on 20 qubits. The final
  states agree on every amplitude to 6e-15 or better, with sampled outcomes, every outcome 0 and every outcome 1,
  and every mid-circuit outcome has probability 1/2. The 36-qubit file was not run with its measurements.
- Fault injection (`../measured_mutations/`): 17 edits of the shared rewrite and of the build and count code, run on 2026-12-20. The 10 that touch this circuit are each caught by its tests. Nine are caught on the committed files. The tenth, a T count at 7 T per AND, is caught after `counts.json` is rewritten. The other 7 leave its files byte-identical.

## Variant built here: merged ancilla phases

Between its two Hadamards the ancilla is only ever a control, so every phase gate on it commutes with everything and
the 156 of them merge into one rz (`Instance(merge_ancilla_phases=True)`). The variant is checked against the same
reference on 12 and 20 qubits.

| | N_rot | N_Toff | N_T fixed | c_T | T total | T / model | T-depth (report weighting) |
|---|---|---|---|---|---|---|---|
| baseline | 1,192 | 2,240 | 744 | 18.896 | 27,748.3 | 1.000 | 9,184 |
| merged | 1,037 | 2,240 | 744 | 18.781 | 24,699.6 | 0.890 | 8,984 |

This is 13% fewer rotations and 11% fewer T. It also removes the 24 ancilla rotations from the triple contacts. The
baseline is kept as the comparison circuit because it is what the model counts.

## Other recompilations to try (not built, no numbers claimed)

- The controlled phase on a comparison flag could be one more Toffoli pair with the ancilla and a single rz. The
  triple contact would then need a twelfth workspace qubit.
- The last basis change of the final kinetic layer is outside the ancilla's backward light cone on 11 of the 12
  coordinates and can be dropped. The basis changes at the boundary between preparation and evolution cancel on the
  same 11 coordinates.
- Disjoint pair contacts in parallel, to lower the depth.

## Tools

Used: Python 3, numpy, scipy, qiskit 2.4.1, qiskit-aer 0.17.2. Nothing was installed. gridsynth would let the 1,192
rz be synthesized exactly and the c_T fit be checked against a compiled T count. It is not installed, so that check
was not done.
