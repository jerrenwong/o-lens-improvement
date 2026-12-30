# one queue per GPU; each starts when the check on that GPU has ended
PY=/root/o9venv/bin/python; J=/workspace/.fleet/jobs/wong-olens10; export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
wfor() { until grep -qE "$2" $J/$1.log; do sleep 3; done; sleep 8; }
tr() { CUDA_VISIBLE_DEVICES=$1 $PY train.py $2 $3 > $J/tr_$2_s$3.log 2>&1 && CUDA_VISIBLE_DEVICES=$1 $PY gen.py $2_s$3 $2_s$3 > $J/gen_$2_s$3.log 2>&1; }
( wfor overfit "TRAIN DONE|Error"; tr 0 ASKED 0; tr 0 ASKED 1 ) &
( wfor overfit2 "TRAIN DONE|Error"; tr 3 NEXT 0; tr 3 NEXT 1 ) &
( wfor extra "COLLECT DONE|Error"; tr 2 SHUFFLED 0 ) &
( wfor gate "GEN DONE|Error"; CUDA_VISIBLE_DEVICES=1 $PY gen.py inverter inverter > $J/gen_inverter.log 2>&1; tr 1 QUOTED 0 ) &
wait
