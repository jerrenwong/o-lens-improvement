#!/bin/bash
# t5 set A on the RAM fast path (scripts/x1/x1_score_ram.sh); finished runs are skipped. arg: worker order (1 | 2)
set -uo pipefail
R=/workspace/o-lens-improvement; cd $R
mkdir -p /dev/shm/olens/t5
[ -f /dev/shm/olens/t5/meansA.pt ] || cat .hf27/t5/meansA.pt > /dev/shm/olens/t5/meansA.pt
[ -f /dev/shm/olens/t5/E_9b_spec_lin_ce_98k.pt ] || cat .hf27/w9/maps/E_9b_spec_lin_ce_98k.pt > /dev/shm/olens/t5/E_9b_spec_lin_ce_98k.pt
export X1_PY=/root/jpp_lens/.venv/bin/python HF_HUB_OFFLINE=1 PYTHONPATH=$R/src X1_FILTERS=f4 X1_GPU_GUARD=1 X1_GPU_ONLY=2 X1_MIN_FREE=12000
export T5_MEANS=/dev/shm/olens/t5/meansA.pt T5_AMAP=/dev/shm/olens/t5/E_9b_spec_lin_ce_98k.pt
sc() { X1_CAND=auto/candidates/t5_centre_ram.py T5_ARM=$1 T5_ALPHA=$2 T5_CTRL=$3 bash scripts/x1/x1_score_ram.sh 9b - t5_9b_a$1_al$2_$3; }
if [ "$1" = check ]; then
  X1_FORCE=1 X1_CAND=auto/candidates/t5_centre_ram.py T5_ARM=3 T5_ALPHA=0.5 T5_CTRL=none bash scripts/x1/x1_score_ram.sh 9b - t5chk_9b_a3_al0.5_none; exit
fi
for p in 1 2; do
if [ "$1" = 1 ]; then
  for a in 1 2 3; do sc $a 0 none; done
  for c in none other dsmean random; do for al in 1 0.5; do for a in 1 2 3 4; do sc $a $al $c; done; done; done
else
  for c in none random dsmean other; do for al in 0.5 1; do for a in 4 3 2 1; do sc $a $al $c; done; done; done
fi; done
echo "=== F$1 DONE"
