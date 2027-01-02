"""Every o12 AR x next words / asked answers on the same 1,500 held-out activations (one random layer each): RL reward (c^2-m)/(1-m), and how often next words beat the asked answer."""
import json, torch
from safetensors.torch import load_file
from common import *  # noqa
from data import load
torch.set_grad_enabled(False); C = f"{R}/.hf27/o10/ckpt"
d = load("ar", "NEXT", limit=8000); u = torch.nn.functional.normalize(d["vec"].float(), dim=-1); MU = torch.stack([(u[d["layer"] == L].mean(0) ** 2).sum() for L in range(64)]); del d, u
E = {k: load("eval", k, nlay=1) for k in ("NEXT", "SHOTS")}; assert E["NEXT"]["cut"] == E["SHOTS"]["cut"]
ix = torch.randperm(len(E["NEXT"]["layer"]), generator=torch.Generator().manual_seed(3))[:1500]; L = E["NEXT"]["layer"][ix]; H = E["NEXT"]["vec"][ix].float(); m = MU[L]
ar = olens.load_ar(f"{SNAP}/ar/model.safetensors"); ar.eval(); tok = ar.tok; P = dict(ar.named_parameters()); out = {}; band = (L >= 32) & (L < 60)
sh = torch.randperm(1500, generator=torch.Generator().manual_seed(4))
def sc(t):
    c = []
    for s in range(0, 1500, 100):
        q = [tok.encode(olens.TAG.format(n=int(l)), add_special_tokens=False) + tok.encode(" " + x.strip(), add_special_tokens=False)[:32] for x, l in zip(t[s:s + 100], L[s:s + 100])]; x = torch.zeros(100, max(map(len, q)), dtype=torch.long)
        for i, z in enumerate(q): x[i, :len(z)] = torch.tensor(z)
        h = ar.backbone(input_ids=x.cuda()).last_hidden_state[torch.arange(100), torch.tensor([len(z) - 1 for z in q])]
        c.append(torch.nn.functional.cosine_similarity(ar.head(h.float()).cpu(), H[s:s + 100], dim=-1))
    c = torch.cat(c).clamp_min(0); return (c ** 2 - m) / (1 - m)
for a in ("released", "NEXT", "SHOTS", "SHOTS_SCR", "NEXT_SCR"):
    if a != "released":
        for n, v in load_file(f"{C}/AR_{a}.safetensors").items(): P[n].data.copy_(v)
    r = {k: sc([E[k]["text"][i] for i in ix]) for k in E}; r["SHOTS shuffled"] = sc([E["SHOTS"]["text"][ix[i]] for i in sh]); w = (r["NEXT"] > r["SHOTS"]).float()
    out[a] = {**{k: [float(v.mean()), float(v[band].mean())] for k, v in r.items()}, "next beats SHOTS": [float(w.mean()), float(w[band].mean())]}; print(a, json.dumps(out[a]), flush=True)
json.dump(out, open(f"{R}/.hf27/o12_cross.json", "w")); print("CROSS DONE")
