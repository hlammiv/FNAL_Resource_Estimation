# Fault injection for the measured files of Chs. 2, 4 and 5

The measured files of `ch02_four_nucleon`, `ch04_logdet_staggered` and `ch05_bt_link_step` are
written by `circuits/measured_erasure.py` from the unitary circuits. Each mutant below is one edit
of that module or of the measured-file code of a `build.py` or `count.py`. A mutant is caught when
a test fails.

```
python3 make_mutants.py --check          # every edit matches the current files
python3 make_mutants.py <outdir>         # M00 (unmutated) and one copy per mutant, outside the repository
./run_all.sh <outdir> 4                  # four mutants at a time
python3 summarize.py <outdir> > results.json
```

`run_mutant.sh` runs two checks in each copy.

- (a) The tests of `test_circuit.py` whose name holds `measured`, on the files as committed. A
  mutant of the generator is caught here when a test rebuilds a file in memory and compares it
  with the committed one.
- (b) The mutated code rewrites the measured files and `counts.json`. Then the same tests run
  without those that compare with the committed record of `circuits/measured_check.py`. A
  mutant is caught here when the regeneration stops or a test fails.

Run of 2026-12-20, in `results.json`. M00 passes both checks. All 17 mutants are caught in (b),
and 16 of them in (a). The run was repeated on 2026-12-22, after the Ch. 5 files were rebuilt with
a second-order step, and gave the same `results.json`.

| id | edit | caught in (a) | caught in (b) |
|---|---|---|---|
| M01 | erasure without the CZ fix-up | 2, 4, 5 | 2, 4, 5 |
| M02 | CZ fix-up on a control and the ancilla | 2, 4, 5 | 2, 4, 5 |
| M03 | ancilla not reset after outcome 1 | 2, 4, 5 | 2, 4, 5 |
| M04 | Z-basis measurement, no H before it | 2, 4, 5 | 2, 4, 5 |
| M05 | CZ conditioned on the next bit of the register | 2, 4, 5 | 2, 4, 5 |
| M06 | in place: CNOT from the data qubit onto the AND qubit | 4, 5 | 4, 5 |
| M07 | in place: the AND may go into an ancilla that holds one | 4 | 4 |
| M08 | in place: the erasure acts on the data qubit | 4, 5 | 4, 5 |
| M09 | in place: the AND reads the data qubit for a control | 4, 5 | 4, 5 |
| M10 | a computed AND is not marked as held | 2, 4, 5 | 2, 4, 5 |
| M11 | an erased AND stays marked as held | 2, 4, 5 | 2, 4, 5 |
| M12 | erasure register one bit short | 2, 4, 5 | 2, 4, 5 |
| M13 | in place: always the ancilla free first | 4, 5 | 5 |
| M14 | Ch. 2: the last workspace qubit not taken as an ancilla | 2 | 2 |
| M15 | Ch. 2: measured T count with 7 T per AND | none | 2 |
| M16 | Ch. 4: the signal qubit not taken as an ancilla | 4 | 4 |
| M17 | Ch. 5: the first workspace qubit taken as a link qubit | 5 | 5 |

M13 is another valid choice of the ancilla. Its files are correct, and the pinned depths of Ch. 5
catch it. M15 changes a count of `count.py` and no file, so only the pin of the regenerated
`counts.json` catches it.
