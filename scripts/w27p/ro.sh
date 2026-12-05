#!/bin/bash
# usage (pod wong-olens7): W27_MAP=... W27_MODE=add bash ro.sh <arm> <families csv> [extra w27_make_readouts args, e.g. --center]
# = scripts/w27/ro.sh on GPU 0 (this pod has one GPU); 27B shards from /root/hf27 (scripts/fix_hf27_links.py).
source /workspace/o-lens-improvement/scripts/wsb/env.sh
export HF_HOME=/root/hf27 HF_HUB_CACHE=/root/hf27/hub HF_HUB_OFFLINE=1   # 27B cache of scripts/fix_hf27_links.py (tokenizer + shards)
NAME=$1; FAMS=$2; shift 2
cd $R
CUDA_VISIBLE_DEVICES=0 HF_HUB_OFFLINE=1 $WPY scripts/w27/w27_make_readouts.py --lens custom --candidate auto/candidates/w27_alens.py \
  --name $NAME --families $FAMS --layers 24,32,40,48,56 --filter f4 "$@"
