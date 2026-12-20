#!/bin/bash
# usage: run_mine.sh <work dir> <name> <size, all or count> [builder]   runs the reviewer's checker (and optionally
# the builder's verify_independent.py at that size) on the files the mutant generator wrote. Run after run_mutant.sh.
REPO=$(cd "$(dirname "$0")/../../.." && pwd)
WORK=$(cd "$1" && pwd); NAME=$2; SIZE=$3; W=$WORK/$NAME
cd $W/repo
cp $REPO/circuits/ch03_he4_dipole_hadamard/independent_check.py circuits/ch03_he4_dipole_hadamard/
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
ulimit -v 20000000
D=circuits/ch03_he4_dipole_hadamard
rm -f $D/independent_check.json
if [ "$SIZE" = count ]; then ARGS="--count"; else ARGS="--count --blocks --run --only $SIZE"; fi
nice -n 10 python3 $D/independent_check.py $ARGS --quiet --write > $W/mine.log 2>&1; rc=$?
{
echo "mine_rc $rc"
python3 - <<PY
import json, os
p = "$D/independent_check.json"
if not os.path.exists(p):
    print("mine: no record (checker raised)"); print(open("$W/mine.log").read()[-400:])
else:
    r = json.load(open(p))
    out = {}
    if "recount" in r: out["recount_matches"] = r["recount"]["recount_matches"]; out["readme_claims_failing"] = len(r["model_and_readme"]["claims_failing"])
    if "blocks" in r: out["blocks_passed"] = r["blocks"]["passed"]
    if "whole_file_runs" in r:
        out["runs_passed"] = r["whole_file_runs_passed"]
        out["failed_checks"] = sorted({f for v in r["whole_file_runs"].values() for x in v for f in x["failed"]})[:6]
    print("mine:", out)
PY
if [ "$4" = builder ]; then
  nice -n 10 python3 $D/verify_independent.py --d $SIZE > $W/builder_verify.log 2>&1; echo "builder_verify_rc $?"; tail -2 $W/builder_verify.log | cut -c1-300
fi
} > $W/mine_summary.txt 2>&1
echo done >> $W/mine_summary.txt
