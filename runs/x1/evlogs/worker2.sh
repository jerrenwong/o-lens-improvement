cd /workspace/o-lens-improvement
md5sum -c runs/x1/evlogs/md5_chain2.txt || { echo "md5 mismatch"; exit 3; }
/root/jpp_lens/.venv/bin/python -m py_compile scripts/x1/x1_score_all.py && bash -n scripts/x1/x1_score.sh || exit 4
[ 2 = 2 ] && sleep 60
X1_WORKER=2 X1_PY=/root/jpp_lens/.venv/bin/python bash scripts/x1/x1_score_all.sh > /workspace/.fleet/jobs/wong-olens8/x1score2.log 2>&1
