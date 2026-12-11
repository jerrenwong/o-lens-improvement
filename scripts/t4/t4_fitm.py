"""t4 fit (Task 4): a d x d lens map fitted with the loss on the FINAL token distribution (probability targets).

Extends scripts/x1/x1_fit_maps.py (Task 1; same data, ids, validation rule, head, Adam numerics, early stopping, file
format). Per read layer: out = (h - m_x) W + b, read through the model's final norm + unembedding, times a learned
output temperature tau. Loss = KL(p_target || softmax over the WHOLE vocabulary of tau * unembed(out)) (= cross-entropy
minus the target entropy; same gradient), computed in batches of 256 rows (never rows x vocab at once).

Target distribution p_target (per row):
  base  next_same / asked: softmax(z / T), z = the model's logits from the stored final-block state (full vocabulary).
        next_33: the mean over the token and the next 32 of the model's UNMASKED next-token distributions (T = 1), kept
        as its top 512 tokens (.hf27/t4/<tag>/last4, written by t4_collect33.py); temperature T applied as p^(1/T)
        on that support.
  --target-temp T (float) or top1 (= the limit T -> 0: one-hot on the top token that the form allows).
  --target-form none   : the base distribution (nothing removed)
                tokens : tokens failing the f4 token rule removed (no letter/digit, special/added, "@", "&", "<", ">"), renormalised
                words  : tokens, then each word group (auto/filters.py group_ids_of = the scorer's f3/f4 groups: case,
                         leading space / marker, plural "s") merged onto ONE form: the group's most probable member in that row
                top10  : tokens, then only the top 10 kept, renormalised (= Task 1's recipe at T = 1)
Start (--start): ridge = Task 1's ridge stage (c chosen by validation KL against Task 1's top-10 target at T = 1, whatever
  the form, so every form starts from the same map); jpp = the released J++ matrix (.hf27/x1/lenses/9b/ref__released_jpp.pt),
  no constant (b = 0, not trained). Output temperature: chosen on the 7-point grid for the start, then learned.
--prox LAMBDA: adds LAMBDA * ||W - W_start||_F^2 / ||W_start||_F^2 to the training loss; early stopping then uses the
  validation KL plus the same term (the objective being minimised).
Logged per layer (validation rows of the pool only): KL of the start and of the fit, drift ||W - W0|| / ||W0||, agreement
  (target top-1 word in the lens's top-10 word tokens), and on the UNFILTERED top 10 of the lens: share of slots taken by
  junk tokens (fail the f4 token rule) and share taken by a repeated form of a word already higher in the list.
Usage: python scripts/t4/t4_fit.py Qwen/Qwen3.5-9B --target asked --n all --start ridge --target-form none --target-temp 1
"""
import argparse
import hashlib
import importlib.util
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
BS, EVAL_EVERY, LR_REL, PAT, MAXS = 256, 50, 3e-3, 6, 3000
JPP = f"{R}/.hf27/x1/lenses/9b/ref__released_jpp.pt"


