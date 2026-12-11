#!/bin/bash
# FAST PATH (pod RAM disk) of scripts/x1/x1_score.sh: same arguments, same outputs (auto/runs/<stem>_<filter>_heldout).
#   bash scripts/x1/x1_score_ram.sh <tag 9b|2b> <lens file | identity | -> <run stem>
# Differences: scorer = auto/evaluate_ram.py with OLENS_STATIC=/dev/shm/olens/static (bench + baseline lenses from RAM),
# OLENS_SKIP_BASE=1 (J / JPP loaded only if the candidate touches them), OLENS_RUNS=/dev/shm/olens/runs (results written
# to RAM, then copied to auto/runs/<name>/ on /workspace); the lens file is copied once to /dev/shm/olens/lenscache/ and
# deleted afterwards. Same env options as x1_score.sh: X1_PY (default the pod venv), X1_CAND, X1_CONST, X1_FILTERS,
# X1_FORCE, X1_GPU_GUARD / X1_GPU_ONLY / X1_MIN_FREE. Set OLENS_SKIP_BASE=0 for candidates that use ctx.J / ctx.JPP
# in ways other than indexing (e.g. {**ctx.JPP}).
set -uo pipefail
R=/workspace/o-lens-improvement; cd $R
TAG=$1; LENS=$2; STEM=$3
case $TAG in 9b) MODEL=Qwen/Qwen3.5-9B;; 2b) MODEL=Qwen/Qwen3.5-2B;; *) echo "tag 9b|2b"; exit 2;; esac
X1_PY=${X1_PY:-/root/jpp_lens/.venv/bin/python}
export PYTHONPATH=$R/src HF_HUB_OFFLINE=1
export OLENS_STATIC=${OLENS_STATIC:-/dev/shm/olens/static} OLENS_SKIP_BASE=${OLENS_SKIP_BASE:-1} OLENS_RUNS=${OLENS_RUNS:-/dev/shm/olens/runs}
mkdir -p runs/x1/evlogs $OLENS_RUNS /dev/shm/olens/lenscache
CACHED=""
if [ -f "$LENS" ]; then
  CACHED=/dev/shm/olens/lenscache/${STEM}.$$.pt
  cp "$LENS" "$CACHED" || { echo "FAILED $STEM (cannot copy $LENS)"; exit 1; }
  export X1_LENS=$CACHED
else
  export X1_LENS=$LENS
fi
rc=0
for F in ${X1_FILTERS:-f4 f1}; do
  N=${STEM}_${F}_heldout
  [ -f auto/runs/$N/summary.json ] && [ "${X1_FORCE:-0}" != 1 ] && { echo "skip $N"; continue; }
  if [ "${X1_GPU_GUARD:-0}" = 1 ]; then
    g=""; for i in $(seq 40); do
      read -r gi gf < <(nvidia-smi --query-gpu=index,memory.free --format=csv,noheader,nounits | tr -d ',' \
                        | awk -v o="${X1_GPU_ONLY:-}" 'o=="" || $1==o' | sort -k2 -n -r | head -1)
      [ "$gf" -ge "${X1_MIN_FREE:-25000}" ] && { g=$gi; break; }; sleep 30; done
    [ -z "$g" ] && { echo "FAILED $N (no GPU with ${X1_MIN_FREE:-25000} MiB free for 20 min)"; rc=1; continue; }
    export CUDA_VISIBLE_DEVICES=$g
  fi
  t0=$(date +%s)
  rm -rf $OLENS_RUNS/$N
  $X1_PY auto/evaluate_ram.py --lens ${X1_CAND:-auto/candidates/x1_lens.py} --model $MODEL --split heldout --orchestrator --lite \
    --filter $F --name $N > runs/x1/evlogs/$N.log 2>&1 || { echo "FAILED $N (runs/x1/evlogs/$N.log)"; rc=1; continue; }
  mkdir -p auto/runs/$N
  for f in readout_filtered.csv readout_unfiltered.csv summary.json; do  # summary last: it marks the run finished
    cat $OLENS_RUNS/$N/$f > auto/runs/$N/$f || { echo "FAILED $N (copy back)"; rc=1; }
  done
  rm -rf $OLENS_RUNS/$N
  echo "$N $(( $(date +%s) - t0 ))s gpu=${CUDA_VISIBLE_DEVICES:-} ram $(grep -E '^heldout_pass10:|^heldout_pass1:' runs/x1/evlogs/$N.log | tr -s ' ' | tr '\n' ' ')"
done
[ -n "$CACHED" ] && rm -f "$CACHED"
exit $rc
