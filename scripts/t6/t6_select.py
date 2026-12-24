"""t6 step 1b (hub, stdlib), round 2 rules (orchestrator decisions A-D, 2026-12-10).
Reads .hf27/t6/verify_gen_{raw,v1,v2}.json. Rules: a one-hop gives bridge (both); c no cross-answer; d' both bridges
scorable, scorable token sets disjoint (by normal form). PRIMARY = a & c & d'; STRICT = primary & b (both two-hop give
their answer). Years match as four digits. Format = largest primary set; tie within 5 -> simpler (raw, v1, v2).
Writes probes/twohop_pairs_v1.json (chosen format), runs/t6/verify.md, runs/t6/fmt_choice.json."""
import json
import random
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from t6_common import CAND, FROZEN, RAW, RUN, SET, half_of, is_year, match, pair_match, prompts_of  # noqa: E402

C = json.load(open(CAND))
FMTS = ["raw", "v1", "v2"] if SET == "v1" else ["v1"]   # later sets keep the format v1 chose ("Fact: ")


def evaluate(fmt):
    G = json.load(open(f"{RAW}/verify_gen_{fmt}.json"))["gen"]
    rows, cnt = [], Counter()
    for p in C:
        if p["id"] not in G:
            cnt["no version"] += 1
            continue
        g = G[p["id"]]
        A, B = p["A"], p["B"]
        t = {k: g[k]["text"] for k in ("onehopA", "onehopB", "twohopA", "twohopB", "mention")}
        ra = pair_match(p, t["onehopA"], A["bridge_aliases"]) and pair_match(p, t["onehopB"], B["bridge_aliases"])
        bA, bB = pair_match(p, t["twohopA"], A["answer_aliases"], True), pair_match(p, t["twohopB"], B["answer_aliases"], True)
        rc = not pair_match(p, t["twohopA"], B["answer_aliases"], True) and not pair_match(p, t["twohopB"], A["answer_aliases"], True)
        sa, sb = g["scorA"], g["scorB"]
        rd = bool(sa["ids"]) and bool(sb["ids"]) and not set(sa["nfs"]) & set(sb["nfs"])
        r = dict(a=ra, b=bA and bB, c=rc, d=rd)
        prim = ra and rc and rd
        for k, v in r.items():
            cnt[k] += v
        cnt["primary"] += prim
        cnt["strict"] += prim and r["b"]
        cnt["n"] += 1
        cnt["sides"] += 2
        cnt["twohop_answer_sides"] += bA + bB
        cnt["list_sides"] += sum(g[k]["text"].lstrip(" ").startswith("\n") and g[k]["text"].strip()[:2] in ("A.", "A)")
                                 for k in ("twohopA", "twohopB"))
        cnt["primary_halfA"] += prim and half_of(p["subject"]) == "A"
        cnt["strict_halfA"] += prim and r["b"] and half_of(p["subject"]) == "A"
        rows.append((p, g, r, prim))
    return rows, cnt


ev = {f: evaluate(f) for f in FMTS}
best = max(ev[f][1]["primary"] for f in FMTS)
fmt = next(f for f in FMTS if ev[f][1]["primary"] >= best - 5)
rows, cnt = ev[fmt]
kept = []
for p, g, r, prim in rows:
    if not prim:
        continue
    q = json.loads(json.dumps(p))
    q["half"] = half_of(p["subject"]) if SET == "v1" else "all"
    q["format"] = fmt
    q["strict"] = r["b"]
    q["prompts"] = prompts_of(p, fmt, C)
    for s in "AB":
        q[s]["scorable_ids"], q[s]["scorable_nfs"] = g[f"scor{s}"]["ids"], g[f"scor{s}"]["nfs"]
    q["both_single"] = g["bridgeA"]["single"] and g["bridgeB"]["single"]
    allb = p["A"]["bridge_aliases"] + p["B"]["bridge_aliases"]
    alla = p["A"]["answer_aliases"] + p["B"]["answer_aliases"]
    q["gen"] = dict({k: g[k]["text"] for k in ("onehopA", "onehopB", "twohopA", "twohopB", "mention")},
                    top5A=g["twohopA"]["top5"], top5B=g["twohopB"]["top5"],
                    mention_has_bridge=pair_match(p, g["mention"]["text"], allb),
                    mention_has_answer=pair_match(p, g["mention"]["text"], alla, True))
    kept.append(q)
json.dump(kept, open(FROZEN, "w"), ensure_ascii=False, indent=1)
json.dump(dict(chosen=fmt, counts={f: dict(ev[f][1]) for f in FMTS}), open(f"{RUN}/fmt_choice.json", "w"), indent=1)
if SET != "v1":
    import t6_select_v2md
    t6_select_v2md.write(C, rows, cnt, kept)
    sys.exit()
