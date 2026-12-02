"""th1 / experiment 4: the pre-specified analysis of runs/twohop/SPEC.md on .hf27/twohop/readout_<tag>.pt
(scripts/th1/hop_readout.py). CPU only.
Output runs/twohop/results_<tag>.md (tables) + results_<tag>.json + examples_<tag>.md (20 random S1 items, top-10 of
every lens at every layer).
Usage: python hop_analyze.py <tag> [--boot 2000]
"""
import argparse
import json
import random
import sys

import torch

R = "/workspace/o-lens-improvement"
ap = argparse.ArgumentParser()
ap.add_argument("tag")
ap.add_argument("--boot", type=int, default=2000)
ap.add_argument("--random_splits", action="store_true", help="SMOKE TEST ONLY: random correctness labels")
args = ap.parse_args()
D = torch.load(f"{R}/.hf27/twohop/readout_{args.tag}.pt", weights_only=False)
items, arms, LAY, rk = D["items"], D["arms"], D["layers"], D["ranks"]
n = len(items)
one = torch.tensor(D["gen"]["onehop"]["correct"])
two = torch.tensor(D["gen"]["twohop"]["correct"])
if args.random_splits:
    g = torch.Generator().manual_seed(0)
    one, two = torch.rand(n, generator=g) < 0.7, torch.rand(n, generator=g) < 0.5
SPL = {"S1": one & two, "S2": one & ~two, "S3": ~one}
prim = torch.tensor([it["bridge_single"] for it in items])
bridge = [it["bridge"] for it in items]
Bg = D["bridge_group"]


def hit(arm, key):
    """[n] float: hit@10 at any layer (nan where the prompt is absent or the bridge is the model's next token)."""
    r = rk[arm][key]
    h = ((r > 0) & (r <= 10)).any(1).float()
    v, pn = key.split(".")[:2]
    absent = (r < 0).all(1)
    nt = D["next_top1"].get(f"{v}.{pn}")
    if nt is not None and key.endswith(".B"):
        absent |= nt == Bg
    h[absent] = float("nan")
    return h


def per_layer(arm, key, m):
    r = rk[arm][key][m]
    ok = (r >= 0).all(1)
    return [((r[ok, j] > 0) & (r[ok, j] <= 10)).float().mean().item() for j in range(len(LAY))]


def boot_diff(a, b, m, paired=True):
    """mean(a - b) over items in mask m (paired, both non-nan) or mean(a[m]) - mean(b[m2]) if b is (vals, mask2);
    95% CI from a cluster bootstrap over bridge entities."""
    rng = random.Random(0)
    if paired:
        ok = m & ~a.isnan() & ~b.isnan()
        idx = torch.nonzero(ok)[:, 0].tolist()
        d = {i: (a[i] - b[i]).item() for i in idx}
        cl = {}
        for i in idx:
            cl.setdefault(bridge[i], []).append(i)
        keys = list(cl)
        est = sum(d.values()) / max(1, len(d))
        bs = []
        for _ in range(args.boot):
            s = [i for k in (rng.choice(keys) for _ in keys) for i in cl[k]]
            bs.append(sum(d[i] for i in s) / max(1, len(s)))
        bs.sort()
        return dict(est=est, lo=bs[int(0.025 * len(bs))] if bs else float("nan"),
                    hi=bs[int(0.975 * len(bs)) - 1] if bs else float("nan"), n=len(idx),
                    a=sum(a[i].item() for i in idx) / max(1, len(idx)), b=sum(b[i].item() for i in idx) / max(1, len(idx)))
    (bv, m2) = b
    i1 = torch.nonzero(m & ~a.isnan())[:, 0].tolist()
    i2 = torch.nonzero(m2 & ~bv.isnan())[:, 0].tolist()
    c1, c2 = {}, {}
    for i in i1:
        c1.setdefault(bridge[i], []).append(i)
    for i in i2:
        c2.setdefault(bridge[i], []).append(i)
    mean = lambda v, s: sum(v[i].item() for i in s) / max(1, len(s))  # noqa: E731
    est = mean(a, i1) - mean(bv, i2)
    bs = []
    k1, k2 = list(c1), list(c2)
    for _ in range(args.boot):
        s1 = [i for k in (rng.choice(k1) for _ in k1) for i in c1[k]] if k1 else []
        s2 = [i for k in (rng.choice(k2) for _ in k2) for i in c2[k]] if k2 else []
        bs.append(mean(a, s1) - mean(bv, s2))
    bs.sort()
    return dict(est=est, lo=bs[int(0.025 * len(bs))], hi=bs[int(0.975 * len(bs)) - 1], n=len(i1), n2=len(i2),
                a=mean(a, i1), b=mean(bv, i2))


def fmt(x):
    return f"{x['est']:+.3f} [{x['lo']:+.3f}, {x['hi']:+.3f}] ({x['a']:.3f} vs {x['b']:.3f}, n={x['n']})"


res, md = {}, []
md.append(f"# Two-hop bridge readouts ({args.tag}), analysis per runs/twohop/SPEC.md\n")
md.append(f"items {n} (primary {int(prim.sum())}); lam {D.get('lams')}; layers {LAY}\n")
md.append("| split | primary | secondary |\n|---|---|---|")
for s, m in SPL.items():
    md.append(f"| {s} | {int((m & prim).sum())} | {int((m & ~prim).sum())} |")
