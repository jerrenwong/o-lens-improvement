#!/bin/bash
# o9 pod setup: venv on the local disk, weights on the RAM disk (both vanish on a pod restart). Public repos, no token.
set -euo pipefail
export HF_HOME=/dev/shm/hf
mkdir -p $HF_HOME
[ -x /root/o9venv/bin/python ] || uv venv -p 3.12 /root/o9venv
PY=/root/o9venv/bin/python
uv pip install --python $PY "torch==2.11.0" "transformers==5.14.1" "peft==0.19.1" "flash-linear-attention==0.6.1" safetensors numpy huggingface_hub accelerate
$PY -c "from huggingface_hub import snapshot_download as s; s('agu18dec/final_olens', max_workers=8)" > /root/dl_olens.log 2>&1 &
P1=$!
$PY -c "from huggingface_hub import snapshot_download as s; s('Qwen/Qwen3.6-27B', revision='6a9e13bd6fc8f0983b9b99948120bc37f49c13e9', max_workers=16)" > /root/dl_base.log 2>&1 &
P2=$!
wait $P1; wait $P2
mkdir -p $HF_HOME/hub/models--Qwen--Qwen3.6-27B/refs
echo -n 6a9e13bd6fc8f0983b9b99948120bc37f49c13e9 > $HF_HOME/hub/models--Qwen--Qwen3.6-27B/refs/main
$PY -c "import torch, transformers, peft, fla; print(torch.__version__, transformers.__version__, peft.__version__, torch.cuda.device_count(), torch.cuda.is_available())"
echo "o9 setup done"
