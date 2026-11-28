"""w27 targets (Qwen3.6-27B, U = "Unstated word" question, 3 wordings): the w9 "w2" rule (scripts/w9/w9_targets.py
build_w2: per wording top-10 word tokens with non-word / junk tokens removed, softmax, averaged over the wordings whose
raw top-1 is not junk), the target of the best plain recipe on 9B (= q2_fit / d2_targets "u").
  python w27_targets.py main      rows 0..99999 of runs/w9/prefixes_100k.json: Y = .hf27/ask5/acts_27b.pt Y_new rows
                                  0..30499 (verified == new collection, runs/w27/verify.json) + .hf27/w27/ynew/Y_w{k}.pt
                                  -> .hf27/w27/targets_u.pt dict(ids [N,30] int32, val [N,30], valid [N] bool,
                                     word [N] (top-1 of the mean kept answer state, f-masked, for a10), T [N,d] fp16
                                     (mean kept unit answer state = ridge target), wk [3,N])
  python w27_targets.py mid       A3 truncated-passage answers .hf27/w27/chat/YM_w{k}.pt [n,2,d] -> targets_mid.pt
                                  (same fields, rows = n*2 flattened, valid False where the slot is empty)
"""
import sys

import torch

R = "/workspace/o-lens-improvement"
sys.path.insert(0, f"{R}/scripts/st1")
sys.path.insert(0, f"{R}/scripts/perf1")
sys.path.insert(0, f"{R}/scripts/w9")
dev = "cuda"
torch.set_grad_enabled(False)
from lite_model import get_lite_model  # noqa: E402
import st1_common as C  # noqa: E402
import w9_targets  # noqa: E402

C.setup(get_lite_model("Qwen/Qwen3.6-27B"))
unit = C.unit
kind = sys.argv[1]
if kind == "main":
    Yo = torch.load(f"{R}/.hf27/ask5/acts_27b.pt", map_location="cpu")["Y_new"]  # [3, 30500, d]
    Y = [torch.cat([Yo[k], torch.load(f"{R}/.hf27/w27/ynew/Y_w{k}.pt")]) for k in range(3)]
    del Yo
    out = f"{R}/.hf27/w27/targets_u.pt"
    zero = torch.zeros(Y[0].shape[0], dtype=torch.bool)
else:
    Y = [torch.load(f"{R}/.hf27/w27/chat/YM_w{k}.pt").flatten(0, 1) for k in range(3)]
    zero = Y[0].abs().sum(-1) == 0
    out = f"{R}/.hf27/w27/targets_mid.pt"
N = Y[0].shape[0]
print(f"[w27 targets] {kind}: N={N}", flush=True)
Yk = [unit(y.float()) for y in Y]
del Y
raw1 = [C.topk(y, 1, m=None)[:, 0] for y in Yk]
junk = torch.stack([C.junk_tok[r] for r in raw1])  # [3, N]
keepk = ~junk & ~zero.to(dev)[None]
cnt = keepk.sum(0)
T = sum(Yk[k] * keepk[k].cpu()[:, None].float() for k in range(3)) / cnt.cpu().clamp_min(1)[:, None].float()
valid = (cnt > 0).cpu()
word = C.topk(T, 10)[:, 0].cpu()
wk = keepk.float() / cnt.clamp_min(1).float()
ids, val = w9_targets.build_w2(C, Yk, wk, 10, 1.0)
print(f"[w27 targets] wordings dropped {int(junk.sum())}/{3 * N}; rows invalid {int((~valid).sum())}", flush=True)
torch.save(dict(ids=ids, val=val, valid=valid, word=word, T=T.half(), wk=wk.cpu(), note=f"w2 rule, U question, {kind}"), out)
# answer report: most frequent top-1 target tokens (train rows)
from collections import Counter  # noqa: E402
cnt1 = Counter(C.strs[i] for i in ids[:, 0].tolist()[2000:])
print("[w27 targets] most frequent target top-1:", cnt1.most_common(40), flush=True)
for r in range(2000, 2015):
    print(r, [(C.strs[i], round(v, 2)) for i, v in zip(ids[r, :6].tolist(), val[r, :6].tolist())], flush=True)
print("saved", out, flush=True)
