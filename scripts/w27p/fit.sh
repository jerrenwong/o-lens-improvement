#!/bin/bash
# w27p (pod wong-olens7, 1 GPU = 0): ph1 position-specific A-lens on Qwen3.6-27B from the stored w27 chat data.
# data .hf27/w27p/ph1/, maps .hf27/w27p/maps/27b_ph1{c,u}.pt (= ph1c27 / ph1u27), fits + position stats runs/w27p/.
set -euo pipefail
R=/workspace/o-lens-improvement; cd $R
export CUDA_VISIBLE_DEVICES=0 HF_HOME=/root/hf27 HF_HUB_CACHE=/root/hf27/hub HF_HUB_OFFLINE=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
export PYTHONPATH=$R/src PH1_MAPS=.hf27/w27p/maps PH1_RUNS=runs/w27p
JPY=/root/jpp_lens/.venv/bin/python
M=Qwen/Qwen3.6-27B; D=.hf27/w27p/ph1
[ -f $D/c000000/meta.json ] || $JPY scripts/ph1/ph1_from_w27.py --out $R/$D
[ -f $D/targets_c.pt ] || $JPY scripts/ph1/ph1_targets.py $M --dir $D --min_slots 3
[ -f .hf27/w27p/maps/27b_ph1c.pt ] || $JPY scripts/ph1/ph1_fit.py $M --dir $D --target c --name ph1c
[ -f .hf27/w27p/maps/27b_ph1u.pt ] || $JPY scripts/ph1/ph1_fit.py $M --dir $D --target u --name ph1u
$JPY scripts/ph1/ph1_eval.py $M --dir $D --maps A1=.hf27/w27/maps/a1.pt --lams 0.5
echo "=== w27p fit done"
