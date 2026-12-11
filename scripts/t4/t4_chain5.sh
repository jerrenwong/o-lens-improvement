#!/bin/bash
# t4 chain 5 (pod GPU 1): takes over from chain 4 when it reaches its next_33 wait; next_33 at n = 16384 (SPEC amendment)
cd /workspace/o-lens-improvement
export PYTHONPATH=/workspace/o-lens-improvement/src HF_HUB_OFFLINE=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True CUDA_VISIBLE_DEVICES=1
J=/workspace/.fleet/jobs/wong-olens8
F="/root/jpp_lens/.venv/bin/python scripts/t4/t4_fitm.py Qwen/Qwen3.5-9B --root /dev/shm/olens/x1 --lens-dir /dev/shm/olens/t4/lenses --u33-root /dev/shm/olens/t4"
cp_bg() { (for f in /dev/shm/olens/t4/lenses/*.pt; do d=.hf27/t4/lenses/9b/$(basename $f); [ -f $d ] || cat $f > $d; done) & }
until grep -q "^+ c33" $J/t4chain4.log; do sleep 30; done
tmux kill-session -t t4chain4
need() { for a in $(seq 2000 500 18500); do c=$(printf "c%06d_%06d" $a $((a+500))); [ -f /dev/shm/olens/t4/9b/last4/$c/done.pt ] || return 1; done; }
set -x
$F --target next_same --n all --cfg jpp:100:none:0.25,jpp:100:none:0.5,jpp:100:none:2,jpp:100:none:4,jpp:100:none:top1; cp_bg
until need; do sleep 30; done
$F --target next_33 --n 16384 --cfg jpp:0:none:1,jpp:100:none:1,ridge:0:none:1,jpp:100:tokens:1,jpp:100:words:1,jpp:100:top10:1; cp_bg
$F --target next_same --n all --cfg jpp:100:tokens:0.25,jpp:100:tokens:0.5,jpp:100:tokens:2,jpp:100:tokens:4,jpp:100:tokens:top1; cp_bg
$F --target next_33 --n 16384 --cfg jpp:100:none:0.25,jpp:100:none:0.5,jpp:100:none:2,jpp:100:none:4,jpp:100:none:top1,jpp:100:tokens:0.25,jpp:100:tokens:0.5,jpp:100:tokens:2,jpp:100:tokens:4,jpp:100:tokens:top1; cp_bg
$F --target next_same --n all --cfg jpp:0:tokens:1,jpp:0:words:1,jpp:0:top10:1; cp_bg
wait
