"""d2 fit: A-lens maps trained with the cross-entropy recipe of the best A-lens (w9 / q2 lin_ce), model-agnostic.

Two modes, per readout layer l, on passage activations X (last token of a raw passage) and a sparse target p
(scripts/d2/d2_targets.py):
  lin    out(h) = (h - mx) W + c                       (stand-alone A-lens map; init from --init_map, w9 format)
  onjpp  out(h) = unit(J++_l h) + (h - mx) D + c       (I1: correction trained ON TOP OF frozen J++)
         D, c init "zero" (starts exactly at J++) or "umap" (= lam * the U map / s_l, s_l = mean RMS of the U map's
         output on train passages: starts at the current combination unit(J++ h) + lam * unit(A h), linearised)
Loss: KL(p || softmax(tau * unembed(unit(out) * gamma)))  [full vocabulary, learned tau, = q2_fit / w9_fit lin_ce]
      + mu * (|D|^2 + |c|^2) / (|D_ref|^2 + |c_ref|^2)      (onjpp only; ref = lam * U map / s_l; mu "inf" = D, c fixed
      at 0, i.e. exactly J++). Adam (lr 3e-3 x std(ref)), batch 256, eval every 50 steps, patience 6, max 3000
      steps, early stop on val KL (penalty excluded). Split: val rows 0..999, rows 1000..1999 NEVER used, train 2000..N-1.

Usage (9B, I1 grid, both inits):
  python scripts/d2/d2_fit.py Qwen/Qwen3.5-9B --mode onjpp --target .hf27/d2/targets/9b_u.pt \
      --umap .hf27/w9/maps/E_9b_spec_lin_ce_98k.pt --lam 0.5 --inits zero,umap --mus inf,100,10,1,0.1,0 --out I1_u
Other models: --tag 27b --layers 16,24,... --x '<file>[@key][#nrows],<file>...' (row-concatenated; each file is a
  dict layer -> [n, d] tensor, or a dict whose [key] is) --jpp <J++ lens file (workspace_lens.utils.load_lens_file)>.
  Defaults for 9b / 2b are the w9 files (.hf27/ask2/acts_9b.pt@X#30500,.hf27/w9/9b_new/X.pt; 2b: pod_root/e1).
Output: .hf27/d2/maps/<tag>_<out>_<init>_mu<mu>.pt  (onjpp: {l: dict(mx, D fp16 /scale, scale, c, tau, mu)} +
        "_meta"; lin: w9 map format {l: dict(mx, W fp16 /scale, scale, my, tau)} loadable by q2_alens.py Q2_MAPS)
        runs/d2/fits/<tag>_<out>.json (per layer and setting: val KL at init / best, step, |D| / |D_ref|, tau).
"""
import argparse
import json
import os
import sys
import time

import torch

R = "/workspace/o-lens-improvement"
sys.path.insert(0, f"{R}/scripts/st1")
sys.path.insert(0, f"{R}/scripts/perf1")
ap = argparse.ArgumentParser()
ap.add_argument("model")
ap.add_argument("--mode", choices=["lin", "onjpp"], required=True)
ap.add_argument("--target", required=True)
ap.add_argument("--out", required=True)
ap.add_argument("--tag", default=None)
ap.add_argument("--layers", default=None)
ap.add_argument("--x", default=None)
ap.add_argument("--jpp", default=None)
ap.add_argument("--umap", default=None, help="U map (w9 format) for the onjpp 'umap' init and the penalty scale")
ap.add_argument("--lam", type=float, default=0.5, help="lam of the current J++ + A-lens combination")
ap.add_argument("--inits", default="zero,umap", help="onjpp: zero,umap; lin: path of the init map (w9 format)")
ap.add_argument("--mus", default="inf,100,10,1,0.1,0")
ap.add_argument("--max_steps", type=int, default=3000)
ap.add_argument("--patience", type=int, default=6)
ap.add_argument("--jpp_mix", type=float, default=0.0,
                help="onjpp: target = (1-b) * p + b * J++'s own top-10 (kept word tokens, softmax over the 10 logits, "
                     "= the w2 rule applied to unembed(unit(J++ h))), per layer")
