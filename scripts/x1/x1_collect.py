"""x1 collect (Task 1, trained-map data): inputs and targets for the tuned-lens / A-lens maps, per pool example.

For each pool example (runs/x1/pool_100k.json, format in scripts/x1/INTERFACE.md), in chunks of 500 pool ids
(.hf27/x1/<tag>/<tokens>/c<start>_<end>/, resumable: a chunk with meta.pt is done):
  RAW pass over prefix_ids + cont_ids (no chat template, no special tokens), batched by exact length (no padding):
    X_L<l>.pt   [R, d] fp16  output of block l at each stored prefix token (rows = (example, token index), see meta)
    T_same.pt   [R, d] fp16  final-block output at the same token                       (target next_same)
    T33.pt      [R, d] fp16  mean final-block output over the token and the next 32       (ridge target of next_33)
    F33_id.pt   [R, 50] int32, F33_p.pt [R, 50] fp16: top 50 of the mean over the token and the next 32 positions of
                the model's next-token distribution, each position's softmax (full vocabulary, T=1) restricted to word
                tokens (f4 token rule, as scripts/w12/w12_targets.py) and renormalised before averaging (target next_33)
    T_end.pt    [n, d] fp16  final-block output at the last prefix token                (target next_end)
  QUESTION pass, x1_prompts.build_question(tok, prefix, "unstated") (no special tokens added):
    T_asked.pt  [n, d] fp16  final-block output at the last prompt token                (target asked)
    valid       example is invalid if the UNMASKED top-1 token of T_asked is junk (st1_common.junk_tok: special /
                added / whitespace-only tokens) -- the per-wording drop rule of scripts/w9/w9_fit.py
    --inprompt: XP_L<l>.pt [RP, d] fp16 = block outputs at the passage tokens (index >= 3 within the passage tokens,
                located with x1_prompts.encode = offset-mapping overlap with the span from build_question) INSIDE the
                question prompt; rows in metaP.pt.
  meta.pt {ids [n], P [n] prefix lengths, row_ex [R] (index into ids), row_pos [R] (token index in the prefix), valid [n],
           asked_top1 [n], tokens, layers, last_block, model}
Tokens (--tokens): all = every prefix token with index >= 3; last4 = the last prefix token + 4 random earlier tokens with
index >= 3 (random.Random(pool id)), or all of them if fewer.
After the chunks: runs/x1/ids_train_<tag>.json (valid training ids >= 2000 in pool order, over the contiguous
collected range from 2000; validity taken from the "all" collection where it exists, else "last4", so the list's
prefix never changes when more is collected) and runs/x1/collect_timing_<tag>_<tokens>.json.
Usage (pod): python scripts/x1/x1_collect.py Qwen/Qwen3.5-9B --ids-from 2000 --n 1500 --tokens all --inprompt [--min-valid 1024]
       python scripts/x1/x1_collect.py <model> --ids-only     (rewrite the id list from the collected chunks)
CPU test: the model may be a local tiny HF dir (scripts/ph1/make_tiny.py); --pool to use a stand-in pool file.
"""
import argparse
import glob
import importlib.util
import json
import os
import random
import sys
import time

import torch

R = "/workspace/o-lens-improvement"
sys.path.insert(0, f"{R}/scripts/ph1")
sys.path.insert(0, f"{R}/scripts/x1")
from ph1_common import DEV, LAYERS, Stop, load_model, log, setup_C, tag_of  # noqa: E402

CH, T0, H, TOPF = 500, 3, 32, 50
ap = argparse.ArgumentParser()
ap.add_argument("model")
ap.add_argument("--ids-from", type=int, default=2000)
ap.add_argument("--n", type=int, default=0)
ap.add_argument("--min-valid", type=int, default=0, help="go on past --n until this many valid TRAIN ids (>= 2000) "
                "are covered contiguously by this collection")
