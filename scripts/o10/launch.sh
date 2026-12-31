#!/bin/bash
# launch.sh <job> "<cmd>": copy scripts/o10 (and o9 helpers) to the pod's /root/o10, run in tmux; logs in /workspace/.fleet/jobs/wong-olens10/<job>.{log,exit}
cd "$(dirname "$0")"; rm -rf /dev/shm/o10src; cp -r . /dev/shm/o10src.$$; tar c -C /dev/shm/o10src.$$ . | ssh wong-olens10 'mkdir -p /root/o10 && tar x -C /root/o10'; tar c -C ../o9 common.py score.py | ssh wong-olens10 'tar x -C /root/o10'
J=/workspace/.fleet/jobs/wong-olens10
ssh wong-olens10 "cd /root/o10; rm -f $J/$1.exit; printf '%s\n' '$2' > job_$1.sh; tmux new-session -d -s $1 \"export HF_HOME=/dev/shm/hf HF_HUB_CACHE=/dev/shm/hf/hub PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True TMPDIR=/dev/shm; bash job_$1.sh > $J/$1.log 2>&1; echo \\\$? > $J/$1.exit\""; echo started $1
rm -rf /dev/shm/o10src.$$
