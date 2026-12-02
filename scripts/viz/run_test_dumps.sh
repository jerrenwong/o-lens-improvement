#!/bin/bash
# Test-split display dumps for the lens visualizer, on the CPU hub (no GPU): every lens in scripts/viz/test_lenses.json
# ("lenses" + "checks"), one at a time (memory), via scripts/viz/qual_cpu.py + auto/candidates/qual_dump.py with the
# explicit test opt-in. Display only: each lens is built exactly as for its registered run (lam by its own FIT-split rule).
# Writes runs/qual/9b_test/<slug>.json (dump) and score_<slug>.json (harness pass@k on the test split).
# Usage: bash scripts/viz/run_test_dumps.sh [slug ...]   (default: all; existing dumps are skipped)
set -uo pipefail
R=/workspace/o-lens-improvement; cd $R
export PYTHONPATH=$R/.hf27/cpuenv:$R/src:$R/.hf27/cpu_jpp_lens/src PYTHONNOUSERSITE=1 HF_HUB_OFFLINE=1 OMP_NUM_THREADS=4
OUT=runs/qual/9b_test; mkdir -p $OUT/logs
mapfile -t ROWS < <(python3 - "$@" <<'EOF'
import json, sys, shlex
m = json.load(open("scripts/viz/test_lenses.json"))
want = set(sys.argv[1:])
for l in m["lenses"] + m["checks"]:
    if want and l["slug"] not in want:
        continue
    env = " ".join(f"{k}={shlex.quote(v)}" for k, v in l["env"].items())
    print(f"{l['slug']}\t{l['cand']}\t{l['name']}\t{env}")
EOF
)
for row in "${ROWS[@]}"; do
  IFS=$'\t' read -r slug cand name envs <<< "$row"
  [ -f $OUT/$slug.json ] && [ -f $OUT/score_$slug.json ] && { echo "skip $slug"; continue; }
  echo "run $slug ($(date +%H:%M:%S))"
  # QUAL_NAME = slug: the dump file is <slug>.json; the display name comes from test_lenses.json
  env $envs QUAL_LENS=$cand QUAL_NAME=$slug QUAL_SETS=bench-test QUAL_ALLOW_TEST=1 QUAL_OUTDIR=$OUT \
    QUAL_NOTE="test split, display only (scripts/viz/run_test_dumps.sh, CPU)" \
    /usr/bin/python3.12 scripts/viz/qual_cpu.py --lens auto/candidates/qual_dump.py --model Qwen/Qwen3.5-9B \
      --filter f4 --score-split test --score-out $OUT/score_$slug.json > $OUT/logs/$slug.log 2>&1 \
    || { echo "FAILED $slug (see $OUT/logs/$slug.log)"; continue; }
  grep -E "chosen lam|\[qual_cpu\] test" $OUT/logs/$slug.log
done
