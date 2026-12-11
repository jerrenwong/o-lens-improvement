"""t7_fit_maps.py = scripts/x1/x1_fit_maps_lbl.py + targets contwords / prefwords (T7 W3: uniform over up to 10 content-word
tokens of the continuation / prefix, from .hf27/t7/words_9b.pt; ridge state = mean of unit-RMS unembedding rows of those tokens).
Ids without a word list (< 3 content words) are dropped. Lens files default to .hf27/t7/lenses/<tag>, logs to runs/t7/maps
(independent of --root). Nothing else differs.

x1_fit_maps_lbl.py = x1_fit_maps.py + target asked_nextword (the asked target with the "Next word:" label,
stored by x1_collect_label.py in .hf27/x1/<tag>/<tokens>_nextword/, same chunk names and row order). Nothing else differs.

x1 fit maps (Task 1): the two trained-map lenses (tuned lens = "next" targets, A-lens = "asked"), ONE recipe.

Per read layer: affine map out = (h - m_x) W + b.
  stage 1 "ridge": W = (Xc^T Xc + c * mean_eig * I)^-1 Xc^T (T - m_T) on the train rows (normal equations accumulated in
           row chunks, eigendecomposition, = scripts/mp1/mp1_fit.py ridge), b = m_T. T = the target STATE. c from
           GRID, chosen by validation KL (temperature re-chosen on the 7-point grid for each c), as mp1_fit.
  stage 2 "ce":    KL(p || softmax over the FULL vocabulary of tau * unembed(out)), unembed(v) = (unit(v) * gamma) @ W_U^T
           (= the model's final RMSNorm + LM head); p = the target DISTRIBUTION: top 10 word tokens (f4 token rule:
           letter/digit, not special/added, no @ & < >) of the target, renormalised (softmax at T=1 restricted to them).
           Init = ridge; Adam, lr 3e-3 x std(init) for W and b, 1e-2 for log tau; batch 256 (full batch when the train
           pairs are fewer); eval every 50 steps; patience 6; max 3000 steps; early stop on validation KL
           (= scripts/lc1/lc1_fit.py / w9_fit.py lin-ce numerics).
Targets (--target): next_end (final-block state at the last prefix token), next_same (same token), next_33 (state =
  mean final-block state over the token and the next 32; distribution = the collected mean of the 33 next-token
  distributions), asked (final-block state at the last token of the "Unstated word:" prompt).
Examples: size n = the first n ids of runs/x1/ids_train_<tag>.json, draw k = ids [k*n, (k+1)*n). SMALL-SIZE RULE (all
  sizes): validation = min(20% of the n examples, 2,000) (split by example, seed 0), used for the ridge penalty and early stopping;
  validation KL during training is computed on at most --val-cap rows (a fixed random subset; all rows when fewer).
Variants (--variant, file suffix):
  (default)   inputs = every collected prefix token (index >= 3) -> files ...__ridge.pt and ...__ce.pt
  last        inputs = last prefix token only                    -> ...__ridge_last.pt, ...__ce_last.pt
  inprompt    (asked) inputs = the passage tokens inside the question prompt -> ...__ridge_inprompt.pt, ...__ce_inprompt.pt
  shuf        per-example targets permuted across the n examples (seed 0; next_end / asked) -> ...__ridge_shuf, ...__ce_shuf
  ident       (next_same) standard tuned lens: W = I, b = 0 start, no ridge, KL to the FULL unmasked next-token
              distribution, tau fixed at 1, lr for b = 3e-3 x std(target state) -> ...__ident.pt
  const       W = 0, b = mean target state of the train rows (no fit)  -> ...__const.pt
Lens file (scripts/x1/INTERFACE.md): {"model","layers","W": {l: [d,d] fp32, out = h @ W.T}, "b": {l: [d]}, "meta"} with
  W_file = W^T, b_file = b - m_x W. meta: estimator "map", target, n, draw, ids_sha1, fit GPU-seconds, code commit,
  variant, stage, tau per layer, recipe. Fit log: runs/x1/maps/<file stem>.json.
Several sizes / draws in one process: --n 64,128,256 --draw 0 (data loaded once per layer).
OLD data (reproduction check vs .hf27/w9/maps/E_9b_spec_lin_ce_98k.pt): --old loads .hf27/ask2/acts_9b.pt (rows
  0..30499) + .hf27/w9/9b_new (rows 30500..), last-token inputs and the three "unstated" wordings (lc1_fit.py rule:
  T = mean of the kept unit answer states; a passage is dropped if all wordings are junk); --old-dist own|w2 (own =
  this recipe's top-10 of T; w2 = the stored recipe's 30-token union of per-wording top-10s); --old-split w9 (train rows
  2000.., validation rows 0..999, as the stored fit) | own (20% rule on the first n train rows).
Usage: python scripts/x1/x1_fit_maps.py Qwen/Qwen3.5-9B --target asked --n 64,128 [--draw 0] [--variant last]
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import time

import torch

R = "/workspace/o-lens-improvement"
sys.path.insert(0, f"{R}/scripts/ph1")
from ph1_common import DEV, LAYERS, load_model, log, setup_C, tag_of, unit  # noqa: E402

GRID = [1e-4, 1e-3, 3e-3, 1e-2, 3e-2, 0.1, 0.3, 1.0]
TAUS = (-1.0, -0.5, 0.0, 0.5, 1.0, 1.5, 2.0)
WORDS = None
BS, EVAL_EVERY, LR_REL, PAT, MAXS, K = 256, 50, 3e-3, 6, 3000, 10


def get_args(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("model")
    ap.add_argument("--target", choices=["next_end", "next_same", "next_33", "asked", "asked_nextword", "contwords", "prefwords"], required=True)
    ap.add_argument("--n", default="128", help="comma list of sizes; 'all' = the whole id list")
    ap.add_argument("--draw", default="0", help="comma list of draws")
    ap.add_argument("--variant", default="", choices=["", "last", "inprompt", "shuf", "ident", "const"])
    ap.add_argument("--tokens", default="", help="collection to read: all | last4 (default: all if every n <= 4096)")
    ap.add_argument("--layers", default="")
    ap.add_argument("--max-steps", type=int, default=MAXS)
    ap.add_argument("--val-cap", type=int, default=8192)
    ap.add_argument("--root", default=f"{R}/.hf27/x1")
    ap.add_argument("--ids", default="", help="id list (default runs/x1/ids_train_<tag>.json)")
    ap.add_argument("--lens-dir", default="")
    ap.add_argument("--log-dir", default=f"{R}/runs/t7/maps")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--old", action="store_true")
    ap.add_argument("--old-dist", default="own", choices=["own", "w2"])
    ap.add_argument("--old-split", default="w9", choices=["w9", "own"])
    ap.add_argument("--ridge-only", action="store_true")
    ap.add_argument("--synthetic", default="", help="test: a .pt with X {l: [R,d]}, T [R,d], ex [R] (fits ids 0..)")
    return ap.parse_args(argv)


# ------------------------------------------------------------------ model head and masks
class Head:
    def __init__(self, model_name):
        lite = f"{model_name}/lite.safetensors"
        if os.path.isdir(model_name) and os.path.exists(lite):  # hub CPU copy of the 9B norm + head (.hf27/cpu9b)
            from pathlib import Path
            sys.path.insert(0, f"{R}/scripts/perf1")
            import lite_model
            lite_model._snapshot_file = lambda _m, fn: str(Path(model_name) / fn)
            model = lite_model.get_lite_model(model_name, device=DEV)
        else:
            model = load_model(model_name, lite=not os.path.isdir(model_name))
        self.model = model
        self.C = C = setup_C(model)
        self.Wu, self.gamma, self.V, self.d = C.Wu.float(), C.gamma.float(), C.V, C.d
        import importlib.util
        fs = importlib.util.spec_from_file_location("x1_filters", f"{R}/auto/filters.py")
        FM = importlib.util.module_from_spec(fs); fs.loader.exec_module(FM)
        self.FM = FM
        spec = FM.special_ids(model.tokenizer)
        bad = ("@",) + tuple(FM.MARKUP_CHARS)
        self.allowed = torch.tensor([any(c.isalnum() for c in s) and i not in spec and not any(c in s for c in bad)
                                     for i, s in enumerate(C.strs)], device=DEV)

    def logits(self, v):
        return (unit(v.float()) * self.gamma) @ self.Wu.T

    @torch.no_grad()
    def dist_from_states(self, T, bs=512):
        """top-10 word tokens of unembed(T), softmax over them (= masked softmax at T=1 renormalised to the top 10)."""
        I, P = [], []
        for i in range(0, len(T), bs):
            lg = self.logits(T[i:i + bs].to(DEV)).masked_fill(~self.allowed, float("-inf"))
            v, ii = lg.topk(K, -1)
            I.append(ii.int().cpu()); P.append(torch.softmax(v, -1).cpu())
        return torch.cat(I), torch.cat(P)


# ------------------------------------------------------------------ data
def chunks(root, tag, tokens):
    import glob
    out = []
    for m in sorted(glob.glob(f"{root}/{tag}/{tokens}/c*/meta.pt")):
        out.append(os.path.dirname(m))
    return out


class NewData:
    """Rows of the x1 collection for a set of pool ids. rows: (chunk, row index in chunk). Per-row example id `ex`."""

    def __init__(self, a, head, tag, ids):
        self.a, self.head = a, head
        self.prompt = a.variant == "inprompt"
        idset = set(ids)
        self.parts, ex_all, rown = [], [], []
        Tst, Fid, Fp, Tex = [], [], [], {}
        for cd in chunks(a.root, tag, a.tokens):
            m = torch.load(f"{cd}/meta.pt")
            cid = torch.tensor(m["ids"])
            if not idset & set(m["ids"]):
                continue
            mm = torch.load(f"{cd}/metaP.pt") if self.prompt else m
            row_id = cid[mm["row_ex"]]
            keep = torch.tensor([int(i) in idset for i in row_id])
            if a.variant == "last":
                keep &= mm["row_pos"] == m["P"][mm["row_ex"]] - 1
            if self.prompt and a.variant == "last":
                keep &= mm["row_pos"] == mm["n_ptok"][mm["row_ex"]] - 1
            sel = torch.nonzero(keep)[:, 0]
            self.parts.append((cd, sel))
            ex_all.append(row_id[sel])
            if a.target == "next_same":
                Tst.append(torch.load(f"{cd}/T_same.pt")[sel])
            elif a.target == "next_33":
                Tst.append(torch.load(f"{cd}/T33.pt")[sel])
                Fid.append(torch.load(f"{cd}/F33_id.pt")[sel]); Fp.append(torch.load(f"{cd}/F33_p.pt")[sel])
            elif a.target in ("contwords", "prefwords"):
                for i in m["ids"]:
                    if i in idset:
                        Tex[i] = WORDS[a.target[:4]][i]
            elif a.target == "asked_nextword":
                ld = f"{a.root}/{tag}/{a.tokens}_nextword/{os.path.basename(cd)}"
                assert [int(i) for i in torch.load(f"{ld}/meta.pt")["ids"]] == [int(i) for i in m["ids"]], ld
                T = torch.load(f"{ld}/T_asked.pt")
                assert len(T) == len(m["ids"]), ld
                for j, i in enumerate(m["ids"]):
                    if i in idset:
                        Tex[i] = T[j]
            else:
                T = torch.load(f"{cd}/{'T_end' if a.target == 'next_end' else 'T_asked'}.pt")
                for j, i in enumerate(m["ids"]):
                    if i in idset:
                        Tex[i] = T[j]
        assert self.parts, f"no collected chunk of {a.root}/{tag}/{a.tokens} holds these ids"
        self.ex = torch.cat(ex_all)
        missing = idset - set(self.ex.tolist())
        assert not missing, f"{len(missing)} ids have no rows in {a.tokens} (e.g. {sorted(missing)[:5]})"
        self.per_example = a.target in ("next_end", "asked", "asked_nextword", "contwords", "prefwords")
        if self.per_example:
            self.ex_ids = sorted(Tex)
            if a.target in ("contwords", "prefwords"):
                I = torch.zeros(len(self.ex_ids), K, dtype=torch.int32); P = torch.zeros(len(self.ex_ids), K)
                for r, i in enumerate(self.ex_ids):
                    t = Tex[i]; I[r, :len(t)] = torch.tensor(t, dtype=torch.int32); P[r, :len(t)] = 1.0 / len(t)
                    I[r, len(t):] = t[0]  # padding entries carry P = 0
                Wn = unit(head.Wu.float())
                self.Tex = torch.stack([Wn[torch.tensor(Tex[i], device=Wn.device)].mean(0).cpu() for i in self.ex_ids])
                self.Iex, self.Pex = I, P
            else:
                self.Tex = torch.stack([Tex[i] for i in self.ex_ids])  # [n_ex, d]
            pos = {i: j for j, i in enumerate(self.ex_ids)}
            self.tix = torch.tensor([pos[int(i)] for i in self.ex])  # row -> target row
            if a.target not in ("contwords", "prefwords"):
                self.Iex, self.Pex = head.dist_from_states(self.Tex)
        else:
            self.T = torch.cat(Tst)
            if a.target == "next_33":
                fid, fp = torch.cat(Fid).long(), torch.cat(Fp).float()
                fp = fp * head.allowed.cpu()[fid]  # already word tokens; mask again for safety
                v, o = fp.topk(K, -1)
                self.I, self.P = fid.gather(1, o).int(), v / v.sum(-1, keepdim=True).clamp_min(1e-12)
            else:
                self.I, self.P = head.dist_from_states(self.T)

    def X(self, l):
        f = "XP_L" if self.prompt else "X_L"
        return torch.cat([torch.load(f"{cd}/{f}{l}.pt")[sel] for cd, sel in self.parts])

    def targets(self, rows_perm=None):
        """per-row (T state, I, P); rows_perm: optional example permutation map {id: id} (shuffle control)."""
        if self.per_example:
            tix = self.tix
            if rows_perm is not None:
                pos = {i: j for j, i in enumerate(self.ex_ids)}
                tix = torch.tensor([pos[rows_perm[int(i)]] for i in self.ex])
            return self.Tex[tix], self.Iex[tix], self.Pex[tix]
        assert rows_perm is None, "shuffle control only for per-example targets (next_end, asked)"
        return self.T, self.I, self.P


class OldData:
    """Old A-lens data (lc1_fit.py): last-token X rows 0..N-1, three 'unstated' wordings."""

    def __init__(self, a, head):
        C = head.C
        C.dev = DEV
        Yo = torch.load(f"{R}/.hf27/ask5/acts_9b.pt", map_location="cpu")["Y_new"]
        Yn = torch.stack([torch.load(f"{R}/.hf27/w9/9b_new/Ys_w{k}.pt") for k in range(3)])
        Y = torch.cat([Yo, Yn], 1); del Yo, Yn
        N = Y.shape[1]
        with torch.no_grad():
            Yk = [unit(Y[k].float()) for k in range(3)]
            del Y
            keepk = ~torch.stack([C.junk_tok[C.topk(y, 1, m=None)[:, 0]] for y in Yk]).cpu()
            cnt = keepk.sum(0)
            T = sum(Yk[k] * keepk[k][:, None].float() for k in range(3)) / cnt.clamp_min(1)[:, None].float()
            self.valid = cnt > 0
            if a.old_dist == "w2":
                sys.path.insert(0, f"{R}/scripts/w9")
                import w9_targets
                w9_targets.dev = DEV
                wk = (keepk.float() / cnt.clamp_min(1).float()).to(DEV)
                I, P = w9_targets.TARGETS["w2"](C, Yk, wk, 10, 1.0)
            else:
                I, P = head.dist_from_states(T)
            del Yk
        self.T, self.I, self.P = T, I, P
        self.N = N
        self.ex = torch.arange(N)
        self.per_example = False
        self.Xo = torch.load(f"{R}/.hf27/ask2/acts_9b.pt", map_location="cpu")["X"]
        self.Xn = torch.load(f"{R}/.hf27/w9/9b_new/X.pt")
        log(f"[x1 fit old] N {N}, valid {int(self.valid.sum())}, dist {a.old_dist} ({I.shape[1]} tokens)")

    def X(self, l):
        return torch.cat([self.Xo[l][:30500], self.Xn[l]])[:self.N]

    def targets(self, rows_perm=None):
        return self.T, self.I, self.P


class SynData:
    def __init__(self, a, head):
        S = torch.load(a.synthetic)
        self.S, self.ex, self.per_example = S, S["ex"], False
        self.T = S["T"].float()
        self.I, self.P = head.dist_from_states(self.T)

    def X(self, l):
        return self.S["X"][l]

    def targets(self, rows_perm=None):
        return self.T, self.I, self.P


# ------------------------------------------------------------------ fitting (one layer, one job)
class Fit:
    def __init__(self, head, X, T, I, P, tr, va, sub, full=False):
        self.h, self.X, self.T = head, X, T
        self.I, self.P = I.long().to(DEV), P.float().to(DEV)
        self.Hp = torch.where(self.P > 0, self.P * self.P.clamp_min(1e-30).log(), torch.zeros_like(self.P)).sum(-1)
        self.tr, self.va, self.sub, self.full = tr, va, sub, full
        self.edges = []

    def fwd(self, rows, Pm):
        return (self.X[rows] - Pm["mx"]) @ Pm["W"] + Pm["b"]

    def kl(self, rows, Pm):
        if len(rows) > BS and not torch.is_grad_enabled():
            return sum(self.kl(rows[i:i + BS], Pm) * len(rows[i:i + BS]) for i in range(0, len(rows), BS)) / len(rows)
        lg = Pm["logt"].exp() * self.h.logits(self.fwd(rows, Pm))
        if self.full:  # standard tuned lens: KL to the full unmasked next-token distribution of the target state
            lp = torch.log_softmax(self.h.logits(self.T[rows]), -1)
            return (lp.exp() * (lp - torch.log_softmax(lg, -1))).sum(-1).mean()
        lq = lg.gather(1, self.I[rows]) - torch.logsumexp(lg, -1, keepdim=True)
        return (self.Hp[rows] - (self.P[rows] * lq).sum(-1)).mean()

    @torch.no_grad()
    def mse(self, rows, Pm):
        return sum(((self.fwd(rows[i:i + 4096], Pm) - self.T[rows[i:i + 4096]]) ** 2).mean(-1).sum().item()
                   for i in range(0, len(rows), 4096)) / len(rows)

    @torch.no_grad()
    def best_tau(self, Pm, rows, taus=None, extend=True):
        """validation KL for each grid temperature (logits computed once per batch). If the best log-temperature is
        at an edge of the grid, the grid is extended two steps (0.5 each) that way (logged)."""
        TAUS = list(taus or globals()["TAUS"])
        tot = torch.zeros(len(TAUS), device=DEV)
        for i in range(0, len(rows), BS):
            r = rows[i:i + BS]
            lg0 = self.h.logits(self.fwd(r, Pm))
            for j, a in enumerate(TAUS):
                lg = lg0 * float(torch.tensor(a).exp())
                lq = lg.gather(1, self.I[r]) - torch.logsumexp(lg, -1, keepdim=True)
                tot[j] += (self.Hp[r] - (self.P[r] * lq).sum(-1)).sum()
        tot /= len(rows)
        j = int(tot.argmin())
        if extend and j in (0, len(TAUS) - 1):
            sg = -1 if j == 0 else 1
            ext = [TAUS[j] + sg * 0.5, TAUS[j] + sg * 1.0]
            v2, a2 = self.best_tau(Pm, rows, ext, extend=False)
            log(f"      log-temperature at grid edge {TAUS[j]}; extended {ext}: best {a2 if v2 < tot[j].item() else TAUS[j]}")
            self.edges.append(dict(kind="logt", edge=TAUS[j], ext=ext))
            if v2 < tot[j].item():
                return v2, a2
        return tot[j].item(), TAUS[j]

    @torch.no_grad()
    def ridge(self):
        X, T, tr = self.X, self.T, self.tr
        mx, my = X[tr].mean(0), T[tr].mean(0)
        d = X.shape[1]
        G = torch.zeros(d, d, dtype=torch.float64, device=DEV)
        B = torch.zeros(d, T.shape[1], dtype=torch.float64, device=DEV)
        for i in range(0, len(tr), 32768):
            r = tr[i:i + 32768]
            Xc = (X[r] - mx).double()
            G += Xc.T @ Xc
            B += Xc.T @ (T[r] - my).double()
        s, U = torch.linalg.eigh(G)
        s = s.clamp_min(0)
        UtB = U.T @ B
        del G, B
        res = []

        def ev(g):
            W = (U @ (UtB / (s + g * s.mean())[:, None])).float()
            v, a = self.best_tau(dict(mx=mx, W=W, b=my), self.va)
            res.append((v, g, a))
        for g in GRID:
            ev(g)
        v, g, a = min(res)
        if g in (GRID[0], GRID[-1]):  # penalty at a grid edge: two more steps that way (x / 10 or x 3, 10)
            ext = [g / 10, g / 100] if g == GRID[0] else [g * 3, g * 10]
            for e in ext:
                ev(e)
            log(f"      ridge penalty at grid edge {g:g}; extended {ext}: best {min(res)[1]:g}")
            self.edges.append(dict(kind="c", edge=g, ext=ext))
            v, g, a = min(res)
        W = (U @ (UtB / (s + g * s.mean())[:, None])).float()
        Pm = dict(mx=mx, W=W, b=my.clone(), logt=torch.tensor(float(a), device=DEV))
        return Pm, dict(c=g, val_kl=v, logt=a, kl_by_c=[(r[1], r[0]) for r in res], grid_edges=list(self.edges))

    def train(self, P0, seed, max_steps, train_tau=True, lr_b=None):
        Pm = {k: v.clone().requires_grad_(k in ("W", "b") or (k == "logt" and train_tau)) for k, v in P0.items()}
        groups = [{"params": [Pm["W"]], "lr": LR_REL * P0["W"].std().item()},
                  {"params": [Pm["b"]], "lr": lr_b if lr_b is not None else LR_REL * P0["b"].std().item()}]
        if train_tau:
            groups.append({"params": [Pm["logt"]], "lr": 1e-2})
        opt = torch.optim.Adam(groups)
        with torch.no_grad():
            v0, tr0 = self.kl(self.va, Pm).item(), self.kl(self.sub, Pm).item()
            best = (v0, 0, {k: v.detach().clone() for k, v in Pm.items()})
        gen = torch.Generator(device=DEV).manual_seed(seed)
        bs = min(BS, len(self.tr))  # full batch when the train pairs are fewer than the batch size
        step, bad, t0 = 0, 0, time.time()
        while step < max_steps and bad < PAT:
            perm = self.tr[torch.randperm(len(self.tr), device=DEV, generator=gen)]
            for i in range(0, len(perm) - bs + 1, bs):
                loss = self.kl(perm[i:i + bs], Pm)
                opt.zero_grad(set_to_none=True)
                loss.backward()
                opt.step()
                step += 1
                if step % EVAL_EVERY == 0:
                    with torch.no_grad():
                        vk = self.kl(self.va, Pm).item()
                    if vk < best[0] - 1e-4:
                        best, bad = (vk, step, {k: v.detach().clone() for k, v in Pm.items()}), 0
                    else:
                        bad += 1
                    if bad >= PAT or step >= max_steps:
                        break
        with torch.no_grad():
            Pb = best[2]
            rep = dict(val0=v0, val=best[0], train0=tr0, train=self.kl(self.sub, Pb).item(), step=best[1], stopped=step,
                       seconds=time.time() - t0, tau=float(Pb["logt"].exp()), batch=bs)
        return Pb, rep

    @torch.no_grad()
    def agree(self, Pm, rows):
        """validation: share of rows whose target top-1 word (st1 NORM group) is in the map's top 10 word tokens."""
        C, hits = self.h.C, []
        for i in range(0, len(rows), 512):
            r = rows[i:i + 512]
            top = self.h.logits(self.fwd(r, Pm)).masked_fill(~self.h.allowed, float("-inf")).topk(10, -1).indices
            hits.append((C.NORM[top] == C.NORM[self.I[r, 0]][:, None]).any(-1).float())
        return torch.cat(hits).mean().item()


