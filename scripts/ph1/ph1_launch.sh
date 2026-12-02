#!/bin/bash
# Experiment 3 (position-specific A-lens, Qwen3.5-9B, one H100), end to end ON THE GPU POD. Resumable: every step
# skips finished outputs. Start it from the hub (logs: /workspace/.fleet/jobs/<pod>/ph1.log, exit code ph1.exit):
#   fleet run <pod> ph1 --cd /workspace/o-lens-improvement -- "bash scripts/ph1/ph1_launch.sh"
# Wait: Monitor until /workspace/.fleet/jobs/<pod>/ph1.exit exists. Plan and GPU-time estimate: runs/ph1/PLAN.md.
# Question: the plain "unstated word" question U of the A-lens U / CE 98k (scripts/ask5/ask5_collect.W, 3 wordings).
# The decoy question q8 is out of consideration (user, 2026-12-02): no q8 collection, no q8 reference.
# Estimate (H100; rates from .hf27/w9/9b_new/timing.json: full-passage U prompts, 3 x 69.5k in 747 s = ~280/s):
# setup + model download ~15 min; selftest 2 min; collect 50k passages x 5 slots ~40 min (X ~2 min; U answers for
# 4 x 50k truncations x 3 wordings = 600k prompts, ~36 min at 280/s, truncated prompts are shorter; the full-passage
# slot is reused from the stored U states .hf27/ask5/Y_9b_w{k}.pt + .hf27/w9/9b_new/Ys_w{k}.pt); targets ~5 min;
# fits 2 x 7 layers ~30 min; position stats ~5 min; 4 qual dumps (dev f4 + probes v1 + v2) ~40 min.
# Total ~2.3 h. Cheaper first look: PH1_N=20000 (collection ~17 min, total ~1.5 h).
set -euo pipefail
R=/workspace/o-lens-improvement; cd $R
M=Qwen/Qwen3.5-9B
[ -x /root/jpp_lens/.venv/bin/python ] || bash scripts/setup_pod.sh
PY=/root/jpp_lens/.venv/bin/python
export PYTHONPATH=$R/src PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
step() { echo "=== $(date +%T) $*"; }
step selftest;  $PY scripts/ph1/ph1_selftest.py $M
step collect;   $PY scripts/ph1/ph1_collect.py $M --start 0 --end ${PH1_N:-50000} --chunk 10000 --K 4 --prefix_cache \
                  --reuse_full '.hf27/ask5/Y_9b_w{k}.pt,.hf27/w9/9b_new/Ys_w{k}.pt'
step targets;   [ -f .hf27/ph1/9b/targets_c.pt ] || $PY scripts/ph1/ph1_targets.py $M
step fit_c;     [ -f .hf27/ph1/maps/9b_ph1c.pt ] || $PY scripts/ph1/ph1_fit.py $M --target c --name ph1c
step fit_u;     [ -f .hf27/ph1/maps/9b_ph1u.pt ] || $PY scripts/ph1/ph1_fit.py $M --target u --name ph1u
step posstats;  $PY scripts/ph1/ph1_eval.py $M --lams 0.5,1 > runs/ph1/pos_stats_9b.md
MP=$R/.hf27/ph1/maps
step qual   # dev f4 + probes v1 (runs/qual/9b/<slug>.json) and v2 (runs/qual/9b_v2/<slug>.json); lam searched on fit
bash scripts/d2/d2_dump.sh 9b auto/candidates/ph1_alens.py "A-lens position-specific ph1c" ALENS_BASE=none PH1_MAP=$MP/9b_ph1c.pt
bash scripts/d2/d2_dump.sh 9b auto/candidates/ph1_alens.py "J++ + A-lens position-specific ph1c" ALENS_BASE=JPP PH1_MAP=$MP/9b_ph1c.pt
bash scripts/d2/d2_dump.sh 9b auto/candidates/ph1_alens.py "A-lens positions uncentred ph1u" ALENS_BASE=none PH1_MAP=$MP/9b_ph1u.pt
bash scripts/d2/d2_dump.sh 9b auto/candidates/ph1_alens.py "J++ + A-lens positions uncentred ph1u" ALENS_BASE=JPP PH1_MAP=$MP/9b_ph1u.pt
step table
python3 scripts/d2/d2_table.py 9b a_lens_position_specific_ph1c jpp_a_lens_position_specific_ph1c \
  a_lens_positions_uncentred_ph1u jpp_a_lens_positions_uncentred_ph1u a_lens_u_ce_98k \
  jpp_a_lens_u_ce_98k jpp > runs/ph1/table_9b.md   # refs = d2_table default (J++ + A-lens U, A-lens U)
cat runs/ph1/table_9b.md
step done
