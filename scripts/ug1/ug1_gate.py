"""ug1: use gate on the J++ lens (runs/ug1/SPEC.md). GPU pod, CUDA_VISIBLE_DEVICES=2.

Per unit = (prompt, read position p, read layer l, arm):
  candidates = top-50 f4 groups of the J++ readout at (l, p) (best member token each) [+ target if outside, flagged]
  u(w, s, t)  = unit gradient of w's J++ readout logit w.r.t. h_s,t (clean activations); sites s in {l-4, l, l+4}
                (l+4 = 32 -> 31, identity lens), tokens t = p (arm A) or every prompt token (arm B)
  clamp       = forward hooks on block outputs: h <- h - ((h - m_s).u) u at the sites (one forward pass)
  E(w)        = log p(c | clean) - log p(c | clamped), c = greedy 8-token continuation, teacher-forced
  FO(w)       = sum_sites grad log p(c) . delta_clean(w)        (one backward on the clean run)
  random dirs = 5 fixed shifts -((h_clean - m).u_target) r, r random unit per site layer (same size as target clamp)
Modes:
  --pilot   first 20 S1 half-A primary items; twohop (last, desc) and ctl_d; -> runs/ug1/pilot_units.jsonl + checks
  --full    every S1 half-A primary item: twohop (last, desc), ctl_d, ctl_a; entity set (mentioned, needed)
            -> .hf27/ug1/full_units.jsonl (resumable: skips prompts already written)
Usage: python ug1_gate.py --pilot | --full [--limit N]
"""
import argparse
import copy
import importlib.util
import json
import os
import random
import sys
import time

import faulthandler
import signal

import torch

faulthandler.register(signal.SIGUSR1)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, f"{HERE}/../ph1")
sys.path.insert(0, HERE)
from ph1_common import DEV, LAYERS, P_, R, load_lens, load_model, log, unit  # noqa: E402
from ug1_data import entity_sets, load_half_a  # noqa: E402

ap = argparse.ArgumentParser()
g = ap.add_mutually_exclusive_group(required=True)
g.add_argument("--pilot", action="store_true")
g.add_argument("--full", action="store_true")
ap.add_argument("--limit", type=int, default=0)
ap.add_argument("--n_pilot", type=int, default=20)
args = ap.parse_args()
M = "Qwen/Qwen3.5-9B"
READ = [20, 24, 28]
NCAND, NRAND, NCONT, NNEXT = 50, 5, 8, 5
LAST = 31
OUT = f"{R}/runs/ug1/pilot_units.jsonl" if args.pilot else f"{R}/.hf27/ug1/full_units.jsonl"
os.makedirs(f"{R}/.hf27/ug1", exist_ok=True)


def sites_of(l):
    return [l - 4, l, min(l + 4, LAST)]


SITES = sorted({s for l in READ for s in sites_of(l)})
CAP = sorted(set(SITES) | set(LAYERS["9b"]))

# ------------------------------------------------------------------ setup
model = load_model(M)
hf = model._hf_model
tok = model.tokenizer
enc = lambda s: tok(s, add_special_tokens=False).input_ids  # noqa: E731
V = model._lm_head.weight.shape[0]
fs = importlib.util.spec_from_file_location("w1_filters", f"{R}/auto/filters.py")
fm = importlib.util.module_from_spec(fs); fs.loader.exec_module(fm); sys.modules["w1_filters"] = fm
from olens.readout import Bench  # noqa: E402
FLT = fm.Filters(tok, V, [Bench.load(P_("artifacts/bench/qwen3.5-9b.pt"))]).apply("f4")
gid = FLT.group_ids.to(DEV)
G = int(gid.max()) + 1
excl = torch.zeros(V, dtype=torch.bool, device=DEV)
excl[FLT.excluded_ids.to(DEV)] = True
JPP = load_lens(M, "JPP")
NORM32 = copy.deepcopy(model._final_norm).float()
for p_ in NORM32.parameters():
    p_.requires_grad_(False)
LMW = model._lm_head.weight
log(f"[ug1] f4: {int(excl.sum())} masked, {G} groups; JPP layers {min(JPP)}..{max(JPP)}; sites {SITES}")


