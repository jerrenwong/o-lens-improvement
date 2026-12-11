#!/bin/bash
set -uo pipefail
R=/workspace/o-lens-improvement; cd $R
PY=/root/jpp_lens/.venv/bin/python
export HF_HUB_OFFLINE=1 PYTHONPATH=$R/src CUDA_VISIBLE_DEVICES=2
md5sum -c runs/t5/md5_jobBC.txt || { echo "STALE COPY"; exit 9; }
$PY scripts/t5/t5_setC.py || echo "FAILED setC"
until [ -f .hf27/t5/meansA.pt ]; do sleep 30; done; sleep 60
$PY scripts/t5/t5_setB.py || { echo "FAILED setB"; exit 1; }
