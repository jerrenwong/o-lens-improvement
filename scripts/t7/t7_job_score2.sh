#!/bin/bash
# T7 scoring queue (pod), f4 held-out, after the fits job ended. One process at a time; GPU guard 30 GB.
cd /workspace/o-lens-improvement
while [ ! -f /workspace/.fleet/jobs/wong-olens8/t7fits.exit ]; do sleep 60; done
md5sum -c runs/t7/md5_score2.txt || exit 3
export X1_PY=/root/jpp_lens/.venv/bin/python X1_FILTERS=f4 X1_GPU_GUARD=1 X1_MIN_FREE=30000 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
S=scripts/x1/x1_score_ram.sh; mkdir -p /dev/shm/olens/t7; for f in .hf27/t7/lenses/9b/*.pt; do cp -n $f /dev/shm/olens/t7/; done; T=/dev/shm/olens/t7
sc() { local f=$1 st=$2 c=$3; [ -f $f ] || { echo "MISSING $f"; return; }; X1_CONST=$c bash $S 9b $f $st; }
# W2
sc $T/map__asked__nall__const.pt t7_9b_asked_const 1
sc $T/map__asked__nall__ce_shuf.pt t7_9b_asked_shuf 1
sc $T/t7_jpp_plus_aconst.pt t7_9b_jpp_plus_aconst 1
# W3
for w in contwords prefwords; do sc $T/map__${w}__nall__ce.pt t7_9b_${w} 1; sc $T/map__${w}__nall__ce.pt t7_9b_${w}__noconst 0; done
# W4a
for p in L24from20 L24from28 L20from24 L12from24; do sc $T/t7_xfer_a_$p.pt t7_9b_xfer_a_$p 1; sc $T/t7_xfer_jpp_$p.pt t7_9b_xfer_jpp_$p ""; done
# W4c
for k in 256 1024; do sc $T/t7_proj_a_inJ_k$k.pt t7_9b_proj_a_inJ_k$k 1; sc $T/t7_proj_jpp_inA_k$k.pt t7_9b_proj_jpp_inA_k$k ""; done
echo T7SCORE_DONE
