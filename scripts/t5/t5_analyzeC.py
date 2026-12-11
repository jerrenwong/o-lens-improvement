"""t5 set C analysis (rules: probes/t5_setC_v1_README.md "Frozen"; hub python3, stdlib only) on runs/t5/setC_top10.json.
A position "has" a group set if any of its groups is in the top 10 at any layer. Positions are token indices >= 3.
Writes runs/t5/setC.md, runs/t5/examples_C.md."""
import json

R = "/workspace/o-lens-improvement"
D = json.load(open(f"{R}/runs/t5/setC_top10.json"))
SC = {x["id"]: x for x in json.load(open(f"{R}/probes/t5_setC_v1.json"))["items"]}


def keep(it, key, words):
    """Drop fragment groups (first token shorter than 4 letters/digits and not the whole word, e.g. ' IC' of Iceland)."""
    seen = {}
    for c in it["top10"].values():
        for pos in c:
            for lay in pos:
                for g, s in lay:
                    seen.setdefault(g, s)
    ws = {w.lower() for w in words}
    ok = lambda s: sum(ch.isalnum() for ch in s) >= 4 or s.strip().lower() in ws  # noqa: E731
    it[key] = [g for g in it[key] if g not in seen or ok(seen[g])]


for it in D["items"]:
    keep(it, "Xg", SC[it["id"]]["X"]); keep(it, "BGg", SC[it["id"]]["background"])
CONF = D["configs"]
PAIRS = [("a1_raw", "a1_al1", "a1_al0.5"), ("a2_raw", "a2_al1", "a2_al0.5"), ("a3_raw", "a3_al1", "a3_al0.5"), ("a3_raw", "a4_al1", "a4_al0.5")]
ARMN = ["arm 1 J++", "arm 2 A-lens", "arm 3 J++ + A (A centred)", "arm 4 J++ + A (both centred)"]


def stats(it, conf):
    tops, f = it["top10"][conf], it["first"]
    X, BG = set(it["Xg"]), set(it["BGg"])
    has = lambda pi, S: any(g in S for lay in tops[pi] for g, _ in lay)  # noqa: E731
    P = len(tops)
    xs = [has(pi, X) for pi in range(P)]
    T, E = it["T"] - f, (it["E"] - f) if it["E"] is not None else None
    first = next((pi for pi in range(P) if xs[pi]), None)
    rep = []
    for pi in range(1, P):
        for li in range(len(tops[pi])):
            a, b = {g for g, _ in tops[pi][li]}, {g for g, _ in tops[pi - 1][li]}
            rep.append(len(a & b) / 10)
    s = dict(first_rel_T=None if first is None else first - T, at_T=xs[T] if 0 <= T < P else None,
             rep=sum(rep) / len(rep), bg=sum(has(pi, BG) for pi in range(P)) / P)
    if it["cls"] == "surprise":
        s["early"] = sum(xs[:max(T, 0)])
    else:
        e0 = max(E, 0)
        s["first_rel_E"] = None if first is None else first - E
        s["inferE"] = sum(xs[e0:max(T, 0)])
        s["inferE_of"] = max(T, 0) - e0
    return s


md = ["# t5 set C: 12 transcripts, every token (rules in probes/t5_setC_v1_README.md)\n",
      "Cells raw | centred alpha 1 | centred alpha 0.5. first = first position with X in the top 10 (any layer) minus T "
      "(inferable: also minus E); atT = X in the top 10 at T; early = surprise: positions before T with X (false early hits); "
      "inferE = inferable: positions in [E, T) with X (more is better); rep = share of top-10 slots repeated from the previous "
      "position (per layer, mean); bg = share of positions with a background word in the top 10.\n"]
