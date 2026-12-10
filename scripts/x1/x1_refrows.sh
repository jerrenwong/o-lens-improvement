#!/bin/bash
# x1 REFERENCE ROWS: existing 9B lenses, each ALONE, on the held-out split (dev + test) under f4 and f1, via
# scripts/x1/x1_score.sh (hub CPU by default; pod: X1_PY=/root/jpp_lens/.venv/bin/python). Then the table.
#   bash scripts/x1/x1_refrows.sh            -> auto/runs/x1_9b_ref_<lens>_{f4,f1}_heldout, runs/x1/reference_rows.md
#   bash scripts/x1/x1_refrows.sh table      -> only rebuild the table
set -uo pipefail
R=/workspace/o-lens-improvement; cd $R
PYC=${X1_PY:-/usr/bin/python3.12}
L=.hf27/x1/lenses/9b
S=scripts/x1/x1_score.sh
if [ "${1:-}" != table ]; then  # "runs-only": score, no table
  if [ -z "${X1_PY:-}" ]; then export PYTHONPATH=$R/.hf27/cpuenv:$R/src:$R/.hf27/cpu_jpp_lens/src PYTHONNOUSERSITE=1 HF_HUB_OFFLINE=1
  else export PYTHONPATH=$R/src HF_HUB_OFFLINE=1; fi
  [ -f $L/ref__released_jpp.pt ] || $PYC scripts/x1/x1_convert.py released JPP $L/ref__released_jpp.pt
  [ -f $L/ref__released_jlens.pt ] || $PYC scripts/x1/x1_convert.py released J $L/ref__released_jlens.pt
  [ -f $L/ref__jpp_single_raw96.pt ] || $PYC scripts/x1/x1_convert.py matrix runs/r2_9b/A/A_full/pooled_A_full.pt $L/ref__jpp_single_raw96.pt jpp_single
  [ -f $L/ref__jpp_experts_raw96.pt ] || $PYC scripts/x1/x1_convert.py matrix runs/r2_9b/A/A_full/jpp_A_full.pt $L/ref__jpp_experts_raw96.pt jpp_experts
  bash $S 9b identity x1_9b_ref_logit
  bash $S 9b $L/ref__released_jlens.pt x1_9b_ref_jlens
  bash $S 9b $L/ref__released_jpp.pt x1_9b_ref_jpp
  bash $S 9b $L/ref__jpp_single_raw96.pt x1_9b_ref_jppsingle
  bash $S 9b $L/ref__jpp_experts_raw96.pt x1_9b_ref_jppexperts
  M=$R/.hf27/w9/maps/E_9b_spec_lin_ce_98k.pt
  X1_CAND=auto/candidates/w9_alens.py ALENS_BASE=none ALENS_E=$M ALENS_E2=$M bash $S 9b - x1_9b_ref_alens98k
  X1_CAND=auto/candidates/w3_f.py W3_MODE=alone W3_JU=runs/w3/9b/lens/unsA5_n128.pt bash $S 9b - x1_9b_ref_ajppA5
  X1_CAND=auto/candidates/w3_f.py W3_MODE=alone W3_JU=runs/w3/9b/lens/unsK1_n128.pt bash $S 9b - x1_9b_ref_ajppK1
fi
[ "${1:-}" = runs-only ] && exit 0
T=/dev/shm/x1_refrows_table.md
env -u PYTHONPATH -u PYTHONNOUSERSITE python3 scripts/x1/x1_table.py table "logit lens=x1_9b_ref_logit" "J-lens (ours)=x1_9b_ref_jlens" \
  "J++ released=x1_9b_ref_jpp" "J++ single matrix, raw text=x1_9b_ref_jppsingle" "J++ 8 experts, raw text=x1_9b_ref_jppexperts" \
  "A-lens 98k alone=x1_9b_ref_alens98k" "AJ++ 8 experts alone (stored A5)=x1_9b_ref_ajppA5" "AJ++ single alone (stored K1)=x1_9b_ref_ajppK1" \
  "AJ++ 8 experts, x1 re-fit=x1_9b_check_jpp_experts__asked__n128" "AJ++ single, x1 re-fit=x1_9b_check_jpp_single__asked__n128" \
  --out $T || exit 1
cat > runs/x1/reference_rows.md <<'MD'
# x1 reference rows (Qwen3.5-9B, held-out split: dev + test, never fit)

Scorer: auto/evaluate.py (--split heldout --orchestrator --lite), runs auto/runs/<stem>_{f4,f1}_heldout. Built by scripts/x1/x1_refrows.sh.

| row | file loaded | how it was fitted (from its stamp / info file) | candidate |
|---|---|---|---|
| logit lens | none (identity) | not fitted | x1_lens.py, X1_LENS=identity |
| J-lens (ours) | runs/v6_9b/jlens9b.pt (= ctx.J) -> .hf27/x1/lenses/9b/ref__released_jlens.pt | the scorer's J-lens (no stamp read here) | x1_lens.py |
| J++ released | artifacts/baselines/jpp9b_prefit.pt (= ctx.JPP) -> ref__released_jpp.pt | released by the authors | x1_lens.py |
| J++ single, raw text | runs/r2_9b/A/A_full/pooled_A_full.pt -> ref__jpp_single_raw96.pt | pooled Jacobian, raw WikiText, 96 prompts (pooled_A_full_stamp.json) | x1_lens.py |
| J++ 8 experts, raw text | runs/r2_9b/A/A_full/jpp_A_full.pt -> ref__jpp_experts_raw96.pt | 8 experts from the same 96 prompts, expert weights fitted on the 75 FIT items (jpp_A_full_stamp.json) | x1_lens.py |
| A-lens 98k alone | .hf27/w9/maps/E_9b_spec_lin_ce_98k.pt (both ALENS_E and ALENS_E2) | linear CE map, 98k passage set (runs/w9/data_card.md) | w9_alens.py, ALENS_BASE=none |
| AJ++ 8 experts alone (stored A5) | runs/w3/9b/lens/unsA5_n128.pt (W3_JU only) | 128 unstated-word prompts, 8 experts, weights fitted on the 75 FIT items (unsA5_n128_jpp_stamp.json) | w3_f.py, W3_MODE=alone |
| AJ++ single alone (stored K1) | runs/w3/9b/lens/unsK1_n128.pt (W3_JU only) | 128 prompts, 3,714 positions, single matrix (unsK1_n128.json) | w3_f.py, W3_MODE=alone |
| AJ++ 8 experts / single, x1 re-fit | .hf27/x1/9b/j/check/lenses/jpp_{experts,single}__asked__n128.pt | the new x1 code on the same 128 passages | x1_lens.py |

The w3 / w9 candidates unit-normalise their output (rank-neutral up to the final norm's epsilon); x1_lens.py does not.

MD
cat $T >> runs/x1/reference_rows.md
