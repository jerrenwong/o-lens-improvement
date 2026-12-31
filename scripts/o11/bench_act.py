"""Stage 3, activation-only arm: source layers as the lens runs, raw vector placed at layer 12 of the empty prompt. T=1."""
import json, os, sys
# bench_act.py <wsb|seed 0|1|2 ...>: parts to run (each part has its own seed), 128 sequences per batch
import torch
sys.path.insert(0, "/workspace/o-lens-improvement/.claude/worktrees/o9-asked-reader/scripts/o9")
from common import *  # noqa
from transformers import AutoTokenizer
W = f"{R}/.hf27/wsb"; sys.path += [f"{W}/src/workspace-bench-main/src", f"{W}/hub_env/site"]
from wsbench import readplan  # noqa: E402
from wsbench.produce import store  # noqa: E402
from wsbench.produce.backend import DEFAULT_REVISION  # noqa: E402
torch.set_grad_enabled(False); tok = AutoTokenizer.from_pretrained("Qwen/Qwen3.6-27B", revision="6a9e13bd6fc8f0983b9b99948120bc37f49c13e9")
lm = olens._base("cuda").eval(); bl = olens._blocks(lm); st = {}
Q = "Here is a thought: ?\nWhat is this thought about? Name its content. Answer with only a comma-separated list of up to five words or short phrases, strongest first."
p = tok(tok.apply_chat_template([dict(role="user", content=Q)], tokenize=False, add_generation_prompt=True, enable_thinking=False), add_special_tokens=False).input_ids; at = 8; assert tok.decode(p[at:at + 1]) == " ?"
def put(m, i, o):
    x = o[0] if isinstance(o, tuple) else o
    if x.shape[1] == 1: return None
    x = x.clone(); x[:, at] = st["V"].repeat_interleave(x.shape[0] // len(st["V"]), 0).to(x); return (x, *o[1:]) if isinstance(o, tuple) else x
bl[12].register_forward_hook(put); EOS = tok.convert_tokens_to_ids("<|im_end|>"); PAD = tok.convert_tokens_to_ids("<|endoftext|>")
def read(V, n):
    st["V"] = V.float().cuda(); x = torch.tensor([p] * len(V), device="cuda")
    o = lm.generate(input_ids=x, attention_mask=torch.ones_like(x), max_new_tokens=40, do_sample=True, temperature=1.0, top_p=1.0, top_k=0, num_return_sequences=n, pad_token_id=PAD, eos_token_id=EOS)[:, x.shape[1]:]
    t = [s.strip() for s in tok.batch_decode(o, skip_special_tokens=True)]; return [t[i * n:i * n + n] for i in range(len(V))]
PARTS = sys.argv[1:]
if "wsb" in PARTS:
  torch.manual_seed(100); w = store.Store(f"{W}/store", DEFAULT_REVISION, "fp32"); specs = readplan.plan("association_hard", reads="full", fast=True); loc = {s.id: store.locate(s, tok) for s in specs}
  have = w.has("association_hard", {i: a.key for i, a in loc.items()}); cells, _ = store.cells_for(w, "association_hard", [s for s in specs if s.id in have], tok, pull=None, backend=None); cells = [c for c in cells if c.layer in (40, 44, 48, 56)]
  d = f"{W}/readouts/o11_act"; os.makedirs(d, exist_ok=True)
  with open(f"{d}/association_hard.jsonl", "w") as f:
      for s in range(0, len(cells), 128):
          b = cells[s:s + 128]
          for c, t in zip(b, read(torch.stack([c.h.float() for c in b]), 1)): f.write(json.dumps(dict(id=c.id, layer=c.layer, pos=c.pos, token=c.token, samples=t), ensure_ascii=False) + "\n")
  print("WSB", len(cells), flush=True)
A = torch.load(f"{R}/.hf27/o8/acts_bench.pt"); ks = sorted(json.load(open(f"{R}/.hf27/o8/base_bench.json"))["groups"])
for sd in [int(x) for x in PARTS if x != "wsb"]:
    with open(f"{R}/.hf27/o11/gen_act_{sd}.jsonl", "w") as f:
        torch.manual_seed(sd)
        for L in (40, 48, 56):
            for s in range(0, len(ks), 8):
                b = ks[s:s + 8]
                for k, t in zip(b, read(torch.stack([A[k][L].float() for k in b]), 16)): f.write(json.dumps(dict(key=k, layer=L, seed=sd, spans=t), ensure_ascii=False) + "\n")
            print("bench", sd, L, flush=True)
print("ACT DONE", flush=True)
