"""T7: build candidate lens files (INTERFACE format, fp16) for W2 (J++ + A constant), W4(a) layer transfer, W4(c) input
projection; and W2's top-20 word groups of the A-lens constant. Hub CPU. -> .hf27/t7/lenses/9b/*.pt, runs/t7/w2_const_words.md"""
import glob, json, sys
from pathlib import Path
import torch
R = "/workspace/o-lens-improvement"
torch.set_grad_enabled(False); torch.set_num_threads(4)
OUT = f"{R}/.hf27/t7/lenses/9b"
A = torch.load(f"{R}/.hf27/x1/lenses/9b/map__asked__nall__ce.pt")
J = torch.load(f"{R}/.hf27/x1/lenses/9b/ref__released_jpp.pt")
LAY = A["layers"]
f32 = lambda D: {l: v.float() for l, v in D.items()} if D else None
WA, bA, WJ = f32(A["W"]), f32(A["b"]), f32(J["W"])
bJ = f32(J.get("b"))
assert bJ is None, "released J++ has a constant; handle"
def save(name, W, b, meta):
    torch.save(dict(model=A["model"], layers=LAY, W={l: W[l].half() for l in LAY}, b=None if b is None else {l: b[l].half() for l in LAY},
                    meta=dict(estimator="t7_derived", **meta)), f"{OUT}/{name}.pt"); print("wrote", name, flush=True)
# validation activations (pool ids 0..1999, last prefix token)
X = {l: [] for l in LAY}
for cd in sorted(glob.glob(f"{R}/.hf27/x1/9b/last4/c00[01]*")):
    m = torch.load(f"{cd}/meta.pt")
    if min(m["ids"]) >= 2000: continue
    keep = (m["row_pos"] == m["P"][m["row_ex"]] - 1) & torch.tensor([m["ids"][int(e)] < 2000 for e in m["row_ex"]])
    sel = torch.nonzero(keep)[:, 0]
    for l in LAY: X[l].append(torch.load(f"{cd}/X_L{l}.pt")[sel].float())
X = {l: torch.cat(v) for l, v in X.items()}
# W2: J++ + scaled A constant
s = {l: float((X[l] @ WJ[l].T).norm(dim=-1).median() / (X[l] @ WA[l].T + bA[l]).norm(dim=-1).median()) for l in LAY}
print("scale", s)
save("t7_jpp_plus_aconst", WJ, {l: s[l] * bA[l] for l in LAY}, dict(scale=s, rule="out = h W_J^T + s_l b_A"))
# W4(a): layer transfer (L <- map of L')
for L, Lp in [(24, 20), (24, 28), (20, 24), (12, 24)]:
    for nm, W, b in [("a", WA, bA), ("jpp", WJ, None)]:
        W2 = dict(W); W2[L] = W[Lp]
        b2 = None if b is None else dict(b)
        if b2 is not None: b2[L] = b[Lp]
        save(f"t7_xfer_{nm}_L{L}from{Lp}", W2, b2, dict(rule=f"layer {L} read with the map of layer {Lp}"))
# W4(c): input projection onto the other lens's top-k right singular directions
for k in (256, 1024):
    for nm, W, b, Wo in [("a_inJ", WA, bA, WJ), ("jpp_inA", WJ, None, WA)]:
        W2 = {}
        for l in LAY:
            V = torch.linalg.svd(Wo[l], full_matrices=False).Vh[:k]  # [k, d] right singular (input) directions
            W2[l] = (W[l] @ V.T) @ V
        save(f"t7_proj_{nm}_k{k}", W2, b, dict(rule=f"input projected onto top-{k} right singular directions of the other lens"))
# W2: top-20 word groups of the A constant
sys.path.insert(0, f"{R}/scripts/ph1"); sys.path.insert(0, f"{R}/scripts/perf1")
import lite_model
from ph1_common import setup_C, unit
M = f"{R}/.hf27/cpu9b"; lite_model._snapshot_file = lambda _m, fn: str(Path(M) / fn)
model = lite_model.get_lite_model(M, device="cpu"); C = setup_C(model)
import importlib.util
fs = importlib.util.spec_from_file_location("f", f"{R}/auto/filters.py"); FM = importlib.util.module_from_spec(fs); fs.loader.exec_module(FM)
from olens.readout import Bench
F = FM.Filters(model.tokenizer, C.Wu.shape[0], [Bench.load(f"{R}/artifacts/bench/qwen3.5-9b.pt")]).get("f4")
txt = FM.decode_all(model.tokenizer, C.Wu.shape[0])
lines = ["# T7 W2: top-20 word groups (f4) of unembed(b_A), the trained A-lens constant", ""]
for l in (12, 20, 24, 28):
    lg = (unit(bA[l][None]) * C.gamma.float()) @ C.Wu.float().T
    lg[0, F.excluded_ids] = -float("inf")
    ids = FM.group_topk(lg[0], F.group_ids, 20)
    lines.append(f"- L{l}: " + ", ".join(repr(txt[i].strip()) for i in ids))
lines += ["", "Scale s_l applied to b_A in t7_jpp_plus_aconst: " + json.dumps({str(k): round(v, 3) for k, v in s.items()})]
open(f"{R}/runs/t7/w2_const_words.md", "w").write("\n".join(lines) + "\n"); print("\n".join(lines))
