"""t6 EXPLORATORY (post hoc, not in the SPEC; half A only). Based on t6_readout.py (same lenses, filters, residuals).
X1: bridge scorable tokens split into first-name tokens (only from the given-name word of a person alias) and distinctive
tokens (all others); ranks of each subset at twohop last / desc. X2: role-matched shuffle (needed bridge of another half-A
pair with the same first relation, years removed; seed 0; never the same subject).
Output .hf27/t6/x_A.pt.
--- original docstring of t6_readout.py follows ---
t6 step 3: lens read-outs on HALF A of probes/twohop_pairs_v1.json (runs/t6/SPEC.md). GPU pod.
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
            }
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

    import re
    TITLES = {"lord", "prince", "princess", "king", "queen", "sir", "dame", "pope", "saint", "st", "emperor", "empress", "tsar"}
    NONPERSON = {"country", "state"} if SET == "v1" else {p["family"] for p in pairs} - {"film", "book_film", "myth"}

    def split_tokens(side, family):
        sc = set(side["scorable_ids"])
        if family in NONPERSON:
            return sorted(sc), []
        given, sur = set(), set()
        for a in side["bridge_aliases"]:
            w = [x for x in re.split(r"[ ,]+", a) if x and x.lower().strip(".") not in TITLES]
            if len(w) <= 1:
                continue
            given |= set(enc(" " + w[0]))
            for x in w[1:]:
                sur |= set(enc(" " + x))
        first = {t for t in sc if t in given and t not in sur}
        return sorted(sc - first), sorted(first)
    SPL = {}
    for i, p in enumerate(pairs):
        for s in "AB":
            SPL[(i, s)] = split_tokens(p[s], p["family"])
    role = lambda p, s: re.sub(r"\b\d{4}\b ?", "", p[s]["first_relation"]).strip()  # noqa: E731
    rng = random.Random(0)
    RS = {}
    for i, p in enumerate(pairs):
        for s in "AB":
            pool = [(j, t) for j, o in enumerate(pairs) for t in "AB" if j != i and o["subject"] != p["subject"]
                    and role(o, t) == role(p, s)]
            RS[(i, s)] = None
            if pool:
                j, t = rng.choice(pool)
                RS[(i, s)] = (j, t, pairs[j][t]["scorable_ids"])

    def padded_or_none(lists):
        """empty list -> [-1] marker (rank set to -2 afterwards)."""
        K = max(max(len(x) for x in lists), 1)
        return [x + [x[0]] * (K - len(x)) if x else [0] * K for x in lists], [len(x) == 0 for x in lists]
    tg, empty = {}, {}
    for s in "AB":
        for k, idx in (("dist", 0), ("first", 1)):
            L_, e = padded_or_none([SPL[(i, s)][idx] for i in range(n)])
            tg[f"{k}{s}"] = gid[torch.tensor(L_, device=DEV)]; empty[f"{k}{s}"] = torch.tensor(e)
        L_, e = padded_or_none([RS[(i, s)][2] if RS[(i, s)] else [] for i in range(n)])
        tg[f"role{s}"] = gid[torch.tensor(L_, device=DEV)]; empty[f"role{s}"] = torch.tensor(e)
    log(f"[t6 x] prompts with >=1 distinctive token: {sum(len(SPL[(i, s)][0]) > 0 for i in range(n) for s in 'AB')}/{2 * n}; "
        f"with first-name tokens: {sum(len(SPL[(i, s)][1]) > 0 for i in range(n) for s in 'AB')}; role shuffle available: "
        f"{sum(RS[(i, s)] is not None for i in range(n) for s in 'AB')}")

    def desc_last(p, s, ids):
        d = enc(p["prompts"][f"desc{s}"])
        assert ids[:len(d)] == d, (p["id"], s)
        return len(d) - 1
    ranks = {a: {} for a in arms}
    for s in "AB":
        H, nxt, nxt5 = residuals([p["prompts"][f"twohop{s}"] for p in pairs], lambda i, ids, s=s: [len(ids) - 1, desc_last(pairs[i], s, ids)])
        for j, pn in enumerate(["last", "desc"]):
            for a, f in arms.items():
                per = {}
                for l in LAY:
                    rk, _ = ranks_of(f(H[l][:, j], l), tg)
                    for k, v in rk.items():
                        per.setdefault(k, []).append(v)
                for k, v in per.items():
                    r = torch.stack(v, 1)
                    r[empty[k]] = -2
                    ranks[a][f"twohop{s}.{pn}.{k}"] = r
        del H
        log(f"   twohop{s} done")
    torch.save(dict(pairs=[p["id"] for p in pairs], layers=LAY, arms=list(arms), ranks=ranks,
                    split={f"{i}{s}": SPL[(i, s)] for i in range(n) for s in "AB"},
                    role_shuffle={f"{i}{s}": (RS[(i, s)][:2] if RS[(i, s)] else None) for i in range(n) for s in "AB"},
                    tokstr={t: tok.decode([t]) for v in SPL.values() for x in v for t in x}),
               f"{RAW}/x_{KEY}.pt")
    log(f"[t6 x] saved {RAW}/x_{KEY}.pt")


if __name__ == "__main__":
    main()
