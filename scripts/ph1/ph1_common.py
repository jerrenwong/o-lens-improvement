"""ph1 shared helpers (position-specific A-lens, experiment 3; also imported by scripts/th1/hop_*.py).

Model / lens loading works on a GPU pod (workspace_lens.get_hf_model / perf1 lite model / load_lens_file, as the other
scripts) and on the CPU hub for smoke tests with the tiny random fixture (scripts/ph1/make_tiny.py): pass the fixture's
directory as the model name (or --tiny where a script offers it).
"""
import json
import os
import sys
import time

import torch

R = "/workspace/o-lens-improvement"
CODE = os.environ.get("OLENS_CODE", R)      # a local copy of the code: import folders on the network disk make every generate() step crawl
for p in (f"{CODE}/src", f"{CODE}/scripts/st1", f"{CODE}/scripts/perf1", f"{CODE}/scripts/q2", f"{CODE}/scripts/d2", "/root/jpp_lens/src"):
    if p not in sys.path:
        sys.path.append(p)
DEV = "cuda" if torch.cuda.is_available() else "cpu"
TINY = f"{R}/.hf27/ph1/tiny_qwen35"
LAYERS = {"9b": [4, 8, 12, 16, 20, 24, 28], "2b": [3, 6, 9, 12, 15, 18, 21], "27b": [24, 32, 40, 48, 56],
          "tiny": [2, 4, 6]}
JFILES = {"9b": ("runs/v6_9b/jlens9b.pt", "artifacts/baselines/jpp9b_prefit.pt"),
          "2b": ("artifacts/baselines/jlens_prefit.pt", "artifacts/baselines/jpp_prefit.pt"),
          "27b": ("artifacts/baselines/jlens27b_prefit.pt", "artifacts/baselines/jpp27b_released.pt")}
# reference A-lens map (w9 format) per model: U = "Unstated word" CE 98k. The decoy-example question q8 (d2) is out of
# consideration at the user's request (2026-12-02); it is not a reference anywhere in ph1 / th1.
REF_MAPS = {"9b": {"U": ".hf27/w9/maps/E_9b_spec_lin_ce_98k.pt"},
            "tiny": {"U": ".hf27/ph1/tiny_qwen35/map_U.pt"}}
# stored FULL-passage U answer states (output of the last block at the U prompt's last token, prompt text =
# o["text"].strip("\n"), rows of runs/w9/prefixes_100k.json), per wording k: list of (file pattern, first row). The
# parts are concatenated in order (= scripts/d2/d2_targets.load_states("u"), the A-lens U CE 98k training data):
#   rows 0..30499 = .hf27/ask5/Y_<tag>_w{k}.pt (scripts/ask5/ask5_collect.py on runs/e1/prefixes.json, which are the
#   first 30,500 rows of prefixes_100k verbatim); rows 30500..99999 = .hf27/w9/<tag>_new/Ys_w{k}.pt (scripts/w9/w9_collect.py)
U_FULL = {"9b": ".hf27/ask5/Y_9b_w{k}.pt,.hf27/w9/9b_new/Ys_w{k}.pt"}


def P_(p):
    return p if p.startswith("/") else f"{R}/{p}"


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def tag_of(M):
    if os.path.isdir(M):
        return "tiny"
    return "27b" if "27B" in M else "2b" if "2B" in M else "9b"


def unit(x):
    return x / x.pow(2).mean(-1, keepdim=True).sqrt().clamp_min(1e-8)


def load_model(M, lite=False):
    """GPU: get_hf_model (sdpa, bf16) or the perf1 lite model (final norm + head only). Tiny dir: CPU fp32 HF model
    wrapped by jlens.from_hf (the same HFLensModel class get_hf_model returns)."""
    if os.path.isdir(M):
        import jlens
        from transformers import AutoModelForCausalLM, AutoTokenizer
        hf = AutoModelForCausalLM.from_pretrained(M, dtype=torch.float32).to(DEV).eval()
        for p in hf.parameters():
            p.requires_grad_(False)
        return jlens.from_hf(hf, AutoTokenizer.from_pretrained(M))
    if lite:
        from lite_model import get_lite_model
        return get_lite_model(M)
    from workspace_lens import get_hf_model
    m = get_hf_model(M, attn_implementation="sdpa")
    for p in m._hf_model.parameters():
        p.requires_grad_(False)
    return m


def load_lens(M, which):
    """which 'J' | 'JPP' -> {layer: [d, d] fp32 on DEV} (transport = h @ M[l].T)."""
    tag = tag_of(M)
    if tag == "tiny":
        return {int(l): v.float().to(DEV) for l, v in torch.load(f"{M}/{which}.pt").items()}
    from workspace_lens.utils import load_lens_file
    f = JFILES[tag][0 if which == "J" else 1]
    L = load_lens_file(P_(f), hf_model_name=M)
    return {int(l): v.float().to(DEV) for l, v in L.jacobians_L_dict_FN.items()}


def load_map(path, layers=None):
    """w9-format map file -> {layer: (mx, W, my)} fp32 on DEV; map(h) = (h - mx) W + my."""
    m = torch.load(P_(path), map_location="cpu")
    out = {}
    for l, v in m.items():
        if l == "_meta" or (layers is not None and int(l) not in layers):
            continue
        out[int(l)] = (v["mx"].to(DEV).float(), v["W"].to(DEV).float() * v["scale"], v["my"].to(DEV).float())
    return out


