cd /workspace/o-lens-improvement
md5sum -c runs/x1/evlogs/md5_chain2.txt || { echo "md5 mismatch"; exit 3; }
sleep 90
X1_GPU_ONLY=1 X1_WORKER=7 X1_PY=/root/jpp_lens/.venv/bin/python bash scripts/x1/x1_score_all.sh > /workspace/.fleet/jobs/wong-olens8/x1score7.log 2>&1
