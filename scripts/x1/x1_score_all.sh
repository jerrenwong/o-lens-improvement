#!/bin/bash
# x1: score every 9B lens that has no run folder yet, one run after another (held-out, f4 + f1, via x1_score.sh).
#   bash scripts/x1/x1_score_all.sh            (hub CPU)   |  X1_PY=/root/jpp_lens/.venv/bin/python CUDA_VISIBLE_DEVICES=1 bash ... (pod)
# Order: missing reference rows, the AJ++ re-fit check lenses, then every *.pt in .hf27/x1/lenses/9b (jpp_* before map__*).
# Stem = x1_9b_<file name without .pt>; a file with constants b is run twice: X1_CONST=1 (stem) and X1_CONST=0 (stem__noconst).
set -uo pipefail
R=/workspace/o-lens-improvement; cd $R
S=scripts/x1/x1_score.sh
if [ -z "${X1_PY:-}" ]; then PYB="env PYTHONPATH=$R/.hf27/cpuenv PYTHONNOUSERSITE=1 /usr/bin/python3.12"; else PYB="$X1_PY"; fi
bash scripts/x1/x1_refrows.sh runs-only
for f in .hf27/x1/9b/j/check/lenses/jpp_*.pt; do
  bash $S 9b $f x1_9b_check_$(basename $f .pt)
done
for f in $(ls .hf27/x1/lenses/9b/jpp_*.pt .hf27/x1/lenses/9b/map__*.pt 2>/dev/null); do
  b=$(basename $f .pt)
  hasb=$($PYB - "$f" <<'PY' 2>/dev/null || echo err
import sys, torch
d = torch.load(sys.argv[1], map_location="cpu", weights_only=False, mmap=True)
print(1 if d.get("b") is not None else 0)
PY
)
  if [ "$hasb" = 1 ]; then
    X1_CONST=1 bash $S 9b $f x1_9b_$b
    X1_CONST=0 bash $S 9b $f x1_9b_${b}__noconst
  else
    X1_CONST= bash $S 9b $f x1_9b_$b
  fi
done
echo "x1_score_all finished $(date -u +%H:%M)"