ap.add_argument("--tokens", choices=["all", "last4"], default="all")
ap.add_argument("--layers", default="")
ap.add_argument("--inprompt", action="store_true")
ap.add_argument("--pool", default=f"{R}/runs/x1/pool_100k.json")
ap.add_argument("--root", default=f"{R}/.hf27/x1")
ap.add_argument("--runs", default=f"{R}/runs/x1")
ap.add_argument("--bs", type=int, default=64)
ap.add_argument("--bs-q", type=int, default=32)
ap.add_argument("--ids-only", action="store_true")
ap.add_argument("--check", action="store_true", help="test: re-run single examples alone and assert stored rows")
args = ap.parse_args()
TAG = tag_of(args.model)
LAY = [int(x) for x in args.layers.split(",")] if args.layers else LAYERS[TAG]


def chunk_dirs(tag, tokens):
    out = {}
    for m in glob.glob(f"{args.root}/{tag}/{tokens}/c*/meta.pt"):
        a, b = map(int, os.path.basename(os.path.dirname(m))[1:].split("_"))
        out[a] = (b, os.path.dirname(m))
    return out


def write_ids(tag):
    """ids_train_<tag>.json from every finished chunk (validity: 'all' collection first, else 'last4')."""
    val = {}
    for tokens in ("last4", "all"):  # 'all' overwrites
        for a, (b, d) in chunk_dirs(tag, tokens).items():
            m = torch.load(f"{d}/meta.pt")
            for i, v in zip(m["ids"], m["valid"].tolist()):
                val[int(i)] = bool(v)
    ids, i = [], 2000
    while i in val:
        if val[i]:
            ids.append(i)
        i += 1
    os.makedirs(args.runs, exist_ok=True)
    json.dump(ids, open(f"{args.runs}/ids_train_{tag}.json", "w"))
    nv = sum(1 for k, v in val.items() if k < 2000 and v)
    log(f"[x1 collect] wrote {args.runs}/ids_train_{tag}.json: {len(ids)} valid train ids (pool 2000..{i - 1}); "
        f"valid validation rows (< 2000) collected: {nv}")
    return ids


def positions(pid, P):
    allp = list(range(T0, P))
    if args.tokens == "all" or len(allp) <= 5:
        return allp
    return sorted(random.Random(pid).sample(allp[:-1], 4)) + [P - 1]


def allowed_mask(tok, V):
    """f4 token rule without the benchmark's spared answers (= scripts/w12/w12_targets.py / w9_targets._allowed)."""
    fs = importlib.util.spec_from_file_location("x1_filters", f"{R}/auto/filters.py")
    FM = importlib.util.module_from_spec(fs); fs.loader.exec_module(FM)
    strs = FM.decode_all(tok, V)
    spec = FM.special_ids(tok)
    bad = ("@",) + tuple(FM.MARKUP_CHARS)
    return torch.tensor([any(c.isalnum() for c in s) and i not in spec and not any(c in s for c in bad)
                         for i, s in enumerate(strs)], device=DEV)


def forward_hidden(model, ids, layers):
    """{l: [B, S, d] block outputs} for a batch of equal-length id lists; stops after the deepest layer."""
    rec, stop_at = {}, max(layers)

    def mk(l):
        def hook(m, i, oo):
            rec[l] = oo if torch.is_tensor(oo) else oo[0]
            if l == stop_at:
                raise Stop
        return hook
    hk = [model.layers[l].register_forward_hook(mk(l)) for l in layers]
    try:
        model.forward(torch.tensor(ids, device=DEV))
    except Stop:
        pass
    finally:
        for h in hk:
            h.remove()
    return rec


def by_length(seqs):
    g = {}
    for j, s in enumerate(seqs):
        g.setdefault(len(s), []).append(j)
    return sorted(g.items())


