"""o8 step 3 tables (hub, stdlib): runs/o8/step0_bench.md from the scored pool, token lenses, AR word lens, guesser.
python3 scripts/o8/o8_bench_tables.py  (reads .hf27/o8/pool_bench_scored.jsonl, toklens_bench.json, arwords_bench.json,
base_bench.json; writes .hf27/o8/pool_bench.json and runs/o8/step0_bench.md, runs/o8/step0_bench.json)"""
import json, sys
from collections import defaultdict
sys.path.insert(0, "/workspace/o-lens-improvement/scripts/o8")
from o8_name import names, word_forms
R = "/workspace/o-lens-improvement"
TASKS = ("association", "multihop", "multilingual", "poetry", "typo")
OL, TL = [36, 40, 44, 48, 56], [40, 48, 56]
SEEDS = [0, 1, 2]
split = json.load(open(f"{R}/auto/split_27b.json"))
where = {f"{t}|{n}": s for s in ("dev", "test") for t, n in split[s]}
base = json.load(open(f"{R}/.hf27/o8/base_bench.json"))
G = base["groups"]
tok = json.load(open(f"{R}/.hf27/o8/toklens_bench.json"))
arw = json.load(open(f"{R}/.hf27/o8/arwords_bench.json"))
pool = {}
for line in open(f"{R}/.hf27/o8/pool_bench_scored.jsonl"):
    r = json.loads(line)
    pool[(r["key"], r["layer"], r["seed"])] = r
assert len(pool) == 327 * 5 * 3, len(pool)
json.dump([pool[k] for k in sorted(pool)], open(f"{R}/.hf27/o8/pool_bench.json", "w"), ensure_ascii=False)
keys = sorted(where)
# O-lens: rank of the first span (by AR score order) that names the concept, per (key, concept, layer, seed)
first = {}
for (k, L, s), r in pool.items():
    order = sorted(range(len(r["spans"])), key=lambda j: -r["scores"][j])
    wfs = [word_forms(r["spans"][j]) for j in order]
    for c, forms in G[k].items():
        first[(k, c, L, s)] = next((pos + 1 for pos, j in enumerate(order) if names(r["spans"][j], forms, wfs[pos])), 99)
guess = {}
for k in keys:
    parts = [p.strip() for p in base["items"][k]["guess"].replace("\n", ",").split(",") if p.strip()][:3]
    guess[k] = {c: any(names(p, f) for p in parts) for c, f in G[k].items()}
guessable = {k: any(guess[k].values()) for k in keys}


def score(hit, subset):
    """hit(key, concept) -> bool. Returns macro over tasks (pass_at_k rule) and per-task means on the subset of keys."""
    per = defaultdict(list)
    for k in subset:
        cs = G[k]
        per[k.split("|")[0]].append(sum(hit(k, c) for c in cs) / len(cs))
    pt = {t: sum(v) / len(v) for t, v in per.items() if v}
    return (sum(pt.values()) / len(pt) if pt else float("nan")), pt


SUBS = {"pooled": keys, "dev": [k for k in keys if where[k] == "dev"], "test": [k for k in keys if where[k] == "test"],
        "guessable": [k for k in keys if guessable[k]], "not guessable": [k for k in keys if not guessable[k]]}


def olens_row(layers, kk):
    return [lambda k, c, s=s: any(first[(k, c, L, s)] <= kk for L in layers) for s in SEEDS]


def tok_row(lens, layers, kk):
    return [lambda k, c: any(tok["ranks"][f"{lens}|{k}|{c}|{L}"] <= kk for L in layers)]


def arw_row(layers, kk):
    return [lambda k, c: any((arw["ranks"].get(f"{k}|{c}|{L}") or 10 ** 9) <= kk for L in layers)]


rows = []
for kk in (1, 4, 16):
    rows.append((f"O-lens k={kk}, best of 40/48/56", olens_row(TL, kk)))
for kk in (1, 4, 16):
    rows.append((f"O-lens k={kk}, best of 5 layers (36-56)", olens_row(OL, kk)))
for lens, nm in (("jpp", "J++"), ("A", "A-lens"), ("jpp+A", "J++ + A-lens")):
    for kk in (10, 1):
        rows.append((f"{nm} top-{kk}, best of 40/48/56", tok_row(lens, TL, kk)))
for kk in (10, 1):
    rows.append((f"AR word lens top-{kk}, best of 40/48/56", arw_row(TL, kk)))
    rows.append((f"AR word lens top-{kk}, best of 5 layers", arw_row(OL, kk)))
rows.append(("prompt-only guesser (3 guesses)", [lambda k, c: guess[k][c]]))
single = []
for L in OL:
    for kk in (1, 4, 16):
        single.append((f"O-lens k={kk}, L{L}", olens_row([L], kk)))
    if L in TL:
        for lens, nm in (("jpp", "J++"), ("A", "A-lens"), ("jpp+A", "J++ + A-lens")):
            single.append((f"{nm} top-10, L{L}", tok_row(lens, [L], 10)))
    single.append((f"AR word lens top-10, L{L}", arw_row([L], 10)))


def fmt(vals):
    if len(vals) == 1:
        return f"{100 * vals[0]:.1f}"
    m = sum(vals) / len(vals)
    return f"{100 * m:.1f} [{100 * min(vals):.1f}, {100 * max(vals):.1f}]"


out = {}
def table(rs, title):
    md = [f"\n## {title}\n", "| row | pooled | dev | test | guessable | not guessable | " + " | ".join(TASKS) + " |",
          "|---|" + "---|" * (5 + len(TASKS))]
    for name, fns in rs:
        res = {sub: [score(f, ks) for f in fns] for sub, ks in SUBS.items()}
        out[name] = {sub: [x[0] for x in v] for sub, v in res.items()}
        out[name]["per_task_pooled"] = {t: [x[1].get(t) for x in res["pooled"]] for t in TASKS}
        md.append(f"| {name} | " + " | ".join(fmt([x[0] for x in res[s]]) for s in SUBS) + " | "
                  + " | ".join(fmt([x[1][t] for x in res["pooled"]]) for t in TASKS) + " |")
    return md


md = ["# o8 step 0: the released O-lens on the 27B J-lens benchmark (held-out items)\n",
      "SPEC: runs/o8/SPEC.md (commit 92e22bf, before any pool output was looked at). Scores in points: share of an item's "
      "accepted concepts named, mean within task, unweighted mean over the five tasks. O-lens cells: mean [min, max] over 3 "
      "sampling seeds (16 spans each, ranked by AR score). Token lenses: full filter (f4) group rank. Best-over-layers rows "
      "are only comparable within the same layer set.\n",
      f"Items: pooled {len(SUBS['pooled'])}, dev {len(SUBS['dev'])}, test {len(SUBS['test'])}, guessable {len(SUBS['guessable'])}, "
      f"not guessable {len(SUBS['not guessable'])} (guesser: 27B base model, prompt only; runs/o8/SPEC.md)."]
md += table(rows, "Main table")
md += table(single, "Single layers")
gper = defaultdict(lambda: [0, 0])
for k in keys:
    gper[k.split("|")[0]][0] += guessable[k]; gper[k.split("|")[0]][1] += 1
md.append("\nGuessable items per task: " + ", ".join(f"{t} {a}/{b}" for t, (a, b) in sorted(gper.items())))
open(f"{R}/runs/o8/step0_bench.md", "w").write("\n".join(md) + "\n")
json.dump(dict(rows=out, guessable=guessable, first=[[*k, v] for k, v in first.items()]), open(f"{R}/runs/o8/step0_bench.json", "w"))
print("\n".join(md))
