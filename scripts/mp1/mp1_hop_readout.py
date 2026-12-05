"""mp1 two-hop readout = scripts/th1/hop_readout.py restricted to ONE half of the items and with the mp1 lens arms.
Half: md5(bridge.strip().lower()) first hex digit even -> A, odd -> B (runs/mp1/PLAN.md). The shuffled-bridge control
B' draws from the same half. Generation checks are copied from .hf27/twohop/readout_9b.pt (same items, lens-free) when
present. Arms (fixed weights, no lam search): jpp; V0..V4 alone; jpp+Vk = unit(J++ h) + 1 * unit(Vk(h)); jpp+V2+V4.
--arms restricts to named arms (comma list). Output .hf27/twohop/readout_<tag>_mp1<half>.pt (refuses to overwrite
half B: it is scored once). Analysis: python scripts/th1/hop_analyze.py <tag>_mp1<half>.
Original docstring:
th1 / experiment 4 (two-hop): model checks and lens readouts for the TwoHopFact items (scripts/th1/hop_data.py).
Pre-registered analysis: runs/twohop/SPEC.md (scripts/th1/hop_analyze.py computes it from this script's output).

Steps (GPU pod; --tiny = CPU smoke test with the random fixture):
 1 generation checks (greedy, 12 new tokens, raw completion as in the dataset paper): onehop prompt -> does the output
   contain a bridge alias (model knows e2)? twohop prompt -> does it contain an answer alias (model answers e3)?
 2 one forward per prompt variant (twohop, ctl_a, ctl_b, ctl_d): residual at the readout layers at the last token, and
   for twohop also at the descriptor's last token; the model's own next-token logits there (for the "not the next
   token" filter).
 3 lens readouts (decode unembed(v); filter f4 = auto/filters.py with the model's bench, as auto/evaluate.py --filter f4;
   rank of a concept = 1 + number of f4 GROUPS whose best logit beats the concept's group, i.e. group_candidate_ranks):
     jlens   unit(J h)                  jpp   unit(J++ h)
     U       unit(map(h))  (A-lens U CE 98k; map from scripts/ph1/ph1_common.REF_MAPS; the decoy lens q8 was removed
                            before any data, runs/twohop/SPEC.md amendment 1)
     jpp+U                  unit(J++ h) + lam * unit(map(h)), lam = the frozen alens.py search on the fit split under
                            f4 (auto/candidates/ph1_alens.py -> q2_alens.py; --tiny: fixed lam 0.5)
     ph1c, jpp+ph1c         added automatically when .hf27/ph1/maps/<tag>_ph1c.pt exists (experiment 3's lens)
   Ranks stored for: the item's bridge B (all variants / positions), the shuffled bridge B' (control c: the bridge of
   another item of the same category with a different normal form, seed 0), the ctl_a item's own bridge (sanity), the
   answer e3's first token, and the model's next-token top-1 group at each read position.
Output .hf27/twohop/readout_<tag>.pt: dict(items, arms, layers, gen, ranks {arm: {key: int16 [n, L]}}, next_top1,
       top10 (twohop last token, per arm and layer, group-best token ids [n, L, 10]))
Usage: python hop_readout.py <hf model | tiny dir> [--limit N] [--bs 32]
"""
import argparse
import importlib.util
import json
import os
import random
import sys
import time
from types import SimpleNamespace

import torch

sys.path.insert(0, f"{os.path.dirname(os.path.abspath(__file__))}/../ph1")
import hashlib  # noqa: E402
from ph1_common import DEV, LAYERS, P_, R, REF_MAPS, Stop, load_lens, load_model, log, tag_of, unit  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("model")
ap.add_argument("--limit", type=int, default=0)
ap.add_argument("--bs", type=int, default=32)
ap.add_argument("--gen_tokens", type=int, default=12)
ap.add_argument("--half", required=True, choices=["A", "B"])
ap.add_argument("--arms", default="")
args = ap.parse_args()
torch.set_grad_enabled(False)
TAG = tag_of(args.model)
LAY = LAYERS[TAG]
BENCH = {"9b": "artifacts/bench/qwen3.5-9b.pt", "2b": "artifacts/bench/qwen3.5-2b.pt"}.get(TAG)
SPLIT = f"auto/split_{TAG}.json"


