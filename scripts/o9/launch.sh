#!/bin/bash
# usage: launch.sh <job> <command...>   copies scripts/o9 to the pod's local disk and runs the command there in tmux.
# Log and exit code go where `fleet jobs/log` look: /workspace/.fleet/jobs/wong-olens10/<job>.{log,exit}
set -e
D="$(cd "$(dirname "$0")" && pwd)"; J=/workspace/.fleet/jobs/wong-olens10; job=$1; shift
tar -C "$D" -cf - . | ssh wong-olens10 "mkdir -p /root/o9 $J && tar -C /root/o9 --no-same-owner -xf -"
printf '%s\n' "export HF_HOME=/dev/shm/hf HF_HUB_OFFLINE=\${HF_HUB_OFFLINE-1} PYTHONUNBUFFERED=1 TOKENIZERS_PARALLELISM=false" "cd /root/o9" "$*" \
 | ssh wong-olens10 "cat > /root/o9/job_$job.sh; rm -f $J/$job.exit; tmux new-session -d -s $job 'bash /root/o9/job_$job.sh > $J/$job.log 2>&1; echo \$? > $J/$job.exit'"
echo "started $job"
