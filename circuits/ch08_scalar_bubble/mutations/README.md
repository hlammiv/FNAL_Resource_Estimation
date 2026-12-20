# Ch. 8 fault injection

The harness behind `../mutation_rerun.json` (2026-12-20). Each mutant is one edit of `build.py` (two of
`count.py`) in a private copy of `applications/ch08_baryogenesis`, `circuits/ch08_scalar_bubble` and `estimates`.

| file | what it does |
|---|---|
| `make_mutants.py` | the 40 mutants of the first review (M01 to M40) and the copy machinery |
| `make_mutants2.py` | adds M41 to M44, on the lines added after the review |
| `make_mutants3.py` | the set of the record: M01 to M44 with M10, M19, M32, M42 moved to the second-order lines, and M45 to M62 |
| `run_mutant.sh <mutant dir>` | run (a): `test_circuit.py` with the exports as committed. Run (b): `build.py` and `count.py` rewrite the exports, then the suite without `test_offload_statevector_records` |
| `run_all.sh <mutants dir> <jobs>` | `run_mutant.sh` on every copy, in parallel |
| `summarize.py <mutants dir>` | parses the logs into the rows of `mutation_rerun.json` |

    python3 make_mutants3.py --check            # every edit matches the current files
    python3 make_mutants3.py /scratch/mutants   # 63 copies (M00 is the unmutated one), about 0.5 GB
    ./run_all.sh /scratch/mutants 12
    python3 summarize.py /scratch/mutants > rows.json

The output folder must be outside the repository.
