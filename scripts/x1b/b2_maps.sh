#!/bin/bash
# x1 2B trained maps (pod), unchanged recipe (scripts/x1/x1_maps_launch.sh stage fit, subset):
#   b2_maps.sh <gpu> small   : asked, next_same at 64..4096 (all-token store)
#   b2_maps.sh <gpu> large   : asked, next_same at 16384, all (last4) + asked_nextword at 16384, all (last4)
set -uo pipefail
export CUDA_VISIBLE_DEVICES=$1
R=/workspace/o-lens-improvement; cd $R; PY=/root/jpp_lens/.venv/bin/python; S=scripts/x1
export PYTHONPATH=$R/src HF_HUB_OFFLINE=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
M=Qwen/Qwen3.5-2B; LG=runs/x1/2b/maplogs; mkdir -p $LG
if [ $2 = small ]; then
  for t in asked next_same; do
    $PY $S/x1_fit_maps.py $M --target $t --n 64,128,256,512,1024,4096 --log-dir $LG || echo "FAILED small $t"
  done
else
  for t in asked next_same; do
    $PY $S/x1_fit_maps.py $M --target $t --n 16384,all --tokens last4 --log-dir $LG || echo "FAILED large $t"
  done
  $PY $S/x1_fit_maps_lbl.py $M --target asked_nextword --n 16384,all --tokens last4 --log-dir $LG || echo "FAILED large asked_nextword"
fi
echo "done maps $2 $(date +%T)"
