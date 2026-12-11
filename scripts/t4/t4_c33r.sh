#!/bin/bash
# unmasked next_33 store on the RAM disk; first copies chunks already finished on /workspace
cd /workspace/o-lens-improvement
export PYTHONPATH=/workspace/o-lens-improvement/src HF_HUB_OFFLINE=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True CUDA_VISIBLE_DEVICES=1
O=/dev/shm/olens/t4/9b/last4; mkdir -p $O
for d in .hf27/t4/9b/last4/c*; do [ -f $d/done.pt ] && [ ! -f $O/$(basename $d)/done.pt ] && mkdir -p $O/$(basename $d) && cp $d/U33_* $O/$(basename $d)/ && cp $d/done.pt $O/$(basename $d)/; done
/root/jpp_lens/.venv/bin/python scripts/t4/t4_collect33r.py Qwen/Qwen3.5-9B --tokens last4 --bs 64 --shard $1
