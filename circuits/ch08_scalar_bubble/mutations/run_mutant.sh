#!/bin/bash
# usage: run_mutant.sh <mutant dir>
# (a) the suite on the mutated generator with the exported files as committed
# (b) exports and counts.json rewritten by the mutated generator, then the suite without the hash check of the
#     recorded offload runs (a fault present from the start would have consistent exports)
d="$1"
cd "$d" || exit 1
ulimit -v 6000000
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
T=circuits/ch08_scalar_bubble/test_circuit.py
nice -n 10 python3 -m pytest $T -q -p no:cacheprovider --tb=line -rfEs > a.log 2>&1 < /dev/null
echo "exit $?" >> a.log
( nice -n 10 python3 circuits/ch08_scalar_bubble/build.py > regen_build.log 2>&1 < /dev/null; echo "exit $?" >> regen_build.log )
( nice -n 10 python3 circuits/ch08_scalar_bubble/count.py > regen_count.log 2>&1 < /dev/null; echo "exit $?" >> regen_count.log )
nice -n 10 python3 -m pytest $T -q -p no:cacheprovider --tb=line -rfEs \
    --deselect $T::test_offload_statevector_records > b.log 2>&1 < /dev/null
echo "exit $?" >> b.log
touch done.flag
