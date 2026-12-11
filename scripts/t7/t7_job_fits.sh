#!/bin/bash
# T7 fits on the pod: W2 (asked const, asked shuf) and W3 (contwords, prefwords). n = all, last4, RAM-disk store.
set -e
cd /workspace/o-lens-improvement
md5sum -c runs/t7/md5_fits.txt
export PYTHONPATH=/workspace/o-lens-improvement/src HF_HUB_OFFLINE=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
PY=/root/jpp_lens/.venv/bin/python
ROOT=/dev/shm/olens/x1
for i in $(seq 60); do [ "$(cat /workspace/.fleet/jobs/wong-olens8/x1mirror.exit 2>/dev/null)" = 0 ] && break; sleep 30; done
[ "$(cat /workspace/.fleet/jobs/wong-olens8/x1mirror.exit 2>/dev/null)" = 0 ] || ROOT=/workspace/o-lens-improvement/.hf27/x1
echo "root $ROOT"
$PY scripts/t7/t7_fit_maps.py Qwen/Qwen3.5-9B --target asked --n all --tokens last4 --variant const --root $ROOT
$PY scripts/t7/t7_fit_maps.py Qwen/Qwen3.5-9B --target contwords --n all --tokens last4 --root $ROOT
$PY scripts/t7/t7_fit_maps.py Qwen/Qwen3.5-9B --target prefwords --n all --tokens last4 --root $ROOT
$PY scripts/t7/t7_fit_maps.py Qwen/Qwen3.5-9B --target asked --n all --tokens last4 --variant shuf --root $ROOT
echo T7FITS_DONE
