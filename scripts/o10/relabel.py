"""Second question on the SAME cuts (longer answers). relabel.py pilot | relabel.py run <shard file idx> <part> <nparts> <key of QL>"""
import json, os, sys, time
os.environ["VLLM_ENABLE_V1_MULTIPROCESSING"] = "0"
from transformers import AutoTokenizer
from vllm import LLM, SamplingParams
O = "/workspace/o-lens-improvement/.hf27/o10"; MODEL = "Qwen/Qwen3.6-27B"; REV = "6a9e13bd6fc8f0983b9b99948120bc37f49c13e9"
QL = {"l1": "Stop there. What was on your mind just then, beyond the words already written? List the ideas, most important first, as short phrases separated by commas. Give only the list.",
      "l2": "Stop there. What was on your mind just then, beyond the words already written? Answer in one sentence of about 20 words that states the thought itself, with no introduction.",
      "l3": "Stop there. What unstated ideas were on your mind just then? Answer with only a comma-separated list of up to five words or short phrases, most important first."}
sfx = lambda q: f"<|im_end|>\n<|im_start|>user\n{q}<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n"  # noqa: E731
tok = AutoTokenizer.from_pretrained(MODEL, revision=REV); pilot = sys.argv[1] == "pilot"
llm = LLM(MODEL, revision=REV, tokenizer_revision=REV, dtype="bfloat16", max_model_len=2048, gpu_memory_utilization=.9, limit_mm_per_prompt={"image": 0, "video": 0}, max_num_seqs=256)
def ask(rows, k):
    s = tok(sfx(QL[k]), add_special_tokens=False).input_ids
    return [(o.outputs[0].text.strip(), o.outputs[0].finish_reason == "stop") for o in
            llm.generate([dict(prompt_token_ids=r["ids"] + s) for r in rows], SamplingParams(temperature=0.0, max_tokens=48))]
if pilot:
    rows = [json.loads(l) for l in open(f"{O}/pilot.jsonl")]
    for k in QL:
        for r, a in zip(rows, ask(rows, k)):
            r[k] = a[0]; r[k + "_n"] = len(tok(a[0]).input_ids)
    json.dump([{k: v for k, v in r.items() if k != "ids"} for r in rows], open(f"{O}/pilot_long.json", "w"), ensure_ascii=False)
else:   # relabel.py follow <key>: workers on any GPU claim 4,000-line blocks until collection has finished and none are left
    k = sys.argv[2]; B = 4000; t0 = time.time(); J = "/workspace/.fleet/jobs/wong-olens10"; os.makedirs("/dev/shm/o10claim", exist_ok=True)
    while True:
        fin = all(os.path.exists(f"{J}/coll{f}.exit") for f in range(3)); did = False
        for f in range(3):
            p = f"{O}/text_{f}.jsonl"
            if not os.path.exists(p): continue
            L = open(p).readlines(); L = L if not L or L[-1].endswith("\n") else L[:-1]
            for b in range(0, len(L), B):
                if len(L) - b < B and not fin: continue
                try: os.mkdir(f"/dev/shm/o10claim/{f}_{b}")
                except FileExistsError: continue
                rows = [json.loads(l) for l in L[b:b + B]]; out = f"{O}/long_{f}_b{b}.jsonl"
                with open(out, "w") as g:
                    for i, (a, d) in enumerate(ask(rows, k)): g.write(json.dumps(dict(i=b + i, long=a, long_done=d), ensure_ascii=False) + "\n")
                print("BLOCK", f, b, len(L), f"{time.time() - t0:.0f}s", flush=True); did = True
        if fin and not did: break
        if not did: time.sleep(10)
print("RELABEL DONE", flush=True)
