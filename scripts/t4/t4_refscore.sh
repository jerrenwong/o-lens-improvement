#!/bin/bash
# t4: score Task 1 reference maps not yet scored under f4/f1 (existing runs skipped), fast RAM path, GPU 1
cd /workspace/o-lens-improvement
export X1_GPU_GUARD=1 X1_GPU_ONLY=1 X1_FILTERS="f4 f1" X1_MIN_FREE=22000
until [ -f /workspace/.fleet/jobs/wong-olens8/t4scoreq.exit ]; do sleep 60; done
for s in map__next_33__nall__ce map__next_33__nall__ridge map__asked__nall__ce map__asked__nall__ridge map__next_same__nall__ce map__next_same__nall__ridge map__asked__n1024__ce map__asked__n1024__ridge; do
  bash scripts/x1/x1_score_ram.sh 9b .hf27/x1/lenses/9b/$s.pt x1_9b_$s
done
