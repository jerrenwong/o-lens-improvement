"""w27_collect2 = w27_collect.py plus --question q8 (decoy-example unstated word, scripts/d2/d2_qs.py, prompt builder
scripts/q2/q2_qs.prompt exactly as scripts/d2/d2_collect.py) and --mid_from PART (mode chat: read meta.json of that
part, i.e. reuse the stored chat activations, and only collect the truncated-passage answers into --part).

w27 collect (Qwen/Qwen3.6-27B): passage activations and unstated-word ("U") answer states for the A-lens fits.
Method = scripts/w9/w9_collect.py (batching by exact length, no padding, forward stopped after the deepest needed
block, optional shared-prefix KV cache for the question prompts) with the U question builder imported unchanged from
scripts/ask5/ask5_collect.py (FAM chat: chat template, thinking off, few-shot, assistant prefilled with the label).
Modes (each resumable per output file; outputs under .hf27/w27/<part>/):
  --mode x      X_L<l>.pt [n, d] fp16: output of block l at the passage's last token (passage ids alone, as stored
                in runs/w9/prefixes_100k.json), l in LAYERS (20..60 step 4)
  --mode y      Y_w<k>.pt [n, d] fp16: output of the LAST block at the U prompt's last token (wording k = 0,1,2);
                T50_w<k>.pt {ids [n,50] int32, logp [n,50] fp16}: top-50 of log_softmax(unembed(Y)) (full vocab)
  --mode chat   A3 inputs. Passage wrapped as the only user turn (apply_chat_template, add_generation_prompt,
                enable_thinking=False, no system prompt = the benchmark's render, docs/read_sites.md); positions:
                last content token + the 9 template tokens after it (<|im_end|> \\n <|im_start|> assistant \\n <think>
                \\n\\n </think> \\n\\n) + 2 random earlier content positions (seeded per row; -1 if the passage is too
                short). XC_L<l>.pt [n, 12, d] fp16 at CHAT_LAYERS; meta.json {rows, pos (index in the chat ids),
                content_start, n_ids}; then the U answer for the passage TRUNCATED after each mid position
                (decode of the chat content ids up to and including it): YM_w<k>.pt [n, 2, d] (zeros where -1).
  --verify      rows 2000..2199 of the old set: X vs .hf27/m27/acts_27b.pt (layers 24..56 step 8), Y (plain and
                prefix-cached) vs .hf27/ask5/acts_27b.pt; prints cosines; writes runs/w27/verify.json
Usage: python w27_collect.py --mode x|y|chat --start S --end E --part NAME [--rows_file f.json] [--prefix_cache]
"""
import argparse
import copy
import importlib
import json
import os
import random
import sys
import time

import torch

R = "/workspace/o-lens-improvement"
M = "Qwen/Qwen3.6-27B"
ap = argparse.ArgumentParser()
ap.add_argument("--mode", default="x")
ap.add_argument("--start", type=int, default=0)
ap.add_argument("--end", type=int, default=100000)
ap.add_argument("--rows_file", default="", help="json list of row indices (overrides start/end)")
ap.add_argument("--part", default="main")
ap.add_argument("--bs_x", type=int, default=128)
ap.add_argument("--bs_y", type=int, default=64)
ap.add_argument("--prefix_cache", action="store_true")
ap.add_argument("--verify", action="store_true")
ap.add_argument("--wordings", default="0,1,2")
ap.add_argument("--question", default="u", choices=["u", "q8"])
ap.add_argument("--mid_from", default="")
args = ap.parse_args()
LAYERS = list(range(20, 61, 4))
CHAT_LAYERS = [24, 32, 40, 48, 56]
sys.path.insert(0, f"{R}/scripts/ask5")
_argv = sys.argv
sys.argv = ["x", M, "chat"]
SPEC = importlib.import_module("ask5_collect")
sys.argv = _argv
if args.question == "q8":
    sys.path.insert(0, f"{R}/scripts/q2"); sys.path.insert(0, f"{R}/scripts/d2")
    import d2_qs  # noqa: E402
    import q2_qs  # noqa: E402
    d2_qs.hygiene()
    _Q8 = d2_qs.specs()["q8"]

    class _B:
        @staticmethod
        def build(tok, k, text):
            return q2_qs.prompt(tok, _Q8[k], text)
    SPEC = _B
from workspace_lens import get_hf_model  # noqa: E402

