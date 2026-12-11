"""x1b copy of scripts/x1/x1_nextword_collect.py; only change: the agreement json goes to runs/x1/2b/label_agree_<label>_<tag>.json
(the original path would overwrite the 9B file).

x1 control-label target collection (Task 1): the `asked` target with another question label.

For every chunk of an EXISTING input store .hf27/x1/<tag>/<tokens>/c<a>_<b>/ (default last4), builds
x1_prompts.build_question(tok, prefix, <label>) for the chunk's pool ids, runs the model and stores the final-block
output at the last prompt token (= x1_collect.question_pass with the label changed; nothing else differs) in
.hf27/x1/<tag>/<tokens>_<label>/c<a>_<b>/:
    T_asked.pt [n, d] fp16       same row order as the input chunk's meta["ids"] (asserted)
    meta.pt    {ids, valid (unmasked top-1 not junk, x1_collect rule), top1 (unmasked), top1w (word-token top-1),
                label, src_chunk, model}
The input store is only read. Resumable (a chunk with meta.pt is done).
--smoke K: first K ids of the first chunk, batched vs one at a time (asserts equal), plus the "unstated" label vs the
           stored T_asked (asserts the pipeline reproduces the original target). Writes nothing.
--agree:   on the validation ids (< 2000) report top-1 word agreement of <label> vs the real next token and vs the
           unstated top-1 -> runs/x1/label_agree_<label>.json
Usage (pod): python scripts/x1/x1_nextword_collect.py Qwen/Qwen3.5-9B --label nextword [--smoke 8 | --agree]
"""
import argparse
import glob
import importlib.util
import json
import os
import sys
import time

import torch

R = "/workspace/o-lens-improvement"
sys.path.insert(0, f"{R}/scripts/ph1")
sys.path.insert(0, f"{R}/scripts/x1")
from ph1_common import DEV, Stop, load_model, log, setup_C, tag_of, unit  # noqa: E402
import x1_prompts  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("model")
ap.add_argument("--label", default="nextword", choices=["nextword", "reply"])
ap.add_argument("--tokens", default="last4")
ap.add_argument("--root", default=f"{R}/.hf27/x1")
ap.add_argument("--pool", default=f"{R}/runs/x1/pool_100k.json")
ap.add_argument("--bs-q", type=int, default=32)
ap.add_argument("--smoke", type=int, default=0)
ap.add_argument("--agree", action="store_true")
args = ap.parse_args()
TAG = tag_of(args.model)
SRC = f"{args.root}/{TAG}/{args.tokens}"
OUT = f"{args.root}/{TAG}/{args.tokens}_{args.label}"


def allowed_mask(tok, V):  # = x1_collect.allowed_mask (f4 token rule)
    fs = importlib.util.spec_from_file_location("x1_filters", f"{R}/auto/filters.py")
    FM = importlib.util.module_from_spec(fs); fs.loader.exec_module(FM)
    strs = FM.decode_all(tok, V)
    spec = FM.special_ids(tok)
    bad = ("@",) + tuple(FM.MARKUP_CHARS)
    return torch.tensor([any(c.isalnum() for c in s) and i not in spec and not any(c in s for c in bad)
                         for i, s in enumerate(strs)], device=DEV)


def last_state(model, seqs, last):
    """[B, S, d] final-block outputs (= x1_collect.forward_hidden at `last`)."""
    rec = {}

    def hook(m, i, oo):
        rec[0] = oo if torch.is_tensor(oo) else oo[0]
        raise Stop
    h = model.layers[last].register_forward_hook(hook)
    try:
        model.forward(torch.tensor(seqs, device=DEV))
    except Stop:
        pass
    finally:
        h.remove()
    return rec[0]


@torch.no_grad()
def question(model, tok, prefixes, label, last, d, bs):
    """= x1_collect.question_pass target (exact-length batches, no padding), except that a short batch is filled up
    to bs rows with copies of its last row (outputs of the copies discarded): only (bs, length) shapes occur, so the
    fla Triton kernels autotune once per length instead of once per (batch, length) (~15x faster here)."""
    seqs = [x1_prompts.encode(tok, *x1_prompts.build_question(tok, p, label))[0] for p in prefixes]
    Ta = torch.zeros(len(seqs), d, dtype=torch.float16)
    g = {}
    for j, s in enumerate(seqs):
        g.setdefault(len(s), []).append(j)
    for L, idx in sorted(g.items()):
        for b0 in range(0, len(idx), bs):
            bi = idx[b0:b0 + bs]
            rows = bi + [bi[-1]] * (bs - len(bi))
            h = last_state(model, [seqs[j] for j in rows], last)
            Ta[torch.tensor(bi)] = h[:len(bi), -1].half().cpu()
    return Ta, seqs


def top1s(C, allowed, T):
    """(unmasked top-1, word-token top-1) of the final norm + LM head (= x1_fit_maps.Head.logits)."""
    lg = (unit(T.float().to(DEV)) * C.gamma.float()) @ C.Wu.float().T
    return lg.argmax(-1).cpu(), lg.masked_fill(~allowed, float("-inf")).argmax(-1).cpu()


