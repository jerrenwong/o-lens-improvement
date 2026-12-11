#!/bin/bash
# x1 off-benchmark check for the lenses x1_maps_launch.sh offbench does not cover (Jacobian lenses at n256, released
# J++, logit lens), with the unchanged scripts/x1/x1_offbench.py, reading the stores from the pod's RAM-disk mirror.
# Pod, after /workspace/.fleet/jobs/wong-olens8/x1mirror.exit is 0:
#   bash scripts/x1/x1_offbench_more.sh            -> runs/x1/offbench/<lens stem>.json (+ ref__model_* rows)
# Logit lens = an INTERFACE file with W = identity (fp16, written once to /dev/shm/x1_identity_9b.pt).
set -uo pipefail
R=/workspace/o-lens-improvement; cd $R
export PYTHONPATH=$R/src HF_HUB_OFFLINE=1
PY=${X1_PY:-/root/jpp_lens/.venv/bin/python}
ROOT=${X1_OB_ROOT:-/dev/shm/olens/x1}
L=.hf27/x1/lenses/9b
ID=/dev/shm/x1_identity_9b.pt
[ -f $ID ] || $PY - <<PY
import torch
I = torch.eye(4096, dtype=torch.float16)
torch.save({"model": "Qwen/Qwen3.5-9B", "layers": [4, 8, 12, 16, 20, 24, 28], "W": {l: I for l in [4, 8, 12, 16, 20, 24, 28]},
            "b": None, "meta": {"estimator": "identity", "target": "logit lens"}}, open("$ID", "wb"))
PY
LENSES=""
for t in next_end next_all asked asked_nextword asked_reply; do for e in single experts; do LENSES="$LENSES $L/jpp_${e}__${t}__n256.pt"; done; done
LENSES="$LENSES $L/ref__released_jpp.pt $ID"
# GPU 0 only, wait for 25 GB (coordinator)
g=""; for i in $(seq 40); do read -r gi gf < <(nvidia-smi --query-gpu=index,memory.free --format=csv,noheader,nounits | tr -d ',' | awk '$1==0')
  [ "$gf" -ge 25000 ] && { g=$gi; break; }; sleep 30; done
[ -z "$g" ] && { echo "no GPU"; exit 5; }
CUDA_VISIBLE_DEVICES=$g $PY scripts/x1/x1_offbench.py Qwen/Qwen3.5-9B --root $ROOT --lens $LENSES
echo "offbench_more done"
