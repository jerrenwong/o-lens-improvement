# after QUOTED's first two families, let ASKED (next in w1.sh) run; then finish QUOTED (finished families are skipped)
PY=/root/o9venv/bin/python; J=/workspace/.fleet/jobs/wong-olens10; O=/workspace/o-lens-improvement/.hf27/wsb/readouts; export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
until [ -f $O/o9_quoted/poetry.jsonl.meta.json ]; do sleep 2; done
kill $(pgrep -f "^$PY wsb_gen.py o9_quoted")
until grep -qE "WSB DONE|Error" $J/wsb_asked.log 2>/dev/null; do sleep 5; done; sleep 8
CUDA_VISIBLE_DEVICES=2 $PY wsb_gen.py o9_quoted QUOTED_s0 48 0 > $J/wsb_quoted2.log 2>&1
