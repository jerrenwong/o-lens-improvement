#!/bin/bash
# on wong-olens9: bash launch.sh <name> [args of st2_run.py]; GPU 0, local code copy as scripts/t6v3/launch_c.sh
name=$1; shift
export HF_HOME=/dev/shm/hf HF_HUB_OFFLINE=1 OLENS_CODE=/root/olens_code PYTHONPATH=/root/olens_code/src CUDA_VISIBLE_DEVICES=0 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
cd /root/olens_code; rm -f /root/jobs/$name.exit
/root/jpp_lens/.venv/bin/python scripts/st2/${ST2:-st2_run.py} "$@" > /root/jobs/$name.log 2>&1
echo $? > /root/jobs/$name.exit