def layer_means():
    f = f"{R}/.hf27/ug1/means.pt"
    if os.path.exists(f):
        return {int(k): v.to(DEV) for k, v in torch.load(f).items()}
    X = torch.load(f"{R}/.hf27/w9/9b_new/X.pt", map_location="cpu", mmap=True)
    out = {}
    for s in SITES:
        if s in X:
            acc = torch.zeros(X[s].shape[1], dtype=torch.float64, device=DEV)
            for b in range(0, len(X[s]), 4096):
                acc += X[s][b:b + 4096].to(DEV).double().sum(0)
            out[s] = (acc / len(X[s])).float()
    miss = [s for s in SITES if s not in out]
    if miss:  # last-token activations of the first 2,000 passages (ids of runs/w9/prefixes_100k.json), as w9_collect X
        rows = json.load(open(f"{R}/runs/w9/prefixes_100k.json"))[:2000]
        acc = {s: torch.zeros(model.d_model, dtype=torch.float64, device=DEV) for s in miss}
        order = sorted(range(len(rows)), key=lambda i: len(rows[i]["ids"]))
        with torch.no_grad():
            for b in range(0, len(order), 16):
                bi = order[b:b + 16]
                L = max(len(rows[i]["ids"]) for i in bi)
                x = torch.full((len(bi), L), tok.pad_token_id or 0, device=DEV)
                for j, i in enumerate(bi):
                    x[j, :len(rows[i]["ids"])] = torch.tensor(rows[i]["ids"])
                last = torch.tensor([len(rows[i]["ids"]) - 1 for i in bi], device=DEV)
                rec = {}
                hk = [model.layers[s].register_forward_hook(
                    (lambda s: lambda m, i, o: rec.__setitem__(s, o if torch.is_tensor(o) else o[0]))(s)) for s in miss]
                try:
                    model.forward(x)
                finally:
                    for h in hk:
                        h.remove()
                for s in miss:
                    acc[s] += rec[s][torch.arange(len(bi), device=DEV), last].double().sum(0)
        for s in miss:
            out[s] = (acc[s] / len(rows)).float()
        log(f"[ug1] computed means for layers {miss} on 2,000 passages")
    torch.save({k: v.cpu() for k, v in out.items()}, f)
    return out


MEAN = layer_means()


def greedy(prompts, n_new):
    """list of str -> list of token-id lists (greedy, n_new tokens), batched by prompt length."""
    ids = [enc(p) for p in prompts]
    out = [None] * len(ids)
    groups = {}
    for i, s in enumerate(ids):
        groups.setdefault(len(s), []).append(i)
    with torch.no_grad():
        for L, idx in sorted(groups.items()):
            for b in range(0, len(idx), 32):
                bi = idx[b:b + 32]
                x = torch.tensor([ids[i] for i in bi], device=DEV)
                o = hf.generate(input_ids=x, attention_mask=torch.ones_like(x), max_new_tokens=n_new, do_sample=False,
                                pad_token_id=tok.pad_token_id or tok.eos_token_id)
                for i, row in zip(bi, o[:, L:].tolist()):
                    out[i] = row
        log(f"[ug1] greedy {len(ids)} prompts done")
    return out


# ------------------------------------------------------------------ lens pieces
def readout_logits(h, s):
    """h [n, d] fp32 -> J++ readout logits [n, V] (bf16 path as hop_readout: unembed(unit(J h)))."""
    v = h if s == LAST else h @ JPP[s].T
    return model.unembed(unit(v)).float()


def group_max(lg):
    return torch.full((lg.shape[0], G), float("-inf"), device=DEV).scatter_reduce(
        1, gid.expand_as(lg), lg, "amax", include_self=True)


def top_groups(h, s, k):
    """h [d] -> (best member token of each of the top-k f4 groups, group max vector [G], masked logits [V])."""
    lg = readout_logits(h[None], s).masked_fill(excl, float("-inf"))
    gm = group_max(lg)[0]
    tg = gm.topk(k).indices
    best = []
    for g_ in tg.tolist():
        best.append(int(lg[0].masked_fill(gid != g_, float("-inf")).argmax()))
    return best, gm, lg[0]


def group_rank(gm, g_):
    return int((gm > gm[g_]).sum()) + 1


def best_member(lg, g_):
    return int(lg.masked_fill(gid != g_, float("-inf")).argmax())


