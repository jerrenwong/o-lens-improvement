PY=/root/o9venv/bin/python; J=/workspace/.fleet/jobs/wong-olens10; export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True CUDA_VISIBLE_DEVICES=2
$PY nextlen.py && $PY train.py NEXTLEN 0 > $J/tr_NEXTLEN_s0.log 2>&1 && $PY gen.py NEXTLEN_s0 NEXTLEN_s0 > $J/gen_NEXTLEN_s0.log 2>&1
