#!/bin/bash
# usage: run_all.sh <mutants dir> <parallel jobs>
cd "$(dirname "$0")"
ls -d "$1"/M* | xargs -P "$2" -n 1 ./run_mutant.sh
touch "$1/all_done.flag"
