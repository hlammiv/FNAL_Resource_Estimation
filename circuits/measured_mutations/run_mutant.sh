#!/bin/bash
# usage: run_mutant.sh <mutant dir>
# (a) the measured tests of the three circuits with the files as committed
# (b) the mutated generators rewrite the measured files and counts.json, then the same tests without the check of the
#     committed record of circuits/measured_check.py (a fault present from the start would have consistent files)
d="$1"
cd "$d" || exit 1
ulimit -v 6000000
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for c in ch02_four_nucleon ch04_logdet_staggered ch05_bt_link_step; do
  ( cd circuits/$c && nice -n 10 python3 -m pytest test_circuit.py -q -p no:cacheprovider --tb=line -k measured \
      > $d/a_$c.log 2>&1 < /dev/null; echo "exit $?" >> $d/a_$c.log )
done
( cd circuits/ch02_four_nucleon && nice -n 10 python3 build.py && nice -n 10 python3 count.py ) > regen_ch02.log 2>&1 < /dev/null
echo "exit $?" >> regen_ch02.log
( cd circuits/ch04_logdet_staggered && nice -n 10 python3 count.py --qasm ) > regen_ch04.log 2>&1 < /dev/null
echo "exit $?" >> regen_ch04.log
( cd circuits/ch05_bt_link_step && nice -n 10 python3 build.py && nice -n 10 python3 count.py ) > regen_ch05.log 2>&1 < /dev/null
echo "exit $?" >> regen_ch05.log
for c in ch02_four_nucleon ch04_logdet_staggered ch05_bt_link_step; do
  ( cd circuits/$c && nice -n 10 python3 -m pytest test_circuit.py -q -p no:cacheprovider --tb=line \
      -k "measured and not record" > $d/b_$c.log 2>&1 < /dev/null; echo "exit $?" >> $d/b_$c.log )
done
touch done.flag
