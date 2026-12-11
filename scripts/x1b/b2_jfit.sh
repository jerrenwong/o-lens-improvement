#!/bin/bash
# x1 2B Jacobian lenses (pod): b2_jfit.sh <gpu> <n> "<post specs>" <layout...>
# = /dev/shm/x1_pilot.sh + x1_cont.sh (orchestrator's 9B drivers) with M=Qwen3.5-2B, TAG=2b, ids_frozen_2b, logs under runs/x1/2b.
# Router (if missing), fit to n (resumes), then lens files for each post spec: "64" -> snap_n64; "128+128" -> snap_n256 minus snap_n128.
set -uo pipefail
export CUDA_VISIBLE_DEVICES=$1; N=$2; POSTS=$3; shift 3
R=/workspace/o-lens-improvement; PY=/root/jpp_lens/.venv/bin/python
export PYTHONPATH=$R/src HF_HUB_OFFLINE=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True JA1_FLA=0 X1_MEM_GB=${X1_MEM_GB:-18}
M=Qwen/Qwen3.5-2B; TAG=2b; RPP=${RPP:-32}
J=$R/.hf27/x1/$TAG/j; IDS=$R/runs/x1/ids_frozen_$TAG.json; LG=$R/runs/x1/2b/jlogs; mkdir -p $J/routers $LG
until [ -f $IDS ]; do sleep 30; done
src() { case $1 in next_all|next_end) echo raw ;; *) echo $1 ;; esac; }
for L in "$@"; do
  RT=$J/routers/router_$(src $L)_K8.pt
  if [ ! -f $RT ]; then
    $PY $R/scripts/x1/x1_jfit.py router --model $M --src $(src $L) --ids-file $IDS --nr 1000 --out $RT >> $LG/router_$(src $L).log 2>&1 || { echo "router $L FAILED $(date +%T)"; continue; }
  fi
  echo "[$(date +%T)] fit $L to $N rpp $RPP"
  $PY $R/scripts/x1/x1_jfit.py fit --model $M --layout $L --ids-file $IDS --n $N --lrp rlens --rpp $RPP --router $RT --out $J/$L >> $LG/fit_$L.log 2>&1 \
    || { echo "fit $L $N FAILED $(date +%T)"; continue; }
  for p in $POSTS; do
    if [[ $p == *+* ]]; then n=${p%+*}; m=${p#*+}; snap=$J/$L/snap_n$((n + m)); minus="--minus $J/$L/snap_n$m"; name=n${n}_d$((m / n)); else snap=$J/$L/snap_n$p; minus=""; name=n$p; fi
    $PY $R/scripts/x1/x1_jpost.py --model $M --tag $TAG --snap $snap $minus --form both >> $LG/post_${L}_$name.log 2>&1 && echo "posted $L $name $(date +%T)" || echo "post $L $name FAILED $(date +%T)"
  done
  echo "[$(date +%T)] done $L $N"
done
