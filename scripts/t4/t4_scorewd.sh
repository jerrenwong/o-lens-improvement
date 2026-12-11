#!/bin/bash
# keep a polling batch scorer alive until chain 5 has ended, then one final pass
cd /workspace/o-lens-improvement
export CUDA_VISIBLE_DEVICES=1 PYTHONPATH=$PWD/src HF_HUB_OFFLINE=1
J=/workspace/.fleet/jobs/wong-olens8
S="/root/jpp_lens/.venv/bin/python scripts/x1/x1_score_batch.py --tag 9b --filters f4,f1"
L=.hf27/x1/lenses/9b
$S --prefix x1_9b_ --lens $L/map__next_33__n16384__ce.pt $L/map__next_33__n16384__ridge.pt
until [ -f $J/t4chain5.exit ]; do $S --prefix t4_9b_ --glob '/dev/shm/olens/t4/lenses/*.pt' --loop; sleep 60; done
$S --prefix t4_9b_ --glob '/dev/shm/olens/t4/lenses/*.pt'