def make_ctx(model):
    """= auto/evaluate.py ctx (model, J, JPP, fit split under filter f4, readout_layers, device, filters)."""
    fs = importlib.util.spec_from_file_location("w1_filters", f"{R}/auto/filters.py")
    fm = importlib.util.module_from_spec(fs); fs.loader.exec_module(fm); sys.modules["w1_filters"] = fm
    V = model._lm_head.weight.shape[0]
    fit = None
    if BENCH and os.path.exists(P_(BENCH)):
        from olens.readout import Bench
        bench = Bench.load(P_(BENCH))
        FL = fm.Filters(model.tokenizer, V, [bench])
        FLT = FL.apply("f4")
        fit_idx = bench.index("fit")
        fi = torch.as_tensor(fit_idx, dtype=torch.long)
        fit = SimpleNamespace(resid={l: v[fi].to(DEV).float() for l, v in bench.resid.items()},
                              candidates=[bench.candidates[i] for i in fit_idx],
                              eval_slugs=[bench.eval_slugs[i] for i in fit_idx],
                              item_names=[bench.item_names[i] for i in fit_idx],
                              excluded_ids=bench.excluded_ids.clone(), group_ids=FLT.group_ids, filter_level="f4")
    else:
        FL = fm.Filters(model.tokenizer, V, [])
        FLT = FL.get("f4")
    ctx = SimpleNamespace(model=model, J=load_lens(args.model, "J"), JPP=load_lens(args.model, "JPP"), fit=fit,
                          readout_layers=LAY, device=DEV, filters=FL)
    return ctx, FLT


MP1_MAPS = {"9b": {"V0": ".hf27/w9/maps/E_9b_spec_lin_ce_98k.pt", "V1": ".hf27/ph1/maps/9b_ph1u.pt",
                   "V2": ".hf27/mp1/maps/9b_mp1v2.pt", "V3": ".hf27/mp1/maps/9b_mp1v3.pt",
                   "V4": ".hf27/mp1/maps/9b_mp1v4.pt"}}


def build_arms(ctx):
    from ph1_common import load_map
    M = {k: load_map(v, LAY) for k, v in MP1_MAPS[TAG].items()}
    am = lambda k, h, l: unit((h - M[k][l][0]) @ M[k][l][1] + M[k][l][2])  # noqa: E731
    jp = lambda h, l: unit(h @ ctx.JPP[l].T)  # noqa: E731
    arms = {"jpp": jp}
    for k in M:
        arms[k] = (lambda k: lambda h, l: am(k, h, l))(k)
    for k in M:
        arms[f"jpp+{k}"] = (lambda k: lambda h, l: jp(h, l) + am(k, h, l))(k)
    arms["jpp+V2+V4"] = lambda h, l: jp(h, l) + am("V2", h, l) + am("V4", h, l)
    if args.arms:
        arms = {k: v for k, v in arms.items() if k in args.arms.split(",")}
    log(f"[mp1 hop readout] arms {list(arms)}; lam 1 (fixed)")
    return arms, {k: 1.0 for k in arms if k.startswith("jpp+")}


def half_of(it):
    return "A" if int(hashlib.md5(it["bridge"].strip().lower().encode()).hexdigest()[0], 16) % 2 == 0 else "B"


