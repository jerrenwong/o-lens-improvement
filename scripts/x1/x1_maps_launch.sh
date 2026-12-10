#!/bin/bash
# x1 trained maps on Qwen3.5-9B, pod commands in order (one H100 80 GB). Every step is resumable / skips finished files.
#   fleet run <pod> x1maps --cd /workspace/o-lens-improvement -- "bash scripts/x1/x1_maps_launch.sh all"
# Stages: collect | fit | offbench | all.   X1_DRY=1 prints the commands only.
set -euo pipefail
R=/workspace/o-lens-improvement; cd $R
export PYTHONPATH=$R/src HF_HUB_OFFLINE=1
PY=${PY:-/root/jpp_lens/.venv/bin/python}
M=Qwen/Qwen3.5-9B
L=.hf27/x1/lenses/9b
run() { echo "+ $*"; [ -n "${X1_DRY:-}" ] || "$@"; }
stage=${1:-all}

if [[ $stage == collect || $stage == all ]]; then
  # 1. all tokens + in-prompt inputs until 1,024 valid training ids (pool 2000..~3100)
  run $PY scripts/x1/x1_collect.py $M --ids-from 2000 --n 1000 --min-valid 1024 --tokens all --inprompt
  # 2. all tokens until 4,096 valid (+ margin for 10 draws at 128 = 1,280: covered)
  run $PY scripts/x1/x1_collect.py $M --ids-from 2000 --n 4000 --min-valid 4096 --tokens all
  # 3. last4 over the whole pool (0..1999 = off-benchmark rows; 2000.. = 16,384 and all)
  run $PY scripts/x1/x1_collect.py $M --ids-from 0 --n 100000 --tokens last4
  run $PY scripts/x1/x1_collect.py $M --ids-only
fi

if [[ $stage == fit || $stage == all ]]; then
  for t in next_end next_same next_33 asked; do
    run $PY scripts/x1/x1_fit_maps.py $M --target $t --n 64,128,256,512,1024,4096          # all tokens
    run $PY scripts/x1/x1_fit_maps.py $M --target $t --n 16384,all --tokens last4
    run $PY scripts/x1/x1_fit_maps.py $M --target $t --n 128 --draw 1,2,3,4,5,6,7,8,9      # 10 draws at 128 (d0 above)
    run $PY scripts/x1/x1_fit_maps.py $M --target $t --n 64,128,256,512,1024,4096 --variant last
    run $PY scripts/x1/x1_fit_maps.py $M --target $t --n 16384,all --tokens last4 --variant last
    run $PY scripts/x1/x1_fit_maps.py $M --target $t --n 128,1024 --variant const
    run $PY scripts/x1/x1_fit_maps.py $M --target $t --n all --tokens last4 --variant const
  done
  run $PY scripts/x1/x1_fit_maps.py $M --target asked --n 64,128,256,512,1024 --variant inprompt
  for t in asked next_end; do
    run $PY scripts/x1/x1_fit_maps.py $M --target $t --n 128,1024 --variant shuf
    run $PY scripts/x1/x1_fit_maps.py $M --target $t --n all --tokens last4 --variant shuf
  done
  run $PY scripts/x1/x1_fit_maps.py $M --target next_same --n 1024 --variant ident
  run $PY scripts/x1/x1_fit_maps.py $M --target next_same --n all --tokens last4 --variant ident
  # reproduction check on the OLD 98k data (stored recipe's 30-token target and split), compare with
  # runs/w9/fits/E_9b_spec_lin_ce_98k.json
  run $PY scripts/x1/x1_fit_maps.py $M --target asked --old --old-dist w2 --old-split w9 --n all
  run $PY scripts/x1/x1_fit_maps.py $M --target asked --old --old-dist own --old-split w9 --n all
fi

if [[ $stage == offbench || $stage == all ]]; then
  run $PY scripts/x1/x1_offbench.py $M --lens $(ls $L/map__*.pt | grep -v old3)
  run $PY scripts/x1/x1_offbench.py $M --no-const --lens $(ls $L/map__*__ce.pt)
  run $PY scripts/x1/x1_offbench.py --table
fi
echo "[x1 maps launch] stage $stage done"
