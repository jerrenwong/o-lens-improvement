"""o8b (pod): Task 7 stop list (.hf27/t7/words_9b.pt stop_groups, 9B f4 group ids) -> normal forms of each group's lowest-id
kept token text -> .hf27/o8b/stop_forms.json (SPEC2)."""
import importlib.util, json, sys
import torch
R = "/workspace/o-lens-improvement"
sys.path.insert(0, f"{R}/src"); sys.path.insert(0, f"{R}/scripts/o8")
from o8_name import normal_form
from transformers import AutoTokenizer
from olens.readout import Bench
fs = importlib.util.spec_from_file_location("f", f"{R}/auto/filters.py"); FM = importlib.util.module_from_spec(fs); fs.loader.exec_module(FM)
d = torch.load(f"{R}/.hf27/t7/words_9b.pt", weights_only=False)
tok = AutoTokenizer.from_pretrained("Qwen/Qwen3.5-9B")
F = FM.Filters(tok, 248320, [Bench.load(f"{R}/artifacts/bench/qwen3.5-9b.pt")]).get("f4")
G = F.group_ids.tolist(); ok = torch.ones(248320, dtype=torch.bool); ok[F.excluded_ids] = False; ok = ok.tolist()
texts = FM.decode_all(tok, 248320); rep = {}
for i in range(248320):
    if ok[i] and G[i] not in rep: rep[G[i]] = texts[i]
forms = [normal_form(rep[g]) for g in d["stop_groups"]]
json.dump(forms, open(f"{R}/.hf27/o8b/stop_forms.json", "w"), ensure_ascii=False)
print(len(forms), len(set(forms)), forms[:60])
