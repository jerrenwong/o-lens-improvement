"""Six wordings on 10 consecutive tokens of 48 held-out passages -> .hf27/o11/pilot.jsonl"""
import json, os, random
os.environ["VLLM_ENABLE_V1_MULTIPROCESSING"] = "0"
from transformers import AutoTokenizer
from vllm import LLM, SamplingParams
H = "/workspace/o-lens-improvement/.hf27"; MODEL = "Qwen/Qwen3.6-27B"; REV = "6a9e13bd6fc8f0983b9b99948120bc37f49c13e9"
FMT = "Answer with only a comma-separated list of up to five words or short phrases, strongest first."
W = {
 "l3": "Stop there. What unstated ideas were on your mind just then? Answer with only a comma-separated list of up to five words or short phrases, most important first.",
 "both": "Stop there. What were you thinking about at that exact point? Include what the last few words are about and any idea they bring to mind that is not written. Name the content itself, never the task or the format. " + FMT,
 "token": "Stop there. The last thing you processed was \"{x}\", at the end of \"{c}\". What was on your mind at exactly that word? Name the content itself, never the task or the format. " + FMT,
 "new": "Stop there. The last thing you processed was \"{x}\", at the end of \"{c}\". What did that last piece bring to mind that was not on your mind one word earlier? Name the content itself, never the task or the format. " + FMT,
 "shots": "Stop there. For the last word of a text, name the thoughts it sets off at that word.\n\"The animal that spins webs\" -> spider, silk, eight legs\n\"She put the kettle\" -> boiling water, tea, stove\n\"She put the kettle on and drew the curtains against the\" -> cold, night, winter evening\nNow your own text, which ended \"{c}\" ->",
 "prefill": "Stop there. What was on your mind at the last word? Name the content itself, never the task or the format. " + FMT}
tok = AutoTokenizer.from_pretrained(MODEL, revision=REV); enc = lambda s: tok(s, add_special_tokens=False).input_ids  # noqa: E731
llm = LLM(MODEL, revision=REV, tokenizer_revision=REV, dtype="bfloat16", max_model_len=2048, gpu_memory_utilization=.9, limit_mm_per_prompt={"image": 0, "video": 0}, max_num_seqs=256)
gen = lambda ids, **k: [o.outputs[0] for o in llm.generate([dict(prompt_token_ids=i) for i in ids], SamplingParams(**k))]  # noqa: E731
P = [r for r in json.load(open(f"{H}/o10/prompts.json")) if r["split"] == "eval" and 200 <= len(r["u"]) <= 1200 and r["u"].isascii()][:48]
E = [enc(tok.apply_chat_template([dict(role="user", content=r["u"])], tokenize=False, add_generation_prompt=True, enable_thinking=False)) for r in P]
Y = [list(o.token_ids) for o in gen(E, temperature=1.0, max_tokens=160, seed=0)]; END = tok.convert_tokens_to_ids("<|im_end|>"); rows = []
for n, (r, a, y) in enumerate(zip(P, E, Y)):
    g = random.Random(n); user = n % 2 == 0; y = [t for t in y if t != END]
    seq, lo, hi = (a, 12, a.index(END) - 11) if user else (a + y, len(a) + 8, len(a) + len(y) - 11)
    if hi <= lo: continue
    s = g.randint(lo, hi)
    for j in range(10):
        ids = seq[:s + j + 1]; start = 3 if user else len(a); d = tok.decode(ids[start:])
        rows.append(dict(p=n, where="user" if user else "reply", j=j, ids=ids, x=tok.decode(ids[-1:]).strip() or "(line break)", c=" ".join(d.split()[-10:]), next=tok.decode(seq[s + j + 1:s + j + 17])))
for k, q in W.items():
    pre = "At that word I was thinking of:" if k == "prefill" else ""
    S = [r["ids"] + enc(f"<|im_end|>\n<|im_start|>user\n{q.replace('{x}', r['x']).replace('{c}', r['c'])}<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n{pre}") for r in rows]
    for r, o in zip(rows, gen(S, temperature=0.0, max_tokens=48)): r[k] = o.text.strip()
os.makedirs(f"{H}/o11", exist_ok=True)
with open(f"{H}/o11/pilot.jsonl", "w") as f:
    for r in rows: f.write(json.dumps(r, ensure_ascii=False) + "\n")
print("PILOT DONE", len(rows), flush=True)
