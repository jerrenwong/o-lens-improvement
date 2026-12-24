source /workspace/o-lens-improvement/scripts/o8hb/env.sh
$PY $S/o8hb/hb_base.py $R/probes/twohop_pairs_v1_27b.json B $D/halfB > /root/jobs/hbbase.log 2>&1; echo $? > /root/jobs/hbbase.exit
