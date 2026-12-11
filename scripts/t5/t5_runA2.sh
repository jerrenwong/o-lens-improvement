#!/bin/bash
# second worker: controls in reverse order (x1_score.sh skips finished runs)
set -uo pipefail
R=/workspace/o-lens-improvement; cd $R
export X1_PY=/root/jpp_lens/.venv/bin/python HF_HUB_OFFLINE=1 PYTHONPATH=$R/src CUDA_VISIBLE_DEVICES=2 X1_FILTERS=f4
sc() { X1_CAND=auto/candidates/t5_centre.py T5_ARM=$1 T5_ALPHA=$2 T5_CTRL=$3 bash scripts/x1/x1_score.sh 9b - t5_9b_a$1_al$2_$3; }
for c in random dsmean other; do for al in 0.5 1; do for a in 4 3 2 1; do sc $a $al $c; done; done; done
echo "=== A2 DONE"
