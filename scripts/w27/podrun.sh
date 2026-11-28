#!/bin/bash
# usage (pod): bash podrun.sh <job> <python args...>  -> tmux session <job>, GPU 1, 27B env, log/exit under /workspace/.fleet/jobs/wong-olens6
J=$1; shift
L=/workspace/.fleet/jobs/wong-olens6
rm -f $L/$J.exit
CMD="cd /workspace/o-lens-improvement && CUDA_VISIBLE_DEVICES=1 HF_HOME=${HFH:-/dev/shm/hf27} HF_HUB_CACHE=${HFH:-/dev/shm/hf27}/hub HF_HUB_OFFLINE=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True /root/jpp_lens/.venv/bin/python $* > $L/$J.log 2>&1; echo \$? > $L/$J.exit"
tmux new -d -s $J "$CMD"
echo started $J
