"""x1 qualitative-reading subset (Task 1), frozen before any lens output exists.

x1b 2B copy (differences: auto/split_2b.json, model name, output runs/x1/2b/reading_items_2b.json).
For Qwen3.5-2B: the first 6 HELD-OUT items of each scored task (association, multihop, multilingual, poetry, typo), in the
order auto/make_split.py uses (within a task, held-out items sorted by (sha1(item name), name)), taken over dev and test
together -> 30 items. Records item name, task, split, prompt text and accepted concepts (the item's "intermediates", the
benchmark's scored answers; "target" kept for information where the item has one).

    python3 scripts/x1/x1_reading_items.py      -> runs/x1/2b/reading_items_2b.json
"""
import hashlib
import json

R = "/workspace/o-lens-improvement"
EV = "/root/jpp_lens/data/jlens/evaluations/lens-eval-{}.json"
TASKS = ["association", "multihop", "multilingual", "poetry", "typo"]
N_PER = 6


def sha(name):
    return hashlib.sha1(name.encode()).hexdigest()


split = json.load(open(f"{R}/auto/split_2b.json"))
where = {}
for s in ("dev", "test"):
    for task, name in split[s]:
        where[(task, name)] = s
fit = {tuple(k) for k in split["fit"]}
out = []
for task in TASKS:
    items = {x["name"]: x for x in json.load(open(EV.format(task)))["items"]}
    held = sorted((n for (t, n) in where if t == task), key=lambda n: (sha(n), n))
    for j, n in enumerate(held[:N_PER]):
        assert (task, n) not in fit
        assert where[(task, n)] == ("dev" if j % 2 == 0 else "test")  # make_split alternation
        x = items[n]
        out.append(dict(name=n, task=task, split=where[(task, n)], rank_in_task=j, sha1=sha(n), prompt=x["prompt"],
                        accepted=list(x["intermediates"]), target=x.get("target")))
assert len(out) == 30
doc = dict(model="Qwen/Qwen3.5-2B", rule="first 6 held-out items per task, sorted by (sha1(name), name) as auto/make_split.py; "
           "dev+test pooled; accepted = item intermediates", source_split="auto/split_2b.json",
           source_items="/root/jpp_lens/data/jlens/evaluations/lens-eval-<task>.json", items=out)
with open(f"{R}/runs/x1/2b/reading_items_2b.json", "w") as f:
    json.dump(doc, f, indent=1, ensure_ascii=False)
for o in out:
    print(f"{o['task']:12s} {o['split']:4s} {o['name']:28s} {o['accepted']}  {o['prompt'][:60]!r}")
