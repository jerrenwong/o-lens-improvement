"""H1 check (pod, read-only): per cell of model_multihop + introspection, the size of the added term for A4 and P1,
and two counterfactual readouts (never judged; written under .hf27/w27p/cf/):
  P1@A4w: v = base + r_A4 * unit(P(h))          (P1's direction at A4's per-cell rms)
  A4@P1w: v = base + 0.5 * unit(a_p - loo mean)  (A4's direction at P1's constant rms 0.5; cells with one position: base)
base = unit(J++ h) (rms 1); A4 term = 0.5 * (unit(A1(h_p)) - mean_{q!=p} unit(A1(h_q))) (as w27_make_readouts --center);
P1 term = 0.5 * unit(ph1c(h)). Also re-decodes J++, A4, P1 to check against the stored readouts.
Decoding, f4 filter and top-10 as scripts/w27/w27_make_readouts.py (code copied from there)."""
import importlib.util, json, os, sys, time
import torch
from safetensors import safe_open
sys.path.append("/root/jpp_lens/src")
from transformers import AutoTokenizer
from transformers.models.qwen3_5.modeling_qwen3_5 import Qwen3_5RMSNorm
from workspace_lens.utils import load_lens_file
from wsbench import readplan
from wsbench.produce import store
from wsbench.produce.backend import DEFAULT_REVISION
from wsbench.produce.render import display_tokens

R = "/workspace/o-lens-improvement"
SNAP = "/root/hf27/hub/models--Qwen--Qwen3.6-27B/snapshots/1cda14dd71a3f47115850eb790f416f165da1cb5"
LAYERS = [24, 32, 40, 48, 56]; K = 10; BATCH = 256; dev = "cuda"; LAM = 0.5
OUT = f"{R}/.hf27/w27p/cf"
FAMS = sys.argv[1].split(",") if len(sys.argv) > 1 else ["model_multihop", "introspection"]
torch.set_grad_enabled(False)

def unit(x): return x / x.pow(2).mean(-1, keepdim=True).sqrt().clamp_min(1e-8)
def rms(x): return x.pow(2).mean(-1).sqrt()
def tensor(nm, file):
    with safe_open(f"{SNAP}/{file}", "pt") as f: return f.get_tensor(nm)

tok = AutoTokenizer.from_pretrained("Qwen/Qwen3.6-27B", revision=DEFAULT_REVISION)
W_U = tensor("lm_head.weight", "model-00008-of-00015.safetensors").to(dev).float()
V, D = W_U.shape
norm = Qwen3_5RMSNorm(D, eps=1e-6).to(dev)
norm.weight.data = tensor("model.language_model.norm.weight", "model-00015-of-00015.safetensors").to(dev).float()
J = load_lens_file(f"{R}/artifacts/baselines/jpp27b_released.pt", hf_model_name="Qwen/Qwen3.6-27B").jacobians_L_dict_FN
JPP = {l: {int(k): v for k, v in J.items()}[l].to(dev).float() for l in LAYERS}
def load_map(p):
    m = torch.load(p, map_location="cpu")
    return {int(l): (v["mx"].to(dev).float(), v["W" if "W" in v else "D"].to(dev).float() * v["scale"], v["my" if "my" in v else "c"].to(dev).float())
            for l, v in m.items() if l != "_meta" and int(l) in LAYERS}
MA = load_map(f"{R}/.hf27/w27/maps/a1.pt"); MP = load_map(f"{R}/.hf27/w27p/maps/27b_ph1c.pt")
def emap(M, h, l): mx, W, my = M[l]; return (h - mx) @ W + my

_fs = importlib.util.spec_from_file_location("w1_filters", f"{R}/auto/filters.py"); _fm = importlib.util.module_from_spec(_fs); _fs.loader.exec_module(_fm)
F = _fm.Filters(tok, V, []).get("f4"); EXCL = F.excluded_ids.to(dev); GROUP = F.group_ids.tolist()
def topk_rows(S):
    S[:, EXCL] = float("-inf"); v, ids = S.topk(256, -1); v, ids = v.tolist(), ids.tolist(); out = []
    for r in range(len(ids)):
        seen, oi = set(), []
        for t in ids[r]:
            g = GROUP[t]
            if g not in seen:
                seen.add(g); oi.append(t)
                if len(oi) == K: break
        if len(oi) < K: oi = _fm.group_topk(S[r], F.group_ids, K)
        out.append(oi)
    return out
