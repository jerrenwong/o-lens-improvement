#!/bin/bash
# x1: score every lens without a finished run, in priority order, in passes (see scripts/x1/x1_score_all.py).
# Pod: X1_PY=/root/jpp_lens/.venv/bin/python bash scripts/x1/x1_score_all.sh   (GPU guard on by default when X1_PY is set)
R=/workspace/o-lens-improvement; cd $R
if [ -n "${X1_PY:-}" ]; then export X1_GPU_GUARD=${X1_GPU_GUARD:-1} X1_GPU_ONLY=${X1_GPU_ONLY-0} PYTHONPATH=$R/src HF_HUB_OFFLINE=1; exec $X1_PY scripts/x1/x1_score_all.py "$@"
else exec env PYTHONPATH=$R/.hf27/cpuenv PYTHONNOUSERSITE=1 /usr/bin/python3.12 scripts/x1/x1_score_all.py "$@"; fi
