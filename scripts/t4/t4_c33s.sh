#!/bin/bash
cd /workspace/o-lens-improvement
export PYTHONPATH=/workspace/o-lens-improvement/src HF_HUB_OFFLINE=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True CUDA_VISIBLE_DEVICES=1
/root/jpp_lens/.venv/bin/python scripts/t4/t4_collect33s.py Qwen/Qwen3.5-9B --tokens last4 --bs 64 --shard $1
