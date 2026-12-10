#!/bin/bash
# x1 Jacobian sweeps on a pod (one H100 80 GB), in order. Every step skips work already done and every fit resumes from
# its last checkpoint, so the whole script can be rerun after any failure.
#   bash scripts/x1/x1_jlaunch.sh <9b|2b> <stage...>
# stages (in order): routers | pilots | to256 | to1024 | check   ("all" = routers pilots to256 to1024)
#   routers : K=8 routers on the first 1,000 ids (raw prefix tokens; in-prompt prefix tokens for each of 3 labels)
#   pilots  : n=64 for next_all next_end asked asked_nextword asked_reply, each followed by x1_jpost (both forms)
#   to256   : next_all next_end asked continued to 256; lenses at 128, 128_d1, 256
#   to1024  : the same three continued to 1,024; lenses at 512, 256_d1, 512_d1, 1024
#   check   : 9B only. ao1 reproduction: layout asked on the old 128 passages (all passage tokens, old router)
#             vs runs/w3/9b/lens/unsK1_n128.pt (single) and unsA5_n128.pt (8 experts)
# Launch:  fleet run <pod> x1j --cd /workspace/o-lens-improvement -- "bash scripts/x1/x1_jlaunch.sh 9b all"
# Env: RPP (rows per pass, default 16; set from x1_jtime.sh), X1_MEM_GB (GPU cap, 70).
set -uo pipefail
R=/workspace/o-lens-improvement; PY=${PY:-/root/jpp_lens/.venv/bin/python}
export PYTHONPATH=$R/src HF_HUB_OFFLINE=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True JA1_FLA=0
TAG=$1; shift
case $TAG in 2b) M=Qwen/Qwen3.5-2B ;; 9b) M=Qwen/Qwen3.5-9B ;; esac
RPP=${RPP:-16}
J=$R/.hf27/x1/$TAG/j; IDS=$R/runs/x1/ids_train_$TAG.json; LG=$R/runs/x1/j/logs_$TAG; mkdir -p $J/routers $LG
FIT="$PY $R/scripts/x1/x1_jfit.py"; POST="$PY $R/scripts/x1/x1_jpost.py"
src() { case $1 in next_all|next_end) echo raw ;; *) echo $1 ;; esac; }
try() { local lf=$1; shift; for a in 1 2 3; do echo "[$(date +%T)] attempt $a: $*" >> $lf; "$@" >> $lf 2>&1 && return 0; sleep 30; done; return 1; }
fit() {  # fit <layout> <n>
  try $LG/fit_$1.log $FIT fit --model $M --layout $1 --ids-file $IDS --n $2 --lrp rlens --rpp $RPP \
    --router $J/routers/router_$(src $1)_K8.pt --out $J/$1 || { echo "fit $1 $2 FAILED" | tee -a $LG/FAILED; return 1; }
}
lens() {  # lens <layout> <n> [<n_minus>]  -> jpp_single and jpp_experts
  local L=$1 n=$2 m=${3:-} snap minus name
  if [ -n "$m" ]; then snap=$J/$L/snap_n$((n + m)); minus="--minus $J/$L/snap_n$m"; name=n${n}_d$((m / n))
  else snap=$J/$L/snap_n$n; minus=""; name=n$n; fi
  [ -f $R/.hf27/x1/lenses/$TAG/jpp_experts__${L}__$name.pt ] && return 0
  try $LG/post_${L}_$name.log $POST --model $M --tag $TAG --snap $snap $minus --form both \
    || { echo "post $L $name FAILED" | tee -a $LG/FAILED; return 1; }
}
routers() {
  for s in raw asked asked_nextword asked_reply; do
    [ -f $J/routers/router_${s}_K8.pt ] || try $LG/router_$s.log $FIT router --model $M --src $s --ids-file $IDS \
      --nr 1000 --out $J/routers/router_${s}_K8.pt || { echo "router $s FAILED" | tee -a $LG/FAILED; return 1; }
  done
}
pilots() { for L in next_all next_end asked asked_nextword asked_reply; do fit $L 64 && lens $L 64; done; }
to256() { for L in next_all next_end asked; do fit $L 256 && lens $L 128 && lens $L 128 128 && lens $L 256; done; }
to1024() { for L in next_all next_end asked; do fit $L 1024 && lens $L 512 && lens $L 256 256 && lens $L 512 512 && lens $L 1024; done; }
check() {  # old 128 ao1 passages, every passage token a source (X1_SRC0=0), old router; compare with the w3 lenses
  local C=$J/check; mkdir -p $C
  $PY - $C <<'PY'
import json, random, sys
R = "/workspace/o-lens-improvement"; C = sys.argv[1]
data = json.load(open(f"{R}/runs/e1/prefixes.json")); order = list(range(len(data)))
random.Random(20261121).shuffle(order)  # = ao1_fit.passages()
pool = [dict(id=i, prefix="", cont="", prefix_ids=[], cont_ids=[]) for i in range(2000)]
pool += [dict(id=2000 + j, src="e1", kind="ao1", prefix=data[order[j]]["text"].strip("\n"), cont="", prefix_ids=[], cont_ids=[])
         for j in range(128)]
json.dump(pool, open(f"{C}/pool_old128.json", "w")); json.dump(list(range(2000, 2128)), open(f"{C}/ids.json", "w"))
PY
  X1_POOL=$C/pool_old128.json X1_SRC0=0 try $LG/check_fit.log $FIT fit --model $M --layout asked --ids-file $C/ids.json \
    --n 128 --lrp rlens --rpp 16 --router $R/runs/ja1/9b/routers/router_unstated_K8.pt --out $C/asked || return 1
  try $LG/check_post.log $POST --model $M --tag $TAG --snap $C/asked/snap_n128 --form both --lens-dir $C/lenses || return 1
  $PY - $C <<'PY' | tee $R/runs/x1/j/check_ao1_9b.json
import json, sys, torch as t
C = sys.argv[1]; R = "/workspace/o-lens-improvement"
out = {}
for mine, old in (("jpp_single__asked__n128.pt", "unsK1_n128.pt"), ("jpp_experts__asked__n128.pt", "unsA5_n128.pt")):
    A = t.load(f"{C}/lenses/{mine}", weights_only=False)["W"]; B = t.load(f"{R}/runs/w3/9b/lens/{old}", weights_only=False)
    out[old] = {l: dict(relF=float((A[l] - B[l].float()).norm() / B[l].float().norm()),
                        cos=float(t.nn.functional.cosine_similarity(A[l].flatten(), B[l].float().flatten(), dim=0))) for l in A}
print(json.dumps(out, indent=1))
PY
}
ST="$*"; [ "$ST" = all ] && ST="routers pilots to256 to1024"
for s in $ST; do echo "[$(date +%T)] stage $s" >> $LG/stages.log; $s || { echo "stage $s FAILED" >> $LG/stages.log; exit 1; }; done
echo "[$(date +%T)] done: $ST" >> $LG/stages.log
