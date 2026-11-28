#!/bin/bash
# DRY judge (no key, no call) of the w27 arms on the 10 non-zero families, 5 layers. OUT under runs/wsb/dry/<arm>_L5_10f
cd /workspace/o-lens-improvement
F=arithmetic_intermediates,association_hard,introspection,model_multihop,model_specific_directed_modulation,moral_rationale,multi_concept_directed_modulation,nyt_connections,poetry,wrong_intermediate
for A in "$@"; do
  O=$PWD/runs/wsb/dry/${A}_L5_10f; rm -rf "$O"
  env -u OPENROUTER_API_KEY LENS=$A LAYERS=24,32,40,48,56 FAMILIES=$F DRY=1 OUT=$O bash scripts/wsb/judge.sh > $O.stdout 2>&1; rc=$?
  n=$(ls $O/*/results.json 2>/dev/null | wc -l)
  bad=$(python3 -c "
import json,glob
b=[]
for f in glob.glob('$O/*/results.json'):
    c=json.load(open(f))['config']
    if c.get('reads_checked')!='sidecar' or c.get('sampling')!='tokens10' or list(c.get('layers_judged') or [])!=[24,32,40,48,56] or not c.get('dry_run'): b.append(f.split('/')[-2])
print(b)")
  echo "== $A rc=$rc results.json=$n bad=$bad"
  grep -iE "Traceback|exit 2|lacks|missing readouts" $O.stdout | head -3
done
