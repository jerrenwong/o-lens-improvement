#!/bin/bash
# lc1: learning curve of the U CE A-lens map on Qwen3.5-9B (ON THE GPU POD, one H100). Resumable: re-run the same
# command after a crash; finished fits / dumps are skipped.
#   fleet run wong-olens7 lc1 --cd /workspace/o-lens-improvement -- "bash scripts/lc1/lc1_launch.sh"
# Steps
#   0. env /root/jpp_lens/.venv (built by scripts/setup_pod.sh if missing)
#   1. fits: scripts/lc1/lc1_fit.py, nested train subsets 3k,10k,30k,60k,all of the w9 98k train rows, same val rows,
#      w9 recipe (ridge init, Adam, early stop on val KL) -> .hf27/lc1/maps/E_9b_spec_lin_ce_<size>.pt
#   2. gate: the 'all' fit must reproduce the w9 98k fit's val KL per layer (|diff| <= LC1_TOL, default 0.01) or the
#      script stops before the evals (LC1_FORCE=1 overrides)
#   3. per size x {A-lens alone, J++ + A-lens}: scripts/qual/dump.sh (dev f4 + lam search on the fit split + probes v1),
#      then the v2 probe dump (= scripts/d2/d2_dump.sh, with full logs in runs/lc1/logs/<slug>_v{1,2}.log).
#      Candidate auto/candidates/w9_alens.py with ALENS_E = ALENS_E2 = the size's map (= the "A-lens U CE 98k" refs).
#      NO test split.
#   4. runs/lc1/table.md + runs/lc1/curve.json (scripts/lc1/lc1_table.py)
# Env: LC1_PAR (parallel dumps, default 2), LC1_MINFREE (MiB free on GPU 0 before each GPU step, default 30000),
#      LC1_TOL, LC1_FORCE, LC1_DRY=1 (print the plan, run nothing).
set -uo pipefail
R=/workspace/o-lens-improvement; cd $R
PY=/root/jpp_lens/.venv/bin/python
export HF_HUB_OFFLINE=1 PYTHONPATH=$R/src PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
LOG=$R/runs/lc1/logs; mkdir -p $LOG $R/.hf27/lc1/maps $R/runs/lc1/fits $R/runs/qual/9b_v2
SIZES=3000,10000,30000,60000,all
LABS="all 3k 10k 30k 60k"
DRY=${LC1_DRY:-0}
run() { if [ "$DRY" = 1 ]; then echo "  [dry] $*"; else eval "$@"; fi; }
waitgpu() { [ "$DRY" = 1 ] && return 0
  until [ "$(nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits -i 0)" -ge "${LC1_MINFREE:-30000}" ]; do
    sleep 60; done; }
echo "=== $(date +%T) lc1 start (dry=$DRY)"

# 0. env
if [ "$DRY" != 1 ] && [ ! -x $PY ]; then echo "=== building env"; bash scripts/setup_pod.sh || exit 1; fi

# 1. fits (skips sizes already saved)
waitgpu
echo "=== $(date +%T) fits"
run "$PY scripts/lc1/lc1_fit.py Qwen/Qwen3.5-9B --sizes $SIZES >> $LOG/fit.log 2>&1" || { echo "fit FAILED (see $LOG/fit.log)"; exit 1; }

# 2. reproduction gate
if [ "$DRY" != 1 ]; then
  $PY - <<EOF
import json, sys
a = json.load(open("$R/runs/lc1/fits/E_9b_spec_lin_ce_all.json"))
r = json.load(open("$R/runs/w9/fits/E_9b_spec_lin_ce_98k.json"))["layers"]
d = {l: a["layers"][l]["val"] - r[l]["val"] for l in r}
print("repro: n_train", a["n_train"], "(w9 97991); val KL diff per layer", {l: round(v, 5) for l, v in d.items()})
sys.exit(0 if max(abs(v) for v in d.values()) <= float("${LC1_TOL:-0.01}") else 3)
EOF
  rc=$?
  if [ $rc != 0 ] && [ "${LC1_FORCE:-0}" != 1 ]; then echo "REPRO FAILED: 'all' does not reproduce the w9 98k fit; stopping (LC1_FORCE=1 to go on)"; exit 3; fi
else
  echo "  [dry] repro gate: runs/lc1/fits/E_9b_spec_lin_ce_all.json vs runs/w9/fits/E_9b_spec_lin_ce_98k.json"
fi
run "$PY scripts/lc1/lc1_table.py > /dev/null 2>&1" || true

# 3. dumps (one job = one lens: v1 then v2; jobs run LC1_PAR at a time)
slugof() { python3 -c 'import sys,re;s=sys.argv[1].replace("++","pp").replace("+","_").lower();print(re.sub(r"[^a-z0-9]+","_",s).strip("_"))' "$1"; }
dump1() {  # <lab> <none|JPP>
  lab=$1; row=$2; M=$R/.hf27/lc1/maps/E_9b_spec_lin_ce_$lab.pt
  [ $row = JPP ] && name="J++ + A-lens U CE lc1 $lab" || name="A-lens U CE lc1 $lab"
  slug=$(slugof "$name")
  vars="ALENS_BASE=$row ALENS_E=$M ALENS_E2=$M"
  if [ ! -f runs/qual/9b/$slug.json ]; then
    waitgpu; echo "=== $(date +%T) v1 $name"
    run "bash scripts/qual/dump.sh 9b auto/candidates/w9_alens.py '$name' $vars < /dev/null > $LOG/${slug}_v1.log 2>&1" \
      || echo "FAILED v1 $name" | tee -a $LOG/errors
  fi
  if [ ! -f runs/qual/9b_v2/$slug.json ]; then
    waitgpu; echo "=== $(date +%T) v2 $name"
    run "QUAL_PROBES=probes/probes_v2.json QUAL_SETS=probes QUAL_OUTDIR=runs/qual/9b_v2 bash scripts/qual/dump.sh 9b auto/candidates/w9_alens.py '$name' $vars < /dev/null > $LOG/${slug}_v2.log 2>&1" \
      || echo "FAILED v2 $name" | tee -a $LOG/errors
  fi
  echo "=== $(date +%T) done $name"
}
export -f dump1 slugof run waitgpu; export R LOG DRY
for lab in $LABS; do for row in JPP none; do echo "$lab $row"; done; done | \
  xargs -P ${LC1_PAR:-2} -L 1 bash -c 'dump1 "$@"' _

# 4. table
echo "=== $(date +%T) table"
run "$PY scripts/lc1/lc1_table.py > $LOG/table.log 2>&1 && cat runs/lc1/table.md"
echo "=== $(date +%T) lc1 done"