def get_args(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("model")
    ap.add_argument("--target", choices=["next_same", "next_33", "asked"], required=True)
    ap.add_argument("--n", default="all")
    ap.add_argument("--tokens", default="")
    ap.add_argument("--layers", default="")
    ap.add_argument("--target-form", default="none", choices=["none", "tokens", "words", "top10"])
    ap.add_argument("--target-temp", default="1")
    ap.add_argument("--start", default="ridge", choices=["ridge", "jpp"])
    ap.add_argument("--prox", type=float, default=0.0)
    ap.add_argument("--max-steps", type=int, default=MAXS)
    ap.add_argument("--val-cap", type=int, default=8192)
    ap.add_argument("--root", default=f"{R}/.hf27/x1")
    ap.add_argument("--u33-root", default=f"{R}/.hf27/t4")
    ap.add_argument("--lens-dir", default=f"{R}/.hf27/t4/lenses/9b")
    ap.add_argument("--log-dir", default=f"{R}/runs/t4/fits")
    ap.add_argument("--name", default="", help="file stem (default built from the flags)")
    ap.add_argument("--no-save", action="store_true", help="smoke tests: write the json log only")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--cfg", default="", help="several fits in one process: comma list of start:prox:form:temp")
    return ap.parse_args(argv)


def stem_of(a):
    if a.name:
        return a.name
    st = a.start + (f"prox{a.prox:g}" if a.prox else ("free" if a.start == "jpp" else ""))
    return f"t4__{a.target}__n{a.n}__{st}__{a.target_form}__T{a.target_temp}"


# ------------------------------------------------------------------ head, masks, groups
class Head:
    def __init__(self, model_name):
        model = load_model(model_name, lite=True)
        self.model = model
        self.C = C = setup_C(model)
        self.Wu, self.gamma, self.V, self.d = C.Wu.float(), C.gamma.float(), C.V, C.d
        fs = importlib.util.spec_from_file_location("x1_filters", f"{R}/auto/filters.py")
        FM = importlib.util.module_from_spec(fs); fs.loader.exec_module(FM)
        texts = FM.decode_all(model.tokenizer, self.V)
        spec = FM.special_ids(model.tokenizer)
        bad = ("@",) + tuple(FM.MARKUP_CHARS)
        self.allowed = torch.tensor([any(c.isalnum() for c in s) and i not in spec and not any(c in s for c in bad)
                                     for i, s in enumerate(texts)], device=DEV)
        g, ng = FM.group_ids_of(texts)
        self.gid, self.ng = g.to(DEV), ng

    def logits(self, v):
        return (unit(v.float()) * self.gamma) @ self.Wu.T


# ------------------------------------------------------------------ data (x1 collection)
def chunks(root, tag, tokens):
    import glob
    return [os.path.dirname(m) for m in sorted(glob.glob(f"{root}/{tag}/{tokens}/c*/meta.pt"))]


class Data:
    """Rows of the x1 collection for a set of pool ids (= x1_fit_maps.NewData, default variant)."""

    def __init__(self, a, tag, ids):
        idset = set(ids)
        self.parts, ex_all, Tst, Ui, Up, Tex = [], [], [], [], [], {}
        for cd in chunks(a.root, tag, a.tokens):
            m = torch.load(f"{cd}/meta.pt")
            if not idset & set(m["ids"]):
                continue
            row_id = torch.tensor(m["ids"])[m["row_ex"]]
            sel = torch.nonzero(torch.tensor([int(i) in idset for i in row_id]))[:, 0]
            self.parts.append((cd, sel))
            ex_all.append(row_id[sel])
            if a.target == "next_same":
                Tst.append(torch.load(f"{cd}/T_same.pt")[sel])
            elif a.target == "next_33":
                Tst.append(torch.load(f"{cd}/T33.pt")[sel])
                ud = f"{a.u33_root}/{tag}/{a.tokens}/{os.path.basename(cd)}"
                assert os.path.exists(f"{ud}/done.pt"), f"no unmasked next_33 store {ud} (run t4_collect33.py)"
                Ui.append(torch.load(f"{ud}/U33_id.pt")[sel]); Up.append(torch.load(f"{ud}/U33_p.pt")[sel])
            else:
                T = torch.load(f"{cd}/T_asked.pt")
                for j, i in enumerate(m["ids"]):
                    if i in idset:
                        Tex[i] = T[j]
        self.ex = torch.cat(ex_all)
        missing = idset - set(self.ex.tolist())
        assert not missing, f"{len(missing)} ids have no rows in {a.tokens}"
        self.U = None
        if a.target == "asked":
            ex_ids = sorted(Tex)
            pos = {i: j for j, i in enumerate(ex_ids)}
            self.Tsrc = torch.stack([Tex[i] for i in ex_ids])
            self.tix = torch.tensor([pos[int(i)] for i in self.ex])
        else:
            self.Tsrc = torch.cat(Tst)
            self.tix = torch.arange(len(self.ex))
            if a.target == "next_33":
                self.U = (torch.cat(Ui), torch.cat(Up))

    def X(self, l):
        return torch.cat([torch.load(f"{cd}/X_L{l}.pt")[sel] for cd, sel in self.parts])


# ------------------------------------------------------------------ targets
class Target:
    """dense target distributions [B, V] fp32 for job rows, for a given form / temperature."""

    def __init__(self, head, Tsrc, tix, U, form, temp):
        self.h, self.Tsrc, self.tix, self.U = head, Tsrc, tix, U
        self.form, self.temp = form, temp

    def base_scores(self, rows):
        """(score [B, V], is_logit): logits for state targets; probabilities (0 off the support) for next_33."""
        if self.U is None:
            return self.h.logits(self.Tsrc[self.tix[rows]]), True
        ii, pp = self.U[0][rows].long(), self.U[1][rows].float()
        return torch.zeros(len(rows), self.h.V, device=DEV).scatter_(1, ii, pp), False

    @torch.no_grad()
    def __call__(self, rows, form=None, temp=None):
        form, temp = form or self.form, temp or self.temp
        s, is_logit = self.base_scores(rows)
        allowed = self.h.allowed
        if temp == "top1":
            if form != "none":
                s = s.masked_fill(~allowed, float("-inf") if is_logit else -1.0)
            return torch.zeros_like(s, dtype=torch.float32).scatter_(1, s.argmax(-1, keepdim=True), 1.0)
        T = float(temp)
        if is_logit:
            p = torch.softmax(s.float() / T, -1)
        else:
            p = s.clamp_min(0) ** (1.0 / T) if T != 1.0 else s
        if form != "none":
            p = p * allowed
        if form == "words":
            g = self.h.gid.expand(p.shape[0], -1)
            z = torch.zeros(p.shape[0], self.h.ng, device=DEV)
            gsum = z.scatter_add(1, g, p)
            gmax = z.scatter_reduce(1, g, p, "amax", include_self=True)
            ism = (p == gmax.gather(1, g)) & (p > 0)
            cnt = z.scatter_add(1, g, ism.float())
            p = torch.where(ism, gsum.gather(1, g) / cnt.gather(1, g).clamp_min(1), torch.zeros_like(p))
            del gsum, gmax, cnt, ism, z
        if form == "top10":
            v, i = p.topk(10, -1)
            p = torch.zeros_like(p).scatter_(1, i, v)
        return p / p.sum(-1, keepdim=True).clamp_min(1e-30)

    @torch.no_grad()
    def top1_word(self, rows):
        out = []
        for i in range(0, len(rows), BS):
            s, is_logit = self.base_scores(rows[i:i + BS])
            out.append(s.masked_fill(~self.h.allowed, float("-inf") if is_logit else -1.0).argmax(-1))
        return torch.cat(out)


def kl_rows(head, lg, P):
    lsm = torch.log_softmax(lg, -1)
    return (torch.xlogy(P, P) - P * lsm).sum(-1)


# ------------------------------------------------------------------ fitting (one layer)
class Fit:
    def __init__(self, head, X, tgt, tr, va, sub):
        self.h, self.X, self.tgt = head, X, tgt
        self.tr, self.va, self.sub = tr, va, sub
        self.edges = []
        self.W0, self.lam = None, 0.0

    def fwd(self, rows, Pm):
        return (self.X[rows] - Pm["mx"]) @ Pm["W"] + Pm["b"]

    def prox(self, Pm):
        if not self.lam:
            return 0.0
        return self.lam * ((Pm["W"] - self.W0) ** 2).sum() / self.W0n

    def kl(self, rows, Pm, tgt=None):
        tgt = tgt or self.tgt
        if not torch.is_grad_enabled():
            tot = 0.0
            for i in range(0, len(rows), BS):
                r = rows[i:i + BS]
                tot += kl_rows(self.h, Pm["logt"].exp() * self.h.logits(self.fwd(r, Pm)), tgt(r)).sum().item()
            return tot / len(rows)
        lg = Pm["logt"].exp() * self.h.logits(self.fwd(rows, Pm))
        return kl_rows(self.h, lg, tgt(rows)).mean()

    @torch.no_grad()
    def best_tau(self, Pm, rows, tgt=None, taus=None, extend=True):
        tgt = tgt or self.tgt
        TA = list(taus or TAUS)
        tot = torch.zeros(len(TA), device=DEV)
        for i in range(0, len(rows), BS):
            r = rows[i:i + BS]
            lg0, P = self.h.logits(self.fwd(r, Pm)), tgt(r)
            for j, a in enumerate(TA):
                tot[j] += kl_rows(self.h, lg0 * float(torch.tensor(a).exp()), P).sum()
        tot /= len(rows)
        j = int(tot.argmin())
        if extend and j in (0, len(TA) - 1):
            sg = -1 if j == 0 else 1
            ext = [TA[j] + sg * 0.5, TA[j] + sg * 1.0]
            v2, a2 = self.best_tau(Pm, rows, tgt, ext, extend=False)
            self.edges.append(dict(kind="logt", edge=TA[j], ext=ext))
            if v2 < tot[j].item():
                return v2, a2
        return tot[j].item(), TA[j]

    @torch.no_grad()
    def ridge(self, T, tgt_sel):
        """Task 1's ridge stage (target state T; c chosen by validation KL against tgt_sel)."""
        X, tr = self.X, self.tr
        mx, my = X[tr].mean(0), T[tr].float().mean(0)
        d = X.shape[1]
        G = torch.zeros(d, d, dtype=torch.float64, device=DEV)
        B = torch.zeros(d, T.shape[1], dtype=torch.float64, device=DEV)
        for i in range(0, len(tr), 32768):
            r = tr[i:i + 32768]
            Xc = (X[r] - mx).double()
            G += Xc.T @ Xc
            B += Xc.T @ (T[r].double() - my.double())
        s, U = torch.linalg.eigh(G)
        s = s.clamp_min(0)
        UtB = U.T @ B
        del G, B
        res = []

        def ev(g):
            W = (U @ (UtB / (s + g * s.mean())[:, None])).float()
            v, a = self.best_tau(dict(mx=mx, W=W, b=my), self.va, tgt_sel)
            res.append((v, g, a))
        for g in GRID:
            ev(g)
        v, g, a = min(res)
        if g in (GRID[0], GRID[-1]):
            ext = [g / 10, g / 100] if g == GRID[0] else [g * 3, g * 10]
            for e in ext:
                ev(e)
            self.edges.append(dict(kind="c", edge=g, ext=ext))
            v, g, a = min(res)
        W = (U @ (UtB / (s + g * s.mean())[:, None])).float()
        return dict(mx=mx, W=W, b=my.clone()), dict(c=g, val_kl_sel=v)

    def train(self, P0, seed, max_steps, train_b=True):
        Pm = {k: v.clone().requires_grad_(k == "W" or k == "logt" or (k == "b" and train_b)) for k, v in P0.items()}
        groups = [{"params": [Pm["W"]], "lr": LR_REL * P0["W"].std().item()}, {"params": [Pm["logt"]], "lr": 1e-2}]
        if train_b:
            groups.append({"params": [Pm["b"]], "lr": LR_REL * P0["b"].std().item()})
        opt = torch.optim.Adam(groups)

        def obj_val(P):
            with torch.no_grad():
                k = self.kl(self.va, P)
                return k + float(self.prox(P)), k
        o0, v0 = obj_val(Pm)
        with torch.no_grad():
            tr0 = self.kl(self.sub, Pm)
        best = (o0, v0, 0, {k: v.detach().clone() for k, v in Pm.items()})
        gen = torch.Generator(device=DEV).manual_seed(seed)
        bs = min(BS, len(self.tr))
        step, bad, t0 = 0, 0, time.time()
        while step < max_steps and bad < PAT:
            perm = self.tr[torch.randperm(len(self.tr), device=DEV, generator=gen)]
            for i in range(0, len(perm) - bs + 1, bs):
                loss = self.kl(perm[i:i + bs], Pm) + self.prox(Pm)
                opt.zero_grad(set_to_none=True)
                loss.backward()
                opt.step()
                step += 1
                if step % EVAL_EVERY == 0:
                    o, vk = obj_val(Pm)
                    if o < best[0] - 1e-4:
                        best, bad = (o, vk, step, {k: v.detach().clone() for k, v in Pm.items()}), 0
                    else:
                        bad += 1
                    if bad >= PAT or step >= max_steps:
                        break
        with torch.no_grad():
            Pb = best[3]
            rep = dict(val0=v0, val=best[1], obj_val=best[0], train0=tr0, train=self.kl(self.sub, Pb), step=best[2],
                       stopped=step, seconds=time.time() - t0, tau=float(Pb["logt"].exp()), batch=bs)
        return Pb, rep

    @torch.no_grad()
    def measures(self, Pm, rows, t1w):
        """agreement (target top-1 word group in the lens's top 10 word tokens); unfiltered top 10: junk share, repeat share."""
        C, hits, junk, rep = self.h.C, [], [], []
        for i in range(0, len(rows), 512):
            r = rows[i:i + 512]
            lg = self.h.logits(self.fwd(r, Pm))
            top = lg.masked_fill(~self.h.allowed, float("-inf")).topk(10, -1).indices
            hits.append((C.NORM[top] == C.NORM[t1w[i:i + 512]][:, None]).any(-1).float())
            tu = lg.topk(10, -1).indices
            junk.append((~self.h.allowed[tu]).float().mean(-1))
            g = self.h.gid[tu]
            dup = torch.zeros_like(g, dtype=torch.bool)
            for k in range(1, 10):
                dup[:, k] = (g[:, :k] == g[:, k:k + 1]).any(-1) & self.h.allowed[tu[:, k]]
            rep.append(dup.float().mean(-1))
        return dict(agree_val=torch.cat(hits).mean().item(), junk_top10=torch.cat(junk).mean().item(),
                    repeat_top10=torch.cat(rep).mean().item())


def commit():
    try:
        return subprocess.run(["git", "-C", R, "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
    except Exception:
        return ""


def to_file(Pm):
    W = Pm["W"].detach().float()
    return W.T.contiguous().half().cpu(), (Pm["b"].detach().float() - Pm["mx"].float() @ W).half().cpu()


def parse_cfgs(a):
    """--cfg 'start:prox:form:temp' entries (comma separated); default = the single-fit flags."""
    if not a.cfg:
        return [(a.start, a.prox, a.target_form, a.target_temp)]
    out = []
    for c in a.cfg.split(","):
        st, px, fm, tp = c.split(":")
        out.append((st, float(px), fm, tp))
    return out


def main(a):
    """Data loaded once; per layer X loaded once, the ridge start computed once, then every config fitted."""
    if DEV == "cuda":
        torch.backends.cuda.matmul.allow_tf32 = True
    TAG = tag_of(a.model)
    lay = [int(x) for x in a.layers.split(",")] if a.layers else LAYERS[TAG]
    if not a.tokens:
        a.tokens = "all" if a.n != "all" and int(a.n) <= 4096 else "last4"
    os.makedirs(a.lens_dir, exist_ok=True); os.makedirs(a.log_dir, exist_ok=True)
    cfgs = []
    for st_, px, fm, tp in parse_cfgs(a):
        b = argparse.Namespace(**vars(a)); b.start, b.prox, b.target_form, b.target_temp = st_, px, fm, tp
        if len(parse_cfgs(a)) > 1:
            b.name = ""
        stem = stem_of(b)
        if os.path.exists(f"{a.lens_dir}/{stem}.pt") and not a.force and not a.no_save:
            log(f"[t4 fit] exists {stem}"); continue
        cfgs.append(dict(a=b, stem=stem, W={}, b={}, rep={}, gsec=0.0))
    if not cfgs:
        return
    t_all = time.time()
    head = Head(a.model)
    allids = json.load(open(f"{R}/runs/x1/ids_train_{TAG}.json"))
    n = len(allids) if a.n == "all" else int(a.n)
    ids = allids[:n]
    data = Data(a, TAG, ids)
    ids_t = torch.tensor(ids)
    perm = torch.randperm(len(ids), generator=torch.Generator().manual_seed(0))
    nva = max(1, min(round(0.2 * len(ids)), 2000))
    va_ids = set(ids_t[perm[:nva]].tolist())
    isva = torch.tensor([int(e) in va_ids for e in data.ex])
    tr, va = torch.nonzero(~isva)[:, 0], torch.nonzero(isva)[:, 0]
    va_es = va[torch.randperm(len(va), generator=torch.Generator().manual_seed(2))[:a.val_cap]].sort().values
    sub = tr[torch.randperm(len(tr), generator=torch.Generator().manual_seed(1))[:4000]].sort().values
    tr, va, va_es, sub = tr.to(DEV), va.to(DEV), va_es.to(DEV), sub.to(DEV)
    Tsrc = data.Tsrc.to(DEV)
    tix = data.tix.to(DEV)
    U = None if data.U is None else (data.U[0].to(DEV), data.U[1].to(DEV))
    sel = Target(head, Tsrc, tix, U, "top10", "1")
    t1w = sel.top1_word(va)
    log(f"[t4 fit] {a.target} n{a.n}: {len(ids)} examples, {len(data.ex)} rows (train {len(tr)}, val {len(va)}), layers {lay}, "
        f"{len(cfgs)} configs {[c['stem'] for c in cfgs]} ({time.time() - t_all:.0f}s)")
    J = torch.load(JPP, map_location="cpu") if any(c["a"].start == "jpp" for c in cfgs) else None
    for l in lay:
        X = data.X(l).float().to(DEV)
        ridge0 = None
        for c in cfgs:
            b = c["a"]
            t0 = time.time()
            tgt = Target(head, Tsrc, tix, U, b.target_form, b.target_temp)
            F = Fit(head, X, tgt, tr, va, sub)
            rep = {}
            if b.start == "ridge":
                if ridge0 is None:
                    ridge0 = F.ridge(tix_state(Tsrc, tix), sel)
                P0 = {k: v.clone() for k, v in ridge0[0].items()}
                rep["ridge"] = ridge0[1]
            else:
                d = X.shape[1]
                P0 = dict(mx=torch.zeros(d, device=DEV), W=J["W"][l].float().T.contiguous().to(DEV), b=torch.zeros(d, device=DEV))
            v_sel, a0 = F.best_tau(P0, va, tgt)
            P0["logt"] = torch.tensor(float(a0), device=DEV)
            F.W0, F.W0n, F.lam = P0["W"].clone(), float((P0["W"] ** 2).sum()), b.prox
            rep["start"] = dict(val_kl=v_sel, logt=a0, **F.measures(P0, va, t1w))
            F.va = va_es
            Pb, r2 = F.train(P0, l, a.max_steps, train_b=(b.start == "ridge"))
            F.va = va
            with torch.no_grad():
                r2["val_full"] = F.kl(va, Pb) if len(va) > len(va_es) else r2["val"]
                r2["val_top10T1"] = F.kl(va, Pb, sel)
                r2["start_val_top10T1"] = F.kl(va, P0, sel)
                r2["drift"] = float(((Pb["W"] - P0["W"]).norm() / P0["W"].norm()))
            r2.update(F.measures(Pb, va, t1w))
            rep["fit"] = r2
            c["W"][l], c["b"][l] = to_file(Pb)
            sec = time.time() - t0
            c["gsec"] += sec
            rep["seconds"] = sec
            c["rep"][l] = rep
            log(f"[t4 fit {c['stem']}] L{l} ({sec:.0f}s) start KL {v_sel:.4f} -> fit {r2['val_full']:.4f} (step {r2['step']}/"
                f"{r2['stopped']}, tau {r2['tau']:.3f}, drift {r2['drift']:.3f}); top10T1 KL {r2['start_val_top10T1']:.4f} -> "
                f"{r2['val_top10T1']:.4f}; agree {rep['start']['agree_val']:.3f} -> {r2['agree_val']:.3f}; junk "
                f"{rep['start']['junk_top10']:.3f} -> {r2['junk_top10']:.3f}; repeat {rep['start']['repeat_top10']:.3f} -> "
                f"{r2['repeat_top10']:.3f}")
            del F, tgt
        del X, ridge0
        if DEV == "cuda":
            torch.cuda.empty_cache()
    sha = hashlib.sha1(json.dumps([int(i) for i in ids]).encode()).hexdigest()
    for c in cfgs:
        b = c["a"]
        meta = dict(estimator="map", target=a.target, n=len(ids), size=a.n, draw=0, ids_sha1=sha, fit_gpu_seconds=c["gsec"],
                    device=DEV, commit=commit(), tokens=a.tokens, inputs="all", start=b.start, prox=b.prox,
                    target_form=b.target_form, target_temp=b.target_temp, tau={l: c["rep"][l]["fit"]["tau"] for l in lay},
                    n_rows=len(data.ex), n_train_rows=len(tr), n_val_rows=len(va),
                    recipe="t4_fit: start -> KL to the form/temperature target over the whole vocabulary, Adam, patience 6")
        if not a.no_save:
            torch.save(dict(model=a.model, layers=lay, W=c["W"], b=None if b.start == "jpp" else c["b"], meta=meta),
                       f"{a.lens_dir}/{c['stem']}.pt")
            log(f"[t4 fit] wrote {a.lens_dir}/{c['stem']}.pt")
        json.dump(dict(args=vars(b), meta=meta, layers={str(l): r for l, r in c["rep"].items()}),
                  open(f"{a.log_dir}/{c['stem']}{'__smoke' if a.no_save else ''}.json", "w"), indent=1)
    log(f"[t4 fit] done {time.time() - t_all:.0f}s")


class tix_state:
    """row-indexable view of the target states (per-example states for asked)."""

    def __init__(self, Tsrc, tix):
        self.Tsrc, self.tix, self.shape = Tsrc, tix, (len(tix), Tsrc.shape[1])

    def __getitem__(self, r):
        return self.Tsrc[self.tix[r]]


if __name__ == "__main__":
    main(get_args())
