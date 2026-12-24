"""o8hb: scripts/o8/o8_twohop_base.py with the pair file, half and output dir as arguments, and layers 40/48/56 only.
usage: hb_base.py <pairs json> <A|B|all> <outdir>  -> base.json, acts.pt, cells.json (3 seeds)"""
import importlib.util, json, sys, os
PAIRS, HALF, OUT = sys.argv[1:4]
assert HALF in ("A", "B", "all")
import torch
R = "/workspace/o-lens-improvement"
sys.path.insert(0, f"{R}/scripts/ph1"); sys.path.insert(0, f"{R}/src")
from ph1_common import DEV, load_model, unit
torch.set_grad_enabled(False)
if os.environ.get("NOCUDNN"):  # cuDNN attention recompiles for every new shape (about 0.3 s per decode step)
    torch.backends.cuda.enable_cudnn_sdp(False)
M = "Qwen/Qwen3.6-27B"
TL = OL = [40, 48, 56]
pairs = [p for p in json.load(open(PAIRS)) if HALF in ("all", p["half"])]
os.makedirs(OUT, exist_ok=True)
model = load_model(M)
tok = model.tokenizer
enc = lambda s: tok(s, add_special_tokens=False).input_ids  # noqa: E731
fs = importlib.util.spec_from_file_location("w1_filters", f"{R}/auto/filters.py"); fm = importlib.util.module_from_spec(fs); fs.loader.exec_module(fm)
from olens.readout import Bench
from workspace_lens.utils import load_lens_file
FLT = fm.Filters(tok, model._lm_head.weight.shape[0], [Bench.load(f"{R}/artifacts/bench/qwen3.6-27b.pt")]).apply("f4")
gid = FLT.group_ids.to(DEV); G = int(gid.max()) + 1
excl = torch.zeros(model._lm_head.weight.shape[0], dtype=torch.bool, device=DEV); excl[FLT.excluded_ids.to(DEV)] = True
JPP = {int(l): v.to(DEV).float() for l, v in load_lens_file(f"{R}/artifacts/baselines/jpp27b_released.pt", hf_model_name=M).jacobians_L_dict_FN.items()}
m = torch.load(f"{R}/.hf27/w27/maps/a1.pt", map_location="cpu")
mp = {int(l): (v["mx"].to(DEV).float(), v["W"].to(DEV).float() * v["scale"], v["my"].to(DEV).float()) for l, v in m.items() if l != "_meta"}
Af = lambda h, l: unit((h - mp[l][0]) @ mp[l][1] + mp[l][2])  # noqa: E731
arms = {"jpp": lambda h, l: unit(h @ JPP[l].T), "A": Af, "jpp+A": lambda h, l: unit(h @ JPP[l].T) + Af(h, l)}
acts, res = {}, {"pairs": [p["id"] for p in pairs], "ranks": {}, "top10": {}, "next1": {}, "next5": {}, "groups": {}}
for p in pairs:
    for s in "AB":
        res["groups"][f"{p['id']}|{s}"] = sorted({int(gid[t]) for t in p[s]["scorable_ids"]})
for p in pairs:
    for s in "AB":
        pr = p["prompts"][f"twohop{s}"]; ids = enc(pr); d = enc(p["prompts"][f"desc{s}"])
        assert ids[:len(d)] == d, (p["id"], s)
        pos = {"last": len(ids) - 1, "desc": len(d) - 1}
        rec = {}
        hk = [model.layers[l].register_forward_hook(lambda mod, inp, oo, l=l: rec.__setitem__(l, (oo if torch.is_tensor(oo) else oo[0])[0].float()))
              for l in OL]
        try:
            lg = model._hf_model(input_ids=torch.tensor([ids], device=DEV), use_cache=False).logits[0].float()
        finally:
            for h in hk:
                h.remove()
        for pn, q in pos.items():
            key = f"{p['id']}|twohop{s}|{pn}"
            acts[key] = {l: rec[l][q].half().cpu() for l in OL}
            l_ = lg[q].masked_fill(excl, float("-inf"))
            res["next1"][key] = int(gid[l_.argmax()]); res["next5"][key] = gid[l_.topk(5).indices].tolist()
            for a, f in arms.items():
                for l in TL:
                    v = model.unembed(f(rec[l][q][None], l)).float()[0].masked_fill(excl, float("-inf"))
                    gm = torch.full((G,), float("-inf"), device=DEV).scatter_reduce(0, gid, v, "amax", include_self=True)
                    for t in "AB":
                        tg = torch.tensor(res["groups"][f"{p['id']}|{t}"], device=DEV)
                        res["ranks"][f"{a}|{key}|{t}|{l}"] = int(((gm[None] > gm[tg][:, None]).sum(1) + 1).min())
                    tg10 = gm.topk(10).indices
                    res["top10"][f"{a}|{key}|{l}"] = [tok.decode([int(v.masked_fill(gid != g, float("-inf")).argmax())]) for g in tg10]
    print(p["id"], "done", flush=True)
torch.save(acts, f"{OUT}/acts.pt")
json.dump(res, open(f"{OUT}/base.json", "w"), ensure_ascii=False)
json.dump({"keys": sorted(acts), "layers": OL, "seeds": [0, 1, 2], "acts": f"{OUT}/acts.pt"}, open(f"{OUT}/cells.json", "w"))
print("TWOHOP BASE DONE", len(acts), flush=True)