ha = [q for q in kept if q["half"] == "A"]
md = ["# t6 verification by generation (Qwen3.5-9B, greedy, 12 tokens, no chat template)\n",
      "Round 2 (orchestrator decisions, 2026-12-10). Round 1 (raw prompts, old rules b and d) kept 3 of 457.\n",
      "Formats: raw; V1 = \"Fact: \" before every prompt; V2 = 3-shot prefix per pair (solved lines of 3 other pairs, same family "
      "and second relation, no shared subject / bridge / answer; one-hop prompts get solved one-hop lines; mention and named "
      "prompts get the two-hop prefix; pairs with < 3 donors have no V2 version).\n",
      "Rules: a. both one-hop continuations give their bridge; b. both two-hop continuations give their answer (STRICT only); "
      "c. neither two-hop continuation gives the other answer; d'. both bridges scorable (a token of ' ' + any alias with >= 4 "
      "letters, not a stop word) and the two scorable sets disjoint (by normal form). Years: four digits exactly.\n",
      "| | " + " | ".join(FMTS) + " |\n|---|" + "---|" * len(FMTS)]
for k, lab in [("n", "pairs with a version"), ("a", "a"), ("b", "b"), ("c", "c"), ("d", "d'"), ("primary", "**PRIMARY a & c & d'**"),
               ("strict", "STRICT primary & b"), ("primary_halfA", "primary, half A"), ("strict_halfA", "strict, half A")]:
    md.append(f"| {lab} | " + " | ".join(str(ev[f][1][k]) for f in FMTS) + " |")
md.append("| two-hop answer rate (sides) | " + " | ".join(f"{ev[f][1]['twohop_answer_sides'] / ev[f][1]['sides']:.3f}" for f in FMTS) + " |")
md.append("| two-hop continuations starting with a list (\\nA.) | " + " | ".join(f"{ev[f][1]['list_sides'] / ev[f][1]['sides']:.3f}" for f in FMTS) + " |")
md.append(f"\n**Chosen format: {fmt}** (largest primary set; ties within 5 go to the simpler format). Kept {len(kept)}: half A "
          f"{len(ha)} (strict {sum(q['strict'] for q in ha)}), half B {len(kept) - len(ha)} (held back).\n")
md += ["## Kept per family (chosen format)\n", "| family | candidates | primary | half A | strict half A |\n|---|---|---|---|---|"]
for f_, n in Counter(p["family"] for p in C).most_common():
    k = [q for q in kept if q["family"] == f_]
    md.append(f"| {f_} | {n} | {len(k)} | {sum(q['half'] == 'A' for q in k)} | {sum(q['half'] == 'A' and q['strict'] for q in k)} |")
md += ["\n## Kept per second relation\n", "| second relation | candidates | primary | half A |\n|---|---|---|---|"]
for f_, n in Counter(p["second_relation"] for p in C).most_common():
    k = [q for q in kept if q["second_relation"] == f_]
    md.append(f"| {f_} | {n} | {len(k)} | {sum(q['half'] == 'A' for q in k)} |")
md.append(f"\nMention continuation contains a bridge of the pair: {sum(q['gen']['mention_has_bridge'] for q in kept)} of {len(kept)}; "
          f"an answer: {sum(q['gen']['mention_has_answer'] for q in kept)} (recorded, not a filter). Confidence high: "
          f"{sum(q['confidence'] == 'high' for q in kept)}; both bridges single-token: {sum(q['both_single'] for q in kept)}.\n")


def show(p, g, r):
    fl = ",".join(k for k, v in r.items() if not v) or "-"
    cell = lambda x: repr(x).replace("|", "/").replace("\\n", " ")  # noqa: E731
    return (f"\n**{p['id']} {p['subject']}** ({p['family']}; failed: {fl}; prompts without the prefix)\n\n| | prompt | bridge / answer | continuation |\n|---|---|---|---|\n"
            + "\n".join(f"| {s} {k} | {p[s][k]} | {p[s]['bridge'] if k == 'onehop' else p[s]['answer']} | {cell(g[k + s]['text'])} |"
                        for s in "AB" for k in ("onehop", "twohop"))
            + f"\n| mention | {p['mention']} | | {cell(g['mention']['text'])} |")


rng = random.Random(0)
md.append(f"## 10 kept pairs (seed 0, format {fmt})\n")
for x in rng.sample([x for x in rows if x[3]], min(10, len(kept))):
    md.append(show(*x[:3]))
md.append(f"\n## 10 rejected pairs (seed 0, format {fmt})\n")
for x in rng.sample([x for x in rows if not x[3]], 10):
    md.append(show(*x[:3]))
open(f"{RUN}/verify.md", "w").write("\n".join(md) + "\n")
print("\n".join(md[4:20]))
