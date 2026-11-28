"""d2 targets: sparse answer-distribution targets for the d2 fits (scripts/d2/d2_fit.py), one file per target.
    python d2_targets.py <hf model> u                       # I1 / reference: the best A-lens target (w9 "w2" rule on the
                                                            #   3 "Unstated word" wordings, = q2_fit build_targets)
    python d2_targets.py <hf model> anti --gammas 0.5,1 [--eps 1e-3]       # I3 anti-theme
    python d2_targets.py <hf model> ystates --name q8 --y '.hf27/d2/9b/Y_q8_w{k}.pt' --wordings 0,1,2   # I4 (new Y)
    python d2_targets.py <hf model> later --later .hf27/d2/later_9b.pt    # I2 later-content (novelty weighted)
    python d2_targets.py <hf model> mix --alphas 0.7,0.5,0.3              # I2 alpha*u + (1-alpha)*later
Output .hf27/d2/targets/<tag>_<name>.pt = dict(ids [N, 30] int32, val [N, 30] float (sorted, rows sum to 1 or 0),
valid [N] bool, note). Rows = runs/w9/prefixes_100k.json order (val 0..999, test 1000..1999 never used by d2_fit).
Y sources (answer states = output of the last block at the prompt's last token): U = .hf27/ask5/acts_<tag>.pt Y_new
rows 0..30499 + .hf27/w9/<tag>_new/Ys_w{k}.pt; topic = ask3 / Yt_w{k}."""
import argparse
import os
import sys

import torch

R = "/workspace/o-lens-improvement"
sys.path.insert(0, f"{R}/scripts/st1")
sys.path.insert(0, f"{R}/scripts/perf1")
ap = argparse.ArgumentParser()
ap.add_argument("model")
ap.add_argument("kind", choices=["u", "topic", "anti", "ystates", "later", "mix"])
ap.add_argument("--gammas", default="0.5,1")
ap.add_argument("--eps", type=float, default=1e-3)
ap.add_argument("--alphas", default="0.7,0.5,0.3")
ap.add_argument("--name", default=None)
ap.add_argument("--y", default=None, help="ystates: path pattern with {k}")
ap.add_argument("--wordings", default="0,1,2")
ap.add_argument("--later", default=None)
ap.add_argument("--K", type=int, default=10)
ap.add_argument("--tag", default=None)
ap.add_argument("--drop_func", action="store_true", help="anti: also drop function / stop words from the target")
ap.add_argument("--only_later", action="store_true", help="mix: valid only where both U and later targets exist")
args = ap.parse_args()
TAG = args.tag or ("27b" if "27B" in args.model else "2b" if "2B" in args.model else "9b")
OUT = f"{R}/.hf27/d2/targets"
os.makedirs(OUT, exist_ok=True)
dev = "cuda"
torch.set_grad_enabled(False)
from lite_model import get_lite_model  # noqa: E402
import st1_common as C  # noqa: E402

C.setup(get_lite_model(args.model))
KEEP = ~C.nonword & ~C.junk_tok
STOP = set(("the a an and or but if then than so as at by for from in into of on onto to with without about above "
            "after again against all am any are aren't be because been before being below between both can could did "
            "do does doing down during each few further had has have having he her here hers herself him himself his "
            "how i i'm it it's its itself just me more most my myself no nor not now off once only other our ours "
            "ourselves out over own same she should some such that that's their theirs them themselves there these "
            "they this those through too under until up very was we were what when where which while who whom why "
            "will would you your yours yourself also like one two three said says say get got go went going come came "
            "make made know knew see saw time way well back even still new first last many much may might must us "
            "let around never always often every s t d ll m re ve don didn doesn isn wasn won").split())


def save(name, ids, val, valid, note):
    torch.save(dict(ids=ids.int().cpu(), val=val.float().cpu(), valid=valid.cpu(), note=note), f"{OUT}/{TAG}_{name}.pt")
    nz = (val > 0).sum(-1).float()
    print(f"[d2 targets] saved {OUT}/{TAG}_{name}.pt: N {len(ids)}, valid {int(valid.sum())}, mean support "
          f"{nz[valid].mean():.1f}", flush=True)
    for r in (2000, 2001, 2002, 2003, 5000, 40000, 70000):
        if valid[r]:
            s = ", ".join(f"{C.strs[int(i)]!r} {float(v):.2f}" for i, v in zip(ids[r], val[r]) if v > 0.02)
            print(f"   row {r}: {s}", flush=True)


