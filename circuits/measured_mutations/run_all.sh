#!/bin/bash
# usage: run_all.sh <mutants dir> <jobs>
ls -d "$1"/M* | xargs -P "${2:-4}" -I{} "$(dirname "$0")/run_mutant.sh" {}
