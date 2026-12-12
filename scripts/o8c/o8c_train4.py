"""o8c fine-tune of the released AR (adapter + head) on one arm's pairs (runs/o8/SPEC3.md). Pod, one GPU.
usage: python o8c_train.py <arm> <seed> <data_dir> <out_dir> [--steps N] [--micro M] [--smoke]
Data: <data_dir>/arm_<arm>_{train,val}.pt = {"text": [...], "layer": LongTensor, "vec": fp16 [N, 5120]} (o8c_build.py).
Recipe (released ar/export.json + README): loss 2(1 - cos(AR(tag + " " + text[:32 tok]), h)), AdamW lr 1e-4 (betas 0.9/0.999,
weight decay 0), constant for 80% of the steps then linear decay to 0; effective batch 128 (= micro x accumulation);
gradient checkpointing on the decoder (memory only); one pass over a seed-shuffled order of the first steps*128 training pairs. Seed only sets the data order.
Logs train loss every 10 steps and the own-arm validation cosine (first 1,000 val pairs) every 100 steps and at the end
(all 2,000). Saves the trainable tensors (lora + head; released key names) to <out_dir>/<arm>_s<seed>.safetensors."""
import json, sys, time
import torch
from safetensors.torch import save_file

R = "/workspace/o-lens-improvement"
sys.path.insert(0, f"{R}/scripts/o8")
from o8_lib import olens, SNAP  # noqa: E402

EFF = 128


def batch_inputs(ar, texts, layers, dev):
    seqs = []
    for t, L in zip(texts, layers):
        tag = ar.tok.encode(olens.TAG.format(n=int(L)), add_special_tokens=False)
        seqs.append(tag + ar.tok.encode(" " + t.strip(), add_special_tokens=False)[:32])
    pad = ar.tok.pad_token_id if ar.tok.pad_token_id is not None else 0
    Lm = max(len(q) for q in seqs)
    x = torch.full((len(seqs), Lm), pad, dtype=torch.long)
    for i, q in enumerate(seqs):
        x[i, :len(q)] = torch.tensor(q)
    return x.to(dev), torch.tensor([len(q) - 1 for q in seqs], device=dev)


def predict(ar, texts, layers):
    dev = next(ar.parameters()).device
    x, last = batch_inputs(ar, texts, layers, dev)
    hid = ar.backbone(input_ids=x).last_hidden_state
    return ar.head(hid[torch.arange(len(texts), device=dev), last].float())


@torch.no_grad()
def val_cos(ar, d, n=None, bs=64):
    n = min(n or len(d["text"]), len(d["text"])); out = []
    for s in range(0, n, bs):
        p = predict(ar, d["text"][s:s + bs], d["layer"][s:s + bs].tolist())
        out.append(torch.nn.functional.cosine_similarity(p, d["vec"][s:s + bs].float().to(p.device), dim=-1).cpu())
    return torch.cat(out)


def main():
    arm, seed, ddir, odir = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
    a = sys.argv
    steps = int(a[a.index("--steps") + 1]) if "--steps" in a else 760
    micro = int(a[a.index("--micro") + 1]) if "--micro" in a else 32
    acc = EFF // micro
    tr = torch.load(f"{ddir}/arm_{arm}_train.pt"); va = torch.load(f"{ddir}/arm_{arm}_val.pt")
    # arms with fewer than steps*128 pairs (READPOS, WORDS: ~96.6k) wrap into a second shuffled pass for the last few batches
    assert len(tr["text"]) >= 0.95 * steps * EFF, (len(tr["text"]), steps * EFF)
    ar = olens.load_ar(f"{SNAP}/ar/model.safetensors", device="cuda")
    dec = ar.backbone.base_model.model  # the decoder under the peft wrapper
    dec.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})
    params = [p for n, p in ar.named_parameters() if "lora_" in n or n.startswith("head.")]
    for p in params:
        p.requires_grad_(True)
    names = [n for n, p in ar.named_parameters() if "lora_" in n or n.startswith("head.")]
    print("trainable", len(params), sum(p.numel() for p in params), flush=True)
    opt = torch.optim.AdamW(params, lr=1e-4, betas=(0.9, 0.999), weight_decay=0.0)
    dec0 = int(0.8 * steps)
    sched = torch.optim.lr_scheduler.LambdaLR(opt, lambda s: 1.0 if s < dec0 else max(0.0, (steps - s) / (steps - dec0)))
    g = torch.Generator().manual_seed(seed)
    order = torch.randperm(len(tr["text"]), generator=g)
    if len(order) < steps * EFF:
        order = torch.cat([order, torch.randperm(len(tr["text"]), generator=g)])
    order = order[:steps * EFF]
    log = dict(arm=arm, seed=seed, steps=steps, eff=EFF, micro=micro, train=[], val=[])
    v0 = val_cos(ar, va, 1000).mean().item(); log["val"].append([0, v0]); print("val0", v0, flush=True)
    ar.train(); t0 = time.time(); run = 0.0
    for st in range(steps):
        for k in range(acc):
            idx = order[(st * acc + k) * micro:(st * acc + k + 1) * micro]
            p = predict(ar, [tr["text"][i] for i in idx.tolist()], tr["layer"][idx].tolist())
            y = tr["vec"][idx].float().to(p.device)
            loss = (2 * (1 - torch.nn.functional.cosine_similarity(p, y, dim=-1))).mean()
            (loss / acc).backward(); run += loss.item() / acc
        torch.nn.utils.clip_grad_norm_(params, 1e9)  # no clipping (not in the released overrides); finite check only
        opt.step(); sched.step(); opt.zero_grad(set_to_none=True)
        if (st + 1) % 10 == 0:
            log["train"].append([st + 1, run / 10]); print(f"step {st + 1} loss {run / 10:.4f} {time.time() - t0:.0f}s "
                                                         f"peak {torch.cuda.max_memory_allocated() / 2**30:.1f}G", flush=True); run = 0.0
        if (st + 1) % 100 == 0 and st + 1 < steps:
            ar.eval(); v = val_cos(ar, va, 1000).mean().item(); ar.train(); log["val"].append([st + 1, v]); print("val", st + 1, v, flush=True)
        if "--smoke" in a and st + 1 >= 3:
            break
    ar.eval(); vc = val_cos(ar, va); log["val_final"] = vc.mean().item(); log["peak_gb"] = torch.cuda.max_memory_allocated() / 2**30
    log["time_s"] = time.time() - t0
    print("val final", log["val_final"], "peak", log["peak_gb"], flush=True)
    sd = {n: p.detach().cpu().contiguous() for n, p in zip(names, params)}
    tag = f"{arm}_s{seed}" + ("_smoke" if "--smoke" in a else "")
    save_file(sd, f"{odir}/{tag}.safetensors")
    json.dump(log, open(f"{odir}/{tag}.json", "w"))
    print("TRAIN DONE", tag, flush=True)


if __name__ == "__main__":
    main()
