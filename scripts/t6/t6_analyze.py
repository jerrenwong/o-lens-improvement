"""t6 analysis of runs/t6/SPEC.md on .hf27/t6/readout_A.pt (half A only). CPU (pod python: needs torch + tokenizer).
Output runs/t6/results.md, runs/t6/results.json, runs/t6/examples.md (20 pairs, seed 0; the reading section is
appended by hand afterwards)."""
import json
import os
import random
import sys

import torch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from t6_common import KEY, OUT, R, RAW, SET  # noqa: E402
os.makedirs(OUT, exist_ok=True)
LAB = f"half {KEY}" if SET == "v1" else f"set {SET}, {KEY} pairs"
D = torch.load(f"{RAW}/readout_{KEY}.pt", weights_only=False)
P, LAY, rk = D["pairs"], D["layers"], D["ranks"]
ARMS = ["jpp", "A", "jpp+A", "jlens"]
n = len(P)
gA, gB, gS = D["groupA"], D["groupB"], D["group_shuf"]
OTHER = {"A": "B", "B": "A"}
grp = {"A": gA, "B": gB}
BOOT = 2000


def hitm(arm, key, layer=None):
    r = rk[arm][key]
    if layer is None:
        return ((r > 0) & (r <= 10)).any(1).float()
    return ((r[:, layer] > 0) & (r[:, layer] <= 10)).float()


def excluded(vkey, g, k):
    """[n] bool: bridge group g is the model's top-1 (k=1) / among top-5 (k=5) next-token groups at vkey."""
    if k == 1:
        return (D["next_top1"][vkey][:, None] == g).any(1)
    return (D["next_top5"][vkey][:, :, None] == g[:, None, :]).any(2).any(1)


def boot(d, cl):
    """d [m] values (nan = dropped), cl [m] cluster ids -> est, lo, hi, n (cluster bootstrap, 2000, seed 0)."""
    ok = ~d.isnan()
    d, cl = d[ok], cl[ok]
    if len(d) == 0:
        return dict(est=float("nan"), lo=float("nan"), hi=float("nan"), n=0)
    u, inv = torch.unique(cl, return_inverse=True)
    s = torch.zeros(len(u)).index_add_(0, inv, d)
    c = torch.zeros(len(u)).index_add_(0, inv, torch.ones_like(d))
    g = torch.Generator().manual_seed(0)
    idx = torch.randint(len(u), (BOOT, len(u)), generator=g)
    bs = (s[idx].sum(1) / c[idx].sum(1)).sort().values
    return dict(est=d.mean().item(), lo=bs[int(0.025 * BOOT)].item(), hi=bs[int(0.975 * BOOT) - 1].item(), n=len(d))


_s = {}
SUBJ = torch.tensor([_s.setdefault(p["subject"].strip().lower(), len(_s)) for p in P])   # = arange(n) when subjects are unique


def units(arm, pos, k=1, layer=None, mask=None, other="assoc"):
    """Pooled over the two prompts: needed hit, other hit (assoc or shuffled), cluster ids; nan where excluded."""
    N, O, C = [], [], []
    for s in "AB":
        v = f"twohop{s}.{pos}"
        hn = hitm(arm, f"{v}.B{s}", layer)
        if other == "assoc":
            ho, go = hitm(arm, f"{v}.B{OTHER[s]}", layer), grp[OTHER[s]]
        else:
            ho, go = hitm(arm, f"{v}.Bshuf", layer), gS
        drop = excluded(v, grp[s], k) | excluded(v, go, k)
        if mask is not None:
            drop |= ~mask
        hn, ho = hn.clone(), ho.clone()
        hn[drop] = float("nan"); ho[drop] = float("nan")
        N.append(hn); O.append(ho); C.append(SUBJ)
    return torch.cat(N), torch.cat(O), torch.cat(C)


def contrast(a, b, c):
    r = boot(a - b, c)
    ok = ~(a - b).isnan()
    r.update(a=a[ok].mean().item() if ok.any() else float("nan"), b=b[ok].mean().item() if ok.any() else float("nan"))
    return r


def f(r):
    return f"{r['a']:.3f} | {r['b']:.3f} | {r['est']:+.3f} [{r['lo']:+.3f}, {r['hi']:+.3f}] | {r['n']}"


