"""o9 shared code: train the O-lens READER on the model's own answer to "what were you thinking about?" (runs/o9/SPEC.md)."""
import json, re, sys
import torch
R = "/workspace/o-lens-improvement"; D = f"{R}/.hf27/o9"
sys.path.insert(0, f"{R}/scripts/o8")
from o8_lib import olens, SNAP  # noqa: E402  (released loader)

QS = {
    "v1": "What were you thinking about at that point? Answer in a few words.",
    "v2": "Stop there. What were you thinking about just then, beyond the words already written? Answer in a few words, with no explanation.",
    "v3": "Stop there. What unstated idea was on your mind just then? Answer with only a word or a short phrase.",
}


def ask_suffix(q):
    """Chat turn appended to the raw context cut at t. The activation at t cannot depend on it (causal model)."""
    return f"<|im_end|>\n<|im_start|>user\n{q}<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n"


def clean(s):
    return s.strip().split("\n")[0].strip().strip("*\"“”").rstrip(".").strip()


def reader_prompt(tok, layer):
    text = tok.apply_chat_template([{"role": "user", "content": olens.PROMPT.format(layer=layer)}], tokenize=False,
                                   add_generation_prompt=True, enable_thinking=False)
    return tok(text, add_special_tokens=False).input_ids


def inject(lm, ids, H):
    """ids [B, T] with one slot token per row; H [B, d] raw activations -> input embeddings (released injection)."""
    emb = lm.get_input_embeddings()(ids)
    V = H.float().to(emb.device)
    inj = (olens.ALPHA * V / V.norm(dim=-1, keepdim=True).clamp_min(1e-9)).to(emb.dtype)
    m = ids == olens.SLOT_ID
    assert bool((m.sum(1) == 1).all())
    return emb.masked_scatter(m[..., None], inj.contiguous())


@torch.no_grad()
def gen_ids(lm, tok, seqs, bs, max_new, sample=False, seed=0, n=1):
    """seqs: list of id lists -> list of n decoded strings each; batched by exact length (no padding)."""
    eos = {tok.convert_tokens_to_ids("<|im_end|>"), tok.convert_tokens_to_ids("<|endoftext|>")}
    groups = {}
    for i, s in enumerate(seqs):
        groups.setdefault(len(s), []).append(i)
    out = [None] * len(seqs); torch.manual_seed(seed); done = 0
    for _, g in sorted(groups.items()):
        for a in range(0, len(g), bs):
            b = g[a:a + bs]
            x = torch.tensor([seqs[i] for i in b], device="cuda")
            kw = dict(do_sample=True, temperature=1.0, top_p=1.0, top_k=0, num_return_sequences=n) if sample else dict(do_sample=False)
            o = lm.generate(input_ids=x, attention_mask=torch.ones_like(x), max_new_tokens=max_new, use_cache=True,
                            eos_token_id=list(eos), pad_token_id=tok.convert_tokens_to_ids("<|endoftext|>"), **kw)[:, x.shape[1]:].tolist()
            tx = [tok.decode(r[:next((j for j, t in enumerate(r) if t in eos), len(r))]) for r in o]
            for j, i in enumerate(b):
                out[i] = tx[j * n:(j + 1) * n]
            done += len(b)
            print("gen", done, len(seqs), flush=True)
    return out
