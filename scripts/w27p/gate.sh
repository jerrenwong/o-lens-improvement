#!/bin/bash
# w27p reproduction gate (pod): regenerate jpp (released J++, grid layers, f4) and jpp_A4 (A1 map + read-time centring)
# for association_hard into .hf27/w27p/gate/ and compare with the stored readouts.
set -uo pipefail
source /workspace/o-lens-improvement/scripts/wsb/env.sh
export HF_HOME=/root/hf27 HF_HUB_CACHE=/root/hf27/hub HF_HUB_OFFLINE=1   # 27B cache of scripts/fix_hf27_links.py (tokenizer + shards)
cd $R; G=$R/.hf27/w27p/gate; F=association_hard; O=.hf27/wsb/readouts
CUDA_VISIBLE_DEVICES=0 HF_HUB_OFFLINE=1 $WPY scripts/w27/w27_make_readouts.py --lens jpp --name jpp --families $F --filter f4 --out-root $G
W27_MAP=$R/.hf27/w27/maps/a1.pt W27_MODE=add bash scripts/w27p/ro.sh jpp_A4 $F --center --out-root $G
for a in jpp jpp_A4; do
  cmp $G/$a/$F.jsonl $O/$a/$F.jsonl && echo "GATE $a $F: byte-identical" || \
  python3 - $G/$a/$F.jsonl $O/$a/$F.jsonl <<'PY'
import json, sys
A = [json.loads(l) for l in open(sys.argv[1])]; B = [json.loads(l) for l in open(sys.argv[2])]
k = lambda r: (r["id"], r["layer"], r["pos"])
a = {k(r): r["tokens"] for r in A}; b = {k(r): r["tokens"] for r in B}
same = sum(a[x] == b.get(x) for x in a)
print(f"GATE {sys.argv[1]}: cells {len(a)} vs {len(b)}, token-identical {same}/{len(a)}")
PY
done
