#!/bin/bash
# half B, once (runs/t6/SPEC_halfB.md); refuses to run if a read-out already exists
cd /workspace/o-lens-improvement; L=scripts/t6/launch_b.sh
[ -e .hf27/t6/readout_B.pt ] && { echo "half B already read"; exit 1; }
export T6_HALF=B
bash $L B_readout scripts/t6/t6_readout.py
bash $L B_x scripts/t6/t6_x.py
bash $L B_an scripts/t6/t6_xanalyze.py
bash $L B_merge scripts/t6/t6_halfB.py merge
T6_HALF=AB bash $L B_tables scripts/t6/t6_halfB.py tables
