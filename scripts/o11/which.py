"""Does the answer asked at token t fit t's activation better than the other 9 tokens' activations of the same passage? (chance 50%)
Answer -> AR -> direction, cosine with each of the 10 activations, passage means removed on both sides. Two ARs: released (next words) and ASKL (asked lists). Layer 40 and 48."""
import json, sys
import torch
sys.path.insert(0, "/workspace/o-lens-improvement/.claude/worktrees/o9-asked-reader/scripts/o9")
from common import *  # noqa
from o8_lib import ar_many
from safetensors.torch import load_file
torch.set_grad_enabled(False); O = f"{R}/.hf27/o11"; H = torch.load(f"{O}/pilot_h.pt")
A = [json.loads(l) for l in open(f"{O}/act.jsonl")]; K = [k for k in A[0] if k not in ("p", "where", "j", "x")]
P = {}
for i, r in enumerate(A): P.setdefault(r["p"], []).append(i)
P = [v for v in P.values() if len(v) == 10]; J = torch.arange(10); far = (J[:, None] - J[None]).abs() >= 4; off = ~torch.eye(10, dtype=torch.bool)
ar = olens.load_ar(f"{SNAP}/ar/model.safetensors"); prm = dict(ar.named_parameters()); out = {}
n = lambda x: torch.nn.functional.normalize(x, dim=-1)  # noqa: E731
for a in ("released", "ASKL"):
    if a != "released":
        for k, v in load_file(f"{R}/.hf27/o10/ckpt/AR_{a}.safetensors").items(): prm[k].data.copy_(v)
    for L in (40, 48):
        for k in K:
            D = n(ar_many(ar, [r[k] or "." for r in A], L)).cpu().float(); X = n(H[L].float()); S = []
            for v in P:
                d, x = D[v], X[v]; c = n(d - d.mean(0) + 1e-9) @ n(x - x.mean(0)).T; w = (c.diag()[:, None] > c).float() + .5 * (c.diag()[:, None] == c).float()
                S.append([w[off].mean(), w[far].mean(), (D[v] * X[v]).sum(-1).mean()])
            S = torch.tensor(S); b = S[torch.randint(len(S), (2000, len(S)), generator=torch.Generator().manual_seed(0))].mean(1).quantile(torch.tensor([.025, .975]), 0)
            out[f"{a}|{L}|{k}"] = [[round(float(S[:, q].mean()), 3), round(float(b[0, q]), 3), round(float(b[1, q]), 3)] for q in range(3)]
            print(a, L, k.ljust(14), "own>other", out[f"{a}|{L}|{k}"][0], "| >=4 apart", out[f"{a}|{L}|{k}"][1], "| cos", out[f"{a}|{L}|{k}"][2][0], flush=True)
json.dump(out, open(f"{O}/which.json", "w")); print("WHICH DONE")
