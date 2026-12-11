"""o8b side job E (pod; CPU unless argv[1]=='cuda'): prompt-only guesser for the 309 held-out 9B benchmark items, with EXACTLY
the wording / generation settings of scripts/o8/o8_base.py (chat turn, thinking off, greedy, 32 new tokens), model Qwen/Qwen3.5-9B.
Concept groups as o8_base (normal_form of decoded candidate ids). -> .hf27/o8b/guess_9b.json"""
import json, sys
import torch
R = "/workspace/o-lens-improvement"
sys.path.insert(0, f"{R}/src"); sys.path.insert(0, f"{R}/auto")
from olens.readout import Bench
from transformers import AutoModelForCausalLM, AutoTokenizer
from filters import normal_form
torch.set_grad_enabled(False); torch.set_num_threads(64)
GUESS_WORDING = ("Here is a short text:\n\n\"\"\"{text}\"\"\"\n\nA reader of this text is probably thinking of one specific word "
                 "or concept that the text points to without necessarily writing it (for example a word it hints at, the "
                 "word that completes a rhyme, the correct spelling of a misspelled word, or an intermediate fact needed "
                 "to answer it). Give your three best guesses for that concept, one or two words each, as a "
                 "comma-separated list and nothing else.")
dev = sys.argv[1] if len(sys.argv) > 1 else "cpu"
b = Bench.load(f"{R}/artifacts/bench/qwen3.5-9b.pt")
sp = json.load(open(f"{R}/auto/split_9b.json"))
held = {f"{t}|{n}" for s in ("dev", "test") for t, n in sp[s]}
idx = [i for i in range(len(b.item_names)) if f"{b.eval_slugs[i]}|{b.item_names[i]}" in held]
assert len(idx) == 309, len(idx)
EV = {t: {x["name"]: x for x in json.load(open(f"/root/jpp_lens/data/jlens/evaluations/lens-eval-{t}.json"))["items"]}
      for t in ("association", "multihop", "multilingual", "poetry", "typo")}
M = "Qwen/Qwen3.5-9B"
tok = AutoTokenizer.from_pretrained(M)
hf = AutoModelForCausalLM.from_pretrained(M, dtype=torch.bfloat16).to(dev).eval()
assert GUESS_WORDING == __import__("json").load(open(f"{R}/.hf27/o8/base_bench.json"))["guess_wording"]
out, groups = {}, {}
for i in idx:
    k = f"{b.eval_slugs[i]}|{b.item_names[i]}"
    groups[k] = {c: sorted({normal_form(tok.decode([t])) for t in ids} - {""}) for c, ids in b.candidates[i].items()}
    it = EV[b.eval_slugs[i]][b.item_names[i]]
    msg = [{"role": "user", "content": GUESS_WORDING.format(text=it["prompt"])}]
    q = tok.apply_chat_template(msg, tokenize=False, add_generation_prompt=True, enable_thinking=False)
    qi = tok(q, return_tensors="pt", add_special_tokens=False).input_ids.to(dev)
    g = hf.generate(input_ids=qi, attention_mask=torch.ones_like(qi), max_new_tokens=32, do_sample=False)
    out[k] = dict(prompt=it["prompt"], accepted=list(it["intermediates"]), guess=tok.decode(g[0, qi.shape[1]:], skip_special_tokens=True))
    print(k, repr(out[k]["guess"]), flush=True)
json.dump(dict(guess_wording=GUESS_WORDING, model=M, items=out, groups=groups), open(f"{R}/.hf27/o8b/guess_9b.json", "w"), ensure_ascii=False, indent=0)
print("GUESS9B DONE", flush=True)
