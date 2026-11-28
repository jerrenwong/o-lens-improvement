"""d2 (I2) later-content distributions: for each passage prefix of runs/w9/prefixes_100k.json (its stored token ids),
the model generates 16 tokens GREEDILY (the natural continuation is not stored: e1's 30,500 rows have no provenance
and the sources would have to be re-streamed), and records its next-token distribution at each of the 16 steps.
Per row: p_later = mean over the 16 steps of softmax(logits) (steps after an EOS dropped); stored sparse: top-256.
u = mean of p_later over --nu train passages (random rows >= 2000, seed 0), full vocabulary.
Usage: python d2_later.py <hf model> [--start 0 --end 100000] [--bs 128]
Output: .hf27/d2/later_<tag>.pt = dict(ids [N,256] int32, val [N,256] fp16, gen [N,16] int32, u [V] float, u_rows, n_u)
        (parts .hf27/d2/later_<tag>_parts/<start>.pt while running; resumable).
= d2_later.py with a cache-free decoding loop (d2_later.py's hf.generate path: ~1 row/s)."""
import argparse
import json
import os
import sys
import time

import torch

R = "/workspace/o-lens-improvement"
sys.path.insert(0, f"{R}/src")
ap = argparse.ArgumentParser()
ap.add_argument("model")
ap.add_argument("--start", type=int, default=0)
ap.add_argument("--end", type=int, default=100000)
ap.add_argument("--bs", type=int, default=128)
ap.add_argument("--steps", type=int, default=16)
ap.add_argument("--nu", type=int, default=2000)
ap.add_argument("--chunk", type=int, default=10000)
ap.add_argument("--top", type=int, default=256)
args = ap.parse_args()
TAG = "27b" if "27B" in args.model else "2b" if "2B" in args.model else "9b"
from workspace_lens import get_hf_model  # noqa: E402

torch.set_grad_enabled(False)
dev = "cuda"
OUT = f"{R}/.hf27/d2/later_{TAG}_parts"
os.makedirs(OUT, exist_ok=True)
rows = json.load(open(f"{R}/runs/w9/prefixes_100k.json"))
NALL = len(rows)
g = torch.Generator().manual_seed(0)
u_rows = (2000 + torch.randperm(NALL - 2000, generator=g)[:args.nu]).tolist()
u_set = set(u_rows)
model = get_hf_model(args.model, attn_implementation="sdpa")
hf, tok = model._hf_model, model.tokenizer
_e = getattr(hf.generation_config, "eos_token_id", None)
eos = {tok.eos_token_id} | set(_e if isinstance(_e, (list, tuple)) else [_e])
eos = torch.tensor(sorted(e for e in eos if e is not None), device=dev)
V = hf.get_output_embeddings().weight.shape[0]
print(f"[d2 later] {args.model} rows {args.start}..{args.end}, V {V}, eos {eos.tolist()}", flush=True)


def run(idx):
    """greedy decoding WITHOUT a KV cache (16 full forwards of the growing sequence; hf.generate with the hybrid
    cache and the torch fallback kernels ran at ~1 row/s); EOS suppressed so every row gets 16 steps."""
    ids = torch.tensor([rows[i]["ids"] for i in idx], device=dev)
    P = torch.zeros(len(idx), V, device=dev)
    gen = []
    for t in range(args.steps):
        lg = hf(input_ids=ids, use_cache=False, logits_to_keep=1).logits[:, -1].float()[:, :V]
        P += torch.softmax(lg, -1)
        nx = lg.index_fill(1, eos, float("-inf")).argmax(-1)
        gen.append(nx)
        ids = torch.cat([ids, nx[:, None]], 1)
    P /= args.steps
    gen = torch.stack(gen, 1)
    g16 = torch.full((len(idx), args.steps), -1, dtype=torch.long, device=dev)
    g16[:, :gen.shape[1]] = gen
    return P, g16


t_all = time.time()
for c0 in range(args.start, args.end, args.chunk):
    c1 = min(args.end, c0 + args.chunk)
    part = f"{OUT}/{c0}.pt"
    if os.path.exists(part):
        continue
    groups = {}
    for i in range(c0, c1):
        groups.setdefault(len(rows[i]["ids"]), []).append(i)
    I = torch.zeros(c1 - c0, args.top, dtype=torch.int32)
    Pv = torch.zeros(c1 - c0, args.top, dtype=torch.float16)
    G = torch.zeros(c1 - c0, args.steps, dtype=torch.int32)
    usum = torch.zeros(V, device=dev, dtype=torch.float64)
    un = 0
    t0 = time.time()
    for L, idx in sorted(groups.items()):
        for b0 in range(0, len(idx), args.bs):
            bi = idx[b0:b0 + args.bs]
            P, g16 = run(bi)
            v, ii = P.topk(args.top, -1)
            loc = torch.tensor(bi) - c0
            I[loc], Pv[loc], G[loc] = ii.int().cpu(), v.half().cpu(), g16.int().cpu()
            um = torch.tensor([i in u_set for i in bi], device=dev)
            if um.any():
                usum += P[um].double().sum(0); un += int(um.sum())
    torch.save(dict(ids=I, val=Pv, gen=G, usum=usum.cpu(), un=un), part)
    print(f"[d2 later] rows {c0}..{c1}: {time.time() - t0:.0f}s ({(c1 - c0) / (time.time() - t0):.1f} rows/s); "
          f"example {rows[c0]['text'][-60:]!r} -> {tok.decode([t for t in G[0].tolist() if t >= 0])!r}", flush=True)
if args.start == 0 and args.end == NALL:
    parts = [torch.load(f"{OUT}/{c0}.pt") for c0 in range(0, NALL, args.chunk)]
    usum = sum(p["usum"] for p in parts); un = sum(p["un"] for p in parts)
    torch.save(dict(ids=torch.cat([p["ids"] for p in parts]), val=torch.cat([p["val"] for p in parts]),
                    gen=torch.cat([p["gen"] for p in parts]), u=(usum / max(1, un)).float(), u_rows=u_rows, n_u=un),
               f"{R}/.hf27/d2/later_{TAG}.pt")
    print(f"[d2 later] saved .hf27/d2/later_{TAG}.pt (u from {un} rows) {time.time() - t_all:.0f}s", flush=True)
