#!/bin/bash
# mp1 collection (ON THE POD): ph1 multi-position collection extended (9b: passages 50k..100k; 2b: 0..100k).
#   bash scripts/mp1/mp1_collect.sh 9b|2b
set -euo pipefail
R=/workspace/o-lens-improvement; cd $R
PY=/root/jpp_lens/.venv/bin/python
export PYTHONPATH=$R/src PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
case $1 in
  9b) $PY scripts/ph1/ph1_collect.py Qwen/Qwen3.5-9B --start 50000 --end 100000 --chunk 10000 --K 4 --prefix_cache \
        --out .hf27/mp1/9b --reuse_full '.hf27/ask5/Y_9b_w{k}.pt,.hf27/w9/9b_new/Ys_w{k}.pt' ;;
  2b) $PY scripts/ph1/ph1_collect.py Qwen/Qwen3.5-2B --start 0 --end 100000 --chunk 10000 --K 4 --prefix_cache \
        --out .hf27/mp1/2b --reuse_full '.hf27/ask5/Y_2b_w{k}.pt,.hf27/w9/2b_new/Ys_w{k}.pt' ;;
esac
echo "=== $(date +%T) collect $1 done"
