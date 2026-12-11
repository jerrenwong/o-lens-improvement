#!/bin/bash
# T7 remaining scoring with the load-once batch scorer (f4). Run names t7_9b_<file stem>[__noconst]_f4_heldout.
cd /workspace/o-lens-improvement
md5sum -c runs/t7/md5_batch.txt || exit 3
mkdir -p /dev/shm/olens/t7; T=/dev/shm/olens/t7
for f in .hf27/t7/lenses/9b/*.pt; do [ -f $T/$(basename $f) ] && cmp -s $f $T/$(basename $f) || cp $f $T/; done
g=$(nvidia-smi --query-gpu=index,memory.free --format=csv,noheader,nounits | tr -d ',' | sort -k2 -n -r | head -1 | cut -d' ' -f1)
for i in $(seq 60); do f=$(nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits -i $g); [ $f -ge 30000 ] && break; sleep 30; done
echo "gpu $g"
export CUDA_VISIBLE_DEVICES=$g PYTHONPATH=$PWD/src HF_HUB_OFFLINE=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
PY=/root/jpp_lens/.venv/bin/python
$PY scripts/x1/x1_score_batch.py --tag 9b --prefix t7_9b_ --filters f4 --const both --lens $T/map__contwords__nall__ce.pt $T/map__prefwords__nall__ce.pt
$PY scripts/x1/x1_score_batch.py --tag 9b --prefix t7_9b_ --filters f4 --const auto --lens $T/t7_jpp_plus_aconst.pt $T/t7_xfer_*.pt $T/t7_proj_*.pt
echo T7BATCH_DONE
