"""label.py <gpu> <n>: the worked-examples question (o11 `shots`) at every o10 cut, greedy. Same rows, same order as /dev/shm/o10/rows.pt -> .hf27/o12/shots_<gpu>.jsonl"""
import json, os, re, sys, time
os.environ["VLLM_ENABLE_V1_MULTIPROCESSING"] = "0"
import torch
from transformers import AutoTokenizer
from vllm import LLM, SamplingParams
g, n = int(sys.argv[1]), int(sys.argv[2]); MODEL = "Qwen/Qwen3.6-27B"; REV = "6a9e13bd6fc8f0983b9b99948120bc37f49c13e9"; O = "/workspace/o-lens-improvement/.hf27/o12"
Q = "Stop there. For the last word of a text, name the thoughts it sets off at that word.\n\"The animal that spins webs\" -> spider, silk, eight legs\n\"She put the kettle\" -> boiling water, tea, stove\n\"She put the kettle on and drew the curtains against the\" -> cold, night, winter evening\nNow your own text, which ended \"{c}\" ->"
tok = AutoTokenizer.from_pretrained(MODEL, revision=REV); enc = lambda s: tok(s, add_special_tokens=False).input_ids  # noqa: E731
def quote(ids, cap=True):   # last 10 words (as in o11), but never more than 24 tokens: languages without spaces would quote the whole passage
    d = re.sub(r"<\|im_start\|>(user|assistant)\n?|<\|im_end\|>|</?think>", " ", tok.decode(ids)); c = " ".join(d.split()[-10:]); t = enc(c)
    return tok.decode(t[-24:]).replace("\ufffd", "").strip() if cap and len(t) > 24 else c
def ask(ids):
    return ids + enc(f"<|im_end|>\n<|im_start|>user\n{Q.replace('{c}', quote(ids))}<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n")
rows = torch.load("/dev/shm/o10/rows.pt"); ix = list(range(g, len(rows), n)); t0 = time.time(); B = 4000
OUT = f"{O}/shots_{g}.jsonl"; old = {}
if os.path.exists(OUT):   # resume: keep finished answers whose quoted text is the same under the cap
    for l in open(OUT):
        if l.endswith("}\n"): r = json.loads(l); old[r["i"]] = r
    n0 = len(old); old = {i: r for i, r in old.items() if r.get("capped") or quote(list(rows[i]["ids"]), False) == quote(list(rows[i]["ids"]))}; print("RESUME kept", len(old), "of", n0, flush=True)
    open(OUT, "w").write("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in old.values()))
ix = [i for i in ix if i not in old]; m = max(len(ask(list(rows[i]["ids"]))) for i in ix) if ix else 0; print("TODO", len(ix), "longest prompt", m, flush=True); assert m + 48 <= 2048
if not ix: print("LABEL DONE", g, flush=True); sys.exit()
llm = LLM(MODEL, revision=REV, tokenizer_revision=REV, dtype="bfloat16", max_model_len=2048, gpu_memory_utilization=.9, limit_mm_per_prompt={"image": 0, "video": 0}, max_num_seqs=256)
with open(OUT, "a") as f:
    for s in range(0, len(ix), B):
        b = ix[s:s + B]; r = llm.generate([dict(prompt_token_ids=ask(list(rows[i]["ids"]))) for i in b], SamplingParams(temperature=0.0, max_tokens=48))
        for i, o in zip(b, r): f.write(json.dumps(dict(i=i, capped=1, a=o.outputs[0].text.strip(), done=o.outputs[0].finish_reason == "stop", n=len(o.outputs[0].token_ids)), ensure_ascii=False) + "\n")
        f.flush(); print("BLOCK", s, len(ix), f"{time.time() - t0:.0f}s", flush=True)
print("LABEL DONE", g, flush=True)