def directions(H, s, toks):
    """H [T, d] clean activations at layer s; toks [W] -> unit gradients [W, T, d] of each token's readout logit."""
    h = H.detach().clone().requires_grad_(True)
    with torch.enable_grad():
        v = h if s == LAST else h @ JPP[s].T
        n = NORM32(unit(v))
        L = n @ LMW[toks].float().T                       # [T, W]
        W = len(toks)
        go = torch.zeros(W, *L.shape, device=DEV)
        go[torch.arange(W), :, torch.arange(W)] = 1.0
        try:
            gr = torch.autograd.grad(L, h, grad_outputs=go, is_grads_batched=True, retain_graph=True)[0]  # [W, T, d]
        except Exception:
            gr = torch.stack([torch.autograd.grad(L[:, j].sum(), h, retain_graph=True)[0] for j in range(W)])
    return gr / gr.norm(dim=-1, keepdim=True).clamp_min(1e-12)


# ------------------------------------------------------------------ model runs
def block_out(o):
    return o if torch.is_tensor(o) else o[0]


def with_out(o, new):
    return new if torch.is_tensor(o) else (new,) + tuple(o[1:])


def clean_pass(ids, P):
    """ids = prompt + continuation. -> H {s: [T, d] fp32}, Gd {s: [T, d] grad of log p(c)}, logp_c, next logits [P, V]."""
    x = torch.tensor([ids], device=DEV)
    rec = {}

    def emb_hook(m, i, o):
        return o.detach().requires_grad_(True)

    def mk(s):
        def hook(m, i, o):
            hs = block_out(o)
            hs.retain_grad()
            rec[s] = hs
        return hook
    hk = [model._embed_tokens.register_forward_hook(emb_hook)] + [model.layers[s].register_forward_hook(mk(s)) for s in CAP]
    try:
        with torch.enable_grad():
            hid = model.forward(x).last_hidden_state
            lg = model._lm_head(hid[0]).float()                          # [T, V]
            lp = torch.log_softmax(lg[P - 1:len(ids) - 1], -1)
            tgt = torch.tensor(ids[P:], device=DEV)
            logp = lp.gather(1, tgt[:, None]).sum()
            logp.backward()
    finally:
        for h in hk:
            h.remove()
    H = {s: rec[s][0].detach().float() for s in CAP}
    Gd = {s: rec[s].grad[0].float() for s in SITES}
    return H, Gd, float(logp), lg[:P].detach()


CHECK = {"changed_outside_mask": 0, "hooked_layers": set()}


def clamped_pass(ids, P, specs, check=False):
    """specs {s: (U [B, T, d] fp32, D [B, T, d] fp32, mask [B, T] bool)} -> log p(c) per row [B]."""
    B = next(iter(specs.values()))[0].shape[0]
    x = torch.tensor([ids] * B, device=DEV)

    def mk(s):
        U, D, mask = specs[s]

        def hook(m, i, o):
            hs = block_out(o)
            h = hs.float()
            new = h - ((h - MEAN[s]) * U).sum(-1, keepdim=True) * U + D
            new = torch.where(mask[..., None], new, h).to(hs.dtype)
            if check:
                ch = (new != hs).any(-1)
                CHECK["changed_outside_mask"] += int((ch & ~mask).sum())
                CHECK["hooked_layers"].add(s)
            return with_out(o, new)
        return hook
    hk = [model.layers[s].register_forward_hook(mk(s)) for s in specs]
    try:
        with torch.no_grad():
            hid = model.forward(x).last_hidden_state
            lg = model._lm_head(hid[:, P - 1:len(ids) - 1]).float()
            lp = torch.log_softmax(lg, -1)
            tgt = torch.tensor(ids[P:], device=DEV)
            return lp.gather(2, tgt[None, :, None].expand(B, -1, 1))[..., 0].sum(1)
    finally:
        for h in hk:
            h.remove()