ap.add_argument("--nval", type=int, default=1000)
ap.add_argument("--ntest", type=int, default=1000)
args = ap.parse_args()
torch.backends.cuda.matmul.allow_tf32 = True
M = args.model
TAG = args.tag or ("27b" if "27B" in M else "2b" if "2B" in M else "9b")
LAYERS = [int(x) for x in args.layers.split(",")] if args.layers else \
    {"9b": [4, 8, 12, 16, 20, 24, 28], "2b": [3, 6, 9, 12, 15, 18, 21]}[TAG]
XSPEC = args.x or {"9b": ".hf27/ask2/acts_9b.pt@X#30500,.hf27/w9/9b_new/X.pt",
                   "2b": ".hf27/pod_root/e1/acts_2b.pt@X#30500,.hf27/w9/2b_new/X.pt"}[TAG]
JPPF = args.jpp or {"9b": "artifacts/baselines/jpp9b_prefit.pt", "2b": "artifacts/baselines/jpp_prefit.pt"}.get(TAG)
BS, EVAL_EVERY, LR_REL = 256, 50, 3e-3
dev = "cuda"
from lite_model import get_lite_model  # noqa: E402
import st1_common as C  # noqa: E402

model = get_lite_model(M)
C.setup(model)
Wk, gamma, unit = C.Wu.float(), C.gamma, C.unit
os.makedirs(f"{R}/.hf27/d2/maps", exist_ok=True); os.makedirs(f"{R}/runs/d2/fits", exist_ok=True)
t_all = time.time()


def P_(p):
    return p if p.startswith("/") else f"{R}/{p}"


# ---------------------------------------------------------------- data
T = torch.load(P_(args.target))
valid = T["valid"].clone()
N = len(valid)
Ik0, Pv0 = T["ids"].long().to(dev), T["val"].float().to(dev)


def set_target(Ij=None, Pj=None, b=0.0):
    global Ik, Pv, Hp
    if Ij is None:
        Ik, Pv = Ik0, Pv0
    else:
        Ik, Pv = torch.cat([Ik0, Ij], 1), torch.cat([(1 - b) * Pv0, b * Pj], 1)
    Hp = torch.where(Pv > 0, Pv * Pv.clamp_min(1e-30).log(), torch.zeros_like(Pv)).sum(-1)  # (const; dup ids ignored)


set_target()
tr_m = valid.clone(); tr_m[:args.nval + args.ntest] = False
va_m = valid.clone(); va_m[args.nval:] = False
tr_i, va_i = (torch.nonzero(m)[:, 0].to(dev) for m in (tr_m, va_m))
sub_i = tr_i[torch.randperm(len(tr_i), generator=torch.Generator().manual_seed(1))[:4000].to(dev)]
print(f"[d2 fit] {M} mode {args.mode} target {args.target} ({T.get('note', '')}): N {N}, train {len(tr_i)}, "
      f"val {len(va_i)}", flush=True)
XS = []
for spec in XSPEC.split(","):
    path, key, n = spec, None, None
    if "#" in path:
        path, n = path.split("#"); n = int(n)
    if "@" in path:
        path, key = path.split("@")
    o = torch.load(P_(path), map_location="cpu", mmap=True)
    XS.append((o[key] if key else o, n))
print(f"[d2 fit] X sources {XSPEC} ({time.time() - t_all:.0f}s)", flush=True)


def layer_X(l):
    X = torch.cat([x[l][:n] if n else x[l] for x, n in XS])
    assert X.shape[0] >= N, (X.shape, N)
    return X[:N].float().to(dev)


JPP = None
if args.mode == "onjpp":
    sys.path.insert(0, f"{R}/src")
    from workspace_lens.utils import load_lens_file
    JPP = {int(l): v.float() for l, v in load_lens_file(P_(JPPF), hf_model_name=M).jacobians_L_dict_FN.items()}
UMAP = torch.load(P_(args.umap), map_location="cpu") if args.umap else None


