"""hub: rules of scripts/t6/t6_select.py for set v3 (T6_SET=v3 matcher), 27B generations. -> probes/twohop_pairs_v3_27b.json (format v2, 3-shot), probes/twohop_pairs_v3_27b_v1fmt.json (format v1, "Fact: "), runs/st2_27b/verify.md"""
import json, os, sys
from collections import Counter
from pathlib import Path
os.environ["T6_SET"] = "v3"; sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "t6"))
from t6_common import CAND, R, pair_match, prompts_of  # noqa: E402
C = json.load(open(CAND)); K9 = {p["id"]: p for p in json.load(open(f"{R}/probes/twohop_pairs_v3.json"))}
KIND = lambda p: {"starts with the letter": "first letter", "has a name that starts with the letter": "first letter", "has the chemical symbol": "chemical symbol", "has as its capital the city of": "capital", "is called in Spanish": "Spanish name", "has a population that mostly speaks": "language", "uses a currency called the": "currency", "is on the continent of": "continent"}[p["second_relation"]]  # noqa: E731
KS = ["first letter", "chemical symbol", "capital", "language", "currency", "Spanish name", "continent"]; stat, kept, bad = {}, {}, {}
for fmt in ("v2", "v1"):
    G = json.load(open(f"{R}/.hf27/st2_27b/verify_gen_{fmt}.json"))["gen"]; c = Counter(); K = []; B = []
    for p in C:
        kd = KIND(p); c["cand", kd] += 1
        if p["id"] not in G: continue
        g = G[p["id"]]; A, X = p["A"], p["B"]; t = {k: g[k]["text"] for k in ("onehopA", "onehopB", "twohopA", "twohopB")}
        one = [pair_match(p, t[f"onehop{s}"], p[s]["bridge_aliases"]) for s in "AB"]; two = [pair_match(p, t[f"twohop{s}"], p[s]["answer_aliases"], True) for s in "AB"]
        r = dict(a=all(one), b=all(two), c=not pair_match(p, t["twohopA"], X["answer_aliases"], True) and not pair_match(p, t["twohopB"], A["answer_aliases"], True),
                 d=bool(g["scorA"]["ids"]) and bool(g["scorB"]["ids"]) and not set(g["scorA"]["nfs"]) & set(g["scorB"]["nfs"]))
        prim = r["a"] and r["c"] and r["d"]; c["ver", kd] += 1; c["comp", kd] += sum(two)
        for k, v in r.items(): c[k, kd] += v
        c["kept", kd] += prim; c["strict", kd] += prim and r["b"]
        if not prim: B.append((p, g)); continue
        q = json.loads(json.dumps(p)); q.update(half="all", format=fmt, strict=r["b"], prompts=prompts_of(p, fmt, C), both_single=g["singleA"] and g["singleB"], gen=dict(t, top5A=g["twohopA"]["top5"], top5B=g["twohopB"]["top5"]))
        for s in "AB": q[s]["scorable_ids"], q[s]["scorable_nfs"] = g[f"scor{s}"]["ids"], g[f"scor{s}"]["nfs"]
        c["comp_kept", kd] += sum(two); K.append(q)
    stat[fmt], kept[fmt], bad[fmt] = c, K, B
    json.dump(K, open(f"{R}/probes/twohop_pairs_v3_27b{'' if fmt == 'v2' else '_v1fmt'}.json", "w"), ensure_ascii=False, indent=1)
S = lambda f, k: sum(v for (a, _), v in stat[f].items() if a == k)  # noqa: E731
L = ["# Verification by generation, set v3, Qwen3.6-27B (greedy, 12 tokens, no chat template)\n",
     "Rules as for the 9B v3 set (`runs/t6v3/verify.md`): a. both one-hop continuations give their bridge; b. both two-hop continuations give their answer; c. neither two-hop continuation gives the other answer; d'. both bridges scorable, token sets disjoint. **Kept = a & c & d'; strict = kept & b.** Whole words, any case; one- and two-letter answers exact case, first line only.\n",
     "**Prompt format.** `runs/o8/fmt_choice_27b.json` chose **v2** for this model: three solved lines of other pairs (same family and second hop, no shared subject, bridge or answer) before the prompt. That is the main set, `probes/twohop_pairs_v3_27b.json`. Pairs with fewer than three such donors have no v2 version. The same candidates were also run in **v1** (\"Fact: \", the format of the 9B set): `probes/twohop_pairs_v3_27b_v1fmt.json`, for a like-for-like comparison. All candidates were used; the 'mention' prompts of the 9B run (no rule uses them) were left out.\n",
     "| | v2, 3-shot (main) | v1, \"Fact: \" | 9B, v1 (for reference) |\n|---|---|---|---|"]
n9 = {"ver": 1362, "a": 950, "b": 716, "c": 1187, "d": 1098, "kept": 680, "strict": 475}
for k, lab in (("cand", "candidates"), ("ver", "with a version in this format"), ("a", "a"), ("b", "b"), ("c", "c"), ("d", "d'"), ("kept", "**kept**"), ("strict", "**strict**"), ("comp", "completed two-hop prompts, all candidates"), ("comp_kept", "completed two-hop prompts, kept pairs")):
    L.append(f"| {lab} | {S('v2', k)} | {S('v1', k)} | {1362 if k == 'cand' else n9.get(k, '-') if k != 'comp_kept' else sum(pair_match(p, p['gen'][f'twohop{s}'], p[s]['answer_aliases'], True) for p in K9.values() for s in 'AB')} |")
for f, nm in (("v2", "v2, 3-shot (main)"), ("v1", "v1, \"Fact: \"")):
    L += [f"\n## By kind of second hop, {nm}\n", "| second hop | candidates | with a version | completed prompts (all) | kept pairs | completed prompts (kept) | strict pairs |\n|" + "---|" * 7]
    for kd in KS: L.append(f"| {kd} | " + " | ".join(str(stat[f][k, kd]) for k in ("cand", "ver", "comp", "kept", "comp_kept", "strict")) + " |")
i2, i1, i9 = ({p["id"] for p in x if p["strict"]} for x in (kept["v2"], kept["v1"], K9.values()))
L.append(f"\nStrict pairs in common: 27B v2 and 9B {len(i2 & i9)}; 27B v1 and 9B {len(i1 & i9)}; 27B v2 and v1 {len(i2 & i1)}.\n")
import random  # noqa: E402
rng = random.Random(0)
for nm, X in (("kept", [(p, p["gen"]) for p in kept["v2"]]), ("rejected", [(p, {k: v["text"] for k, v in g.items() if "hop" in k}) for p, g in bad["v2"]])):
    L.append(f"\n## 6 {nm} pairs, v2 (seed 0; prompts without the prefix)\n\n| id | prompt | bridge / answer | continuation |\n|---|---|---|---|")
    for p, g in rng.sample(X, 6):
        for s in "AB":
            for k, w in (("onehop", "bridge"), ("twohop", "answer")): L.append(f"| {p['id']} | {p[s][k]} | {p[s][w]} | {g[k + s].strip().splitlines()[0] if g[k + s].strip() else ''} |".replace("\\n", " "))
open(f"{R}/runs/st2_27b/verify.md", "w").write("\n".join(L) + "\n"); print("\n".join(L[3:40]))
