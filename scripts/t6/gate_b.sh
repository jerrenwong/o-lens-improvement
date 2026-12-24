#!/bin/bash
# wait for the env, fetch 9B, then the half-A gate of runs/t6/SPEC_halfB.md (GPU 0)
rm -f /root/jobs/t6*
until [ -e /root/setup.exit ]; do sleep 2; done
[ "$(cat /root/setup.exit)" = 0 ] || { echo "setup failed" > /root/jobs/t6gate_an.exit; exit 1; }
HF_HOME=/dev/shm/hf /root/jpp_lens/.venv/bin/python -c 'from huggingface_hub import snapshot_download as s; print(s("Qwen/Qwen3.5-9B"))' > /root/jobs/t6dl.log 2>&1
echo $? > /root/jobs/t6dl.exit
export T6_HALF=A T6_TAG=gate
for x in readout x; do bash /workspace/o-lens-improvement/scripts/t6/launch_b.sh gate_$x scripts/t6/t6_$x.py; done
bash /workspace/o-lens-improvement/scripts/t6/launch_b.sh gate_an scripts/t6/t6_xanalyze.py
