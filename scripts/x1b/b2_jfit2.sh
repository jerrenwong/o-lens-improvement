#!/bin/bash
# x1 2B Jacobian lenses (pod), one layout per process: b2_jfit2.sh <gpu> <layout> <n> "<post specs>"
# = orchestrator's /dev/shm/x1_pilot.sh + x1_cont.sh with M=Qwen3.5-2B, TAG=2b, ids_frozen_2b, sums/checkpoints/routers on the
# pod RAM disk /dev/shm/olens/x1b/j (coordinator 23:35Z), rsync --inplace to .hf27/x1/2b/j after each post; lens files on /workspace.
# Posts: "64" -> snap_n64; "128+128" -> snap_n256 minus snap_n128 (disjoint draw d1 of 128).
set -uo pipefail
export CUDA_VISIBLE_DEVICES=$1; L=$2; N=$3; POSTS=$4
R=/workspace/o-lens-improvement; PY=/root/jpp_lens/.venv/bin/python
export PYTHONPATH=$R/src HF_HUB_OFFLINE=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True JA1_FLA=0 X1_MEM_GB=${X1_MEM_GB:-19}
M=Qwen/Qwen3.5-2B; TAG=2b; RPP=${RPP:-16}
J=/dev/shm/olens/x1b/j; IDS=$R/runs/x1/ids_frozen_$TAG.json; LG=$R/runs/x1/2b/jlogs; mkdir -p $J/routers $LG $R/.hf27/x1/2b/j
until [ -f $IDS ]; do sleep 30; done
case $L in next_all|next_end) S=raw ;; *) S=$L ;; esac
RT=$J/routers/router_${S}_K8.pt
# raw router is shared by next_all / next_end: the first process builds it, the other waits (mkdir lock)
if mkdir $J/routers/$S.lock 2>/dev/null; then
  [ -f $RT ] || $PY $R/scripts/x1/x1_jfit.py router --model $M --src $S --ids-file $IDS --nr 1000 --out $RT >> $LG/router_$S.log 2>&1 || { echo "router $S FAILED"; exit 2; }
  touch $J/routers/$S.done
else
  until [ -f $J/routers/$S.done ]; do sleep 20; done
fi
echo "[$(date +%T)] fit $L to $N rpp $RPP"
$PY $R/scripts/x1/x1_jfit.py fit --model $M --layout $L --ids-file $IDS --n $N --lrp rlens --rpp $RPP --router $RT --out $J/$L >> $LG/fit_$L.log 2>&1 \
  || { echo "fit $L $N FAILED $(date +%T)"; exit 3; }
for p in $POSTS; do
  if [[ $p == *+* ]]; then n=${p%+*}; m=${p#*+}; snap=$J/$L/snap_n$((n + m)); minus="--minus $J/$L/snap_n$m"; name=n${n}_d$((m / n)); else snap=$J/$L/snap_n$p; minus=""; name=n$p; fi
  $PY $R/scripts/x1/x1_jpost.py --model $M --tag $TAG --snap $snap $minus --form both --scratch $J/scratch_$L \
      --cache-path $J/readout_resid_cache_$L.pt >> $LG/post_${L}_$name.log 2>&1 && echo "posted $L $name $(date +%T)" || echo "post $L $name FAILED $(date +%T)"
done
rsync -a --inplace --exclude 'slot*' $J/$L $J/routers $R/.hf27/x1/2b/j/ && echo "synced $L $(date +%T)"
echo "[$(date +%T)] done $L $N"