def umap_layer(l):
    v = UMAP[l]
    return v["mx"].to(dev).float(), v["W"].to(dev).float() * v["scale"], v["my"].to(dev).float()


# ---------------------------------------------------------------- model
def fwd(X, B, rows, P):
    out = (X[rows] - P["mx"]) @ P["D"] + P["c"]
    return out if B is None else out + B[rows]


def kl(X, B, rows, P):
    if len(rows) > BS and not torch.is_grad_enabled():
        return sum(kl(X, B, rows[i:i + BS], P) * len(rows[i:i + BS]) for i in range(0, len(rows), BS)) / len(rows)
    lg = P["logt"].exp() * (unit(fwd(X, B, rows, P)) * gamma) @ Wk.T
    lq = lg.gather(1, Ik[rows]) - torch.logsumexp(lg, -1, keepdim=True)
    return (Hp[rows] - (Pv[rows] * lq).sum(-1)).mean()


def train(X, B, P0, ref, mu, seed):
    fixed = mu == float("inf")
    P = {k: v.clone().requires_grad_(k in ("D", "c", "logt") and not (fixed and k != "logt")) for k, v in P0.items()}
    Rn = (ref["D"].pow(2).sum() + ref["c"].pow(2).sum()).item()
    opt = torch.optim.Adam(([] if fixed else
                            [{"params": [P["D"]], "lr": LR_REL * ref["D"].std().item()},
                             {"params": [P["c"]], "lr": LR_REL * ref["c"].std().item()}])
                           + [{"params": [P["logt"]], "lr": 1e-2}])
    with torch.no_grad():
        g = [(kl(X, B, tr_i[:2000], {**P, "logt": torch.tensor(float(a), device=dev)}).item(), a)
             for a in (-1.0, -0.5, 0.0, 0.5, 1.0, 1.5, 2.0)]
        P["logt"].fill_(min(g)[1])
        v0, tr0 = kl(X, B, va_i, P).item(), kl(X, B, sub_i, P).item()
        best = (v0, 0, {k: v.detach().clone() for k, v in P.items()})
    gen = torch.Generator(device=dev).manual_seed(seed)
    step, bad, t0 = 0, 0, time.time()
    maxs = 400 if fixed else args.max_steps
    while step < maxs and bad < args.patience:
        perm = tr_i[torch.randperm(len(tr_i), device=dev, generator=gen)]
        for i in range(0, len(perm) - BS + 1, BS):
            loss = kl(X, B, perm[i:i + BS], P)
            if mu > 0 and not fixed:
                loss = loss + mu * (P["D"].pow(2).sum() + P["c"].pow(2).sum()) / Rn
            opt.zero_grad(set_to_none=True)
            loss.backward()
            opt.step()
            step += 1
            if step % EVAL_EVERY == 0:
                with torch.no_grad():
                    vk = kl(X, B, va_i, P).item()
                if vk < best[0] - 1e-4:
                    best, bad = (vk, step, {k: v.detach().clone() for k, v in P.items()}), 0
                else:
                    bad += 1
                if bad >= args.patience or step >= maxs:
                    break
    with torch.no_grad():
        Pb = best[2]
        rel = ((Pb["D"].pow(2).sum() + Pb["c"].pow(2).sum()).item() / Rn) ** 0.5
        rep = dict(val0=v0, val=best[0], train0=tr0, train=kl(X, B, sub_i, Pb).item(), step=best[1], stopped=step,
                   seconds=time.time() - t0, tau=float(Pb["logt"].exp()), rel_norm=rel,
                   D_rel=(Pb["D"].pow(2).sum().item() / ref["D"].pow(2).sum().item()) ** 0.5)
    return Pb, rep


def pack(P, mode):
    sc = P["D"].abs().max().item() or 1.0
    if mode == "lin":
        return dict(mx=P["mx"].cpu(), W=(P["D"] / sc).half().cpu(), scale=sc, my=P["c"].detach().cpu(),
                    tau=float(P["logt"]))
    return dict(mx=P["mx"].cpu(), D=(P["D"] / sc).half().cpu(), scale=sc, c=P["c"].detach().cpu(),
                tau=float(P["logt"]))


