#!/bin/bash
# The bicycle trace of side_runs.json "bicycle.trace", as it was run on 2026-12-19.
# usage: run_trace.sh <work dir> [slug ...]
#   default slugs: the three records whose circuits changed with the ruling of 2026-12-19.
# Needs bicycle_compiler and bicycle_numerics on PATH, BICYCLE_TABLES (see qac/reproduce_bicycle.py), and
# BICYCLE_PYTHON, a Python with the pinned requirements of the reproduction (qiskit, numpy); default python3.
# Each trace.py run takes hours and several GB on the Ch. 3 record; the search and the nine orders are longer.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
CLAIMS=${QAC_CLAIMS_DIR:-$HERE/../claims}
PY=${BICYCLE_PYTHON:-python3}
W=$(mkdir -p "$1" && cd "$1" && pwd); shift
HE=he4-dipole-hadamard-lamm-2026
SLUGS=${*:-"$HE scalar-bubble-6x6-lamm-2026 scalar-bubble-8x8-lamm-2026"}
cd "$W" && mkdir -p circuits out logs
for s in $SLUGS; do
  R=$CLAIMS/$s/reproductions/tour-de-gross-2026-12
  cp "$R/circuit.qasm" circuits/$s.qasm
  $PY "$HERE/mk_pbc.py" circuits/$s.qasm out/$s.pbc.jsonl > logs/pbc_$s.log 2>&1
  # the accuracy of the reproduction, from its results.json
  acc=$($PY -c "import json, re, sys; r = json.load(open(sys.argv[1])); print(re.search(r'gridsynth to (\S+) each', r['physical'][0]['synthesis']).group(1))" "$R/results.json")
  echo "$s $acc" >> logs/accuracy.txt
  $PY "$HERE/trace.py" out/$s.pbc.jsonl out/$s.trace $acc > logs/trace_$s.log 2>&1
  echo "trace $s rc=$?"
  $PY "$HERE/weights.py" $s > out/$s.weights.txt 2>&1
done
case " $SLUGS " in *" $HE "*) ;; *) exit 0;; esac
# Ch. 3 only: busy time per module, the three timing models, the blocks, and nine qubit orders
A=$(grep $HE logs/accuracy.txt | tail -n 1 | cut -d" " -f2); LH=out/$HE.pbc.jsonl
TABLE=()
[ -n "${BICYCLE_TABLES:-}" ] && TABLE=(--measurement-table "$BICYCLE_TABLES/table_two-gross")
$PY "$HERE/busy.py" $LH $A > out/he4.busy.txt 2>&1
for model in two-gross_1e-3 two-gross_1e-4 "$HERE/tg_1e-3_t0.toml"; do
  echo "model $(basename $model)"
  RUST_LOG=error bicycle_compiler two-gross --accuracy $A "${TABLE[@]}" < $LH \
    | RUST_LOG=error bicycle_numerics 106 $model | tail -n 1
done > out/he4.numerics_models.txt 2>&1
$PY "$HERE/byblock.py" $HE > out/he4.byblock.txt 2>&1
$PY "$HERE/mk_perms.py"
$PY "$HERE/search_order.py" $LH out/perm_search.json 1 30 > logs/search.log 2>&1
$PY "$HERE/search_order.py" $LH out/perm_search1.json 1 0 > logs/search1.log 2>&1
$PY -c "import json; [json.dump(json.load(open(f'out/perm_{a}.json'))['slot_to_qubit'], open(f'out/perm_{b}.json', 'w')) for a, b in (('search', 'searchbest'), ('search1', 'searchfile'))]"
for name in reversed random1 random2 random3 pool_first sys_last addr_first searchbest searchfile; do
  $PY "$HERE/trace.py" $LH out/he4.$name $A --perm out/perm_$name.json > out/he4.$name.log 2>&1
  echo "order $name rc=$?"
  rm -f out/he4.$name.perm.pbc.jsonl
done
