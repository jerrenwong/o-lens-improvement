#!/bin/bash
# hub: bash go.sh <name> [args]; copies the code to the pod, runs in tmux, waits (at most 9 min), prints the log
n=$1; shift; H=wong-olens9
ssh $H 'mkdir -p /root/olens_code/scripts/st2 /root/jobs'
for f in st2_run.py st2_ablate.py st2_ablate2.py launch.sh; do ssh $H "cat > /root/olens_code/scripts/st2/$f" < /workspace/o-lens-improvement/scripts/st2/$f; done
ssh $H "rm -f /root/jobs/$n.exit; tmux new-session -d -s $n 'ST2=${ST2:-st2_run.py} bash /root/olens_code/scripts/st2/launch.sh $n $*'"
timeout 540 ssh $H "for i in \$(seq 105); do [ -f /root/jobs/$n.exit ] && break; sleep 5; done; cat /root/jobs/$n.exit; grep -v Warning /root/jobs/$n.log | tail -n 70 | cut -c1-900"
