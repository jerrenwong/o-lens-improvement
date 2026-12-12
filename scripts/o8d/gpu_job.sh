#!/bin/bash
# o8d: guard + env + sampling then AR scoring on one GPU. usage: gpu_job.sh <gpu> <cond>
g=$1; c=$2; D=/root/o8d; S=/dev/shm/o8d; P=/root/jpp_lens/.venv/bin/python
free() { nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits -i $g; }
while true; do a=$(free); if [ "$a" -ge 63488 ]; then sleep 20; b=$(free); [ "$b" -ge 63488 ] && break; fi; echo "guard wait $a"; sleep 60; done
export CUDA_VISIBLE_DEVICES=$g HF_HOME=/dev/shm/hf HF_HUB_OFFLINE=1 PYTHONPATH=/dev/shm/o8pkgs:/workspace/o-lens-improvement/src PYTHONUNBUFFERED=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
cd $D
$P $D/o8d_pool.py $c $S/acts_bench.pt $S/keys.json $S/pool_$c.jsonl || exit 1
$P $D/o8d_arscore.py spans $S/acts_bench.pt $S/pool_${c}_scored.jsonl $S/pool_$c.jsonl || exit 2
echo JOB DONE