def run_prompt(meta, prompt, cont, read_pos, target_groups, rng_seed, writer, check=False, all_layer_ranks=False):
    """All units of one prompt. read_pos {name: index}. target_groups: list of f4 group ids (hit target)."""
    pids = enc(prompt)
    P = len(pids)
    ids = pids + cont
    H, Gd, logp_clean, nlg = clean_pass(ids, P)
    prompt_rec = dict(meta, prompt=prompt, cont=tok.decode(cont), P=P, logp_clean=logp_clean)
    tg = torch.tensor(target_groups, device=DEV)
    for pname, p in read_pos.items():
        nl = nlg[p].masked_fill(excl, float("-inf"))
        nxt = nl.topk(NNEXT).indices
        nxt_groups = set(gid[nxt].tolist())
        rec_p = dict(prompt_rec, pos=pname, p=p, next5=[tok.decode([t]) for t in nxt.tolist()],
                     target_next=bool(set(target_groups) & nxt_groups))
        if all_layer_ranks:  # plain ranks of the target at every hop_readout layer (consistency check)
            rk = []
            for s in LAYERS["9b"]:
                gm = group_max(readout_logits(H[s][p][None], s).masked_fill(excl, float("-inf")))[0]
                rk.append(min(group_rank(gm, t) for t in target_groups))
            rec_p["plain_rank_all_layers"] = dict(zip(LAYERS["9b"], rk))
            rec_p["next_top1_is_target"] = int(gid[nl.argmax()]) in target_groups
        for l in READ:
            cand, gm, lg = top_groups(H[l][p], l, NCAND)
            cgroups = [int(gid[t]) for t in cand]
            trank = {t: group_rank(gm, t) for t in target_groups}
            tbest = min(trank, key=trank.get)
            if tbest in cgroups:
                tidx, extra = cgroups.index(tbest), False
            else:
                cand = cand + [best_member(lg, tbest)]
                cgroups.append(tbest)
                tidx, extra = len(cand) - 1, True
            W = len(cand)
            apart = [g_ in nxt_groups for g_ in cgroups]
            st = sites_of(l)
            U_all = {s: directions(H[s][:P], s, torch.tensor(cand, device=DEV)) for s in st}   # [W, P, d]
            coord = {s: ((H[s][:P] - MEAN[s]) * U_all[s]).sum(-1) for s in st}               # [W, P]
            gen = torch.Generator(device="cpu").manual_seed(rng_seed * 100 + l)
            rdir = {s: torch.randn(NRAND, model.d_model, generator=gen).to(DEV) for s in st}
            rdir = {s: v / v.norm(dim=-1, keepdim=True) for s, v in rdir.items()}
            hn = H[l][p].norm()
            size_rel = (sum((coord[s][:, p] ** 2) for s in st).sqrt() / hn).tolist()   # |delta| over sites / |h_l,p|
            for arm in ("A", "B"):
                tmask = torch.zeros(P + len(cont), dtype=torch.bool, device=DEV)
                if arm == "A":
                    tmask[p] = True
                else:
                    tmask[:P] = True
                Bn = 1 + W + NRAND
                specs = {}
                fo = torch.zeros(W, device=DEV)
                for s in st:
                    T = P + len(cont)
                    U = torch.zeros(Bn, T, model.d_model, device=DEV)
                    D = torch.zeros(Bn, T, model.d_model, device=DEV)
                    U[1:1 + W, :P] = U_all[s]
                    tm = tmask[:P]
                    shift = -coord[s][tidx][:, None] * 1.0                                     # [P, 1]
                    D[1 + W:, :P] = (shift[None] * rdir[s][:, None, :]) * tm[None, :, None]
                    mask = torch.zeros(Bn, T, dtype=torch.bool, device=DEV)
                    mask[1:, :] = tmask[None]
                    specs[s] = (U, D, mask)
                    delta = -coord[s][:, :, None] * U_all[s]                                   # [W, P, d]
                    fo += ((delta * Gd[s][:P][None]).sum(-1) * tm[None]).sum(1)
                lp = clamped_pass(ids, P, specs, check=check)
                E = (lp[0] - lp[1:]).tolist()
                writer(dict(rec_p, layer=l, arm=arm, cand=cand, cand_txt=[tok.decode([t]) for t in cand], groups=cgroups,
                            target_idx=tidx, target_extra=extra, target_rank=trank[tbest], apart=apart,
                            E=E[:W], E_rand=E[W:], FO=fo.tolist(), size_rel=size_rel, logp_row0=float(lp[0])))
    return H


