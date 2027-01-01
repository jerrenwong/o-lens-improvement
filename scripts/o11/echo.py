"""Echo check: remove from every answer all words that occur in the text read so far (stem match on 4+ letters), then repeat the own-token test. Answers left empty are ties (.5)."""
import json, re, sys
import torch
sys.path.insert(0, "/workspace/o-lens-improvement/.claude/worktrees/o9-asked-reader/scripts/o9")
from common import *  # noqa
from o8_lib import ar_many
from transformers import AutoTokenizer
torch.set_grad_enabled(False); O = f"{R}/.hf27/o11"; H = torch.load(f"{O}/pilot_h.pt"); A = [json.loads(l) for l in open(f"{O}/act.jsonl")]; I = [json.loads(l)["ids"] for l in open(f"{O}/pilot.jsonl")]
tok = AutoTokenizer.from_pretrained("Qwen/Qwen3.6-27B", revision="6a9e13bd6fc8f0983b9b99948120bc37f49c13e9"); K = ("l3", "token", "new", "shots", "s40_t12_raw"); P = {}
for i, r in enumerate(A): P.setdefault(r["p"], []).append(i)
st = lambda w: w.lower()[:5]  # noqa: E731
def strip(s, i):
    seen = {st(w) for w in re.findall(r"\w+", tok.decode(I[i]))}; parts = [p for p in re.split(r"[,\n]", s)]
    return ", ".join(" ".join(w for w in re.findall(r"\w+", p) if st(w) not in seen) for p in parts if any(st(w) not in seen for w in re.findall(r"\w+", p)))
ar = olens.load_ar(f"{SNAP}/ar/model.safetensors"); n = lambda x: torch.nn.functional.normalize(x, dim=-1); off = ~torch.eye(10, dtype=torch.bool); out = {}  # noqa: E731
for k in K:
    T = [strip(r[k], i) for i, r in enumerate(A)]; e = torch.tensor([not t for t in T]); D = n(ar_many(ar, [t or "." for t in T], 40)).cpu().float(); X = n(H[40].float()); S = []
    for v in P.values():
        if len(v) < 10: continue
        d, x = D[v], X[v]; c = n(d - d.mean(0) + 1e-9) @ n(x - x.mean(0)).T; w = (c.diag()[:, None] > c).float(); w[e[v]] = .5; S.append(w[off].mean())
    S = torch.stack(S); b = S[torch.randint(len(S), (2000, len(S)), generator=torch.Generator().manual_seed(0))].mean(1).quantile(torch.tensor([.025, .975])); out[k] = [float(S.mean()), *b.tolist(), float(e.float().mean())]
    print("ECHO", k, [round(x, 3) for x in out[k]], "words kept %.2f" % (sum(len(t.split()) for t in T) / sum(len(r[k].split()) for r in A)), flush=True)
json.dump(out, open(f"{O}/echo.json", "w"))