def commit():
    try:
        return subprocess.run(["git", "-C", R, "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
    except Exception:
        return ""


def to_file(Pm):
    W = Pm["W"].detach().float()
    return W.T.contiguous().half().cpu(), (Pm["b"].detach().float() - Pm["mx"].float() @ W).half().cpu()  # fp16 on disk


def main(a):
    if DEV == "cuda":
        torch.backends.cuda.matmul.allow_tf32 = True
    TAG = "9b" if a.old else tag_of(a.model)
    lay = [int(x) for x in a.layers.split(",")] if a.layers else LAYERS.get(TAG, [])
    sizes = a.n.split(",")
    draws = [int(x) for x in a.draw.split(",")]
    if not a.tokens:
        a.tokens = "all" if all(s != "all" and int(s) <= 4096 for s in sizes) else "last4"
    lens_dir = a.lens_dir or f"{R}/.hf27/t7/lenses/{TAG}"
    os.makedirs(lens_dir, exist_ok=True); os.makedirs(a.log_dir, exist_ok=True)
    if a.variant == "ident":
        assert a.target == "next_same", "ident = the standard tuned lens (target next_same)"
    if a.variant == "inprompt":
        assert a.target == "asked"
    t_all = time.time()
    head = Head(a.model)
    # ---- id sets per job
    if a.synthetic:
        allids = sorted(set(torch.load(a.synthetic)["ex"].tolist()))
    elif a.old:
        allids = None
    else:
        allids = json.load(open(a.ids or f"{R}/runs/x1/ids_train_{TAG}.json"))
        if a.target in ("contwords", "prefwords"):
            global WORDS
            WORDS = torch.load(f"{R}/.hf27/t7/words_{TAG}.pt")
            n0 = len(allids); allids = [i for i in allids if i in WORDS[a.target[:4]]]
            log(f"[t7] {a.target}: {len(allids)} of {n0} ids have >= 3 content words")
    tgt = a.target + (f"_old3{a.old_dist}{a.old_split}" if a.old else "")
    jobs = []
    for s in sizes:
        for dr in draws:
            if a.old:
                jobs.append((s, dr, None))
                continue
            n = len(allids) if s == "all" else int(s)
            ids = allids[dr * n:(dr + 1) * n]
            assert len(ids) == n, f"size {s} draw {dr} needs {(dr + 1) * n} ids, list has {len(allids)}"
            jobs.append((s, dr, ids))
    suf = {"": "", "last": "_last", "inprompt": "_inprompt", "shuf": "_shuf"}.get(a.variant)
    outs = ["ident"] if a.variant == "ident" else ["const"] if a.variant == "const" else \
        [f"ridge{suf}"] + ([] if a.ridge_only else [f"ce{suf}"])

    def stem(s, dr, o):
        return f"map__{tgt}__n{s}" + (f"_d{dr}" if dr else "") + f"__{o}"
    jobs = [j for j in jobs if a.force or not all(os.path.exists(f"{lens_dir}/{stem(j[0], j[1], o)}.pt") for o in outs)]
    log(f"[x1 fit] {a.model} target {tgt} variant '{a.variant}' tokens {a.tokens} layers {lay}; jobs "
        f"{[(s, d) for s, d, _ in jobs]} -> {outs}")
    if not jobs:
        return
    if a.synthetic:
        data = SynData(a, head)
    elif a.old:
        data = OldData(a, head)
    else:
        data = NewData(a, head, TAG, sorted(set().union(*[set(j[2]) for j in jobs])))
    log(f"[x1 fit] data: {len(data.ex)} rows ({time.time() - t_all:.0f}s)")
    # ---- per job: rows, split, targets
    J = []
    for s, dr, ids in jobs:
        if a.old:
            v = data.valid
            tr_m = v.clone(); tr_m[:2000] = False
            if s != "all":
                tr_i = torch.nonzero(tr_m)[:, 0][:int(s)]
                tr_m = torch.zeros_like(v); tr_m[tr_i] = True
            if a.old_split == "w9":
                va_m = v.clone(); va_m[1000:] = False
                rows = torch.nonzero(tr_m | va_m)[:, 0]
                tr, va = torch.nonzero(tr_m[rows])[:, 0], torch.nonzero(va_m[rows])[:, 0]
                ids_used = rows.tolist()
            else:
                rows = torch.nonzero(tr_m)[:, 0]
                ids = rows.tolist()
        if not (a.old and a.old_split == "w9"):
            ids_t = torch.tensor(ids)
            perm = torch.randperm(len(ids), generator=torch.Generator().manual_seed(0))
            nva = max(1, min(round(0.2 * len(ids)), 2000))  # min(20% of n, 2,000 examples)
            va_ids = set(ids_t[perm[:nva]].tolist())
            idset = set(ids)
            rows = torch.nonzero(torch.tensor([int(e) in idset for e in data.ex]))[:, 0]
            isva = torch.tensor([int(e) in va_ids for e in data.ex[rows]])
            tr, va = torch.nonzero(~isva)[:, 0], torch.nonzero(isva)[:, 0]
            ids_used = ids
        rp = None
        if a.variant == "shuf":
            sp = torch.randperm(len(ids), generator=torch.Generator().manual_seed(0))
            rp = {int(i): int(ids[int(sp[k])]) for k, i in enumerate(ids)}
        T, I, P = data.targets(rp)
        T, I, P = T[rows], I[rows], P[rows]
        va_es = va[torch.randperm(len(va), generator=torch.Generator().manual_seed(2))[:a.val_cap]].sort().values
        sub = tr[torch.randperm(len(tr), generator=torch.Generator().manual_seed(1))[:4000]].sort().values
        J.append(dict(s=s, dr=dr, ids=ids_used, rows=rows, T=T.float().to(DEV), I=I, P=P, tr=tr.to(DEV),
                      va=va.to(DEV), va_es=va_es.to(DEV), sub=sub.to(DEV), W={o: {} for o in outs},
                      b={o: {} for o in outs}, rep={}, gsec=0.0))
        log(f"   job n={s} d={dr}: {len(ids_used)} examples, {len(rows)} rows (train {len(tr)}, val {len(va)}, val "
            f"for early stopping {len(va_es)})")
    # ---- fit per layer
    for l in lay:
        Xl = data.X(l)
        for j in J:
            t0 = time.time()
            X = Xl[j["rows"]].float().to(DEV)
            rep = {}
            if a.variant == "const":
                Pm = dict(mx=torch.zeros(X.shape[1], device=DEV), W=torch.zeros(X.shape[1], j["T"].shape[1], device=DEV),
                          b=j["T"][j["tr"]].mean(0))
                F = Fit(head, X, j["T"], j["I"], j["P"], j["tr"], j["va"], j["sub"])
                v, ta = F.best_tau(Pm, j["va"])
                rep["const"] = dict(val_kl=v, logt=ta, val_mse=F.mse(j["va"], Pm), agree_val=F.agree(Pm, j["va"]))
                j["W"]["const"][l], j["b"]["const"][l] = to_file(Pm)
            elif a.variant == "ident":
                d = X.shape[1]
                F = Fit(head, X, j["T"], j["I"], j["P"], j["tr"], j["va_es"], j["sub"], full=True)
                P0 = dict(mx=torch.zeros(d, device=DEV), W=torch.eye(d, device=DEV), b=torch.zeros(d, device=DEV),
                          logt=torch.zeros((), device=DEV))
                Pb, r2 = F.train(P0, l, a.max_steps, train_tau=False, lr_b=LR_REL * j["T"][j["tr"]].std().item())
                F.full = False
                r2.update(agree_val=F.agree(Pb, j["va"]), val_mse=F.mse(j["va"], Pb))
                rep["ident"] = r2
                j["W"]["ident"][l], j["b"]["ident"][l] = to_file(Pb)
            else:
                F = Fit(head, X, j["T"], j["I"], j["P"], j["tr"], j["va"], j["sub"])
                P0, rr = F.ridge()
                rr.update(val_mse=F.mse(j["va"], P0), train_mse=F.mse(j["sub"], P0), agree_val=F.agree(P0, j["va"]),
                          seconds=time.time() - t0)
                rep["ridge"] = rr
                j["W"][outs[0]][l], j["b"][outs[0]][l] = to_file(P0)
                if not a.ridge_only:
                    F.va = j["va_es"]
                    Pb, r2 = F.train(P0, l, a.max_steps)
                    F.va = j["va"]
                    with torch.no_grad():  # no graph: Fit.kl then evaluates in batches (unbatched it needs rows x vocab memory)
                        _vf = F.kl(j["va"], Pb).item() if len(j["va"]) > len(j["va_es"]) else r2["val"]
                    r2.update(val_full=_vf,
                              agree_val=F.agree(Pb, j["va"]), val_mse=F.mse(j["va"], Pb))
                    rep["ce"] = r2
                    j["W"][outs[1]][l], j["b"][outs[1]][l] = to_file(Pb)
            sec = time.time() - t0
            j["gsec"] += sec
            rep["seconds"] = sec
            j["rep"][l] = rep
            msg = " | ".join(f"{k}: " + ", ".join(f"{kk} {vv:.4g}" for kk, vv in v.items() if isinstance(vv, (int, float)))
                             for k, v in rep.items() if isinstance(v, dict))
            log(f"[x1 fit {tgt} n{j['s']} d{j['dr']}] L{l} ({sec:.0f}s) {msg}")
            del X, F
        del Xl
        if DEV == "cuda":
            torch.cuda.empty_cache()
    # ---- save
    cm = commit()
    for j in J:
        sha = hashlib.sha1(json.dumps([int(i) for i in j["ids"]]).encode()).hexdigest()
        for o in outs:
            st = stem(j["s"], j["dr"], o)
            stage = o.split("_")[0]
            taus = {l: float(torch.tensor(j["rep"][l].get(stage, {}).get("tau", float(torch.tensor(
                j["rep"][l].get("ridge", j["rep"][l].get("const", {})).get("logt", 0.0)).exp())))) for l in lay}
            meta = dict(estimator="map", target=tgt, n=len(j["ids"]), size=j["s"], draw=j["dr"], ids_sha1=sha,
                        fit_gpu_seconds=j["gsec"], device=DEV, commit=cm, variant=o, stage=stage, tau=taus,
                        tokens=a.tokens, inputs="last" if a.variant == "last" else "inprompt" if a.variant == "inprompt"
                        else "all", n_rows=len(j["rows"]), n_train_rows=len(j["tr"]), n_val_rows=len(j["va"]),
                        recipe="x1_fit_maps: ridge (c by val KL) -> CE to masked top-10 of target, Adam, patience 6",
                        old=dict(dist=a.old_dist, split=a.old_split) if a.old else None)
            f = f"{lens_dir}/{st}.pt"
            torch.save(dict(model=a.model, layers=lay, W=j["W"][o], b=j["b"][o], meta=meta), f)
            json.dump(dict(args=vars(a), meta=meta, layers={str(l): r for l, r in j["rep"].items()}),
                      open(f"{a.log_dir}/{st}.json", "w"), indent=1)
            log(f"[x1 fit] wrote {f} and {a.log_dir}/{st}.json")
    log(f"[x1 fit] done {time.time() - t_all:.0f}s")


if __name__ == "__main__":
    main(get_args())