def checks(it, cont):
    """hook locality, zero-direction invariance (run once on the first pilot item)."""
    out = {}
    ids = enc(it["twohop"]) + cont
    P = len(enc(it["twohop"]))
    T = len(ids)
    for arm in ("A", "B"):
        specs = {}
        for s in sites_of(24):
            U = torch.randn(3, T, model.d_model, device=DEV)
            U = U / U.norm(dim=-1, keepdim=True)
            mask = torch.zeros(3, T, dtype=torch.bool, device=DEV)
            if arm == "A":
                mask[1:, P - 1] = True
            else:
                mask[1:, :P] = True
            U[0] = 0
            specs[s] = (U, torch.zeros_like(U), mask)
        CHECK.update(changed_outside_mask=0, hooked_layers=set())
        clamped_pass(ids, P, specs, check=True)
        out[f"arm{arm}_changed_outside_mask"] = CHECK["changed_outside_mask"]
        out[f"arm{arm}_hooked_layers"] = sorted(CHECK["hooked_layers"])
        assert CHECK["changed_outside_mask"] == 0
        assert CHECK["hooked_layers"] == set(sites_of(24))
        # zero direction with the hooks on vs no hooks, same batch shape
        z = {s: (torch.zeros(3, T, model.d_model, device=DEV), torch.zeros(3, T, model.d_model, device=DEV),
                 specs[s][2]) for s in specs}
        lp_z = clamped_pass(ids, P, z)
        x = torch.tensor([ids] * 3, device=DEV)
        with torch.no_grad():
            hid = model.forward(x).last_hidden_state
            lp_0 = torch.log_softmax(model._lm_head(hid[:, P - 1:T - 1]).float(), -1).gather(
                2, torch.tensor(ids[P:], device=DEV)[None, :, None].expand(3, -1, 1))[..., 0].sum(1)
        out[f"arm{arm}_zero_dir_max_abs_diff"] = float((lp_z - lp_0).abs().max())
        assert out[f"arm{arm}_zero_dir_max_abs_diff"] < 1e-4
    # layers below the lowest site are untouched; at the lowest site only masked positions differ
    rec = {}
    hk = [model.layers[s].register_forward_hook((lambda s: lambda m, i, o: rec.__setitem__(s, block_out(o).clone()))(s))
          for s in range(model.n_layers)]
    lo = min(sites_of(24))
    try:
        with torch.no_grad():
            model.forward(torch.tensor([ids] * 3, device=DEV))
            clean = dict(rec)
            rec.clear()
            specs = {}
            for s in sites_of(24):
                U = torch.randn(3, T, model.d_model, device=DEV); U = U / U.norm(dim=-1, keepdim=True)
                mask = torch.zeros(3, T, dtype=torch.bool, device=DEV); mask[:, P - 1] = True
                specs[s] = (U, torch.zeros_like(U), mask)
            hk2 = []
            # register clamp hooks before the recorders already registered: order = recorder first, so re-register
            for h in hk:
                h.remove()
            for s in sites_of(24):
                U_, D_, m_ = specs[s]
                hk2.append(model.layers[s].register_forward_hook(
                    (lambda s, U_, m_: lambda m, i, o: with_out(o, torch.where(
                        m_[..., None], (block_out(o).float() - ((block_out(o).float() - MEAN[s]) * U_).sum(-1, keepdim=True)
                                       * U_), block_out(o).float()).to(block_out(o).dtype)))(s, U_, m_)))
            hk = [model.layers[s].register_forward_hook((lambda s: lambda m, i, o: rec.__setitem__(s, block_out(o).clone()))(s))
                  for s in range(model.n_layers)]
            model.forward(torch.tensor([ids] * 3, device=DEV))
            for h in hk2:
                h.remove()
    finally:
        for h in hk:
            h.remove()
    below = [s for s in range(lo) if not torch.equal(rec[s], clean[s])]
    diffpos = (rec[lo] != clean[lo]).any(-1)[0].nonzero()[:, 0].tolist()
    out["layers_below_lowest_site_changed"] = below
    out["positions_changed_at_lowest_site"] = diffpos
    out["read_pos"] = P - 1
    assert not below and diffpos in ([P - 1], [])
    return out


