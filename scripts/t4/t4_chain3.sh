#!/bin/bash
# t4 chain 3 (pod GPU 1): experiment (i) J-lens side with lambda = 100 and next_33 (after the unmasked store is complete)
cd /workspace/o-lens-improvement
export PYTHONPATH=/workspace/o-lens-improvement/src HF_HUB_OFFLINE=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True CUDA_VISIBLE_DEVICES=1
F="/root/jpp_lens/.venv/bin/python scripts/t4/t4_fitm.py Qwen/Qwen3.5-9B --root /dev/shm/olens/x1 --lens-dir /dev/shm/olens/t4/lenses --u33-root /dev/shm/olens/t4"
mkdir -p /dev/shm/olens/t4/lenses
cp_bg() { (for f in /dev/shm/olens/t4/lenses/*.pt; do d=.hf27/t4/lenses/9b/$(basename $f); [ -f $d ] || cat $f > $d; done) & }
set -x
$F --target next_same --n all --cfg jpp:100:none:1; cp_bg
until [ "$(ls /dev/shm/olens/t4/9b/last4/*/done.pt | wc -l)" -ge 200 ]; do sleep 30; done
$F --target next_33 --n all --cfg jpp:0:none:1,jpp:100:none:1,ridge:0:none:1; cp_bg
wait
