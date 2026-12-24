"""st2_27b step 1: verification by generation on Qwen3.6-27B of the v3 candidates (copy of scripts/t6/t6_verify.py + scripts/o8/o8_t6_verify.py; greedy, 12 tokens, no chat template), prompt formats v2 (3-shot, the 27B choice of
runs/o8/fmt_choice_27b.json) and v1 ("Fact: ", the 9B v3 format), in one process. The 'mention' prompts are left out (no rule uses them). -> .hf27/st2_27b/verify_gen_{v2,v1}.json"""
import json, os, sys, time, torch
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f"{HERE}/../ph1"); sys.path.insert(0, f"{HERE}/../t6"); os.environ["T6_SET"] = "v3"
from ph1_common import DEV, R, load_model, log  # noqa: E402
from t6_common import CAND, prompts_of, scorable, bridge_token  # noqa: E402
torch.set_grad_enabled(False); torch.backends.cuda.enable_cudnn_sdp(False)
LIM = int(sys.argv[1]) if len(sys.argv) > 1 else 0; BS = 128; M = "Qwen/Qwen3.6-27B"
allp = json.load(open(CAND)); pairs = allp[:LIM] if LIM else allp
model = load_model(M); tok, hf = model.tokenizer, model._hf_model; log("loaded", model.d_model, len(model.layers))
for fmt in ("v2", "v1"):
    prompts = {}
    for p in pairs:
        pr = prompts_of(p, fmt, allp)
        if pr: prompts.update({(p["id"], k): pr[k] for k in ("onehopA", "onehopB", "twohopA", "twohopB")})
    keys = list(prompts); ids = [tok(prompts[k], add_special_tokens=False).input_ids for k in keys]; gr = {}
    for i, s in enumerate(ids): gr.setdefault(len(s), []).append(i)
    out, top5, t0, done = [None] * len(keys), [None] * len(keys), time.time(), 0
    for L, idx in sorted(gr.items()):
        for b in range(0, len(idx), BS):
            bi = idx[b:b + BS]; x = torch.tensor([ids[i] for i in bi], device=DEV)
            o = hf.generate(input_ids=x, attention_mask=torch.ones_like(x), max_new_tokens=12, do_sample=False, pad_token_id=tok.pad_token_id or tok.eos_token_id, output_scores=True, return_dict_in_generate=True)
            t5 = o.scores[0].float().topk(5, -1).indices.tolist()
            for i, row, tt in zip(bi, o.sequences[:, L:].tolist(), t5): out[i] = tok.decode(row, skip_special_tokens=True); top5[i] = [tok.decode([t]) for t in tt]
        done += len(idx); log(fmt, "len", L, "done", done, "of", len(keys), f"{time.time() - t0:.0f}s")
    res = {}
    for k, o, t in zip(keys, out, top5): res.setdefault(k[0], {})[k[1]] = dict(prompt=prompts[k], text=o, top5=t)
    for p in pairs:
        if p["id"] not in res: continue
        for s in "AB":
            res[p["id"]][f"scor{s}"] = dict(zip(("ids", "nfs"), scorable(tok, p[s]["bridge_aliases"]))); res[p["id"]][f"single{s}"] = bridge_token(tok, p[s]["bridge"])[1]
    json.dump(dict(model=M, fmt=fmt, gen=res), open(f"{R}/.hf27/st2_27b/verify_gen_{fmt}{'_lim' if LIM else ''}.json", "w"), ensure_ascii=False); log("saved", fmt, repr(prompts[keys[2]])[-90:], "->", repr(out[2]))
