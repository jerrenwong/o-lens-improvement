#!/bin/bash
# launcher for wong-olens9 GPU 0 that runs a LOCAL copy of the code (/root/olens_code); data stays under /workspace.
# usage: T6_SET=.. T6_HALF=.. bash launch_c.sh <name> scripts/<script.py> [args]; refresh the copy with sync_code.sh
name=$1; shift
export HF_HOME=/dev/shm/hf HF_HUB_OFFLINE=1 OLENS_CODE=/root/olens_code PYTHONPATH=/root/olens_code/src CUDA_VISIBLE_DEVICES=0 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
cd /root/olens_code; rm -f /root/jobs/t6$name.exit
/root/jpp_lens/.venv/bin/python "$@" > /root/jobs/t6$name.log 2>&1
echo $? > /root/jobs/t6$name.exit
