#!/bin/bash
# pod: model's own top-5 next tokens for the reading items (needs ~20 GB on one GPU; waits for one, as x1_score.sh does)
cd /workspace/o-lens-improvement
g=""; for i in $(seq 40); do read -r gi gf < <(nvidia-smi --query-gpu=index,memory.free --format=csv,noheader,nounits | tr -d ',' | awk '$1==0' | sort -k2 -n -r | head -1)
  [ "$gf" -ge 30000 ] && { g=$gi; break; }; sleep 30; done
[ -z "$g" ] && { echo "no GPU free"; exit 1; }
CUDA_VISIBLE_DEVICES=$g HF_HUB_OFFLINE=1 PYTHONPATH=$PWD/src /root/jpp_lens/.venv/bin/python scripts/x1/x1_reading_dump.py model-next