# ------------------------------------------------------------------ main
def main():
    t_start = time.time()
    items = load_half_a()
    gf = f"{R}/.hf27/ug1/gen_A.json"
    if os.path.exists(gf):
        gen = json.load(open(gf))
    else:
        t0 = time.time()
        o1 = greedy([it["onehop"] for it in items], 12)
        o2 = greedy([it["twohop"] for it in items], 12)
        gen = {}
        for it, a, b in zip(items, o1, o2):
            ta, tb = tok.decode(a, skip_special_tokens=True), tok.decode(b, skip_special_tokens=True)
            gen[it["uid"]] = dict(onehop=ta, twohop=tb, twohop_ids=b,
                                  one=any(x.lower() in ta.lower() for x in it["bridge_aliases"]),
                                  two=any(x.lower() in tb.lower() for x in it["answer_aliases"]))
        json.dump(gen, open(gf, "w"))
        log(f"[ug1] generation checks on {len(items)} half-A primary items: {time.time() - t0:.0f}s")
    s1 = [it for it in items if gen[it["uid"]]["one"] and gen[it["uid"]]["two"]]
    log(f"[ug1] half A primary {len(items)}, S1 {len(s1)}")
    if args.pilot:
        s1 = s1[:args.n_pilot]
    elif args.limit:
        s1 = s1[:args.limit]
    done = set()
    if args.full and os.path.exists(OUT):
        for line in open(OUT):
            r = json.loads(line)
            done.add((r["key"], r["var"]))
    fh = open(OUT, "a" if args.full else "w")

    def writer(r):
        fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    timing = dict(per_item=[])
    torch.cuda.reset_peak_memory_stats()
    chk = None
    for k, it in enumerate(s1):
        t0 = time.time()
        btok = enc(" " + it["bridge"])[0]
        tgt = [int(gid[btok])]
        cont2 = gen[it["uid"]]["twohop_ids"][:NCONT]
        if args.pilot and k == 0:
            chk = checks(it, cont2)
            log(f"[ug1] checks: {chk}")
        variants = [("twohop", it["twohop"], cont2, None), ("ctl_d", it["ctl_d"], None, None)]
        if args.full and it.get("ctl_a"):
            variants.append(("ctl_a", it["ctl_a"], None, None))
        for vi, (var, prompt, cont, _) in enumerate(variants):
            if (it["uid"], var) in done:
                continue
            if cont is None:
                cont = greedy([prompt], NCONT)[0]
            P = len(enc(prompt))
            rp = {"last": P - 1}
            if var == "twohop":
                rp["desc"] = min(it["desc_last"], P - 1)
            run_prompt(dict(key=it["uid"], var=var, bridge=it["bridge"], answer=it["answer"]), prompt, cont, rp, tgt,
                       int(it["uid"]) * 10 + vi, writer, check=(args.pilot and k == 0), all_layer_ranks=(var == "twohop"))
            fh.flush()
        dt = time.time() - t0
        timing["per_item"].append(dt)
        log(f"[ug1] item {k + 1}/{len(s1)} uid {it['uid']} {dt:.1f}s; peak mem "
            f"{torch.cuda.max_memory_allocated() / 2**30:.1f} GB")
    if args.full:
        mentioned, needed = entity_sets()
        for setname, rows in (("mentioned", mentioned), ("needed", needed)):
            conts = greedy([r["text"] for r in rows], NCONT)
            for r, c in zip(rows, conts):
                if (r["id"], setname) in done:
                    continue
                txt = tok.decode(c, skip_special_tokens=True)
                ok = True if setname == "mentioned" else any(cap.lower() in txt.lower() for cap in r["capitals"])
                tg = sorted({int(gid[enc(" " + a)[0]]) for a in r["accepted"]})
                if not ok:
                    writer(dict(key=r["id"], var=setname, prompt=r["text"], cont=txt, dropped=True))
                    continue
                run_prompt(dict(key=r["id"], var=setname, accepted=r["accepted"]), r["text"], c,
                           {"last": len(enc(r["text"])) - 1}, tg, int(r["id"][3:]) * 10 + 7, writer)
                fh.flush()
    fh.close()
    timing.update(total_s=time.time() - t_start, peak_mem_gb=torch.cuda.max_memory_allocated() / 2**30, checks=chk,
                  n_items=len(s1))
    json.dump(timing, open(OUT.replace(".jsonl", "_timing.json"), "w"), indent=1, default=list)
    log(f"[ug1] done {OUT}; total {timing['total_s']:.0f}s")


if __name__ == "__main__":
    main()
