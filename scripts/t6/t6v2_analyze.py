"""Analysis of runs/t6v2/SPEC.md. Pod python, CPU: T6_SET=v2 T6_HALF=all python t6v2_analyze.py
Reuses the v1 statistics (t6_analyze.py, t6_xanalyze.py) with pair masks. -> runs/t6v2/tables.md, results.json, examples.md"""
import json
import os
import random
import re
import sys
from collections import Counter

import torch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import t6_xanalyze as XA  # noqa: E402
from t6_common import RUN, SET, normal_form, pair_match  # noqa: E402

T = XA.T
assert SET != "v1"
P, LAY, ARMS, n = T.P, T.LAY, T.ARMS, T.n
strict = torch.tensor([p["strict"] for p in P])
allp = torch.ones(n, dtype=torch.bool)
cnt, cap = Counter(), torch.zeros(n, dtype=torch.bool)
for i in sorted((i for i in range(n) if P[i]["strict"]), key=lambda i: P[i]["id"]):   # at most 5 strict pairs per bridge, lowest ids first
    bs = [P[i][s]["bridge"] for s in "AB"]
    if all(cnt[b] < 5 for b in bs):
        cnt.update(bs); cap[i] = True


def words(t):
    return {normal_form(w) for w in re.findall(r"\w+", t)}


def leak(p):
    """a scorable token of either bridge is a word of the subject / a two-hop prompt, or of an answer of the pair."""
    nf = set(p["A"]["scorable_nfs"]) | set(p["B"]["scorable_nfs"])
    return bool(nf & set().union(*(words(x) for s in "AB" for x in [p[s]["twohop"], *p[s]["answer_aliases"]])))


noleak = torch.tensor([not leak(p) for p in P])
SETS = {"strict": strict, "strict, max 5 per bridge": cap, "strict, no bridge word in prompt or answer": strict & noleak, "not strict (rest of primary)": ~strict, "primary": allp}
comp = torch.tensor([pair_match(p, p["gen"][f"twohop{s}"], p[s]["answer_aliases"], True) for s in "AB" for p in P])   # per prompt, side A first
PROMPT = {"completed prompts": comp, "not completed prompts": ~comp}
bid = {}
BR = torch.cat([torch.tensor([bid.setdefault(p[s]["bridge"], len(bid)) for p in P]) for s in "AB"])     # needed bridge of each prompt


def p2(a, pos, mask):
    X, Y, C = [], [], []
    for s in "AB":
        o = T.OTHER[s]
        hn, ha = T.hitm(a, f"twohop{s}.{pos}.B{s}").clone(), T.hitm(a, f"twohop{o}.{pos}.B{s}").clone()
        drop = T.excluded(f"twohop{s}.{pos}", T.grp[s], 1) | T.excluded(f"twohop{o}.{pos}", T.grp[s], 1) | ~mask
        hn[drop] = float("nan"); ha[drop] = float("nan")
        X.append(hn); Y.append(ha); C.append(T.SUBJ)
    return torch.cat(X), torch.cat(Y), torch.cat(C)


def keep(u, pm):
    X, Y, C = (x.clone() for x in u)
    X[~pm] = float("nan"); Y[~pm] = float("nan")
    return X, Y, C


res, md = {}, []


def get(key, u):
    res[key] = r = T.contrast(*u)
    return r


cell = lambda r: f"{r['a']:.3f} | {r['b']:.3f} | {r['est']:+.3f} [{r['lo']:+.3f}, {r['hi']:+.3f}] | {r['n']}"  # noqa: E731
few = lambda m: 2 * int(m.sum()) < 20  # noqa: E731
md.append("## Pairs per set\n\n| set | pairs | prompts | different needed bridges |\n|---|---|---|---|")
for k, m in SETS.items():
    md.append(f"| {k} | {int(m.sum())} | {2 * int(m.sum())} | {len({p[s]['bridge'] for p, q in zip(P, m) if q for s in 'AB'})} |")
