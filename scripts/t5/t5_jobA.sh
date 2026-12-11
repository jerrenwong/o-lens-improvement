#!/bin/bash
# t5 set A job (pod, GPU 2): prep means, then held-out f4 scoring of every arm x alpha x control.
set -uo pipefail
R=/workspace/o-lens-improvement; cd $R
export X1_PY=/root/jpp_lens/.venv/bin/python HF_HUB_OFFLINE=1 PYTHONPATH=$R/src CUDA_VISIBLE_DEVICES=2 X1_FILTERS=f4
md5sum -c runs/t5/md5_jobA.txt || { echo "STALE COPY"; exit 9; }
[ -f .hf27/t5/meansA.pt ] || $X1_PY scripts/t5/t5_prepA.py || exit 1
sc() { X1_CAND=auto/candidates/t5_centre.py T5_ARM=$1 T5_ALPHA=$2 T5_CTRL=$3 bash scripts/x1/x1_score.sh 9b - t5_9b_a$1_al$2_$3; }
for a in 1 2 3; do sc $a 0 none; done
for al in 1 0.5; do for a in 1 2 3 4; do sc $a $al none; done; done
echo "=== MAIN DONE"
for c in other dsmean random; do for al in 1 0.5; do for a in 1 2 3 4; do sc $a $al $c; done; done; done
echo "=== ALL DONE"
