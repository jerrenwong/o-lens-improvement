"""T7 W4(b): linear algebra on A-lens (map__asked__nall__ce, constant on) vs released J++ at layers 12, 20, 24, 28.
Hub CPU. Validation activations = pool ids 0..1999, last prefix token, from .hf27/x1/9b/last4 (fit never used them).
-> runs/t7/w4b.md, runs/t7/w4b.json"""
import glob, json, os, sys
from pathlib import Path
import torch
R = "/workspace/o-lens-improvement"
torch.set_grad_enabled(False); torch.set_num_threads(4)
sys.path.insert(0, f"{R}/scripts/ph1"); sys.path.insert(0, f"{R}/scripts/perf1"); sys.path.insert(0, f"{R}/src")
import lite_model
from ph1_common import setup_C, unit
M = f"{R}/.hf27/cpu9b"
lite_model._snapshot_file = lambda _m, fn: str(Path(M) / fn)
model = lite_model.get_lite_model(M, device="cpu")
C = setup_C(model)
Wu, gamma = C.Wu.float(), C.gamma.float()
import importlib.util
fs = importlib.util.spec_from_file_location("f", f"{R}/auto/filters.py"); FM = importlib.util.module_from_spec(fs); fs.loader.exec_module(FM)
from olens.readout import Bench
F = FM.Filters(model.tokenizer, Wu.shape[0], [Bench.load(f"{R}/artifacts/bench/qwen3.5-9b.pt")]).get("f4")
mask = torch.zeros(Wu.shape[0], dtype=torch.bool); mask[F.excluded_ids] = True
G = F.group_ids
LAY = [12, 20, 24, 28]
A = torch.load(f"{R}/.hf27/x1/lenses/9b/map__asked__nall__ce.pt")
J = torch.load(f"{R}/.hf27/x1/lenses/9b/ref__released_jpp.pt")
X = {l: [] for l in LAY}
for cd in sorted(glob.glob(f"{R}/.hf27/x1/9b/last4/c00[01]*")):
    m = torch.load(f"{cd}/meta.pt")
    if min(m["ids"]) >= 2000: continue
    last = m["row_pos"] == m["P"][m["row_ex"]] - 1
    keep = last & torch.tensor([m["ids"][int(e)] < 2000 for e in m["row_ex"]])
    sel = torch.nonzero(keep)[:, 0]
    for l in LAY: X[l].append(torch.load(f"{cd}/X_L{l}.pt")[sel].float())
X = {l: torch.cat(v) for l, v in X.items()}
print("val rows", X[LAY[0]].shape, flush=True)
def stats(W):
    s = torch.linalg.svdvals(W)
    p = s**2 / (s**2).sum()
    return dict(eff_rank=float(torch.exp(-(p * p.clamp_min(1e-30).log()).sum())), n90=int((p.cumsum(0) < 0.9).sum() + 1),
                top5_sv=[float(x) for x in s[:5]])
def topgroups(O):
    lg = (unit(O) * gamma) @ Wu.T
    lg[:, mask] = -float("inf")
    out = []
    for r in lg:
        top = r.topk(200).indices; seen = []
        for t in top.tolist():
            g = int(G[t])
            if g not in seen: seen.append(g)
            if len(seen) == 10: break
        out.append(set(seen))
    return out
def span_share(O, Wother, k=256):
    U = torch.linalg.svd(Wother, full_matrices=False).U[:, :k]  # top-k output directions of the other lens
    Oc = O - O.mean(0)
    return float(((Oc @ U) ** 2).sum() / (Oc ** 2).sum())
res = {}
for l in LAY:
    WA, bA, WJ = A["W"][l].float(), A["b"][l].float(), J["W"][l].float()
    bJ = J["b"][l].float() if J.get("b") else torch.zeros(WA.shape[0])
    x = X[l]
    OA, OJ = x @ WA.T + bA, x @ WJ.T + bJ
    cos = torch.nn.functional.cosine_similarity(OA, OJ, dim=-1)
    ov = []
    for i in range(0, len(x), 250):
        ta, tj = topgroups(OA[i:i+250]), topgroups(OJ[i:i+250])
        ov += [len(a & b) / 10 for a, b in zip(ta, tj)]
    res[l] = dict(A=stats(WA), J=stats(WJ), cos_mean=float(cos.mean()), cos_median=float(cos.median()),
                  top10_overlap=float(torch.tensor(ov).mean()),
                  A_in_Jspan256=span_share(OA, WJ), J_in_Aspan256=span_share(OJ, WA),
                  const_share_A=float((bA.norm() ** 2) / (OA ** 2).sum(-1).mean()))
    print(l, json.dumps(res[l]), flush=True)
json.dump(res, open(f"{R}/runs/t7/w4b.json", "w"), indent=1)
L = ["# T7 W4(b): linear algebra, A-lens (trained, const on) vs released J++ (val ids 0..1999, last prefix token, n=%d)" % len(X[LAY[0]]), "",
     "| layer | eff. rank A | eff. rank J | #SV for 90% A | #SV 90% J | cos(out A, out J) mean | top-10 group overlap | var(A out) in J top-256 span | var(J out) in A top-256 span | |b_A|^2 / mean |out_A|^2 |",
     "|---|---|---|---|---|---|---|---|---|---|"]
for l, r in res.items():
    L.append(f"| {l} | {r['A']['eff_rank']:.1f} | {r['J']['eff_rank']:.1f} | {r['A']['n90']} | {r['J']['n90']} | {r['cos_mean']:.3f} | {r['top10_overlap']:.3f} | {r['A_in_Jspan256']:.3f} | {r['J_in_Aspan256']:.3f} | {r['const_share_A']:.3f} |")
open(f"{R}/runs/t7/w4b.md", "w").write("\n".join(L) + "\n"); print("\n".join(L))