for k, m in SETS.items():
    md.append(f"\n## {k}: needed vs associated, any layer\n")
    if few(m):
        md.append("Fewer than 20 prompts: not reported.")
        continue
    md.append("| position | statistic | lens | needed | associated | difference [95% CI] | n |\n|" + "---|" * 7)
    for pos in ("desc", "last"):
        for st, fn in (("P1", lambda a: T.units(a, pos, 1, mask=m)), ("P2", lambda a: p2(a, pos, m))):
            for a in ARMS:
                md.append(f"| {pos} | {st} | {a} | {cell(get(f'{st}.{pos}.{a}.{k}', fn(a)))} |")
for k, pm in PROMPT.items():
    md.append(f"\n## {k} ({int(pm.sum())}): needed vs associated, any layer\n\n| position | statistic | lens | needed | associated | difference [95% CI] | n |\n|" + "---|" * 7)
    for pos in ("desc", "last"):
        for st, fn in (("P1", lambda a: T.units(a, pos, 1)), ("P2", lambda a: p2(a, pos, allp))):
            for a in ARMS:
                md.append(f"| {pos} | {st} | {a} | {cell(get(f'{st}.{pos}.{a}.{k}', keep(fn(a), pm)))} |")
md.append("\n## Strict minus not strict: difference of the two P1 values (independent bootstraps over subjects)\n\n| position | lens | strict P1 | not strict P1 | strict - not strict [95% CI] |\n|---|---|---|---|---|")


def bootd(a, pos, m, seed):
    N, O, C = T.units(a, pos, 1, mask=m)
    d = N - O; ok = ~d.isnan(); d, C = d[ok], C[ok]
    u, inv = torch.unique(C, return_inverse=True)
    s, c = torch.zeros(len(u)).index_add_(0, inv, d), torch.zeros(len(u)).index_add_(0, inv, torch.ones_like(d))
    idx = torch.randint(len(u), (2000, len(u)), generator=torch.Generator().manual_seed(seed))
    return d.mean().item(), s[idx].sum(1) / c[idx].sum(1)


for pos in ("desc", "last"):
    for a in ARMS:
        if few(strict) or few(~strict):
            continue
        (x, bx), (y, by) = bootd(a, pos, strict, 0), bootd(a, pos, ~strict, 1)
        q = (bx - by).sort().values
        res[f"contrast.{pos}.{a}"] = dict(est=x - y, lo=q[50].item(), hi=q[1949].item())
        md.append(f"| {pos} | {a} | {x:+.3f} | {y:+.3f} | {x - y:+.3f} [{q[50]:+.3f}, {q[1949]:+.3f}] |")
md.append("\n## Strict, intervals from resampling needed bridges instead of subjects (P1)\n\n| position | lens | needed | associated | difference [95% CI] | n |\n|" + "---|" * 6)
for pos in ("desc", "last"):
    for a in ARMS:
        N, O, _ = T.units(a, pos, 1, mask=strict)
        md.append(f"| {pos} | {a} | {cell(get(f'P1bridgeboot.{pos}.{a}', (N, O, BR)))} |")
for k in ("strict", "not strict (rest of primary)"):
    m = SETS[k]
    for pos in ("desc", "last"):
        md.append(f"\n## Per layer, {k}, {pos}: needed / associated / difference (P1)\n\n| lens | " + " | ".join(f"L{l}" for l in LAY) + " |\n|" + "---|" * (len(LAY) + 1))
        for a in ARMS:
            rs = [get(f"layer.{pos}.{a}.L{l}.{k}", T.units(a, pos, 1, layer=i, mask=m)) for i, l in enumerate(LAY)]
            md.append(f"| {a} | " + " | ".join(f"{r['a']:.2f} / {r['b']:.2f} / {r['est']:+.2f}" + (" *" if r["lo"] > 0 else "") for r in rs) + " |")
        md.append("\n\\* 95% interval above 0.")
md.append("\n## Strict, per family (P1): needed/associated: difference [95% CI] (n prompts)\n\n| family | pairs | position | " + " | ".join(ARMS) + " |\n|" + "---|" * (len(ARMS) + 3))
for fam, c in Counter(p["family"] for p in P if p["strict"]).most_common():
    m = strict & torch.tensor([p["family"] == fam for p in P])
    for pos in ("desc", "last"):
        rs = [get(f"fam.{fam}.{pos}.{a}", T.units(a, pos, 1, mask=m)) for a in ARMS]
        md.append(f"| {fam} | {c} | {pos} | " + " | ".join(f"{r['a']:.2f}/{r['b']:.2f}: {r['est']:+.2f} [{r['lo']:+.2f}, {r['hi']:+.2f}] ({r['n']})" for r in rs) + " |")
