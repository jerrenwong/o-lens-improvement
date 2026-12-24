#!/bin/bash
# t6 launcher on wong-olens9, GPU 0: T6_SET=.. T6_HALF=.. bash scripts/t6/launch_b.sh <name> <script.py> [args]; log + exit under /root/jobs
R=/workspace/o-lens-improvement; cd $R
name=$1; shift
export HF_HOME=/dev/shm/hf HF_HUB_OFFLINE=1 PYTHONPATH=$R/src CUDA_VISIBLE_DEVICES=0 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
rm -f /root/jobs/t6$name.exit
/root/jpp_lens/.venv/bin/python "$@" > /root/jobs/t6$name.log 2>&1
echo $? > /root/jobs/t6$name.exit
