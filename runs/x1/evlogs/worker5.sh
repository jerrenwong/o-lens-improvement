cd /workspace/o-lens-improvement
md5sum -c runs/x1/evlogs/md5_chain4.txt || { echo "md5 mismatch"; exit 3; }
[ 5 = 2 ] && sleep 90
CUDA_VISIBLE_DEVICES=1 PYTHONPATH=$PWD/src HF_HUB_OFFLINE=1 /root/jpp_lens/.venv/bin/python scripts/x1/x1_score_batch.py --tag 9b --x1-queue --loop > /workspace/.fleet/jobs/wong-olens8/x1score5.log 2>&1
