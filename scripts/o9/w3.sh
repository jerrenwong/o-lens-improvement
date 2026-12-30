# P3 on GPU 0 for the two judged families, then stop (w1.sh runs the remaining families on GPU 1)
PY=/root/o9venv/bin/python; J=/workspace/.fleet/jobs/wong-olens10; O=/workspace/o-lens-improvement/.hf27/wsb/readouts/o9_p3; export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
CUDA_VISIBLE_DEVICES=0 $PY wsb_gen.py o9_p3 p3 128 24 > $J/wsb_p3a.log 2>&1 & P=$!
until [ -f $O/poetry.jsonl.meta.json ] || ! kill -0 $P 2>/dev/null; do sleep 2; done
kill $P; echo stopped
