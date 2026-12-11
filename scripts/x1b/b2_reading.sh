#!/bin/bash
# 2B reading dump (pod): items (2B split rule), model-next, dump batch table256_2b
set -uo pipefail
R=/workspace/o-lens-improvement; cd $R; PY=/root/jpp_lens/.venv/bin/python
export PYTHONPATH=$R/src HF_HUB_OFFLINE=1 CUDA_VISIBLE_DEVICES=$1
$PY scripts/x1b/x1_reading_items_2b.py || exit 2
$PY scripts/x1b/x1_reading_dump_2b.py model-next || exit 3
X1_READ_SHOW=9,15,18,21 $PY scripts/x1b/x1_reading_dump_2b.py dump table256_2b runs/x1/2b/reading/table256_2b_lenses.json --device cuda || exit 4
echo done