@torch.no_grad()
def raw_pass(model, ex, last, allowed, d):
    """ex: list of pool dicts. Returns per-row arrays (rows in example order, positions ascending)."""
    pos = [positions(e["id"], len(e["prefix_ids"])) for e in ex]
    off = [0]
    for p in pos:
        off.append(off[-1] + len(p))
    Rn = off[-1]
    X = {l: torch.zeros(Rn, d, dtype=torch.float16) for l in LAY}
    Ts, T33 = torch.zeros(Rn, d, dtype=torch.float16), torch.zeros(Rn, d, dtype=torch.float16)
    Fid, Fp = torch.zeros(Rn, TOPF, dtype=torch.int32), torch.zeros(Rn, TOPF, dtype=torch.float16)
    Tend = torch.zeros(len(ex), d, dtype=torch.float16)
    seqs = [e["prefix_ids"] + e["cont_ids"] for e in ex]
    hl = sorted(set(LAY + [last]))
    for L, idx in by_length(seqs):
        for b0 in range(0, len(idx), args.bs):
            bi = idx[b0:b0 + args.bs]
            rec = forward_hidden(model, [seqs[j] for j in bi], hl)
            for k, j in enumerate(bi):
                P, p = len(ex[j]["prefix_ids"]), torch.tensor(pos[j], device=DEV)
                assert len(seqs[j]) == P + H
                r = slice(off[j], off[j + 1])
                for l in LAY:
                    X[l][r] = rec[l][k, p].half().cpu()
                hf = rec[last][k]  # [S, d]
                Ts[r] = hf[p].half().cpu()
                Tend[j] = hf[P - 1].half().cpu()
                a = int(p.min())  # windows t..t+32 for t in p: positions a .. P-1+32 = S-1
                hw = hf[a:].float()
                cs = torch.cat([torch.zeros(1, d, device=DEV), hw.cumsum(0)])
                T33[r] = ((cs[p - a + H + 1] - cs[p - a]) / (H + 1)).half().cpu()
                lg = model.unembed(hf[a:]).float()
                q = torch.softmax(lg, -1) * allowed
                q = q / q.sum(-1, keepdim=True).clamp_min(1e-12)
                del lg
                cq = torch.cat([torch.zeros(1, q.shape[1], device=DEV), q.cumsum(0)])
                del q
                mq = (cq[p - a + H + 1] - cq[p - a]) / (H + 1)
                del cq
                v, i = mq.topk(TOPF, -1)
                Fid[r], Fp[r] = i.int().cpu(), v.half().cpu()
            del rec
    row_ex = torch.tensor([j for j, p in enumerate(pos) for _ in p])
    row_pos = torch.tensor([t for p in pos for t in p])
    return dict(X=X, Ts=Ts, T33=T33, Fid=Fid, Fp=Fp, Tend=Tend, row_ex=row_ex, row_pos=row_pos)


@torch.no_grad()
def question_pass(model, tok, ex, last, d, inprompt):
    import x1_prompts
    enc = []
    for e in ex:
        s, span = x1_prompts.build_question(tok, e["prefix"], "unstated")
        ids, pp = x1_prompts.encode(tok, s, span)
        enc.append((ids, pp))
    seqs = [e[0] for e in enc]
    Ta = torch.zeros(len(ex), d, dtype=torch.float16)
    hl = sorted(set((LAY if inprompt else []) + [last]))
    rows = [(j, k) for j, (_, pp) in enumerate(enc) for k in range(T0, len(pp))] if inprompt else []
    XP = {l: torch.zeros(len(rows), d, dtype=torch.float16) for l in LAY} if inprompt else None
    first = {}
    for r_, (j, k) in enumerate(rows):
        first.setdefault(j, r_)
    for L, idx in by_length(seqs):
        for b0 in range(0, len(idx), args.bs_q):
            bi = idx[b0:b0 + args.bs_q]
            rec = forward_hidden(model, [seqs[j] for j in bi], hl)
            Ta[torch.tensor(bi)] = rec[last][:, -1].half().cpu()
            if inprompt:
                for k, j in enumerate(bi):
                    pp = enc[j][1]
                    if len(pp) <= T0:
                        continue
                    p = torch.tensor(pp[T0:], device=DEV)
                    r = slice(first[j], first[j] + len(p))
                    for l in LAY:
                        XP[l][r] = rec[l][k, p].half().cpu()
            del rec
    match = torch.tensor([[seqs[j][i] for i in pp] == ex[j]["prefix_ids"] for j, (_, pp) in enumerate(enc)])
    match1 = torch.tensor([[seqs[j][i] for i in pp][1:] == ex[j]["prefix_ids"][1:] for j, (_, pp) in enumerate(enc)])
    same_n = torch.tensor([len(pp) == len(ex[j]["prefix_ids"]) for j, (_, pp) in enumerate(enc)])
    out = dict(Ta=Ta, match1=match1, same_n=same_n, n_ptok=torch.tensor([len(pp) for _, pp in enc]), match=match, prompt0=tok.decode(seqs[0]))
    if inprompt:
        out.update(XP=XP, rowP_ex=torch.tensor([j for j, _ in rows]), rowP_pos=torch.tensor([k for _, k in rows]))
    return out


