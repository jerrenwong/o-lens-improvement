"""mp1 fit = scripts/ph1/ph1_fit.py with three changes: the targets file names its chunk list (mp1_targets.py,
several collection dirs), outputs go to .hf27/mp1/maps and runs/mp1/fits, and the ridge normal equations are
accumulated in row chunks (same result, less GPU memory). Original docstring:
ph1 fit: linear A-lens maps on the ph1 rows (single uncentred activation h_p -> target of position p), per readout
layer: ridge init, then the cross-entropy refinement of the best A-lens recipe (= scripts/d2/d2_fit.py --mode lin:
KL(p || softmax(tau * unembed_n(unit((h - mx) W + c)))), unembed_n(v) = (v * gamma) @ W_U^T, full vocabulary, learned
tau from the 7-point grid, Adam lr 3e-3 x std(init), batch 256, eval every 50 steps, patience 6, max 3000 steps, early
stop on val KL). d2_fit itself is not reused because it hard-codes CUDA, its X sources and a row-index split; the loss
and optimiser settings are copied verbatim.
Ridge (as scripts/w27/w27_fit.py Ridge / w9_fit): W = (Xc^T Xc + c I)^-1 Xc^T T on the train rows, Xc = X - mean,
T = the target file's ridge target (centred or uncentred mean unit answer state); c = g x mean eigenvalue, g in GRID,
chosen by val KL (tau re-optimised on the grid for each g).
Input: the ph1 collection (X_L<l>.pt per chunk) and a targets file (scripts/ph1/ph1_targets.py); train = split 0 rows,
val = split 1 rows (split 2 = test, never used).
Output: .hf27/ph1/maps/<tag>_<name>.pt (w9 map format {l: dict(mx, W fp16 /scale, scale, my, tau)}, no other keys ->
loadable by auto/candidates/q2_alens.py Q2_MAPS / auto/candidates/ph1_alens.py PH1_MAP / w27_alens.py W27_MAP) and
.hf27/ph1/maps/<tag>_<name>_ridge.pt (the ridge init alone), runs/ph1/fits/<tag>_<name>.json.
Usage: python ph1_fit.py <hf model | tiny dir> --target c|u [--name ph1c] [--layers 4,8] [--max_steps 3000]
"""
import argparse
import glob
import json
import os
import sys
import time

import torch

sys.path.insert(0, f"{os.path.dirname(os.path.abspath(__file__))}/../ph1")
from ph1_common import DEV, LAYERS, P_, R, load_model, log, setup_C, tag_of, unit  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("model")
ap.add_argument("--target", required=True, help="c | u | path of a targets file")
ap.add_argument("--dir", default="")
ap.add_argument("--name", default="")
ap.add_argument("--layers", default="")
ap.add_argument("--max_steps", type=int, default=3000)
ap.add_argument("--patience", type=int, default=6)
ap.add_argument("--grid", default="1e-4,1e-3,3e-3,1e-2,3e-2,0.1,0.3,1.0")
ap.add_argument("--no_ce", action="store_true", help="ridge only")
args = ap.parse_args()
if DEV == "cuda":
    torch.backends.cuda.matmul.allow_tf32 = True
TAG = tag_of(args.model)
D = P_(args.dir or f".hf27/ph1/{TAG}")
LAY = [int(x) for x in args.layers.split(",")] if args.layers else LAYERS[TAG]
TF = P_(args.target)
NAME = args.name or f"ph1{args.target}"
GRID = [float(x) for x in args.grid.split(",")]
BS, EVAL_EVERY, LR_REL = 256, 50, 3e-3
OUT, ROUT = P_(".hf27/mp1/maps"), P_("runs/mp1/fits")  # env: w27p
os.makedirs(OUT, exist_ok=True); os.makedirs(ROUT, exist_ok=True)
t_all = time.time()

