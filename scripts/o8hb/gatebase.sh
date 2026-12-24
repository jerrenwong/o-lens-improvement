source /workspace/o-lens-improvement/scripts/o8hb/env.sh; set -e
$PY $S/o8hb/hb_base.py $R/probes/twohop_pairs_v1_27b.json A $D/baseA
$PY $S/o8hb/hb_text.py $R/probes/twohop_pairs_v1_27b.json A $D/gate_text.jsonl 3 384 20
