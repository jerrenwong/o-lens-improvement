#!/bin/bash
# t6 launcher (on wong-olens8): bash scripts/t6/launch.sh <name> <script.py> [args]
# Started by: ssh wong-olens8 'tmux new-session -d -s t6<name> "bash .../launch.sh <name> ..."'
R=/workspace/o-lens-improvement; cd $R
name=$1; shift
J=/workspace/.fleet/jobs/wong-olens8
export HF_HUB_OFFLINE=1 PYTHONPATH=$R/src CUDA_VISIBLE_DEVICES=2 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
/root/jpp_lens/.venv/bin/python "$@" > $J/t6$name.log 2>&1
echo $? > $J/t6$name.exit
