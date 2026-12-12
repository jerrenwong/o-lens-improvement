"""o8 POST HOC control: text-only reader. The plain 27B base model (no adapter, no activation) continues the prompt TEXT cut
at the read position (raw text, no chat template; same format prefix as stored): 16 samples x up to 128 new tokens,
temperature 1, top-p 1, top-k off, template tokens banned + min 24 new tokens (as the O-lens read), seeds 0,1,2.
usage: o8_textonly.py twohop|bench <out jsonl>   (resumable)"""
import json, os, sys
import torch
R = "/workspace/o-lens-improvement"
from transformers import AutoModelForCausalLM, AutoTokenizer
torch.set_grad_enabled(False)
mode, outp = sys.argv[1], sys.argv[2]
tok = AutoTokenizer.from_pretrained("Qwen/Qwen3.6-27B")
enc = lambda s: tok(s, add_special_tokens=False).input_ids  # noqa: E731
jobs = []
if mode == "twohop":
    pairs = [p for p in json.load(open(f"{R}/probes/twohop_pairs_v1_27b.json")) if p["half"] == "A"]  # half B never read
    for p in pairs:
        for s in "AB":
            ids = enc(p["prompts"][f"twohop{s}"]); d = enc(p["prompts"][f"desc{s}"]); assert ids[:len(d)] == d
            jobs.append((f"{p['id']}|twohop{s}|last", ids)); jobs.append((f"{p['id']}|twohop{s}|desc", ids[:len(d)]))
else:
    B = json.load(open(f"{R}/.hf27/o8/base_bench.json"))["items"]
    for k, v in sorted(B.items()):
        ids = tok(v["prompt"], truncation=True, max_length=512).input_ids
        jobs.append((k, ids[:v["readout_pos"] + 1]))
done = set()
if os.path.exists(outp):
    for line in open(outp):
        try:
            r = json.loads(line); done.add((r["key"], r["seed"]))
        except Exception:
            pass
hf = AutoModelForCausalLM.from_pretrained("Qwen/Qwen3.6-27B", dtype=torch.bfloat16, attn_implementation="sdpa").cuda().eval()
ban = [tok.convert_tokens_to_ids(t) for t in ("<|im_start|>", "<think>", "</think>", "<|endoftext|>")]
f = open(outp, "a")
for seed in (0, 1, 2):
    for j, (k, ids) in enumerate(jobs):
        if (k, seed) in done:
            continue
        torch.manual_seed(1000003 * seed + j)
        x = torch.tensor([ids] * 16, device="cuda")
        o = hf.generate(input_ids=x, attention_mask=torch.ones_like(x), max_new_tokens=128, min_new_tokens=24, do_sample=True,
                        temperature=1.0, top_p=1.0, top_k=0, suppress_tokens=ban, pad_token_id=tok.eos_token_id)
        sp = [tok.decode(r[len(ids):].tolist(), skip_special_tokens=True) for r in o]
        f.write(json.dumps({"key": k, "seed": seed, "spans": sp}, ensure_ascii=False) + "\n"); f.flush()
        print(seed, j, k, flush=True)
print("TEXTONLY DONE", flush=True)
