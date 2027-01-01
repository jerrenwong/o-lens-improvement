"""Stage 1. ar.py <arm> [--steps N]: fine-tune the released AR on (asked/next text, layer) -> true residual. Then writes the layer mean shares and
the AR-predicted vectors for the inverter split. Loss 2(1-cos), AdamW 1e-4, batch 512, last 20% linear decay."""
import json, os, sys, time
import torch
from safetensors.torch import save_file
from common import *  # noqa
from data import load, S
arm = sys.argv[1]; a = sys.argv; SCR = arm.endswith("_SCR"); EFF, MIC = 512, 128; torch.manual_seed(0)
tr, ev = load("ar", arm, nlay=12 if SCR else 2), load("eval", arm); N = len(tr["text"]); steps = int(a[a.index("--steps") + 1]) if "--steps" in a else N // EFF
ar = olens.load_ar(f"{SNAP}/ar/model.safetensors"); tok = ar.tok; tags = [tok.encode(olens.TAG.format(n=L), add_special_tokens=False) for L in range(64)]
ar.backbone.base_model.model.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})
ps = [(n, p) for n, p in ar.named_parameters() if "lora_" in n or n.startswith("head.")]
for _, p in ps: p.requires_grad_(True)
if SCR:   # from scratch: fresh LoRA (A random, B zero) and a fresh head on the frozen base; nothing of the released AR is left
    for n, p in ps:
        if "lora_A" in n: torch.nn.init.kaiming_uniform_(p.data, a=5 ** .5)
        elif "lora_B" in n: p.data.zero_()
    assert sum("lora_A" in n for n, _ in ps) == 496 and sum(n.startswith("head.") for n, _ in ps) == 2
    ar.head[1].reset_parameters()
def pred(texts, layers):
    q = [tags[int(L)] + tok.encode(" " + t.strip(), add_special_tokens=False)[:32] for t, L in zip(texts, layers)]
    x = torch.zeros(len(q), max(map(len, q)), dtype=torch.long)
    for i, s in enumerate(q): x[i, :len(s)] = torch.tensor(s)
    h = ar.backbone(input_ids=x.cuda()).last_hidden_state
    return ar.head(h[torch.arange(len(q)), torch.tensor([len(s) - 1 for s in q])].float())
cosf = torch.nn.functional.cosine_similarity
@torch.no_grad()
def val(d, n=2048):
    n = min(n, len(d["text"])); ar.eval(); g = torch.randperm(len(d["text"]), generator=torch.Generator().manual_seed(1))[:n]; c = []
    for s in range(0, n, 256):
        i = g[s:s + 256]; c.append(cosf(pred([d["text"][k] for k in i], d["layer"][i]), d["vec"][i].float().cuda(), dim=-1).cpu())
    ar.train(); return float(torch.cat(c).mean())
order = torch.randperm(N, generator=torch.Generator().manual_seed(0)); opt = torch.optim.AdamW([p for _, p in ps], lr=1e-4, weight_decay=0.); dec = int(.8 * steps)
sch = torch.optim.lr_scheduler.LambdaLR(opt, lambda s: 1. if s < dec else max(0., (steps - s) / (steps - dec)))
log = dict(arm=arm, steps=steps, pairs=N, val=[[0, val(ev)]], train=[]); print("val0", log["val"], N, steps, flush=True); t0 = time.time(); run = 0.
for st in range(steps):
    for k in range(EFF // MIC):
        i = order[st * EFF + k * MIC: st * EFF + (k + 1) * MIC]
        l = 2 * (1 - cosf(pred([tr["text"][j] for j in i], tr["layer"][i]), tr["vec"][i].float().cuda(), dim=-1)).mean(); (l * MIC / EFF).backward(); run += l.item() * MIC / EFF
    opt.step(); sch.step(); opt.zero_grad(set_to_none=True)
    if (st + 1) % 10 == 0: log["train"].append([st + 1, run / 10]); print(f"step {st + 1}/{steps} loss {run / 10:.4f} {time.time() - t0:.0f}s {torch.cuda.max_memory_allocated() / 2**30:.0f}G", flush=True); run = 0.
    if SCR and (st + 1) % 500 == 0: save_file({n: p.detach().cpu().contiguous() for n, p in ps}, f"{S}/AR_{arm}_part.safetensors")
    if (st + 1) % 200 == 0: log["val"].append([st + 1, val(ev)]); print("val", log["val"][-1], flush=True)
log["val"].append([steps, val(ev, 8192)]); print("valF", log["val"][-1], flush=True)
if "--steps" in a: sys.exit()
os.makedirs(f"{R}/.hf27/o10/ckpt", exist_ok=True); save_file({n: p.detach().cpu().contiguous() for n, p in ps}, f"{R}/.hf27/o10/ckpt/AR_{arm}.safetensors"); json.dump(log, open(f"{R}/.hf27/o10/ckpt/AR_{arm}.json", "w"))
ar.eval(); iv = load("inv", arm, vec=False); P = torch.zeros(len(iv["text"]), 5120, dtype=torch.float16)
key = sorted(range(len(iv["text"])), key=lambda i: len(iv["text"][i]))
with torch.no_grad():
    for s in range(0, len(key), 512):
        i = key[s:s + 512]; P[i] = torch.nn.functional.normalize(pred([iv["text"][k] for k in i], iv["layer"][i]), dim=-1).mul(100).half().cpu()
torch.save(dict(text=iv["text"], layer=iv["layer"], vec=P), f"{S}/inv_{arm}.pt"); print("AR DONE", arm, len(key), time.time() - t0, flush=True)