res, md = {}, []
md.append(f"# Task 6 results: crossed two-hop pairs, {LAB} (analysis of runs/t6/SPEC.md)\n")
md.append(f"Pairs ({LAB}): {n}; prompts {2 * n}. Layers {LAY}. Source: {RAW[len(R) + 1:]}/readout_{KEY}.pt; numbers also in results.json.\n")
md.append(f"Checks: 5 old TwoHopFact items, J++ ranks equal to readout_9b.pt: "
          f"{sum(c['equal'] for c in D['check1'])}/5; jpp + 0*A == jpp on every key: {D['check2']}.\n")
HDR = "| lens | needed | associated | needed - associated [95% CI] | n prompts |\n|---|---|---|---|---|"
for k in (1, 5):
    md.append(f"\n## {'PRIMARY: ' if k == 1 else ''}needed vs associated, any layer, top-{k} next-token exclusion\n")
    for pos in ("last", "desc"):
        md.append(f"\n### read position: {pos}\n\n{HDR}")
        for a in ARMS:
            r = contrast(*units(a, pos, k))
            res[f"prim.k{k}.{pos}.{a}"] = r
            md.append(f"| {a} | {f(r)} |")
md.append("\n## Per layer (top-1 exclusion): needed / associated / difference\n")
for pos in ("last", "desc"):
    md.append(f"\n### {pos}\n\n| lens | " + " | ".join(f"L{l}" for l in LAY) + " |\n|" + "---|" * (len(LAY) + 1))
    for a in ARMS:
        cells = []
        for li in range(len(LAY)):
            r = contrast(*units(a, pos, 1, layer=li))
            res[f"layer.{pos}.{a}.L{LAY[li]}"] = r
            cells.append(f"{r['a']:.2f} / {r['b']:.2f} / {r['est']:+.2f}")
        md.append(f"| {a} | " + " | ".join(cells) + " |")

# S1: same bridge needed vs only associated (unit = bridge)
md.append("\n## CO-PRIMARY S1. Same bridge, needed (its own prompt) vs only associated (the other prompt), any layer, top-1 exclusion\n")
for pos in ("last", "desc"):
    md.append(f"\n### {pos}\n\n| lens | bridge when needed | same bridge when associated | difference [95% CI] | n bridges |\n|---|---|---|---|---|")
    for a in ARMS:
        X, Y, Cc = [], [], []
        for s in "AB":
            o = OTHER[s]
            hn = hitm(a, f"twohop{s}.{pos}.B{s}").clone()
            ha = hitm(a, f"twohop{o}.{pos}.B{s}").clone()
            drop = excluded(f"twohop{s}.{pos}", grp[s], 1) | excluded(f"twohop{o}.{pos}", grp[s], 1)
            hn[drop] = float("nan"); ha[drop] = float("nan")
            X.append(hn); Y.append(ha); Cc.append(SUBJ)
        r = contrast(torch.cat(X), torch.cat(Y), torch.cat(Cc))
        res[f"S1.{pos}.{a}"] = r
        md.append(f"| {a} | {f(r)} |")

# S2: mention and named
md.append("\n## S2. Bridge hit on the mention prompt and on its own bridge-named prompt (last token, any layer, top-1 exclusion)\n")
md.append("| lens | mention: bridge A | mention: bridge B | mention: either bridge (pooled) | named (own bridge, pooled; upper bound) |\n|---|---|---|---|---|")
for a in ARMS:
    vals = {}
    for s in "AB":
        h = hitm(a, f"mention.last.B{s}").clone(); h[excluded("mention.last", grp[s], 1)] = float("nan")
        vals[f"m{s}"] = h
        h2 = hitm(a, f"named{s}.last.B{s}").clone(); h2[excluded(f"named{s}.last", grp[s], 1)] = float("nan")
        vals[f"n{s}"] = h2
    mm = torch.cat([vals["mA"], vals["mB"]]); nn = torch.cat([vals["nA"], vals["nB"]])
    nm = lambda t: f"{t[~t.isnan()].mean():.3f} (n={int((~t.isnan()).sum())})"  # noqa: E731
    res[f"S2.{a}"] = dict(mentionA=vals["mA"].nanmean().item(), mentionB=vals["mB"].nanmean().item(),
                         mention=mm.nanmean().item(), named=nn.nanmean().item())
    md.append(f"| {a} | {nm(vals['mA'])} | {nm(vals['mB'])} | {nm(mm)} | {nm(nn)} |")

