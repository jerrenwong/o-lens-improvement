#!/bin/bash
# x1 2B collection (pod), stores on the pod RAM disk /dev/shm/olens/x1/2b (coordinator 23:35Z), copied to
# .hf27/x1/2b/ with rsync --inplace after each stage. Same collector commands as scripts/x1/x1_maps_launch.sh (no --inprompt).
#   A <gpu>: all tokens to 1,024 valid -> ids filter -> ids_frozen_2b.json; all to 4,096 valid
#   L <gpu> <from> <n>: last4 store for pool ids [from, from+n)
#   NW <gpu>: id list rewrite + filter, nextword targets at last4 (x1b copy: agreement json tagged)
set -uo pipefail
export CUDA_VISIBLE_DEVICES=$2
R=/workspace/o-lens-improvement; cd $R; PY=/root/jpp_lens/.venv/bin/python; S=scripts/x1
export PYTHONPATH=$R/src HF_HUB_OFFLINE=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
M=Qwen/Qwen3.5-2B; RT=/dev/shm/olens/x1; mkdir -p $RT/2b $R/.hf27/x1/2b
sync_up() { rsync -a --inplace $RT/2b/$1 $R/.hf27/x1/2b/ && echo "synced $1 $(date +%T)"; }
case $1 in
A)
  $PY $S/x1_collect.py $M --root $RT --ids-from 2000 --n 1000 --min-valid 1024 --tokens all || exit 3
  $PY $S/x1_ids_filter.py 2b || exit 4
  [ -f runs/x1/ids_frozen_2b.json ] || cp runs/x1/ids_train_2b.json runs/x1/ids_frozen_2b.json
  echo "frozen $(date +%T)"
  $PY $S/x1_collect.py $M --root $RT --ids-from 2000 --n 4000 --min-valid 4096 --tokens all || exit 5
  $PY $S/x1_ids_filter.py 2b || exit 6
  sync_up all ;;
L)
  $PY $S/x1_collect.py $M --root $RT --ids-from $3 --n $4 --tokens last4 || exit 8
  sync_up last4 ;;
NW)
  $PY $S/x1_collect.py $M --root $RT --ids-only || exit 9
  $PY $S/x1_ids_filter.py 2b || exit 10
  $PY scripts/x1b/x1_nextword_collect_2b.py $M --root $RT --label nextword || exit 11
  sync_up last4_nextword ;;
esac
echo "done $1 $(date +%T)"
