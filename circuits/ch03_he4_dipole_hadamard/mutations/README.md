# Ch. 3 fault injection

The harness behind `independent_check.json` "mutation_testing". `mutations.json` is the record it wrote.
Each mutant is one edit of `build.py` (or `count.py`) in a copy of this folder and `estimates/`, outside the repository.

| file | what it does |
|---|---|
| `make_mutants.py <source dir> <out dir> [NEG]` | writes the mutated files and `manifest.json`. NEG = 455 adds the faults that exist only at D = 600 |
| `run_mutant.sh <out dir> <work dir> <name>` | copies the folder, drops in the mutant, regenerates the exports and `counts.json`, runs `test_circuit.py` (qiskit tests deselected). `BASE` is the unmutated copy |
| `run_mine.sh <work dir> <name> <size, all or count> [builder]` | runs the reviewer's `independent_check.py` (and with `builder`, `verify_independent.py`) on the files the mutant wrote |
| `collect.py <work dir> <out dir>/manifest.json <record>` | assembles the record |

    python3 make_mutants.py .. /scratch/m3 455
    for n in BASE $(ls /scratch/m3 | grep ^M); do ./run_mutant.sh /scratch/m3 /scratch/w3 $n; done
    python3 collect.py /scratch/w3 /scratch/m3/manifest.json rows.json
