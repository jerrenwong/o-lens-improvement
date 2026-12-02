"""ph1 self-test (any model; CPU with the tiny fixture or GPU with the real one). Checks the two invariants the ph1
collection relies on:
  1 the slot activation (one forward of the whole passage, read at token p) equals the last-token activation of a
    forward of the truncated ids[:p+1]  (causality; this is why X needs one pass per passage)
  2 the shared-prefix KV-cache answer states equal the uncached ones (Qwen3.5 linear-attention cache + deepcopy)
Usage: python ph1_selftest.py <hf model | tiny dir> [--n 6]
"""
import argparse
import os
import sys

import torch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ph1_common import LAYERS, acts_at, last_states, load_model, passages, q8_prompt, tag_of  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("model")
ap.add_argument("--n", type=int, default=6)
args = ap.parse_args()
torch.set_grad_enabled(False)
model = load_model(args.model)
tok = model.tokenizer
LAY = LAYERS[tag_of(args.model)]
data = passages()[:args.n]
worst = 1.0
for o in data:
    ids = o["ids"]
    p = len(ids) // 2
    full = acts_at(model, [ids], LAY, torch.tensor([[p]]), 1)
    trunc = acts_at(model, [ids[:p + 1]], LAY, torch.tensor([[p]]), 1)
    for l in LAY:
        c = torch.cosine_similarity(full[l][0, 0].float(), trunc[l][0, 0].float(), 0).item()
        worst = min(worst, c)
print(f"[selftest 1] slot activation vs truncated forward: min cosine {worst:.5f} over {args.n} passages x {len(LAY)} layers")
assert worst > 0.995, worst
ids = [tok(q8_prompt(tok, 0, tok.decode(o["ids"][:len(o["ids"]) // 2 + 1])), add_special_tokens=False).input_ids for o in data]
a, P0 = last_states(model, ids, 4, prefix_cache=True)
b, _ = last_states(model, ids, 4, prefix_cache=False)
c = torch.cosine_similarity(a.float(), b.float(), -1)
print(f"[selftest 2] prefix-cached vs uncached answer states (shared prefix {P0}): min cosine {c.min():.5f}")
assert c.min() > 0.995, c
print("[selftest] ok")
