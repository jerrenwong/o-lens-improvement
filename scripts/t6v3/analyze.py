"""Analysis of runs/t6v3/SPEC.md. Pod python (torch + tokenizer), CPU: T6_SET=v3 T6_HALF=all python scripts/t6v3/analyze.py
Same statistics as scripts/t6/t6_analyze.py and t6v2_analyze.py; check: on v2 it must give the numbers stored in runs/t6v2/results.json."""
import json, os, random, sys
from collections import Counter
import torch
sys.path.insert(0, "/workspace/o-lens-improvement/scripts/t6")
from t6_common import R, pair_match  # noqa: E402
ARMS, OTH, RUN, nan = ["jpp", "A", "jpp+A", "jlens"], {"A": "B", "B": "A"}, f"{R}/runs/t6v3", float("nan")


class DS:
    """prompt-level arrays, side A prompts first, then side B"""
    def __init__(s, path):
        D = s.D = torch.load(path, weights_only=False); s.P, s.L, s.n = D["pairs"], D["layers"], len(D["pairs"])
        s.G = {"A": D["groupA"], "B": D["groupB"], "shuf": D["group_shuf"]}
        s.strict = torch.tensor([p["strict"] for p in s.P] * 2)
        s.comp = torch.tensor([pair_match(p, p["gen"][f"twohop{x}"], p[x]["answer_aliases"], True) for x in "AB" for p in s.P])
        s.sub = [p["subject"].strip().lower() for p in s.P] * 2
        s.bri = [p[x]["bridge"] for x in "AB" for p in s.P]
        s.fam = [p["family"] for p in s.P] * 2; s.rel = [p["second_relation"] for p in s.P] * 2

    def hit(s, a, key, li=None):
        r = s.D["ranks"][a][key]; h = (r > 0) & (r <= 10)
        return (h.any(1) if li is None else h[:, li]).float()

    def ex(s, v, g): return (s.D["next_top1"][v][:, None] == s.G[g]).any(1)  # noqa: E704

    def two(s, a, pos, li=None, kind="assoc"):
        """needed hit and comparison hit per prompt; nan where either is excluded"""
        X, Y = [], []
        for x in "AB":
            o, v = OTH[x], f"twohop{x}.{pos}"
            n = s.hit(a, f"{v}.B{x}", li); dn = s.ex(v, x)
            if kind == "assoc": c, dc = s.hit(a, f"{v}.B{o}", li), s.ex(v, o)
            elif kind == "same": w = f"twohop{o}.{pos}"; c, dc = s.hit(a, f"{w}.B{x}", li), s.ex(w, x)
            elif kind == "shuf": c, dc = s.hit(a, f"{v}.Bshuf", li), s.ex(v, "shuf")
            elif kind == "short":
                w = f"short{x}.last"; c, dc = s.hit(a, f"{w}.B{x}", li), s.ex(w, x) | torch.tensor([s.D["short"][f"{i}{x}"] is None for i in range(s.n)])
            elif kind == "named": w = f"named{x}.last"; c, dc = s.hit(a, f"{w}.B{x}", li), s.ex(w, x)
            n, c = n.clone(), c.clone(); n[dn | dc] = nan; c[dn | dc] = nan
            X.append(n); Y.append(c)
        return torch.cat(X), torch.cat(Y)


def boot(x, y, cl, mask):
    ok = mask & ~(x - y).isnan(); x, y = x[ok], y[ok]; d = x - y
    ids = {}; c = torch.tensor([ids.setdefault(k, len(ids)) for k, m in zip(cl, ok.tolist()) if m], dtype=torch.long)
    if len(d) == 0: return dict(a=nan, b=nan, est=nan, lo=nan, hi=nan, n=0, cl=0)
    u = len(ids); s, k = torch.zeros(u).index_add_(0, c, d), torch.zeros(u).index_add_(0, c, torch.ones_like(d))
    idx = torch.randint(u, (2000, u), generator=torch.Generator().manual_seed(0))
    b = (s[idx].sum(1) / k[idx].sum(1)).sort().values
    return dict(a=x.mean().item(), b=y.mean().item(), est=d.mean().item(), lo=b[50].item(), hi=b[1949].item(), n=len(d), cl=u)


