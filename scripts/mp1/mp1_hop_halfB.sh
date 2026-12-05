#!/bin/bash
# Score named lenses on TwoHopFact half B ONCE (runs/mp1/PLAN.md, protocol 4). Not run by mp1. On the pod:
#   fleet run <pod> mp1hopB --cd /workspace/o-lens-improvement -- "bash scripts/mp1/mp1_hop_halfB.sh jpp,V0,jpp+V0,jpp+V2"
# Arm names: jpp, V0..V4, jpp+V0..jpp+V4 (lam 1), jpp+V2+V4. Output runs/twohop/results_9b_mp1B.md (+ .json, examples).
set -euo pipefail
R=/workspace/o-lens-improvement; cd $R
[ $# -eq 1 ] || { sed -n 2,5p "$0"; exit 2; }
export PYTHONPATH=$R/src PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
/root/jpp_lens/.venv/bin/python scripts/mp1/mp1_hop_readout.py Qwen/Qwen3.5-9B --half B --arms "$1" --bs 32
/root/jpp_lens/.venv/bin/python scripts/th1/hop_analyze.py 9b_mp1B
cp runs/twohop/results_9b_mp1B.md runs/mp1/twohop_halfB.md
