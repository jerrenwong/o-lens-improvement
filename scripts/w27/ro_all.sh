#!/bin/bash
# usage (pod): bash ro_all.sh A1|A2|A3|A4 [map path]  -> readouts .hf27/wsb/readouts/jpp_<arm> for the 10 non-zero families
R=/workspace/o-lens-improvement
F=arithmetic_intermediates,association_hard,introspection,model_multihop,model_specific_directed_modulation,moral_rationale,multi_concept_directed_modulation,nyt_connections,poetry,wrong_intermediate
case $1 in
  A1) W27_MAP=${2:-$R/.hf27/w27/maps/a1.pt} W27_MODE=add bash $R/scripts/w27/ro.sh jpp_A1 $F ;;
  A3) W27_MAP=${2:-$R/.hf27/w27/maps/a3.pt} W27_MODE=add bash $R/scripts/w27/ro.sh jpp_A3 $F ;;
  A2) W27_MAP=$2 W27_MODE=delta bash $R/scripts/w27/ro.sh jpp_A2 $F ;;
  A4) W27_MAP=${2:-$R/.hf27/w27/maps/a1.pt} W27_MODE=add bash $R/scripts/w27/ro.sh jpp_A4 $F --center ;;
esac