md.append("\n## Strict, top-5 next-token exclusion and distinctive tokens only (P1)\n\n| position | version | lens | needed | associated | difference [95% CI] | n |\n|" + "---|" * 7)
for pos in ("desc", "last"):
    for v, fn in (("top-5 exclusion", lambda a: T.units(a, pos, 5, mask=strict)), ("distinctive tokens", lambda a: XA.xunits(a, pos, "dist", mask=strict))):
        for a in ARMS:
            md.append(f"| {pos} | {v} | {a} | {cell(get(f'{v}.{pos}.{a}', fn(a)))} |")
md.append("\n## Baselines and upper bound (any layer, top-1 exclusion)\n\nUnrelated = a bridge of another pair of the same family (seed 0). Named = the bridge is written in the prompt, read at the last token.\n\n"
          "| set | lens | desc: needed / unrelated (n) | last: needed / unrelated (n) | mention prompt, either bridge | named prompt, own bridge |\n|" + "---|" * 6)
for k in ("strict", "not strict (rest of primary)"):
    for a in ARMS:
        r = {pos: get(f"shuf.{pos}.{a}.{k}", T.units(a, pos, 1, mask=SETS[k], other="shuf")) for pos in ("desc", "last")}
        v = []
        for nm, pre in (("mention", lambda s: "mention"), ("named", lambda s: f"named{s}")):
            x = []
            for s in "AB":
                t = T.hitm(a, f"{pre(s)}.last.B{s}").clone(); t[T.excluded(f"{pre(s)}.last", T.grp[s], 1) | ~SETS[k]] = float("nan"); x.append(t)
            x = torch.cat(x); x = x[~x.isnan()]
            res[f"{nm}.{a}.{k}"] = dict(rate=x.mean().item(), n=len(x)); v.append(f"{x.mean():.3f} (n={len(x)})")
        md.append(f"| {k} | {a} | " + " | ".join(f"{r[q]['a']:.3f} / {r[q]['b']:.3f} ({r[q]['n']})" for q in ("desc", "last")) + f" | {v[0]} | {v[1]} |")
json.dump(res, open(f"{RUN}/results.json", "w"), indent=1)
open(f"{RUN}/tables.md", "w").write("\n".join(md) + "\n")
print("\n".join(md))

# ---- 15 strict pairs, seed 0
idx = [i for i in range(n) if P[i]["strict"]]
idx = sorted(random.Random(0).sample(idx, min(15, len(idx))))
ex = [f"# Task 6, set {SET}: {len(idx)} strict pairs (seed 0), top-10 lists side by side\n",
      "Top-10 = best member token of each group. In brackets: rank of the needed bridge (N) and of the associated bridge (S). \"Fact: \" prefix not shown.\n"]
for i in idx:
    p = P[i]
    ex += [f"\n## {p['id']} {p['subject']} ({p['family']})\n", f"| | A: {p['A']['twohop']} | B: {p['B']['twohop']} |\n|---|---|---|",
           f"| bridge -> answer | {p['A']['bridge']} -> {p['A']['answer']} | {p['B']['bridge']} -> {p['B']['answer']} |",
           "| model writes | " + " | ".join(repr(p["gen"][f"twohop{s}"]).replace("\\n", " ").replace("|", "/") for s in "AB") + " |"]
    for pos in ("desc", "last"):
        for a in ("jpp", "A", "jpp+A", "jlens"):
            for l in (24, 28):
                li, c = LAY.index(l), []
                for s in "AB":
                    r = [int(T.rk[a][f"twohop{s}.{pos}.B{x}"][i, li]) for x in (s, T.OTHER[s])]
                    c.append(f"(N {r[0]}, S {r[1]}) " + ", ".join(XA.dec(t).replace("|", "/") for t in T.D["top10"][a][f"twohop{s}.{pos}"][i, li].tolist()))
                ex.append(f"| {pos} {a} L{l} | {c[0]} | {c[1]} |")
open(f"{RUN}/examples.md", "w").write("\n".join(ex) + "\n")
