"""Post hoc 2 (asked for after the v3 results were known): first-letter control. GPU re-read of the two-hop prompts at the last token.
Decoys for a completed letter prompt: bridges of OTHER pairs of the same family and the same descriptor type (first_relation), sorted by pair id, one entry
per bridge name, no scorable token group shared with either bridge of this pair; first 3 with the needed bridge's initial / first 3 with another initial.
Prompts are run in the batches of t6_readout.py, so needed and associated ranks must equal the stored ones. Writes runs/t6v3/posthoc2.{md,json}."""
import json, os, sys, torch
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f"{HERE}/../t6")
import t6_readout as T  # noqa: E402  (also sets the paths)
from ph1_common import DEV, load_lens, load_map, emap, load_model, unit  # noqa: E402
src = open(f"{HERE}/analyze.py").read(); src = src[src.index('ARMS, OTH'):src.index("V3, V2 =")]
from t6_common import R, pair_match  # noqa: E402
exec(src)                                     # ARMS, OTH, RUN, DS, boot
torch.set_grad_enabled(False)
V3 = DS(f"{R}/.hf27/t6v3/readout_all.pt"); P, n, LAY = V3.P, V3.n, V3.L
SI = [(s, i) for s in "AB" for i in range(n)]                       # row order of DS
isl = torch.tensor(["starts with the letter" in r for r in V3.rel])
grp = lambda i, s: V3.G[s][i].tolist()  # noqa: E731
same, diff = {}, {}
order = sorted(range(n), key=lambda i: P[i]["id"])
for r, (s, i) in enumerate(SI):
    if not (isl[r] and V3.comp[r]): continue
    p, own = P[i], set(grp(i, "A")) | set(grp(i, "B")); seen = {p["A"]["bridge"].lower(), p["B"]["bridge"].lower()}; S, F = [], []
    for j in order:
        q = P[j]
        if j == i or q["family"] != p["family"]: continue
        for t in "AB":
            b = q[t]["bridge"].lower()
            if q[t]["first_relation"] != p[s]["first_relation"] or b in seen or set(grp(j, t)) & own: continue
            seen.add(b); (S if q[t]["answer"] == p[s]["answer"] else F).append((j, t))
    same[r], diff[r] = S[:3], F[:3]
model = load_model(T.M); tok = model.tokenizer; FLT = T.make_filters(model); gid = FLT.group_ids.to(DEV); G = int(gid.max()) + 1
excl = torch.zeros(model._lm_head.weight.shape[0], dtype=torch.bool, device=DEV); excl[FLT.excluded_ids.to(DEV)] = True
J, JPP, mp = load_lens(T.M, "J"), load_lens(T.M, "JPP"), load_map(T.AMAP, LAY)
Af = lambda h, l: unit(unit(emap(mp, h, l)) + unit(emap(mp, h, l)))  # noqa: E731
arm = {"jlens": lambda h, l: unit(h @ J[l].T), "jpp": lambda h, l: unit(h @ JPP[l].T), "A": Af, "jpp+A": lambda h, l: unit(h @ JPP[l].T) + 1.0 * Af(h, l)}
W = max(V3.G["A"].shape[1], V3.G["B"].shape[1]); pad = lambda g: (g + [g[0]] * W)[:W]  # noqa: E731
tgt = torch.zeros(2 * n, 8, W, dtype=torch.long)                    # needed, associated, 3 same-initial, 3 other-initial (filler = needed, never used)
use = torch.zeros(2 * n, 8, dtype=torch.bool)
for r, (s, i) in enumerate(SI):
    c = [(i, s), (i, OTH[s])] + (same.get(r, []) + [None] * 3)[:3] + (diff.get(r, []) + [None] * 3)[:3]
    for k, x in enumerate(c):
        tgt[r, k] = torch.tensor(pad(grp(*(x or (i, s))))); use[r, k] = x is not None
