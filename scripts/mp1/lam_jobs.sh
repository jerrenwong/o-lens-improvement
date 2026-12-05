#!/bin/bash
# lam_: lam-rule check (ON THE POD). Stage A: fit-split per-prompt scores per lam (lam_fitdump.py) for 9b and 2b.
# Stage B: qual dumps of J++ + V0 at fixed lam 0.25 / 0.5 / 2 (mp1_alens, MP1_W) on 9b and 2b; fresh J++ 2b dumps.
#   fleet run <pod> lam --cd /workspace/o-lens-improvement -- "bash scripts/mp1/lam_jobs.sh [A] [B]"
set -uo pipefail
R=/workspace/o-lens-improvement; cd $R
PY=/root/jpp_lens/.venv/bin/python
export PYTHONPATH=$R/src PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
O=runs/mp1/lam
for st in "$@"; do
 if [ $st = A ]; then for T in 9b 2b; do
  [ $T = 9b ] && M=Qwen/Qwen3.5-9B || M=Qwen/Qwen3.5-2B
  [ -f $O/fit_$T.json ] && continue
  echo "=== $(date +%T) fitdump $T"
  ALENS_E=$R/.hf27/w9/maps/E_${T}_spec_lin_ce_98k.pt LAM_OUT=$O/fit_$T.json \
   $PY auto/evaluate.py --lens scripts/mp1/lam_fitdump.py --model $M --filter f4 --name lam_fit_$T 2>&1 | grep -v "Loading weights" | tail -15
 done; fi
 if [ $st = B ]; then for T in 9b 2b; do
  V0=$R/.hf27/w9/maps/E_${T}_spec_lin_ce_98k.pt
  for w in 0.25 0.5 2; do
   bash scripts/d2/d2_dump.sh $T auto/candidates/mp1_alens.py "J++ + A-lens mp1 V0 U98k lam$w" MP1_MAPS=$V0 MP1_W=$w
  done
 done
 [ -f runs/qual/2b/jpp_lam_fresh.json ] || bash scripts/d2/d2_dump.sh 2b auto/candidates/alens.py "J++ lam fresh" ALENS_BASE=JPP0
 fi
done
echo "=== $(date +%T) all done"
