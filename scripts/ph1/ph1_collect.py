"""ph1 collect: passage activations and U answer states at SEVERAL positions per passage (experiment 3).

Per passage (rows of runs/w9/prefixes_100k.json, raw passage ids as stored) there are P = K + 1 slots:
  slots 0..K-1  truncation points p (prefix = ids[:p+1]): one random position in each of K equal-width bins of
                [MINP, n-2] (seeded per row; -1 when the passage is too short for that bin)
  slot  K       the full passage (p = n-1)
  X_L<l>.pt  [n*P, d] fp16  output of block l at token p of ONE forward pass of the whole passage (causal, so equal to
                            the last-token activation of the truncated passage), l in the model's readout layers
  Y_w<k>.pt  [n*P, d] fp16  output of the LAST block at the last token of the U prompt (plain "unstated word" question
                            of the A-lens U / CE 98k, wording k = scripts/ask5/ask5_collect.W, chat few-shot, built by
                            q2_qs.prompt) whose passage text is decode(ids[:p+1]) for truncation slots and the stored
                            passage text o["text"].strip("\n") for the full slot (the text the stored U answers used);
                            zeros where the slot is -1. --reuse_full: the full-passage slot is copied from the existing
                            U collection (ph1_common.U_FULL: .hf27/ask5/Y_9b_w{k}.pt rows 0..30499 +
                            .hf27/w9/9b_new/Ys_w{k}.pt rows 30500..99999, same prompts) and checked by cosine on the
                            first 64 rows.
  meta.json  rows, pos [n, P], n_ids, slots, layers
Output in chunks (resumable): <out>/c<start>/ ; a chunk is complete when its meta.json exists (written last).
Usage: python ph1_collect.py <hf model | tiny dir> --start 0 --end 50000 [--chunk 10000] [--K 4] [--prefix_cache]
                            [--reuse_full '.hf27/ask5/Y_9b_w{k}.pt,.hf27/w9/9b_new/Ys_w{k}.pt']
"""
import argparse
import json
import os
import random
import sys
import time

import torch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ph1_common import DEV, LAYERS, P_, acts_at, last_states, load_full_u, load_model, log, passages, tag_of, u_prompt  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("model")
ap.add_argument("--start", type=int, default=0)
ap.add_argument("--end", type=int, default=50000)
ap.add_argument("--chunk", type=int, default=10000)
ap.add_argument("--K", type=int, default=4)
ap.add_argument("--minp", type=int, default=3, help="earliest truncation index (prefix of >= minp+1 tokens)")
ap.add_argument("--bs_x", type=int, default=128)
ap.add_argument("--bs_y", type=int, default=128)
ap.add_argument("--prefix_cache", action="store_true")
ap.add_argument("--reuse_full", default="", help="comma-separated part patterns with {k}: existing full-passage U answer "
                "states, parts concatenated in order = rows of prefixes_100k (ph1_common.U_FULL)")
ap.add_argument("--wordings", default="0,1,2")
ap.add_argument("--out", default="")
args = ap.parse_args()
torch.set_grad_enabled(False)
if DEV == "cuda":
    torch.backends.cuda.enable_cudnn_sdp(False)  # as w9_collect / d2_collect
TAG = tag_of(args.model)
LAY = LAYERS[TAG]
OUT = P_(args.out or f".hf27/ph1/{TAG}")
WK = [int(k) for k in args.wordings.split(",")]
P = args.K + 1


def positions(i, n):
    """K truncation indices (one per equal-width bin of [minp, n-2], -1 if the bin is empty) + the last index."""
    lo, hi = args.minp, n - 2
    rng = random.Random(1000003 * i + 11)
    out = []
    for b in range(args.K):
        a = lo + (hi - lo + 1) * b // args.K
        z = lo + (hi - lo + 1) * (b + 1) // args.K - 1
        out.append(rng.randint(a, z) if hi >= lo and z >= a else -1)
    return out + [n - 1]


