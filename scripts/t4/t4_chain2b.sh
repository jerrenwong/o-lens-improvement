#!/bin/bash
# t4 chain 2 (pod GPU 1): prox sweep (validation only), experiment (i) fits not needing lambda / next_33, then A-lens side (ii)+(iii)
cd /workspace/o-lens-improvement
export PYTHONPATH=/workspace/o-lens-improvement/src HF_HUB_OFFLINE=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True CUDA_VISIBLE_DEVICES=1
F="/root/jpp_lens/.venv/bin/python scripts/t4/t4_fitm.py Qwen/Qwen3.5-9B --root /dev/shm/olens/x1"
until [ "$(cat /workspace/.fleet/jobs/wong-olens8/x1mirror.exit 2>/dev/null)" = 0 ]; do sleep 20; done
set -x
$F --target next_same --n all --layers 8,16,24 --no-save --cfg jpp:0:none:1,jpp:1:none:1,jpp:10:none:1,jpp:100:none:1,jpp:1000:none:1,jpp:10000:none:1
$F --target asked --n all --cfg ridge:0:none:1
$F --target asked --n 1024 --cfg ridge:0:none:1
$F --target next_same --n all --cfg jpp:0:none:1,ridge:0:none:1
$F --target asked --n all --cfg ridge:0:tokens:1,ridge:0:words:1,ridge:0:top10:1
$F --target asked --n all --cfg ridge:0:none:0.25,ridge:0:none:0.5,ridge:0:none:2,ridge:0:none:4,ridge:0:none:top1
$F --target asked --n all --cfg ridge:0:tokens:0.25,ridge:0:tokens:0.5,ridge:0:tokens:2,ridge:0:tokens:4,ridge:0:tokens:top1