def emap(m, h, l):
    mx, W, my = m[l]
    return (h - mx) @ W + my


def setup_C(model):
    """scripts/st1/st1_common on this model and device (Wu, gamma, unembed logits, KEEP masks, NORM groups)."""
    import st1_common as C
    C.dev = DEV
    C.setup(model)
    return C


def u_specs():
    """The plain 'unstated word' question U (the A-lens U / CE 98k question): the 3 wordings scripts/ask5/ask5_collect.W,
    read from that file's source (importing it would parse sys.argv and load a model wrapper)."""
    import ast
    src = open(f"{R}/scripts/ask5/ask5_collect.py").read()
    for node in ast.parse(src).body:
        if isinstance(node, ast.Assign) and any(getattr(t, "id", None) == "W" for t in node.targets):
            return ast.literal_eval(node.value)
    raise RuntimeError("ask5_collect.W not found")


def u_prompt(tok, k, text):
    """U prompt, wording k: chat template, thinking off, few-shot, assistant prefilled with the bare label. q2_qs.prompt
    builds exactly ask5_collect.build(FAM="chat") (checked in ph1_selftest)."""
    import q2_qs
    return q2_qs.prompt(tok, u_specs()[k], text)


def load_full_u(spec, k, r0, r1):
    """rows r0..r1-1 of the stored full-passage U answer states (spec = comma-separated part patterns with {k}, rows
    concatenated in order) -> [r1-r0, d] fp16."""
    out, off = [], 0
    for pat in spec.split(","):
        Y = torch.load(P_(pat.format(k=k)), map_location="cpu", mmap=True)
        a, b = max(r0, off), min(r1, off + len(Y))
        if a < b:
            out.append(Y[a - off:b - off].to(torch.float16).clone())
        off += len(Y)
    y = torch.cat(out) if out else torch.zeros(0)
    assert len(y) == r1 - r0, f"full-passage U states cover rows < {off}, need {r0}..{r1}"
    return y


def passages():
    return json.load(open(f"{R}/runs/w9/prefixes_100k.json"))


class Stop(Exception):
    pass


@torch.no_grad()
def acts_at(model, seqs, layers, pos, bs):
    """seqs: list of equal-length id lists; pos LongTensor [n, P] (-1 = none). Output of block l at those positions:
    {l: [n, P, d] fp16 cpu} (zeros at -1). Forward stopped after the deepest needed block."""
    res = {l: [] for l in layers}
    stop_at = max(layers)
    for b0 in range(0, len(seqs), bs):
        ids = torch.tensor(seqs[b0:b0 + bs], device=DEV)
        pb = pos[b0:b0 + bs].to(DEV)
        rec = {}

        def mk(l):
            def hook(m, i, oo):
                hs = oo if torch.is_tensor(oo) else oo[0]
                rec[l] = hs[torch.arange(hs.shape[0], device=DEV)[:, None], pb.clamp_min(0)].to(torch.float16)
                rec[l][pb < 0] = 0
                if l == stop_at:
                    raise Stop
            return hook
        hk = [model.layers[l].register_forward_hook(mk(l)) for l in layers]
        try:
            model.forward(ids)
        except Stop:
            pass
        finally:
            for h in hk:
                h.remove()
        for l in layers:
            res[l].append(rec[l].cpu())
    return {l: torch.cat(v) for l, v in res.items()}


@torch.no_grad()
def last_states(model, ids_list, bs, prefix_cache=True, label=""):
    """Output of the LAST block at each prompt's last token, [n, d] fp16 cpu (= scripts/d2/d2_collect.py: batching by
    exact length, optional shared-prefix KV cache)."""
    import copy
    last = len(model.layers) - 1
    d = model.d_model
    out = torch.zeros(len(ids_list), d, dtype=torch.float16)
    cache, P = None, 0
    if prefix_cache and len(ids_list) > 1:
        while all(len(s) > P + 1 and s[P] == ids_list[0][P] for s in ids_list):
            P += 1
        P -= 1
        if P > 0:
            o = model._text_module(input_ids=torch.tensor([ids_list[0][:P]], device=DEV), use_cache=True)
            cache = o.past_key_values
            del o
        else:
            P = 0
    groups = {}
    for i, s in enumerate(ids_list):
        groups.setdefault(len(s), []).append(i)
    done, t0 = 0, time.time()
    for L, idx in sorted(groups.items()):
        for b0 in range(0, len(idx), bs):
            bi = idx[b0:b0 + bs]
            ids = torch.tensor([ids_list[i][P:] for i in bi], device=DEV)
            rec = {}

            def hook(m, i, oo):
                rec["y"] = (oo if torch.is_tensor(oo) else oo[0])[:, -1].to(torch.float16)
                raise Stop
            hk = model.layers[last].register_forward_hook(hook)
            try:
                if cache is None:
                    model.forward(ids)
                else:
                    c = copy.deepcopy(cache)
                    c.reorder_cache(torch.zeros(ids.shape[0], dtype=torch.long, device=DEV))
                    model._text_module(input_ids=ids, past_key_values=c, use_cache=True)
            except Stop:
                pass
            finally:
                hk.remove()
            out[torch.tensor(bi)] = rec["y"].cpu()
        done += len(idx)
        if done // 20000 != (done - len(idx)) // 20000:
            log(f"   {label} {done}/{len(ids_list)} rows, {done / (time.time() - t0):.1f} rows/s")
    return out, P
