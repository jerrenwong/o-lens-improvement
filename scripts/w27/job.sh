#!/bin/bash
# usage (pod): bash job.sh <job> <shell command...>  -> tmux <job>; log/exit under /workspace/.fleet/jobs/wong-olens6
J=$1; shift
L=/workspace/.fleet/jobs/wong-olens6
rm -f $L/$J.exit
printf '%s\n' "$*" > /dev/shm/$J.cmd
tmux new -d -s $J "bash /dev/shm/$J.cmd > $L/$J.log 2>&1; echo \$? > $L/$J.exit"
echo started $J