model = load_model(args.model, lite=True)
C = setup_C(model)
Wk, gamma = C.Wu.float(), C.gamma
TG = torch.load(TF)
valid, split = TG["valid"], TG["split"]
N = len(valid)
Ik, Pv = TG["ids"].long().to(DEV), TG["val"].float().to(DEV)
Hp = torch.where(Pv > 0, Pv * Pv.clamp_min(1e-30).log(), torch.zeros_like(Pv)).sum(-1)
tr_i = torch.nonzero(valid & (split == 0))[:, 0].to(DEV)
va_i = torch.nonzero(valid & (split == 1))[:, 0].to(DEV)
sub_i = tr_i[torch.randperm(len(tr_i), generator=torch.Generator().manual_seed(1))[:4000].to(DEV)]
metas = TG["chunks"]
log(f"[ph1 fit {NAME}] {TF} ({TG['note']}): N {N}, train {len(tr_i)}, val {len(va_i)}, layers {LAY}")


def layer_X(l):
    X = torch.cat([torch.load(f"{os.path.dirname(m)}/X_L{l}.pt") for m in metas])
    assert X.shape[0] == N, (X.shape, N)
    return X.to(DEV).float()


def kl(X, rows, Pm):
    if len(rows) > BS and not torch.is_grad_enabled():
        return sum(kl(X, rows[i:i + BS], Pm) * len(rows[i:i + BS]) for i in range(0, len(rows), BS)) / len(rows)
    out = (X[rows] - Pm["mx"]) @ Pm["D"] + Pm["c"]
    lg = Pm["logt"].exp() * (unit(out) * gamma) @ Wk.T
    lq = lg.gather(1, Ik[rows]) - torch.logsumexp(lg, -1, keepdim=True)
    return (Hp[rows] - (Pv[rows] * lq).sum(-1)).mean()


@torch.no_grad()
def best_tau(X, Pm, rows):
    g = [(kl(X, rows, {**Pm, "logt": torch.tensor(float(a), device=DEV)}).item(), a)
         for a in (-1.0, -0.5, 0.0, 0.5, 1.0, 1.5, 2.0)]
    return min(g)


@torch.no_grad()
def ridge(X, T):
    mx = X[tr_i].mean(0)
    my = T[tr_i].mean(0)
    G = torch.zeros(X.shape[1], X.shape[1], dtype=torch.float64, device=DEV)
    B = torch.zeros(X.shape[1], T.shape[1], dtype=torch.float64, device=DEV)
    for i in range(0, len(tr_i), 32768):
        r = tr_i[i:i + 32768]
        Xc = (X[r] - mx).double()
        G += Xc.T @ Xc
        B += Xc.T @ T[r].double()
    s, U = torch.linalg.eigh(G)
    s = s.clamp_min(0)
    UtXtT = U.T @ B
    del G, B, Xc
    res = []
    for g in GRID:
        W = (U @ (UtXtT / (s + g * s.mean())[:, None])).float()
        Pm = dict(mx=mx, D=W, c=my, logt=torch.zeros((), device=DEV))
        v, a = best_tau(X, Pm, va_i)
        res.append((v, g, a, W))
        log(f"      ridge g {g:g}: val KL {v:.4f} (logt {a})")
    v, g, a, W = min(res, key=lambda r: r[0])
    return dict(mx=mx, D=W, c=my, logt=torch.tensor(float(a), device=DEV)), dict(g=g, val=v, all=[(r[1], r[0]) for r in res])


