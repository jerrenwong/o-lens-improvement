#!/bin/bash
# t4 chain 4 (pod GPU 1): every remaining fit, one process per (target, start group), priority order
cd /workspace/o-lens-improvement
export PYTHONPATH=/workspace/o-lens-improvement/src HF_HUB_OFFLINE=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True CUDA_VISIBLE_DEVICES=1
F="/root/jpp_lens/.venv/bin/python scripts/t4/t4_fitm.py Qwen/Qwen3.5-9B --root /dev/shm/olens/x1 --lens-dir /dev/shm/olens/t4/lenses --u33-root /dev/shm/olens/t4"
mkdir -p /dev/shm/olens/t4/lenses
cp_bg() { (for f in /dev/shm/olens/t4/lenses/*.pt; do d=.hf27/t4/lenses/9b/$(basename $f); [ -f $d ] || cat $f > $d; done) & }
c33() { until [ "$(ls /dev/shm/olens/t4/9b/last4/*/done.pt | wc -l)" -ge 200 ]; do sleep 30; done; }
set -x
$F --target next_same --n all --cfg jpp:0:none:1,ridge:0:none:1; cp_bg
$F --target asked --n all --cfg ridge:0:none:1; cp_bg
$F --target asked --n all --cfg ridge:0:tokens:1,ridge:0:words:1,ridge:0:top10:1; cp_bg
$F --target next_same --n all --cfg jpp:100:tokens:1,jpp:100:words:1,jpp:100:top10:1; cp_bg
$F --target asked --n all --cfg ridge:0:none:0.25,ridge:0:none:0.5,ridge:0:none:2,ridge:0:none:4,ridge:0:none:top1; cp_bg
$F --target asked --n all --cfg ridge:0:tokens:0.25,ridge:0:tokens:0.5,ridge:0:tokens:2,ridge:0:tokens:4,ridge:0:tokens:top1; cp_bg
c33
$F --target next_33 --n all --cfg jpp:0:none:1,jpp:100:none:1,ridge:0:none:1; cp_bg
$F --target next_same --n all --cfg jpp:100:none:0.25,jpp:100:none:0.5,jpp:100:none:2,jpp:100:none:4,jpp:100:none:top1; cp_bg
$F --target next_33 --n all --cfg jpp:100:tokens:1,jpp:100:words:1,jpp:100:top10:1; cp_bg
$F --target next_same --n all --cfg jpp:100:tokens:0.25,jpp:100:tokens:0.5,jpp:100:tokens:2,jpp:100:tokens:4,jpp:100:tokens:top1; cp_bg
$F --target next_33 --n all --cfg jpp:100:none:0.25,jpp:100:none:0.5,jpp:100:none:2,jpp:100:none:4,jpp:100:none:top1; cp_bg
$F --target next_33 --n all --cfg jpp:100:tokens:0.25,jpp:100:tokens:0.5,jpp:100:tokens:2,jpp:100:tokens:4,jpp:100:tokens:top1; cp_bg
wait
