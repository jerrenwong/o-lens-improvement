"""t6 step 3: lens read-outs on HALF A of probes/twohop_pairs_v1.json (runs/t6/SPEC.md). GPU pod.
Code reused from scripts/th1/hop_readout.py (make_ctx, residual hooks, group ranks under filter f4).
Prompts per pair: twohopA, twohopB (read at last token and descriptor's last token), mention, namedA, namedB (last).
Lenses: jlens unit(J h); jpp unit(J++ h); A unit(unit(m(h)) + unit(m(h))) with m = the U CE 98k map in both slots;
        jpp+A unit(J++ h) + 1 * A(h). Check arm jpp+A@0 (lam 0) must equal jpp.
Targets: scorable groups of bridge A, of bridge B (rank = best rank over the set), of a shuffled bridge (another pair of the same family, seed 0).
Also: model next-token top-1 and top-5 f4 groups at each read position; top-10 group-best ids at twohop last/desc.
Checks: (1) 5 old TwoHopFact items (first 5 of .hf27/twohop/items_9b.json), run in the exact batches of the earlier run:
J++ twohop.last.B ranks must equal .hf27/twohop/readout_9b.pt. (2) jpp+A@0 == jpp everywhere.
Output .hf27/t6/readout_A.pt. Usage: python t6_readout.py [--limit N]"""
import argparse
import importlib.util
import json
import os
import random
import sys
import time

import torch

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, f"{HERE}/../ph1")
sys.path.insert(0, HERE)
from ph1_common import DEV, LAYERS, P_, R, load_lens, load_map, emap, load_model, log, unit  # noqa: E402
from t6_common import KEY, RAW, SET, load_pairs  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--limit", type=int, default=0)
ap.add_argument("--bs", type=int, default=32)
args = ap.parse_args()
torch.set_grad_enabled(False)
M = "Qwen/Qwen3.5-9B"
LAY = LAYERS["9b"]
BENCH = "artifacts/bench/qwen3.5-9b.pt"
AMAP = ".hf27/w9/maps/E_9b_spec_lin_ce_98k.pt"


def make_filters(model):
    """= hop_readout.make_ctx, f4 part only."""
    fs = importlib.util.spec_from_file_location("w1_filters", f"{R}/auto/filters.py")
    fm = importlib.util.module_from_spec(fs); fs.loader.exec_module(fm); sys.modules["w1_filters"] = fm
    from olens.readout import Bench
    V = model._lm_head.weight.shape[0]
    FL = fm.Filters(model.tokenizer, V, [Bench.load(P_(BENCH))])
    return FL.apply("f4")


