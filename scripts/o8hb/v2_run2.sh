# v2 read-out (one seed; replaces v2_run.sh, never started): base pass next to half B's AR scoring, then text-only, O-lens pool (strict first), AR
source /workspace/o-lens-improvement/scripts/o8hb/env.sh
until [ -f /root/jobs/hbtext.exit ]; do sleep 2; done
export NOCUDNN=1; P=$R/probes/twohop_pairs_v2_27b.json; H=$R/.hf27/o8v2; J=/root/jobs
$PY $S/o8hb/hb_base.py $P all $H > $J/v2base.log 2>&1; echo $? > $J/v2base.exit
$PY - <<'E2'
import json
R="/workspace/o-lens-improvement"; H=f"{R}/.hf27/o8v2"
st={p["id"] for p in json.load(open(f"{R}/probes/twohop_pairs_v2_27b.json")) if p["strict"]}
c=json.load(open(f"{H}/cells.json")); c["seeds"]=[0]
for nm,f in (("strict",lambda k:k in st),("rest",lambda k:k not in st)):
    json.dump(dict(c,keys=[k for k in c["keys"] if f(k.split("|")[0])]),open(f"{H}/cells_{nm}.json","w"))
E2
until [ -f $J/hbar.exit ]; do sleep 2; done
$PY $S/o8hb/hb_text.py $P all $H/text.jsonl 1 384 > $J/v2text.log 2>&1; echo $? > $J/v2text.exit
$PY $S/o8hb/hb_pool.py $H/pool.jsonl 24 $H/cells_strict.json $H/cells_rest.json > $J/v2pool.log 2>&1; echo $? > $J/v2pool.exit
$PY $S/o8hb/hb_arscore.py $H/acts.pt $H/pool_scored.jsonl $H/pool.jsonl > $J/v2ar.log 2>&1; echo $? > $J/v2ar.exit
