PY=/root/o9venv/bin/python; J=/workspace/.fleet/jobs/wong-olens10; export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True CUDA_VISIBLE_DEVICES=0
until grep -qE "GEN DONE|Error" $J/gen_ASKED_s1.log; do sleep 3; done; sleep 10
$PY train.py NEXTLEN 1 > $J/tr_NEXTLEN_s1.log 2>&1 && $PY gen.py NEXTLEN_s1 NEXTLEN_s1 > $J/gen_NEXTLEN_s1.log 2>&1
