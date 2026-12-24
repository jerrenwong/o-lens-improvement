#!/bin/bash
# v2 read-out and analysis (runs/t6v2/SPEC.md)
cd /workspace/o-lens-improvement; L=scripts/t6/launch_b.sh
export T6_SET=v2 T6_HALF=all
bash $L v2_readout scripts/t6/t6_readout.py
bash $L v2_x scripts/t6/t6_x.py
bash $L v2_tables scripts/t6/t6v2_analyze.py
