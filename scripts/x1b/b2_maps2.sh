#!/bin/bash
# x1 2B trained maps (pod), unchanged recipe; stores read from /dev/shm/olens/x1 (coordinator), lens files to .hf27/x1/lenses/2b.
#   b2_maps2.sh small : waits for collection A; asked, next_same at 64..4096 (all-token store); one process per target, all sizes
#   b2_maps2.sh large : waits for L halves + NW; asked, next_same, asked_nextword at 16384, all (last4)
set -uo pipefail
R=/workspace/o-lens-improvement; cd $R; PY=/root/jpp_lens/.venv/bin/python; S=scripts/x1; JB=/workspace/.fleet/jobs/wong-olens8
export PYTHONPATH=$R/src HF_HUB_OFFLINE=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
M=Qwen/Qwen3.5-2B; LG=runs/x1/2b/maplogs; RT=/dev/shm/olens/x1; LD=$R/.hf27/x1/lenses/2b; mkdir -p $LG
gpu() { while true; do g=$(nvidia-smi --query-gpu=index,memory.free --format=csv,noheader,nounits | tr -d ',' | awk '$1==0||$1==2' | sort -k2 -n -r | awk '$2>=20480{print $1; exit}'); [ -n "$g" ] && { echo $g; return; }; sleep 30; done; }
w() { until [ -f $JB/$1.exit ]; do sleep 60; done; [ "$(cat $JB/$1.exit)" = 0 ] || { echo "$1 failed"; exit 4; }; }
if [ $1 = small ]; then
  w b2colA
  for t in asked next_same; do
    CUDA_VISIBLE_DEVICES=$(gpu) $PY $S/x1_fit_maps.py $M --target $t --n 64,128,256,512,1024,4096 --root $RT --lens-dir $LD --log-dir $LG || echo "FAILED small $t"
  done
else
  w b2colNW
  for t in asked next_same; do
    CUDA_VISIBLE_DEVICES=$(gpu) $PY $S/x1_fit_maps.py $M --target $t --n 16384,all --tokens last4 --root $RT --lens-dir $LD --log-dir $LG || echo "FAILED large $t"
  done
  CUDA_VISIBLE_DEVICES=$(gpu) $PY $S/x1_fit_maps_lbl.py $M --target asked_nextword --n 16384,all --tokens last4 --root $RT --lens-dir $LD --log-dir $LG || echo "FAILED large asked_nextword"
fi
echo "done maps $1 $(date +%T)"