def main():
    pool = json.load(open(args.pool))
    model = load_model(args.model)
    tok, C = model.tokenizer, setup_C(model)
    last, d = len(model.layers) - 1, model.d_model
    allowed = allowed_mask(tok, C.V)
    srcs = sorted(glob.glob(f"{SRC}/c*/meta.pt"))
    log(f"[x1 lbl] {args.model} label {args.label}: {len(srcs)} chunks in {SRC} -> {OUT}")
    if args.smoke:  # whole first chunk batched as in the real run; first K re-run one at a time
        m = torch.load(srcs[0]); ids = [int(i) for i in m["ids"]]
        pre = [pool[i]["prefix"] for i in ids]
        Tb, seqs = question(model, tok, pre, args.label, last, d, args.bs_q)
        K = args.smoke
        Ts = torch.stack([question(model, tok, [p], args.label, last, d, 1)[0][0] for p in pre[:K]])
        Tu, _ = question(model, tok, pre, "unstated", last, d, args.bs_q)
        Tst = torch.load(f"{os.path.dirname(srcs[0])}/T_asked.pt")

        def cmp(x, y):
            x, y = x.float(), y.float()
            return dict(max_abs=(x - y).abs().max().item(),
                        min_cos=torch.nn.functional.cosine_similarity(x, y, dim=-1).min().item(),
                        top1w_same=(top1s(C, allowed, x)[1] == top1s(C, allowed, y)[1]).float().mean().item())
        c1, c2 = cmp(Tb[:K], Ts), cmp(Tu, Tst)
        a, w = top1s(C, allowed, Tb[:K])
        log(f"   prompt 0: {tok.decode(seqs[0])!r}")
        for k in range(K):
            i = ids[k]
            log(f"   id {i}: {pre[k][-60:]!r} | next {tok.decode(pool[i]['cont_ids'][:1])!r} | {args.label} top1 "
                f"{tok.decode([int(a[k])])!r} word {tok.decode([int(w[k])])!r}")
        log(f"[x1 lbl smoke] {args.label}, chunk-batched vs alone (first {K}): {c1}")
        log(f"[x1 lbl smoke] unstated, chunk-batched recompute vs stored T_asked ({len(ids)}): {c2}")
        assert c1["min_cos"] > 0.995 and c1["top1w_same"] == 1.0 and c2["min_cos"] > 0.995, (c1, c2)
        return
    if args.agree:
        return agree(pool, tok, C, allowed, srcs)
    t0, done = time.time(), 0
    for mf in srcs:
        cd = os.path.dirname(mf)
        od = f"{OUT}/{os.path.basename(cd)}"
        if os.path.exists(f"{od}/meta.pt"):
            continue
        m = torch.load(mf)
        ids = [int(i) for i in m["ids"]]
        Ta, _ = question(model, tok, [pool[i]["prefix"] for i in ids], args.label, last, d, args.bs_q)
        a, w = top1s(C, allowed, Ta)
        valid = ~C.junk_tok[a.to(DEV)].cpu()
        os.makedirs(od, exist_ok=True)
        torch.save(Ta, f"{od}/T_asked.pt")
        torch.save(dict(ids=ids, valid=valid, top1=a, top1w=w, label=args.label, src_chunk=cd, model=args.model),
                   f"{od}/meta.pt")
        done += 1
        log(f"[x1 lbl] wrote {od}: valid {int(valid.sum())}/{len(ids)} ({time.time() - t0:.0f}s, {done} chunks)")
    agree(pool, tok, C, allowed, srcs)


@torch.no_grad()
def agree(pool, tok, C, allowed, srcs):
    nx, un, nw, tr = [], [], [], []
    for mf in srcs:
        m = torch.load(mf)
        if m["ids"][0] >= 2000:
            continue
        cd = os.path.dirname(mf)
        o = torch.load(f"{OUT}/{os.path.basename(cd)}/meta.pt")
        assert o["ids"] == [int(i) for i in m["ids"]]
        _, uw = top1s(C, allowed, torch.load(f"{cd}/T_asked.pt"))
        for k, i in enumerate(o["ids"]):
            if i < 2000:
                nw.append(int(o["top1w"][k])); un.append(int(uw[k])); tr.append(pool[i]["cont_ids"][0])
                nx.append(bool(m["valid"][k]))
    nw, un, tr, vu = torch.tensor(nw), torch.tensor(un), torch.tensor(tr), torch.tensor(nx)
    N = C.NORM.cpu()
    res = {}
    for name, sel in (("all_val_ids", torch.ones_like(vu)), ("unstated_valid", vu)):
        res[name] = dict(n=int(sel.sum()),
                         nextword_eq_real_next_exact=(nw == tr)[sel].float().mean().item(),
                         nextword_eq_real_next_norm=(N[nw] == N[tr])[sel].float().mean().item(),
                         nextword_eq_unstated_exact=(nw == un)[sel].float().mean().item(),
                         nextword_eq_unstated_norm=(N[nw] == N[un])[sel].float().mean().item(),
                         unstated_eq_real_next_norm=(N[un] == N[tr])[sel].float().mean().item())
    ex = [dict(id=k, real=tok.decode([int(tr[k])]), nextword=tok.decode([int(nw[k])]), unstated=tok.decode([int(un[k])]))
          for k in range(12)]
    out = dict(label=args.label, rule="top-1 over word tokens (f4 rule) of the final norm + LM head of the stored state; "
               "real next = pool cont_ids[0]; norm = st1 NORM word groups", **res, examples=ex)
    f = f"{R}/runs/x1/2b/label_agree_{args.label}_{TAG}.json"  # x1b copy: tagged path under runs/x1/2b (only change)
    json.dump(out, open(f, "w"), indent=1, ensure_ascii=False)
    log(f"[x1 lbl agree] {json.dumps(res)}\n   wrote {f}")


if __name__ == "__main__":
    main()
