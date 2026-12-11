#!/bin/bash
# t4 prox sweep (validation only) then the unmasked next_33 collection (pod GPU 1)
cd /workspace/o-lens-improvement
export PYTHONPATH=/workspace/o-lens-improvement/src HF_HUB_OFFLINE=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True CUDA_VISIBLE_DEVICES=1
PY=/root/jpp_lens/.venv/bin/python
F="$PY scripts/t4/t4_fit.py Qwen/Qwen3.5-9B --layers 8,16,24 --no-save --force --target next_same --n all --start jpp --target-form none --target-temp 1"
set -x
$F --name proxsweep_free
for L in 0.01 0.1 1 10; do $F --prox $L --name proxsweep_$L; done
$PY scripts/t4/t4_collect33.py Qwen/Qwen3.5-9B --tokens last4