# S3: shuffled
md.append("\n## S3. Shuffled-label baseline (a bridge of another pair of the same family), any layer, top-1 exclusion\n")
for pos in ("last", "desc"):
    md.append(f"\n### {pos}\n\n| lens | needed | shuffled | needed - shuffled [95% CI] | n |\n|---|---|---|---|---|")
    for a in ARMS:
        r = contrast(*units(a, pos, 1, other="shuf"))
        res[f"S3.{pos}.{a}"] = r
        md.append(f"| {a} | {f(r)} |")


def subset_table(title, keyf):
    md.append(f"\n## {title}: needed - associated, last token, any layer, top-1 exclusion\n")
    md.append("| subset | pairs | " + " | ".join(ARMS) + " |\n|" + "---|" * (len(ARMS) + 2))
    vals = sorted({keyf(p) for p in P}, key=lambda v: -sum(keyf(p) == v for p in P))
    for v in vals:
        m = torch.tensor([keyf(p) == v for p in P])
        cells = []
        for a in ARMS:
            r = contrast(*units(a, "last", 1, mask=m))
            res[f"{title}.{v}.{a}"] = r
            cells.append(f"{r['a']:.2f}/{r['b']:.2f}: {r['est']:+.2f} [{r['lo']:+.2f}, {r['hi']:+.2f}]")
        md.append(f"| {v} | {int(m.sum())} | " + " | ".join(cells) + " |")


md.append("\nCells: needed/associated: difference [95% CI].")
subset_table("per family", lambda p: p["family"])
subset_table("per second relation", lambda p: p["second_relation"])
subset_table("both bridges single-token", lambda p: "both single" if p["both_single"] else "not both single")
subset_table("confidence", lambda p: p["confidence"])
subset_table("strict subset", lambda p: "strict (both two-hop answers given)" if p["strict"] else "not strict")
for pos in ("desc",):
    pass
open(f"{OUT}/results.md", "w").write("\n".join(md) + "\n")
json.dump(res, open(f"{OUT}/results.json", "w"), indent=1)

# ---- examples
from transformers import AutoTokenizer  # noqa: E402
tok = AutoTokenizer.from_pretrained(D["model"])
dec = lambda i: tok.decode([int(i)]).strip()  # noqa: E731
idx = random.Random(0).sample(range(n), min(20, n))
ex = [f"# Task 6: {len(idx)} pairs of {LAB} (seed 0), the two prompts side by side\n",
      "Prompts are shown without the format prefix. Top-10 = f4 groups (best member token) at the last token, at the layer where the needed bridge ranks best for that "
      "lens. **[N]** = best-ranked scorable group of the needed bridge, _[S]_ = of the associated (the other prompt's bridge) group.\n"]
for i in idx:
    p = P[i]
    ex.append(f"\n## {p['id']} {p['subject']} ({p['family']}; {p['second_relation']}; {p['confidence']})\n")
    ex.append("| | prompt A | prompt B |\n|---|---|---|")
    ex.append(f"| prompt | {p['A']['twohop']} | {p['B']['twohop']} |")
    ex.append(f"| needed bridge / answer | {p['A']['bridge']} / {p['A']['answer']} | {p['B']['bridge']} / {p['B']['answer']} |")
    ex.append(f"| continuation | {p['gen']['twohopA']!r} | {p['gen']['twohopB']!r} |".replace("\\n", " "))
    ex.append(f"| model top-5 next | {', '.join(repr(t) for t in p['gen']['top5A'])} | "
              f"{', '.join(repr(t) for t in p['gen']['top5B'])} |".replace("\\n", "\\\\n"))
    for a in ("jpp", "A"):
        cells = []
        for s in "AB":
            r = rk[a][f"twohop{s}.last.B{s}"][i]
            li = int(r.float().argmin())
            ro = rk[a][f"twohop{s}.last.B{OTHER[s]}"][i, li]
            ids = D["top10"][a][f"twohop{s}.last"][i, li].tolist()
            # gid of each top token is not stored; mark by rank position instead
            words = []
            for j, t in enumerate(ids):
                w = dec(t)
                if j + 1 == int(r[li]):
                    w = f"**{w} [N]**"
                elif j + 1 == int(ro):
                    w = f"_{w} [S]_"
                words.append(w)
            cells.append(f"L{LAY[li]} (N rank {int(r[li])}, S rank {int(ro)}): " + ", ".join(words))
        ex.append(f"| {a} top-10 | {cells[0]} | {cells[1]} |")
open(f"{OUT}/examples.md", "w").write("\n".join(ex) + "\n")
print("\n".join(md[:30]))
