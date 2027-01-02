"""Stage 3. rl.py <arm|released> [--steps 150]: GRPO on TRUE residuals, 8 activations x 64 samples (<=128 tokens, T=1), lr 5e-5, KL .005 (k3) to the arm's
inverter, reward (c^2-m)/(1-m) with the arm's own frozen AR reading the whole readout, m = squared norm of the layer's mean unit vector.
One 27B copy, three LoRA adapters: default (policy), ref (inverter), ar."""
import json, os, sys, time
import torch
from safetensors.torch import load_file, save_file
from common import *  # noqa
from transformers import AutoTokenizer
from data import load, S
arm = sys.argv[1]; a = sys.argv; steps = int(a[a.index("--steps") + 1]) if "--steps" in a else 150; C = f"{R}/.hf27/o10/ckpt"; A, G, MIC, MX = 8, 64, 32, 128
KL = float(a[a.index("--kl") + 1]) if "--kl" in a else .005; out = arm + (f"_kl{KL}" if "--kl" in a else ""); SEED = int(a[a.index("--seed") + 1]) if "--seed" in a else 0; out += f"_s{SEED}" if SEED else ""; rel = arm == "released"; inv = f"{SNAP}/inverter/model.safetensors" if rel else f"{C}/INV_{arm}.safetensors"; arp = f"{SNAP}/ar/model.safetensors" if rel else f"{C}/AR_{arm}.safetensors"
lm = olens._peft(olens._base("cuda")); tok = AutoTokenizer.from_pretrained(olens.MODEL, revision=olens.REVISION); lm.add_adapter("ref", olens._lora()); lm.add_adapter("ar", olens._lora())
P = dict(lm.named_parameters()); si, sa = load_file(inv), load_file(arp); cnt = 0
for n, p in P.items():
    if "lora_" not in n: continue
    base, ad = n.rsplit(".", 2)[0], n.rsplit(".", 2)[1]; k = f"{base}.default.weight"
    v = sa[k.replace("base_model.model.model.", "backbone.base_model.model.")] if ad == "ar" else si["lm." + k]
    p.data = v.to(p.device).float(); cnt += 1
assert cnt == 3 * 992, cnt
head = torch.nn.Sequential(torch.nn.LayerNorm(5120, elementwise_affine=False), torch.nn.Linear(5120, 5120)).cuda().float(); head[1].weight.data = sa["head.1.weight"].cuda().float(); head[1].bias.data = sa["head.1.bias"].cuda().float()
core = lm.base_model.model; core.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False}); cap = {}
dec_ = core.model; nm = [m for m in dec_.modules() if hasattr(m, "norm") and hasattr(m, "layers")][0].norm; nm.register_forward_pre_hook(lambda m, i: cap.__setitem__("h", i[0]))
END, EOT = tok.convert_tokens_to_ids("<|im_end|>"), tok.convert_tokens_to_ids("<|endoftext|>"); PR = [reader_prompt(tok, L) for L in range(64)]; tags = [tok.encode(olens.TAG.format(n=L), add_special_tokens=False) for L in range(64)]
def use(ad):
    lm.set_adapter(ad)
    for n, p in P.items():
        if "lora_" in n: p.requires_grad_(ad == "default" and ".default." in n)
@torch.no_grad()
def reward(texts, layers, H):
    use("ar"); core.eval(); outc = []
    for s in range(0, len(texts), 128):
        q = [tags[L] + tok.encode(" " + t.strip(), add_special_tokens=False)[:MX] for t, L in zip(texts[s:s + 128], layers[s:s + 128])]; x = torch.full((len(q), max(map(len, q))), 0)
        for i, z in enumerate(q): x[i, :len(z)] = torch.tensor(z)
        dec_(input_ids=x.cuda(), use_cache=False); h = cap["h"][torch.arange(len(q)), torch.tensor([len(z) - 1 for z in q])]
        c = torch.nn.functional.cosine_similarity(head(h.float()), H[s:s + 128].float().cuda(), dim=-1); outc.append(c.cpu())
    c = torch.cat(outc).clamp_min(0); m = MU[torch.tensor(layers)]; return (c ** 2 - m) / (1 - m)
@torch.no_grad()
def sample(layers, H, n):
    """no padding anywhere: rows are grouped by prompt length (layers 0-9 have a one-token shorter prompt)"""
    use("default"); core.eval(); lay = [L for L in layers for _ in range(n)]; hh = H.repeat_interleave(n, 0); out = [None] * len(lay)
    for pl in sorted({len(PR[L]) for L in lay}):
        ix = [i for i, L in enumerate(lay) if len(PR[L]) == pl]
        for s in range(0, len(ix), 128):
            b = ix[s:s + 128]; x = torch.tensor([PR[lay[i]] for i in b]).cuda()
            o = lm.generate(inputs_embeds=inject(lm, x, hh[b]), attention_mask=torch.ones_like(x), max_new_tokens=MX, do_sample=True, temperature=1., top_p=1., top_k=0, use_cache=True, eos_token_id=[END, EOT], pad_token_id=EOT)
            for i, r in zip(b, o.tolist()): out[i] = r[:next((j + 1 for j, t in enumerate(r) if t in (END, EOT)), len(r))]
    return out
