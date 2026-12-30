PY=/root/o9venv/bin/python; J=/workspace/.fleet/jobs/wong-olens10
for g in 0 1 2 3; do CUDA_VISIBLE_DEVICES=$g $PY collect.py pool v3 $g 4 > $J/pool_$g.log 2>&1 & P[$g]=$!; done
for g in 0 1 2 3; do wait ${P[$g]} || exit 1; done
$PY build.py
