#!/bin/bash
# x1 2B: every fitter end to end on a few examples, outputs under pod-local /root/b2test (wiped after).
set -uxo pipefail
export CUDA_VISIBLE_DEVICES=${GPU:-0}
R=/workspace/o-lens-improvement; PY=/root/jpp_lens/.venv/bin/python; S=$R/scripts/x1
export PYTHONPATH=$R/src HF_HUB_OFFLINE=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True JA1_FLA=0 X1_MEM_GB=18
M=Qwen/Qwen3.5-2B; T=/root/b2test; rm -rf $T; mkdir -p $T/runs $T/lenses $T/logs
cd $R
$PY $S/x1_collect.py $M --ids-from 2000 --n 24 --tokens all --root $T --runs $T/runs || exit 11
$PY $S/x1_collect.py $M --ids-from 2000 --n 24 --tokens last4 --root $T --runs $T/runs || exit 12
cp $T/runs/ids_train_2b.json $T/ids_all.json
$PY $S/x1_nextword_collect.py $M --label nextword --root $T || exit 13
$PY -c "import json;print(json.load(open('$T/runs/ids_train_2b.json')))"
for t in asked next_same; do
  $PY $S/x1_fit_maps_lbl.py $M --target $t --n 16 --root $T --ids $T/runs/ids_train_2b.json --lens-dir $T/lenses --log-dir $T/logs --max-steps 100 || exit 14
done
$PY $S/x1_fit_maps_lbl.py $M --target asked_nextword --n all --tokens last4 --root $T --ids $T/runs/ids_train_2b.json --lens-dir $T/lenses --log-dir $T/logs --max-steps 100 || exit 15
$PY -c "import json;print(json.dumps(json.load(open('$R/runs/x1/ids_frozen_9b.json'))[:4]))" > $T/ids4.json
export X1_EVERY=2
for s in raw asked asked_nextword asked_reply; do
  $PY $S/x1_jfit.py router --model $M --src $s --ids-file $T/ids4.json --nr 4 --out $T/j/routers/router_${s}_K8.pt || exit 16
done
for L in next_end next_all asked asked_nextword asked_reply; do
  case $L in next_all|next_end) s=raw ;; *) s=$L ;; esac
  $PY $S/x1_jfit.py fit --model $M --layout $L --ids-file $T/ids4.json --n 4 --lrp rlens --rpp 32 --router $T/j/routers/router_${s}_K8.pt --out $T/j/$L || exit 17
done
ls -R $T/j/next_end | head -30
SL=$(ls -d $T/j/next_end/slot* | head -1)
$PY $S/x1_jpost.py --model $M --tag 2b --snap $SL --form both --lens-dir $T/lenses --scratch $T/scratch --cache-path $T/cache.pt || exit 18
ls -la $T/lenses
echo SMOKE OK