def main():
    if args.ids_only:
        write_ids(TAG)
        return
    pool = json.load(open(args.pool))
    t_load = time.time()
    model = load_model(args.model)
    tok = model.tokenizer
    C = setup_C(model)
    last = len(model.layers) - 1
    d = model.d_model
    allowed = allowed_mask(tok, C.V)
    log(f"[x1 collect] {args.model} ({TAG}) loaded {time.time() - t_load:.0f}s; layers {LAY}, last block {last}, "
        f"tokens {args.tokens}, inprompt {args.inprompt}, word tokens {int(allowed.sum())}/{C.V}")
    OUT = f"{args.root}/{TAG}/{args.tokens}"
    tim_f = f"{args.runs}/collect_timing_{TAG}_{args.tokens}.json"
    os.makedirs(args.runs, exist_ok=True)
    timing = json.load(open(tim_f)) if os.path.exists(tim_f) else {}
    c0 = args.ids_from // CH * CH
    end = args.ids_from + args.n
    while True:
        if c0 >= len(pool):
            break
        if c0 >= end:
            if not args.min_valid:
                break
            have = [m for a, (b, dd) in sorted(chunk_dirs(TAG, args.tokens).items()) if a >= 2000
                    for m in [torch.load(f"{dd}/meta.pt")]]
            nv, i = 0, 2000
            for m in have:  # contiguous from 2000
                if m["ids"][0] != i:
                    break
                nv += int(m["valid"][torch.tensor(m["ids"]) >= 2000].sum()); i = m["ids"][-1] + 1
            if nv >= args.min_valid:
                break
        c1 = min(c0 + CH, len(pool))
        cd = f"{OUT}/c{c0:06d}_{c1:06d}"
        need_main = not os.path.exists(f"{cd}/meta.pt")
        need_p = args.inprompt and not os.path.exists(f"{cd}/metaP.pt")
        if not (need_main or need_p):
            c0 = c1
            continue
        os.makedirs(cd, exist_ok=True)
        ex = pool[c0:c1]
        assert all(e["id"] == c0 + j for j, e in enumerate(ex)), "pool ids must equal list positions"
        tm = {}
        if DEV == "cuda":
            torch.cuda.reset_peak_memory_stats()
        if need_main:
            t0 = time.time()
            r = raw_pass(model, ex, last, allowed, d)
            tm["raw_s"] = time.time() - t0
            tm["raw_ex_per_s"] = len(ex) / tm["raw_s"]
            for l in LAY:
                torch.save(r["X"][l], f"{cd}/X_L{l}.pt")
            for k, f in (("Ts", "T_same"), ("T33", "T33"), ("Fid", "F33_id"), ("Fp", "F33_p"), ("Tend", "T_end")):
                torch.save(r[k], f"{cd}/{f}.pt")
        t0 = time.time()
        q = question_pass(model, tok, ex, last, d, need_p)
        tm["question_s"] = time.time() - t0
        tm["question_ex_per_s"] = len(ex) / tm["question_s"]
        top1 = C.topk(q["Ta"].float(), 1, m=None)[:, 0]
        valid = ~C.junk_tok[top1].cpu()
        if need_p:
            for l in LAY:
                torch.save(q["XP"][l], f"{cd}/XP_L{l}.pt")
            torch.save(dict(ids=[e["id"] for e in ex], row_ex=q["rowP_ex"], row_pos=q["rowP_pos"], n_ptok=q["n_ptok"],
                            match=q["match"], match1=q["match1"], same_n=q["same_n"], layers=LAY), f"{cd}/metaP.pt")
        if need_main:
            torch.save(q["Ta"], f"{cd}/T_asked.pt")
            torch.save(dict(ids=[e["id"] for e in ex], P=torch.tensor([len(e["prefix_ids"]) for e in ex]),
                            row_ex=r["row_ex"], row_pos=r["row_pos"], valid=valid, asked_top1=top1.cpu(),
                            n_ptok=q["n_ptok"], match=q["match"], match1=q["match1"], same_n=q["same_n"], tokens=args.tokens, layers=LAY, last_block=last,
                            model=args.model), f"{cd}/meta.pt")
        if DEV == "cuda":
            tm["peak_mem_gb"] = torch.cuda.max_memory_allocated() / 2 ** 30
        tm.update(n=len(ex), rows=int(len(r["row_ex"])) if need_main else None, valid=int(valid.sum()),
                  prompt_tok_match=float(q["match"].float().mean()),
                  prompt_tok_match_from1=float(q["match1"].float().mean()),  # in-prompt tokens[1:] == raw prefix[1:]
                  prompt_same_ntok=float(q["same_n"].float().mean()))
        timing[os.path.basename(cd) + ("" if need_main else "_P")] = tm
        ch = [v for k, v in timing.items() if k != "summary" and "prompt_tok_match_from1" in v]
        nt = sum(v["n"] for v in ch)
        timing["summary"] = dict(n=nt, **{k: sum(v[k] * v["n"] for v in ch) / max(1, nt) for k in
                                          ("prompt_tok_match_from1", "prompt_same_ntok", "prompt_tok_match")})
        json.dump(timing, open(tim_f, "w"), indent=1)
        if c0 == args.ids_from // CH * CH:
            log(f"   example question prompt: {q['prompt0']!r}")
        log(f"[x1 collect] wrote {cd}: {json.dumps({k: round(v, 3) if isinstance(v, float) else v for k, v in tm.items()})}")
        if args.check:
            check(model, ex, cd, last)
        c0 = c1
    write_ids(TAG)
    log(f"[x1 collect] wrote {tim_f}")


