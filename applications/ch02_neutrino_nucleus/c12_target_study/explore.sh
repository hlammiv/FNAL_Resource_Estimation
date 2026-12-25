#!/bin/bash
# One (s, s3) point after another: fit c2, c3, build small bases for A = 8 and 12, fixed-node energies. Usage: explore.sh s:s3 ...   run in a scratch directory
ulimit -s unlimited; export OPENBLAS_NUM_THREADS=1
for q in "$@"; do
  E4_TARGET=-28.96 nice -n 19 python3 fit_smeared.py ./ed4t 1.4 none $q | tail -n 1 > fit_$q.json
  h=$(python3 -c "import json,sys; r=json.load(open('fit_$q.json')); assert r['converged']; print(json.dumps({k:r[k] for k in ('t','s','s3','c2','c3')}))") || continue
  for n in 2 3; do
    st=orb/T_L8_A$((4*n)).orb
    nice -n 19 python3 basis.py . $n 8 "$h" x_${q}_$n.npz 6 0 1 300 $st > x_${q}_$n.log 2>&1
    nice -n 19 python3 fnrun.py ./fn3 x_${q}_$n.npz 1 600 0.4 0.2 1 x_${q}_$n
  done
done
