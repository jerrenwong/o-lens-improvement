#!/bin/bash
cd /workspace/o-lens-improvement; export T6_SET=v3 T6_HALF=all
sleep 62   # edits to existing files need up to a minute to reach the pod
for i in 0 1 2 3; do bash scripts/t6/launch_b.sh v3ver$i scripts/t6/t6_verify.py --fmt v1 --bs 128 --shard $i/4 & done; wait
