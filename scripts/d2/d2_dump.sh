#!/bin/bash
# d2: qual dumps of one lens on BOTH probe sets (ON THE POD): v1 (bench-fit, bench-dev, probes v1 -> runs/qual/<tag>/)
# and v2 (probes v2 -> runs/qual/<tag>_v2/). Existing dumps are skipped.
#   bash scripts/d2/d2_dump.sh <9b|2b> <candidate.py> "<lens name>" [VAR=value ...]
cd /workspace/o-lens-improvement
tag=$1; cand=$2; name=$3; shift 3
slug=$(python3 -c 'import sys,re;s=sys.argv[1].replace("++","pp").replace("+","_").lower();print(re.sub(r"[^a-z0-9]+","_",s).strip("_"))' "$name")
if [ ! -f "runs/qual/$tag/$slug.json" ]; then
  echo "=== $(date +%T) v1 $tag | $name | $*"
  bash scripts/qual/dump.sh "$tag" "$cand" "$name" "$@" < /dev/null 2>&1 | grep -v "Loading weights" | tail -12
fi
if [ ! -f "runs/qual/${tag}_v2/$slug.json" ]; then
  echo "=== $(date +%T) v2 $tag | $name"
  mkdir -p runs/qual/${tag}_v2
  QUAL_PROBES=probes/probes_v2.json QUAL_SETS=probes QUAL_OUTDIR=runs/qual/${tag}_v2 \
    bash scripts/qual/dump.sh "$tag" "$cand" "$name" "$@" < /dev/null 2>&1 | grep -v "Loading weights" | tail -4
fi
echo "=== $(date +%T) done $name"
