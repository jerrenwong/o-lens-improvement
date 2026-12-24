"""o8hb text-only reader: scripts/o8/o8_textonly.py (same sampling settings: 16 samples x <= 128 tokens, T 1, template ban,
min 24 new tokens; no activation, no adapter) with the pair file / half as arguments, and batching: prompts of EXACTLY equal
length share a generate call (no padding), and the 3 seeds are 3 x 16 independent rows of the same call
(torch seed = call index). usage: hb_text.py <pairs json> <A|B|all> <out jsonl> [nseeds 3] [max rows 768]
<half> and <out> may be comma lists of tasks done in turn by one process; half:N = its first N pairs."""
import json, os, sys, time
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
torch.set_grad_enabled(False)
if os.environ.get("NOCUDNN"):  # cuDNN attention recompiles for every new shape (about 0.3 s per decode step)
    torch.backends.cuda.enable_cudnn_sdp(False)
PAIRS, HALF, outp = sys.argv[1:4]
NS = int(sys.argv[4]) if len(sys.argv) > 4 else 3
MR = int(sys.argv[5]) if len(sys.argv) > 5 else 768
tok = AutoTokenizer.from_pretrained("Qwen/Qwen3.6-27B")
enc = lambda s: tok(s, add_special_tokens=False).input_ids  # noqa: E731
hf = AutoModelForCausalLM.from_pretrained("Qwen/Qwen3.6-27B", dtype=torch.bfloat16, attn_implementation="sdpa").cuda().eval()
ban = [tok.convert_tokens_to_ids(t) for t in ("<|im_start|>", "<think>", "</think>", "<|endoftext|>")]
for HALF, outp in zip(HALF.split(","), outp.split(",")):
    HALF, NP = (HALF.split(":") + [10 ** 9])[:2]; NP = int(NP)
    jobs = []
    for p in [p for p in json.load(open(PAIRS)) if HALF in ("all", p["half"])][:NP]:
        for s in "AB":
            ids = enc(p["prompts"][f"twohop{s}"]); d = enc(p["prompts"][f"desc{s}"]); assert ids[:len(d)] == d
            jobs += [(f"{p['id']}|twohop{s}|last", ids), (f"{p['id']}|twohop{s}|desc", ids[:len(d)])]
    by = {}
    for k, ids in jobs:
        by.setdefault(len(ids), []).append((k, ids))
    nb = max(1, MR // (16 * NS))
    calls = [v[i:i + nb] for L, v in sorted(by.items()) for i in range(0, len(v), nb)]
    done = set()
    if os.path.exists(outp):
        done = {json.loads(l)["key"] for l in open(outp)}
    f = open(outp, "a"); t0 = time.time()
    for c, call in enumerate(calls):
        if all(k in done for k, _ in call):
            continue
        torch.manual_seed(c)
        x = torch.tensor([ids for _, ids in call for _ in range(16 * NS)], device="cuda")
        o = hf.generate(input_ids=x, attention_mask=torch.ones_like(x), max_new_tokens=128, min_new_tokens=24, do_sample=True,
                        temperature=1.0, top_p=1.0, top_k=0, suppress_tokens=ban, pad_token_id=tok.eos_token_id)
        sp = [tok.decode(r[x.shape[1]:].tolist(), skip_special_tokens=True) for r in o]
        for j, (k, _) in enumerate(call):
            for sd in range(NS):
                a = (j * NS + sd) * 16
                f.write(json.dumps({"key": k, "seed": sd, "spans": sp[a:a + 16]}, ensure_ascii=False) + "\n")
        f.flush(); print(f"call {c + 1}/{len(calls)} rows {len(x)} {time.time() - t0:.0f}s", flush=True)
    f.close()
print("TEXT DONE", flush=True)
