"""t6 half B (runs/t6/SPEC_halfB.md). Pod python, CPU.
  python t6_halfB.py gate   half A re-read on this pod vs the 10 Dec half A read-out: every rate behind P1, P2, C3, C4
  python t6_halfB.py merge  readout_A + readout_B -> readout_AB.pt, same for x_ (pairs of A first)
  T6_HALF=AB python t6_halfB.py tables   runs/t6/results_halfB.md + .json; halves are masks, so A must equal the 10 Dec results.json"""
import json
import os
import sys

import torch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
mode, sys.argv = sys.argv[1], sys.argv[:1]
R = "/workspace/o-lens-improvement"
Q = f"{R}/.hf27/t6"

if mode == "gate":
    o, g = (dict(json.load(open(f"{R}/runs/t6/{d}results.json")), **json.load(open(f"{R}/runs/t6/{d}x_results.json"))) for d in ("", "halfAgate/"))
    print("| statistic | lens | 10 Dec needed / assoc (n) | re-read needed / assoc (n) | prompts different |\n|---|---|---|---|---|")
    worst = 0
    for lab, key in (("P1", "prim.k1.desc.{}"), ("P2", "S1.desc.{}"), ("C3", "X1.dist.desc.{}"), ("C4", "layer.desc.{}.L28")):
        for a in ("jpp", "A", "jpp+A", "jlens"):
            x, y = o[key.format(a)], g[key.format(a)]
            d = [round(y[k] * y["n"] - x[k] * x["n"]) for k in "ab"]
            worst = max(worst, abs(d[0]), abs(d[1]), abs(x["n"] - y["n"]))
            print(f"| {lab} | {a} | {x['a']:.3f} / {x['b']:.3f} ({x['n']}) | {y['a']:.3f} / {y['b']:.3f} ({y['n']}) | {d[0]:+d} / {d[1]:+d} |")
    A, B = (torch.load(f"{Q}/readout_{k}.pt", weights_only=False) for k in ("A", "Agate"))
    tot = flips = same = 0
    for a in ("jpp", "A", "jpp+A", "jlens"):
        for k, r in A["ranks"][a].items():
            s = B["ranks"][a][k]
            tot += r.numel(); same += int((r == s).sum()); flips += int((((r > 0) & (r <= 10)) != ((s > 0) & (s <= 10))).sum())
    print(f"\nall ranks (4 lenses, all prompts, positions, layers): {same} of {tot} identical; top-10 hits flipped: {flips}")
    print("worst difference in prompts:", worst, "-> GATE", "PASS" if worst <= 1 else "FAIL")
    sys.exit(0 if worst <= 1 else 3)

if mode == "merge":
    def cat(x, y):
        if x.dim() == 2 and x.shape[1] != y.shape[1]:            # padded group lists: pad by repeating the first entry
            K = max(x.shape[1], y.shape[1])
            x, y = (torch.cat([t, t[:, :1].expand(-1, K - t.shape[1])], 1) for t in (x, y))
        return torch.cat([x, y])

    def cd(x, y):
        return {k: cd(x[k], y[k]) if isinstance(x[k], dict) else cat(x[k], y[k]) for k in x}
    A, B = (torch.load(f"{Q}/readout_{k}.pt", weights_only=False) for k in "AB")
    D = dict(A, pairs=A["pairs"] + B["pairs"], check2=A["check2"] and B["check2"], **{k: cd(A[k], B[k]) for k in ("ranks", "next_top1", "next_top5", "top10")},
             **{k: cat(A[k], B[k]) for k in ("groupA", "groupB", "group_shuf")})
    torch.save(D, f"{Q}/readout_AB.pt")
    A, B = (torch.load(f"{Q}/x_{k}.pt", weights_only=False) for k in "AB")
    n = len(A["pairs"])
    sh = lambda d: {f"{int(k[:-1]) + n}{k[-1]}": v for k, v in d.items()}  # noqa: E731
    torch.save(dict(A, pairs=A["pairs"] + B["pairs"], ranks=cd(A["ranks"], B["ranks"]), split={**A["split"], **sh(B["split"])},
                    role_shuffle={**A["role_shuffle"], **sh(B["role_shuffle"])}, tokstr={**A["tokstr"], **B["tokstr"]}), f"{Q}/x_AB.pt")
    print("merged", len(D["pairs"]))
    sys.exit()

# ---- tables
assert mode == "tables" and os.environ.get("T6_HALF") == "AB"
import t6_xanalyze as XA  # noqa: E402
T = XA.T
half = [p["half"] for p in T.P]
MK = {"A": torch.tensor([h == "A" for h in half]), "B": torch.tensor([h == "B" for h in half]), "A+B": torch.ones(len(half), dtype=torch.bool)}
LAY, ARMS = T.LAY, T.ARMS
L28 = LAY.index(28)


def s1(a, pos, mask):
    X, Y, C = [], [], []
    for s in "AB":
        o = T.OTHER[s]
        hn, ha = T.hitm(a, f"twohop{s}.{pos}.B{s}").clone(), T.hitm(a, f"twohop{o}.{pos}.B{s}").clone()
        drop = T.excluded(f"twohop{s}.{pos}", T.grp[s], 1) | T.excluded(f"twohop{o}.{pos}", T.grp[s], 1) | ~mask
        hn[drop] = float("nan"); ha[drop] = float("nan")
        X.append(hn); Y.append(ha); C.append(T.SUBJ)
    return torch.cat(X), torch.cat(Y), torch.cat(C)


