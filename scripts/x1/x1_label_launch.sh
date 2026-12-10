#!/bin/bash
# nextword control for the trained A-lens map (pod, GPU 2). Waits for the collection (tmux x1lblcollect3), then
# noise check, then the fit with the unchanged recipe.
R=/workspace/o-lens-improvement; cd $R
export CUDA_VISIBLE_DEVICES=2 PYTHONPATH=$R/src HF_HUB_OFFLINE=1
PY=/root/jpp_lens/.venv/bin/python
J=/workspace/.fleet/jobs/wong-olens8
until [ -f $J/x1lblcollect3.exit ]; do sleep 20; done
[ "$(cat $J/x1lblcollect3.exit)" = 0 ] || exit 3
$PY scripts/x1/x1_label_check.py || echo "CHECK FAILED (continuing to fit; see json)"
$PY scripts/x1/x1_fit_maps_lbl.py Qwen/Qwen3.5-9B --target asked_nextword --n 16384,all --tokens last4
