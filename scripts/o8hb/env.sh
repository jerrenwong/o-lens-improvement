export HF_HOME=/dev/shm/hf HF_HUB_OFFLINE=1 PYTHONPATH=/dev/shm/o8pkgs CUDA_VISIBLE_DEVICES=1
PY=/root/jpp_lens/.venv/bin/python
R=/workspace/o-lens-improvement; D=$R/.hf27/o8hb; S=$R/scripts
mkdir -p $D /root/jobs; cd $R
