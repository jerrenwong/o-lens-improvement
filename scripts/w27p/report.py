"""w27p readout statistics (no judge, pure python), same definitions as scripts/w27/w27_proxies.py / w27_retain.py:
crowding, share of J++'s top-10 kept, gold-term hit / support (moral_rationale gold terms, model_multihop bridge),
example cells: the 3 moral_rationale items of w27_proxies (last position at L24..56 + middle position at L40) and
5 model_multihop cells where the bridge appears in the top-10 of some arm (L40/L48, most arms with a hit first).
  python3 scripts/w27p/report.py jpp jpp_A1 jpp_A4 jpp_P1 jpp_P1u jpp_P1c  -> runs/w27p/report.{md,json}"""
import json
import sys
from collections import Counter

sys.path.insert(0, "/workspace/o-lens-improvement/scripts/w27")
import w27_proxies as P  # noqa: E402

R = P.R
arms = sys.argv[1:]
out, md = {"crowd": {}, "keep": {}, "gold": {}, "examples": {}}, []
gold = {"moral_rationale": P.gold_moral(), "model_multihop": P.gold_multihop()}
data = {}
for f in P.FAMS:
    data[f] = {a: P.load(a, f) for a in arms}
    J = {(r["id"], r["layer"], r["pos"]): {t.strip().lower() for t in r["tokens"]} for rs in data[f]["jpp"].values() for r in rs}
    for a in arms:
        items = data[f][a]
        cr, kept, n = [], 0, 0
        for iid, rs in items.items():
            c = Counter(t.strip().lower() for r in rs for t in r["tokens"])
            cr.append(sum(v for _, v in c.most_common(10)) / max(1, sum(c.values())))
            for r in rs:
                kept += len(J[(iid, r["layer"], r["pos"])] & {t.strip().lower() for t in r["tokens"]}); n += 10
        out["crowd"].setdefault(f, {})[a] = sum(cr) / len(cr)
        out["keep"].setdefault(f, {})[a] = kept / n
        if f in gold:
            hit, sup, beat = [], [], []
            for iid, rs in items.items():
                gw, dws = gold[f].get(iid, (set(), []))
                dws = [dws] if isinstance(dws, set) else dws
                s = sum(any(P.match(t, gw) for t in r["tokens"]) for r in rs)
                d = max([sum(any(P.match(t, dw) for t in r["tokens"]) for r in rs) for dw in dws if dw] or [0])
                hit.append(s > 0); sup.append(s); beat.append(s > d)
            out["gold"].setdefault(f, {})[a] = (sum(hit) / len(hit), sum(sup) / len(sup), sum(beat) / len(beat))


def fmt(ts):
    return ", ".join(t.strip() or repr(t) for t in ts)


def cell(f, a, iid, p, l):
    return next((r for r in data[f][a].get(iid, []) if r["pos"] == p and r["layer"] == l), None)


md.append("## crowding (share of top-10 slots taken by the item's 10 most frequent tokens) / share of J++'s top-10 kept\n")
md.append("| family | " + " | ".join(arms) + " |\n|---|" + "---|" * len(arms))
for f in P.FAMS:
    md.append(f"| {f} | " + " | ".join(f"{out['crowd'][f][a]:.3f} / {out['keep'][f][a]:.2f}" for a in arms) + " |")
md.append("| mean | " + " | ".join(f"{sum(out['crowd'][f][a] for f in P.FAMS) / 10:.3f} / {sum(out['keep'][f][a] for f in P.FAMS) / 10:.2f}" for a in arms) + " |")
md.append("\n## gold-term proxy: hit share / mean support (cells per item) / share of items gold > best decoy\n")
md.append("| family | " + " | ".join(arms) + " |\n|---|" + "---|" * len(arms))
for f in gold:
    md.append(f"| {f} | " + " | ".join("%.2f / %.1f / %.2f" % out["gold"][f][a] for a in arms) + " |")

md.append("\n## moral_rationale example cells (items of w27_proxies; last position L24..56, middle position L40)\n")
f = "moral_rationale"
for iid in P.EX_ITEMS:
    rs = data[f]["jpp"].get(iid, [])
    if not rs:
        continue
    ps = sorted({r["pos"] for r in rs})
    pick = [(ps[-1], l) for l in (24, 32, 40, 48, 56)] + [(ps[len(ps) // 2], 40)]
    md.append(f"\n**{iid}**  gold words: {', '.join(sorted(gold[f].get(iid, (set(),))[0]))[:200]}\n")
    md.append("| pos (token) | L | " + " | ".join(arms) + " |\n|---|---|" + "---|" * len(arms))
    for p, l in pick:
        c0 = cell(f, "jpp", iid, p, l)
        md.append(f"| {p} ({c0['token']!r}) | {l} | " + " | ".join(fmt(cell(f, a, iid, p, l)["tokens"]) for a in arms) + " |")
        out["examples"].setdefault(iid, []).append(dict({a: cell(f, a, iid, p, l)["tokens"] for a in arms}, pos=p, layer=l))

md.append("\n## model_multihop cells where the bridge appears (L40/L48; cells ranked by the number of arms with a bridge hit)\n")
f = "model_multihop"
cand = []
for iid, rs in data[f]["jpp"].items():
    gw = gold[f].get(iid, (set(), []))[0]
    for r in rs:
        if r["layer"] not in (40, 48):
            continue
        hits = [a for a in arms if (c := cell(f, a, iid, r["pos"], r["layer"])) and any(P.match(t, gw) for t in c["tokens"])]
        if hits:
            cand.append((-len(hits), iid, r["pos"], r["layer"], r["token"], hits))
cand.sort()
seen, picked = set(), []
for c in cand:  # one cell per item, prefer cells where not every arm hits (more informative) after the top one
    if c[1] not in seen:
        seen.add(c[1]); picked.append(c)
    if len(picked) == 5:
        break
items = {it["id"]: it for it in json.load(open(f"{P.SRC}/model_specific/model_multihop/items.json"))["items"]}
for _, iid, p, l, tok, hits in picked:
    md.append(f"\n**{iid}** bridge `{items[iid]['bridge']}`, pos {p} ({tok!r}), L{l}; hit in: {', '.join(hits)}\n")
    md.append("| arm | top-10 |\n|---|---|")
    for a in arms:
        md.append(f"| {a} | {fmt(cell(f, a, iid, p, l)['tokens'])} |")
    out["examples"][f"{iid}@{p}/L{l}"] = {a: cell(f, a, iid, p, l)["tokens"] for a in arms}

open(f"{R}/runs/w27p/report.md", "w").write("\n".join(md) + "\n")
json.dump(out, open(f"{R}/runs/w27p/report.json", "w"), indent=1, ensure_ascii=False)
print("\n".join(md))