mus = [float(m) for m in args.mus.split(",")] if args.mode == "onjpp" else [0.0]
inits = args.inits.split(",")
maps = {(i, m): {} for i in inits for m in mus}
reps = {f"{i}_mu{m:g}": {} for i in inits for m in mus}
for l in LAYERS:
    X = layer_X(l)
    B = None
    if args.mode == "onjpp":
        J = JPP[l].to(dev)
        B = torch.cat([unit(X[i:i + 4096] @ J.T) for i in range(0, N, 4096)])
        del J
        if args.jpp_mix > 0:
            keep = ~C.nonword & ~C.junk_tok
            js = []
            for i in range(0, N, 1024):
                lg = ((unit(B[i:i + 1024]) * gamma) @ Wk.T).masked_fill(~keep, float("-inf"))
                vv, ii = lg.topk(10, -1)
                js.append((ii, torch.softmax(vv, -1)))
            set_target(torch.cat([a for a, _ in js]), torch.cat([b for _, b in js]), args.jpp_mix)
            del js
        mx_u, W_u, my_u = umap_layer(l)
        with torch.no_grad():
            s = torch.cat([((X[r] - mx_u) @ W_u + my_u).pow(2).mean(-1).sqrt() for r in sub_i.split(1024)]).mean()
        ref = dict(D=args.lam * W_u / s, c=args.lam * (my_u + (X[tr_i].mean(0) - mx_u) @ W_u) / s,
                   mx=X[tr_i].mean(0))
        # (h - mx_u) W + my = (h - mx) W + (my + (mx - mx_u) W): the same map re-centred on this training mean
    for init in inits:
        if args.mode == "onjpp":
            P0 = dict(mx=ref["mx"], D=ref["D"].clone() if init == "umap" else torch.zeros_like(ref["D"]),
                      c=ref["c"].clone() if init == "umap" else torch.zeros_like(ref["c"]),
                      logt=torch.zeros((), device=dev))
        else:
            m = torch.load(P_(init), map_location="cpu")[l]
            mx0, W0, my0 = m["mx"].to(dev).float(), m["W"].to(dev).float() * m["scale"], m["my"].to(dev).float()
            ref = dict(D=W0, c=my0)
            P0 = dict(mx=mx0, D=W0.clone(), c=my0.clone(), logt=torch.zeros((), device=dev))
        for mu in mus:
            Pb, rep = train(X, B, P0, ref, mu, l)
            maps[(init, mu)][l] = pack(Pb, args.mode)
            reps[f"{init}_mu{mu:g}"][l] = rep
            print(f"[{TAG} {args.out}] L{l} {args.mode} init {init if args.mode == 'onjpp' else 'map'} mu {mu:g}: val KL "
                  f"{rep['val0']:.3f} -> {rep['val']:.3f} (train {rep['train0']:.3f} -> {rep['train']:.3f}) step "
                  f"{rep['step']}/{rep['stopped']} |D,c|/|ref| {rep['rel_norm']:.3f} tau {rep['tau']:.1f} "
                  f"({rep['seconds']:.0f}s)", flush=True)
            del Pb
    del X, B
    torch.cuda.empty_cache()
for (init, mu), m in maps.items():
    stem = f"{TAG}_{args.out}" + (f"_{init}_mu{mu:g}" if args.mode == "onjpp" else "")
    if args.mode == "onjpp":
        m["_meta"] = dict(mode=args.mode, init=init, mu=mu, lam=args.lam, target=args.target, umap=args.umap, jpp=JPPF,
                          model=M)
    torch.save(m, f"{R}/.hf27/d2/maps/{stem}.pt")
    print(f"[d2 fit] saved .hf27/d2/maps/{stem}.pt", flush=True)
json.dump(dict(args=vars(args), fits={k: {str(l): r for l, r in v.items()} for k, v in reps.items()}),
          open(f"{R}/runs/d2/fits/{TAG}_{args.out}.json", "w"), indent=1)
print(f"[d2 fit] done {time.time() - t_all:.0f}s", flush=True)
