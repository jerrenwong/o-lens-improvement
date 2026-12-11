#!/bin/bash
# retry pass after the other workers end (OOM failures); GPU guard on GPU 2
set -uo pipefail
R=/workspace/o-lens-improvement; cd $R
until [ -f /workspace/.fleet/jobs/wong-olens8/t5A3.exit ]; do sleep 30; done
export X1_PY=/root/jpp_lens/.venv/bin/python HF_HUB_OFFLINE=1 PYTHONPATH=$R/src X1_FILTERS=f4 X1_GPU_GUARD=1 X1_GPU_ONLY=2 X1_MIN_FREE=12000
sc() { X1_CAND=auto/candidates/t5_centre.py T5_ARM=$1 T5_ALPHA=$2 T5_CTRL=$3 bash scripts/x1/x1_score.sh 9b - t5_9b_a$1_al$2_$3; }
for p in 1 2; do
for a in 1 2 3; do sc $a 0 none; done
for c in none other dsmean random; do for al in 1 0.5; do for a in 1 2 3 4; do sc $a $al $c; done; done; done
done
echo "=== A4 DONE"