def load_states(q, tag=TAG, wk=(0, 1, 2)):
    d_, s_ = {"u": ("ask5", "s"), "topic": ("ask3", "t")}[q]
    old = torch.load(f"{R}/.hf27/{d_}/acts_{tag}.pt", map_location="cpu")["Y_new"]
    return [torch.cat([old[k], torch.load(f"{R}/.hf27/w9/{tag}_new/Y{s_}_w{k}.pt")]) for k in wk]


def wording_weights(Yk):
    """junk rule of w9_fit / q2_fit: a wording whose UNMASKED top-1 is a junk token is dropped for that passage."""
    junk = torch.stack([C.junk_tok[C.topk(y, 1, m=None)[:, 0]] for y in Yk])
    keepk = ~junk
    cnt = keepk.sum(0)
    return keepk.float() / cnt.clamp_min(1).float(), (cnt > 0).cpu()


def unitf(y):
    return C.unit(y.float())


def w2(Yk, wk, K, bs=500):
    """= q2_fit.build_targets / w9_targets.build_w2: per wording top-K kept tokens, softmax over them, weighted mean."""
    ids_all, val_all = [], []
    N = Yk[0].shape[0]
    for s0 in range(0, N, bs):
        r = torch.arange(s0, min(N, s0 + bs))
        D = torch.zeros(len(r), C.V, device=dev)
        for k in range(len(Yk)):
            vv, ii = C.logits(unitf(Yk[k][r])).masked_fill(~KEEP, float("-inf")).topk(K, -1)
            D.scatter_add_(1, ii, torch.softmax(vv, -1) * wk[k, r.to(dev), None])
        vv, ii = D.topk(3 * K, -1)
        ids_all.append(ii.int().cpu()); val_all.append(vv.cpu())
    return torch.cat(ids_all), torch.cat(val_all)


def full_p(Yk, wk, r):
    """weighted mean over wordings of the full-vocabulary softmax over kept tokens (rows r)."""
    D = torch.zeros(len(r), C.V, device=dev)
    for k in range(len(Yk)):
        D += torch.softmax(C.logits(unitf(Yk[k][r])).masked_fill(~KEEP, float("-inf")), -1) * wk[k, r.to(dev), None]
    return D


def sparse_add(parts, width=30):
    """parts: list of (weight, ids [n,m], val [n,m]) -> summed sparse distribution, top-width."""
    n = parts[0][1].shape[0]
    ids_all, val_all = [], []
    for s0 in range(0, n, 2000):
        D = torch.zeros(min(2000, n - s0), C.V, device=dev)
        for w, I, P in parts:
            ww = w[s0:s0 + 2000] if torch.is_tensor(w) else w
            D.scatter_add_(1, I[s0:s0 + 2000].long().to(dev), ww * P[s0:s0 + 2000].float().to(dev))
        vv, ii = D.topk(width, -1)
        ids_all.append(ii.int().cpu()); val_all.append(vv.cpu())
    return torch.cat(ids_all), torch.cat(val_all)


if args.kind in ("u", "topic"):
    Yk = load_states(args.kind)
    wk, valid = wording_weights(Yk)
    ids, val = w2(Yk, wk, args.K)
    save(args.kind, ids, val, valid, f"w2 rule, {args.kind} question, 3 wordings, K={args.K}")

elif args.kind == "ystates":
    Yk = [torch.load(args.y.format(k=k)) for k in map(int, args.wordings.split(","))]
    wk, valid = wording_weights(Yk)
    ids, val = w2(Yk, wk, args.K)
    save(args.name, ids, val, valid, f"w2 rule on {args.y} wordings {args.wordings}, K={args.K}")

