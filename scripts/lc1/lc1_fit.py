"""lc1 fit: learning curve of the best A-lens map (unstated-word question U, linear, cross-entropy) on Qwen3.5-9B.

The fitting code is scripts/w9/w9_fit.py (the fit that made .hf27/w9/maps/E_9b_spec_lin_ce_98k.pt) restricted to
question "spec" (= U), arch lin, losses l2 (ridge init) then ce, target w2, K=10 -- copied verbatim except for:
  * the train rows: for each size n the map is fitted on a subset S_n of w9's train rows tr_i (valid passages,
    rows 2000..99999). S_n = sorted(tr_i[perm[:n]]), perm = randperm(len(tr_i)) with a CPU generator seeded
    --subset_seed (0), so the subsets are nested; "all" = tr_i itself (no permutation: identical to the w9 fit).
    Everything that w9_fit derives from tr_i is derived from S_n the same way (ridge fit rows + train mean, the
    4000-row train-loss sample sub_i (seed 1), the 2000 rows of the initial tau grid, the training permutation).
  * validation rows (0..999, valid) and the test rows (1000..1999, never touched) are the w9 ones for every size.
  * all sizes run in one process (data loaded once); per layer the sizes are fitted in turn.
  * --device / --tiny / file overrides for a CPU smoke test.
Output per size label: .hf27/lc1/maps/E_9b_spec_lin_ce_<label>.pt (w9 map format, loadable by w9_alens.py) and
runs/lc1/fits/E_9b_spec_lin_ce_<label>.json (n, per layer: ridge c, val/train KL at init and best, steps, tau, a10).
A size whose map and json both exist is skipped (resumable); --force refits.
Usage: python scripts/lc1/lc1_fit.py Qwen/Qwen3.5-9B --sizes 3000,10000,30000,60000,all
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
sys.path.insert(0, f"{R}/scripts/w9")
ap = argparse.ArgumentParser()
ap.add_argument("model")
ap.add_argument("--sizes", default="3000,10000,30000,60000,all")
ap.add_argument("--subset_seed", type=int, default=0)
ap.add_argument("--layers", default=None)
ap.add_argument("--force", action="store_true")
ap.add_argument("--verbose", action="store_true")
ap.add_argument("--device", default="cuda")
ap.add_argument("--tiny", action="store_true", help="smoke test: model is a local tiny HF dir, loaded with transformers")
ap.add_argument("--xold", default=None, help="file with ['X'][layer] [N_old, d] (default .hf27/ask2/acts_<tag>.pt)")
ap.add_argument("--yold", default=None, help="file with ['Y_new'] [3, N_old, d] (default .hf27/ask5/acts_<tag>.pt)")
ap.add_argument("--newdir", default=None, help="dir with X.pt {layer: [N_new, d]} and Ys_w{k}.pt (default .hf27/w9/<tag>_new)")
ap.add_argument("--nold", type=int, default=30500)
ap.add_argument("--nval", type=int, default=1000)
ap.add_argument("--ntest", type=int, default=1000)
ap.add_argument("--maxs", type=int, default=3000)
ap.add_argument("--outdir", default=f"{R}/.hf27/lc1/maps")
ap.add_argument("--rundir", default=f"{R}/runs/lc1/fits")
ap.add_argument("--tag", default=None)
args = ap.parse_args()
torch.backends.cuda.matmul.allow_tf32 = True
M = args.model
TAG = args.tag or ("2b" if "2B" in M else "9b")
LAYERS = {"9b": [4, 8, 12, 16, 20, 24, 28], "2b": [3, 6, 9, 12, 15, 18, 21]}.get(TAG)
if args.layers:
    LAYERS = [int(x) for x in args.layers.split(",")]
XFILE = args.xold or {"9b": f"{R}/.hf27/ask2/acts_9b.pt", "2b": f"{R}/.hf27/pod_root/e1/acts_2b.pt"}[TAG]
YFILE = args.yold or f"{R}/.hf27/ask5/acts_{TAG}.pt"
NEWDIR = args.newdir or f"{R}/.hf27/w9/{TAG}_new"
NOLD, NV, NT = args.nold, args.nval, args.ntest
GRID = [1e-4, 1e-3, 3e-3, 1e-2, 3e-2, 0.1, 0.3, 1.0]
BS, EVAL_EVERY, LR_REL = 256, 50, 3e-3
PAT, MAXS = 6, args.maxs
dev = args.device
import st1_common as C  # noqa: E402
import w9_targets  # noqa: E402

C.dev = dev; w9_targets.dev = dev  # module globals read at call time (default "cuda")


def label(s):
    return "all" if s == "all" else (f"{int(s) // 1000}k" if int(s) % 1000 == 0 else str(int(s)))


SIZES = args.sizes.split(",")
stem = lambda lab: f"E_{TAG}_spec_lin_ce_{lab}"  # noqa: E731
os.makedirs(args.outdir, exist_ok=True); os.makedirs(args.rundir, exist_ok=True)
todo = [s for s in SIZES if args.force or not (os.path.exists(f"{args.outdir}/{stem(label(s))}.pt")
                                               and os.path.exists(f"{args.rundir}/{stem(label(s))}.json"))]
print(f"[lc1 fit] sizes {SIZES}; to fit {todo}", flush=True)
if not todo:
    sys.exit(0)


def load_tiny(path):
    """CPU smoke stand-in for get_lite_model: tokenizer, final norm, LM head, unembed = head(norm(v))."""
    from types import SimpleNamespace
    from transformers import AutoModelForCausalLM, AutoTokenizer
    m = AutoModelForCausalLM.from_pretrained(path, dtype=torch.float32)
    norm, head = m.model.norm.to(dev), m.lm_head.to(dev)
    return SimpleNamespace(tokenizer=AutoTokenizer.from_pretrained(path), _final_norm=norm, _lm_head=head,
                           unembed=lambda v: head(norm(v)), d_model=m.config.hidden_size)


if args.tiny:
    model = load_tiny(M)
else:
    from lite_model import get_lite_model  # noqa: E402
    model = get_lite_model(M)
C.setup(model)
Wu, V, d, gamma = C.Wu, C.V, C.d, C.gamma
unit = C.unit
t_all = time.time()

# ---------------------------------------------------------------- data (= w9_fit with --n all, question spec)
Yo = torch.load(YFILE, map_location="cpu")["Y_new"]
Ynew = torch.stack([torch.load(f"{NEWDIR}/Ys_w{k}.pt") for k in range(3)])
Y = torch.cat([Yo, Ynew], 1); del Ynew, Yo
N = Y.shape[1]
NTR = N - NV - NT
NUSE = NV + NT + NTR
Y = Y[:, :NUSE]
print(f"[lc1 fit] {M} spec (train rows {NV + NT}..{NUSE - 1}); Y {tuple(Y.shape)}", flush=True)
with torch.no_grad():
    Yk = [unit(Y[k].float()) for k in range(3)]
    del Y
    raw1 = [C.topk(y, 1, m=None)[:, 0] for y in Yk]
    junk = torch.stack([C.junk_tok[r] for r in raw1])
    keepk = ~junk
    cnt = keepk.sum(0)
    T_raw = sum(Yk[k] * keepk[k].cpu()[:, None].float() for k in range(3)) / cnt.cpu().clamp_min(1)[:, None].float()
    valid = (cnt > 0).cpu()
    word = C.topk(T_raw, 10)[:, 0]
    wk = keepk.float() / cnt.clamp_min(1).float()
    ids, val = w9_targets.TARGETS["w2"](C, Yk, wk, 10, 1.0)
    del Yk
print(f"[lc1 fit] wordings dropped {int(junk.sum())}/{3 * NUSE}; passages dropped {int((~valid).sum())}; targets built "
      f"{time.time() - t_all:.0f}s", flush=True)
tr_m = valid.clone(); tr_m[:NV + NT] = False
va_m = valid.clone(); va_m[NV:] = False
tr_all = torch.nonzero(tr_m)[:, 0].to(dev)
va_i = torch.nonzero(va_m)[:, 0].to(dev)
perm0 = torch.randperm(len(tr_all), generator=torch.Generator().manual_seed(args.subset_seed)).to(dev)
SUB = {}
for s in todo:
    if s == "all":
        SUB[s] = tr_all
    else:
        assert BS <= int(s) <= len(tr_all), (s, len(tr_all))
        SUB[s] = tr_all[perm0[:int(s)]].sort().values
for s in todo:  # nestedness check (subsets of the same permutation prefix)
    for s2 in todo:
        if s != "all" and (s2 == "all" or int(s2) >= int(s)):
            assert torch.isin(SUB[s], SUB[s2]).all()
Tt = T_raw.to(dev)
del T_raw
Ik, Pv = ids.long().to(dev), val.to(dev)
Hp = (torch.where(Pv > 0, Pv * Pv.clamp_min(1e-30).log(), torch.zeros_like(Pv))).sum(-1)
del ids, val
print(f"[lc1 fit] train (all) {len(tr_all)}, val {len(va_i)}; sizes {[len(SUB[s]) for s in todo]}", flush=True)
Xo = torch.load(XFILE, map_location="cpu")["X"]
Xn = torch.load(f"{NEWDIR}/X.pt")
print(f"[lc1 fit] X loaded {time.time() - t_all:.0f}s", flush=True)
Wk = Wu.float()
tr_i = sub_i = None  # set per size (globals used by loss / train, as in w9_fit)


class Ridge:  # verbatim from w9_fit.py (= ask3_fit9.py)
    def __init__(self, X):
        self.mx = X.mean(0)
        self.Xc = (X - self.mx).double()
        s, U = torch.linalg.eigh(self.Xc.T @ self.Xc)
        self.s, self.U = s.clamp_min(0), U
        self.scale = self.s.mean().item()

    def setY(self, Y):
        self.my = Y.mean(0)
        self.UtB = self.U.T @ (self.Xc.T @ (Y - self.my).double())

    def W(self, c):
        return (self.U @ (self.UtB / (self.s + c * self.scale)[:, None])).float()


def fwd(X, rows, P):
    return (X[rows] - P["mx"]) @ P["W"] + P["b"]


def loss_fn(X, rows, P, kind):
    if len(rows) > BS and not torch.is_grad_enabled():
        return sum(loss_fn(X, rows[i:i + BS], P, kind) * len(rows[i:i + BS]) for i in range(0, len(rows), BS)) / len(rows)
    h = fwd(X, rows, P)
    if kind == "l2":
        return (h - Tt[rows]).pow(2).mean()
    lg = P["logt"].exp() * (unit(h) * gamma) @ Wk.T
    lq = lg.gather(1, Ik[rows]) - torch.logsumexp(lg, -1, keepdim=True)
    return (Hp[rows] - (Pv[rows] * lq).sum(-1)).mean()


@torch.no_grad()
def a10(X, P, rows):
    return C.agree(C.topk(torch.cat([fwd(X, rows[i:i + BS], P) for i in range(0, len(rows), BS)])), word[rows]).float().mean().item()


def train(X, P0, l):
    """= w9_fit.train(X, P0, "ce", "lin", l)."""
    kind = "ce"
    P = {k: v.clone().requires_grad_(k not in ("mx", "sx")) for k, v in P0.items()}
    groups = [{"params": [P["W"]], "lr": LR_REL * P0["W"].std().item(), "weight_decay": 0.0},
              {"params": [P["b"]], "lr": LR_REL * P0["b"].std().item(), "weight_decay": 0.0},
              {"params": [P["logt"]], "lr": 1e-2, "weight_decay": 0.0}]
    opt = torch.optim.Adam(groups)
    with torch.no_grad():
        g = [(loss_fn(X, tr_i[:2000], {**P, "logt": torch.tensor(float(a), device=dev)}, kind).item(), a)
             for a in (-1.0, -0.5, 0.0, 0.5, 1.0)]
        P["logt"].fill_(min(g)[1])
        v0 = loss_fn(X, va_i, P, kind).item()
        tr0 = loss_fn(X, sub_i, P, kind).item()
        best = (v0, 0, {k: v.detach().clone() for k, v in P.items()})
    gen = torch.Generator(device=dev).manual_seed(l)
    step, bad, t0 = 0, 0, time.time()
    while step < MAXS and bad < PAT:
        perm = tr_i[torch.randperm(len(tr_i), device=dev, generator=gen)]
        for i in range(0, len(perm) - BS + 1, BS):
            loss = loss_fn(X, perm[i:i + BS], P, kind)
            opt.zero_grad(set_to_none=True)
            loss.backward()
            opt.step()
            step += 1
            if step % EVAL_EVERY == 0:
                with torch.no_grad():
                    vk = loss_fn(X, va_i, P, kind).item()
                if args.verbose:
                    print(f"      lin-ce step {step}: batch {loss.item():.4f} val {vk:.4f}", flush=True)
                if vk < best[0] - 1e-4:
                    best, bad = (vk, step, {k: v.detach().clone() for k, v in P.items()}), 0
                else:
                    bad += 1
                if bad >= PAT or step >= MAXS:
                    break
    with torch.no_grad():
        Pb = best[2]
        rep = dict(val0=v0, val=best[0], train0=tr0, train=loss_fn(X, sub_i, Pb, kind).item(), step=best[1],
                   stopped=step, seconds=time.time() - t0, a10=a10(X, Pb, va_i), tau=float(Pb["logt"].exp()))
    return Pb, rep


def pack(P, c=None):  # = w9_fit.pack (lin)
    sc = P["W"].abs().max().item() or 1.0
    m = dict(mx=P["mx"].cpu(), W=(P["W"] / sc).half().cpu(), scale=sc, my=P["b"].detach().cpu(), c=c)
    if "logt" in P:
        m["tau"] = float(P["logt"])
    return m


maps = {s: {} for s in todo}
reps = {s: {} for s in todo}
for l in LAYERS:
    X = torch.cat([Xo[l][:NOLD], Xn[l]])[:NUSE].float().to(dev)
    for s in todo:
        tr_i = SUB[s]
        sub_i = tr_i[torch.randperm(len(tr_i), generator=torch.Generator().manual_seed(1))[:4000].to(dev)]
        t0 = time.time()
        r = Ridge(X[tr_i])
        r.setY(Tt[tr_i])
        mx = r.mx
        sc = [a10(X, dict(mx=mx, W=r.W(c_), b=r.my), va_i) for c_ in GRID]
        bi = max(range(len(GRID)), key=lambda i: (sc[i], i))
        c = GRID[bi]
        L2 = dict(mx=mx, W=r.W(c), b=r.my.clone())
        del r
        if dev == "cuda":
            torch.cuda.empty_cache()
        with torch.no_grad():
            r2 = dict(c=c, a10_by_c=sc, val=loss_fn(X, va_i, L2, "l2").item(), train=loss_fn(X, sub_i, L2, "l2").item(),
                      a10=sc[bi], seconds=time.time() - t0)
        CE, rep = train(X, {**L2, "logt": torch.zeros((), device=dev)}, l)
        rep["ridge"] = r2
        maps[s][l] = pack(CE); reps[s][l] = rep
        print(f"[lc1 {label(s)} n={len(tr_i)}] L{l} ridge c={c:g} a10 {r2['a10']:.3f} | lin_ce: val KL {rep['val0']:.3f} -> "
              f"{rep['val']:.4f} (train {rep['train0']:.3f} -> {rep['train']:.3f}) step {rep['step']}/{rep['stopped']} "
              f"a10 {rep['a10']:.3f} ({rep['seconds']:.0f}s)", flush=True)
        del CE, L2
    del X
    if dev == "cuda":
        torch.cuda.empty_cache()
for s in todo:
    st = stem(label(s))
    torch.save(maps[s], f"{args.outdir}/{st}.pt")
    json.dump(dict(args=vars(args), size=s, n_train=len(SUB[s]), n_val=len(va_i),
                   layers={str(k): v for k, v in reps[s].items()}), open(f"{args.rundir}/{st}.json", "w"), indent=1)
    print(f"[lc1 fit] saved {args.outdir}/{st}.pt", flush=True)
print(f"[lc1 fit] done {time.time() - t_all:.0f}s", flush=True)
