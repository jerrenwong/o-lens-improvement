#!/bin/bash
# o8c smoke: build on the smoke collection, 1-step train, score pass on a small subset
set -e
P=/root/jpp_lens/.venv/bin/python; S=/workspace/o-lens-improvement/scripts/o8c; D=/dev/shm/olens/o8c/smoke6
: build already done
mkdir -p $D/ar
$P $S/o8c_train2.py CONTROL 0 $D $D/ar --steps 1 --micro 32 --smoke
O8C_SMOKE=1 $P $S/o8c_score.py $D/eval $D released=released asked=$D/ar/CONTROL_s0_smoke.safetensors
