cd /workspace/o-lens-improvement
md5sum -c runs/x1/evlogs/md5_chain2.txt || { echo "md5 mismatch"; exit 3; }
[ 4 = 4 ] && sleep 60
X1_GPU_ONLY=2 X1_WORKER=4 X1_PY=/root/jpp_lens/.venv/bin/python bash scripts/x1/x1_score_all.sh > /workspace/.fleet/jobs/wong-olens8/x1score4.log 2>&1
