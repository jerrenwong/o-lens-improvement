#!/bin/bash
# x1 2B reference rows (pod). GATE first: released 2B J++ through the x1 path (convert -> x1_lens.py -> x1_score.sh).
#   bash scripts/x1b/b2_refs.sh gate | rest
set -uo pipefail
R=/workspace/o-lens-improvement; cd $R
export X1_PY=/root/jpp_lens/.venv/bin/python PYTHONPATH=$R/src HF_HUB_OFFLINE=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
export X1_GPU_GUARD=1 X1_GPU_ONLY=${X1_GPU_ONLY:-2} X1_MIN_FREE=${X1_MIN_FREE:-15000}
L=.hf27/x1/lenses/2b; S=scripts/x1/x1_score.sh; mkdir -p $L
if [ "$1" = gate ]; then
  [ -f $L/ref__released_jpp.pt ] || $X1_PY scripts/x1b/x1_convert_2b.py released JPP $L/ref__released_jpp.pt || exit 2
  bash $S 2b $L/ref__released_jpp.pt x1_2b_ref_jpp
else
  [ -f $L/ref__released_jlens.pt ] || $X1_PY scripts/x1b/x1_convert_2b.py released J $L/ref__released_jlens.pt || exit 2
  bash $S 2b identity x1_2b_ref_logit
  bash $S 2b $L/ref__released_jlens.pt x1_2b_ref_jlens
  M=$R/.hf27/w9/maps/E_2b_spec_lin_ce_98k.pt
  X1_CAND=auto/candidates/w9_alens.py ALENS_BASE=none ALENS_E=$M ALENS_E2=$M bash $S 2b - x1_2b_ref_alens98k
fi
