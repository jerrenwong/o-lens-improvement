#!/bin/bash
# t4 scoring queue (pod, GPU 1, fast RAM path): bash scripts/t4/t4_scoreq.sh <list file of lens stems>
# waits for runs/t4/fits/<stem>.json, scores the lens from /dev/shm/olens/t4/lenses (else .hf27/t4/lenses/9b), f4 + f1 held-out
cd /workspace/o-lens-improvement
export X1_GPU_GUARD=1 X1_GPU_ONLY=1 X1_FILTERS="f4 f1" X1_MIN_FREE=${X1_MIN_FREE:-22000}
for s in $(cat $1); do
  for i in $(seq 1440); do [ -f runs/t4/fits/$s.json ] && break; sleep 30; done
  L=/dev/shm/olens/t4/lenses/$s.pt; [ -f $L ] || L=.hf27/t4/lenses/9b/$s.pt
  bash scripts/x1/x1_score_ram.sh 9b $L t4_9b_${s#t4__}
done
echo QUEUE_DONE
