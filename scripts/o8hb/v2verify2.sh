source /workspace/o-lens-improvement/scripts/o8hb/env.sh; export NOCUDNN=1
$PY $S/o8hb/v2_verify.py --bs 32 > /root/jobs/v2verify.log 2>&1; echo $? > /root/jobs/v2verify.exit
