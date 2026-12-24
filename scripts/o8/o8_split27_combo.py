"""CPU re-cut (24 Dec): 27B guessable split with paired intervals for J++, A-lens, J++ + A-lens (token lenses top-10/top-1,
best of layers 40/48/56; .hf27/o8/toklens_bench.json; guesser .hf27/o8/base_bench.json). Within-task bootstrap 5,000."""
import json, sys
from collections import defaultdict
import numpy as np
sys.path.insert(0, "/workspace/o-lens-improvement/scripts/o8")
from o8_name import names
R = "/workspace/o-lens-improvement"; TL = [40, 48, 56]
split = json.load(open(f"{R}/auto/split_27b.json")); where = {f"{t}|{n}": s for s in ("dev", "test") for t, n in split[s]}
base = json.load(open(f"{R}/.hf27/o8/base_bench.json")); G = base["groups"]; tok = json.load(open(f"{R}/.hf27/o8/toklens_bench.json"))
keys = sorted(where); task = lambda k: k.split("|")[0]
gb = {}
for k in keys:
    parts = [p.strip() for p in base["items"][k]["guess"].replace("\n", ",").split(",") if p.strip()][:3]
    gb[k] = any(any(names(p, f) for p in parts) for f in G[k].values())
SC = {(l, kk): {k: np.mean([any(tok["ranks"][f"{l}|{k}|{c}|{L}"] <= kk for L in TL) for c in G[k]]) for k in keys} for l in ("jpp", "A", "jpp+A") for kk in (10, 1)}
SUBS = {"all": keys, "guessable": [k for k in keys if gb[k]], "not guessable": [k for k in keys if not gb[k]]}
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
NM = {"jpp": "J++ (released)", "A": "A-lens", "jpp+A": "J++ + A-lens"}
print("| lens | " + " | ".join(f"{s} (n={len(ks)})" for s, ks in SUBS.items()) + " |"); print("|---|" + "---|" * len(SUBS))
for l in NM: print(f"| {NM[l]} | " + " | ".join(f"{macro(SC[(l,10)],ks):.1f} / {macro(SC[(l,1)],ks):.1f}" for ks in SUBS.values()) + " |")
print()
for a, b in (("jpp+A", "jpp"), ("jpp+A", "A"), ("A", "jpp")):
    for kk in (10, 1): print(f"| {NM[a]} - {NM[b]} | top-{kk} | " + " | ".join(boot(SC[(a,kk)], SC[(b,kk)], ks) for ks in SUBS.values()) + " |")
for s in ("not guessable", "NG assoc+multiling"):
    d = np.array([SC[("jpp+A",10)][k] - SC[("jpp",10)][k] for k in SUBS[s]]); print(s, "items better/worse/same:", (d > 0).sum(), (d < 0).sum(), (d == 0).sum())
