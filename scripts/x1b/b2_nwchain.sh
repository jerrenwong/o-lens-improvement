#!/bin/bash
# wait for both last4 halves, then collection stage NW on the freest of GPU 0/2
JB=/workspace/.fleet/jobs/wong-olens8
for j in b2colL1 b2colL2 b2colA; do until [ -f $JB/$j.exit ]; do sleep 60; done; done
g=$(nvidia-smi --query-gpu=index,memory.free --format=csv,noheader,nounits | tr -d ',' | awk '$1==0||$1==2' | sort -k2 -n -r | head -1 | cut -d' ' -f1)
exec bash /root/b2_collect2.sh NW $g