torch.set_grad_enabled(False)
torch.backends.cuda.enable_cudnn_sdp(False)  # as w9_collect
dev = "cuda"


class Stop(Exception):
    pass


def main():
    data = json.load(open(f"{R}/runs/w9/prefixes_100k.json"))
    if args.verify:
        idx_rows = list(range(2000, 2200))
        args.part = "verify"
    elif args.rows_file:
        idx_rows = json.load(open(args.rows_file))
    else:
        idx_rows = list(range(args.start, min(args.end, len(data))))
    rows = [data[i] for i in idx_rows]
    out_dir = f"{R}/.hf27/w27/{args.part}"
    os.makedirs(out_dir, exist_ok=True)
    os.makedirs(f"{R}/runs/w27", exist_ok=True)
    t_load = time.time()
    model = get_hf_model(M, attn_implementation="sdpa")
    tok = model.tokenizer
    last = len(model.layers) - 1
    n, d = len(rows), model.d_model
    print(f"[w27 collect] model loaded {time.time() - t_load:.0f}s; {len(model.layers)} layers d={d}; mode {args.mode} "
          f"part {args.part} n={n} -> {out_dir}", flush=True)
    tf = f"{out_dir}/timing.json"
    timing = json.load(open(tf)) if os.path.exists(tf) else {}
    timing["model_load_s"] = time.time() - t_load

    def run_group(seqs, layers, bs, pos=None, cache=None):
        """seqs same length; pos None (last token) or LongTensor [len(seqs), P] indices into the seq (of the
        continuation if cache). Returns {l: [n, P or 1, d] fp16 (cuda)}."""
        res = {l: [] for l in layers}
        stop_at = max(layers)
        for b0 in range(0, len(seqs), bs):
            ids = torch.tensor(seqs[b0:b0 + bs], device=dev)
            pb = None if pos is None else pos[b0:b0 + bs].to(dev)
            rec = {}

            def mk(l):
                def hook(m, i, oo):
                    hs = oo if torch.is_tensor(oo) else oo[0]
                    if pb is None:
                        rec[l] = hs[:, -1:].to(torch.float16)
                    else:
                        rec[l] = hs[torch.arange(hs.shape[0], device=dev)[:, None], pb.clamp_min(0)].to(torch.float16)
                    if l == stop_at:
                        raise Stop
                return hook
            hk = [model.layers[l].register_forward_hook(mk(l)) for l in layers]
            try:
                if cache is None:
                    model.forward(ids)
                else:
                    c = copy.deepcopy(cache)
                    c.reorder_cache(torch.zeros(ids.shape[0], dtype=torch.long, device=dev))
                    model._text_module(input_ids=ids, past_key_values=c, use_cache=True)
            except Stop:
                pass
            finally:
                for h in hk:
                    h.remove()
            for l in layers:
                res[l].append(rec[l])
        return {l: torch.cat(v) for l, v in res.items()}

    def batched(all_ids, layers, bs, pos=None, use_cache=False, label=""):
        """returns ({l: [N, P, d] fp16 cpu}, shared prefix length)"""
        P0, cache = 0, None
        if use_cache:
            while all(len(s) > P0 + 1 and s[P0] == all_ids[0][P0] for s in all_ids):
                P0 += 1
            P0 -= 1
            o = model._text_module(input_ids=torch.tensor([all_ids[0][:P0]], device=dev), use_cache=True)
            cache = o.past_key_values
            del o
        npos = 1 if pos is None else pos.shape[1]
        out = {l: torch.zeros(len(all_ids), npos, d, dtype=torch.float16) for l in layers}
        groups = {}
        for i, s in enumerate(all_ids):
            groups.setdefault(len(s), []).append(i)
        done, tk = 0, time.time()
        for L, idx in sorted(groups.items()):
            pp = None if pos is None else pos[idx]
            r = run_group([all_ids[i][P0:] for i in idx], layers, bs, pp, cache)
            ix = torch.tensor(idx)
            for l in layers:
                out[l][ix] = r[l].cpu()
            done += len(idx)
            if done // 5000 != (done - len(idx)) // 5000:
                print(f"      {label} {done}/{len(all_ids)} rows, {done / (time.time() - tk):.1f} rows/s", flush=True)
        return out, P0

    def top50(y):
        ids, lps = [], []
        for i in range(0, y.shape[0], 256):
            lg = model.unembed(y[i:i + 256].to(dev).float()).float()
            v, ii = torch.log_softmax(lg, -1).topk(50, -1)
            ids.append(ii.int().cpu()); lps.append(v.half().cpu())
        return dict(ids=torch.cat(ids), logp=torch.cat(lps))

    def save_t(key, dt, ntok, nrows, extra=None):
        timing[key] = dict(seconds=dt, tokens=ntok, tok_per_s=ntok / dt, rows=nrows, rows_per_s=nrows / dt, **(extra or {}))
        json.dump(timing, open(tf, "w"), indent=1)
        print(f"[w27 collect] {key}: {nrows} rows {dt:.0f}s, {nrows / dt:.1f} rows/s, {ntok / dt:.0f} tok/s "
              f"{extra or ''}", flush=True)

    def collect_y(texts, prefix, use_cache):
        for k in map(int, args.wordings.split(",")):
            part = f"{out_dir}/{prefix}_w{k}.pt"
            if os.path.exists(part):
                continue
            strs = [SPEC.build(tok, k, t) for t in texts]
            if k == 0:
                print(f"   example U w{k}: {strs[0]!r}", flush=True)
            ids = [tok(s, add_special_tokens=False).input_ids for s in strs]
            t0 = time.time()
            y, P0 = batched(ids, [last], args.bs_y, use_cache=use_cache, label=f"{prefix}{k}")
            y = y[last][:, 0]
            torch.cuda.synchronize()
            save_t(f"{prefix}{k}" + ("_pc" if use_cache else ""), time.time() - t0, sum(len(s) - P0 for s in ids),
                   len(ids), dict(shared_prefix=P0, mean_len=sum(map(len, ids)) / len(ids)))
            torch.save(y, part)
            if prefix == "Y":
                torch.save(top50(y), f"{out_dir}/T50_w{k}.pt")

    texts = [o["text"].strip("\n") for o in rows]
    if args.verify:
        verify(model, rows, texts, batched, out_dir, timing, tf)
        return
    if args.mode == "x":
        todo = [l for l in LAYERS if not os.path.exists(f"{out_dir}/X_L{l}.pt")]
        if todo:
            ids = [o["ids"] for o in rows]
            t0 = time.time()
            X, _ = batched(ids, todo, args.bs_x, label="X")
            torch.cuda.synchronize()
            save_t("X", time.time() - t0, sum(map(len, ids)), n, dict(layers=todo))
            for l in todo:
                torch.save(X[l][:, 0].contiguous(), f"{out_dir}/X_L{l}.pt")
        json.dump(idx_rows, open(f"{out_dir}/rows.json", "w"))
    elif args.mode == "y":
        collect_y(texts, "Y", args.prefix_cache)
        json.dump(idx_rows, open(f"{out_dir}/rows.json", "w"))
    elif args.mode == "chat":
        collect_chat(model, tok, rows, idx_rows, texts, batched, collect_y, out_dir, save_t)
    print("[w27 collect] done", flush=True)


