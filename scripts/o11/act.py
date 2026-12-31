"""Activation-only asking on the pilot tokens: the residual at token t (layer S) is placed in an empty prompt at layer T; the model cannot re-read the text.
-> .hf27/o11/act.jsonl. Greedy. Config name s<S>_t<T>_<raw|loc>: raw vector, or rescaled to the norm it replaces."""
import json, sys
import torch
sys.path.insert(0, "/workspace/o-lens-improvement/.claude/worktrees/o9-asked-reader/scripts/o9")
from common import *  # noqa
from transformers import AutoTokenizer
torch.set_grad_enabled(False); O = "/workspace/o-lens-improvement/.hf27/o11"
rows = [json.loads(l) for l in open(f"{O}/pilot.jsonl")]; tok = AutoTokenizer.from_pretrained("Qwen/Qwen3.6-27B", revision="6a9e13bd6fc8f0983b9b99948120bc37f49c13e9")
lm = olens._base("cuda").eval(); bl = olens._blocks(lm); SRC = (32, 40, 48); cap = {}
hs = [bl[L].register_forward_hook(lambda m, i, o, L=L: cap.__setitem__(L, (o[0] if isinstance(o, tuple) else o).detach())) for L in SRC]
H = {L: [None] * len(rows) for L in SRC}; G = {}
for i, r in enumerate(rows): G.setdefault(r["p"], []).append(i)
for v in G.values():   # the 10 cuts of a passage are prefixes of the longest one
    ids = rows[max(v, key=lambda i: len(rows[i]["ids"]))]["ids"]; lm(input_ids=torch.tensor([ids], device="cuda"), use_cache=False)
    for i in v:
        for L in SRC: H[L][i] = cap[L][0, len(rows[i]["ids"]) - 1].float().cpu()
for h in hs: h.remove()
torch.save({L: torch.stack(H[L]).half() for L in SRC}, f"{O}/pilot_h.pt"); print("CAP DONE", flush=True)
SLOT = " ?"; Q = "Here is a thought: ?\nWhat is this thought about? Name its content. Answer with only a comma-separated list of up to five words or short phrases, strongest first."
p = tok(tok.apply_chat_template([dict(role="user", content=Q)], tokenize=False, add_generation_prompt=True, enable_thinking=False), add_special_tokens=False).input_ids
at = next(i for i in range(len(p)) if tok.decode(p[:i + 1]).endswith("Here is a thought: ?") or tok.decode(p[:i + 1]).endswith("Here is a thought: ?\n")); print("slot", at, repr(tok.decode(p[at:at + 1])), flush=True)
st = {}
def put(m, i, o):
    x = o[0] if isinstance(o, tuple) else o
    if x.shape[1] == 1: return None   # decoding steps
    x = x.clone(); V = st["V"].to(x.device); old = x[:, at].float()
    x[:, at] = (V if st["mode"] == "raw" else V / V.norm(dim=-1, keepdim=True) * old.norm(dim=-1, keepdim=True)).to(x.dtype)
    return (x, *o[1:]) if isinstance(o, tuple) else x
for S, T, mode in ((40, 2, "raw"), (40, 2, "loc"), (40, 12, "raw"), (40, 12, "loc"), (40, 20, "raw"), (32, 12, "raw"), (32, 20, "raw"), (48, 12, "raw"), (48, 20, "raw")):
    st["mode"] = mode; h = bl[T].register_forward_hook(put); k = f"s{S}_t{T}_{mode}"
    for a in range(0, len(rows), 120):
        b = rows[a:a + 120]; st["V"] = torch.stack(H[S][a:a + 120]); x = torch.tensor([p] * len(b), device="cuda")
        o = lm.generate(input_ids=x, attention_mask=torch.ones_like(x), max_new_tokens=40, do_sample=False, pad_token_id=tok.convert_tokens_to_ids("<|endoftext|>"), eos_token_id=tok.convert_tokens_to_ids("<|im_end|>"))[:, x.shape[1]:]
        for r, t in zip(b, tok.batch_decode(o, skip_special_tokens=True)): r[k] = t.strip()
    h.remove(); print(k, [r[k][:70] for r in rows[:3]], flush=True)
with open(f"{O}/act.jsonl", "w") as f:
    for r in rows: f.write(json.dumps({k: v for k, v in r.items() if k != "ids"}, ensure_ascii=False) + "\n")
print("ACT DONE", flush=True)
