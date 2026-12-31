"""o10 copy of o9's script (own checkpoints). o9 readouts. gen.py <name> <ckpt|inverter|rl600> [--released] : 16 samples per cell on the benchmark (layers 40/48/56, seeds 0-2) and
on the cut-test set (layer 48). Default decoding: temperature 1, <= 48 new tokens, template tokens banned, NO minimum length (all arms alike).
--released: the released read settings (128 tokens, minimum 24), benchmark seed 0 only; reproduction gate."""
import json, sys, time
import torch
from safetensors.torch import load_file
from common import *  # noqa
from o8_lib import read_many
name, ck = sys.argv[1], sys.argv[2]; rel = "--released" in sys.argv
torch.set_grad_enabled(False)
lens = olens.load_lens(f"{SNAP}/{dict(rl150='lens_rl_step150', rl600='lens_rl_step600', p3='p3_bullets_rl_step150').get(ck, 'inverter')}/model.safetensors")
if ck not in ("inverter", "rl150", "rl600", "p3"):
    sd = load_file(f"{R}/.hf27/o10/ckpt/{ck}.safetensors"); P = dict(lens.named_parameters()); assert set(sd) == {n for n in P if "lora_" in n}
    for n, v in sd.items():
        P[n].data.copy_(v)
olens.BAN_MIN_NEW = 24 if rel else 0
acts = torch.load(f"{R}/.hf27/o8/acts_bench.pt"); ks = sorted(json.load(open(f"{R}/.hf27/o8/base_bench.json"))["groups"])
MX, B = (128, 5) if rel else (48, 7); t0 = time.time()
with open(f"{R}/.hf27/o10/gen_{name}.jsonl", "w") as f:
    for seed in ((0,) if rel else (0, 1, 2)):
        for L in (40, 48, 56):
            for s in range(0, len(ks), B):
                b = ks[s:s + B]; torch.manual_seed(1000003 * seed + 1009 * L + s)
                for k, sp in zip(b, read_many(lens, torch.stack([acts[k][L].float() for k in b]), L, n=16, max_new=MX)):
                    f.write(json.dumps(dict(key=k, layer=L, seed=seed, spans=sp), ensure_ascii=False) + "\n")
            print("bench", seed, L, f"{time.time() - t0:.0f}s", flush=True)
if "--cuts" in sys.argv:
    C = torch.load(f"{D}/cuts.pt"); H = C["H"].float(); torch.manual_seed(7)
    with open(f"{D}/cut_{name}.jsonl", "w") as f:
        for c in (0, 1):
            for s in range(0, len(H), 7):
                for i, sp in zip(C["id"][s:s + 7], read_many(lens, H[s:s + 7, c], 48, n=16, max_new=MX)):
                    f.write(json.dumps(dict(id=i, cut=c, spans=sp), ensure_ascii=False) + "\n")
print("GEN DONE", name, time.time() - t0, flush=True)
