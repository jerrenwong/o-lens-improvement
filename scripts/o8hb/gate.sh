# half-A gate: (1) B=1 exact replay of the first 20 part-0 cells (L40, seed 0); (2) batched path, first 20 prompts (40 keys), 3 layers, seed 0
source /workspace/o-lens-improvement/scripts/o8hb/env.sh; set -e
$PY - <<'P'
import json
R="/workspace/o-lens-improvement"; c=json.load(open(f"{R}/.hf27/o8/cells_twohop.json"))
json.dump({"keys":c["keys"][0::3][:20],"layers":[40],"seeds":[0],"acts":c["acts"]},open(f"{R}/.hf27/o8hb/gate1_cells.json","w"))
json.dump({"keys":c["keys"][:40],"layers":[40,48,56],"seeds":[0],"acts":c["acts"]},open(f"{R}/.hf27/o8hb/gate2_cells.json","w"))
P
$PY $S/o8/o8_pool.py $D/gate1_cells.json $D/gate1.jsonl 0 1 1
$PY $S/o8/o8_pool.py $D/gate2_cells.json $D/gate2.jsonl 0 1 20
