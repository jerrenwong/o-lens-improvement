"""Stage 2. reader.py <arm> [--steps N --batch M]: a NEW LoRA on the base, AR-predicted vector -> its text. Cross-entropy, AdamW 3e-4, batch 1024, last 20% decay."""
import json, os, sys, time
import torch
from safetensors.torch import save_file
from common import *  # noqa
from transformers import AutoTokenizer
from data import load, S
arm = sys.argv[1]; a = sys.argv; EFF, MIC = 1024, int(a[a.index("--batch") + 1]) if "--batch" in a else 64; torch.manual_seed(0)
tr = torch.load(f"{S}/inv_{arm}.pt"); N = len(tr["text"]) - 2048; steps = int(a[a.index("--steps") + 1]) if "--steps" in a else N // EFF; ev = load("eval", "NEXT" if arm == "SMOKE" else arm, limit=128)
lens = olens.Lens(olens._peft(olens._base("cuda")), AutoTokenizer.from_pretrained(olens.MODEL, revision=olens.REVISION)).cuda(); lm, tok = lens.lm, lens.tok
END = tok.convert_tokens_to_ids("<|im_end|>"); PR = [reader_prompt(tok, L) for L in range(64)]
lm.base_model.model.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False}); lm.train()
ps = [(n, p) for n, p in lens.named_parameters() if "lora_" in n]; assert len(ps) == 992
for _, p in ps: p.requires_grad_(True)
def ce(d, idx):
    T = [PR[int(d["layer"][i])] + tok.encode(d["text"][i], add_special_tokens=False)[:32] + [END] for i in idx]; P0 = [len(PR[int(d["layer"][i])]) for i in idx]
    m = max(map(len, T)); x = torch.full((len(T), m), END); y = torch.full((len(T), m), -100)
    for r, (t, q) in enumerate(zip(T, P0)): x[r, :len(t)] = torch.tensor(t); y[r, q:len(t)] = torch.tensor(t[q:])
    keep = m - min(P0) + 1; x = x.cuda(); lg = lm(inputs_embeds=inject(lm, x, d["vec"][idx]), use_cache=False, logits_to_keep=keep).logits[:, :-1].float()
    y = y[:, -(keep - 1):].cuda(); return torch.nn.functional.cross_entropy(lg.reshape(-1, lg.shape[-1]), y.reshape(-1), ignore_index=-100, reduction="sum"), int((y >= 0).sum())
@torch.no_grad()
def val(d, idx):
    lm.eval(); q = [ce(d, idx[s:s + 64]) for s in range(0, len(idx), 64)]; lm.train(); return float(sum(x[0] for x in q)) / sum(x[1] for x in q)
g = torch.Generator().manual_seed(0); allp = torch.arange(len(tr["text"])); held = allp[N:].tolist(); order = torch.randperm(N, generator=g).tolist()  # held-out tail; the file is grouped by conversation
V = lambda: [val(tr, held[:512]), val(ev, list(range(512)))]  # noqa: E731  [AR-predicted vectors, TRUE vectors]
opt = torch.optim.AdamW([p for _, p in ps], lr=3e-4, weight_decay=0.); dec = int(.8 * steps)
sch = torch.optim.lr_scheduler.LambdaLR(opt, lambda s: 1. if s < dec else max(0., (steps - s) / (steps - dec)))
log = dict(arm=arm, steps=steps, n=N, val=[[0, V()]], train=[]); print("val0", log["val"], N, steps, flush=True); t0 = time.time(); run = 0.
for st in range(steps):
    b = sorted(order[st * EFF:(st + 1) * EFF], key=lambda i: len(tr["text"][i])); parts = [b[s:s + MIC] for s in range(0, len(b), MIC)]
    tot = sum(min(32, len(tok.encode(tr["text"][i], add_special_tokens=False))) + 1 for i in b)
    for q in parts:
        l, _ = ce(tr, q); (l / tot).backward(); run += l.item() / tot
    opt.step(); sch.step(); opt.zero_grad(set_to_none=True)
    if (st + 1) % 5 == 0: log["train"].append([st + 1, run / 5]); print(f"step {st + 1}/{steps} loss {run / 5:.4f} {time.time() - t0:.0f}s {torch.cuda.max_memory_allocated() / 2**30:.0f}G", flush=True); run = 0.
    if (st + 1) % 100 == 0 or st + 1 == steps: log["val"].append([st + 1, V()]); print("val", log["val"][-1], flush=True)
if "--steps" in a and "--save" not in a: sys.exit()
C = f"{R}/.hf27/o10/ckpt"; save_file({n: p.detach().cpu().contiguous() for n, p in ps}, f"{C}/INV_{arm}.safetensors"); json.dump(log, open(f"{C}/INV_{arm}.json", "w")); print("READER DONE", arm, time.time() - t0, flush=True)
