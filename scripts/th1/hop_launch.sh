#!/bin/bash
# Experiment 4 (two-hop bridge test, Qwen3.5-9B, one H100), end to end ON THE GPU POD. Pre-registration:
# runs/twohop/SPEC.md. Start from the hub (logs: /workspace/.fleet/jobs/<pod>/twohop.log, exit code twohop.exit):
#   fleet run <pod> twohop --cd /workspace/o-lens-improvement -- "bash scripts/th1/hop_launch.sh"
# Estimate (H100): setup + model download ~15 min (shared with ph1 if run on the same pod); items ~1 min; generation
# checks 2 x ~9.8k prompts x 12 tokens ~5 min; 4 prompt variants x ~9.8k forwards ~3 min; readouts 5 read positions x
# 4-6 lenses (J, J++, U, J++ + U; + ph1c, J++ + ph1c) x 7 layers x ~9.8k full-vocabulary unembeds ~10-17 min
# (was 6-8 lenses, ~15-25 min, before the decoy lenses were removed); analysis (CPU) ~2 min.  Total ~40 min.
# If experiment 3 has produced .hf27/ph1/maps/9b_ph1c.pt, the ph1c lenses are included automatically (run ph1 first).
set -euo pipefail
R=/workspace/o-lens-improvement; cd $R
M=Qwen/Qwen3.5-9B
[ -x /root/jpp_lens/.venv/bin/python ] || bash scripts/setup_pod.sh
PY=/root/jpp_lens/.venv/bin/python
export PYTHONPATH=$R/src PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
step() { echo "=== $(date +%T) $*"; }
step items;    $PY scripts/th1/hop_data.py $M | tee runs/twohop/items_9b.txt
step readout;  [ -f .hf27/twohop/readout_9b.pt ] || $PY scripts/th1/hop_readout.py $M --bs 32
step analyze;  $PY scripts/th1/hop_analyze.py 9b
step done
