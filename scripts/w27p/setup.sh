#!/bin/bash
# w27p pod setup (wong-olens7, 1 GPU): (a) jpp_lens env exists; (b) WSB env via scripts/wsb/setup_pod.sh PULL=0;
# (c) 27B HF cache on /root as symlinks into the blobs already on /workspace (scripts/fix_hf27_links.py): no download,
#     only the shards actually opened (lm_head, final norm) are read over the network FS.
set -euo pipefail
cd /workspace/o-lens-improvement
/root/jpp_lens/.venv/bin/python scripts/fix_hf27_links.py
# tokenizer at the benchmark revision (wsbench DEFAULT_REVISION), used by w27_make_readouts.py
HF_HOME=/root/hf27 /root/jpp_lens/.venv/bin/python -c "from huggingface_hub import snapshot_download as s; s('Qwen/Qwen3.6-27B', revision='6a9e13bd6fc8f0983b9b99948120bc37f49c13e9', allow_patterns=['*.json', '*.txt', '*.jinja'], ignore_patterns=['model.safetensors.index.json'])"
PULL=0 bash scripts/wsb/setup_pod.sh
echo "w27p setup done"
