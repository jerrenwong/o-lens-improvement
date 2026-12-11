#!/bin/bash
# x1 2B scoring queue (pod): b2_score.sh <gpu> <filters> <list file>
# list file lines: "<lens file> <run stem> [const 1|0]". Each run claimed with mkdir auto/runs/<run>.lock (README_scoring).
set -uo pipefail
R=/workspace/o-lens-improvement; cd $R
export X1_PY=/root/jpp_lens/.venv/bin/python X1_GPU_GUARD=1 X1_GPU_ONLY=$1 X1_MIN_FREE=${X1_MIN_FREE:-15000}
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
FS=$2; LIST=$3
while read -r F STEM C; do
  [ -z "$F" ] && continue
  [ -f "$F" ] || { echo "missing $F"; continue; }
  for f in $FS; do
    N=${STEM}_${f}_heldout
    [ -f auto/runs/$N/summary.json ] && continue
    mkdir auto/runs/$N.lock 2>/dev/null || { echo "locked $N"; continue; }
    X1_FILTERS=$f X1_CONST=${C:-} bash scripts/x1/x1_score.sh 2b $F $STEM
    rmdir auto/runs/$N.lock
  done
done < $LIST
echo "done score $LIST $(date +%T)"
