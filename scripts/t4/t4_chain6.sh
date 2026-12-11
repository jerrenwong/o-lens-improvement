#!/bin/bash
# t4 chain 6: after chain 5, the lambda = 1 fit (first-written prox rule) as an extra row
cd /workspace/o-lens-improvement
export PYTHONPATH=/workspace/o-lens-improvement/src HF_HUB_OFFLINE=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True CUDA_VISIBLE_DEVICES=1
J=/workspace/.fleet/jobs/wong-olens8
until [ -f $J/t4chain5.exit ]; do sleep 30; done
/root/jpp_lens/.venv/bin/python scripts/t4/t4_fitm.py Qwen/Qwen3.5-9B --root /dev/shm/olens/x1 --lens-dir /dev/shm/olens/t4/lenses --target next_same --n all --cfg jpp:1:none:1
cat /dev/shm/olens/t4/lenses/t4__next_same__nall__jppprox1__none__T1.pt > .hf27/t4/lenses/9b/t4__next_same__nall__jppprox1__none__T1.pt
CUDA_VISIBLE_DEVICES=1 PYTHONPATH=$PWD/src HF_HUB_OFFLINE=1 /root/jpp_lens/.venv/bin/python scripts/x1/x1_score_batch.py --tag 9b --filters f4,f1 --prefix t4_9b_ --lens /dev/shm/olens/t4/lenses/t4__next_same__nall__jppprox1__none__T1.pt
