#!/bin/bash
# t4 chain 8: when chain 5 reaches its next_33 (iii) step (already run by chain 7), stop chain 5 and run its last step
cd /workspace/o-lens-improvement
export PYTHONPATH=/workspace/o-lens-improvement/src HF_HUB_OFFLINE=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True CUDA_VISIBLE_DEVICES=1
J=/workspace/.fleet/jobs/wong-olens8
until grep -q "next_33 --n 16384 --cfg jpp:100:none:0.25" $J/t4chain5.log; do sleep 20; done
tmux kill-session -t t4chain5; sleep 5; echo 0 > $J/t4chain5.exit
F="/root/jpp_lens/.venv/bin/python scripts/t4/t4_fitm.py Qwen/Qwen3.5-9B --root /dev/shm/olens/x1 --lens-dir /dev/shm/olens/t4/lenses"
$F --target next_same --n all --cfg jpp:0:tokens:1,jpp:0:words:1,jpp:0:top10:1
for f in /dev/shm/olens/t4/lenses/*.pt; do d=.hf27/t4/lenses/9b/$(basename $f); [ -f $d ] || cat $f > $d; done
