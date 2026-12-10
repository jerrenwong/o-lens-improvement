"""t6 step 1b (hub, stdlib): apply the keep rules to .hf27/t6/verify_gen.json; write probes/twohop_pairs_v1.json (kept
pairs, with half and generations), runs/t6/verify.md, runs/t6/data_card.md."""
import json
import random
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from t6_common import R, half_of, has_alias  # noqa: E402

C = json.load(open(f"{R}/probes/twohop_pairs_v1_candidates.json"))
G = json.load(open(f"{R}/.hf27/t6/verify_gen.json"))["gen"]
assert len(G) == len(C), (len(G), len(C))
rows, kept = [], []
cnt = Counter()
for p in C:
    g = G[p["id"]]
    A, B = p["A"], p["B"]
    t = {k: g[k]["text"] for k in ("onehopA", "onehopB", "twohopA", "twohopB", "mention")}
    ra = has_alias(t["onehopA"], A["bridge_aliases"]) and has_alias(t["onehopB"], B["bridge_aliases"])
    rb = has_alias(t["twohopA"], A["answer_aliases"]) and has_alias(t["twohopB"], B["answer_aliases"])
    rc = not has_alias(t["twohopA"], B["answer_aliases"]) and not has_alias(t["twohopB"], A["answer_aliases"])
    ba, bb = g["bridgeA"], g["bridgeB"]
    rd = ba["informative"] and bb["informative"] and ba["nf"] != bb["nf"]
    r = dict(a=ra, b=rb, c=rc, d=rd)
    for k, v in r.items():
        cnt[k] += v
    cnt["a&b"] += ra and rb
    cnt["a&b&c"] += ra and rb and rc
    keep = all(r.values())
    cnt["kept"] += keep
    rows.append((p, g, r, keep))
    if keep:
        q = json.loads(json.dumps(p))
        q["half"] = half_of(p["subject"])
        q["both_single"] = ba["single"] and bb["single"]
        for s in "AB":
            q[s]["bridge_tok"], q[s]["bridge_single"], q[s]["bridge_nf"] = g[f"bridge{s}"]["tok"], g[f"bridge{s}"]["single"], g[f"bridge{s}"]["nf"]
        allb = A["bridge_aliases"] + B["bridge_aliases"]
        alla = A["answer_aliases"] + B["answer_aliases"]
        q["gen"] = dict(t, top5A=g["twohopA"]["top5"], top5B=g["twohopB"]["top5"],
                        mention_has_bridge=has_alias(t["mention"], allb), mention_has_answer=has_alias(t["mention"], alla))
        kept.append(q)
json.dump(kept, open(f"{R}/probes/twohop_pairs_v1.json", "w"), ensure_ascii=False, indent=1)
ha = [q for q in kept if q["half"] == "A"]
md = ["# t6 verification by generation (Qwen3.5-9B, greedy, 12 tokens, raw prompts)\n",
      f"Candidates {len(C)}. Kept {len(kept)}: half A {len(ha)}, half B {len(kept) - len(ha)} (held back).\n",
      "| rule | pairs passing |\n|---|---|",
      f"| a. both one-hop continuations contain their bridge | {cnt['a']} |",
      f"| b. both two-hop continuations contain their answer | {cnt['b']} |",
      f"| c. neither two-hop continuation contains the other answer | {cnt['c']} |",
      f"| d. both bridge first tokens informative and different | {cnt['d']} |",
      f"| a and b | {cnt['a&b']} |", f"| a, b and c | {cnt['a&b&c']} |", f"| **all (kept)** | **{cnt['kept']}** |",
      "\nOne-sided failures: rule a fails on A only / B only / both: " +
      " / ".join(str(sum(1 for p, g, r, k in rows if x(p, g))) for x in (
          lambda p, g: not has_alias(g['onehopA']['text'], p['A']['bridge_aliases']) and has_alias(g['onehopB']['text'], p['B']['bridge_aliases']),
          lambda p, g: has_alias(g['onehopA']['text'], p['A']['bridge_aliases']) and not has_alias(g['onehopB']['text'], p['B']['bridge_aliases']),
          lambda p, g: not has_alias(g['onehopA']['text'], p['A']['bridge_aliases']) and not has_alias(g['onehopB']['text'], p['B']['bridge_aliases']))),
      "\n## Kept per family\n", "| family | candidates | kept | half A | both bridges single-token (kept) |\n|---|---|---|---|---|"]
for f, n in Counter(p["family"] for p in C).most_common():
    k = [q for q in kept if q["family"] == f]
    md.append(f"| {f} | {n} | {len(k)} | {sum(q['half'] == 'A' for q in k)} | {sum(q['both_single'] for q in k)} |")
md += ["\n## Kept per second relation\n", "| second relation | candidates | kept | half A |\n|---|---|---|---|"]
for f, n in Counter(p["second_relation"] for p in C).most_common():
    k = [q for q in kept if q["second_relation"] == f]
    md.append(f"| {f} | {n} | {len(k)} | {sum(q['half'] == 'A' for q in k)} |")
md.append(f"\nMention prompt continuation contains a bridge of the pair: {sum(q['gen']['mention_has_bridge'] for q in kept)} "
          f"of {len(kept)} kept; an answer: {sum(q['gen']['mention_has_answer'] for q in kept)} (recorded, not a filter).")
md.append(f"Kept, confidence high: {sum(q['confidence'] == 'high' for q in kept)}; both bridges single-token: "
          f"{sum(q['both_single'] for q in kept)}.\n")
rng = random.Random(0)


def show(p, g, r):
    fl = ",".join(k for k, v in r.items() if not v) or "-"
    return (f"\n**{p['id']} {p['subject']}** ({p['family']}; failed: {fl})\n\n| | prompt | bridge / answer | continuation |\n|---|---|---|---|\n"
            + "\n".join(f"| {s} {k} | {g[k + s]['prompt']} | {p[s]['bridge'] if k == 'onehop' else p[s]['answer']} | "
                        f"{g[k + s]['text']!r} |" for s in "AB" for k in ("onehop", "twohop"))
            + f"\n| mention | {g['mention']['prompt']} | | {g['mention']['text']!r} |")


md.append("## 10 kept pairs (seed 0)\n")
for p, g, r, k in rng.sample([x for x in rows if x[3]], min(10, cnt["kept"])):
    md.append(show(p, g, r))
md.append("\n## 10 rejected pairs (seed 0)\n")
for p, g, r, k in rng.sample([x for x in rows if not x[3]], 10):
    md.append(show(p, g, r))
open(f"{R}/runs/t6/verify.md", "w").write("\n".join(md).replace("\\n", " ") + "\n")
print("\n".join(md[:14]))
print("half A", len(ha))