def chat_ids(tok, text):
    s = tok.apply_chat_template([{"role": "user", "content": text}], tokenize=False, add_generation_prompt=True,
                                enable_thinking=False)
    return s, tok(s, add_special_tokens=False).input_ids


def collect_chat(model, tok, rows, idx_rows, texts, batched, collect_y, out_dir, save_t):
    mf = f"{out_dir}/meta.json"
    if args.mid_from:
        mf = f"{R}/.hf27/w27/{args.mid_from}/meta.json"
        assert os.path.exists(mf), mf
    if os.path.exists(mf):
        meta = json.load(open(mf))
    else:
        tail = None
        all_ids, pos, mids_txt = [], [], []
        for i, t in zip(idx_rows, texts):
            s, ids = chat_ids(tok, t)
            if tail is None:
                tail = tok.decode(ids[-9:])
                print(f"   chat example: {s!r}; tail {ids[-9:]} = {tail!r}", flush=True)
            assert tok.decode(ids[-9:]) == tail, (s, ids[-9:])
            assert tok.decode(ids[:3]) == "<|im_start|>user\n", tok.decode(ids[:3])
            cs, ce = 3, len(ids) - 10  # content token indices cs..ce (ce = last content token)
            cand = list(range(cs + 1, ce))  # at least 2 content tokens, never the last
            rng = random.Random(1000003 * i + 7)
            mids = sorted(rng.sample(cand, 2)) if len(cand) >= 2 else ([cand[0], -1] if cand else [-1, -1])
            p = [ce] + list(range(ce + 1, len(ids))) + mids
            all_ids.append(ids); pos.append(p)
            mids_txt.append([tok.decode(ids[cs:m + 1]).strip("\n") if m >= 0 else "" for m in mids])
        meta = dict(rows=idx_rows, pos=pos, n_ids=[len(x) for x in all_ids], mids_txt=mids_txt, layers=CHAT_LAYERS,
                    slots=["last_content"] + [f"tail{j}" for j in range(9)] + ["mid0", "mid1"])
        todo = [l for l in CHAT_LAYERS if not os.path.exists(f"{out_dir}/XC_L{l}.pt")]
        t0 = time.time()
        X, _ = batched(all_ids, todo, args.bs_x, pos=torch.tensor(pos), label="XC")
        torch.cuda.synchronize()
        save_t("XC", time.time() - t0, sum(map(len, all_ids)), len(all_ids))
        for l in todo:
            torch.save(X[l].contiguous(), f"{out_dir}/XC_L{l}.pt")
        json.dump(meta, open(mf, "w"))
    mids_txt = meta["mids_txt"]
    # U answers for the truncated passages (both mid slots in one pass; empty slots get a dummy text, zeroed after)
    flat = [m if m else "x" for pair in mids_txt for m in pair]
    sub = f"{out_dir}/_mid"
    os.makedirs(sub, exist_ok=True)
    collect_y_dir(collect_y, flat, sub, out_dir)
    for k in map(int, args.wordings.split(",")):
        f = f"{out_dir}/YM_w{k}.pt"
        if os.path.exists(f):
            continue
        y = torch.load(f"{out_dir}/YMflat_w{k}.pt").view(len(mids_txt), 2, -1)
        bad = torch.tensor([[not m for m in pair] for pair in mids_txt])
        y[bad] = 0
        torch.save(y, f)


