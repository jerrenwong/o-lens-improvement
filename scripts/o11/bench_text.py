"""Stage 3, text arms: ask at the benchmark reading positions, no training. Same sample budget as the lenses.
327 items: 3 seeds x 3 blocks ("layers" 40/48/56 are just independent blocks here) x 16 samples, T=1, <=48 tokens. WSB association_hard: one sample per (layer, position) cell of the lens runs."""
import json, os, re, sys
from pathlib import Path
os.environ["VLLM_ENABLE_V1_MULTIPROCESSING"] = "0"
from transformers import AutoTokenizer
from vllm import LLM, SamplingParams
H = "/workspace/o-lens-improvement/.hf27"; W = f"{H}/wsb"; MODEL = "Qwen/Qwen3.6-27B"; REV = "6a9e13bd6fc8f0983b9b99948120bc37f49c13e9"
sys.path += [f"{W}/src/workspace-bench-main/src", f"{W}/hub_env/site"]
from wsbench import readplan  # noqa: E402
from wsbench.produce import store  # noqa: E402
src = (Path(__file__).parent / "pilot.py").read_text(); ns = {}; exec(src[src.index('FMT = "'):src.index("tok = AutoTokenizer")], ns); Q = ns["W"]
tok = AutoTokenizer.from_pretrained(MODEL, revision=REV); enc = lambda s: tok(s, add_special_tokens=False).input_ids  # noqa: E731
def ask(ids, k):
    if k == "next": return ids
    d = re.sub(r"<\|im_start\|>(user|assistant)\n?|<\|im_end\|>|</?think>", " ", tok.decode(ids)); c = " ".join(d.split()[-10:]); x = tok.decode(ids[-1:]).strip() or "(line break)"
    return ids + enc(f"<|im_end|>\n<|im_start|>user\n{Q[k].replace('{x}', x).replace('{c}', c)}<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n")
B = json.load(open(f"{H}/o8/base_bench.json"))["items"]; ks = sorted(B); I = [enc(B[k]["prompt"])[:B[k]["readout_pos"] + 1] for k in ks]
bad = [k for k, i in zip(ks, I) if (lambda a, b: a != b)(tok.decode(i[-1:]), B[k]["read_token"])]; assert not bad, bad[:5]
loc = {s.id: store.locate(s, tok) for s in readplan.plan("association_hard", reads="full", fast=True)}
cells = [json.loads(l) for l in open(f"{W}/readouts/o10_INV_ASKL/association_hard.jsonl")]
for c in cells:
    assert loc[c["id"]].spec.id == c["id"] and tok.decode([loc[c["id"]].ids[c["pos"]]]) == c["token"], c
print("CHECKS OK", len(ks), len(cells), flush=True)
llm = LLM(MODEL, revision=REV, tokenizer_revision=REV, dtype="bfloat16", max_model_len=4096, gpu_memory_utilization=.9, limit_mm_per_prompt={"image": 0, "video": 0}, max_num_seqs=256)
for k in ("l3", "token", "new", "shots", "next"):
    mx = 16 if k == "next" else 48
    o = llm.generate([dict(prompt_token_ids=ask(i, k)) for i in I], SamplingParams(temperature=1.0, max_tokens=mx, n=144, seed=0))
    with open(f"{H}/o11/gen_text_{k}.jsonl", "w") as f:
        for key, r in zip(ks, o):
            t = [x.text.strip() for x in r.outputs]
            for s in range(3):
                for j, L in enumerate((40, 48, 56)): f.write(json.dumps(dict(key=key, layer=L, seed=s, spans=t[48 * s + 16 * j:48 * s + 16 * j + 16]), ensure_ascii=False) + "\n")
    o = llm.generate([dict(prompt_token_ids=ask(list(loc[c["id"]].ids[:c["pos"] + 1]), k)) for c in cells], SamplingParams(temperature=1.0, max_tokens=mx, seed=1))
    d = f"{W}/readouts/o11_text_{k}"; os.makedirs(d, exist_ok=True)
    with open(f"{d}/association_hard.jsonl", "w") as f:
        for c, r in zip(cells, o): f.write(json.dumps(dict(c, samples=[r.outputs[0].text.strip()]), ensure_ascii=False) + "\n")
    print("ARM", k, flush=True)
print("TEXT DONE", flush=True)
