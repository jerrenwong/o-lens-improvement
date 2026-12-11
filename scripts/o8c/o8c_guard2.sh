#!/bin/bash
# o8c GPU guard: wait until GPU $1 has >= 62 GB free on two checks 20 s apart; never touches other processes.
# usage: bash o8c_guard.sh <gpu> <cmd...>   (runs cmd with CUDA_VISIBLE_DEVICES=<gpu> and the o8 pod env)
g=$1; shift
free() { nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits -i $g; }
while true; do
  a=$(free); if [ "$a" -ge 63488 ]; then sleep 20; b=$(free); [ "$b" -ge 63488 ] && break; fi
  echo "guard: gpu $g free ${a} MiB, waiting $(date -u +%H:%M:%S)"; sleep 60
done
echo "guard: gpu $g free, start $(date -u +%H:%M:%S)"
export CUDA_VISIBLE_DEVICES=$g HF_HOME=/dev/shm/hf HF_HUB_OFFLINE=1 PYTHONPATH=/dev/shm/o8pkgs:/workspace/o-lens-improvement/src PYTHONUNBUFFERED=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
exec "$@"
