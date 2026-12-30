PY=/root/o9venv/bin/python; J=/workspace/.fleet/jobs/wong-olens10; export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True CUDA_VISIBLE_DEVICES=0
$PY train.py QUOTED 1 > $J/tr_QUOTED_s1.log 2>&1 && $PY gen.py QUOTED_s1 QUOTED_s1 > $J/gen_QUOTED_s1.log 2>&1
