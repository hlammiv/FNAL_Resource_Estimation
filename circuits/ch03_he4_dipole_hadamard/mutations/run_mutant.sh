#!/bin/bash
# usage: run_mutant.sh <mutants dir> <work dir> <name>     (name = BASE for the unmutated copy)
# <mutants dir> is the output of make_mutants.py, <work dir> a scratch folder outside the repository.
REPO=$(cd "$(dirname "$0")/../../.." && pwd)
MUT=$(cd "$1" && pwd); WORK=$(mkdir -p "$2" && cd "$2" && pwd); NAME=$3
W=$WORK/$NAME
rm -rf $W; mkdir -p $W/repo/circuits
cp -r $REPO/estimates $W/repo/
cp -r $REPO/circuits/ch03_he4_dipole_hadamard $W/repo/circuits/
rm -rf $W/repo/circuits/ch03_he4_dipole_hadamard/mutations
rm -f $W/repo/circuits/ch03_he4_dipole_hadamard/independent_check.json
if [ "$NAME" != BASE ]; then cp $MUT/$NAME/*.py $W/repo/circuits/ch03_he4_dipole_hadamard/; fi
cd $W/repo
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
ulimit -v 20000000
D=circuits/ch03_he4_dipole_hadamard
ORIG=$REPO/$D
{
echo "== build"; nice -n 10 python3 $D/build.py > $W/build.log 2>&1; echo "build_rc $?"
for f in he4_dipole_D100_measured he4_dipole_D600_measured he4_dipole_D100_toffoli he4_dipole_D600_toffoli; do
  cmp -s $D/$f.qasm $ORIG/$f.qasm && echo "qasm_same $f" || echo "qasm_differs $f"; done
echo "== count"; nice -n 10 python3 $D/count.py > $W/count.log 2>&1; echo "count_rc $?"
cmp -s $D/counts.json $ORIG/counts.json && echo "counts_same" || echo "counts_differs"
echo "== pytest"; nice -n 10 python3 -m pytest $D/test_circuit.py -q -p no:cacheprovider -k "not qiskit" -rf --tb=no > $W/pytest.log 2>&1; echo "pytest_rc $?"
tail -1 $W/pytest.log
grep "^FAILED" $W/pytest.log | sed 's/ - .*//'
} > $W/summary.txt 2>&1
echo done >> $W/summary.txt