rk = {a: torch.zeros(2 * n, len(LAY), 8, dtype=torch.long) for a in ARMS}
for s in "AB":
    pr = [tok(p["prompts"][f"twohop{s}"], add_special_tokens=False).input_ids for p in P]; H = {l: torch.zeros(n, model.d_model, device=DEV) for l in LAY}; gs = {}
    for i, x in enumerate(pr): gs.setdefault(len(x), []).append(i)
    for L, idx in sorted(gs.items()):
        for b in range(0, len(idx), 32):
            bi = idx[b:b + 32]; rec = {}
            hk = [model.layers[l].register_forward_hook(lambda m, a_, o, l=l: rec.__setitem__(l, (o if torch.is_tensor(o) else o[0])[:, -1].float())) for l in LAY]
            model._hf_model(input_ids=torch.tensor([pr[i] for i in bi], device=DEV), use_cache=False); [h.remove() for h in hk]
            for l in LAY: H[l][torch.tensor(bi, device=DEV)] = rec[l]
    off = 0 if s == "A" else n
    for a in ARMS:
        for li, l in enumerate(LAY):
            V = arm[a](H[l], l)
            for b in range(0, n, 64):
                lg = model.unembed(V[b:b + 64]).float().masked_fill(excl, float("-inf"))
                gm = torch.full((lg.shape[0], G), float("-inf"), device=DEV).scatter_reduce(1, gid.expand_as(lg), lg, "amax", include_self=True)
                t = tgt[off + b:off + min(b + 64, n)].to(DEV)
                for k in range(8):
                    tv = gm.gather(1, t[:, k]).max(1).values; rk[a][off + b:off + min(b + 64, n), li, k] = ((gm > tv[:, None]).sum(1) + 1).clamp(max=32000).cpu()
nx = torch.cat([V3.D["next_top1"]["twohopA.last"], V3.D["next_top1"]["twohopB.last"]])
use &= ~(tgt == nx[:, None, None]).any(2)
eq = {}
for a in ARMS:
    old = torch.stack([torch.cat([V3.D["ranks"][a][f"twohop{s}.last.B{x}"] for s, x in (("A", y), ("B", OTH[y]))]) for y in "AB"], 2).long()
    eq[a] = ((old == rk[a][:, :, :2]).float().mean().item(), (((old > 0) & (old <= 10)) != (rk[a][:, :, :2] <= 10)).sum().item())
print("needed/associated ranks equal to stored (share, top-10 flips):", eq)
res, md = {"check": eq}, []
f = lambda r: f"{r['est']:+.3f} [{r['lo']:+.3f}, {r['hi']:+.3f}]"  # noqa: E731
let = isl & V3.comp; hs, hd = use[:, 2:5].any(1) & let, use[:, 5:8].any(1) & let
print("letter prompts", int(let.sum()), "same decoy >=1", int(hs.sum()), "n same", Counter(use[let][:, 2:5].sum(1).tolist()), "diff >=1", int(hd.sum()), Counter(use[let][:, 5:8].sum(1).tolist()))
print("families with a same-initial decoy", Counter(V3.fam[r] for r in range(2 * n) if hs[r])); print("subjects", len({V3.sub[r] for r in range(2 * n) if hs[r]}))
print("(b) letter pairs, same initials of the two bridges:", sum(P[i]["A"]["answer"] == P[i]["B"]["answer"] for r, (s, i) in enumerate(SI) if let[r]))
ini = torch.tensor([P[i][s]["bridge"][0].upper() == P[i][OTH[s]]["bridge"][0].upper() for s, i in SI])
print("(b) by spelling of the main names: letter", int((ini & let).sum()), "fact", int((ini & V3.comp & ~isl).sum()))
def table(m, title):
    md.append(f"\n**{title} (n {int(m.sum())})**\n\n| | lens | needed | associated | same-initial decoy | other-initial decoy | needed minus same-initial [subjects] | [needed bridges] | same-initial minus other-initial |\n|" + "---|" * 9)
    for nm, sl in (("any layer", slice(None)), ("layer 28", slice(len(LAY) - 1, None))):
        for a in ARMS:
            h = (rk[a][:, sl] <= 10).any(1).float(); mean = lambda lo, hi: (h[:, lo:hi] * use[:, lo:hi]).sum(1) / use[:, lo:hi].sum(1)  # noqa: E731,B023  nan if none
            S, F = mean(2, 5), mean(5, 8); r = boot(h[:, 0], S, V3.sub, m); b = boot(h[:, 0], S, V3.bri, m); d = boot(S, F, V3.sub, m)
            res[f"{title}|{nm}|{a}"] = dict(minus_same=r, bridge=b, same_minus_other=d, assoc=h[m, 1].mean().item())
            md.append(f"| {nm} | {a} | {r['a']:.3f} | {h[m, 1].mean():.3f} | {r['b']:.3f} | {F[m & ~F.isnan()].mean():.3f} | {f(r)} | [{b['lo']:+.3f}, {b['hi']:+.3f}] | {f(d)} |")
