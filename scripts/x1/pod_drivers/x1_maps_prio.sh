#!/bin/bash
# pod-local driver (orchestrator): main cells of the trained-map row first, then the full launcher (skips finished files).
set -uo pipefail
R=/workspace/o-lens-improvement; cd $R
export PYTHONPATH=$R/src HF_HUB_OFFLINE=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
PY=/root/jpp_lens/.venv/bin/python; M=Qwen/Qwen3.5-9B
run() { echo "+ $*"; "$@" || echo "PRIO-FAILED: $*"; }
for t in asked next_same; do
  run $PY scripts/x1/x1_fit_maps.py $M --target $t --n 64,128,256,512,1024,4096
  run $PY scripts/x1/x1_fit_maps.py $M --target $t --n 16384,all --tokens last4
done
run $PY scripts/x1/x1_fit_maps.py $M --target asked --n 64,128,256,512,1024 --variant inprompt
echo "PRIO-DONE $(date -u +%T)"
bash scripts/x1/x1_maps_launch.sh fit && bash scripts/x1/x1_maps_launch.sh offbench
