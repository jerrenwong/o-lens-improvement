PY=/root/o9venv/bin/python; J=/workspace/.fleet/jobs/wong-olens10; export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
wfor() { until grep -qE "$2" $J/$1.log 2>/dev/null; do sleep 3; done; sleep 8; }
( CUDA_VISIBLE_DEVICES=3 $PY wsb_gen.py o9_released rl600 128 24 > $J/wsb_released.log 2>&1 ) &
( wfor gen_P3long "GEN DONE|Error"; CUDA_VISIBLE_DEVICES=2 $PY wsb_gen.py o9_quoted QUOTED_s0 48 0 > $J/wsb_quoted.log 2>&1; CUDA_VISIBLE_DEVICES=2 $PY wsb_gen.py o9_asked ASKED_s0 48 0 > $J/wsb_asked.log 2>&1 ) &
( wfor gen_P3 "GEN DONE|Error"; CUDA_VISIBLE_DEVICES=1 $PY wsb_gen.py o9_p3 p3 128 24 > $J/wsb_p3.log 2>&1 ) &
wait
