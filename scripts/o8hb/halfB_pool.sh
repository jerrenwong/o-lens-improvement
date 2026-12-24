# half B: O-lens pool (24 activations per call), then the text-only gate (20 half-A prompts pairs) + half B text, then AR scores
source /workspace/o-lens-improvement/scripts/o8hb/env.sh
until [ "$(cat /root/jobs/hbbase.exit 2>/dev/null)" = 0 ] && [ -f /root/jobs/v2verify.exit ]; do sleep 2; done
L=/root/jobs/hbpool; H=$D/halfB; P=$R/probes/twohop_pairs_v1_27b.json
$PY $S/o8/o8_pool.py $H/cells.json $H/pool.jsonl 0 1 24 > $L.log 2>&1; echo $? > $L.exit
[ "$(cat $L.exit)" = 0 ] || exit 1
$PY $S/o8hb/hb_text.py $P A $D/gate_text.jsonl 3 384 20 > /root/jobs/hbtextgate.log 2>&1; echo $? > /root/jobs/hbtextgate.exit
$PY $S/o8hb/hb_text.py $P B $H/text.jsonl 3 384 > /root/jobs/hbtext.log 2>&1; echo $? > /root/jobs/hbtext.exit
$PY $S/o8hb/hb_arscore.py $H/acts.pt $H/pool_scored.jsonl $H/pool.jsonl 5004 > /root/jobs/hbar.log 2>&1; echo $? > /root/jobs/hbar.exit
