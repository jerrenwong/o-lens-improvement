#!/bin/bash
# w27p WSB readouts (pod wong-olens7): 10 non-zero families, layers 24..56 step 8, f4, lambda 0.5.
#   jpp_P1   unit(J++ h) + 0.5 unit(ph1c27(h))           single activation, no read-time centring
#   jpp_P1u  same with the uncentred control map ph1u27
#   jpp_P1c  jpp_P1 + read-time centring (--center, as jpp_A4)
set -euo pipefail
R=/workspace/o-lens-improvement
F=arithmetic_intermediates,association_hard,introspection,model_multihop,model_specific_directed_modulation,moral_rationale,multi_concept_directed_modulation,nyt_connections,poetry,wrong_intermediate
W27_MAP=$R/.hf27/w27p/maps/27b_ph1c.pt W27_MODE=add W27_LAM=0.5 bash $R/scripts/w27p/ro.sh jpp_P1 $F
W27_MAP=$R/.hf27/w27p/maps/27b_ph1u.pt W27_MODE=add W27_LAM=0.5 bash $R/scripts/w27p/ro.sh jpp_P1u $F
W27_MAP=$R/.hf27/w27p/maps/27b_ph1c.pt W27_MODE=add W27_LAM=0.5 bash $R/scripts/w27p/ro.sh jpp_P1c $F --center
echo "=== w27p readouts done"
