#!/usr/bin/env bash
# Regenerate the paper's figures from source into Figures/ beside this directory,
# or into $FNALFIG_DIR if it is set: the directory fnalfig.save writes to. The
# scripts import estimates and read resources.json from beside themselves, so this
# runs in the scripts/ directory of a tree laid out as sync_paper.sh lays it out.
#
# The Ch. 12 sensing figures (co-located.png, embedded.png) are deliberately
# NOT built here: they predate this pipeline, have no source, and are left
# untouched by request. fig_ch09_t_per_shot.py is a record of the retired Ch. 9
# target, not a figure of the paper, and is not built here either.
set -euo pipefail
cd "$(dirname "$0")"

# The directory fnalfig.save writes to (fnalfig.FIGDIR).
FIGDIR="${FNALFIG_DIR:-$(dirname "$(pwd -P)")/Figures}"
mkdir -p "$FIGDIR"

FIGS=(
  fig_resource_landscape
  fig_qubit_budget
  fig_ch02_nu_nucleus
  fig_ch02_workflow_lattice
  fig_ch02_c12_check
  fig_ch03_circuit_valence
  fig_ch04_hybrid_lqcd
  fig_ch05_qgp_transport
  fig_ch05_budget_split
  fig_ch05_measurement
  fig_ch06_collider
  fig_ch06_lattice_observables
  fig_ch07_curved_space
  fig_ch07_model_circuit
  fig_ch08_baryogenesis
  fig_ch08_nucleation
  fig_ch09_benchmarks
  fig_ch10_finite_density
  fig_ch10_campaign
  fig_ch11_qudit
  fig_cover_wilson_hall
)

# These take the output path without its suffix as their one argument and write
# <path>.pdf and a <path>.png preview. fig_ch07_step_error also keeps its sweep in
# <path>.json and reruns it (a few minutes, eight processes) when that file is absent.
FIGS_PATH=(
  fig_ch03_survey
  fig_ch04_load_options
  fig_ch06_walltimes
  fig_ch07_step_error
  fig_ch08_times
)

for f in "${FIGS[@]}"; do
  python3 "$f.py"
done

for f in "${FIGS_PATH[@]}"; do
  python3 "$f.py" "$FIGDIR/${f#fig_}"
done

echo
echo "--- resource dataset ---"
python3 resources.py

echo
echo "--- Table 1.1 consistency ---"
python3 verify_table.py

# fig_ch08_asymmetry takes the output directory. It finds its study files under
# applications/ beside this directory's parent (the repository) or beside the scripts
# (the tree of sync_paper.sh).
python3 fig_ch08_asymmetry.py "$FIGDIR"
