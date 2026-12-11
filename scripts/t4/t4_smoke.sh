#!/bin/bash
# t4 smoke tests (pod, GPU 1): one layer, each new flag; log runs/t4/logs/smoke.log
cd /workspace/o-lens-improvement
export PYTHONPATH=/workspace/o-lens-improvement/src HF_HUB_OFFLINE=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True CUDA_VISIBLE_DEVICES=1
PY=/root/jpp_lens/.venv/bin/python
F="$PY scripts/t4/t4_fit.py Qwen/Qwen3.5-9B --layers 16 --no-save --force"
set -x
$F --target asked --n 1024 --start ridge --target-form top10 --target-temp 1 --name smoke_asked_n1024_top10_T1
$PY scripts/t4/t4_collect33.py Qwen/Qwen3.5-9B --tokens last4 --only c002000_002500
for fm in none tokens words; do $F --target asked --n 1024 --start ridge --target-form $fm --target-temp 1 --name smoke_asked_n1024_${fm}_T1 --max-steps 300; done
$F --target asked --n 1024 --start ridge --target-form tokens --target-temp 0.5 --name smoke_asked_tokens_T0.5 --max-steps 300
$F --target asked --n 1024 --start ridge --target-form tokens --target-temp top1 --name smoke_asked_tokens_top1 --max-steps 300
$F --target next_same --n 1024 --start jpp --target-form none --target-temp 1 --name smoke_same_jpp_free --max-steps 300
$F --target next_same --n 1024 --start jpp --prox 1 --target-form none --target-temp 1 --name smoke_same_jpp_prox1 --max-steps 300
$F --target next_33 --n 300 --tokens last4 --start jpp --target-form none --target-temp 1 --name smoke_33_jpp_free --max-steps 300
$F --target next_33 --n 300 --tokens last4 --start ridge --target-form words --target-temp 2 --name smoke_33_ridge_words_T2 --max-steps 300
