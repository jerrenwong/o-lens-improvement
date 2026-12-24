"""t6 step 1: verification by generation on Qwen3.5-9B (raw prompts, no chat template, greedy, 12 new tokens).
Per candidate pair: onehop A/B, twohop A/B, mention -> continuation; top-5 next tokens at the last position of each
two-hop prompt. Output .hf27/t6/verify_gen.json (raw generations; the rules are applied by t6_select.py on the hub).
Usage: python t6_verify.py [--limit N] [--bs 32]"""
import argparse
import json
import os
import sys
import time

import torch

sys.path.insert(0, f"{os.path.dirname(os.path.abspath(__file__))}/../ph1")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ph1_common import DEV, R, load_model, log  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--model", default="Qwen/Qwen3.5-9B")
ap.add_argument("--limit", type=int, default=0)
ap.add_argument("--bs", type=int, default=32)
ap.add_argument("--shard", default="", help="i/k: only every k-th pair, output suffix _i (merged by t6v3/merge_gen.py)")
ap.add_argument("--fmt", default="raw", choices=["raw", "v1", "v2"])
args = ap.parse_args()
torch.set_grad_enabled(False)

from t6_common import CAND, RAW  # noqa: E402
pairs = json.load(open(CAND))
if args.limit:
    pairs = pairs[:args.limit]
if args.shard:
    _i, _k = map(int, args.shard.split("/"))
    pairs = pairs[_i::_k]
model = load_model(args.model)
tok, hf = model.tokenizer, model._hf_model
enc = lambda s: tok(s, add_special_tokens=False).input_ids  # noqa: E731
from t6_common import prompts_of, scorable  # noqa: E402
allp = json.load(open(CAND))
prompts = {}
for p in pairs:
    pr = prompts_of(p, args.fmt, allp)
    if pr is None:
        continue
    for k in ("onehopA", "onehopB", "twohopA", "twohopB", "mention"):
        prompts[(p["id"], k)] = pr[k]
keys = list(prompts)
ids = [enc(prompts[k]) for k in keys]
groups = {}
for i, s in enumerate(ids):
    groups.setdefault(len(s), []).append(i)
SH = "_" + args.shard[0] if args.shard else ""
out, top5 = [None] * len(keys), [None] * len(keys)
t0 = time.time()
for L, idx in sorted(groups.items()):
    log(f"length {L}: {len(idx)} prompts, {time.time() - t0:.0f}s")
    for b0 in range(0, len(idx), args.bs):
        bi = idx[b0:b0 + args.bs]
        x = torch.tensor([ids[i] for i in bi], device=DEV)
        o = hf.generate(input_ids=x, attention_mask=torch.ones_like(x), max_new_tokens=12, do_sample=False,
                        pad_token_id=tok.pad_token_id or tok.eos_token_id, output_scores=True,
                        return_dict_in_generate=True)
        t5 = o.scores[0].float().topk(5, -1).indices.tolist()
        for i, row, tt in zip(bi, o.sequences[:, L:].tolist(), t5):
            out[i] = tok.decode(row, skip_special_tokens=True)
            top5[i] = [tok.decode([t]) for t in tt]
log(f"generated {len(keys)} prompts in {time.time() - t0:.0f}s; e.g. {prompts[keys[2]]!r} -> {out[2]!r} top5 {top5[2]}")
res = {}
for k, o, t in zip(keys, out, top5):
    res.setdefault(k[0], {})[k[1]] = dict(prompt=prompts[k], text=o, **({"top5": t} if k[1].startswith("twohop") else {}))
from t6_common import bridge_token  # noqa: E402
for p in pairs:
    if p["id"] not in res:
        continue
    for s in "AB":
        res[p["id"]][f"scor{s}"] = dict(zip(("ids", "nfs"), scorable(tok, p[s]["bridge_aliases"])))
        tid, single, nf, inf = bridge_token(tok, p[s]["bridge"])
        res[p["id"]][f"bridge{s}"] = dict(tok=tid, tokstr=tok.decode([tid]), single=single, nf=nf, informative=inf)
os.makedirs(RAW, exist_ok=True)
json.dump(dict(model=args.model, fmt=args.fmt, gen=res), open(f"{RAW}/verify_gen_{args.fmt}{SH}.json", "w"), ensure_ascii=False, indent=0)
log(f"saved {RAW}/verify_gen_{args.fmt}{SH}.json")
