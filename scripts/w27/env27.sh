# source on the pod: 27B env for our python on GPU 1 (model snapshot copied to /dev/shm)
export CUDA_VISIBLE_DEVICES=1 HF_HOME=/dev/shm/hf27 HF_HUB_CACHE=/dev/shm/hf27/hub HF_HUB_OFFLINE=1
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
JPY=/root/jpp_lens/.venv/bin/python
cd /workspace/o-lens-improvement
