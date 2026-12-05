#!/bin/bash
# mp1 2B replication (ON THE POD), after mp1_collect.sh 2b: identical recipe, lam = 1, nothing retuned.
#   fleet run <pod> mp1p2 --cd /workspace/o-lens-improvement -- "bash scripts/mp1/mp1_2b.sh"
set -euo pipefail
R=/workspace/o-lens-improvement; cd $R
M=Qwen/Qwen3.5-2B
PY=/root/jpp_lens/.venv/bin/python
export PYTHONPATH=$R/src PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
step() { echo "=== $(date +%T) $*"; }
D=.hf27/mp1/2b; MP=$R/.hf27/mp1/maps
V0=$R/.hf27/w9/maps/E_2b_spec_lin_ce_98k.pt; V2=$MP/2b_mp1v2.pt; V4=$MP/2b_mp1v4.pt
step targets; [ -f $D/targets_c.pt ] || $PY scripts/mp1/mp1_targets.py $M --dirs $D --out $D --alphas u=0,c=1
step fit_v2;  [ -f $V2 ] || $PY scripts/mp1/mp1_fit.py $M --target $D/targets_u.pt --name mp1v2
step fit_v4;  [ -f $V4 ] || $PY scripts/mp1/mp1_fit.py $M --target $D/targets_c.pt --name mp1v4
step posstats
[ -f runs/mp1/pos_stats_2b.md ] || $PY scripts/mp1/mp1_eval.py $M --dir $D --maps V0=$V0,V2=$V2,V4=$V4 --lams 1 \
  --combo jpp+V2+V4=V2+V4 --out runs/mp1/pos_stats_2b
step dumps
DU="bash scripts/d2/d2_dump.sh 2b"
$DU auto/candidates/mp1_alens.py "J++ + A-lens mp1 V0 U98k lam1" MP1_MAPS=$V0
$DU auto/candidates/mp1_alens.py "J++ + A-lens mp1 V2 uncentred 98k x5 lam1" MP1_MAPS=$V2
$DU auto/candidates/mp1_alens.py "J++ + A-lens mp1 V4 centred 98k x5 lam1" MP1_MAPS=$V4
$DU auto/candidates/mp1_alens.py "A-lens mp1 V0 U98k" ALENS_BASE=none MP1_MAPS=$V0
$DU auto/candidates/mp1_alens.py "A-lens mp1 V2 uncentred 98k x5" ALENS_BASE=none MP1_MAPS=$V2
$DU auto/candidates/mp1_alens.py "A-lens mp1 V4 centred 98k x5" ALENS_BASE=none MP1_MAPS=$V4
$DU auto/candidates/mp1_alens.py "J++" ALENS_BASE=JPP MP1_MAPS=$V0 MP1_W=0
step done
