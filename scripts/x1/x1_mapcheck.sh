#!/bin/bash
# pod, GPU 0 only: wiring checks for the trained-map files (coordinator, 10 Dec), then the n64 read-out lists.
cd /workspace/o-lens-improvement
export X1_PY=/root/jpp_lens/.venv/bin/python X1_GPU_GUARD=1 X1_GPU_ONLY=0 X1_FILTERS=f4 X1_FORCE=1
L=.hf27/x1/lenses/9b
X1_CONST=1 bash scripts/x1/x1_score.sh 9b $L/map__asked_old3w2w9__nall__ce.pt x1_9b_map__asked_old3w2w9__nall__ce
X1_CONST=1 bash scripts/x1/x1_score.sh 9b $L/map__asked_old3ownw9__nall__ce.pt x1_9b_map__asked_old3ownw9__nall__ce
for f in map__next_end__nall__ce map__next_end__n4096__ce; do
  [ -f $L/$f.pt ] || { echo "missing $f"; continue; }
  X1_CONST=1 bash scripts/x1/x1_score.sh 9b $L/$f.pt x1_9b_$f
  X1_CONST=0 bash scripts/x1/x1_score.sh 9b $L/$f.pt x1_9b_${f}__noconst
done
read -r gi gf < <(nvidia-smi --query-gpu=index,memory.free --format=csv,noheader,nounits | tr -d ',' | awk '$1==0')
CUDA_VISIBLE_DEVICES=0 HF_HUB_OFFLINE=1 PYTHONPATH=$PWD/src $X1_PY scripts/x1/x1_reading_dump.py dump mapcheck_n64 runs/x1/reading/mapcheck_n64_lenses.json --device cuda
echo mapcheck done
