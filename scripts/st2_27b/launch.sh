#!/bin/bash
# on wong-olens9: bash launch.sh <name> <script> [args]; GPU 0, own local code copy /root/olens_code27
name=$1; s=$2; shift 2
export HF_HOME=/dev/shm/hf HF_HUB_OFFLINE=1 OLENS_CODE=/root/olens_code27 PYTHONPATH=/root/olens_code27/src CUDA_VISIBLE_DEVICES=0 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
cd /root/olens_code27; rm -f /root/jobs/$name.exit
/root/jpp_lens/.venv/bin/python scripts/st2_27b/$s "$@" > /root/jobs/$name.log 2>&1
echo $? > /root/jobs/$name.exit
