#!/bin/bash
# x1 2B collection (pod). Same commands as scripts/x1/x1_maps_launch.sh stage collect (no --inprompt: no inprompt maps on 2B),
# plus x1_ids_filter.py, the frozen id list for the Jacobian fits, and the "Next word:" label target at the last4 store.
#   b2_collect.sh A <gpu>   : all tokens to 1,024 valid -> ids filter -> runs/x1/ids_frozen_2b.json; all to 4,096; last4 pool 0..49999
#   b2_collect.sh B <gpu>   : last4 pool 50000..99999
#   b2_collect.sh NW <gpu>  : ids list rewrite + filter, then nextword targets for every last4 chunk
set -uo pipefail
export CUDA_VISIBLE_DEVICES=$2
R=/workspace/o-lens-improvement; cd $R; PY=/root/jpp_lens/.venv/bin/python; S=scripts/x1
export PYTHONPATH=$R/src HF_HUB_OFFLINE=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
M=Qwen/Qwen3.5-2B
case $1 in
A)
  $PY $S/x1_collect.py $M --ids-from 2000 --n 1000 --min-valid 1024 --tokens all || exit 3
  $PY $S/x1_ids_filter.py 2b || exit 4
  [ -f runs/x1/ids_frozen_2b.json ] || cp runs/x1/ids_train_2b.json runs/x1/ids_frozen_2b.json
  echo "frozen $(date +%T)"
  $PY $S/x1_collect.py $M --ids-from 2000 --n 4000 --min-valid 4096 --tokens all || exit 5
  $PY $S/x1_ids_filter.py 2b || exit 6
  echo "all4096 $(date +%T)"
  $PY $S/x1_collect.py $M --ids-from 0 --n 50000 --tokens last4 || exit 7 ;;
B)
  $PY $S/x1_collect.py $M --ids-from 50000 --n 50000 --tokens last4 || exit 8 ;;
NW)
  $PY $S/x1_collect.py $M --ids-only || exit 9
  $PY $S/x1_ids_filter.py 2b || exit 10
  $PY scripts/x1b/x1_nextword_collect_2b.py $M --label nextword || exit 11 ;;
esac
echo "done $1 $(date +%T)"
