#!/bin/sh
# Chains behind average_phase_mc.json (card R4-ch10-N01, 2026-12-21).
# Usage: sh run_average_phase.sh [parallel jobs, default 8]
# Run in this folder. Each chain is one core and takes five to ten minutes. The chain files go to mc_runs/.
# The stored chains were run on 2026-12-21 with these arguments, most on the local machine and four on the
# compute host, one core each. The result does not depend on the host beyond floating-point rounding.
# V = 2^3, three staggered fields, a m = 0.1, 1/(aT) = 4.933 (a = 0.2 fm, T = 200 MeV), 16 time slices.
set -e
P=${1:-8}
SW=${SWEEPS:-2500}
TH=${THERM:-400}
mkdir -p mc_runs
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
{
  # the printed range: g^2 = 8 and 16, mu_q/T = 0, 1, 2, three hot starts and one cold start each
  for g2 in 8 16; do for mu in 0 1 2; do
    for seed in 1 2 3; do
      echo "--g2 $g2 --mu $mu --seed $seed --start hot --sweeps $SW --therm $TH --out mc_runs/g${g2}_mu${mu}_s${seed}_hot.json"
    done
    echo "--g2 $g2 --mu $mu --seed 4 --start cold --sweeps $SW --therm $TH --out mc_runs/g${g2}_mu${mu}_s4_cold.json"
  done; done
  # g^2 = 6 at mu_q/T = 1: the note of 2026-10-04 quotes its lowest values for g^2 = 6-8
  echo "--g2 6 --mu 1 --seed 1 --start hot --sweeps $SW --therm $TH --out mc_runs/g6_mu1_s1_hot.json"
  echo "--g2 6 --mu 1 --seed 2 --start hot --sweeps $SW --therm $TH --out mc_runs/g6_mu1_s2_hot.json"
  echo "--g2 6 --mu 1 --seed 4 --start cold --sweeps $SW --therm $TH --out mc_runs/g6_mu1_s4_cold.json"
  # check of the sampler: hop removed at strong coupling, exact value 0.7251 at mu_q/T = 1 (average_phase_exact.json)
  echo "--g2 64 --mu 1 --hop 0 --seed 5 --start hot --sweeps $SW --therm $TH --out mc_runs/hopfree_g64_mu1_s5_hot.json"
  # ordered side: g^2 = 2 from a cold start
  echo "--g2 2 --mu 1 --seed 6 --start cold --sweeps 1000 --therm 200 --out mc_runs/g2_mu1_s6_cold.json"
} | xargs -P "$P" -L 1 nice -n 10 python3 average_phase.py mc > mc_runs/log.txt
python3 average_phase.py collect mc_runs/*.json --out average_phase_mc.json
