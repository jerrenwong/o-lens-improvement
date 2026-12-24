"""o8hb: v2 pair set, 27B, format v2 only; adapted from scripts/o8/o8_t6_select.py = copy of scripts/t6/t6_select.py (27B inputs/outputs). t6 step 1b (hub, stdlib), round 2 rules (orchestrator decisions A-D, 2026-12-10).
Reads .hf27/t6/verify_gen_{raw,v1,v2}.json. Rules: a one-hop gives bridge (both); c no cross-answer; d' both bridges
scorable, scorable token sets disjoint (by normal form). PRIMARY = a & c & d'; STRICT = primary & b (both two-hop give
their answer). Years match as four digits. Format = largest primary set; tie within 5 -> simpler (raw, v1, v2).
Writes probes/twohop_pairs_v2_27b.json (chosen format), runs/o8v2/verify_27b.md, runs/o8v2/fmt_choice_27b.json."""
import json
import random
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "t6"))
import re  # noqa: E402
from t6_common import R, half_of, is_year, prompts_of  # noqa: E402
from t6_common import match as match_v1  # noqa: E402


def match(text, aliases, year=False):
    """v1 matcher (case-insensitive substring), except: aliases of <= 3 characters (chemical symbols, UK, USA) must be a
    whole word, case-sensitive, on the first line of the continuation (the 3-shot format answers on that line)."""
    if year:
        return match_v1(text, aliases, True)
    line = text.lstrip("\n").split("\n")[0]
    return match_v1(text, [x for x in aliases if len(x) > 3]) or any(
        re.search(rf"(?<![^\W_]){re.escape(x)}(?![^\W_])", line) for x in aliases if len(x) <= 3)


C = json.load(open(f"{R}/probes/twohop_pairs_v2_candidates.json"))
FMTS = ["v2"]  # the format v1 chose for 27B, kept


def evaluate(fmt):
    G = json.load(open(f"{R}/.hf27/o8v2/verify_gen_{fmt}.json"))["gen"]
    rows, cnt = [], Counter()
    for p in C:
        if p["id"] not in G:
            cnt["no version"] += 1
            continue
        g = G[p["id"]]
        A, B, y = p["A"], p["B"], is_year(p)
        t = {k: g[k]["text"] for k in ("onehopA", "onehopB", "twohopA", "twohopB", "mention")}
        ra = match(t["onehopA"], A["bridge_aliases"]) and match(t["onehopB"], B["bridge_aliases"])
        bA, bB = match(t["twohopA"], A["answer_aliases"], y), match(t["twohopB"], B["answer_aliases"], y)
        rc = not match(t["twohopA"], B["answer_aliases"], y) and not match(t["twohopB"], A["answer_aliases"], y)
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
fmt = "v2"
rows, cnt = ev[fmt]
kept = []
for p, g, r, prim in rows:
    if not prim:
        continue
    q = json.loads(json.dumps(p))
    q["half"] = half_of(p["subject"])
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
                    mention_has_bridge=match(g["mention"]["text"], allb),
                    mention_has_answer=match(g["mention"]["text"], alla, is_year(p)))
    kept.append(q)
json.dump(kept, open(f"{R}/probes/twohop_pairs_v2_27b.json", "w"), ensure_ascii=False, indent=1)
json.dump(dict(chosen=fmt, counts={f: dict(ev[f][1]) for f in FMTS}), open(f"{R}/runs/o8v2/fmt_choice_27b.json", "w"), indent=1)
ha = [q for q in kept if q["half"] == "A"]
md = ["# t6 verification by generation (Qwen3.6-27B, greedy, 12 tokens, no chat template)\n",
      "Same rules, formats and choice rule as runs/t6/SPEC.md round 2 (there on Qwen3.5-9B).\n",
      "Formats: raw; V1 = \"Fact: \" before every prompt; V2 = 3-shot prefix per pair (solved lines of 3 other pairs, same family "
      "and second relation, no shared subject / bridge / answer; one-hop prompts get solved one-hop lines; mention and named "
      "prompts get the two-hop prefix; pairs with < 3 donors have no V2 version).\n",
      "Rules: a. both one-hop continuations give their bridge; b. both two-hop continuations give their answer (STRICT only); "
      "c. neither two-hop continuation gives the other answer; d'. both bridges scorable (a token of ' ' + any alias with >= 4 "
      "letters, not a stop word) and the two scorable sets disjoint (by normal form). Years: four digits exactly. Aliases of <= 3 characters (chemical symbols, UK, USA) must match as a whole word, case-sensitive, on the first line (v2 change).\n",
      "| | " + " | ".join(FMTS) + " |\n|---|" + "---|" * len(FMTS)]
for k, lab in [("n", "pairs with a version"), ("a", "a"), ("b", "b"), ("c", "c"), ("d", "d'"), ("primary", "**PRIMARY a & c & d'**"),
               ("strict", "STRICT primary & b"), ("primary_halfA", "primary, half A"), ("strict_halfA", "strict, half A")]:
    md.append(f"| {lab} | " + " | ".join(str(ev[f][1][k]) for f in FMTS) + " |")
md.append("| two-hop answer rate (sides) | " + " | ".join(f"{ev[f][1]['twohop_answer_sides'] / ev[f][1]['sides']:.3f}" for f in FMTS) + " |")
md.append("| two-hop continuations starting with a list (\\nA.) | " + " | ".join(f"{ev[f][1]['list_sides'] / ev[f][1]['sides']:.3f}" for f in FMTS) + " |")
md.append(f"\n**Chosen format: {fmt}** (kept from v1, not re-chosen). Kept {len(kept)}: half A "
          f"{len(ha)} (strict {sum(q['strict'] for q in ha)}), half B {len(kept) - len(ha)} (the split is recorded only; NO half is held back on v2).\n")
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
for x in rng.sample([x for x in rows if not x[3]], min(10, len([x for x in rows if not x[3]]))):
    md.append(show(*x[:3]))
open(f"{R}/runs/o8v2/verify_27b.md", "w").write("\n".join(md) + "\n")
print("\n".join(md[4:20]))
