"""T7 W3 targets: content-word token lists per pool example (no question, no model output).
content word = token id passing the full filter (f4 excluded_ids of auto/filters.py on artifacts/bench/qwen3.5-9b.pt)
and whose f4 word group (normal_form) is NOT among the 300 most frequent word groups of the pool's prefix tokens,
counted on TRAINING ids only (runs/x1/ids_train_9b.json), fixed once here.
Per example: cont = content tokens of cont_ids (32-token continuation), pref = content tokens of prefix_ids.
Target list (up to 10 distinct word groups, one token each): cont = the first 10 distinct groups in order;
pref = the last 10 distinct groups (nearest the read position). Examples with < 3 distinct content groups are dropped
from that fit. -> .hf27/t7/words_9b.pt {"stop_groups": [...], "cont": {id: [tok]}, "pref": {id: [tok]}}"""
import json, sys, collections
import torch
R = "/workspace/o-lens-improvement"
sys.path.insert(0, f"{R}/src")
import importlib.util
fs = importlib.util.spec_from_file_location("f", f"{R}/auto/filters.py"); FM = importlib.util.module_from_spec(fs); fs.loader.exec_module(FM)
from transformers import AutoTokenizer
from olens.readout import Bench
tok = AutoTokenizer.from_pretrained(f"{R}/.hf27/cpu9b")
bench = Bench.load(f"{R}/artifacts/bench/qwen3.5-9b.pt")
V = 248320 if not hasattr(bench, "V") else bench.V
cfg = json.load(open(f"{R}/.hf27/cpu9b/config.json"))
V = cfg.get("vocab_size") or cfg.get("text_config", {}).get("vocab_size")
F = FM.Filters(tok, V, [bench]).get("f4")
ok = torch.ones(V, dtype=torch.bool); ok[F.excluded_ids] = False
G = F.group_ids
pool = json.load(open(f"{R}/runs/x1/pool_100k.json"))
train = set(json.load(open(f"{R}/runs/x1/ids_train_9b.json")))
cnt = collections.Counter()
for ex in pool:
    if ex["id"] in train:
        cnt.update(int(G[t]) for t in ex["prefix_ids"] if ok[t])
stop = {g for g, _ in cnt.most_common(300)}
texts = FM.decode_all(tok, V)
def content(ids, last):
    seq = [t for t in ids if ok[t] and int(G[t]) not in stop]
    if last: seq = seq[::-1]
    seen, out = set(), []
    for t in seq:
        g = int(G[t])
        if g not in seen:
            seen.add(g); out.append(t)
    return out
cont, pref = {}, {}
for ex in pool:
    c, p = content(ex["cont_ids"], False), content(ex["prefix_ids"], True)
    if len(c) >= 3: cont[ex["id"]] = c[:10]
    if len(p) >= 3: pref[ex["id"]] = p[:10]
print("stop groups (first 60):", [texts[[i for i in range(V) if int(G[i]) == g][0]] for g in list(stop)[:0]] or "")
sw = sorted(stop, key=lambda g: -cnt[g]); rep = {}
for i in range(V):
    g = int(G[i])
    if g in stop and g not in rep: rep[g] = texts[i]
print("top-300 stop groups:", [rep[g] for g in sw])
print(f"train ids {len(train)}; kept cont {sum(i in train for i in cont)}, pref {sum(i in train for i in pref)}")
for i in list(train)[:5]:
    ex = pool[i]; print(repr(ex["prefix"][-80:]), "| pref:", [texts[t] for t in pref.get(i, [])], "| cont:", [texts[t] for t in cont.get(i, [])])
torch.save(dict(stop_groups=sw, cont=cont, pref=pref, rule=__doc__), f"{R}/.hf27/t7/words_9b.pt")
