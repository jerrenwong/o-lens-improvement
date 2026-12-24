"""CPU re-cut: guessable / not-guessable split for J++, A-lens, J++ + A-lens (9B, held-out 309, f4). Paired within-task bootstrap."""
import csv, json, sys
from collections import defaultdict
import numpy as np
sys.path.insert(0, "/workspace/o-lens-improvement/scripts/o8")
from o8_name import names
R = "/workspace/o-lens-improvement"
RUNS = [("J++ (released)", "t5_9b_a1_al0_none"), ("A-lens (98k)", "t5_9b_a2_al0_none"), ("J++ + A-lens", "t5_9b_a3_al0_none"),
        ("J++ + A constant", "t7_9b_t7_jpp_plus_aconst"), ("ref J++", "x1_9b_ref_jpp"), ("ref A98k", "x1_9b_ref_alens98k")]
gj = json.load(open(f"{R}/.hf27/o8b/guess_9b.json")); G = gj["groups"]
sp = json.load(open(f"{R}/auto/split_9b.json")); where = {f"{t}|{n}": s for s in ("dev", "test") for t, n in sp[s]}
keys = sorted(where); task = lambda k: k.split("|")[0]
gc = {}
for k in keys:
    parts = [p.strip() for p in gj["items"][k]["guess"].replace("\n", ",").split(",") if p.strip()][:3]
    gc[k] = {c: any(names(p, f) for p in parts) for c, f in G[k].items()}
gbl = {k: any(gc[k].values()) for k in keys}
SC = {}
for nm, run in RUNS:
    best = {}
    for r in csv.DictReader(open(f"{R}/auto/runs/{run}_f4_heldout/readout_filtered.csv")):
        key = (f"{r['eval']}|{r['item']}", r["intermediate"]); best[key] = min(best.get(key, 10 ** 9), int(r["rank"]))
    byk = defaultdict(list)
    for (k, c), v in best.items(): byk[k].append(v)
    for kk in (10, 1): SC[(nm, kk)] = {k: np.mean([v <= kk for v in byk[k]]) for k in keys}
SUBS = {"all": keys, "guessable": [k for k in keys if gbl[k]], "not guessable": [k for k in keys if not gbl[k]]}
SUBS["NG assoc+multiling"] = [k for k in SUBS["not guessable"] if task(k) in ("association", "multilingual")]
SUBS["NG assoc+multiling, test half"] = [k for k in SUBS["NG assoc+multiling"] if where[k] == "test"]
def macro(sc, ks):
    per = defaultdict(list)
    for k in ks: per[task(k)].append(sc[k])
    return 100 * np.mean([np.mean(v) for v in per.values()])
def boot(a, b, ks, n=5000):
    per = defaultdict(list)
    for k in ks: per[task(k)].append(a[k] - b[k])
    per = {t: np.array(v) for t, v in per.items()}; rng = np.random.default_rng(0)
    bs = [np.mean([v[rng.integers(0, len(v), len(v))].mean() for v in per.values()]) for _ in range(n)]
    return f"{100*np.mean([v.mean() for v in per.values()]):+.1f} [{100*np.percentile(bs,2.5):+.1f}, {100*np.percentile(bs,97.5):+.1f}]"
print("| lens | " + " | ".join(f"{s} (n={len(ks)})" for s, ks in SUBS.items()) + " |"); print("|---|" + "---|" * len(SUBS))
for nm, _ in RUNS:
    print(f"| {nm} | " + " | ".join(f"{macro(SC[(nm,10)],ks):.1f} / {macro(SC[(nm,1)],ks):.1f}" for ks in SUBS.values()) + " |")
print()
for a, b in (("J++ + A-lens", "J++ (released)"), ("J++ + A-lens", "A-lens (98k)"), ("A-lens (98k)", "J++ (released)"), ("J++ + A-lens", "J++ + A constant")):
    for kk in (10, 1):
        print(f"| {a} - {b} | top-{kk} | " + " | ".join(boot(SC[(a,kk)], SC[(b,kk)], ks) for ks in SUBS.values()) + " |")
# win/loss counts on concept pairs handled at item level
for s in ("not guessable", "NG assoc+multiling"):
    d = np.array([SC[("J++ + A-lens",10)][k] - SC[("J++ (released)",10)][k] for k in SUBS[s]])
    print(s, "items better/worse/same:", (d > 0).sum(), (d < 0).sum(), (d == 0).sum())
