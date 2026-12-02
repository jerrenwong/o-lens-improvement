#!/bin/bash
# Experiment 3 on Qwen3.6-27B for WorkspaceBench. WRITTEN, NOT RUN (2026-12-02); run only after the 9B result says the
# position-specific A-lens is worth it. ON THE GPU POD with the 27B snapshot and the wsb env (scripts/wsb/env.sh,
# GPU 1 as scripts/w27/ro.sh). Start from the hub:
#   fleet run <pod> ph1_27b --cd /workspace/o-lens-improvement -- "bash scripts/ph1/ph1_wsb27.sh"
# 1 fit (no new collection): existing w27 chat data -> ph1 layout (mid0, mid1, full; 20k passages; answers = the plain
#   U question, 3 wordings: chat/YM_w{k} at the mids, ask5/Y_27b_w{k} + w27/ynew/Y_w{k} for the full passage; the
#   decoy question q8 is not used, user 2026-12-02), centred and
#   uncentred targets, ridge + CE maps at layers 24..56 step 8  (~20 min: 60k rows, 5 layers)
# 2 WSB readouts with the existing runner (scripts/w27/w27_make_readouts.py --lens custom via scripts/w27/ro.sh,
#   candidate auto/candidates/w27_alens.py, which reads any w9-format map): .hf27/wsb/readouts/<arm>/
#      jpp_ph1c        unit(J++ h) + 0.5 * unit(ph1c(h))         one activation, no prompt-level centring
#      jpp_ph1u        same with the uncentred-target map         (control: positions data without centring)
#      jpp_ph1c_rc     jpp_ph1c plus read-time centring (--center) (does read-time centring still add anything?)
#   Reference arms already exist (.hf27/wsb/readouts/jpp, jpp_A1, jpp_A4 = A1 + read-time centring).
#   Judging / tables: as the A4 arm (scripts/wsb/judge.sh, scripts/w27/w27_proxies.py); not part of this script.
set -euo pipefail
R=/workspace/o-lens-improvement; cd $R
M=Qwen/Qwen3.6-27B
source scripts/w27/env27.sh   # 27B HF cache env, JPY
export PYTHONPATH=$R/src
[ -f .hf27/ph1/27b/c000000/meta.json ] || $JPY scripts/ph1/ph1_from_w27.py
[ -f .hf27/ph1/27b/targets_c.pt ] || $JPY scripts/ph1/ph1_targets.py $M --min_slots 3
[ -f .hf27/ph1/maps/27b_ph1c.pt ] || $JPY scripts/ph1/ph1_fit.py $M --target c --name ph1c
[ -f .hf27/ph1/maps/27b_ph1u.pt ] || $JPY scripts/ph1/ph1_fit.py $M --target u --name ph1u
F=arithmetic_intermediates,association_hard,introspection,model_multihop,model_specific_directed_modulation,moral_rationale,multi_concept_directed_modulation,nyt_connections,poetry,wrong_intermediate
W27_MAP=$R/.hf27/ph1/maps/27b_ph1c.pt W27_MODE=add W27_LAM=0.5 bash scripts/w27/ro.sh jpp_ph1c $F
W27_MAP=$R/.hf27/ph1/maps/27b_ph1u.pt W27_MODE=add W27_LAM=0.5 bash scripts/w27/ro.sh jpp_ph1u $F
W27_MAP=$R/.hf27/ph1/maps/27b_ph1c.pt W27_MODE=add W27_LAM=0.5 bash scripts/w27/ro.sh jpp_ph1c_rc $F --center
echo "=== $(date +%T) ph1 27B readouts done"
