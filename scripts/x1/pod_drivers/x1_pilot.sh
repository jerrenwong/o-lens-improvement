#!/bin/bash
# pod-local driver (orchestrator): x1_pilot.sh <gpu> <n> <layout...>   fits each layout to n (resumes), then writes both lens forms.
# Same commands as scripts/x1/x1_jlaunch.sh, but with a FROZEN id list (runs/x1/ids_frozen_9b.json) and one GPU per call.
set -uo pipefail
export CUDA_VISIBLE_DEVICES=$1; N=$2; shift 2
R=/workspace/o-lens-improvement; PY=/root/jpp_lens/.venv/bin/python
export PYTHONPATH=$R/src HF_HUB_OFFLINE=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True JA1_FLA=0
M=Qwen/Qwen3.5-9B; TAG=9b; RPP=${RPP:-16}
J=$R/.hf27/x1/$TAG/j; IDS=$R/runs/x1/ids_frozen_$TAG.json; LG=$R/runs/x1/j/logs_$TAG; mkdir -p $J/routers $LG
src() { case $1 in next_all|next_end) echo raw ;; *) echo $1 ;; esac; }
for L in "$@"; do
  RT=$J/routers/router_$(src $L)_K8.pt
  if [ ! -f $RT ]; then
    $PY $R/scripts/x1/x1_jfit.py router --model $M --src $(src $L) --ids-file $IDS --nr 1000 --out $RT >> $LG/router_$(src $L).log 2>&1 || { echo "router $L FAILED $(date +%T)"; continue; }
  fi
  $PY $R/scripts/x1/x1_jfit.py fit --model $M --layout $L --ids-file $IDS --n $N --lrp rlens --rpp $RPP --router $RT --out $J/$L >> $LG/fit_$L.log 2>&1 || { echo "fit $L FAILED $(date +%T)"; continue; }
  $PY $R/scripts/x1/x1_jpost.py --model $M --tag $TAG --snap $J/$L/snap_n$N --form both >> $LG/post_${L}_n$N.log 2>&1 || echo "post $L n$N FAILED $(date +%T)"
  echo "done $L n$N $(date +%T)"
done
