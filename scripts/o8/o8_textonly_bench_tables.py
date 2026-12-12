"""o8 POST HOC: text-only reader vs the O-lens WITHOUT its AR ranking, on the 27B benchmark (held-out 327).
Every ordering is random (no ranking for either reader): expectations by Monte Carlo, 200 random orderings per cell
(numpy default_rng(0)); best of 40/48/56 = per draw, each layer its own random ordering, concept named at any layer.
M2 k = 1, 4, 16 (named in the first k spans, o8_name rule); M1 = first 10 content words (runs/o8/SPEC2.md: stop list
.hf27/o8b/stop_forms.json; content list walks spans in order). Mean over 3 seeds [min, max].
usage: python3 o8_textonly_bench_tables.py <textonly_bench jsonl>  -> appends to runs/o8/step0_bench.md"""
import json, sys, unicodedata
from collections import defaultdict
import numpy as np
sys.path.insert(0, "/workspace/o-lens-improvement/scripts/o8")
from o8_name import names, word_forms, normal_form, _nonlatin
import re
R = "/workspace/o-lens-improvement"
T = ("association", "multihop", "multilingual", "poetry", "typo")
NDRAW = 200
base = json.load(open(f"{R}/.hf27/o8/base_bench.json")); G = base["groups"]
gs = json.load(open(f"{R}/runs/o8/step0_bench.json"))["guessable"]
stop = set(json.load(open(f"{R}/.hf27/o8b/stop_forms.json")))
keys = sorted(G)
rng = np.random.default_rng(0)


def content(span):
    out = []
    for w in re.findall(r"[^\W_]+", span):
        f = normal_form(w)
        if f and f not in stop:
            out.append(f)
    return out


def m1_hit(cl, forms):
    for f in forms:
        if not f:
            continue
        if f in cl or (_nonlatin(f) and any(f in c for c in cl)):
            return True
    return False


def cell_draws(spans, key):
    """-> {concept: bool array [NDRAW, 4]} columns M2k1, M2k4, M2k16, M1 for random orderings of the 16 spans."""
    nm = {c: np.array([names(s, f) for s in spans]) for c, f in G[key].items()}
    cls = [content(s) for s in spans]
    out = {c: np.zeros((NDRAW, 4), bool) for c in G[key]}
    for d in range(NDRAW):
        o = rng.permutation(len(spans))
        first10 = []
        for j in o:
            for w in cls[j]:
                if w not in first10:
                    first10.append(w)
                    if len(first10) == 10:
                        break
            if len(first10) == 10:
                break
        for c, f in G[key].items():
            h = nm[c][o]
            out[c][d] = (h[:1].any(), h[:4].any(), h.any(), m1_hit(first10, f))
    return out


TXT = defaultdict(dict)
for line in open(sys.argv[1]):
    r = json.loads(line); TXT[r["seed"]][r["key"]] = cell_draws(r["spans"], r["key"])
OL = defaultdict(dict)
for line in open(f"{R}/.hf27/o8/pool_bench_scored.jsonl"):
    r = json.loads(line)
    if r["layer"] in (40, 44, 48, 56):
        OL[(r["seed"], r["layer"])][r["key"]] = cell_draws(r["spans"], r["key"])
print("draws done", flush=True)
SUBS = {"all": keys, "guessable": [k for k in keys if gs[k]], "not guessable": [k for k in keys if not gs[k]],
        "not guessable, assoc+multiling": [k for k in keys if not gs[k] and k.split("|")[0] in ("association", "multilingual")]}


def score(get, ks, col):
    per = defaultdict(list)
    for k in ks:
        cs = list(G[k]); per[k.split("|")[0]].append(sum(get(k, c)[:, col].mean() for c in cs) / len(cs))
    pt = {t: sum(v) / len(v) for t, v in per.items()}
    return sum(pt.values()) / len(pt), pt


readers = {"text-only continuation": lambda s: (lambda k, c: TXT[s][k][c]),
           "O-lens L44 unranked": lambda s: (lambda k, c: OL[(s, 44)][k][c]),
           "O-lens L56 unranked": lambda s: (lambda k, c: OL[(s, 56)][k][c]),
           "O-lens best of 40/48/56 unranked": lambda s: (lambda k, c: OL[(s, 40)][k][c] | OL[(s, 48)][k][c] | OL[(s, 56)][k][c])}
COLS = ["M2 k=1", "M2 k=4", "M2 k=16", "M1 (10 content words)"]
fm = lambda v: f"{100 * sum(v) / len(v):.1f} [{100 * min(v):.1f}, {100 * max(v):.1f}]"  # noqa: E731
md = ["\n## POST HOC control (added after the tables above were read): text-only reader vs the UNRANKED O-lens\n",
      "Text-only = the plain 27B base model continuing the prompt text cut at the bench readout position (no activation): 16 "
      "samples x <= 128 tokens, temperature 1, template ban, 3 seeds (scripts/o8/o8_textonly.py). The O-lens rows here ignore "
      "the AR score: both readers' spans are taken in random order (200 orderings per cell, expectation), so the comparison is "
      "like for like. M2 k = named in the first k spans; M1 = named among the first 10 content words (runs/o8/SPEC2.md). "
      "Macro over tasks; mean [min, max] over 3 seeds. 'not guessable, assoc+multiling' = macro over those two tasks only "
      f"({len(SUBS['not guessable, assoc+multiling'])} items).\n"]
res = {}
for col, cname in enumerate(COLS):
    md += [f"\n### {cname}\n", "| reader | " + " | ".join(SUBS) + " | " + " | ".join(T) + " |", "|---|" + "---|" * (len(SUBS) + len(T))]
    for rn, rf in readers.items():
        per_seed = {sub: [score(rf(s), ks, col) for s in (0, 1, 2)] for sub, ks in SUBS.items()}
        res[(rn, cname)] = {sub: sum(x[0] for x in v) / 3 for sub, v in per_seed.items()}
        md.append(f"| {rn} | " + " | ".join(fm([x[0] for x in per_seed[s]]) for s in SUBS) + " | "
                  + " | ".join(fm([x[1][t] for x in per_seed["all"]]) for t in T) + " |")
md.append("\n### How much of what the unranked O-lens names does the text-only reader also name (ratio of macro scores, seed means)\n")
md.append("| measure | subset | text-only / O-lens L44 | text-only / O-lens L56 | text-only / O-lens best of 40/48/56 |")
md.append("|---|---|---|---|---|")
for cname in COLS:
    for sub in SUBS:
        t = res[("text-only continuation", cname)][sub]
        md.append(f"| {cname} | {sub} | " + " | ".join(f"{t / res[(o, cname)][sub]:.0%}" for o in ("O-lens L44 unranked", "O-lens L56 unranked", "O-lens best of 40/48/56 unranked")) + " |")
open(f"{R}/runs/o8/step0_bench.md", "a").write("\n".join(md) + "\n")
json.dump({f"{a}|{b}": v for (a, b), v in res.items()}, open(f"{R}/runs/o8/step0_bench_textonly.json", "w"), indent=1)
print("\n".join(md))
