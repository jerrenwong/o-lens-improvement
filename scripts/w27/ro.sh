#!/bin/bash
# usage (pod): W27_MAP=... W27_MODE=add|delta bash ro.sh <arm name> <families csv> [extra make_readouts args, e.g. --center]
# GPU 1; readouts -> .hf27/wsb/readouts/<arm>; 5 layers; filter f4; candidate auto/candidates/w27_alens.py
source /workspace/o-lens-improvement/scripts/wsb/env.sh
NAME=$1; FAMS=$2; shift 2
cd $R
CUDA_VISIBLE_DEVICES=1 $WPY scripts/w27/w27_make_readouts.py --lens custom --candidate auto/candidates/w27_alens.py \
  --name $NAME --families $FAMS --layers 24,32,40,48,56 --filter f4 "$@"
