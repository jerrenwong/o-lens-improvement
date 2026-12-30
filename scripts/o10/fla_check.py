"""Same activations and generations with and without the fast kernels? Also speed. usage: fla_check.py <out.pt>; run twice (NOFLA=1 hides fla)."""
import os, sys, time, json
if os.environ.get("NOFLA"):
    import importlib.util as u; f0 = u.find_spec; u.find_spec = lambda n, *a: None if n.split(".")[0] == "fla" else f0(n, *a)
sys.path.insert(0, "/workspace/o-lens-improvement/scripts/o8")
import torch
from o8_lib import olens, SNAP
from transformers.models.qwen3_5 import modeling_qwen3_5 as M
print("fast kernels:", M.chunk_gated_delta_rule is not None if hasattr(M, "chunk_gated_delta_rule") else None)
lens = olens.load_lens(f"{SNAP}/inverter/model.safetensors"); tok = lens.tok
P = json.load(open("/workspace/o-lens-improvement/runs/x1/pool_100k.json"))[:32]; H = []
with torch.no_grad():
    for p in P[:12]:
        H.append(torch.stack([olens.residual(lens, p["prefix"], L).cpu() for L in (20, 48)]))
torch.save(torch.stack(H), sys.argv[1]); print("saved", flush=True)
if os.environ.get("NOFLA"):
    sys.exit()
B = 2 if os.environ.get("NOFLA") else 8; x = torch.randint(1000, 50000, (B, 96), device="cuda")
for n, p in lens.named_parameters():
    if "lora_" in n: p.requires_grad_(True)
for i in range(6):
    if i == 2: torch.cuda.synchronize(); t = time.time()
    lens.lm(input_ids=x, use_cache=False, logits_to_keep=8).logits.float().logsumexp(-1).mean().backward()
torch.cuda.synchronize(); print("train ex/s", 4 * B / (time.time() - t), "peak", torch.cuda.max_memory_allocated() / 2**30)
