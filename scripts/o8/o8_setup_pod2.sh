#!/bin/bash
# o8 (Task 8, step 0) pod setup, v2. /dev/shm is mounted noexec (compiled .so files cannot load from it), so the
# Python env is the pod's /root/jpp_lens/.venv (torch 2.11, transformers 5.14.1, fla 0.6.1) plus pure-python peft
# 0.19.1 in /dev/shm/o8pkgs (PYTHONPATH). Weights on the RAM disk (vanish on pod restart; re-run this script):
#   /dev/shm/hf : agu18dec/final_olens (~3 GB) + Qwen/Qwen3.6-27B at the O-lens revision 6a9e13bd (~55 GB)
# Public repos; no token used. Idempotent.
set -euo pipefail
export HF_HOME=/dev/shm/hf UV_CACHE_DIR=/dev/shm/uvcache
PY=/root/jpp_lens/.venv/bin/python
mkdir -p $HF_HOME /dev/shm/o8pkgs
PYTHONPATH=/dev/shm/o8pkgs $PY -c "import peft" 2>/dev/null || uv pip install --python $PY --target /dev/shm/o8pkgs --no-deps "peft==0.19.1"
$PY - <<'PY'
import time
from huggingface_hub import snapshot_download as s
t = time.time()
print("olens", s("agu18dec/final_olens", max_workers=8), flush=True)
print("base", s("Qwen/Qwen3.6-27B", revision="6a9e13bd6fc8f0983b9b99948120bc37f49c13e9", max_workers=16), time.time() - t, flush=True)
PY
# refs/main -> the O-lens revision, so offline loaders that ask for "main" (lite model) find this snapshot
mkdir -p $HF_HOME/hub/models--Qwen--Qwen3.6-27B/refs; echo -n 6a9e13bd6fc8f0983b9b99948120bc37f49c13e9 > $HF_HOME/hub/models--Qwen--Qwen3.6-27B/refs/main
PYTHONPATH=/dev/shm/o8pkgs $PY -c "import torch, transformers, peft, fla; print(torch.__version__, transformers.__version__, peft.__version__, torch.cuda.device_count())"
echo "o8 setup done"
