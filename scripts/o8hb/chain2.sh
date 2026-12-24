source /workspace/o-lens-improvement/scripts/o8hb/env.sh
until [ -f /root/jobs/o27boot.exit ]; do sleep 3; done
$PY $S/o8hb/v2_verify.py --bs 32 > /root/jobs/v2verify.log 2>&1; echo $? > /root/jobs/v2verify.exit
