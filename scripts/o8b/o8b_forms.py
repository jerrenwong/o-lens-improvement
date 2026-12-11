"""o8b: per item, every word form (o8 naming rule word_forms) occurring in its pool spans (any layer / seed) and prompt.
python3 scripts/o8b/o8b_forms.py <pool jsonl> <base json with items[key].prompt or None> <out json>"""
import json, sys
sys.path.insert(0, "/workspace/o-lens-improvement/scripts/o8")
from o8_name import word_forms
pool, base, out = sys.argv[1:4]
F = {}
for line in open(pool):
    r = json.loads(line)
    s = F.setdefault(r["key"], set())
    for t in r["spans"]:
        s |= word_forms(t)
json.dump({k: sorted(v) for k, v in F.items()}, open(out, "w"), ensure_ascii=False)
print(len(F), sum(map(len, F.values())))