elif args.kind == "anti":
    YU = [torch.load(args.y.format(k=k)) for k in map(int, args.wordings.split(","))] if args.y else load_states("u")
    YT = load_states("topic")
    wU, vU = wording_weights(YU)
    wT, vT = wording_weights(YT)
    gammas = [float(g) for g in args.gammas.split(",")]
    N = YU[0].shape[0]
    FS = C.func | torch.tensor([x.strip().lower() in STOP for x in C.strs], device=dev)
    out = {g: ([], []) for g in gammas}
    for s0 in range(0, N, 250):
        r = torch.arange(s0, min(N, s0 + 250))
        pU, pT = full_p(YU, wU, r), full_p(YT, wT, r)
        if args.drop_func:
            pU = pU.masked_fill(FS, 0)
            pT = pT.masked_fill(FS, 0)
        cand = torch.cat([pU.topk(50, -1).indices, pT.topk(50, -1).indices], 1)
        a, b = pU.gather(1, cand), pT.gather(1, cand)
        for g in gammas:
            sc = a / (b + args.eps) ** g
            # duplicates in cand (token in both lists) have equal scores; dedupe by keeping first occurrence
            dup = torch.zeros_like(sc, dtype=torch.bool)
            srt, o = cand.sort(-1)
            same = torch.zeros_like(dup); same[:, 1:] = srt[:, 1:] == srt[:, :-1]
            dup.scatter_(1, o, same)
            sc = sc.masked_fill(dup, 0)
            vv, ii = sc.topk(args.K, -1)
            vv = vv / vv.sum(-1, keepdim=True).clamp_min(1e-30)
            I = cand.gather(1, ii)
            pad = 30 - args.K
            out[g][0].append(torch.cat([I, torch.zeros(len(r), pad, dtype=I.dtype, device=dev)], 1).int().cpu())
            out[g][1].append(torch.cat([vv, torch.zeros(len(r), pad, device=dev)], 1).cpu())
        if s0 % 20000 == 0:
            print(f"   anti {s0}/{N}", flush=True)
    for g in gammas:
        save((args.name + "_" if args.name else "") + f"anti_g{g:g}" + ("_nf" if args.drop_func else ""), torch.cat(out[g][0]), torch.cat(out[g][1]), vU,
             f"p_U / (p_topic + {args.eps:g})^{g:g} over union of top-50s (full-vocab softmax over kept tokens, "
             f"weighted mean over kept wordings), top-{args.K}, renormalised")

elif args.kind == "later":
    import json
    L = torch.load(args.later)
    pre = json.load(open(f"{R}/runs/w9/prefixes_100k.json"))
    N = L["ids"].shape[0]
    strs_n = [s.strip().lower() for s in C.strs]
    stop = torch.tensor([s in STOP or len(s) < 2 or not any(c.isalpha() for c in s) for s in strs_n], device=dev)
    content = KEEP & ~stop & ~C.func
    lu = L["u"].to(dev).float().clamp_min(1e-12).log()
    ids_all, val_all, valid = [], [], torch.zeros(N, dtype=torch.bool)
    for s0 in range(0, N, 2000):
        I = L["ids"][s0:s0 + 2000].long().to(dev)
        P = L["val"][s0:s0 + 2000].float().to(dev)
        ok = content[I] & (P > 0)
        # drop tokens whose normalised form occurs in the passage
        for j in range(I.shape[0]):
            pn = C.NORM[torch.tensor(pre[s0 + j]["ids"], device=dev)]
            ok[j] &= ~torch.isin(C.NORM[I[j]], pn)
        w = P * (P.clamp_min(1e-12).log() - lu[I]).clamp_min(0) * ok
        vv, ii = w.topk(args.K, -1)
        valid[s0:s0 + len(I)] = (vv.sum(-1) > 0).cpu()
        vv = vv / vv.sum(-1, keepdim=True).clamp_min(1e-30)
        pad = 30 - args.K
        ids_all.append(torch.cat([I.gather(1, ii), torch.zeros(len(I), pad, dtype=torch.long, device=dev)], 1).int().cpu())
        val_all.append(torch.cat([vv, torch.zeros(len(I), pad, device=dev)], 1).cpu())
    save("later", torch.cat(ids_all), torch.cat(val_all), valid,
         f"later content from {args.later}: p = mean of the model's next-token distributions over 16 greedy steps; "
         f"content tokens (no junk/stop/function, >=2 chars, a letter), not in the passage (NORM); weight "
         f"p * max(0, log p - log u), u = mean p over {L.get('n_u', '?')} train passages; top-{args.K}, renormalised")
    for r in (2000, 2001, 2002, 2003, 5000, 40000):
        print(f"   row {r} passage {pre[r]['text']!r} -> continuation {C.model.tokenizer.decode(L['gen'][r].tolist())!r}")

elif args.kind == "mix":
    U = torch.load(f"{OUT}/{TAG}_u.pt")
    La = torch.load(f"{OUT}/{TAG}_later.pt")
    for a in [float(x) for x in args.alphas.split(",")]:
        lv = La["valid"][:, None].float()
        uv = U["valid"][:, None].float()
        # a row without a later target keeps the pure U target, and vice versa
        wu = a * uv + (1 - lv) * uv * (1 - a)
        wl = (1 - a) * lv + (1 - uv) * lv * a
        ids, val = sparse_add([(wu.to(dev), U["ids"], U["val"]), (wl.to(dev), La["ids"], La["val"])])
        vm = (U["valid"] & La["valid"]) if args.only_later else (U["valid"] | La["valid"])
        save(f"mix{a:g}" + ("_sub" if args.only_later else ""), ids, val, vm,
             f"{a:g} * u + {1 - a:g} * later (rows missing one part use the other)")
print("[d2 targets] done", flush=True)
