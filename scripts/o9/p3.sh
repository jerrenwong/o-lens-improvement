PY=/root/o9venv/bin/python; J=/workspace/.fleet/jobs/wong-olens10; export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
CUDA_VISIBLE_DEVICES=1 $PY gen.py P3 p3 > $J/gen_P3.log 2>&1 &
CUDA_VISIBLE_DEVICES=2 $PY gen.py P3long p3 --released > $J/gen_P3long.log 2>&1 &
CUDA_VISIBLE_DEVICES=3 $PY sanity.py lens_rl_step600 > $J/sanity.log 2>&1; CUDA_VISIBLE_DEVICES=3 $PY sanity.py p3_bullets_rl_step150 > $J/sanity_p3.log 2>&1
wait
