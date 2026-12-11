#!/bin/bash
# GPU 2: training smoke (1 step, CONTROL, smoke data) + scoring smoke, then collection shard 1 (cont, ask)
P=/root/jpp_lens/.venv/bin/python; S=/workspace/o-lens-improvement/scripts/o8c; D=/dev/shm/olens/o8c/smoke6
mkdir -p $D/ar
$P $S/o8c_train3.py CONTROL 0 $D $D/ar --steps 1 --micro 32 --smoke && O8C_SMOKE=1 $P $S/o8c_score.py $D/eval $D released=released ctrl=$D/ar/CONTROL_s0_smoke.safetensors
echo "SMOKE CHAIN EXIT $?"
$P $S/o8c_collect5.py cont 1 2 /dev/shm/olens/o8c/coll --bs 128 && $P $S/o8c_collect5.py ask 1 2 /dev/shm/olens/o8c/coll --bs 64