table(hs, "Completed letter prompts with at least one same-initial decoy")
table(let & ~hs, "The other completed letter prompts") if False else None
big = Counter(V3.fam[r] for r in range(2 * n) if hs[r])
md.append("\n**Per family, any layer: needed / same-initial decoy** (families with at least 20 such prompts)\n\n| family | n | " + " | ".join(ARMS) + " |\n|" + "---|" * 6)
for fam, c in big.most_common():
    if c < 20: continue
    m = hs & torch.tensor([x == fam for x in V3.fam]); cells = []
    for a in ARMS:
        h = (rk[a] <= 10).any(1).float(); S = (h[:, 2:5] * use[:, 2:5]).sum(1) / use[:, 2:5].sum(1); r = boot(h[:, 0], S, V3.sub, m); cells.append(f"{r['a']:.2f} / {r['b']:.2f}, {f(r)}")
    md.append(f"| {fam} | {c} | " + " | ".join(cells) + " |")
K = {"K1": ("last", None), "K2": ("last", LAY.index(28)), "K3": ("desc", None)}
fact = V3.comp & ~isl; chem = torch.tensor(["symbol" in x for x in V3.rel]); nc = fact & ~chem
print("facts", int(fact.sum()), "strict fact prompts", int((V3.strict & ~isl).sum()), "facts without symbols", int(nc.sum()), Counter(V3.rel[r] for r in range(2 * n) if nc[r]), "bridges", len({V3.bri[r] for r in range(2 * n) if fact[r]}))
for lab, m in (("Facts only: completed prompts", fact), ("Facts only: strict pairs", V3.strict & ~isl)) + ((("Facts without chemical symbols", nc),) if int(nc.sum()) >= 20 else ()):
    md.append(f"\n**{lab}**\n\n| statistic | lens | needed / associated | difference [subjects] | [needed bridges] | n |\n|" + "---|" * 6)
    for k, (pos, li) in K.items():
        for a in ARMS:
            r, b = boot(*V3.two(a, pos, li), V3.sub, m), boot(*V3.two(a, pos, li), V3.bri, m); res[f"{lab}|{k}|{a}"] = dict(subj=r, bridge=b)
            md.append(f"| {k} | {a} | {r['a']:.3f} / {r['b']:.3f} | {f(r)} | [{b['lo']:+.3f}, {b['hi']:+.3f}] | {r['n']} |")
json.dump(res, open(f"{RUN}/posthoc2.json", "w"), indent=1); open(f"{RUN}/posthoc2.md", "w").write("\n".join(md) + "\n"); print("\n".join(md))
torch.save(dict(ranks=rk, targets=tgt, use=use, same=same, diff=diff), f"{R}/.hf27/t6v3/posthoc2_letter.pt")
