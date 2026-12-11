"""o8 step 4 tables (hub, stdlib): needed-minus-associated on HALF A of probes/twohop_pairs_v1_27b.json (runs/o8/SPEC.md).
Reads .hf27/o8/twohop_base.json, .hf27/o8/pool_twohop_scored.jsonl -> runs/o8/step0_twohop.md, runs/o8/step0_twohop.json"""
import json, random, sys
from collections import defaultdict
sys.path.insert(0, "/workspace/o-lens-improvement/scripts/o8")
from o8_name import names, word_forms
R = "/workspace/o-lens-improvement"
OL, TL, SEEDS = [36, 40, 44, 48, 56], [40, 48, 56], [0, 1, 2]
pairs = [p for p in json.load(open(f"{R}/probes/twohop_pairs_v1_27b.json")) if p["half"] == "A"]
P = {p["id"]: p for p in pairs}
B = json.load(open(f"{R}/.hf27/o8/twohop_base.json"))
first = {}
for line in open(f"{R}/.hf27/o8/pool_twohop_scored.jsonl"):
    r = json.loads(line)
    pid = r["key"].split("|")[0]
    order = sorted(range(len(r["spans"])), key=lambda j: -r["scores"][j])
    wfs = [word_forms(r["spans"][j]) for j in order]
    for t in "AB":
        forms = P[pid][t]["scorable_nfs"]
        first[(r["key"], t, r["layer"], r["seed"])] = next((i + 1 for i, j in enumerate(order) if names(r["spans"][j], forms, wfs[i])), 99)
units = [(p["id"], s, pos) for p in pairs for s in "AB" for pos in ("desc", "last")]
excl = lambda key, t: B["next1"][key] in B["groups"][f"{key.split('|')[0]}|{t}"]  # noqa: E731


def olens(layers, k):
    return [lambda key, t, s=s: float(any(first[(key, t, L, s)] <= k for L in layers)) for s in SEEDS]


def tokl(a, layers):
    return [lambda key, t: float(any(B["ranks"][f"{a}|{key}|{t}|{L}"] <= 10 for L in layers))]


def boot(vals_by_subj, n=2000):
    subs = list(vals_by_subj); rng = random.Random(0); out = []
    for _ in range(n):
        xs = [v for s in (rng.choice(subs) for _ in subs) for v in vals_by_subj[s]]
        out.append(sum(xs) / len(xs))
    out.sort(); return out[int(.025 * n)], out[int(.975 * n) - 1]


def stats(fns, pos):
    mean_hit = lambda key, t: sum(f(key, t) for f in fns) / len(fns)  # noqa: E731
    p1, p2 = defaultdict(list), defaultdict(list); nd, na = [], []
    per_seed_p1 = [[] for _ in fns]
    for p in pairs:
        o = {"A": "B", "B": "A"}
        for s in "AB":
            key = f"{p['id']}|twohop{s}|{pos}"
            if not excl(key, s) and not excl(key, o[s]):
                d = mean_hit(key, s) - mean_hit(key, o[s]); p1[p["subject"]].append(d)
                nd.append(mean_hit(key, s)); na.append(mean_hit(key, o[s]))
                for j, f in enumerate(fns):
                    per_seed_p1[j].append(f(key, s) - f(key, o[s]))
            X = s; kn, ko = f"{p['id']}|twohop{X}|{pos}", f"{p['id']}|twohop{o[X]}|{pos}"
            if not excl(kn, X) and not excl(ko, X):
                p2[p["subject"]].append(mean_hit(kn, X) - mean_hit(ko, X))
    allp1 = [v for vs in p1.values() for v in vs]; allp2 = [v for vs in p2.values() for v in vs]
    seeds = [sum(x) / len(x) for x in per_seed_p1]
    return dict(n=len(allp1), needed=sum(nd) / len(nd), assoc=sum(na) / len(na), p1=sum(allp1) / len(allp1), p1_ci=boot(p1),
                p1_seed=[min(seeds), max(seeds)] if len(seeds) > 1 else None, n2=len(allp2), p2=sum(allp2) / len(allp2), p2_ci=boot(p2))


rows = [(f"O-lens k={k}, any of 5 layers", olens(OL, k)) for k in (1, 4, 16)]
rows += [(f"O-lens k={k}, any of 40/48/56", olens(TL, k)) for k in (1, 4, 16)]
rows += [(f"{nm} top-10, any of 40/48/56", tokl(a, TL)) for a, nm in (("jpp", "J++"), ("A", "A-lens"), ("jpp+A", "J++ + A-lens"))]
per_layer = []
for L in OL:
    per_layer += [(f"O-lens k=16, L{L}", olens([L], 16)), (f"O-lens k=4, L{L}", olens([L], 4))]
    if L in TL:
        per_layer += [(f"{nm} top-10, L{L}", tokl(a, [L])) for a, nm in (("jpp", "J++"), ("A", "A-lens"), ("jpp+A", "J++ + A-lens"))]
strict = sum(p["strict"] for p in pairs)
md = ["# o8 step 4: two-hop needed vs associated on 27B (half A only; half B unread)\n",
      f"Set: probes/twohop_pairs_v1_27b.json (runs/o8/verify_27b.md). Half A: {len(pairs)} pairs, {2 * len(pairs)} prompts; STRICT "
      f"pairs in half A: {strict} ({2 * strict} prompts){' (< 20 prompts: strict table not reported)' if 2 * strict < 20 else ''}.",
      "Hit = the bridge (any scorable token's word group) among the top-k AR-ranked spans (O-lens; mean over 3 seeds) or in the "
      "top-10 f4 groups (token lenses). Top-1 next-token exclusion. P1 = needed - associated over prompts; P2 = same bridge "
      "needed vs associated. 95% cluster bootstrap over subjects (2,000, seed 0). O-lens P1 seed range in braces.\n"]
out = {}
for pos in ("desc", "last"):
    for title, rs in (("main", rows), ("per layer", per_layer)):
        md += [f"\n## Read position: {'end of descriptor' if pos == 'desc' else 'last token of prompt'}, {title}\n",
               "| lens | n | needed | associated | P1 needed - assoc. [95%] | P2 same bridge [95%] (n) |", "|---|---|---|---|---|---|"]
        for nm, fns in rs:
            s = stats(fns, pos); out[f"{pos}|{nm}"] = s
            sr = f" {{{s['p1_seed'][0]:+.3f}, {s['p1_seed'][1]:+.3f}}}" if s["p1_seed"] else ""
            md.append(f"| {nm} | {s['n']} | {s['needed']:.3f} | {s['assoc']:.3f} | {s['p1']:+.3f} [{s['p1_ci'][0]:+.3f}, {s['p1_ci'][1]:+.3f}]{sr} | "
                      f"{s['p2']:+.3f} [{s['p2_ci'][0]:+.3f}, {s['p2_ci'][1]:+.3f}] ({s['n2']}) |")
open(f"{R}/runs/o8/step0_twohop.md", "w").write("\n".join(md) + "\n")
json.dump(out, open(f"{R}/runs/o8/step0_twohop.json", "w"), indent=1)
print("\n".join(md))