def train(X, P0, seed):
    Pm = {k: v.clone().requires_grad_(k in ("D", "c", "logt")) for k, v in P0.items()}
    opt = torch.optim.Adam([{"params": [Pm["D"]], "lr": LR_REL * P0["D"].std().item()},
                            {"params": [Pm["c"]], "lr": LR_REL * P0["c"].std().item()},
                            {"params": [Pm["logt"]], "lr": 1e-2}])
    with torch.no_grad():
        v0, tr0 = kl(X, va_i, Pm).item(), kl(X, sub_i, Pm).item()
        best = (v0, 0, {k: v.detach().clone() for k, v in Pm.items()})
    gen = torch.Generator(device=DEV).manual_seed(seed)
    step, bad, t0 = 0, 0, time.time()
    bs = min(BS, max(8, len(tr_i) // 2))
    while step < args.max_steps and bad < args.patience:
        perm = tr_i[torch.randperm(len(tr_i), device=DEV, generator=gen)]
        for i in range(0, len(perm) - bs + 1, bs):
            loss = kl(X, perm[i:i + bs], Pm)
            opt.zero_grad(set_to_none=True)
            loss.backward()
            opt.step()
            step += 1
            if step % EVAL_EVERY == 0:
                with torch.no_grad():
                    vk = kl(X, va_i, Pm).item()
                if vk < best[0] - 1e-4:
                    best, bad = (vk, step, {k: v.detach().clone() for k, v in Pm.items()}), 0
                else:
                    bad += 1
                if bad >= args.patience or step >= args.max_steps:
                    break
    with torch.no_grad():
        Pb = best[2]
        rep = dict(val0=v0, val=best[0], train0=tr0, train=kl(X, sub_i, Pb).item(), step=best[1], stopped=step,
                   seconds=time.time() - t0, tau=float(Pb["logt"].exp()))
    return Pb, rep


@torch.no_grad()
def agree10(X, Pm, rows):
    """val: mean share of the target's top-5 (by weight, NORM groups) found in the map's filtered top-10."""
    hits = []
    for i in range(0, len(rows), 512):
        r = rows[i:i + 512]
        out = (X[r] - Pm["mx"]) @ Pm["D"] + Pm["c"]
        top = C.topk(out, 10)
        tgt = Ik[r, :5]
        hits.append((C.NORM[tgt][:, :, None] == C.NORM[top][:, None, :]).any(-1).float().mean(-1))
    return torch.cat(hits).mean().item()


def pack(Pm):
    sc = Pm["D"].abs().max().item() or 1.0
    return dict(mx=Pm["mx"].cpu(), W=(Pm["D"] / sc).half().cpu(), scale=sc, my=Pm["c"].detach().cpu(),
                tau=float(Pm["logt"]))


maps, rmaps, reps = {}, {}, {}
T = TG["T"].to(DEV).float()
for l in LAY:
    X = layer_X(l)
    log(f"   L{l}: X {tuple(X.shape)} ({time.time() - t_all:.0f}s)")
    P0, rr = ridge(X, T)
    rmaps[l] = pack(P0)
    rep = dict(ridge=rr, ridge_agree10=agree10(X, P0, va_i))
    if not args.no_ce:
        Pb, r2 = train(X, P0, l)
        rep.update(r2, agree10=agree10(X, Pb, va_i))
        maps[l] = pack(Pb)
        log(f"[{TAG} {NAME}] L{l}: ridge g {rr['g']:g} val KL {rr['val']:.3f}; CE val KL {r2['val0']:.3f} -> "
            f"{r2['val']:.3f} (train {r2['train0']:.3f} -> {r2['train']:.3f}) step {r2['step']}/{r2['stopped']} tau "
            f"{r2['tau']:.1f}; val top-5-in-top-10 ridge {rep['ridge_agree10']:.3f} CE {rep['agree10']:.3f} "
            f"({r2['seconds']:.0f}s)")
    reps[l] = rep
    del X
# no "_meta" key in the map files: q2_alens / w9_alens iterate every key as a layer (meta goes to the json)
torch.save(rmaps, f"{OUT}/{TAG}_{NAME}_ridge.pt")
if maps:
    torch.save(maps, f"{OUT}/{TAG}_{NAME}.pt")
json.dump(dict(args=vars(args), meta=dict(target=TF, note=TG["note"], model=args.model, layers=LAY), fits={str(l): r for l, r in reps.items()}), open(f"{ROUT}/{TAG}_{NAME}.json", "w"),
          indent=1)
log(f"[ph1 fit {NAME}] saved {OUT}/{TAG}_{NAME}{'' if maps else '_ridge'}.pt; done {time.time() - t_all:.0f}s")
