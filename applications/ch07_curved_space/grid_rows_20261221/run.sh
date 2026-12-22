#!/bin/sh
# Commands of the stored run of 2026-12-21 (card R4-ch07-N04). Nine serial jobs, at most three at a time, each on
# one thread at the lowest priority. On the shared host of the stored run a squeeze job with enc = chi took 1524 to
# 1647 s, one with enc = shear 914 to 1121 s and a K = 32 job 2345 to 2511 s.
set -e
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
{
  for lg in "1 1" "3 0.5" "1 2"; do
    echo "squeeze $lg chi"
    echo "squeeze $lg shear"
  done
  for lg in "1 1" "3 0.5" "1 2"; do
    echo "fixed32 $lg"
  done
} | xargs -P 3 -L 1 nice -n 19 python3 grid_rows.py
python3 analyze.py > analyze.txt