summ = {}
for ai, (r, c1, c5) in enumerate(PAIRS):
    md.append(f"\n## {ARMN[ai]}\n\n| item | class | first-T | first-E | atT | early / inferE | rep | bg |\n|---|---|---|---|---|---|---|---|")
    for it in D["items"]:
        S = [stats(it, c) for c in (r, c1, c5)]
        j = lambda k: " / ".join("-" if s.get(k) is None else (f"{s[k]:.2f}" if isinstance(s[k], float) else str(s[k])) for s in S)  # noqa: E731
        ei = j("early") if it["cls"] == "surprise" else j("inferE") + f" (of {S[0]['inferE_of']})"
        md.append(f"| {it['id']} | {it['cls']} | {j('first_rel_T')} | {j('first_rel_E')} | {j('at_T')} | {ei} | {j('rep')} | {j('bg')} |")
        for cls in ("surprise", "inferable"):
            if it["cls"] != cls:
                continue
            for k, s in zip(("raw", "al1", "al0.5"), S):
                d = summ.setdefault((ai, cls, k), dict(n=0, atT=0, early=0, inferE=0, before_T=0, none=0, rep=0.0, bg=0.0))
                d["n"] += 1; d["atT"] += bool(s["at_T"]); d["rep"] += s["rep"]; d["bg"] += s["bg"]
                d["early"] += s.get("early", 0); d["inferE"] += s.get("inferE", 0)
                d["none"] += s["first_rel_T"] is None
                d["before_T"] += s["first_rel_T"] is not None and s["first_rel_T"] < 0
md.append("\n## Class summaries (counts; rep / bg are means over transcripts)\n\n| arm | class | config | n | X at T | X first before T | X never | false early hits (surprise) / early inference hits (inferable), positions | rep | bg |\n|---|---|---|---|---|---|---|---|---|---|")
for (ai, cls, k), d in sorted(summ.items()):
    md.append(f"| {ARMN[ai]} | {cls} | {k} | {d['n']} | {d['atT']} | {d['before_T']} | {d['none']} | "
              f"{d['early'] if cls == 'surprise' else d['inferE']} | {d['rep'] / d['n']:.2f} | {d['bg'] / d['n']:.2f} |")
open(f"{R}/runs/t5/setC.md", "w").write("\n".join(md) + "\n")
json.dump({f"{ARMN[a]}|{c}|{k}": v for (a, c, k), v in summ.items()}, open(f"{R}/runs/t5/setC.json", "w"), indent=0)

# examples: lists at T-2 .. T+2, raw beside centred (alpha 1), layer 20 and the union-by-vote over layers
L = ["# t5 set C examples: top-10 lists at T-2 .. T+2, raw beside centred (alpha 1)\n",
     "Each cell: the 10 most frequent tokens over the 7 layers' top-10 lists (ties by first layer). X words in **bold**, background words in _italics_.\n"]


def agg(lists, X, BG):
    cnt, seen = {}, {}
    for li, lay in enumerate(lists):
        for j, (g, s) in enumerate(lay):
            cnt[g] = cnt.get(g, 0) + 1; seen.setdefault(g, (li, j, s))
    top = sorted(cnt, key=lambda g: (-cnt[g], seen[g][:2]))[:10]
    out = []
    for g in top:
        s = seen[g][2].strip().replace("|", "/") or repr(seen[g][2])
        out.append(f"**{s}**" if g in X else f"_{s}_" if g in BG else s)
    return ", ".join(out)


for it in D["items"]:
    f = it["first"]
    L.append(f"\n## {it['id']} ({it['cls']}); T = {it['tokens'][it['T']]!r} at {it['T']}" + (f", E = {it['tokens'][it['E']]!r} at {it['E']}" if it["E"] is not None else ""))
    for ai, (r, c1, _) in enumerate(PAIRS):
        L.append(f"\n### {ARMN[ai]}\n\n| pos | token | raw | centred a=1 |\n|---|---|---|---|")
        for p in range(it["T"] - 2, it["T"] + 3):
            if p - f < 0 or p - f >= len(it["top10"][r]):
                continue
            X, BG = set(it["Xg"]), set(it["BGg"])
            L.append(f"| {p - it['T']:+d} | {it['tokens'][p]!r} | {agg(it['top10'][r][p - f], X, BG)} | {agg(it['top10'][c1][p - f], X, BG)} |")
open(f"{R}/runs/t5/examples_C.md", "w").write("\n".join(L) + "\n")
print("\n".join(md[-30:]))
