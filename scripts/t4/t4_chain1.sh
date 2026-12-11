#!/bin/bash
# t4 prox sweep (validation only) (pod GPU 1)
cd /workspace/o-lens-improvement
export PYTHONPATH=/workspace/o-lens-improvement/src HF_HUB_OFFLINE=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True CUDA_VISIBLE_DEVICES=1
PY=/root/jpp_lens/.venv/bin/python
F="$PY scripts/t4/t4_fit.py Qwen/Qwen3.5-9B --layers 8,16,24 --no-save --force --target next_same --n all --start jpp --target-form none --target-temp 1"
set -x
$F --name proxsweep_free
for L in 1 10 100 1000 10000; do $F --prox $L --name proxsweep_$L; done
# experiment (i), fits that need neither lambda nor the next_33 store
G="$PY scripts/t4/t4_fit.py Qwen/Qwen3.5-9B --target-form none --target-temp 1"
$G --target asked --n all --start ridge
$G --target asked --n 1024 --start ridge
$G --target next_same --n all --start jpp
$G --target next_same --n all --start ridge
