#!/bin/bash
cd /workspace/o-lens-improvement
bash scripts/t4/t4_scoreq.sh runs/t4/queue_a.txt
bash scripts/t4/t4_refscore2.sh
