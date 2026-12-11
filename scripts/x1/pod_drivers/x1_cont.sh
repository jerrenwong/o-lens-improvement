#!/bin/bash
# pod-local driver (orchestrator): x1_cont.sh <gpu> <layout> <n> "<post specs>"
# Continues a layout's fit to n (resumes from its checkpoints), then writes lens files for each post spec:
#   "128"      -> lens from snap_n128            "128+128" -> lens from snap_n256 minus snap_n128 (a disjoint draw of 128)
set -uo pipefail
export CUDA_VISIBLE_DEVICES=$1; L=$2; N=$3; POSTS=$4
R=/workspace/o-lens-improvement; PY=/root/jpp_lens/.venv/bin/python
export PYTHONPATH=$R/src HF_HUB_OFFLINE=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True JA1_FLA=0
M=Qwen/Qwen3.5-9B; TAG=9b; RPP=${RPP:-32}
J=$R/.hf27/x1/$TAG/j; IDS=$R/runs/x1/ids_frozen_$TAG.json; LG=$R/runs/x1/j/logs_$TAG
case $L in next_all|next_end) S=raw ;; *) S=$L ;; esac
RT=$J/routers/router_${S}_K8.pt
echo "[$(date +%T)] fit $L to $N rpp $RPP"
$PY $R/scripts/x1/x1_jfit.py fit --model $M --layout $L --ids-file $IDS --n $N --lrp rlens --rpp $RPP --router $RT --out $J/$L >> $LG/fit_$L.log 2>&1 \
  || { echo "fit $L $N FAILED at rpp $RPP $(date +%T); retrying at rpp 16"; \
       $PY $R/scripts/x1/x1_jfit.py fit --model $M --layout $L --ids-file $IDS --n $N --lrp rlens --rpp 16 --router $RT --out $J/$L >> $LG/fit_$L.log 2>&1 || { echo "fit $L $N FAILED again $(date +%T)"; exit 1; }; }
for p in $POSTS; do
  if [[ $p == *+* ]]; then n=${p%+*}; m=${p#*+}; snap=$J/$L/snap_n$((n + m)); minus="--minus $J/$L/snap_n$m"; name=n${n}_d$((m / n)); else snap=$J/$L/snap_n$p; minus=""; name=n$p; fi
  $PY $R/scripts/x1/x1_jpost.py --model $M --tag $TAG --snap $snap $minus --form both >> $LG/post_${L}_$name.log 2>&1 && echo "posted $L $name $(date +%T)" || echo "post $L $name FAILED $(date +%T)"
done
echo "[$(date +%T)] done $L $N"