STAT = {"P1": lambda a, m, pos="desc": T.units(a, pos, 1, mask=m), "P2": lambda a, m, pos="desc": s1(a, pos, m),
        "C3": lambda a, m, pos="desc": XA.xunits(a, pos, "dist", mask=m), "C4": lambda a, m, pos="desc": T.units(a, pos, 1, layer=L28, mask=m)}
NAME = {"P1": "needed - associated, any layer", "P2": "same bridge, needed - associated prompt, any layer",
        "C3": "P1, distinctive (surname-like) tokens only", "C4": "P1 at layer 28 alone"}
OLD = dict(json.load(open(f"{R}/runs/t6/results.json")), **json.load(open(f"{R}/runs/t6/x_results.json")))
OK = {"P1": "prim.k1.desc.{}", "P2": "S1.desc.{}", "C3": "X1.dist.desc.{}", "C4": "layer.desc.{}.L28"}
res = {}


def get(k, fn, h):
    res[f"{k}.{h}"] = r = T.contrast(*fn(MK[h]))
    return r


cell = lambda r: f"{r['a']:.3f} / {r['b']:.3f} | {r['est']:+.3f} [{r['lo']:+.3f}, {r['hi']:+.3f}] | {r['n']}"  # noqa: E731
word = lambda r: "above 0" if r["lo"] > 0 else "below 0" if r["hi"] < 0 else "includes 0"  # noqa: E731
md = ["## Confirmatory statistics, descriptor's last token\n",
      "| statistic | lens | A: needed / assoc. | A: difference [95% CI] | A: n | B: needed / assoc. | B: difference [95% CI] | B: n | half B interval |\n|" + "---|" * 9]
for s in STAT:
    for a in ARMS:
        ra, rb = (get(f"{s}.desc.{a}", lambda m: STAT[s](a, m), h) for h in "AB")
        old = OLD[OK[s].format(a)]
        assert all(abs(ra[k] - old[k]) < 1e-6 for k in ("a", "b", "est", "lo", "hi", "n")), (s, a, ra, old)
        md.append(f"| {s} | {a} | {cell(ra)} | {cell(rb)} | {word(rb)} |")
md.append("\n## Pooled A + B (descriptive)\n\n| statistic | lens | needed / assoc. | difference [95% CI] | n |\n|" + "---|" * 5)
for s in STAT:
    for a in ARMS:
        md.append(f"| {s} | {a} | {cell(get(f'{s}.desc.{a}', lambda m: STAT[s](a, m), 'A+B'))} |")
md.append("\n## Per layer, descriptor, P1 (descriptive): needed / associated / difference\n\n| lens | half | " + " | ".join(f"L{l}" for l in LAY) + " |\n|" + "---|" * (len(LAY) + 2))
for a in ARMS:
    for h in "AB":
        rs = [get(f"layer.desc.{a}.L{l}", lambda m: T.units(a, "desc", 1, layer=i, mask=m), h) for i, l in enumerate(LAY)]
        md.append(f"| {a} | {h} | " + " | ".join(f"{r['a']:.2f} / {r['b']:.2f} / {r['est']:+.2f}" for r in rs) + " |")
md.append("\n## Last token of the prompt (descriptive)\n\n| statistic | lens | A: needed / assoc. | A: difference [95% CI] | A: n | B: needed / assoc. | B: difference [95% CI] | B: n |\n|" + "---|" * 8)
for s in ("P1", "C3", "C4"):
    for a in ARMS:
        md.append(f"| {s} | {a} | " + " | ".join(cell(get(f"{s}.last.{a}", lambda m: STAT[s](a, m, "last"), h)) for h in "AB") + " |")
md.append("\n## Baselines and upper bound (descriptive, any layer)\n\n| lens | half | needed vs shuffled bridge, descriptor | needed vs role-shuffled, descriptor | mention prompt, either bridge | bridge-named prompt, own bridge |\n|" + "---|" * 6)
for a in ARMS:
    for h in "AB":
        S = get(f"shuf.desc.{a}", lambda m: T.units(a, "desc", 1, mask=m, other="shuf"), h)
        Rr = get(f"role.desc.{a}", lambda m: XA.xunits(a, "desc", "role", mask=m), h)
        v = {}
        for nm, pre in (("mention", lambda s: "mention"), ("named", lambda s: f"named{s}")):
            x = []
            for s in "AB":
                t = T.hitm(a, f"{pre(s)}.last.B{s}").clone(); t[T.excluded(f"{pre(s)}.last", T.grp[s], 1) | ~MK[h]] = float("nan"); x.append(t)
            x = torch.cat(x); x = x[~x.isnan()]
            v[nm] = f"{x.mean():.3f} (n={len(x)})"; res[f"{nm}.{a}.{h}"] = dict(rate=x.mean().item(), n=len(x))
        md.append(f"| {a} | {h} | {S['a']:.3f} / {S['b']:.3f} (n={S['n']}) | {Rr['a']:.3f} / {Rr['b']:.3f} (n={Rr['n']}) | {v['mention']} | {v['named']} |")
json.dump(res, open(f"{R}/runs/t6/results_halfB.json", "w"), indent=1)
open(f"{R}/runs/t6/halfAB/tables.md", "w").write("\n".join(md) + "\n")
print("\n".join(md))
