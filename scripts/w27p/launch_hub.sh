#!/bin/bash
# usage (hub wong_main, orchestrator only): first write the key to /dev/shm/.k_<arm>, then
#   bash scripts/w27p/launch_hub.sh jpp_P1      (or jpp_P1u, jpp_P1c, jpp_P1r2, jpp_P1r3)
# The key file is read and deleted at start; judging in the background; log/exit under /workspace/.fleet/jobs/wong_main/.
A=$1; K=/dev/shm/.k_$A; J=/workspace/.fleet/jobs/wong_main
[ -f "$K" ] || { echo "no $K"; exit 2; }
F=arithmetic_intermediates,association_hard,introspection,model_multihop,model_specific_directed_modulation,moral_rationale,multi_concept_directed_modulation,nyt_connections,poetry,wrong_intermediate
rm -f $J/wsb_$A.exit
nohup bash -c "export OPENROUTER_API_KEY=\$(cat $K); rm -f $K; cd /workspace/o-lens-improvement; \
  WSB_HUB=1 LENS=$A FAMILIES=$F LAYERS=24,32,40,48,56 MAX_USD=12 bash scripts/wsb/judge.sh > $J/wsb_$A.log 2>&1; \
  echo \$? > $J/wsb_$A.exit" > /dev/null 2>&1 &
echo "started $A: $J/wsb_$A.log"
