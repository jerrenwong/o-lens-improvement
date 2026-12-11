"""t5 set B analysis (runs/t5/SPEC.md) on .hf27/t5/readout_B.pt: t6 P1 (needed - associated, any layer, top-1
next-token exclusion, cluster bootstrap over subjects 2,000 seed 0) and P2, raw vs centred, plus the paired difference
(centred gap - raw gap, same bootstrap). Pod python (torch). Writes runs/t5/setB.md, runs/t5/setB.json."""
import json

import torch

R = "/workspace/o-lens-improvement"
D = torch.load(f"{R}/.hf27/t5/readout_B.pt", weights_only=False)
rk, n = D["ranks"], len(D["pairs"])
grp = {"A": D["groupA"], "B": D["groupB"]}
OTHER = {"A": "B", "B": "A"}
SUBJ = torch.arange(n)
BOOT = 2000


def hitm(arm, key):
    r = rk[arm][key]
    return ((r > 0) & (r <= 10)).any(1).float()


def excluded(v, g):
    return (D["next_top1"][v][:, None] == g).any(1)


def boot(d, cl):
    ok = ~d.isnan(); d, cl = d[ok], cl[ok]
    u, inv = torch.unique(cl, return_inverse=True)
    s = torch.zeros(len(u)).index_add_(0, inv, d); c = torch.zeros(len(u)).index_add_(0, inv, torch.ones_like(d))
    g = torch.Generator().manual_seed(0)
    idx = torch.randint(len(u), (BOOT, len(u)), generator=g)
    bs = (s[idx].sum(1) / c[idx].sum(1)).sort().values
    return dict(est=d.mean().item(), lo=bs[int(0.025 * BOOT)].item(), hi=bs[int(0.975 * BOOT) - 1].item(), n=len(d))


def p1(arm, pos):
    N, O, C = [], [], []
    for s in "AB":
        v = f"twohop{s}.{pos}"
        hn, ho = hitm(arm, f"{v}.B{s}").clone(), hitm(arm, f"{v}.B{OTHER[s]}").clone()
        drop = excluded(v, grp[s]) | excluded(v, grp[OTHER[s]])
        hn[drop] = float("nan"); ho[drop] = float("nan")
        N.append(hn); O.append(ho); C.append(SUBJ)
    return torch.cat(N), torch.cat(O), torch.cat(C)


def p2(arm, pos):
    X, Y, C = [], [], []
    for s in "AB":
        o = OTHER[s]
        hn, ha = hitm(arm, f"twohop{s}.{pos}.B{s}").clone(), hitm(arm, f"twohop{o}.{pos}.B{s}").clone()
        drop = excluded(f"twohop{s}.{pos}", grp[s]) | excluded(f"twohop{o}.{pos}", grp[s])
        hn[drop] = float("nan"); ha[drop] = float("nan")
        X.append(hn); Y.append(ha); C.append(SUBJ)
    return torch.cat(X), torch.cat(Y), torch.cat(C)


def raw_of(arm):
    a = int(arm[1])
    return f"a{min(a, 3)}_raw"


f = lambda r: f"{r['est']:+.3f} [{r['lo']:+.3f}, {r['hi']:+.3f}]"  # noqa: E731
res, md = {}, ["# t5 set B: two-hop pairs half A (Task 6 set), raw vs centred\n",
               f"Pairs {n}, prompts {2 * n}. Not centred (< 2 earlier tokens): {D['not_centred']}. Raw = t6 check: {D['check']}.\n"]
for stat, fn in (("P1 needed - associated (unit = prompt)", p1), ("P2 same bridge needed - associated (unit = bridge)", p2)):
    md.append(f"\n## {stat}; any layer, top-1 exclusion\n")
    for pos in ("desc", "last"):
        md.append(f"\n### {pos}\n\n| config | needed | associated | gap [95% CI] | centred gap - raw gap [95% CI] | n |\n|---|---|---|---|---|---|")
        for arm in D["arms"]:
            a, b, c = fn(arm, pos)
            r = boot(a - b, c)
            ok = ~(a - b).isnan()
            line = f"| {arm} | {a[ok].mean():.3f} | {b[ok].mean():.3f} | {f(r)} | "
            if "raw" not in arm:
                a0, b0, _ = fn(raw_of(arm), pos)
                dd = boot((a - b) - (a0 - b0), c)
                line += f(dd)
                res[f"{stat[:2]}.{pos}.{arm}.dgap"] = dd
            md.append(line + f" | {r['n']} |")
            res[f"{stat[:2]}.{pos}.{arm}"] = dict(r, needed=a[ok].mean().item(), assoc=b[ok].mean().item())
open(f"{R}/runs/t5/setB.md", "w").write("\n".join(md) + "\n")
json.dump(res, open(f"{R}/runs/t5/setB.json", "w"), indent=0)
print("\n".join(md))