def collect_y_dir(collect_y, flat, sub, out_dir):
    collect_y(flat, "YMflat", args.prefix_cache)


def verify(model, rows, texts, batched, out_dir, timing, tf):
    res = {}
    ids = [o["ids"] for o in rows]
    t0 = time.time()
    old_l = [24, 32, 40, 48, 56]
    X, _ = batched(ids, LAYERS, args.bs_x, label="X")
    torch.cuda.synchronize()
    res["X_seconds"] = time.time() - t0
    Xo = torch.load(f"{R}/.hf27/m27/acts_27b.pt", map_location="cpu")
    print("m27 keys", list(Xo.keys()), flush=True)
    for l in old_l:
        c = torch.cosine_similarity(Xo["X"][l][2000:2200].float(), X[l][:, 0].float(), -1)
        res[f"X_L{l}"] = (c.min().item(), c.mean().item())
    del Xo
    A = torch.load(f"{R}/.hf27/ask5/acts_27b.pt", map_location="cpu")
    last = len(model.layers) - 1
    tok = model.tokenizer
    for k in range(3):
        strs = [SPEC.build(tok, k, t) for t in texts]
        res[f"prompt_w{k}_equal"] = SPEC.build(tok, k, json.load(open(f"{R}/runs/e1/prefixes.json"))[0]["text"].strip("\n")) == A["prompts"][k]
        ii = [tok(s, add_special_tokens=False).input_ids for s in strs]
        for pc in (False, True):
            t0 = time.time()
            y, P0 = batched(ii, [last], args.bs_y, use_cache=pc, label=f"Y{k}")
            torch.cuda.synchronize()
            dt = time.time() - t0
            c = torch.cosine_similarity(A["Y_new"][k, 2000:2200].float(), y[last][:, 0].float(), -1)
            res[f"Y_w{k}{'_pc' if pc else ''}"] = (c.min().item(), c.mean().item())
            res[f"Y_w{k}{'_pc' if pc else ''}_seconds"] = dt
            res[f"Y_w{k}_shared_prefix"] = P0 if pc else res.get(f"Y_w{k}_shared_prefix")
    for k_, v in res.items():
        print(f"[verify 27b] {k_}: {v}", flush=True)
    json.dump(res, open(f"{R}/runs/w27/verify.json", "w"), indent=1)


if __name__ == "__main__":
    main()
