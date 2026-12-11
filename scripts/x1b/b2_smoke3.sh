#!/bin/bash
# x1 2B smoke part 2 (stores from b2_smoke.sh in /root/b2test; its nextword agree step failed only because the test had no ids < 2000)
set -uxo pipefail
export CUDA_VISIBLE_DEVICES=${GPU:-0}
R=/workspace/o-lens-improvement; PY=/root/jpp_lens/.venv/bin/python; S=$R/scripts/x1
export PYTHONPATH=$R/src HF_HUB_OFFLINE=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True JA1_FLA=0 X1_MEM_GB=18
M=Qwen/Qwen3.5-2B; T=/root/b2test
cd $R
export X1_EVERY=2
for L in next_all asked asked_nextword asked_reply; do
  case $L in next_all|next_end) s=raw ;; *) s=$L ;; esac
  $PY $S/x1_jfit.py fit --model $M --layout $L --ids-file $T/ids4.json --n 4 --lrp rlens --rpp 16 --router $T/j/routers/router_${s}_K8.pt --out $T/j/$L || exit 17
done
ls -R $T/j/next_end | head -30
SL=$(ls -d $T/j/next_end/slot* | head -1)
$PY $S/x1_jpost.py --model $M --tag 2b --snap $SL --form both --lens-dir $T/lenses --scratch $T/scratch --cache-path $T/cache.pt || exit 18
ls -la $T/lenses
echo SMOKE OK
