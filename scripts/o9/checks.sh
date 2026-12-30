PY=/root/o9venv/bin/python; J=/workspace/.fleet/jobs/wong-olens10
until [ -f $J/pool.exit ]; do sleep 2; done; [ "$(cat $J/pool.exit)" = 0 ] || exit 1
CUDA_VISIBLE_DEVICES=0 $PY train.py ASKED 0 --overfit --steps 60 > $J/overfit.log 2>&1 & a=$!
CUDA_VISIBLE_DEVICES=1 $PY gen.py gate rl600 --released > $J/gate.log 2>&1 & b=$!
CUDA_VISIBLE_DEVICES=2 $PY collect.py extra v3 > $J/extra.log 2>&1 & c=$!
CUDA_VISIBLE_DEVICES=3 $PY train.py NEXT 0 --overfit --steps 60 > $J/overfit2.log 2>&1 & d=$!
r=0; for p in $a $b $c $d; do wait $p || r=1; done; exit $r
