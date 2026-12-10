"""Noise check for the nextword control target (pool ids 0..499, chunk c000000_000500): stored vs recomputed states.
Compares (min cosine, max |diff|, top-1 word agreement, mean top-10 word-set overlap):
  A nextword stored (x1_nextword_collect: exact-length batches filled to 32) vs alone, first 8
  B unstated stored (x1_collect: exact-length batches of <= 32) vs alone, first 8
  C unstated stored vs recomputed with the x1_nextword_collect batching, all 500
-> runs/x1/label_check_nextword.json
"""
import json
import os
import sys

import torch

sys.argv = [sys.argv[0], "Qwen/Qwen3.5-9B", "--label", "nextword"]
sys.path.insert(0, "/workspace/o-lens-improvement/scripts/x1")
import x1_nextword_collect as X  # noqa: E402

R = X.R
pool = json.load(open(X.args.pool))
model = X.load_model(X.args.model)
tok, C = model.tokenizer, X.setup_C(model)
last, d = len(model.layers) - 1, model.d_model
allowed = X.allowed_mask(tok, C.V)
cd = f"{X.SRC}/c000000_000500"
ids = [int(i) for i in torch.load(f"{cd}/meta.pt")["ids"]]
pre = [pool[i]["prefix"] for i in ids]
Sn = torch.load(f"{X.OUT}/c000000_000500/T_asked.pt")
Su = torch.load(f"{cd}/T_asked.pt")


def top10(T):
    v = T.float().to(X.DEV)
    lg = (X.unit(v) * C.gamma.float()) @ C.Wu.float().T
    return lg.masked_fill(~allowed, float("-inf")).topk(10, -1).indices.cpu()


def cmp(x, y):
    a, b = top10(x), top10(y)
    x, y = x.float(), y.float()
    return dict(n=len(x), min_cos=torch.nn.functional.cosine_similarity(x, y, dim=-1).min().item(),
                max_abs=(x - y).abs().max().item(), top1w_same=(a[:, 0] == b[:, 0]).float().mean().item(),
                top10_overlap=sum(len(set(a[k].tolist()) & set(b[k].tolist())) / 10 for k in range(len(a))) / len(a))


K = 8
alone = lambda lab: torch.stack([X.question(model, tok, [p], lab, last, d, 1)[0][0] for p in pre[:K]])
res = dict(A_nextword_stored_vs_alone=cmp(Sn[:K], alone("nextword")),
           B_unstated_stored_vs_alone=cmp(Su[:K], alone("unstated")),
           C_unstated_stored_vs_recomputed_fill32=cmp(Su, X.question(model, tok, pre, "unstated", last, d, 32)[0]))
ok = all(r["min_cos"] > 0.995 for r in res.values()) and res["A_nextword_stored_vs_alone"]["top10_overlap"] >= 0.8
res["pass"] = ok
json.dump(res, open(f"{R}/runs/x1/label_check_nextword.json", "w"), indent=1)
print(json.dumps(res, indent=1))
assert ok