@torch.no_grad()
def check(model, ex, cd, last):
    """Test: example j alone (prefix only / full sequence), compare with the stored rows; the in-prompt rows equal the
    block outputs at the passage tokens found by x1_prompts.encode (a separate single-example run)."""
    import x1_prompts
    m = torch.load(f"{cd}/meta.pt")
    X0 = torch.load(f"{cd}/X_L{LAY[0]}.pt")
    Ts = torch.load(f"{cd}/T_same.pt"); Te = torch.load(f"{cd}/T_end.pt"); Ta = torch.load(f"{cd}/T_asked.pt")
    worst = 0.0
    for j in range(min(4, len(ex))):
        pids = ex[j]["prefix_ids"]
        rec = forward_hidden(model, [pids], sorted(set(LAY + [last])))  # prefix alone: causal => same states
        for rr in torch.nonzero(m["row_ex"] == j)[:, 0].tolist():
            i = int(m["row_pos"][rr])
            worst = max(worst, (X0[rr].float() - rec[LAY[0]][0, i].float().cpu()).abs().max().item(),
                        (Ts[rr].float() - rec[last][0, i].float().cpu()).abs().max().item())
        worst = max(worst, (Te[j].float() - rec[last][0, len(pids) - 1].float().cpu()).abs().max().item())
        s, span = x1_prompts.build_question(model.tokenizer, ex[j]["prefix"], "unstated")
        ids, pp = x1_prompts.encode(model.tokenizer, s, span)
        rq = forward_hidden(model, [ids], sorted(set(LAY + [last])))
        worst = max(worst, (Ta[j].float() - rq[last][0, -1].float().cpu()).abs().max().item())
        if os.path.exists(f"{cd}/metaP.pt"):
            mp = torch.load(f"{cd}/metaP.pt"); XP = torch.load(f"{cd}/XP_L{LAY[0]}.pt")
            for rr in torch.nonzero(mp["row_ex"] == j)[:, 0].tolist():
                worst = max(worst, (XP[rr].float() - rq[LAY[0]][0, pp[int(mp["row_pos"][rr])]].float().cpu()).abs().max().item())
            txt = model.tokenizer.decode([ids[i] for i in pp])
            assert ex[j]["prefix"].strip() in txt or txt.strip() in ex[j]["prefix"], (txt, ex[j]["prefix"])
    log(f"[x1 collect check] {cd}: max abs diff stored vs single-example recompute {worst:.2e}")
    assert worst < 1e-2, worst


if __name__ == "__main__":
    main()
