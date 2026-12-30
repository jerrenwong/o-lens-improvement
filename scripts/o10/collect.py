"""o10 text collection with vLLM (runs/o10/SPEC.md).
collect.py prompts                        WildChat first user turns -> prompts.json (hub or pod, CPU)
collect.py run <shard> <nshards> <nconv> [pilot]   replies (T=1), 4 cuts each, asked answers (greedy) -> text_<shard>.jsonl"""
import hashlib, json, os, random, sys, time
os.environ["VLLM_ENABLE_V1_MULTIPROCESSING"] = "0"  # engine in this process (no spawn guard needed)
O = "/workspace/o-lens-improvement/.hf27/o10"; MODEL = "Qwen/Qwen3.6-27B"; REV = "6a9e13bd6fc8f0983b9b99948120bc37f49c13e9"
Q3 = "Stop there. What unstated idea was on your mind just then? Answer with only a word or a short phrase."
Q4 = "Stop there. In a word or a short phrase, what were you about to get at, or thinking of, that you had not yet written?"
sfx = lambda q: f"<|im_end|>\n<|im_start|>user\n{q}<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n"  # noqa: E731
if sys.argv[1] == "prompts":
    import pyarrow.parquet as pq
    from huggingface_hub import hf_hub_download
    out, seen = [], set()
    for f in range(int(sys.argv[2]) if len(sys.argv) > 2 else 4):
        t = pq.read_table(hf_hub_download("allenai/WildChat-1M", f"data/train-{f:05d}-of-00014.parquet", repo_type="dataset"), columns=["conversation", "toxic", "redacted"]).to_pylist()
        for r in t:
            if r["toxic"] or r["redacted"] or not r["conversation"]:
                continue
            u = (r["conversation"][0].get("content") or "").strip(); h = hashlib.sha1(u.encode()).hexdigest()
            if 8 <= len(u) <= 1500 and h not in seen:
                seen.add(h); out.append(dict(h=h, u=u))
        print(f, len(out), flush=True)
    random.Random(0).shuffle(out)
    for r in out:
        x = int(r["h"][:8], 16) % 100; r["split"] = "ar" if x < 50 else "inv" if x < 90 else "rl" if x < 95 else "eval"
    json.dump(out, open(f"{O}/prompts.json", "w"), ensure_ascii=False); print("PROMPTS DONE", len(out)); sys.exit()
from transformers import AutoTokenizer
from vllm import LLM, SamplingParams
sh, n, nc = map(int, sys.argv[2:5]); pilot = len(sys.argv) > 5; t0 = time.time()
tok = AutoTokenizer.from_pretrained(MODEL, revision=REV)
P = json.load(open(f"{O}/prompts.json")); P = (P[-60:] if pilot else P[:nc])[sh::n]
llm = LLM(MODEL, revision=REV, tokenizer_revision=REV, dtype="bfloat16", max_model_len=2048, gpu_memory_utilization=.9, limit_mm_per_prompt={"image": 0, "video": 0}, max_num_seqs=256)
enc = lambda s: tok(s, add_special_tokens=False).input_ids  # noqa: E731
gen = lambda ids, sp: llm.generate([dict(prompt_token_ids=i) for i in ids], sp)  # noqa: E731
CH = 4000
for c0 in range(0, len(P), CH):
    Pc = P[c0:c0 + CH]
    A = [enc(tok.apply_chat_template([dict(role="user", content=r["u"])], tokenize=False, add_generation_prompt=True, enable_thinking=False)) for r in Pc]
    Pc, A = map(list, zip(*[(r, x) for r, x in zip(Pc, A) if len(x) <= 1400]))
    R = [list(o.outputs[0].token_ids) for o in gen(A, SamplingParams(temperature=1.0, max_tokens=256, seed=1000 * sh + c0))]; print("replies", time.time() - t0, flush=True)
    END = tok.convert_tokens_to_ids("<|im_end|>"); rows = []
    for r, a, y in zip(Pc, A, R):
        y = [t for t in y if t != END]; rg = random.Random(r["h"])
        if len(y) < 24:
            continue
        for c in sorted(rg.sample(range(4, len(y) - 8), min(1 if pilot else 4, len(y) - 12))):   # last token read = y[c]
            k = rg.randint(1, 32); rows.append(dict(h=r["h"], split=r["split"], ids=a + y[:c + 1], next=tok.decode(y[c + 1:c + 1 + k])))
    for name, q in ((("v3", Q3), ("v4", Q4)) if pilot else (("ask", Q3),)):
        s = enc(sfx(q))
        for r, o in zip(rows, gen([r["ids"] + s for r in rows], SamplingParams(temperature=0.0, max_tokens=24))):
            r[name] = o.outputs[0].text.strip(); r[name + "_done"] = o.outputs[0].finish_reason == "stop"
        print(name, time.time() - t0, flush=True)
    with open(f"{O}/{'pilot' if pilot else 'text_%d' % sh}.jsonl", "a" if c0 else "w") as f:
        for r in rows:
            if pilot:
                r["tail"] = tok.decode(r["ids"][-60:])
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("CHUNK", c0, len(rows), time.time() - t0, flush=True)
print("COLLECT DONE", time.time() - t0, flush=True)
