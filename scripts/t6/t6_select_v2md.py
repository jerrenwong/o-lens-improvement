"""runs/t6v2/verify.md for sets without halves (called by t6_select.py when T6_SET != v1)."""
import random
from collections import Counter

from t6_common import RUN, SET, match, is_year


def write(C, rows, cnt, kept):
    K = {q["id"]: q for q in kept}
    n = cnt["n"]
    old = Counter()                       # the same rules with v1's substring matcher, for comparison
    for p, g, r, prim in rows:
        y = is_year(p)
        m = lambda k, s, f, yy=False: match(g[k]["text"], p[s][f], yy)  # noqa: E731,B023
        a = m("onehopA", "A", "bridge_aliases") and m("onehopB", "B", "bridge_aliases")
        b = m("twohopA", "A", "answer_aliases", y) and m("twohopB", "B", "answer_aliases", y)
        c = not m("twohopA", "B", "answer_aliases", y) and not m("twohopB", "A", "answer_aliases", y)
        old["primary"] += a and c and r["d"]; old["strict"] += a and b and c and r["d"]
        old["strict changed"] += (a and b and c and r["d"]) != (prim and r["b"])
    md = [f"# t6 verification by generation, set {SET} (Qwen3.5-9B, greedy, 12 tokens, no chat template, prefix \"Fact: \")\n",
          "Rules as in runs/t6/SPEC.md: a. both one-hop continuations give their bridge; b. both two-hop continuations give their answer; c. neither two-hop "
          "continuation gives the other answer; d'. both bridges scorable, scorable token sets disjoint. PRIMARY = a & c & d'; STRICT = primary & b. "
          "Matching: whole words, any case; one- or two-letter answers (chemical symbols, initial letters) whole word, exact case, first line only.\n",
          "| | pairs |\n|---|---|"]
    for k, lab in (("n", "candidates"), ("a", "a"), ("b", "b"), ("c", "c"), ("d", "d'"), ("primary", "**PRIMARY**"), ("strict", "**STRICT**")):
        md.append(f"| {lab} | {cnt[k]} |")
    md.append(f"\nTwo-hop answer rate: {cnt['twohop_answer_sides']} of {cnt['sides']} prompts = {cnt['twohop_answer_sides'] / cnt['sides']:.3f} (v1: 0.183). "
              f"With v1's substring matcher: primary {old['primary']}, strict {old['strict']} ({old['strict changed']} pairs change strict status).\n")
    for f, t in (("family", "family"), ("second_relation", "second relation")):
        md.append(f"## Per {t}\n\n| {t} | candidates | primary | strict |\n|---|---|---|---|")
        for v, c in Counter(p[f] for p in C).most_common():
            k = [q for q in kept if q[f] == v]
            md.append(f"| {v} | {c} | {len(k)} | {sum(q['strict'] for q in k)} |")
        md.append("")
    bc = Counter(q[s]["bridge"] for q in kept if q["strict"] for s in "AB")
    md.append(f"## Bridges in the strict set ({len(bc)} different)\n\n" + ", ".join(f"{b} {c}" for b, c in bc.most_common()) + "\n")
    show = lambda x: repr(x).replace("|", "/").replace("\\n", " ")  # noqa: E731
    rng = random.Random(0)
    for lab, pool in (("strict", [x for x in rows if x[0]["id"] in K and x[2]["b"]]), ("primary, not strict", [x for x in rows if x[0]["id"] in K and not x[2]["b"]]),
                      ("rejected", [x for x in rows if x[0]["id"] not in K])):
        md.append(f"## 10 pairs: {lab} (seed 0)\n\n| id | prompt | expected | continuation | failed |\n|---|---|---|---|---|")
        for p, g, r, _ in rng.sample(pool, min(10, len(pool))):
            for s in "AB":
                for k, e in (("onehop", "bridge"), ("twohop", "answer")):
                    md.append(f"| {p['id']} | {p[s][k]} | {p[s][e]} | {show(g[k + s]['text'])} | {','.join(k_ for k_, v in r.items() if not v) or '-'} |")
        md.append("")
    open(f"{RUN}/verify.md", "w").write("\n".join(md) + "\n")
    print("\n".join(md)[:7000])
