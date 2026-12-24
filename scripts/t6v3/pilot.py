"""Generation-only pilot for v3 (no lens): which kinds of chain does 9B complete? Input .hf27/t6v3/pilot.json: rows [kind, onehop, bridge regex, twohop, answer regex]."""
import json, os, re, sys
from collections import Counter, defaultdict
import torch
R = "/workspace/o-lens-improvement"
sys.path.insert(0, f"{R}/scripts/ph1")
from ph1_common import load_model, DEV
torch.set_grad_enabled(False)
rows = json.load(open(f"{R}/.hf27/t6v3/{sys.argv[1]}.json"))
m = load_model("Qwen/Qwen3.5-9B"); tok, hf = m.tokenizer, m._hf_model
P = ["Fact: " + r[i] for r in rows for i in (1, 3)]
ids = [tok(p, add_special_tokens=False).input_ids for p in P]
g = defaultdict(list)
for i, s in enumerate(ids): g[len(s)].append(i)
out = [None] * len(P)
for L, ix in g.items():
    for b in range(0, len(ix), 128):
        bi = ix[b:b + 128]; x = torch.tensor([ids[i] for i in bi], device=DEV)
        o = hf.generate(input_ids=x, attention_mask=torch.ones_like(x), max_new_tokens=8, do_sample=False, pad_token_id=tok.eos_token_id)
        for i, r in zip(bi, o[:, L:].tolist()): out[i] = tok.decode(r, skip_special_tokens=True)
c = defaultdict(Counter); res = []
for j, r in enumerate(rows):
    a, b = out[2 * j], out[2 * j + 1].strip().split("\n")[0]
    ha = bool(re.search(r[2], a, re.I)); hb = bool(re.search(rf"(?<!\w)(?:{r[4]})(?!\w)", b, 0 if len(r[4]) <= 2 else re.I))
    c[r[0]].update(n=1, one=ha, two=hb, both=ha and hb); res.append([r[0], r[1], a, r[3], b, r[4], ha, hb])
json.dump(res, open(f"{R}/.hf27/t6v3/{sys.argv[1]}_out.json", "w"), ensure_ascii=False, indent=0)
for k, v in c.items(): print(k, dict(v))