def main():
    data = passages()
    t_load = time.time()
    model = load_model(args.model)
    tok = model.tokenizer
    d = model.d_model
    log(f"[ph1 collect] {args.model} ({TAG}) loaded {time.time() - t_load:.0f}s; layers {LAY}; K={args.K}; out {OUT}")
    for c0 in range(args.start, args.end, args.chunk):
        c1 = min(args.end, c0 + args.chunk)
        cd = f"{OUT}/c{c0:06d}"
        if os.path.exists(f"{cd}/meta.json"):
            log(f"   chunk {c0}..{c1} done, skipped"); continue
        os.makedirs(cd, exist_ok=True)
        rows = list(range(c0, c1))
        ids = [data[i]["ids"] for i in rows]
        pos = torch.tensor([positions(i, len(s)) for i, s in zip(rows, ids)])
        n = len(rows)
        timing = {}
        # ---- X at the slots: one forward per passage, batched by exact length
        if not all(os.path.exists(f"{cd}/X_L{l}.pt") for l in LAY):
            t0 = time.time()
            X = {l: torch.zeros(n, P, d, dtype=torch.float16) for l in LAY}
            groups = {}
            for j, s in enumerate(ids):
                groups.setdefault(len(s), []).append(j)
            for L, idx in sorted(groups.items()):
                r = acts_at(model, [ids[j] for j in idx], LAY, pos[idx], args.bs_x)
                for l in LAY:
                    X[l][torch.tensor(idx)] = r[l]
            for l in LAY:
                torch.save(X[l].flatten(0, 1).contiguous(), f"{cd}/X_L{l}.pt")
            timing["X_s"] = time.time() - t0
            log(f"   chunk {c0}: X {n} passages {timing['X_s']:.0f}s")
            del X
        # ---- U answer states for every (passage, slot); full slot = the stored passage text (as the stored U answers)
        texts = []
        for i, s, ps in zip(rows, ids, pos.tolist()):
            for j, p in enumerate(ps):
                texts.append(None if p < 0 else data[i]["text"].strip("\n") if j == P - 1
                             else tok.decode(s[:p + 1]).strip("\n"))
        for k in WK:
            f = f"{cd}/Y_w{k}.pt"
            if os.path.exists(f):
                continue
            t0 = time.time()
            Y = torch.zeros(n * P, d, dtype=torch.float16)
            need = [q for q, t in enumerate(texts) if t is not None and (not args.reuse_full or q % P != P - 1)]
            if args.reuse_full:
                Y[torch.arange(n) * P + P - 1] = load_full_u(args.reuse_full, k, c0, c1)
                if c0 == args.start:  # check: recompute the full slot of the first 64 passages
                    chk = [q * P + P - 1 for q in range(min(64, n))]
                    yc, _ = last_states(model, [tok(u_prompt(tok, k, texts[q]), add_special_tokens=False).input_ids
                                                for q in chk], args.bs_y, args.prefix_cache)
                    cs = torch.cosine_similarity(yc.float(), Y[chk].float(), -1)
                    log(f"   reuse_full check w{k}: cosine recomputed vs reused min {cs.min():.4f} mean {cs.mean():.4f}")
                    timing[f"reuse_check_w{k}"] = [cs.min().item(), cs.mean().item()]
                    assert cs.mean() > 0.98, "reused full-passage states do not match the U prompts"
            strs = [u_prompt(tok, k, texts[q]) for q in need]
            if c0 == args.start and k == WK[0]:
                log(f"   example prompt (slot 0): {strs[0]!r}")
            y, P0 = last_states(model, [tok(s, add_special_tokens=False).input_ids for s in strs], args.bs_y,
                                args.prefix_cache, label=f"Y w{k}")
            Y[torch.tensor(need)] = y
            torch.save(Y, f)
            timing[f"Y_w{k}_s"] = time.time() - t0
            log(f"   chunk {c0}: Y w{k} {len(need)} prompts {timing[f'Y_w{k}_s']:.0f}s "
                f"({len(need) / timing[f'Y_w{k}_s']:.1f}/s, shared prefix {P0})")
        meta = dict(rows=rows, pos=pos.tolist(), n_ids=[len(s) for s in ids], K=args.K, minp=args.minp, layers=LAY,
                    slots=[f"trunc{j}" for j in range(args.K)] + ["full"], wordings=WK, model=args.model,
                    question="U (scripts/ask5/ask5_collect.W)", reuse_full=args.reuse_full, timing=timing)
        json.dump(meta, open(f"{cd}/meta.json", "w"))
        log(f"   chunk {c0}..{c1} complete")
    log("[ph1 collect] done")


if __name__ == "__main__":
    main()
