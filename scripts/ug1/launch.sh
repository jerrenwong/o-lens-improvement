#!/bin/bash
# ug1 launcher (pod wong-olens8, GPU 2). Usage: bash scripts/ug1/launch.sh --pilot | --full
cd /workspace/o-lens-improvement
export CUDA_VISIBLE_DEVICES=2 HF_HUB_OFFLINE=1 PYTHONPATH=/workspace/o-lens-improvement/src
/root/jpp_lens/.venv/bin/python scripts/ug1/ug1_gate.py "$@"
