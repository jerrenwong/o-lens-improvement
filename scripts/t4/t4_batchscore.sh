#!/bin/bash
# t4 scoring with the load-once batch scorer (pod GPU 1)
cd /workspace/o-lens-improvement
export CUDA_VISIBLE_DEVICES=1 PYTHONPATH=$PWD/src HF_HUB_OFFLINE=1
PY=/root/jpp_lens/.venv/bin/python
S="$PY scripts/x1/x1_score_batch.py --tag 9b --filters f4,f1"
$S --prefix t4_9b_ --lens .hf27/t4/lenses/9b/t4__asked__n1024__ridge__none__T1.pt .hf27/t4/lenses/9b/t4__next_same__nall__jppprox100__none__T1.pt
L=.hf27/x1/lenses/9b
$S --prefix x1_9b_ --lens $L/map__next_33__nall__ce.pt $L/map__next_33__nall__ridge.pt $L/map__asked__nall__ce.pt $L/map__asked__nall__ridge.pt $L/map__next_same__nall__ce.pt $L/map__next_same__nall__ridge.pt $L/map__asked__n1024__ce.pt $L/map__asked__n1024__ridge.pt
$S --prefix t4_9b_ --glob '/dev/shm/olens/t4/lenses/*.pt' --loop