md.append(f"\ngeneration accuracy: one-hop {one.float().mean():.3f}, two-hop {two.float().mean():.3f}\n")
for setname, sm in (("primary", prim), ("secondary", ~prim)):
    for pos in ("last", "desc"):
        md.append(f"\n## {setname} set, {pos} token\n")
        md.append("| lens | P1 two-hop B - ctl_a B (S1) | P2 B - shuffled B' (S1) | S-a S1 - S3 | S-b B - ctl_d B (S1) | "
                  "S-c ctl_b B (S1) | P1 in S2 | P2 in S2 |\n|---|---|---|---|---|---|---|---|")
        for a in arms:
            h2 = hit(a, f"twohop.{pos}.B")
            hs = hit(a, f"twohop.{pos}.Bshuf")
            ha, hd, hb = hit(a, "ctl_a.last.B"), hit(a, "ctl_d.last.B"), hit(a, "ctl_b.last.B")
            S1, S2, S3 = (SPL[k] & sm for k in ("S1", "S2", "S3"))
            r = dict(P1=boot_diff(h2, ha, S1), P2=boot_diff(h2, hs, S1), Sa=boot_diff(h2, (h2, S3), S1, paired=False),
                     Sb=boot_diff(h2, hd, S1), Sc=hb[S1 & ~hb.isnan()].mean().item(),
                     P1_S2=boot_diff(h2, ha, S2), P2_S2=boot_diff(h2, hs, S2))
            res[f"{setname}.{pos}.{a}"] = r
            md.append(f"| {a} | {fmt(r['P1'])} | {fmt(r['P2'])} | {fmt(r['Sa'])} | {fmt(r['Sb'])} | {r['Sc']:.3f} | "
                      f"{fmt(r['P1_S2'])} | {fmt(r['P2_S2'])} |")
md.append("\n## per layer hit@10, primary set, S1, two-hop last token (bridge B / ctl_a B / shuffled B')\n")
md.append("| lens | " + " | ".join(f"L{l}" for l in LAY) + " |\n|" + "---|" * (len(LAY) + 1))
m1 = SPL["S1"] & prim
for a in arms:
    x, y, z = per_layer(a, "twohop.last.B", m1), per_layer(a, "ctl_a.last.B", m1), per_layer(a, "twohop.last.Bshuf", m1)
    md.append(f"| {a} | " + " | ".join(f"{p:.2f}/{q:.2f}/{s:.2f}" for p, q, s in zip(x, y, z)) + " |")
    res[f"layers.{a}"] = dict(B=x, ctl_a=y, shuf=z)
md.append("\n## sanity: ctl_a prompts, hit of their OWN bridge vs this item's bridge (primary, all splits)\n")
md.append("| lens | own bridge | this bridge |\n|---|---|---|")
for a in arms:
    o, t = hit(a, "ctl_a.last.Bctl"), hit(a, "ctl_a.last.B")
    md.append(f"| {a} | {o[prim & ~o.isnan()].mean():.3f} | {t[prim & ~t.isnan()].mean():.3f} |")
md.append("\n## per category, primary S1: n and hit (two-hop B, any layer) per lens\n")
cats = sorted({it["category"] for it in items})
md.append("| category | n | " + " | ".join(arms) + " |\n|" + "---|" * (len(arms) + 2))
for c in cats:
    mc = m1 & torch.tensor([it["category"] == c for it in items])
    if mc.sum() == 0:
        continue
    vals = []
    for a in arms:
        h = hit(a, "twohop.last.B")[mc]
        vals.append(f"{h[~h.isnan()].mean():.2f}" if (~h.isnan()).any() else "-")
    md.append(f"| {c} | {int(mc.sum())} | " + " | ".join(vals) + " |")
open(f"{R}/runs/twohop/results_{args.tag}.md", "w").write("\n".join(md) + "\n")
json.dump(res, open(f"{R}/runs/twohop/results_{args.tag}.json", "w"), indent=1)
# ---- 20 random S1 primary items: top-10 of every lens at every layer
sys.path.insert(0, f"{R}/scripts/ph1")
try:
    from transformers import AutoTokenizer
    tok = AutoTokenizer.from_pretrained(D["model"])
    dec = lambda i: tok.decode([int(i)]).strip()  # noqa: E731
except Exception as e:  # tokenizer not available offline: ids only
    print("tokenizer unavailable:", e)
    dec = str
idx = torch.nonzero(m1)[:, 0].tolist()
random.Random(0).shuffle(idx)
ex = [f"# 20 random S1 primary items ({args.tag}): top-10 (f4 groups) at the two-hop last token\n"]
for i in idx[:20]:
    it = items[i]
    ex.append(f"\n## {it['twohop']!r} -> bridge **{it['bridge']}**, answer {it['answer']}; model: "
              f"{D['gen']['twohop']['text'][i]!r}\n")
    for a in arms:
        for li, l in enumerate(LAY):
            ex.append(f"- {a} L{l}: " + ", ".join(dec(t) for t in D["top10"][a][i, li].tolist()))
open(f"{R}/runs/twohop/examples_{args.tag}.md", "w").write("\n".join(ex) + "\n")
print("\n".join(md[:12]))
print(f"saved runs/twohop/results_{args.tag}.md, results_{args.tag}.json, examples_{args.tag}.md")