def main():
    items = json.load(open(f"{R}/.hf27/twohop/items_{TAG}.json"))
    items = [it for it in items if half_of(it) == args.half]
    if args.limit:
        items = items[:args.limit]
    OUTF = f"{R}/.hf27/twohop/readout_{TAG}_mp1{args.half}.pt"
    assert not (args.half == "B" and os.path.exists(OUTF)), "half B is scored once; output exists"
    log(f"[mp1 hop readout] half {args.half}: {len(items)} items")
    n = len(items)
    model = load_model(args.model)
    tok = model.tokenizer
    enc = lambda s: tok(s, add_special_tokens=False).input_ids  # noqa: E731
    ctx, FLT = make_ctx(model)
    arms, lams = build_arms(ctx)
    gid = FLT.group_ids.to(DEV)
    G = int(gid.max()) + 1
    excl = torch.zeros(model._lm_head.weight.shape[0], dtype=torch.bool, device=DEV)
    excl[FLT.excluded_ids.to(DEV)] = True
    log(f"[hop readout] {n} items, layers {LAY}, f4: {int(excl.sum())} ids masked, {G} groups")

    # ---- 1 generation checks
    hf = model._hf_model
    gen = {}
    old = f"{R}/.hf27/twohop/readout_{TAG}.pt"
    if os.path.exists(old):
        O = torch.load(old, weights_only=False)
        ix = {it["uid"]: i for i, it in enumerate(O["items"])}
        if all(it["uid"] in ix for it in items):
            sel = [ix[it["uid"]] for it in items]
            gen = {k: dict(text=[O["gen"][k]["text"][i] for i in sel], correct=[O["gen"][k]["correct"][i] for i in sel])
                   for k in ("onehop", "twohop")}
            log(f"   generation checks copied from {old}")
        del O
    for key in ("onehop", "twohop"):
        if key in gen:
            continue
        ids = [enc(it[key]) for it in items]
        outs = [None] * n
        groups = {}
        for i, s in enumerate(ids):
            groups.setdefault(len(s), []).append(i)
        t0 = time.time()
        for L, idx in sorted(groups.items()):
            for b0 in range(0, len(idx), args.bs):
                bi = idx[b0:b0 + args.bs]
                x = torch.tensor([ids[i] for i in bi], device=DEV)
                o = hf.generate(input_ids=x, attention_mask=torch.ones_like(x), max_new_tokens=args.gen_tokens,
                                do_sample=False, pad_token_id=tok.pad_token_id or tok.eos_token_id)
                for i, row in zip(bi, o[:, L:].tolist()):
                    outs[i] = tok.decode(row, skip_special_tokens=True)
        al = "bridge_aliases" if key == "onehop" else "answer_aliases"
        gen[key] = dict(text=outs, correct=[any(a.lower() in t.lower() for a in it[al]) for it, t in zip(items, outs)])
        log(f"   generation {key}: correct {sum(gen[key]['correct'])}/{n} ({time.time() - t0:.0f}s); e.g. "
            f"{items[0][key]!r} -> {outs[0]!r}")

    # ---- 2 residuals and next-token logits
    def residuals(prompts, pos_of):
        """prompts: list of str or None; pos_of(i, ids) -> list of read positions. -> {l: [n, npos, d]} fp32 (DEV)
        and the model's next-token top-1 group at those positions [n, npos] (-1 where absent)."""
        npos = len(pos_of(0, [0, 0]))
        H = {l: torch.zeros(n, npos, model.d_model, device=DEV) for l in LAY}
        nxt = torch.full((n, npos), -1, dtype=torch.long)
        ids = [enc(p) if p else None for p in prompts]
        groups = {}
        for i, s in enumerate(ids):
            if s is not None:
                groups.setdefault(len(s), []).append(i)
        for L, idx in sorted(groups.items()):
            for b0 in range(0, len(idx), args.bs):
                bi = idx[b0:b0 + args.bs]
                x = torch.tensor([ids[i] for i in bi], device=DEV)
                pp = torch.tensor([pos_of(i, ids[i]) for i in bi], device=DEV)
                rec = {}

                def mk(l):
                    def hook(m, inp, oo):
                        hs = oo if torch.is_tensor(oo) else oo[0]
                        rec[l] = hs[torch.arange(len(bi), device=DEV)[:, None], pp].float()
                    return hook
                hk = [model.layers[l].register_forward_hook(mk(l)) for l in LAY]
                try:
                    lg = hf(input_ids=x, use_cache=False).logits
                finally:
                    for h in hk:
                        h.remove()
                lg = lg[torch.arange(len(bi), device=DEV)[:, None], pp].float().masked_fill(excl, float("-inf"))
                bt = torch.tensor(bi, device=DEV)
                for l in LAY:
                    H[l][bt] = rec[l]
                nxt[torch.tensor(bi)] = gid[lg.argmax(-1)].cpu()
        return H, nxt

    variants = {
        "twohop": ([it["twohop"] for it in items], lambda i, s: [len(s) - 1, min(items[i]["desc_last"], len(s) - 1)]),
        "ctl_a": ([it["ctl_a"] for it in items], lambda i, s: [len(s) - 1]),
        "ctl_b": ([it["ctl_b"] for it in items], lambda i, s: [len(s) - 1]),
        "ctl_d": ([it["ctl_d"] for it in items], lambda i, s: [len(s) - 1]),
    }
    Bg = gid[torch.tensor([it["bridge_tok"] for it in items], device=DEV)]
    rng = random.Random(0)
    shuf = []
    for i, it in enumerate(items):
        pool = [j for j, o in enumerate(items) if o["category"] == it["category"] and o["bridge_nf"] != it["bridge_nf"]]
        shuf.append(items[rng.choice(pool)]["bridge_tok"] if pool else it["bridge_tok"])
    Sg = gid[torch.tensor(shuf, device=DEV)]
    Ag = gid[torch.tensor([enc(" " + it["answer"])[0] for it in items], device=DEV)]
    Cg = gid[torch.tensor([enc(" " + (it["ctl_a_bridge"] or it["bridge"]))[0] for it in items], device=DEV)]

    def ranks_of(V, targets):
        """V [m, d] readout vectors -> {name: rank [m]} for the given group-id tensors [m] (+ top-10 groups' best ids)."""
        out = {k: [] for k in targets}
        top = []
        for b0 in range(0, V.shape[0], 64):
            lg = model.unembed(V[b0:b0 + 64]).float().masked_fill(excl, float("-inf"))
            gm = torch.full((lg.shape[0], G), float("-inf"), device=DEV).scatter_reduce(1, gid.expand_as(lg), lg, "amax",
                                                                                      include_self=True)
            for k, t in targets.items():
                tv = gm.gather(1, t[b0:b0 + 64, None])
                out[k].append(((gm > tv).sum(1) + 1).clamp(max=32000).to(torch.int16).cpu())
            tg = gm.topk(10, -1).indices                                    # top-10 groups
            top.append(torch.stack([lg.masked_fill(gid[None] != tg[:, j:j + 1], float("-inf")).argmax(-1)
                                    for j in range(10)], 1).cpu())
        return {k: torch.cat(v) for k, v in out.items()}, torch.cat(top)

    ranks = {a: {} for a in arms}
    top10 = {a: torch.zeros(n, len(LAY), 10, dtype=torch.long) for a in arms}
    next_top1 = {}
    for vname, (prompts, pos_of) in variants.items():
        t0 = time.time()
        H, nxt = residuals(prompts, pos_of)
        present = torch.tensor([p is not None for p in prompts])
        posnames = ["last", "desc"] if vname == "twohop" else ["last"]
        for j, pn in enumerate(posnames):
            next_top1[f"{vname}.{pn}"] = torch.where(present, nxt[:, j], torch.full_like(nxt[:, j], -1))
            for a, f in arms.items():
                per = {}
                for li, l in enumerate(LAY):
                    tg = {"B": Bg, "Bshuf": Sg, "A": Ag}
                    if vname == "ctl_a":
                        tg["Bctl"] = Cg
                    rk, tp = ranks_of(f(H[l][:, j], l), tg)
                    for k, v in rk.items():
                        v = torch.where(present, v, torch.full_like(v, -1))
                        per.setdefault(k, []).append(v)
                    if vname == "twohop" and pn == "last":
                        top10[a][:, li] = tp
                for k, v in per.items():
                    ranks[a][f"{vname}.{pn}.{k}"] = torch.stack(v, 1)
        log(f"   readouts {vname}: {time.time() - t0:.0f}s; bridge hit@10 any layer at last token: " + ", ".join(
            f"{a} {((ranks[a][f'{vname}.last.B'] <= 10) & (ranks[a][f'{vname}.last.B'] > 0)).any(1).float().mean():.3f}"
            for a in arms))
        del H
    torch.save(dict(items=items, arms=list(arms), lams=lams, layers=LAY, gen=gen, ranks=ranks, next_top1=next_top1,
                    bridge_group=Bg.cpu(), top10=top10, model=args.model),
               OUTF)
    log(f"[mp1 hop readout] saved {OUTF}")


if __name__ == "__main__":
    main()