def logp(ids, layers, H):
    q = [PR[L] + t for L, t in zip(layers, ids)]; m = max(map(len, q)); x = torch.full((len(q), m), END); p0 = min(len(PR[L]) for L in layers); y = torch.full((len(q), m), -100)
    for i, (z, L) in enumerate(zip(q, layers)): x[i, :len(z)] = torch.tensor(z); y[i, len(PR[L]):len(z)] = torch.tensor(z[len(PR[L]):])
    y = y[:, p0:].cuda(); x = x.cuda(); lg = lm(inputs_embeds=inject(lm, x, H), use_cache=False, logits_to_keep=m - p0 + 1).logits[:, :-1].float(); k = y >= 0
    return -torch.nn.functional.cross_entropy(lg.transpose(1, 2), y.clamp_min(0), reduction="none") * k, k
d = load("ar", "NEXT", vec=True, limit=8000); u = torch.nn.functional.normalize(d["vec"].float(), dim=-1); MU = torch.stack([(u[d["layer"] == L].mean(0) ** 2).sum() for L in range(64)]); del d, u; print("mean share", MU[[0, 20, 40, 48, 60]].tolist(), flush=True)
rl, ev = load("rl", "NEXT"), load("eval", "NEXT", nlay=1); ei = torch.randperm(len(ev["layer"]), generator=torch.Generator().manual_seed(2))[:128]
def heldout():
    L = ev["layer"][ei].tolist(); H = ev["vec"][ei]; t = [tok.decode(i, skip_special_tokens=True) for i in sample(L, H, 1)]; return float(reward(t, L, H).mean()), t[:6]
g = torch.Generator().manual_seed(SEED); by = {L: [i for i in range(len(rl["layer"])) if rl["layer"][i] == L] for L in range(64)}
sched = []
while len(sched) < steps * A: sched += torch.randperm(64, generator=g).tolist()
ps = [(n, p) for n, p in P.items() if ".default." in n and "lora_" in n]; opt = torch.optim.AdamW([p for _, p in ps], lr=5e-5, weight_decay=0.); torch.manual_seed(SEED)
def save(tag): save_file({"lm." + n: p.detach().cpu().contiguous() for n, p in ps}, f"{C}/{tag}_{out}.safetensors"); json.dump(log, open(f"{C}/RL_{out}.json", "w"))
log = dict(arm=arm, held=[[0, *heldout()]], train=[]); print("held", log["held"][-1], flush=True); t0 = time.time()
for st in range(steps):
    L8 = sched[st * A:(st + 1) * A]; ix = [by[L][(st * A + j) // 64 % len(by[L])] for j, L in enumerate(L8)]; H8 = rl["vec"][ix]; ids = sample(L8, H8, G); t1 = time.time()
    lay = [L for L in L8 for _ in range(G)]; HH = H8.repeat_interleave(G, 0); txt = [tok.decode(i, skip_special_tokens=True) for i in ids]; rw = reward(txt, lay, HH); t2 = time.time()
    q = rw.view(A, G); adv = ((q - q.mean(1, keepdim=True)) / (q.std(1, keepdim=True) + 1e-6)).flatten(); o = sorted(range(len(ids)), key=lambda i: len(ids[i])); ntok = sum(map(len, ids)); kl = 0.
    parts = []
    for i in o:   # sorted by length: at most 1,200 output tokens and 48 rows per micro-batch (memory only)
        if not parts or len(parts[-1]) >= 48 or (len(parts[-1]) + 1) * len(ids[i]) > 1200: parts.append([])
        parts[-1].append(i)
    for b in parts:
        args = ([ids[i] for i in b], [lay[i] for i in b], HH[b])
        with torch.no_grad(): use("ref"); core.eval(); lr_, _ = logp(*args)
        use("default"); core.train(); lp, k = logp(*args); r = (lr_ - lp).clamp(-20, 5) ; k3 = (r.exp() - 1 - r) * k
        loss = (-(adv[b].cuda()[:, None] * lp).sum() + KL * k3.sum()) / ntok; loss.backward(); kl += float(k3.sum().detach()) / ntok
    gn = float(torch.nn.utils.clip_grad_norm_([p for _, p in ps], 1.)); opt.step(); opt.zero_grad(set_to_none=True)
    log["train"].append([st + 1, float(rw.mean()), kl, ntok / len(ids), gn]); print(f"step {st + 1} reward {rw.mean():.4f} kl/tok {kl:.4f} len {ntok / len(ids):.1f} gn {gn:.2f} | gen {t1 - t0:.0f} rw {t2 - t0:.0f} tot {time.time() - t0:.0f}s {torch.cuda.max_memory_allocated() / 2**30:.0f}G", flush=True)
    if (st + 1) % 25 == 0: log["held"].append([st + 1, *heldout()]); print("held", log["held"][-1], flush=True)
    if (st + 1) in (75, 150, 300, 600) and "--smoke" not in a: save(f"RL{st + 1}")
print("RL DONE", arm, time.time() - t0, flush=True)
