"""o8d reading (hub): 30 reading items, layer 56: top span of the released default (T 1.0, seed 0, 16 spans, S1) and of the
recipe from PART C (.hf27/o8d/recipe.json; first read of the recipe pool). -> runs/o8/reading/step3_open.md"""
import json, sys
sys.path.insert(0, "/workspace/o-lens-improvement/scripts/o8d")
import o8d_lib as L
R = L.R
FR = json.load(open(f"{R}/.hf27/o8b/formranks_bench.json"))["ranks"]
for kk, d in json.load(open(f"{R}/.hf27/o8d/formranks_new.json"))["ranks"].items(): FR.setdefault(kk, {}).update(d)
cond, n, rule = json.load(open(f"{R}/.hf27/o8d/recipe.json"))["recipe"]
P = {"T1.0": f"{R}/.hf27/o8/pool_bench_scored.jsonl", "b1 T1.3": f"{R}/.hf27/o8d/pool_b1_scored.jsonl",
     "b2 T0.7": f"{R}/.hf27/o8d/pool_b2_scored.jsonl", "b3 T1.0 norep": f"{R}/.hf27/o8d/pool_b3_scored.jsonl"}
seeds = {16: [0], 32: [0, 1], 48: [0, 1, 2]}[n]
items = json.load(open(f"{R}/runs/o8/reading/items.json"))["items"]
raw = {}
for c in {"T1.0", cond}:
    for line in open(P[c]):
        r = json.loads(line)
        if r["layer"] == 56 and r["key"] in items: raw[(c, r["key"], r["seed"])] = r
clean = lambda s: s.replace("\n", " ⏎ ").replace("|", "/")[:400]  # noqa: E731
md = [f"# o8 step 3 reading (open): layer 56, top span: released default (T 1.0, n 16 seed 0, S1) vs recipe ({cond}, n {n}, {rule})\n"]
for k in items:
    b = L.base["items"][k]
    d = raw[("T1.0", k, 0)]; sd = L.make_spans(k, 56, d["spans"], d["scores"], FR); od = L.order("S1", sd)
    t, a = [], []
    for s in seeds: t += raw[(cond, k, s)]["spans"]; a += raw[(cond, k, s)]["scores"]
    sr = L.make_spans(k, 56, t, a, FR)
    import numpy as np
    orr = L.order(rule, sr, np.random.default_rng(0))
    md += [f"\n## {k}\n", f"Prompt: {clean(b['prompt'])}", f"Concepts: {list(L.G[k])}", "",
           "| | top span | named |", "|---|---|---|",
           f"| default | {clean(sd[od[0]].text)} | {int(sd[od[0]].named.sum())} |",
           f"| recipe | {clean(sr[orr[0]].text)} | {int(sr[orr[0]].named.sum())} |"]
open(f"{R}/runs/o8/reading/step3_open.md", "w").write("\n".join(md) + "\n"); print(len(items), "items")
