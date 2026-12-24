#!/bin/bash
# t6 launcher on wong-olens9, GPU 0: T6_SET=.. T6_HALF=.. bash scripts/t6/launch_b.sh <name> <script.py> [args]; log + exit under /root/jobs
R=/workspace/o-lens-improvement; cd $R
name=$1; shift
export HF_HOME=/dev/shm/hf HF_HUB_OFFLINE=1 PYTHONPATH=/root/fastimport:$R/src CUDA_VISIBLE_DEVICES=0 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
# transformers looks for missing optional packages on every forward pass; each look stats the import folders on the network disk. Cache those stats.
mkdir -p /root/fastimport; cat > /root/fastimport/sitecustomize.py <<'P'
import importlib._bootstrap_external as b
_s, _c = b._path_stat, {}
def _stat(p):
    if not str(p).startswith("/workspace"): return _s(p)
    if p not in _c:
        try: _c[p] = _s(p)
        except OSError as e: _c[p] = e
    if isinstance(_c[p], OSError): raise _c[p]
    return _c[p]
b._path_stat = _stat
P
rm -f /root/jobs/t6$name.exit
/root/jpp_lens/.venv/bin/python "$@" > /root/jobs/t6$name.log 2>&1
echo $? > /root/jobs/t6$name.exit
