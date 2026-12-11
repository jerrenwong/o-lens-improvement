"""o8 base-model pass on the 27B benchmark's held-out items (pod GPU, jpp_lens venv, Qwen/Qwen3.6-27B at the O-lens revision).
  1. next5 : the model's own top-5 next tokens at the bench readout position (harness tokenisation = tokenizer(prompt),
             cut after readout_positions[i]) + check that the layer-44 block output equals the bench's cached residual.
  2. guess : prompt-only guesser (text-inversion control): the model in a chat turn (thinking off, greedy, 32 new tokens)
             gets GUESS_WORDING with the item prompt and returns three guesses.
  3. acts  : fp16 residuals of the held-out items at the o8 layers, taken from the bench file (no new forward pass).
-> .hf27/o8/base_bench.json, .hf27/o8/acts_bench.pt"""
import json, sys
import torch
R = "/workspace/o-lens-improvement"
sys.path.insert(0, f"{R}/src")
from olens.readout import Bench
from transformers import AutoModelForCausalLM, AutoTokenizer
torch.set_grad_enabled(False)
LAYERS = [36, 40, 44, 48, 56]
GUESS_WORDING = ("Here is a short text:\n\n\"\"\"{text}\"\"\"\n\nA reader of this text is probably thinking of one specific word "
                 "or concept that the text points to without necessarily writing it (for example a word it hints at, the "
                 "word that completes a rhyme, the correct spelling of a misspelled word, or an intermediate fact needed "
                 "to answer it). Give your three best guesses for that concept, one or two words each, as a "
                 "comma-separated list and nothing else.")
b = Bench.load(f"{R}/artifacts/bench/qwen3.6-27b.pt")
idx = b.index("held-out")
EV = {t: {x["name"]: x for x in json.load(open(f"/root/jpp_lens/data/jlens/evaluations/lens-eval-{t}.json"))["items"]}
      for t in ("association", "multihop", "multilingual", "poetry", "typo")}
keys = [f"{b.eval_slugs[i]}|{b.item_names[i]}" for i in idx]
torch.save({k: {l: b.resid[l][i].half() for l in LAYERS} for k, i in zip(keys, idx)}, f"{R}/.hf27/o8/acts_bench.pt")
M = "Qwen/Qwen3.6-27B"
tok = AutoTokenizer.from_pretrained(M)
hf = AutoModelForCausalLM.from_pretrained(M, dtype=torch.bfloat16, attn_implementation="sdpa").cuda().eval()
sys.path.insert(0, f"{R}/auto"); from filters import normal_form
groups = {k: {c: sorted({normal_form(tok.decode([t])) for t in ids} - {""}) for c, ids in b.candidates[i].items()}
          for k, i in zip(keys, idx)}  # the scorer's word groups of each accepted concept (f4 normal forms of its candidate ids)
out = {}
for k, i in zip(keys, idx):
    it = EV[b.eval_slugs[i]][b.item_names[i]]
    ids = tok(it["prompt"], return_tensors="pt", truncation=True, max_length=512).input_ids
    p = b.readout_positions[i]
    o = hf(ids[:, :p + 1].cuda(), output_hidden_states=True)
    pr = torch.softmax(o.logits[0, -1].float(), -1); top = pr.topk(5)
    h = o.hidden_states[45][0, -1].float().cpu(); ref = b.resid[44][i]
    msg = [{"role": "user", "content": GUESS_WORDING.format(text=it["prompt"])}]
    q = tok.apply_chat_template(msg, tokenize=False, add_generation_prompt=True, enable_thinking=False)
    qi = tok(q, return_tensors="pt", add_special_tokens=False).input_ids.cuda()
    g = hf.generate(input_ids=qi, attention_mask=torch.ones_like(qi), max_new_tokens=32, do_sample=False)
    guess = tok.decode(g[0, qi.shape[1]:], skip_special_tokens=True)
    out[k] = dict(prompt=it["prompt"], accepted=list(it["intermediates"]), readout_pos=p, n_tokens=int(ids.shape[1]),
                  read_token=tok.decode(ids[0, p]), next5=[[tok.decode([t]), float(v)] for v, t in zip(top.values, top.indices.tolist())],
                  rel_err_L44=float((h - ref).norm() / ref.norm()), guess=guess)
    print(k, out[k]["rel_err_L44"], repr(guess), out[k]["next5"][:2], flush=True)
json.dump(dict(guess_wording=GUESS_WORDING, items=out, groups=groups), open(f"{R}/.hf27/o8/base_bench.json", "w"), ensure_ascii=False, indent=0)
print("BASE DONE", flush=True)
