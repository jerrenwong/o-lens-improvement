#!/bin/bash
# x1: score one INTERFACE lens file on the 9B/2B held-out split (dev + test, never fit) under f4 and f1.
#   bash scripts/x1/x1_score.sh <tag 9b|2b> <lens file | identity> <run stem>  -> auto/runs/<stem>_f4_heldout, <stem>_f1_heldout
# env X1_PY    : python. Default (hub CPU) /usr/bin/python3.12 via scripts/x1/x1_cpu_eval.py (9B only).
#                On a pod: X1_PY=/root/jpp_lens/.venv/bin/python X1_EVAL=auto/evaluate.py
# env X1_EVAL  : scorer script (default scripts/x1/x1_cpu_eval.py when X1_PY is unset, else auto/evaluate.py)
# env X1_GPU_ONLY=<index>: only that GPU is considered (coordinator, 10 Dec: GPU 0 only).
# env X1_FORCE=1: rerun even if summary.json exists (x1_score_all.py uses it for re-written lens files).
# env X1_GPU_GUARD=1 (pod): before each run pick the GPU with most free memory, wait for >= X1_MIN_FREE MiB (default 25000).
# env X1_CONST : passed to auto/candidates/x1_lens.py. X1_FILTERS (default "f4 f1"). Existing runs are skipped.
set -uo pipefail
R=/workspace/o-lens-improvement; cd $R
TAG=$1; LENS=$2; STEM=$3
case $TAG in 9b) MODEL=Qwen/Qwen3.5-9B;; 2b) MODEL=Qwen/Qwen3.5-2B;; *) echo "tag 9b|2b"; exit 2;; esac
if [ -z "${X1_PY:-}" ]; then
  X1_PY=/usr/bin/python3.12; X1_EVAL=${X1_EVAL:-scripts/x1/x1_cpu_eval.py}
  export PYTHONPATH=$R/.hf27/cpuenv:$R/src:$R/.hf27/cpu_jpp_lens/src PYTHONNOUSERSITE=1 OMP_NUM_THREADS=${OMP_NUM_THREADS:-4}
else
  X1_EVAL=${X1_EVAL:-auto/evaluate.py}; export PYTHONPATH=$R/src
fi
export HF_HUB_OFFLINE=1 X1_LENS=$LENS
mkdir -p runs/x1/evlogs
rc=0
for F in ${X1_FILTERS:-f4 f1}; do
  N=${STEM}_${F}_heldout
  [ -f auto/runs/$N/summary.json ] && [ "${X1_FORCE:-0}" != 1 ] && { echo "skip $N"; continue; }
  if [ "${X1_GPU_GUARD:-0}" = 1 ]; then  # pod: wait (30 s polls, up to 20 min) for a GPU with >= X1_MIN_FREE MiB free
    g=""; for i in $(seq 40); do
      read -r gi gf < <(nvidia-smi --query-gpu=index,memory.free --format=csv,noheader,nounits | tr -d ',' \
                        | awk -v o="${X1_GPU_ONLY:-}" 'o=="" || $1==o' | sort -k2 -n -r | head -1)
      [ "$gf" -ge "${X1_MIN_FREE:-25000}" ] && { g=$gi; break; }; sleep 30; done
    [ -z "$g" ] && { echo "FAILED $N (no GPU with ${X1_MIN_FREE:-25000} MiB free for 20 min)"; rc=1; continue; }
    export CUDA_VISIBLE_DEVICES=$g
  fi
  t0=$(date +%s)
  $X1_PY $X1_EVAL --lens ${X1_CAND:-auto/candidates/x1_lens.py} --model $MODEL --split heldout --orchestrator --lite \
    --filter $F --name $N > runs/x1/evlogs/$N.log 2>&1 || { echo "FAILED $N (runs/x1/evlogs/$N.log)"; rc=1; continue; }
  echo "$N $(( $(date +%s) - t0 ))s gpu=${CUDA_VISIBLE_DEVICES:-} $(grep -E '^heldout_pass10:|^heldout_pass1:' runs/x1/evlogs/$N.log | tr -s ' ' | tr '\n' ' ')"
done
exit $rc
