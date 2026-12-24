#!/bin/bash
# hub: bash go.sh <name> <script> [args]; copies this folder's code to the pod and starts the job in tmux
n=$1; shift; H=wong-olens9
ssh $H 'mkdir -p /root/jobs; [ -d /root/olens_code27 ] || cp -r /root/olens_code /root/olens_code27; mkdir -p /root/olens_code27/scripts/st2_27b'
for f in /workspace/o-lens-improvement/scripts/st2_27b/*.py /workspace/o-lens-improvement/scripts/st2_27b/launch.sh; do ssh $H "cat > /root/olens_code27/scripts/st2_27b/$(basename $f)" < $f; done
ssh $H "rm -f /root/jobs/$n.exit; tmux new-session -d -s $n 'bash /root/olens_code27/scripts/st2_27b/launch.sh $n $*'"