def main():
    pairs = load_pairs()
    if args.limit:
        pairs = pairs[:args.limit]
    n = len(pairs)
    model = load_model(M)
    tok = model.tokenizer
    enc = lambda s: tok(s, add_special_tokens=False).input_ids  # noqa: E731
    FLT = make_filters(model)
    gid = FLT.group_ids.to(DEV)
    G = int(gid.max()) + 1
    excl = torch.zeros(model._lm_head.weight.shape[0], dtype=torch.bool, device=DEV)
    excl[FLT.excluded_ids.to(DEV)] = True
    J, JPP = load_lens(M, "J"), load_lens(M, "JPP")
    mp = load_map(AMAP, LAY)
    Af = lambda h, l: unit(unit(emap(mp, h, l)) + unit(emap(mp, h, l)))  # noqa: E731
    arms = {"jlens": lambda h, l: unit(h @ J[l].T), "jpp": lambda h, l: unit(h @ JPP[l].T), "A": Af,
            "jpp+A": lambda h, l: unit(h @ JPP[l].T) + 1.0 * Af(h, l),
            "jpp+A@0": lambda h, l: unit(h @ JPP[l].T) + 0.0 * Af(h, l)}
    log(f"[t6 readout] {n} pairs (set key {KEY}), layers {LAY}, {G} groups, arms {list(arms)}")

    def residuals(prompts, pos_of):
        """= hop_readout.residuals, plus top-5 next-token groups."""
        m = len(prompts)
        npos = len(pos_of(0, enc(prompts[0])))
        H = {l: torch.zeros(m, npos, model.d_model, device=DEV) for l in LAY}
        nxt = torch.full((m, npos), -1, dtype=torch.long)
        nxt5 = torch.full((m, npos, 5), -1, dtype=torch.long)
        ids = [enc(p) for p in prompts]
        groups = {}
        for i, s in enumerate(ids):
            groups.setdefault(len(s), []).append(i)
        for L, idx in sorted(groups.items()):
            for b0 in range(0, len(idx), args.bs):
                bi = idx[b0:b0 + args.bs]
                x = torch.tensor([ids[i] for i in bi], device=DEV)
                pp = torch.tensor([pos_of(i, ids[i]) for i in bi], device=DEV)
                rec = {}

                def mk(l):
                    def hook(mod, inp, oo):
                        hs = oo if torch.is_tensor(oo) else oo[0]
                        rec[l] = hs[torch.arange(len(bi), device=DEV)[:, None], pp].float()
                    return hook
                hk = [model.layers[l].register_forward_hook(mk(l)) for l in LAY]
                try:
                    lg = model._hf_model(input_ids=x, use_cache=False).logits
                finally:
                    for h in hk:
                        h.remove()
                lg = lg[torch.arange(len(bi), device=DEV)[:, None], pp].float().masked_fill(excl, float("-inf"))
                bt = torch.tensor(bi, device=DEV)
                for l in LAY:
                    H[l][bt] = rec[l]
                nxt[torch.tensor(bi)] = gid[lg.argmax(-1)].cpu()
                nxt5[torch.tensor(bi)] = gid[lg.topk(5, -1).indices].cpu()
        return H, nxt, nxt5

    def ranks_of(V, targets):
        """= hop_readout.ranks_of: rank of each target group (1 + groups with a higher best logit), top-10 group ids."""
        out = {k: [] for k in targets}
        top = []
        for b0 in range(0, V.shape[0], 64):
            lg = model.unembed(V[b0:b0 + 64]).float().masked_fill(excl, float("-inf"))
            gm = torch.full((lg.shape[0], G), float("-inf"), device=DEV).scatter_reduce(1, gid.expand_as(lg), lg, "amax",
                                                                                      include_self=True)
            for k, t in targets.items():
                tt = t[b0:b0 + 64]
                tt = tt[:, None] if tt.dim() == 1 else tt                   # [m, K] groups (padded by repetition)
                tv = gm.gather(1, tt)
                rkk = torch.stack([(gm > tv[:, j:j + 1]).sum(1) + 1 for j in range(tt.shape[1])], 1).min(1).values
                out[k].append(rkk.clamp(max=32000).to(torch.int16).cpu())
            tg = gm.topk(10, -1).indices
            top.append(torch.stack([lg.masked_fill(gid[None] != tg[:, j:j + 1], float("-inf")).argmax(-1)
                                    for j in range(10)], 1).cpu())
        return {k: torch.cat(v) for k, v in out.items()}, torch.cat(top)

    # ---- check 1: 5 old TwoHopFact items, exact batches of the earlier run
    old = json.load(open(f"{R}/.hf27/twohop/items_9b.json"))
    Dold = torch.load(f"{R}/.hf27/twohop/readout_9b.pt", weights_only=False)
    assert [it["uid"] for it in Dold["items"]] == [it["uid"] for it in old]
    oids = [enc(it["twohop"]) for it in old]
    og = {}
    for i, s in enumerate(oids):
        og.setdefault(len(s), []).append(i)
    chk = []
    for i in range(5):
        idx = og[len(oids[i])]
        b0 = (idx.index(i) // args.bs) * args.bs
        bi = idx[b0:b0 + args.bs]
        H, _, _ = residuals([old[j]["twohop"] for j in bi], lambda j, s: [len(s) - 1])
        tgt = gid[torch.tensor([old[j]["bridge_tok"] for j in bi], device=DEV)]
        mine = torch.stack([ranks_of(arms["jpp"](H[l][:, 0], l), {"B": tgt})[0]["B"] for l in LAY], 1)[bi.index(i)]
        ref = Dold["ranks"]["jpp"]["twohop.last.B"][i]
        chk.append(dict(uid=old[i]["uid"], mine=mine.tolist(), ref=ref.tolist(), equal=bool((mine == ref).all())))
        log(f"   check1 item {i}: mine {mine.tolist()} ref {ref.tolist()} equal {chk[-1]['equal']}")
    del H

    # ---- targets
    def padded(lists):
        K = max(len(x) for x in lists)
        return torch.tensor([x + [x[0]] * (K - len(x)) for x in lists], device=DEV)
    Ba = gid[padded([p["A"]["scorable_ids"] for p in pairs])]           # [n, K] scorable groups of bridge A
    Bb = gid[padded([p["B"]["scorable_ids"] for p in pairs])]
    rng = random.Random(0)
    shuf = []
    for i, p in enumerate(pairs):
        own = set(p["A"]["scorable_nfs"]) | set(p["B"]["scorable_nfs"])
        pool = [(j, s) for j, o in enumerate(pairs) for s in "AB" if j != i and o["family"] == p["family"]
                and not set(o[s]["scorable_nfs"]) & own]
        j, s = rng.choice(pool) if pool else (i, "A")
        shuf.append(pairs[j][s]["scorable_ids"])
    Sg = gid[padded(shuf)]

    def desc_last(p, s, ids):
        d = enc(p["prompts"][f"desc{s}"])
        assert ids[:len(d)] == d, (p["id"], s)
        return len(d) - 1
    variants = {
        "twohopA": ([p["prompts"]["twohopA"] for p in pairs], lambda i, s: [len(s) - 1, desc_last(pairs[i], "A", s)]),
        "twohopB": ([p["prompts"]["twohopB"] for p in pairs], lambda i, s: [len(s) - 1, desc_last(pairs[i], "B", s)]),
        "mention": ([p["prompts"]["mention"] for p in pairs], lambda i, s: [len(s) - 1]),
        "namedA": ([p["prompts"]["namedA"] for p in pairs], lambda i, s: [len(s) - 1]),
        "namedB": ([p["prompts"]["namedB"] for p in pairs], lambda i, s: [len(s) - 1]),
    }
    short = {}
    if SET == "v3":      # runs/t6v3/SPEC.md: the bridge-named prompt of an unrelated bridge with the same second relation (seed 0)
        rs = random.Random(0)
        for s in "AB":
            for i, p in enumerate(pairs):
                own = set(p["A"]["scorable_nfs"]) | set(p["B"]["scorable_nfs"])
                pool = [(j, t) for j, o in enumerate(pairs) for t in "AB" if j != i and o["second_relation"] == p["second_relation"]
                        and not set(o[t]["scorable_nfs"]) & own]
                short[(i, s)] = rs.choice(pool) if pool else None
            pr = [pairs[short[(i, s)][0]]["prompts"][f"named{short[(i, s)][1]}"] if short[(i, s)] else p["prompts"]["mention"] for i, p in enumerate(pairs)]
            variants[f"short{s}"] = (pr, lambda i, ids: [len(ids) - 1])
    ranks = {a: {} for a in arms}
    top10, nt1, nt5 = {a: {} for a in arms}, {}, {}
    for vname, (prompts, pos_of) in variants.items():
        t0 = time.time()
        H, nxt, nxt5 = residuals(prompts, pos_of)
        posnames = ["last", "desc"] if vname.startswith("twohop") else ["last"]
        for j, pn in enumerate(posnames):
            nt1[f"{vname}.{pn}"], nt5[f"{vname}.{pn}"] = nxt[:, j], nxt5[:, j]
            for a, f in arms.items():
                per, tops = {}, []
                for l in LAY:
                    rk, tp = ranks_of(f(H[l][:, j], l), {"BA": Ba, "BB": Bb, "Bshuf": Sg})
                    for k, v in rk.items():
                        per.setdefault(k, []).append(v)
                    tops.append(tp)
                for k, v in per.items():
                    ranks[a][f"{vname}.{pn}.{k}"] = torch.stack(v, 1)
                if vname.startswith("twohop"):
                    top10[a][f"{vname}.{pn}"] = torch.stack(tops, 1)
        log(f"   {vname}: {time.time() - t0:.0f}s")
        del H
    eq0 = all(torch.equal(ranks["jpp+A@0"][k], ranks["jpp"][k]) for k in ranks["jpp"])
    log(f"   check2 jpp+A@0 == jpp on all keys: {eq0}")
    torch.save(dict(pairs=pairs, arms=list(arms), layers=LAY, ranks=ranks, next_top1=nt1, next_top5=nt5,
                    groupA=Ba.cpu(), groupB=Bb.cpu(), group_shuf=Sg.cpu(), top10=top10, short={f"{i}{s}": v for (i, s), v in short.items()}, check1=chk, check2=eq0, model=M),
               f"{RAW}/readout_{KEY}.pt")
    log(f"[t6 readout] saved {RAW}/readout_{KEY}.pt")


if __name__ == "__main__":
    main()
