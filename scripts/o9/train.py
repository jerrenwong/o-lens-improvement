"""o9 reader fine-tune. train.py <NEXT|ASKED|SHUFFLED|QUOTED> <seed> [--steps N] [--overfit]
Start: released pre-RL reader (inverter/). Input: TRUE activation at the cut. Loss: cross-entropy on text + <|im_end|>.
Same activations, layers, order, steps, lr in every arm: only the text differs."""
import json, os, sys, time
import numpy as np
import torch
from safetensors.torch import save_file
from common import *  # noqa
arm, seed = sys.argv[1], int(sys.argv[2]); a = sys.argv
steps = int(a[a.index("--steps") + 1]) if "--steps" in a else 380
over = "--overfit" in a; MICRO, EFF, LR = 32, 128, 1e-4
d = {s: torch.load(f"{D}/data_{s}.pt") for s in ("train", "val")}
tr, va = d["train"], d["val"]
if arm == "NEXTLEN":
    for q in ("train", "val"):
        d[q][arm] = json.load(open(f"{D}/nextlen_{q}.json"))
lens = olens.load_lens(f"{SNAP}/inverter/model.safetensors"); lm, tok = lens.lm, lens.tok
END = tok.convert_tokens_to_ids("<|im_end|>"); PR = {L: reader_prompt(tok, L) for L in (40, 44, 48, 56)}
PL = len(PR[40]); assert all(len(p) == PL for p in PR.values())
names = [n for n, p in lens.named_parameters() if "lora_" in n]; params = [p for n, p in lens.named_parameters() if "lora_" in n]
for p in params:
    p.requires_grad_(True)

lm.base_model.model.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})  # memory only


def loss_of(S, idx, reduce=True):
    T = [(tok.encode(S[arm][i], add_special_tokens=False)[:32] + [END]) for i in idx]
    m = max(map(len, T)); x = torch.full((len(idx), PL + m), END); y = torch.full((len(idx), m), -100)
    for r, (i, t) in enumerate(zip(idx, T)):
        x[r, :PL] = torch.tensor(PR[int(S["layer"][i])]); x[r, PL:PL + len(t)] = torch.tensor(t); y[r, :len(t)] = torch.tensor(t)
    x, y = x.cuda(), y.cuda()
    lg = lm(inputs_embeds=inject(lm, x, S["vec"][idx]), use_cache=False, logits_to_keep=m + 1).logits[:, :-1].float()
    return torch.nn.functional.cross_entropy(lg.reshape(-1, lg.shape[-1]), y.reshape(-1), ignore_index=-100)


@torch.no_grad()
def val(n=512):
    lm.eval(); v = np.mean([loss_of(va, list(range(s, s + 32))).item() for s in range(0, n, 32)]); lm.train(); return float(v)


order = np.random.default_rng(seed).permutation(len(tr["id"]))
if over:
    order = np.tile(order[:200], 1000)
assert len(order) >= steps * EFF
opt = torch.optim.AdamW(params, lr=LR, weight_decay=0.0); dec = int(.8 * steps)
sch = torch.optim.lr_scheduler.LambdaLR(opt, lambda s: 1.0 if s < dec else max(0.0, (steps - s) / (steps - dec)))
log = dict(arm=arm, seed=seed, steps=steps, val=[[0, val()]], train=[]); print("val0", log["val"], flush=True); t0 = time.time(); run = 0
for st in range(steps):
    for k in range(EFF // MICRO):
        l = loss_of(tr, order[(st * EFF + k * MICRO):(st * EFF + (k + 1) * MICRO)].tolist())
        (l * MICRO / EFF).backward(); run += l.item() * MICRO / EFF
    opt.step(); sch.step(); opt.zero_grad(set_to_none=True)
    if (st + 1) % 10 == 0:
        log["train"].append([st + 1, run / 10])
        print(f"step {st + 1}/{steps} loss {run / 10:.4f} {time.time() - t0:.0f}s peak {torch.cuda.max_memory_allocated() / 2**30:.0f}G", flush=True); run = 0
    if (st + 1) % 190 == 0:
        log["val"].append([st + 1, val()]); print("val", log["val"][-1], flush=True)
if not over:
    os.makedirs(f"{D}/ckpt", exist_ok=True)
    save_file({n: p.detach().cpu().contiguous() for n, p in zip(names, params)}, f"{D}/ckpt/{arm}_s{seed}.safetensors")
    json.dump(log, open(f"{D}/ckpt/{arm}_s{seed}.json", "w"))
print("TRAIN DONE", arm, flush=True)