V3, V2 = DS(f"{R}/.hf27/t6v3/readout_all.pt"), DS(f"{R}/.hf27/t6v2/readout_all.pt")
L28 = V3.L.index(28)
old = json.load(open(f"{R}/runs/t6v2/results.json")); worst = 0
for a in ARMS:                                        # same code on v2 = the stored v2 numbers
    for pos in ("desc", "last"):
        for kind, st in (("assoc", "P1"), ("same", "P2")):
            for m, k in ((V2.comp, "completed prompts"), (V2.strict, "strict"), (~V2.comp, "not completed prompts")):
                r = boot(*V2.two(a, pos, None, kind), V2.sub, m); o = old[f"{st}.{pos}.{a}.{k}"]
                assert r["n"] == o["n"] and all(abs(r[q] - o[q]) < 1e-5 for q in ("a", "b", "est")), (a, pos, k, r, o)
                worst = max(worst, abs(r["lo"] - o["lo"]), abs(r["hi"] - o["hi"]))
print("v2 reproduced; largest difference of an interval end:", round(worst, 4))
res, md = {}, []
f = lambda r: f"{r['a']:.3f} / {r['b']:.3f} | {r['est']:+.3f} [{r['lo']:+.3f}, {r['hi']:+.3f}]"  # noqa: E731
K = {"K1": ("last", None, "last token, any layer"), "K2": ("last", L28, "last token, layer 28"), "K3": ("desc", None, "descriptor, any layer")}
kind_ = lambda s: torch.tensor(["starts with the letter" in r for r in s.rel])  # noqa: E731


def get(key, ds, a, pos, li, kind, m, cl="sub"):
    res[key] = r = boot(*ds.two(a, pos, li, kind), getattr(ds, cl), m); return r


