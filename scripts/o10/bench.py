"""Training throughput by sequence length, batch and checkpointing."""
import time, torch
from common import *  # noqa
from transformers.models.qwen3_5 import modeling_qwen3_5 as M
print("FAST PATH", M.is_fast_path_available, flush=True)
lm = olens._peft(olens._base("cuda"))
for n, p in lm.named_parameters(): p.requires_grad_("lora_" in n)
for T, B, ck in ((24, 128, 1), (24, 48, 0), (24, 24, 0), (84, 64, 1), (84, 128, 1), (84, 12, 0)):
    try:
        c = lm.base_model.model
        c.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False}) if ck else c.gradient_checkpointing_disable()
        lm.train(); torch.cuda.empty_cache(); torch.cuda.reset_peak_memory_stats(); x = torch.randint(1000, 50000, (B, T)).cuda()
        for i in range(4):
            if i == 1: torch.cuda.synchronize(); t = time.time()
            lm(input_ids=x, use_cache=False, logits_to_keep=min(T, 30)).logits.float().logsumexp(-1).mean().backward()
        torch.cuda.synchronize(); print("BENCH", dict(T=T, B=B, ck=ck), f"{3 * B / (time.time() - t):.0f} ex/s", f"{torch.cuda.max_memory_allocated() / 2**30:.0f}G", flush=True)
    except torch.OutOfMemoryError: print("BENCH", T, B, ck, "OOM", flush=True)
    lm.zero_grad(set_to_none=True)
