#!/bin/bash
# x1 J++ fitter timing (pod): 4 examples of each layout, rlens, at two rows-per-pass values; prints s/example and peak
# GPU memory per (layout, rpp) so the budget is fixed before the long fits. Needs the routers (x1_jlaunch.sh routers).
#   bash scripts/x1/x1_jtime.sh <9b|2b> [rpp1 rpp2]       (default 16 32)
# Outputs: .hf27/x1/<tag>/j/time/<layout>_rpp<r>/timing.json ; summary runs/x1/j/time_<tag>.json
set -uo pipefail
R=/workspace/o-lens-improvement; PY=${PY:-/root/jpp_lens/.venv/bin/python}
export PYTHONPATH=$R/src HF_HUB_OFFLINE=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True JA1_FLA=0
TAG=$1; RP1=${2:-16}; RP2=${3:-32}
case $TAG in 2b) M=Qwen/Qwen3.5-2B ;; 9b) M=Qwen/Qwen3.5-9B ;; esac
J=$R/.hf27/x1/$TAG/j; IDS=$R/runs/x1/ids_train_$TAG.json; mkdir -p $J/time $R/runs/x1/j
for L in next_all next_end asked asked_nextword asked_reply; do
  for RPP in $RP1 $RP2; do
    O=$J/time/${L}_rpp$RPP
    rm -rf $O
    $PY $R/scripts/x1/x1_jfit.py fit --model $M --layout $L --ids-file $IDS --n 4 --lrp rlens --rpp $RPP \
      --router $J/routers/router_$(case $L in next_*) echo raw ;; *) echo $L ;; esac)_K8.pt \
      --out $O > $O.log 2>&1 || { echo "$L rpp$RPP FAILED (see $O.log)"; tail -5 $O.log; }
  done
done
$PY - "$J/time" "$R/runs/x1/j/time_$TAG.json" <<'PY'
import json, os, sys
d, out = sys.argv[1], sys.argv[2]
res = {}
for k in sorted(os.listdir(d)):
    f = f"{d}/{k}/timing.json"
    if os.path.isdir(f"{d}/{k}") and os.path.exists(f):
        s = json.load(open(f)); s.pop("per_example", None); res[k] = s
        print(f"{k:28s} s/example {s['sec_per_example']:7.1f} (excl. first)  peak {s['peak_gb']:5.1f} GB  "
              f"seq {s['mean_seq']:.0f} graph {s['mean_graph']:.0f} src {s['mean_src']:.1f} tgt {s['mean_tgt']:.1f}")
json.dump(res, open(out, "w"), indent=1)
PY
