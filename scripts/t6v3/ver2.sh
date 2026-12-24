#!/bin/bash
cd /root/olens_code; export T6_SET=v3 T6_HALF=all

for i in 0 1 2 3; do bash scripts/t6v3/launch_c.sh v3ver$i scripts/t6/t6_verify.py --fmt v1 --bs 128 --shard $i/4 & done; wait
