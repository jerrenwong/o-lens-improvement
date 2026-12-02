"""Hub-only test fixture: a tiny RANDOM Qwen3.5-architecture model with the real Qwen tokenizer (copied from the
27B blobs into .hf27/tok27), plus random J / J++ lens dicts and random w9-format A-lens maps of matching width.
Used by the --tiny smoke tests of scripts/ph1 and scripts/th1 (CPU). Never used for results.
    PYTHONPATH=.hf27/cpuenv:/root/jpp_lens/src:src python3.12 -s scripts/ph1/make_tiny.py
-> .hf27/ph1/tiny_qwen35/ {config, safetensors, tokenizer files, J.pt, JPP.pt, map_U.pt, map_q8.pt}"""
import json
import os
import shutil

import torch
from transformers import AutoTokenizer, Qwen3_5ForCausalLM, Qwen3_5TextConfig

R = "/workspace/o-lens-improvement"
OUT = f"{R}/.hf27/ph1/tiny_qwen35"
TOK = f"{R}/.hf27/tok27"
LAYERS = [2, 4, 6]
os.makedirs(OUT, exist_ok=True)
tc = json.load(open(f"{TOK}/config.json"))["text_config"]
tc.update(hidden_size=64, intermediate_size=128, num_hidden_layers=8, num_attention_heads=2, num_key_value_heads=1,
          head_dim=32, linear_key_head_dim=16, linear_value_head_dim=16, linear_num_key_heads=2,
          linear_num_value_heads=4, layer_types=(["linear_attention"] * 3 + ["full_attention"]) * 2,
          mtp_num_hidden_layers=0, tie_word_embeddings=False)
tc.pop("model_type", None)
cfg = Qwen3_5TextConfig(**tc)
torch.manual_seed(0)
m = Qwen3_5ForCausalLM(cfg).to(torch.bfloat16)
m.save_pretrained(OUT)
for f in ("tokenizer.json", "tokenizer_config.json", "vocab.json", "merges.txt", "chat_template.jinja"):
    shutil.copyfile(f"{TOK}/{f}", f"{OUT}/{f}")
tok = AutoTokenizer.from_pretrained(OUT)
d = cfg.hidden_size
g = torch.Generator().manual_seed(1)
J = {l: torch.eye(d) + 0.3 * torch.randn(d, d, generator=g) / d ** 0.5 for l in range(8)}
JPP = {l: torch.eye(d) + 0.3 * torch.randn(d, d, generator=g) / d ** 0.5 for l in range(8)}
torch.save(J, f"{OUT}/J.pt"); torch.save(JPP, f"{OUT}/JPP.pt")
for name in ("U", "q8"):
    mp = {}
    for l in LAYERS:
        W = torch.randn(d, d, generator=g) / d ** 0.5
        sc = W.abs().max().item()
        mp[l] = dict(mx=torch.zeros(d), W=(W / sc).half(), scale=sc, my=torch.randn(d, generator=g), tau=0.0)
    torch.save(mp, f"{OUT}/map_{name}.pt")
print("tiny model", OUT, "d", d, "layers", cfg.num_hidden_layers, "vocab", cfg.vocab_size, "tok", len(tok))