def decode(Vv): return [display_tokens(tok, ids) for ids in topk_rows(norm(Vv) @ W_U.T)]

W = store.Store(f"{R}/.hf27/wsb/store", DEFAULT_REVISION, "fp32")
VAR = ["jpp", "A4", "P1", "P1@A4w", "A4@P1w"]
for fam in FAMS:
    t0 = time.time()
    specs = readplan.plan(fam, reads="full", fast=True)
    located = {s.id: store.locate(s, tok) for s in specs}
    have = W.has(fam, {i: at.key for i, at in located.items()})
    cells, _ = store.cells_for(W, fam, [s for s in specs if s.id in have], tok, pull=None, backend=None)
    cells = [c for c in cells if c.layer in LAYERS]
    outs = {v: open(f"{OUT}/{v}/{fam}.jsonl", "w") for v in VAR if not os.makedirs(f"{OUT}/{v}", exist_ok=True)}
    stats = open(f"{OUT}/stats_{fam}.jsonl", "w")
    for l in LAYERS:
        idx = [i for i, c in enumerate(cells) if c.layer == l]
        H = torch.stack([cells[i].h for i in idx]).float()
        Bs, As, Ps = [], [], []
        for b0 in range(0, len(idx), BATCH):
            h = H[b0:b0 + BATCH].to(dev)
            Bs.append(unit(h @ JPP[l].T)); As.append(unit(emap(MA, h, l))); Ps.append(unit(emap(MP, h, l)))
        B, A, P = torch.cat(Bs), torch.cat(As), torch.cat(Ps); del Bs, As, Ps
        grp = {}
        for j, i in enumerate(idx): grp.setdefault(cells[i].id, []).append(j)
        Ac = torch.zeros_like(A)
        for js in grp.values():
            if len(js) > 1:
                jt = torch.tensor(js, device=dev); A_ = A[jt]; Ac[jt] = A_ - (A_.sum(0, keepdim=True) - A_) / (len(js) - 1)
        tA4 = LAM * Ac; tP1 = LAM * P; rA = rms(tA4); rP = rms(tP1); rB = rms(B)
        cosAP = torch.nn.functional.cosine_similarity(tA4, tP1, dim=-1)
        for b0 in range(0, len(idx), BATCH):
            s = slice(b0, b0 + BATCH); b = B[s]
            vs = {"jpp": b, "A4": b + tA4[s], "P1": b + tP1[s], "P1@A4w": b + rA[s, None] * P[s],
                  "A4@P1w": b + LAM * torch.where(rA[s, None] > 0, unit(Ac[s]), torch.zeros_like(b))}
            dec = {k: decode(v) for k, v in vs.items()}
            for j, i in enumerate(idx[s]):
                c = cells[i]
                for k in VAR:
                    outs[k].write(json.dumps({"id": c.id, "layer": l, "pos": c.pos, "token": c.token, "tokens": dec[k][j]}, ensure_ascii=False) + "\n")
                jj = b0 + j
                stats.write(json.dumps({"id": c.id, "layer": l, "pos": c.pos, "n_pos": len(grp[c.id]), "r_base": round(rB[jj].item(), 4),
                                        "r_A4": round(rA[jj].item(), 4), "r_P1": round(rP[jj].item(), 4), "cos_A4_P1": round(cosAP[jj].item(), 4)}) + "\n")
        print(fam, l, len(idx), f"{time.time() - t0:.0f}s", f"mem {torch.cuda.max_memory_allocated() / 2**30:.1f}G", flush=True)
        del B, A, P, Ac, tA4, tP1, H
    for f in outs.values(): f.close()
    stats.close()
print("DONE", flush=True)
