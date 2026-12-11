"""o8 shared code (pod, /dev/shm/o8venv): batched versions of the released olens.py read() and ar_direction().

read_many(lens, H, layer, n, ban_template)  = olens.read() for several vectors at the same layer in one generate call
    (the prompt depends only on the layer, so rows need no padding); same injection, sampling and ban as olens.read.
ar_many(ar, texts, layer)                    = olens.ar_direction() for several texts (right padding; the AR is causal,
    so the state at each text's last real token does not see the pads; checked against ar_direction in the smoke test).
score = cosine(AR direction of the span's first 32 tokens, h).
"""
import sys

import torch

import glob
import importlib.util

# the released loader, loaded from the HF snapshot under another name (the repo's src/ has a package called olens)
_P = sorted(glob.glob("/dev/shm/hf/hub/models--agu18dec--final_olens/snapshots/*/olens.py"))[0]
_spec = importlib.util.spec_from_file_location("olens_loader", _P)
olens = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(olens); sys.modules["olens_loader"] = olens
SNAP = _P.rsplit("/", 1)[0]


@torch.no_grad()
def read_many(lens, H, layer, n=16, max_new=128, ban_template=True):
    tok = lens.tok
    text = tok.apply_chat_template([{"role": "user", "content": olens.PROMPT.format(layer=layer)}], tokenize=False,
                                   add_generation_prompt=True, enable_thinking=False)
    ids0 = tok(text, return_tensors="pt", add_special_tokens=False).input_ids
    m = H.shape[0]
    ids = ids0.to(lens.lm.device).repeat(m * n, 1)
    emb = lens.lm.get_input_embeddings()(ids)
    V = H.float().to(emb.device)
    inj = (olens.ALPHA * V / V.norm(dim=-1, keepdim=True).clamp_min(1e-9)).to(emb.dtype)  # [m, d]
    inj = inj.repeat_interleave(n, dim=0)  # rows j*n .. j*n+n-1 belong to vector j
    mask = (ids == olens.SLOT_ID)
    assert int(mask.sum(1).max()) == 1 and int(mask.sum(1).min()) == 1
    emb = emb.masked_scatter(mask[..., None], inj.contiguous())
    kw = {}
    if ban_template:
        ids_ban = [tok.convert_tokens_to_ids(t) for t in olens.BAN_TEMPLATE]
        kw = {"suppress_tokens": ids_ban, "min_new_tokens": min(olens.BAN_MIN_NEW, max_new)}
    out = lens.lm.generate(inputs_embeds=emb, attention_mask=torch.ones_like(ids), max_new_tokens=max_new,
                           do_sample=True, temperature=1.0, top_p=1.0, top_k=0, use_cache=True, **kw)
    txt = [tok.decode(o.tolist(), skip_special_tokens=True) for o in out]
    return [txt[j * n:(j + 1) * n] for j in range(m)]


@torch.no_grad()
def ar_many(ar, texts, layer, max_tokens=32, bs=64):
    dev = next(ar.parameters()).device
    tag = ar.tok.encode(olens.TAG.format(n=layer), add_special_tokens=False)
    pad = ar.tok.pad_token_id if ar.tok.pad_token_id is not None else 0
    outs = []
    for s in range(0, len(texts), bs):
        seqs = [tag + ar.tok.encode(" " + t.strip(), add_special_tokens=False)[:max_tokens] for t in texts[s:s + bs]]
        L = max(len(q) for q in seqs)
        x = torch.full((len(seqs), L), pad, dtype=torch.long)
        for i, q in enumerate(seqs):
            x[i, :len(q)] = torch.tensor(q)
        hid = ar.backbone(input_ids=x.to(dev)).last_hidden_state
        last = torch.tensor([len(q) - 1 for q in seqs], device=dev)
        outs.append(ar.head(hid[torch.arange(len(seqs), device=dev), last].float()))
    return torch.cat(outs)


def cos_scores(D, h):
    h = h.float().to(D.device)
    return torch.nn.functional.cosine_similarity(D, h[None], dim=-1)
