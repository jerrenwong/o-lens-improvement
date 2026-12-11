cd /workspace/o-lens-improvement
export PYTHONPATH=$PWD/src HF_HUB_OFFLINE=1 CUDA_VISIBLE_DEVICES=0
L=.hf27/x1/lenses/9b
/root/jpp_lens/.venv/bin/python scripts/x1/x1_score_batch.py --tag 9b --prefix x1b_ --filters f4,f1 --const both --force \
  --lens $L/ref__released_jpp.pt $L/map__asked__nall__ce.pt $L/jpp_experts__next_all__n256.pt
echo batchcheck done
