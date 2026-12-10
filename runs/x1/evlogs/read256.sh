cd /workspace/o-lens-improvement
md5sum -c runs/x1/evlogs/md5_read256.txt || exit 3
g=""; for i in $(seq 40); do read -r gi gf < <(nvidia-smi --query-gpu=index,memory.free --format=csv,noheader,nounits | tr -d ',' | awk '$1==0 || $1==2' | sort -k2 -n -r | head -1)
  [ "$gf" -ge 25000 ] && { g=$gi; break; }; sleep 30; done
[ -z "$g" ] && exit 5
X1_READ_SHOW=12,20,24,28 CUDA_VISIBLE_DEVICES=$g HF_HUB_OFFLINE=1 PYTHONPATH=$PWD/src /root/jpp_lens/.venv/bin/python scripts/x1/x1_reading_dump.py dump table256 runs/x1/reading/table256_lenses.json --device cuda
