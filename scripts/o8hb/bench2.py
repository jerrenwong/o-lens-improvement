"""o8hb: does FUSE (/workspace on sys.path / as cwd) slow generation? times one greedy generate before and after removing it"""
import json, os, sys, time
import torch, cProfile, pstats
from transformers import AutoModelForCausalLM, AutoTokenizer
torch.set_grad_enabled(False)
R = "/workspace/o-lens-improvement"
for p in ("src", "scripts/st1", "scripts/perf1", "scripts/q2", "scripts/d2"):
    sys.path.append(f"{R}/{p}")
tok = AutoTokenizer.from_pretrained("Qwen/Qwen3.6-27B")
hf = AutoModelForCausalLM.from_pretrained("Qwen/Qwen3.6-27B", dtype=torch.bfloat16, attn_implementation="sdpa").cuda().eval()
ids = tok("The author of the novel Jurassic Park was born in the city of Chicago. The director of the film").input_ids
def go(n, new=12):
    t = time.time(); x = torch.tensor([ids] * n, device="cuda")
    hf.generate(input_ids=x, attention_mask=torch.ones_like(x), max_new_tokens=new, min_new_tokens=new, do_sample=False, pad_token_id=0); return time.time() - t
sys.path[:] = [p for p in sys.path if p and not p.startswith("/workspace")]; os.chdir("/root")
def prof(*a):
    pr = cProfile.Profile(); pr.enable(); t = go(*a); pr.disable(); print("PROFILED", a, round(t, 1), flush=True); pstats.Stats(pr).sort_stats("tottime").print_stats(9)
print("8x12", go(8), flush=True)
prof(8, 128)
print("8x128", go(8, 128), "16x12", go(16), "16x128", go(16, 128), flush=True)
ids = ids + ids[:9]
prof(16, 12); print("again", go(16, 12))
