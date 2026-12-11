#!/bin/bash
# t4 scoring queue (pod): bash scripts/t4/t4_score.sh <list file of lens stems>; waits for each lens file, scores f4 + f1 held-out
cd /workspace/o-lens-improvement
export X1_PY=/root/jpp_lens/.venv/bin/python X1_GPU_GUARD=1 X1_GPU_ONLY=1 X1_MIN_FREE=${X1_MIN_FREE:-24000}
D=.hf27/t4/lenses/9b
for s in $(cat $1); do
  for i in $(seq 720); do [ -f runs/t4/fits/$s.json ] && break; sleep 60; done
  sleep 5
  bash scripts/x1/x1_score.sh 9b $D/$s.pt t4_9b_${s#t4__}
done
echo QUEUE_DONE
