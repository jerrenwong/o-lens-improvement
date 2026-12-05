#!/bin/bash
# mp1 9B pipeline (ON THE POD), after mp1_collect.sh 9b. Resumable (skips finished outputs). Plan: runs/mp1/PLAN.md.
#   fleet run <pod> mp1p9 --cd /workspace/o-lens-improvement -- "bash scripts/mp1/mp1_9b.sh"
set -euo pipefail
R=/workspace/o-lens-improvement; cd $R
M=Qwen/Qwen3.5-9B
PY=/root/jpp_lens/.venv/bin/python
export PYTHONPATH=$R/src PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
step() { echo "=== $(date +%T) $*"; }
D=.hf27/mp1/9b; MP=$R/.hf27/mp1/maps
V0=$R/.hf27/w9/maps/E_9b_spec_lin_ce_98k.pt; V1=$R/.hf27/ph1/maps/9b_ph1u.pt
V2=$MP/9b_mp1v2.pt; V3=$MP/9b_mp1v3.pt; V4=$MP/9b_mp1v4.pt
step targets; [ -f $D/targets_c.pt ] || $PY scripts/mp1/mp1_targets.py $M --dirs .hf27/ph1/9b,$D --out $D --alphas u=0,h=0.5,c=1
step fit_v2;  [ -f $V2 ] || $PY scripts/mp1/mp1_fit.py $M --target $D/targets_u.pt --name mp1v2
step fit_v3;  [ -f $V3 ] || $PY scripts/mp1/mp1_fit.py $M --target $D/targets_h.pt --name mp1v3
step fit_v4;  [ -f $V4 ] || $PY scripts/mp1/mp1_fit.py $M --target $D/targets_c.pt --name mp1v4
step posstats
[ -f runs/mp1/pos_stats_9b.md ] || $PY scripts/mp1/mp1_eval.py $M --dir $D --maps V0=$V0,V1=$V1,V2=$V2,V3=$V3,V4=$V4 \
  --lams 1 --combo jpp+V2+V4=V2+V4 --out runs/mp1/pos_stats_9b
step dumps_lam1
DU="bash scripts/d2/d2_dump.sh 9b"
$DU auto/candidates/mp1_alens.py "J++ + A-lens mp1 V0 U98k lam1" MP1_MAPS=$V0
$DU auto/candidates/mp1_alens.py "J++ + A-lens mp1 V1 ph1u lam1" MP1_MAPS=$V1
$DU auto/candidates/mp1_alens.py "J++ + A-lens mp1 V2 uncentred 98k x5 lam1" MP1_MAPS=$V2
$DU auto/candidates/mp1_alens.py "J++ + A-lens mp1 V3 half-centred 98k x5 lam1" MP1_MAPS=$V3
$DU auto/candidates/mp1_alens.py "J++ + A-lens mp1 V4 centred 98k x5 lam1" MP1_MAPS=$V4
$DU auto/candidates/mp1_alens.py "J++ + A-lens mp1 V2 + V4 lam1" MP1_MAPS=$V2,$V4
step twohop_halfA
[ -f .hf27/twohop/readout_9b_mp1A.pt ] || $PY scripts/mp1/mp1_hop_readout.py $M --half A --bs 32
$PY scripts/th1/hop_analyze.py 9b_mp1A && cp runs/twohop/results_9b_mp1A.md runs/mp1/twohop_halfA.md
step dumps_alone
$DU auto/candidates/mp1_alens.py "A-lens mp1 V2 uncentred 98k x5" ALENS_BASE=none MP1_MAPS=$V2
$DU auto/candidates/mp1_alens.py "A-lens mp1 V3 half-centred 98k x5" ALENS_BASE=none MP1_MAPS=$V3
$DU auto/candidates/mp1_alens.py "A-lens mp1 V4 centred 98k x5" ALENS_BASE=none MP1_MAPS=$V4
step dumps_fitlam   # secondary: lam from the frozen alens search on the fit split (ph1_alens -> q2_alens)
$DU auto/candidates/ph1_alens.py "J++ + A-lens mp1 V2 uncentred 98k x5 fitlam" ALENS_BASE=JPP PH1_MAP=$V2
$DU auto/candidates/ph1_alens.py "J++ + A-lens mp1 V3 half-centred 98k x5 fitlam" ALENS_BASE=JPP PH1_MAP=$V3
$DU auto/candidates/ph1_alens.py "J++ + A-lens mp1 V4 centred 98k x5 fitlam" ALENS_BASE=JPP PH1_MAP=$V4
step done