UN = {"completed prompts (primary unit)": V3.comp, "strict pairs (co-primary)": V3.strict}
md.append("## Counts\n\n| | v2 | v3 |\n|---|---|---|")
for lab, fn in (("pairs kept (primary)", lambda d: d.n), ("prompts", lambda d: 2 * d.n), ("completed prompts", lambda d: int(d.comp.sum())), ("... in this many pairs", lambda d: len({x for x, c in zip(d.sub, d.comp) if c})),
                ("... with this many different needed bridges", lambda d: len({x for x, c in zip(d.bri, d.comp) if c})), ("strict pairs", lambda d: int(d.strict.sum()) // 2), ("not completed prompts", lambda d: int((~d.comp).sum()))):
    md.append(f"| {lab} | {fn(V2)} | {fn(V3)} |")
for u, m in UN.items():
    md.append(f"\n## Confirmatory: {u}\n\n| statistic | lens | needed / associated | difference [95% CI, subjects] | [95% CI, needed bridges] | n |\n|" + "---|" * 6)
    for k, (pos, li, lab) in K.items():
        for a in ARMS:
            r = get(f"{k}.{a}.{u}", V3, a, pos, li, "assoc", m); b = get(f"{k}.{a}.{u}.bridgeboot", V3, a, pos, li, "assoc", m, "bri")
            md.append(f"| {k} {lab} | {a} | {f(r)} | [{b['lo']:+.3f}, {b['hi']:+.3f}] | {r['n']} |")
SEC = {"completed": V3.comp, "strict": V3.strict, "not completed": ~V3.comp}
md.append("\n## Same bridge: on the prompt that needs it vs on the other prompt of its pair\n\n| statistic | prompts | lens | needed / same bridge elsewhere | difference [95% CI] | n |\n|" + "---|" * 6)
for k, (pos, li, lab) in K.items():
    for u in ("completed", "not completed"):
        for a in ARMS:
            r = get(f"{k}.same.{a}.{u}", V3, a, pos, li, "same", SEC[u]); md.append(f"| {k} | {u} | {a} | {f(r)} | {r['n']} |")
md.append("\n## Contrast: prompts whose chain is not completed (needed vs associated)\n\n| statistic | lens | needed / associated | difference [95% CI] | n |\n|" + "---|" * 5)
for k, (pos, li, lab) in K.items():
    for a in ARMS:
        r = get(f"{k}.{a}.not completed", V3, a, pos, li, "assoc", SEC["not completed"]); md.append(f"| {k} {lab} | {a} | {f(r)} | {r['n']} |")
md.append("\n## By kind of second hop, completed prompts\n\nletter = \"starts with the letter\"; fact = capital, language, currency, continent, chemical symbol, Spanish name.\n\n| statistic | second hop | lens | needed / associated | difference [95% CI] | same-bridge difference [95% CI] | n |\n|" + "---|" * 7)
for k, (pos, li, lab) in K.items():
    for nm, m in (("letter", kind_(V3)), ("fact", ~kind_(V3))):
        if int((m & V3.comp).sum()) < 20: md.append(f"| {k} | {nm} | fewer than 20 prompts | | | | {int((m & V3.comp).sum())} |"); continue
        for a in ARMS:
            r = get(f"{k}.{a}.completed.{nm}", V3, a, pos, li, "assoc", m & V3.comp); q = get(f"{k}.same.{a}.completed.{nm}", V3, a, pos, li, "same", m & V3.comp)
            md.append(f"| {k} | {nm} | {a} | {f(r)} | {q['est']:+.3f} [{q['lo']:+.3f}, {q['hi']:+.3f}] | {r['n']} |")
md.append("\n## Per family, completed prompts (needed/associated: difference [95% CI] (n)); families with at least 20 completed prompts\n\n| family | statistic | " + " | ".join(ARMS) + " |\n|" + "---|" * 6)
fc = Counter(x for x, c in zip(V3.fam, V3.comp) if c)
for fam, c in fc.most_common():
    if c < 20: continue
    m = V3.comp & torch.tensor([x == fam for x in V3.fam])
    for k in ("K1", "K3"):
        rs = [get(f"{k}.{a}.fam.{fam}", V3, a, K[k][0], K[k][1], "assoc", m) for a in ARMS]
        md.append(f"| {fam} | {k} | " + " | ".join(f"{r['a']:.2f}/{r['b']:.2f}: {r['est']:+.2f} [{r['lo']:+.2f}, {r['hi']:+.2f}] ({r['n']})" for r in rs) + " |")
md.append("\nSmaller families (completed prompts): " + ", ".join(f"{k} {v}" for k, v in fc.items() if v < 20) + ".")
top = fc.most_common(1)[0][0]; notop = torch.tensor([x != top for x in V3.fam])
md.append(f"\n## Completed prompts without the largest family ({top})\n\n| statistic | lens | needed / associated | difference [95% CI] | n |\n|" + "---|" * 5)
for k, (pos, li, lab) in K.items():
    for a in ARMS:
        r = get(f"{k}.{a}.no {top}", V3, a, pos, li, "assoc", V3.comp & notop); md.append(f"| {k} | {a} | {f(r)} | {r['n']} |")
import re  # noqa: E402
init = lambda t: re.sub(r"^the ", "", t, flags=re.I)[:1].upper()  # noqa: E731
copy = torch.tensor([len(p[x]["answer"]) == 1 and init(p["subject"]) == p[x]["answer"].upper() for x in "AB" for p in V3.P])
md.append(f"\n## Completed prompts without the {int((copy & V3.comp).sum())} whose answer letter is also the subject's first letter\n\n| statistic | lens | needed / associated | difference [95% CI] | n |\n|" + "---|" * 5)
for k, (pos, li, lab) in K.items():
    for a in ARMS:
        r = get(f"{k}.{a}.nocopy", V3, a, pos, li, "assoc", V3.comp & ~copy); md.append(f"| {k} | {a} | {f(r)} | {r['n']} |")
same = []
for x in "AB":
    for i, p in enumerate(V3.P):
        j = V3.D["short"][f"{i}{x}"]; same.append(bool(j) and V3.P[j[0]][j[1]]["answer"].lower() == p[x]["answer"].lower())
same = torch.tensor(same)
md.append(f"\n## Baselines and upper bound, completed prompts, last token, any layer\n\nUnrelated = another pair's bridge on the same prompt. Shortcut = the needed bridge on a prompt that names an unrelated bridge and asks the same second relation. "
          f"Shortcut, same answer = the {int((same & V3.comp).sum())} of these whose answer happens to be the same. Named = the needed bridge is written in the prompt.\n\n| lens | needed / unrelated | needed / shortcut: difference [95% CI] (n) | shortcut, same answer: needed / shortcut (n) | needed / named (n) |\n|" + "---|" * 5)
for a in ARMS:
    s, h, q, g = (get(f"base.{kk}.{a}", V3, a, "last", None, kd, mm) for kk, kd, mm in (("shuf", "shuf", V3.comp), ("short", "short", V3.comp), ("shortsame", "short", V3.comp & same), ("named", "named", V3.comp)))
    md.append(f"| {a} | {s['a']:.3f} / {s['b']:.3f} ({s['n']}) | {f(h).replace(' | ', ': ')} ({h['n']}) | {q['a']:.3f} / {q['b']:.3f} ({q['n']}) | {g['a']:.3f} / {g['b']:.3f} ({g['n']}) |")
md.append("\n## Per layer, completed prompts: needed / associated / difference (* = 95% interval above 0)\n\n| position | lens | " + " | ".join(f"L{l}" for l in V3.L) + " |\n|" + "---|" * (len(V3.L) + 2))
for pos in ("desc", "last"):
    for a in ARMS:
        rs = [get(f"layer.{pos}.{a}.L{l}", V3, a, pos, i, "assoc", V3.comp) for i, l in enumerate(V3.L)]
        md.append(f"| {pos} | {a} | " + " | ".join(f"{r['a']:.2f} / {r['b']:.2f} / {r['est']:+.2f}" + (" *" if r["lo"] > 0 else "") for r in rs) + " |")
md.append("\n## v2 (exploratory) and v3 (confirmation) side by side, and pooled\n\nPooled numbers include the exploratory set and are descriptive.\n\n| prompts | statistic | lens | v2: difference [95% CI] (n) | v3: difference [95% CI] (n) | pooled: difference [95% CI] (n) |\n|" + "---|" * 6)
g = lambda r: f"{r['a']:.3f} / {r['b']:.3f}, {r['est']:+.3f} [{r['lo']:+.3f}, {r['hi']:+.3f}] ({r['n']})"  # noqa: E731
for nm, at in (("completed", "comp"), ("strict", "strict")):
    for k, (pos, li, lab) in K.items():
        for a in ARMS:
            r2 = get(f"v2.{k}.{a}.{nm}", V2, a, pos, li, "assoc", getattr(V2, at)); r3 = get(f"v3.{k}.{a}.{nm}", V3, a, pos, li, "assoc", getattr(V3, at))
            (x2, y2), (x3, y3) = V2.two(a, pos, li), V3.two(a, pos, li)
            res[f"pooled.{k}.{a}.{nm}"] = rp = boot(torch.cat([x2, x3]), torch.cat([y2, y3]), V2.sub + V3.sub, torch.cat([getattr(V2, at), getattr(V3, at)]))
            md.append(f"| {nm} | {k} | {a} | {g(r2)} | {g(r3)} | {g(rp)} |")
json.dump(res, open(f"{RUN}/results.json", "w"), indent=1)
open(f"{RUN}/tables.md", "w").write("\n".join(md) + "\n"); print("\n".join(md))
# ---- examples: 15 strict pairs, seed 0
from transformers import AutoTokenizer  # noqa: E402
tok = AutoTokenizer.from_pretrained(V3.D["model"]); dec = lambda t: tok.decode([int(t)]).strip().replace("|", "/")  # noqa: E731
st = [i for i in range(V3.n) if V3.P[i]["strict"]]; ix = sorted(random.Random(0).sample(st, min(15, len(st))))
ex = [f"# Set v3: {len(ix)} strict pairs (seed 0), top-10 lists\n", "In brackets: rank of the needed bridge (N) and of the associated bridge (S). \"Fact: \" prefix not shown.\n"]
for i in ix:
    p = V3.P[i]
    ex += [f"\n## {p['id']} {p['subject']} ({p['family']})\n", f"| | A: {p['A']['twohop']} | B: {p['B']['twohop']} |\n|---|---|---|", f"| bridge -> answer | {p['A']['bridge']} -> {p['A']['answer']} | {p['B']['bridge']} -> {p['B']['answer']} |",
           "| model writes | " + " | ".join(repr(p["gen"][f"twohop{s}"]).replace("\\n", " ").replace("|", "/") for s in "AB") + " |"]
    for pos in ("desc", "last"):
        for a in ARMS:
            for l in (24, 28):
                li, c = V3.L.index(l), []
                for s in "AB":
                    r = [int(V3.D["ranks"][a][f"twohop{s}.{pos}.B{x}"][i, li]) for x in (s, OTH[s])]
                    c.append(f"(N {r[0]}, S {r[1]}) " + ", ".join(dec(t) for t in V3.D["top10"][a][f"twohop{s}.{pos}"][i, li]))
                ex.append(f"| {pos} {a} L{l} | {c[0]} | {c[1]} |")
open(f"{RUN}/examples.md", "w").write("\n".join(ex) + "\n")
