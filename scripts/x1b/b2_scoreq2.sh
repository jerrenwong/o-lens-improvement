#!/bin/bash
# x1 2B scoring queue (pod): b2_scoreq.sh <gpu>. Passes over .hf27/x1/lenses/2b every 3 min until runs/x1/2b/STOP_SCORE exists.
# Order per pass: jpp_* f4; maps __ce f4 (constants on); maps __ce no constants f4 (stem __noconst, X1_CONST=0); maps __ridge f4;
# then the same for f1. Runs x1_2b_<file stem>_<filter>_heldout via scripts/x1/x1_score_ram.sh (fast path); each run claimed with mkdir <run>.lock.
set -uo pipefail
R=/workspace/o-lens-improvement; cd $R
export X1_PY=/root/jpp_lens/.venv/bin/python X1_GPU_GUARD=1 X1_GPU_ONLY=$1 X1_MIN_FREE=${X1_MIN_FREE:-15000}
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
L=.hf27/x1/lenses/2b
one() {  # file stem const filter
  local N=x1_2b_$2_$4_heldout
  [ -f auto/runs/$N/summary.json ] && return
  [ $(( $(date +%s) - $(stat -c %Y $1) )) -gt 120 ] || return   # file still being written
  mkdir auto/runs/$N.lock 2>/dev/null || return
  X1_FILTERS=$4 X1_CONST=$3 bash scripts/x1/x1_score_ram.sh 2b $1 x1_2b_$2
  rmdir auto/runs/$N.lock
}
while [ ! -f runs/x1/2b/STOP_SCORE ]; do
  for f in f4 f1; do
    for p in $L/jpp_*.pt; do [ -f "$p" ] || continue; s=$(basename $p .pt); one $p $s "" $f; done
    for p in $L/map__*__ce.pt; do [ -f "$p" ] || continue; s=$(basename $p .pt); one $p $s 1 $f; done
    for p in $L/map__*__ce.pt; do [ -f "$p" ] || continue; s=$(basename $p .pt); one $p ${s}__noconst 0 $f; done
    for p in $L/map__*__ridge.pt; do [ -f "$p" ] || continue; s=$(basename $p .pt); one $p $s 1 $f; done
  done
  sleep 180
done
echo "stopped $(date +%T)"
