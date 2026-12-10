cd /workspace/o-lens-improvement
md5sum -c runs/x1/evlogs/md5_read256.txt | grep -v lenses.json
export X1_PY=/root/jpp_lens/.venv/bin/python X1_GPU_GUARD=1 X1_GPU_ONLY=0 X1_FILTERS=f4 X1_FORCE=1
for c in 1 0; do for n in n16384 nall; do
  f=map__asked_nextword__${n}__ce; s=x1_9b_$f; [ $c = 0 ] && s=${s}__noconst
  mkdir auto/runs/${s}_f4_heldout.lock 2>/dev/null || { echo "locked $s"; continue; }
  X1_CONST=$c bash scripts/x1/x1_score.sh 9b .hf27/x1/lenses/9b/$f.pt $s
  rmdir auto/runs/${s}_f4_heldout.lock
done; done
X1_READ_SHOW=12,20,24,28 CUDA_VISIBLE_DEVICES=0 HF_HUB_OFFLINE=1 PYTHONPATH=$PWD/src $X1_PY scripts/x1/x1_reading_dump.py dump lblmaps runs/x1/reading/lblmaps_lenses.json --device cuda
echo lblmaps done
