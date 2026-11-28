"""w27_fit2 = w27_fit.py with --target / --target_mid (default the U files; A7: .hf27/w27/targets_q8.pt,
targets_q8mid.pt).

w27 fit (Qwen3.6-27B A-lens variants, U question only, cross-entropy to the w2 target of scripts/w27/w27_targets.py).
Per readout layer (default 24,32,40,48,56):
  a1  plain recipe = scripts/w9/w9_fit.py lin_ce: map(h) = (h - mx) W + b; ridge init (penalty c from w9's GRID x mean
      eigenvalue, chosen on val by top-10 agreement with the elicited word), then KL(p || softmax(tau * unembed_n(unit(
      map(h))))) with Adam lr 3e-3 x std(init), batch 256, eval every 50 steps, patience 6, max 3000 steps, early stop
      on val KL. (unembed_n(v) = (v * gamma) @ W_U^T, gamma = final-norm weight: the model's own unembed of unit(v).)
      Train rows 2000..99999 (valid), val 0..999 (test 1000..1999 never used).
  a2  on top of J++ (frozen, artifacts/baselines/jpp27b_released.pt): v(h) = unit(J++ h) + D (h - mx) + c,
      loss KL(p || softmax(tau * unembed_n(unit(v)))) + mu * ||D'||_F^2 with D' = D * s (s = RMS of the centred train X,
      so D' acts on unit-scale inputs); D = 0, c = 0 at init; tau init by w9's 5-point grid; Adam (D' lr --lr_d, c lr
      1e-3, logt 1e-2); same batch / eval / patience / max as a1; early stop on val KL (without the penalty).
  a3  as a1 but on POOLED inputs: plain passages (rows as a1) + chat-wrapped positions of .hf27/w27/chat (last content
      token + 9 template tokens: target = the passage's U answer; 2 earlier content positions: target = U answer for
      the passage truncated there, targets_mid.pt). Early stop on the mean of three val KLs (plain, chat-tail, mid).
Every variant also reports the final val KL on the three val groups (plain / chat tail / mid) when chat data exists.
Output: .hf27/w27/maps/<name>.pt (w9 map format: per layer mx, W/scale, scale, my [, tau]; for a2 the map is D, c,
so lens = unit(J++ h) + map(h)) + runs/w27/fits/<name>.json.
Usage: python w27_fit.py a1|a2|a3 [--mu 1e-4] [--name NAME] [--layers 24,32,40,48,56] [--smoke]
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
ap.add_argument("variant", choices=["a1", "a2", "a3"])
ap.add_argument("--mu", type=float, default=1e-4)
ap.add_argument("--lr_d", type=float, default=3e-5)
ap.add_argument("--name", default="")
ap.add_argument("--layers", default="24,32,40,48,56")
ap.add_argument("--max_steps", type=int, default=3000)
ap.add_argument("--patience", type=int, default=6)
ap.add_argument("--smoke", action="store_true")
ap.add_argument("--target", default=".hf27/w27/targets_u.pt")
ap.add_argument("--target_mid", default=".hf27/w27/targets_mid.pt")
ap.add_argument("--no_chat", action="store_true", help="skip the chat/mid val report")
args = ap.parse_args()
torch.backends.cuda.matmul.allow_tf32 = True
LAYERS = [int(x) for x in args.layers.split(",")]
NV, NT = 1000, 1000
GRID = [1e-4, 1e-3, 3e-3, 1e-2, 3e-2, 0.1, 0.3, 1.0]
BS, EVAL_EVERY, LR_REL = 256, 50, 3e-3
MAXS = 200 if args.smoke else args.max_steps
dev = "cuda"
from lite_model import get_lite_model  # noqa: E402
import st1_common as C  # noqa: E402

model = get_lite_model("Qwen/Qwen3.6-27B")
C.setup(model)
Wk, V, d, gamma = C.Wu.float(), C.V, C.d, C.gamma
unit = C.unit
name = args.name or (args.variant if args.variant != "a2" else f"a2_mu{args.mu:g}")
if args.smoke:
    name += "_smoke"
OUT, ROUT = f"{R}/.hf27/w27/maps", f"{R}/runs/w27/fits"
os.makedirs(OUT, exist_ok=True); os.makedirs(ROUT, exist_ok=True)
t_all = time.time()

# ------------------------------------------------------------------ targets
TG = torch.load(f"{R}/{args.target}")
N = TG["ids"].shape[0]
valid = TG["valid"]
tr_rows = torch.nonzero(valid & (torch.arange(N) >= NV + NT))[:, 0]
va_rows = torch.nonzero(valid & (torch.arange(N) < NV))[:, 0]
if args.smoke:
    tr_rows = tr_rows[:20000]
CHAT = os.path.exists(f"{R}/.hf27/w27/chat/meta.json") and os.path.exists(f"{R}/{args.target_mid}") \
    and not args.no_chat
if args.variant == "a3":
    assert CHAT, "a3 needs the chat collection and targets_mid.pt"
if CHAT:
    meta = json.load(open(f"{R}/.hf27/w27/chat/meta.json"))
    crow = torch.tensor(meta["rows"])
    TM = torch.load(f"{R}/{args.target_mid}")
    nc = len(crow)
    # chat tail slots 0..9 -> the row's target; slots 10, 11 -> mid targets (flattened rows i*2 + j)
    c_is_val = crow < NV
    c_ok = valid[crow]
    m_ok = TM["valid"].view(nc, 2) & torch.tensor([[bool(t) for t in p] for p in meta["mids_txt"]])
print(f"[w27 fit {name}] train {len(tr_rows)} val {len(va_rows)} chat={CHAT} ({time.time() - t_all:.0f}s)", flush=True)

# pooled target table: plain rows (index r) | chat-tail (index N + i*10 + s) | mid (index N + 10 nc + i*2 + j)
ids_all, val_all, T_all, word_all = [TG["ids"]], [TG["val"]], [TG["T"]], [TG["word"]]
if CHAT:
    ids_all.append(TG["ids"][crow].repeat_interleave(10, 0)); val_all.append(TG["val"][crow].repeat_interleave(10, 0))
    T_all.append(TG["T"][crow].repeat_interleave(10, 0)); word_all.append(TG["word"][crow].repeat_interleave(10, 0))
    ids_all.append(TM["ids"]); val_all.append(TM["val"]); T_all.append(TM["T"]); word_all.append(TM["word"])
Ik = torch.cat(ids_all).long().to(dev)
Pv = torch.cat(val_all).float().to(dev)
Tt = torch.cat(T_all)
word = torch.cat(word_all).to(dev)
Hp = torch.where(Pv > 0, Pv * Pv.clamp_min(1e-30).log(), torch.zeros_like(Pv)).sum(-1)
del ids_all, val_all, T_all, TG
groups = {"plain": va_rows}
if CHAT:
    ar = torch.arange(nc)
    cv = ar[c_is_val & c_ok]
    ct = ar[(~c_is_val) & c_ok & (crow >= NV + NT)]
    groups["chat"] = (N + cv[:, None] * 10 + torch.arange(10)[None]).flatten()
    mv = m_ok & c_is_val[:, None]
    groups["mid"] = N + 10 * nc + torch.nonzero(mv.flatten())[:, 0]
    chat_tr = (N + ct[:, None] * 10 + torch.arange(10)[None]).flatten()
    mid_tr = N + 10 * nc + torch.nonzero((m_ok & ~c_is_val[:, None] & (crow >= NV + NT)[:, None]).flatten())[:, 0]
if args.variant == "a3":
    train_idx = torch.cat([tr_rows, chat_tr, mid_tr])
    val_groups = ["plain", "chat", "mid"]
    print(f"[w27 fit {name}] pooled train: plain {len(tr_rows)} chat-tail {len(chat_tr)} mid {len(mid_tr)}; val sizes "
          f"{ {k: len(v) for k, v in groups.items()} }", flush=True)
else:
    train_idx = tr_rows
    val_groups = ["plain"]
train_idx = train_idx.to(dev)
groups = {k: v.to(dev) for k, v in groups.items()}
sub_i = train_idx[torch.randperm(len(train_idx), generator=torch.Generator().manual_seed(1))[:4000].to(dev)]

JPP = None
if args.variant == "a2":
    sys.path.append("/root/jpp_lens/src")
    from workspace_lens.utils import load_lens_file  # noqa: E402
    J = load_lens_file(f"{R}/artifacts/baselines/jpp27b_released.pt", hf_model_name="Qwen/Qwen3.6-27B").jacobians_L_dict_FN
    JPP = {int(l): v.float() for l, v in J.items() if int(l) in LAYERS}
    del J


def load_X(l):
    """[N + 10 nc + 2 nc, d] fp16 on GPU in the pooled index order (chat parts only if CHAT)."""
    X = [torch.load(f"{R}/.hf27/w27/x/X_L{l}.pt")]
    if CHAT:
        XC = torch.load(f"{R}/.hf27/w27/chat/XC_L{l}.pt")  # [nc, 12, d]
        X += [XC[:, :10].flatten(0, 1), XC[:, 10:].flatten(0, 1)]
        del XC
    return torch.cat(X).to(dev)


class Ridge:  # as scripts/w9/w9_fit.py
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
    x = X[rows].float()
    out = (x - P["mx"]) @ P["W"] + P["b"]
    if "J" in P:
        out = out + unit(x @ P["J"].T)
    return out


def loss_fn(X, rows, P, pen=True):
    if len(rows) > BS and not torch.is_grad_enabled():
        return sum(loss_fn(X, rows[i:i + BS], P, pen) * len(rows[i:i + BS]) for i in range(0, len(rows), BS)) / len(rows)
    h = fwd(X, rows, P)
    lg = P["logt"].exp() * (unit(h) * gamma) @ Wk.T
    lq = lg.gather(1, Ik[rows]) - torch.logsumexp(lg, -1, keepdim=True)
    loss = (Hp[rows] - (Pv[rows] * lq).sum(-1)).mean()
    if pen and "J" in P and torch.is_grad_enabled():
        loss = loss + args.mu * (P["W"] * P["s"]).pow(2).sum()
    return loss


def val_loss(X, P):
    ls = {g: loss_fn(X, groups[g], P).item() for g in groups}
    return sum(ls[g] for g in val_groups) / len(val_groups), ls


@torch.no_grad()
def a10(X, P, rows):
    out = torch.cat([fwd(X, rows[i:i + BS], P) for i in range(0, len(rows), BS)])
    return C.agree(C.topk(out), word[rows]).float().mean().item()


def train(X, P0, l):
    P = {k: v.clone().requires_grad_(k in ("W", "b", "logt")) for k, v in P0.items()}
    if "J" in P:
        gr = [{"params": [P["W"]], "lr": args.lr_d / P["s"].item()}, {"params": [P["b"]], "lr": 1e-3}]
    else:
        gr = [{"params": [P["W"]], "lr": LR_REL * P0["W"].std().item()},
              {"params": [P["b"]], "lr": LR_REL * P0["b"].std().item()}]
    gr.append({"params": [P["logt"]], "lr": 1e-2})
    opt = torch.optim.Adam(gr)
    with torch.no_grad():
        g = [(loss_fn(X, train_idx[:2000], {**P, "logt": torch.tensor(float(a), device=dev)}).item(), a)
             for a in (-1.0, -0.5, 0.0, 0.5, 1.0)]
        P["logt"].fill_(min(g)[1])
        v0, ls0 = val_loss(X, P)
        tr0 = loss_fn(X, sub_i, P).item()
        best = (v0, 0, {k: v.detach().clone() for k, v in P.items()})
    gen = torch.Generator(device=dev).manual_seed(l)
    step, bad, t0 = 0, 0, time.time()
    while step < MAXS and bad < args.patience:
        perm = train_idx[torch.randperm(len(train_idx), device=dev, generator=gen)]
        for i in range(0, len(perm) - BS + 1, BS):
            loss = loss_fn(X, perm[i:i + BS], P)
            opt.zero_grad(set_to_none=True)
            loss.backward()
            opt.step()
            step += 1
            if step % EVAL_EVERY == 0:
                with torch.no_grad():
                    vk, _ = val_loss(X, P)
                if vk < best[0] - 1e-4:
                    best, bad = (vk, step, {k: v.detach().clone() for k, v in P.items()}), 0
                else:
                    bad += 1
                if bad >= args.patience or step >= MAXS:
                    break
    with torch.no_grad():
        Pb = best[2]
        vb, lsb = val_loss(X, Pb)
        rep = dict(val0=v0, val=vb, val_groups0=ls0, val_groups=lsb, train0=tr0, train=loss_fn(X, sub_i, Pb).item(),
                   step=best[1], stopped=step, seconds=time.time() - t0, a10=a10(X, Pb, groups["plain"]),
                   tau=float(Pb["logt"].exp()))
        if "J" in Pb:
            rep["D_fro"] = float((Pb["W"] * Pb["s"]).norm())
            hh = X[groups["plain"][:512]].float()
            rep["rms_delta_over_rms_jpp"] = float(((hh - Pb["mx"]) @ Pb["W"] + Pb["b"]).pow(2).mean().sqrt())
    return Pb, rep


def pack(P, c=None):
    sc = P["W"].abs().max().item() or 1.0
    return dict(mx=P["mx"].cpu(), W=(P["W"] / sc).half().cpu(), scale=sc, my=P["b"].detach().cpu(), c=c,
                tau=float(P["logt"].exp()))


maps, reps = {}, {}
for l in LAYERS:
    t0 = time.time()
    X = load_X(l)
    print(f"[w27 fit {name}] L{l}: X {tuple(X.shape)} loaded {time.time() - t0:.0f}s", flush=True)
    if args.variant in ("a1", "a3"):
        Xtr = X[train_idx].float()
        r = Ridge(Xtr)
        r.setY(Tt[train_idx.cpu()].float().to(dev))
        del Xtr
        sc = [a10(X, dict(mx=r.mx, W=r.W(c_), b=r.my), groups["plain"]) for c_ in GRID]
        bi = max(range(len(GRID)), key=lambda i: (sc[i], i))
        c = GRID[bi]
        P0 = dict(mx=r.mx, W=r.W(c), b=r.my.clone(), logt=torch.zeros((), device=dev))
        del r
        torch.cuda.empty_cache()
        ridge_rep = dict(c=c, a10_by_c=sc)
    else:
        mx = X[train_idx[:50000]].float().mean(0)
        s = (X[train_idx[:50000]].float() - mx).pow(2).mean().sqrt()
        P0 = dict(mx=mx, W=torch.zeros(d, d, device=dev), b=torch.zeros(d, device=dev), logt=torch.zeros((), device=dev),
                  J=JPP[l].to(dev), s=s)
        ridge_rep = dict(s=float(s))
    Pb, rep = train(X, P0, l)
    rep.update(ridge_rep)
    reps[l] = rep
    maps[l] = pack(Pb, ridge_rep.get("c"))
    print(f"[w27 fit {name}] L{l}: val KL {rep['val0']:.4f} -> {rep['val']:.4f} groups {rep['val_groups0']} -> "
          f"{ {k: round(v, 4) for k, v in rep['val_groups'].items()} } train {rep['train0']:.4f} -> {rep['train']:.4f} "
          f"step {rep['step']}/{rep['stopped']} a10 {rep['a10']:.3f} tau {rep['tau']:.2f} {ridge_rep} "
          f"{ {k: rep[k] for k in ('D_fro', 'rms_delta_over_rms_jpp') if k in rep} } ({rep['seconds']:.0f}s)", flush=True)
    del X, Pb
    torch.cuda.empty_cache()
    torch.save(maps, f"{OUT}/{name}.pt")
    json.dump(dict(args=vars(args), layers={str(k): v for k, v in reps.items()}), open(f"{ROUT}/{name}.json", "w"), indent=1)
print(f"[w27 fit {name}] saved {OUT}/{name}.pt; done {time.time() - t_all:.0f}s", flush=True)
